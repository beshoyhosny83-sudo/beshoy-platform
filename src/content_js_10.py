# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 55 إلى 60

LESSONS = [
{
 "id": 55, "phase": "الشبكة والوحدات", "min": 14, "video": "",
 "title": "جلب بيانات من API بـfetch والحالات التلاتة",
 "blocks": [
  {"p": "أغلب المواقع بتجيب بياناتها من سيرفر. `fetch` هي الأداة المدمجة في المتصفح للطلب، وبترجع Promise."},
  {"h": "الطلب الأساسي"},
  {"code": "function fetchLessons(url) {\n  return fetch(url).then((res) => {\n    if (!res.ok) {\n      throw new Error('الطلب فشل: ' + res.status);\n    }\n    return res.json();\n  });\n}", "file": "api.js"},
  {"p": "`fetch` ما بترميش خطأ لما السيرفر يرد 404 أو 500. لازم تفحص `res.ok` بنفسك، وإلا هتحاول تقرأ رد خطأ كأنه بيانات."},
  {"h": "الحالات التلاتة"},
  {"p": "أي طلب شبكة ليه تلات حالات: بيتحمّل، نجح، فشل. الواجهة لازم تعرض التلاتة، مش النجاح بس."},
  {"code": "function renderState(state, data) {\n  const box = document.getElementById('status');\n  if (state === 'loading') {\n    box.textContent = 'بيتحمّل…';\n  } else if (state === 'error') {\n    box.textContent = 'مش قادرين نجيب البيانات. جرّب تاني.';\n  } else {\n    box.textContent = 'عندنا ' + data.length + ' درس';\n  }\n}", "file": "app.js"},
  {"h": "الاستخدام"},
  {"code": "const url = 'https://api.example.com/lessons';\n\nfunction load() {\n  renderState('loading');\n  return fetchLessons(url)\n    .then((data) => renderState('done', data))\n    .catch(() => renderState('error'));\n}\nload();", "file": "app.js"},
  {"h": "إعادة المحاولة"},
  {"p": "الشبكة بتقطع. زرار «جرّب تاني» بيرجع ينادي نفس الدالة، وده كفاية في أغلب الحالات. ما تعملش إعادة محاولة تلقائية في حلقة، لأنها بتضرب السيرفر."},
  {"code": "document.getElementById('retry').addEventListener('click', () => {\n  load();\n});", "file": "app.js"},
  {"tip": "خلي طلب الشبكة في دالة منفصلة بترجع Promise. كده تقدر تعرض نفس البيانات في مكانين، وتستخدم نفس الكود في الاختبار."},
  {"warn": "أي مفتاح سري في كود المتصفح مكشوف لكل زائر. المفاتيح الحساسة بتتحفظ على السيرفر، والمتصفح بيبعت الطلب للسيرفر بتاعك هو."}
 ],
 "quiz": [
  {"q": "إيه اللي بيحصل لما السيرفر يرد 404؟", "o": ["fetch بترمي خطأ تلقائي", "الـPromise بتنجح ولازم تفحص res.ok", "المتصفح بيعيد الطلب", "الصفحة بتقفل"], "a": 1, "why": "fetch بتعتبر أي رد شبكة ناجح، والفحص مسؤوليتك."},
  {"q": "إيه التلات حالات اللي لازم تعرضها؟", "o": ["تحميل ونجاح وفشل", "نجاح بس", "فشل بس", "تحميل ونجاح"], "a": 0, "why": "من غير حالة التحميل والفشل المستخدم مش فاهم إيه بيحصل."},
  {"q": "فين بيتحفظ المفتاح السري؟", "o": ["في كود JS", "في HTML", "على السيرفر", "في localStorage"], "a": 2, "why": "كود المتصفح مكشوف، والسيرفر هو المكان الآمن."}
 ]
},
{
 "id": 56, "phase": "الشبكة والوحدات", "min": 13, "video": "",
 "title": "JSON وبناء روابط الطلب بأمان",
 "blocks": [
  {"p": "البيانات بتيجي من السيرفر كنص JSON، وبتتحول لكائن بـ`res.json()`. والطلب نفسه بيتبني من معاملات: بحث، صفحة، ترتيب."},
  {"h": "قراءة JSON بأمان"},
  {"code": "function safeParse(text) {\n  try {\n    return JSON.parse(text);\n  } catch (e) {\n    return null;\n  }\n}", "file": "app.js"},
  {"p": "أي نص جاي من خارج الكود ممكن يكون تالف. `try/catch` بتمنع الخطأ من إنه يوقف الصفحة كلها."},
  {"h": "بناء رابط البحث"},
  {"code": "function buildQuery(params) {\n  const search = new URLSearchParams();\n  Object.entries(params).forEach(([key, value]) => {\n    if (value !== '' && value !== null && value !== undefined) {\n      search.set(key, value);\n    }\n  });\n  const qs = search.toString();\n  return qs ? '?' + qs : '';\n}", "file": "api.js"},
  {"p": "`URLSearchParams` بتشفّر القيم لوحدها: المسافة والرموز العربية بتتحول لصيغة صحيحة. لو جمعت الرابط بـ`+` هتكسر الطلب عند أول قيمة فيها مسافة."},
  {"code": "const qs = buildQuery({ search: 'دوال', page: 2 });\nconst url = 'https://api.example.com/lessons' + qs;", "file": "api.js"},
  {"h": "إلغاء طلب قديم"},
  {"p": "لو المستخدم بيكتب بسرعة، كل حرف بيعمل طلب. `AbortController` بيلغي الطلب القديم قبل ما يوصل، فالنتيجة القديمة ما بتكتبش فوق الجديدة."},
  {"code": "let controller;\n\nfunction search(term) {\n  if (controller) controller.abort();\n  controller = new AbortController();\n  return fetch('/api/search' + buildQuery({ q: term }), { signal: controller.signal })\n    .then((res) => res.json())\n    .catch((err) => {\n      if (err.name === 'AbortError') return null;\n      throw err;\n    });\n}", "file": "api.js"},
  {"h": "قراءة رد مش JSON"},
  {"p": "مش كل الردود JSON: ممكن تكون صفحة خطأ HTML. افحص `res.headers.get('content-type')` قبل `res.json()`، أو استخدم `res.text()` واعمل `safeParse`."},
  {"tip": "خلي بناء الرابط في دالة واحدة تاخد كائن وتاخد منه القيم. كل الطلبات هتتبني بنفس الطريقة، ومفيش رابط هيتجمع بالغلط."},
  {"warn": "متستخدمش قيم المستخدم في رابط من غير تشفير. `URLSearchParams` هي الحد الأدنى، والتحقق على السيرفر مكمل مش بديل."}
 ],
 "quiz": [
  {"q": "إيه فايدة URLSearchParams؟", "o": ["بتسرّع الطلب", "بتشفّر القيم وتبني الاستعلام صح", "بتخزن البيانات", "بتفرز النتائج"], "a": 1, "why": "بتمنع كسر الرابط عند المسافات والرموز."},
  {"q": "إيه وظيفة AbortController؟", "o": ["تلغي طلب قديم", "تكرر الطلب", "تحفظ الرد", "تغيّر الرابط"], "a": 0, "why": "بتمنع نتيجة قديمة من إنها تكتب فوق الأحدث."},
  {"q": "لو الرد نص تالف، إيه الصح؟", "o": ["JSON.parse عادي", "try/catch وترجع قيمة آمنة", "تجاهل الخطأ", "إعادة تحميل الصفحة"], "a": 1, "why": "الخطأ غير المتوقع بيوقف باقي السكربت."}
 ]
},
{
 "id": 57, "phase": "الشبكة والوحدات", "min": 14, "video": "",
 "title": "async وawait وPromise.all",
 "blocks": [
  {"p": "`async` و`await` بيخلوا كود الشبكة يتقرأ من فوق لتحت كأنه متزامن، من غير سلاسل `.then`. النتيجة نفسها، والقراءة أسهل."},
  {"h": "نفس الدالة بالطريقتين"},
  {"code": "function loadOld(url) {\n  return fetch(url)\n    .then((res) => res.json())\n    .then((data) => data.length);\n}\n\nasync function loadNew(url) {\n  const res = await fetch(url);\n  const data = await res.json();\n  return data.length;\n}", "file": "api.js"},
  {"p": "أي دالة `async` بترجع Promise دايماً، حتى لو رجّعت رقم عادي. القيمة اللي بترجعها بتبقى القيمة اللي الـPromise بتتحل بيها."},
  {"h": "الأخطاء"},
  {"code": "async function load() {\n  try {\n    const res = await fetch('/api/lessons');\n    if (!res.ok) throw new Error('فشل: ' + res.status);\n    render(await res.json());\n  } catch (err) {\n    showError(err.message);\n  }\n}", "file": "app.js"},
  {"p": "`await` على Promise مرفوضة بترمي استثناء، فبتتمسك بـ`try/catch` عادي. ونسيان `await` معناه إنك بتتعامل مع Promise بدل القيمة، وده أشهر خطأ."},
  {"h": "طلبات متوازية"},
  {"code": "async function loadAll(ids) {\n  const results = await Promise.all(ids.map((id) => getItem(id)));\n  return results;\n}", "file": "api.js"},
  {"p": "`Promise.all` بتشغل الطلبات في نفس الوقت وبتستنى الكل. لو واحدة فشلت، الكل بيفشل. لو عايز الناجح حتى مع وجود فشل، استخدم `Promise.allSettled`."},
  {"code": "async function loadAllSafe(ids) {\n  const results = await Promise.allSettled(ids.map((id) => getItem(id)));\n  return results.filter((r) => r.status === 'fulfilled').map((r) => r.value);\n}", "file": "api.js"},
  {"tip": "لو عندك طلبات مشتركة في نفس الوقت، شغّلها بـPromise.all. الطلبات المتسلسلة بتضاعف وقت الانتظار من غير فايدة."},
  {"warn": "`forEach` مش بتستنى الـasync جواها. لو محتاج تستنى، استخدم `for...of` مع `await` أو `Promise.all`."}
 ],
 "quiz": [
  {"q": "الدالة اللي فيها async بترجع إيه؟", "o": ["القيمة مباشرة", "Promise دايماً", "undefined", "نص"], "a": 1, "why": "async بتغلف القيمة في Promise."},
  {"q": "إيه فايدة Promise.all؟", "o": ["بتشغل الطلبات بالتوازي وتستنى الكل", "بتلغي الطلبات", "بتكرر الطلب", "بتخزن النتائج"], "a": 0, "why": "بتوفر وقت الانتظار لما الطلبات مستقلة."},
  {"q": "إيه اللي بيحصل لو نسيت await؟", "o": ["نفس النتيجة", "هتتعامل مع Promise بدل القيمة", "خطأ في الصفحة", "الطلب بيتلغي"], "a": 1, "why": "الـPromise كائن، مش البيانات اللي جواه."}
 ]
},
{
 "id": 58, "phase": "الشبكة والوحدات", "min": 13, "video": "",
 "title": "تقسيم الكود لملفات ووحدات",
 "blocks": [
  {"p": "لما الملف يعدي كذا مية سطر، التقسيم بيخليه مفهوم: ملف للبيانات، ملف للعرض، ملف للأدوات المساعدة."},
  {"h": "طريقة بسيطة: كائن للأدوات"},
  {"code": "const utils = {\n  add(a, b) {\n    return a + b;\n  },\n  clamp(n, min, max) {\n    return Math.min(Math.max(n, min), max);\n  },\n  formatPrice(piasters) {\n    return (piasters / 100).toFixed(2) + ' ج.م';\n  },\n};", "file": "utils.js"},
  {"p": "الكائن بيجمع الدوال تحت اسم واحد، فمش بيحصل تعارض مع أسماء تانية في الصفحة، وبتعرف من فين جاية كل دالة: `utils.formatPrice(x)`."},
  {"h": "وحدات ES الحديثة"},
  {"p": "لو الملف اتحمّل بـ`<script type=\"module\">`، تقدر تصدّر من ملف: `export function add(a, b)`، وتستورد في ملف تاني: `import { add } from './utils.js'`."},
  {"code": "async function loadUtils(url) {\n  try {\n    const mod = await import(url);\n    return mod;\n  } catch (e) {\n    return null;\n  }\n}\n\nloadUtils('./utils.js').then((mod) => {\n  if (mod) document.body.dataset.ready = '1';\n});", "file": "app.js"},
  {"p": "الاستيراد الديناميكي `import(url)` بيرجع Promise، فبيخليك تحمّل ملف عند الحاجة بس، مش مع أول تحميل للصفحة."},
  {"h": "ترتيب التحميل"},
  {"p": "الوحدات بتتحمّل مرة واحدة، وترتيبها بيتحدد من الاستيراد مش من ترتيب وسوم `script`. أي كود في وحدة بيشتغل بعد ما وحداتها تتحمّل، فمش محتاج ترتب الملفات يدوياً."},
  {"h": "قواعد التقسيم"},
  {"list": ["ملف لكل مسؤولية: بيانات، عرض، أحداث، أدوات.", "مفيش متغيرات عامة بين الملفات، التواصل عبر دوال واضحة.", "كل ملف يقدر يشتغل لوحده في الاختبار."]},
  {"tip": "ابدأ بملفين أو تلاتة مش عشرة. التقسيم الزيادة بيعمل ملفات صغيرة مربوطة ببعض، وده أصعب من ملف واحد كبير."},
  {"warn": "الوحدات بتشتغل عبر السيرفر، مش بفتح الملف من الجهاز مباشرة. لو فتحت الصفحة من `file://` الاستيراد هيفشل."}
 ],
 "quiz": [
  {"q": "إيه فايدة تجميع الدوال في كائن utils؟", "o": ["أسرع", "أسماء منظمة ومفيش تعارض", "بيوفر ذاكرة", "بيلغي الاختبار"], "a": 1, "why": "كل دالة ليها مسار واضح تحت اسم واحد."},
  {"q": "إيه نوع اللي بترجعه import(url)؟", "o": ["كائن عادي", "Promise", "نص", "مصفوفة"], "a": 1, "why": "الاستيراد الديناميكي غير متزامن."},
  {"q": "الوحدات بتشتغل لو فتحت الملف من الجهاز؟", "o": ["أيوه", "لأ، محتاجة سيرفر", "في فايرفوكس بس", "لو الملف صغير"], "a": 1, "why": "قيود الوصول للملفات بتمنع الاستيراد عبر file://."}
 ]
},
{
 "id": 59, "phase": "الإطلاق والاستمرار", "min": 13, "video": "",
 "title": "أدوات الجودة: فحص وتنسيق قبل النشر",
 "blocks": [
  {"p": "الأدوات بتشتغل على الكود قبل ما المستخدم يشوفه: واحدة بتلاقي الأخطاء المحتملة، وواحدة بتوحّد الشكل، وواحدة بتشغل الفحوصات كلها بأمر واحد."},
  {"h": "فحص الأخطاء"},
  {"p": "ESLint بيقرأ الكود وبيبلّغ عن مشاكل زي المتغير اللي مش مستخدم، والمقارنة بـ`==` بدل `===`، ونسيان `await`. الإعداد بيتحط في ملف إعدادات، والتشغيل بأمر `npm run lint`."},
  {"h": "تنسيق موحّد"},
  {"p": "Prettier بيظبط المسافات والاقتباسات وطول السطر تلقائياً، فمافيش خلافات شكل في التعديلات. التشغيل: `npx prettier --write .`."},
  {"h": "فحص يدوي بيشتغل في أي مكان"},
  {"code": "function checkCode(text) {\n  const notes = [];\n  if (text.includes('console.log')) notes.push('فيه console.log');\n  if (text.includes('debugger')) notes.push('فيه debugger');\n  if (/[^=!<>]==[^=]/.test(text)) notes.push('استخدم === بدل ==');\n  return notes;\n}", "file": "quality.js"},
  {"p": "دالة زي دي مفيدة في الاختبارات: بتاخد نص الكود وبترجع ملاحظات. أي قاعدة فريق تقدر تحولها لفحص آلي بسيط."},
  {"h": "أوامر المشروع"},
  {"p": "في `package.json` بنحط اختصارات: `npm run lint` للفحص، `npm test` للاختبارات، `npm run build` للبناء. الشخص الجديد في الفريق بيشتغل بأمر واحد مش بعشرة."},
  {"h": "ترتيب التشغيل"},
  {"list": ["التنسيق أولاً: Prettier بيظبط الشكل.", "بعدها الفحص: ESLint بيلاقي المشاكل.", "بعدها الاختبارات: لازم تعدي كلها.", "بعدها البناء والنشر."]},
  {"tip": "خلي الفحوصات تشتغل تلقائياً قبل كل رفع للكود. الفحص اللي بيتنسى مش فحص."},
  {"warn": "الأدوات بتلاقي أخطاء شائعة، مش أخطاء منطق. اختبار بسيط لحالة حقيقية بيكشف أكتر من أي أداة."}
 ],
 "quiz": [
  {"q": "ESLint بيعمل إيه؟", "o": ["بيلاقي مشاكل محتملة في الكود", "بيصغّر الملفات", "بيرفع الموقع", "بيصمم الواجهة"], "a": 0, "why": "فحص ثابت بيكشف أنماط خطأ معروفة."},
  {"q": "Prettier بيعمل إيه؟", "o": ["بيوحّد شكل الكود", "بيصحح المنطق", "بيختبر الدوال", "بيحفظ البيانات"], "a": 0, "why": "تنسيق تلقائي موحّد لكل الفريق."},
  {"q": "ليه نربط الفحص بأمر واحد؟", "o": ["لأنه أسرع", "عشان يتشغل بسهولة وما يتنسيش", "عشان يقلل الملفات", "عشان الإنتاج"], "a": 1, "why": "الأمر الواحد بيقلل احتمال تخطي الفحص."}
 ]
},
{
 "id": 60, "phase": "الإطلاق والاستمرار", "min": 14, "video": "",
 "title": "مشروع نهائي وخطة اللي بعده",
 "blocks": [
  {"p": "الدرس ده بيجمع الكورس: بيانات، فلترة، ترتيب، عرض، وحالات. وبعده تعرف تروح فين."},
  {"h": "البيانات"},
  {"code": "const lessons = [\n  { title: 'المتغيرات', score: 80 },\n  { title: 'الدوال', score: 95 },\n  { title: 'المصفوفات', score: 70 },\n  { title: 'الأحداث', score: 88 },\n];", "file": "app.js"},
  {"h": "أعلى النتائج"},
  {"code": "function topThree(items) {\n  return [...items].sort((a, b) => b.score - a.score).slice(0, 3);\n}", "file": "app.js"},
  {"p": "`[...items]` بتنسخ المصفوفة قبل الترتيب، لأن `sort` بتعدل المصفوفة الأصلية. النسخ بيمنع تعديل البيانات من غير ما تقصد."},
  {"h": "العرض"},
  {"code": "function render(list) {\n  const box = document.getElementById('list');\n  box.replaceChildren(...list.map((item) => {\n    const row = document.createElement('li');\n    row.textContent = item.title + ' — ' + item.score;\n    return row;\n  }));\n  document.getElementById('empty').hidden = list.length > 0;\n}\n\nrender(topThree(lessons));", "file": "app.js"},
  {"h": "خطة اللي بعده"},
  {"list": ["اعمل ٣ مشاريع صغيرة كاملة: قايمة، فورم، صفحة بتجيب بيانات.", "اتعلم React: هي نفس الأفكار بس العرض بقى تلقائي من الحالة.", "اتعلم Git وارفع شغلك على GitHub.", "اتعلم اختبار الوحدات، واكتب اختبار لكل دالة مهمة.", "اقرأ كود مشاريع مفتوحة، وافهم ليه اتعملت بالشكل ده."]},
  {"h": "إزاي تعرف إنك جاهز"},
  {"p": "لما تقدر تاخد فكرة مكتوبة في نص سطر، وتطلع منها صفحة شغالة بحالاتها وأخطائها، في يومين من غير ما تسأل حد في كل خطوة. ده المستوى اللي بعده React."},
  {"tip": "أفضل تمرين: خد صفحة بتستخدمها كل يوم وحاول تعيد بناء جزء منها. المقارنة بتعلمك أسرع من أي درس."},
  {"warn": "متقفش عند مشاهدة الدروس. الكورس ده أساس، والمشاريع هي اللي بتخلي الأساس يثبت."}
 ],
 "quiz": [
  {"q": "ليه بننسخ المصفوفة قبل sort؟", "o": ["لأن sort بطيئة", "لأن sort بتعدل الأصلية", "لأن النسخ بيسرّع", "مش لازم"], "a": 1, "why": "النسخ بيحمي البيانات الأصلية من التعديل."},
  {"q": "إيه الخطوة المنطقية بعد JS؟", "o": ["React وإدارة العرض بالحالة", "CSS من الأول", "SQL بس", "مفيش حاجة"], "a": 0, "why": "React بتبني على نفس أفكار الحالة والعرض."},
  {"q": "إيه علامة إنك جاهز للمشاريع الكبيرة؟", "o": ["خلّصت الدروس", "تقدر تبني صفحة كاملة بحالاتها لوحدك", "حفظت الأوامر", "عندك شهادة"], "a": 1, "why": "القدرة على البناء المستقل هي المعيار الحقيقي."}
 ]
}
]

EX = {
 55: {
  'brief': 'اعمل دالة renderState(state, data) تعرض في #status نص «بيتحمّل…» لحالة loading، و«حصل خطأ» لحالة error، وعدد العناصر لحالة done، ودالة fetchLessons(url) بتستخدم fetch وترمي خطأ لو res.ok مش true وبترجع res.json().',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="status"></p>\n  <button id="retry">جرّب تاني</button>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="status"></p>\n  <button id="retry">جرّب تاني</button>\n  <script>\n    function renderState(state, data) {\n      const box = document.getElementById(\'status\');\n      if (state === \'loading\') {\n        box.textContent = \'بيتحمّل…\';\n      } else if (state === \'error\') {\n        box.textContent = \'حصل خطأ\';\n      } else {\n        box.textContent = data.length + \' عنصر\';\n      }\n    }\n    function fetchLessons(url) {\n      return fetch(url).then((res) => {\n        if (!res.ok) throw new Error(\'فشل: \' + res.status);\n        return res.json();\n      });\n    }\n    renderState(\'loading\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة fetchLessons بتستخدم fetch', 'js': "return /function\\s+fetchLessons/.test(code)&&/fetch\\(/.test(code);"},
    {'t': 'بيفحص res.ok', 'js': "return /\\.ok/.test(code);"},
    {'t': 'حالة التحميل بتظهر', 'js': "var w=doc.defaultView;if(typeof w.renderState!=='function')return false;w.renderState('loading');return doc.getElementById('status').textContent.indexOf('بيتحمّل')>-1;"},
    {'t': 'حالة الخطأ بتظهر', 'js': "var w=doc.defaultView;if(typeof w.renderState!=='function')return false;w.renderState('error');return doc.getElementById('status').textContent.indexOf('خطأ')>-1;"},
  ]},
 56: {
  'brief': 'اعمل دالة buildQuery(params) تبني نص الاستعلام بـURLSearchParams وتتجاهل القيم الفاضية، ودالة safeParse(text) ترجع الكائن أو null لو النص تالف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function buildQuery(params) {\n      const search = new URLSearchParams();\n      Object.entries(params).forEach(([key, value]) => {\n        if (value !== \'\' && value !== null && value !== undefined) {\n          search.set(key, value);\n        }\n      });\n      const qs = search.toString();\n      return qs ? \'?\' + qs : \'\';\n    }\n    function safeParse(text) {\n      try {\n        return JSON.parse(text);\n      } catch (e) {\n        return null;\n      }\n    }\n    document.getElementById(\'out\').textContent = buildQuery({ page: 2, q: \'دوال\', level: \'\' });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة buildQuery', 'js': "return /function\\s+buildQuery/.test(code);"},
    {'t': 'الاستعلام بيبدأ بعلامة استفهام وبيتجاهل الفاضي', 'js': "var w=doc.defaultView;if(typeof w.buildQuery!=='function')return false;var q=w.buildQuery({page:2,q:'دوال',level:''});return q.charAt(0)==='?'&&q.indexOf('level')<0&&q.indexOf('page=2')>-1;"},
    {'t': 'النص التالف بيرجع null', 'js': "var w=doc.defaultView;if(typeof w.safeParse!=='function')return false;return w.safeParse('{تالف')===null&&w.safeParse('{\"a\":1}').a===1;"},
  ]},
 57: {
  'brief': 'اعمل دالة settle(results) بتاخد مصفوفة نتائج كل واحد فيه status وبترجع كائن فيه عدد الـfulfilled في ok وعدد الـrejected في fail، ودالة loadAll(ids) بترجع Promise.all على getItem لكل معرّف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function getItem(id) {\n      return Promise.resolve({ id: id });\n    }\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function getItem(id) {\n      return Promise.resolve({ id: id });\n    }\n    function settle(results) {\n      return results.reduce((acc, r) => {\n        if (r.status === \'fulfilled\') acc.ok += 1;\n        else acc.fail += 1;\n        return acc;\n      }, { ok: 0, fail: 0 });\n    }\n    function loadAll(ids) {\n      return Promise.all(ids.map((id) => getItem(id)));\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة settle', 'js': "return /function\\s+settle/.test(code);"},
    {'t': 'بيعد الناجح والفاشل', 'js': "var w=doc.defaultView;if(typeof w.settle!=='function')return false;var r=w.settle([{status:'fulfilled'},{status:'rejected'},{status:'fulfilled'}]);return r.ok===2&&r.fail===1;"},
    {'t': 'loadAll بتستخدم Promise.all', 'js': "return /Promise\\.all\\(/.test(code)&&/function\\s+loadAll/.test(code);"},
  ]},
 58: {
  'brief': 'اعمل كائن utils فيه add(a, b) وclamp(n, min, max) وformatPrice(piasters)، ودالة loadUtils(url) بترجع import(url) مع catch بيرجع null.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const utils = {\n      add(a, b) {\n        return a + b;\n      },\n      clamp(n, min, max) {\n        return Math.min(Math.max(n, min), max);\n      },\n      formatPrice(piasters) {\n        return (piasters / 100).toFixed(2) + \' ج.م\';\n      },\n    };\n    async function loadUtils(url) {\n      try {\n        return await import(url);\n      } catch (e) {\n        return null;\n      }\n    }\n    document.getElementById(\'out\').textContent = utils.formatPrice(2500);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه كائن utils', 'js': "return /const\\s+utils\\s*=|utils\\s*=\\s*\\{/.test(code);"},
    {'t': 'add وclamp شغالين', 'js': "var w=doc.defaultView;var u=null;try{u=w.eval('utils');}catch(e){u=null;}if(!u)return false;return u.add(2,3)===5&&u.clamp(15,0,10)===10&&u.clamp(-5,0,10)===0;"},
    {'t': 'التحميل الديناميكي مع catch', 'js': "return /import\\(/.test(code)&&/function\\s+loadUtils/.test(code)&&/catch/.test(code);"},
  ]},
 59: {
  'brief': 'اعمل دالة checkCode(text) بترجع مصفوفة ملاحظات: لو فيه console.log، أو debugger، أو مقارنة بـ== بدل ===. ولازم ترجع مصفوفة فاضية لكود نضيف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function checkCode(text) {\n      const notes = [];\n      if (text.includes(\'console.log\')) notes.push(\'فيه console.log\');\n      if (text.includes(\'debugger\')) notes.push(\'فيه debugger\');\n      if (/[^=!<>]==[^=]/.test(text)) notes.push(\'استخدم === بدل ==\');\n      return notes;\n    }\n    document.getElementById(\'out\').textContent = checkCode(\'const a = 1;\').length + \' ملاحظة\';\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة checkCode', 'js': "return /function\\s+checkCode/.test(code);"},
    {'t': 'بتلاقي console.log', 'js': "var w=doc.defaultView;if(typeof w.checkCode!=='function')return false;return w.checkCode('console.log(1)').length===1;"},
    {'t': 'بتلاقي == بدل ===', 'js': "var w=doc.defaultView;if(typeof w.checkCode!=='function')return false;return w.checkCode('if (a == b) {}').length===1;"},
    {'t': 'الكود النضيف من غير ملاحظات', 'js': "var w=doc.defaultView;if(typeof w.checkCode!=='function')return false;return w.checkCode('const a = 1;\\nif (a === 1) {}').length===0;"},
  ]},
 60: {
  'brief': 'اعمل دالة topThree(items) ترجع أعلى ٣ عناصر حسب score من غير ما تعدل المصفوفة الأصلية، ودالة render(list) تعرضهم في #list كعناصر li وتظهر #empty لو القايمة فاضية.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list"></ul>\n  <p id="empty" hidden>مفيش نتائج</p>\n  <script>\n    const lessons = [\n      { title: \'المتغيرات\', score: 80 },\n      { title: \'الدوال\', score: 95 },\n      { title: \'المصفوفات\', score: 70 },\n      { title: \'الأحداث\', score: 88 },\n    ];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list"></ul>\n  <p id="empty" hidden>مفيش نتائج</p>\n  <script>\n    const lessons = [\n      { title: \'المتغيرات\', score: 80 },\n      { title: \'الدوال\', score: 95 },\n      { title: \'المصفوفات\', score: 70 },\n      { title: \'الأحداث\', score: 88 },\n    ];\n    function topThree(items) {\n      return [...items].sort((a, b) => b.score - a.score).slice(0, 3);\n    }\n    function render(list) {\n      const box = document.getElementById(\'list\');\n      box.replaceChildren(...list.map((item) => {\n        const li = document.createElement(\'li\');\n        li.textContent = item.title + \' — \' + item.score;\n        return li;\n      }));\n      document.getElementById(\'empty\').hidden = list.length > 0;\n    }\n    render(topThree(lessons));\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة topThree', 'js': "return /function\\s+topThree/.test(code);"},
    {'t': 'أعلى ٣ مرتبين تنازلي', 'js': "var w=doc.defaultView;if(typeof w.topThree!=='function')return false;var r=w.topThree([{score:1},{score:9},{score:5},{score:7}]);return r.length===3&&r[0].score===9&&r[1].score===7&&r[2].score===5;"},
    {'t': 'المصفوفة الأصلية ما اتعدلتش', 'js': "var w=doc.defaultView;var arr=[{score:1},{score:9},{score:5},{score:7}];w.topThree(arr);return arr[0].score===1;"},
    {'t': 'العرض فيه ٣ عناصر', 'js': "var l=doc.getElementById('list');return !!l&&l.children.length===3&&l.textContent.indexOf('الدوال')>-1;"},
  ]},
}
