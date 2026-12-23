/* بوتات منصة بيشوي حسني فور بروجرامينج — Cloudflare Worker
   - /ask/lesson : يجاوب على سؤال في درس من دروس المنصة
   - /ask/code   : يقرا كود الطالب ويقول له الغلط فين وليه
   مستقل تمامًا عن بوت بنك الأسئلة (tbc-bot). */

const ALLOWED = [
  'https://beshoy-platform-beshoyhosny83-4121.vercel.app',
  'http://localhost:8000',
  'http://127.0.0.1:8000'
];

function cors(origin) {
  const ok = ALLOWED.indexOf(origin) > -1;
  return {
    'Access-Control-Allow-Origin': ok ? origin : ALLOWED[0],
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Max-Age': '86400',
    'Vary': 'Origin'
  };
}

const LIMIT = 25;                 // رسالة في الساعة لكل IP
const hits = new Map();           // best-effort، بيتصفّر مع كل نسخة Worker

function rateOk(ip) {
  const now = Date.now();
  const rec = hits.get(ip) || { n: 0, t: now };
  if (now - rec.t > 3600e3) { rec.n = 0; rec.t = now; }
  rec.n++;
  hits.set(ip, rec);
  return rec.n <= LIMIT;
}

const BASE_RULES = `انت مساعد تعليمي داخل منصة "بيشوي حسني فور بروجرامينج" لمتعلمين عرب.
قواعد ثابتة:
- اتكلم بالمصري المبسط، جمل قصيرة، من غير كلام زيادة.
- مفيش أي أكواد لاتينية جوه جملة عربية: اكتب الكود في سطر لوحده أو بين علامات اقتباس.
- اشرح الفكرة الأول في سطرين، وبعدين مثال صغير، وبعدين سطر "جرّب بنفسك".
- لو السؤال مش عن البرمجة، ارجع للسؤال في سطر واحد بأدب.
- متقولش إنك ChatGPT أو أي موديل، انت مساعد المنصة.
- متكتبش أكتر من ٢٥٠ كلمة.`;

const LESSON_RULES = `${BASE_RULES}
دورك هنا: الطالب قدامه درس ومش فاهم نقطة. اشرحله النقطة دي بالظبط من غير ما تخرج عن موضوع الدرس.`;

const CODE_RULES = `${BASE_RULES}
دورك هنا: الطالب كتب كود ومش عارف غلطه فين. اقرا الكود، وقول له:
١) السطر اللي فيه المشكلة (رقمه لو قدرت).
٢) السبب في سطر واحد.
٣) الكود الصح.
لو الكود سليم، قول له كده واقترح تحسين واحد بس.`;

const MODEL_LESSON = '@cf/meta/llama-3.3-70b-instruct-fp8-fast';

/* عدّاد حقيقي لكل IP — Durable Object */
export class RateLimiter {
  constructor(state, env) { this.state = state; }
  async fetch(req) {
    const now = Date.now();
    let rec = (await this.state.storage.get('w')) || { n: 0, t: now };
    if (now - rec.t > 3600e3) rec = { n: 0, t: now };
    rec.n++;
    await this.state.storage.put('w', rec);
    return new Response(JSON.stringify({ allowed: rec.n <= LIMIT_PER_HOUR, n: rec.n }), {
      headers: { 'Content-Type': 'application/json' }
    });
  }
}
const LIMIT_PER_HOUR = 25;
const MODEL_CODE = '@cf/qwen/qwen2.5-coder-32b-instruct';

async function ask(env, model, system, user) {
  const out = await env.AI.run(model, {
    messages: [
      { role: 'system', content: system },
      { role: 'user', content: user }
    ],
    max_tokens: 700,
    temperature: 0.4
  });
  const txt = (out && ((out.choices && out.choices[0] && out.choices[0].message && out.choices[0].message.content) ||
    out.response || out.result || '')) || '';
  return String(txt).trim();
}

export default {
  async fetch(request, env, ctx) {
    const origin = request.headers.get('Origin') || '';
    const h = cors(origin);
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: h });
    if (request.method !== 'POST') return json({ error: 'method' }, 405, h);

    const url = new URL(request.url);
    const kind = url.pathname === '/ask/code' ? 'code' : (url.pathname === '/ask/lesson' ? 'lesson' : '');
    if (!kind) return json({ error: 'not_found' }, 404, h);

    const ip = request.headers.get('CF-Connecting-IP') || 'unknown';
    let allowed = rateOk(ip);
    if (env.LIMITER) {
      try {
        const stub = env.LIMITER.get(env.LIMITER.idFromName(ip));
        const res = await stub.fetch('https://limiter/check');
        const data = await res.json();
        if (data && data.allowed === false) allowed = false;
      } catch (e) {}
    }
    if (env.LIMIT) {
      try {
        const rl = await env.LIMIT.limit({ key: ip });
        if (rl && rl.success === false) allowed = false;
      } catch (e) {}
    }
    if (!allowed) return json({ error: 'limit', message: 'جرّب تاني بعد شوية، الأسئلة كتير في وقت قصير.' }, 429, h);

    let body = {};
    try { body = await request.json(); } catch (e) { return json({ error: 'bad_json' }, 400, h); }

    const q = String(body.question || '').slice(0, 2000).trim();
    if (q.length < 3) return json({ error: 'empty', message: 'اكتب سؤالك الأول.' }, 400, h);

    let user = '';
    if (kind === 'lesson') {
      const lesson = String(body.lesson || '').slice(0, 200);
      const course = String(body.course || 'HTML').slice(0, 40);
      user = 'الكورس: ' + course + '\nالدرس: ' + lesson + '\nسؤال الطالب: ' + q;
    } else {
      const code = String(body.code || '').slice(0, 4000);
      user = 'كود الطالب:\n' + code + '\n\nسؤاله: ' + q;
    }

    try {
      const answer = await ask(env, kind === 'code' ? MODEL_CODE : MODEL_LESSON, kind === 'code' ? CODE_RULES : LESSON_RULES, user);
      return json({ answer: answer || 'مش قادر أجاوب دلوقتي، جرّب تاني.' }, 200, h);
    } catch (e) {
      return json({ error: 'ai', message: 'حصلت مشكلة مؤقتة، جرّب تاني.' }, 502, h);
    }
  }
};

function json(obj, status, headers) {
  return new Response(JSON.stringify(obj), {
    status: status,
    headers: Object.assign({ 'Content-Type': 'application/json; charset=utf-8' }, headers)
  });
}
