// فحص تمارين الدروس: حل صحيح لازم يعدّي كل الشروط، وكود البداية لازم يفشل.
// الاستخدام: node tools/check_exercises.js /tmp/ex.json
const fs = require('fs');
const { JSDOM } = require('/workspace/node_modules/jsdom');

function bhDecls(t) {
  const o = {};
  t.split(';').forEach((d) => {
    const i = d.indexOf(':');
    if (i < 0) return;
    const k = d.slice(0, i).trim().toLowerCase();
    const v = d.slice(i + 1).replace(/!important/g, '').trim().replace(/\s+/g, ' ');
    if (k) o[k] = v.toLowerCase();
  });
  return o;
}

function bhParse(text, media, out) {
  let sel = '';
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (ch === '{') {
      let inner = '';
      let d = 1;
      let j = i + 1;
      for (; j < text.length && d > 0; j++) {
        if (text[j] === '{') d++;
        else if (text[j] === '}') d--;
        if (d > 0) inner += text[j];
      }
      const s = sel.trim();
      if (s.indexOf('@media') === 0) bhParse(inner, s.replace(/@media\s*/, '').trim(), out);
      else if (s.charAt(0) !== '@') out.push({ media: media || null, sel: s.replace(/\s+/g, ' '), decls: bhDecls(inner) });
      sel = '';
      i = j - 1;
    } else if (ch === '}') sel = '';
    else sel += ch;
  }
  return out;
}

function BH_CSS(code) {
  const rules = [];
  const re = /<style[^>]*>([\s\S]*?)<\/style>/gi;
  let m;
  while ((m = re.exec(code))) bhParse(m[1].replace(/\/\*[\s\S]*?\*\//g, ''), null, rules);
  const norm = (v) => (v || '').replace(/\s+/g, ' ').trim().toLowerCase();
  return {
    rules,
    has(sel) {
      sel = norm(sel);
      return rules.some((r) => norm(r.sel) === sel);
    },
    get(sel, prop, media) {
      sel = norm(sel);
      prop = (prop || '').toLowerCase();
      let found = null;
      rules.forEach((r) => {
        if (norm(r.sel) !== sel) return;
        if (media === null && r.media) return;
        if (typeof media === 'string' && norm(r.media || '').indexOf(norm(media)) < 0) return;
        if (r.decls[prop] !== undefined) found = r.decls[prop];
      });
      return found;
    },
  };
}

function runTests(ex, code) {
  const dom = new JSDOM(code || '<html></html>', { runScripts: 'dangerously', url: 'https://bh.test/' });
  const doc = dom.window.document;
  const c = BH_CSS(code || '');
  return ex.tests.map((t) => {
    let pass = false;
    try {
      pass = !!new Function('doc', 'code', 'c', t.js)(doc, code, c);
    } catch (e) {
      pass = false;
    }
    return { name: t.t, pass };
  });
}

const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let bad = 0;
data.forEach((ex) => {
  const label = `${ex.course}#${ex.lesson}`;
  if (!ex.solution) {
    console.log(`MISSING SOLUTION  ${label}`);
    bad++;
    return;
  }
  const sol = runTests(ex, ex.solution);
  const failed = sol.filter((r) => !r.pass);
  if (failed.length) {
    console.log(`SOLUTION FAILS   ${label}: ` + failed.map((f) => f.name).join(' | '));
    bad++;
  }
  const st = runTests(ex, ex.starter || '');
  if (st.length && st.every((r) => r.pass)) {
    console.log(`STARTER PASSES   ${label}: كود البداية بيعدّي كل الشروط (لازم يفشل)`);
    bad++;
  }
});
console.log(`checked ${data.length} exercises, problems ${bad}`);
process.exit(bad ? 1 : 0);
