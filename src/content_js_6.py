# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 31 إلى 36

LESSONS = [
{
 "id": 31, "phase": "الدوال المتقدمة", "min": 12, "video": "",
 "title": "الدوال السهمية وthis",
 "blocks": [
  {"p": "الدوال السهمية (arrow functions) شكل أقصر للدوال، لكن ليها فرق مهم في `this` بيأثر على اختيارك بينها وبين الدالة العادية."},
  {"h": "الأشكال"},
  {"p": "دالة عادية: `function add(a, b) { return a + b; }`. سهمية: `const add = (a, b) => a + b;`. لو جسم الدالة تعبير واحد، `return` ضمنية ومش محتاجة `{}`. ولو معامل واحد، الأقواس اختيارية."},
  {"code": "const add = (a, b) => a + b;\nconst double = (n) => n * 2;\nconst log = () => console.log('تم');\nconsole.log(add(2, 3));   // 5", "file": "app.js"},
  {"h": "إمتى تحتاج الأقواس والـreturn"},
  {"p": "لو الجسم فيه أكتر من سطر، لازم `{}` و`return` صريحة. ولو بترجع كائن، غلّفه في أقواس: `() => ({ a: 1 })` — من غيرها المتصفح بيفتكر `{}` جسم دالة."},
  {"code": "const makeUser = (name) => ({ name, active: true });\nconst sum = (a, b) => {\n  const total = a + b;\n  return total;\n};\nconsole.log(makeUser('بيشوي'));", "file": "app.js"},
  {"h": "this"},
  {"p": "الدالة العادية بتاخد `this` من طريقة استدعائها (الكائن اللي قبل النقطة). الدالة السهمية مالهاش `this` خاص بيها، بتاخد `this` من المكان اللي اتكتبت فيه (النطاق المحيط). ده مفيد جوه الأحداث والكائنات."},
  {"code": "const counter = {\n  count: 0,\n  start() {\n    setInterval(() => {\n      this.count++;\n      console.log(this.count);   // بيشتغل صح\n    }, 1000);\n  }\n};", "file": "app.js"},
  {"p": "لو استخدمت `function` جوه `start`، `this` جوه الدالة الداخلية بيبقى مش الكائن، و`this.count` بيطلع `undefined`. ده أشهر سبب لاستخدام السهمية جوه الميثودز."},
  {"h": "إمتى تستخدم إيه"},
  {"p": "السهمية للأغلب: دوال قصيرة، معاملات لـ`map` و`filter`، ومعالجات أحداث. العادية لما تحتاج `this` بتاع الاستدعاء، أو لما تحتاج `arguments`، أو لما تحب تبان الدالة كتعريف واضح."},
  {"tip": "لو الكود مش محتاج `this`، استخدم السهمية. أقصر وأقل مفاجآت."},
  {"warn": "الدالة السهمية مابتشتغلش كـconstructor: `new (() => {})` بيعمل خطأ. لو محتاج كائن جديد، استخدم `class` أو دالة عادية."}
 ],
 "quiz": [
  {"q": "إزاي ترجع كائن من دالة سهمية؟", "o": ["() => { a: 1 }", "() => ({ a: 1 })", "() => [a: 1]", "() => { return }"], "a": 1, "why": "لازم غلاف أقواس عشان `{}` تبقى كائن مش جسم دالة."},
  {"q": "الدالة السهمية بتاخد this من فين؟", "o": ["من مكان الاستدعاء", "من النطاق اللي اتكتبت فيه", "من window دايمًا", "مالهاش this"], "a": 1, "why": "السهمية بتحتفظ بـ`this` المحيط."},
  {"q": "إمتى تستخدم دالة عادية؟", "o": ["دايمًا", "لما تحتاج this بتاع الاستدعاء أو constructor", "في map بس", "مش مستخدمة"], "a": 1, "why": "الحالات اللي `this` الديناميكي فيها مطلوب."}
 ]
},
{
 "id": 32, "phase": "الدوال المتقدمة", "min": 13, "video": "",
 "title": "الفئات (classes): قوالب للكائنات",
 "blocks": [
  {"p": "لما تحتاج تعمل كذا كائن بنفس الشكل ونفس الدوال، الفئة (class) بتنظّم ده: تعريف واحد، ونسخ كتير."},
  {"h": "التعريف"},
  {"p": "`class` وبعدها اسم، وفيها `constructor` بيتنفّذ عند الإنشاء، ودوال (methods) بتتشارك بين كل النسخ."},
  {"code": "class Lesson {\n  constructor(title, minutes) {\n    this.title = title;\n    this.minutes = minutes;\n  }\n\n  summary() {\n    return `${this.title} — ${this.minutes} دقيقة`;\n  }\n}\n\nconst l = new Lesson('المتغيرات', 12);\nconsole.log(l.summary());", "file": "app.js"},
  {"h": "this جوه الفئة"},
  {"p": "`this` بيشاور على النسخة اللي بتشتغل عليها. لو مررت ميثود كمعامل (زي معالج حدث) من غير ما تربطها، `this` بيضيع. الحل: `bind` أو سهمية جوه الميثود أو تغليف الاستدعاء."},
  {"code": "class Counter {\n  constructor() { this.n = 0; }\n  inc() { this.n++; }\n}\nconst c = new Counter();\nconst inc = c.inc.bind(c);\ninc();\nconsole.log(c.n);   // 1", "file": "app.js"},
  {"h": "خصائص وطرق ثابتة"},
  {"p": "`static` بتعرّف حاجة على الفئة نفسها مش على النسخ. مفيدة لدوال مساعدة أو إعدادات عامة."},
  {"code": "class Money {\n  static format(n) { return n + ' جنيه'; }\n}\nconsole.log(Money.format(250));   // 250 جنيه", "file": "app.js"},
  {"h": "getters وsetters"},
  {"p": "`get` و`set` بيخلوا الوصول للخاصية بشكل دالة، من غير ما المستخدم يكتب أقواس. مفيدين للتحقق من القيمة أو حساب قيمة مش مخزّنة."},
  {"code": "class User {\n  constructor(name) { this._name = name; }\n  get name() { return this._name.trim(); }\n  set name(v) { this._name = v; }\n}\nconst u = new User('  بيشوي  ');\nconsole.log(u.name);   // 'بيشوي'", "file": "app.js"},
  {"h": "إمتى تستخدم class"},
  {"p": "لو عندك بيانات وسلوك مرتبطين، وكذا نسخة بنفس الشكل. لو محتاج بس تجميع بيانات، كائن عادي كفاية. ومتستخدمش class لمجرد دالة واحدة."},
  {"tip": "خلي الـconstructor بيحط بيانات بس، والحساب في الميثودز. الفئة اللي بتحسب حاجات كتير في الإنشاء بتبقى صعبة الاختبار."},
  {"warn": "متفترضش إن class هي «الطريقة الصح». أغلب كود JavaScript الحديث بيستخدم دوال وكائنات بسيطة، والفئات بتفيد في حالات محددة."}
 ],
 "quiz": [
  {"q": "إمتى بيتنفّذ constructor؟", "o": ["عند تعريف الفئة", "عند إنشاء نسخة بـnew", "مع كل ميثود", "أبدًا"], "a": 1, "why": "بيتنفّذ مرة عند كل `new`."},
  {"q": "إيه فايدة static؟", "o": ["بتخلي الميثود خاصة", "بتعرّفها على الفئة مش على النسخ", "بتسرّع", "بتمنع الوراثة"], "a": 1, "why": "بتتنادى من الفئة نفسها."},
  {"q": "ليه this ممكن يضيع لما تمرر ميثود كمعامل؟", "o": ["لأنها دالة", "لأن الاستدعاء بقى من غير الكائن فـthis بيبقى undefined", "لأن الفئة مش محفوظة", "مش بيضيع"], "a": 1, "why": "`this` بيتحدد من طريقة الاستدعاء، فلازم bind أو غلاف."}
 ]
},
{
 "id": 33, "phase": "الدوال المتقدمة", "min": 14, "video": "",
 "title": "Promise: وعد بنتيجة بعدين",
 "blocks": [
  {"p": "بعض العمليات بتاخد وقت: طلب شبكة، قراءة ملف، انتظار مؤقت. Promise كائن بيمثّل نتيجة هتظهر بعدين: نجاح أو فشل."},
  {"h": "الحالات"},
  {"p": "ثلاث حالات: `pending` (لسه)، `fulfilled` (نجحت ولها قيمة)، و`rejected` (فشلت ولها سبب). والحالة النهائية مابتتغيرش."},
  {"h": "الاستخدام"},
  {"p": "`.then` بيتنفّذ عند النجاح، و`.catch` عند الفشل، و`.finally` في الحالتين. وكل `.then` بيرجع Promise جديد، فتقدر تسلسل."},
  {"code": "fetch('https://api.example.com/lessons')\n  .then((res) => res.json())\n  .then((data) => console.log('عدد الدروس', data.length))\n  .catch((err) => console.error('فشل:', err.message))\n  .finally(() => console.log('خلصت المحاولة'));", "file": "app.js"},
  {"h": "إنشاء Promise"},
  {"p": "`new Promise((resolve, reject) => { ... })` بتعمل وعد بنفسك: `resolve` عند النجاح و`reject` عند الفشل. مفيد لو بتغلّف عملية قديمة بتشتغل بالcallback."},
  {"code": "function wait(ms) {\n  return new Promise((resolve) => setTimeout(resolve, ms));\n}\n\nwait(1000).then(() => console.log('بعد ثانية'));", "file": "app.js"},
  {"h": "Promise.all وPromise.allSettled"},
  {"p": "`Promise.all` بتشغّل كذا وعد مع بعض وبترجع لما كلهم ينجحوا، ولو واحد فشل الكل بيفشل. `Promise.allSettled` بترجع حالة كل واحد، ومابتوقفش لو فيه فشل — مفيدة لما عايز كل النتايج حتى لو بعضها فشل."},
  {"code": "async function loadBoth() {\n  const [a, b] = await Promise.all([\n    fetch('https://api.example.com/a').then((r) => r.json()),\n    fetch('https://api.example.com/b').then((r) => r.json())\n  ]);\n  console.log(a, b);\n}\n\nloadBoth();", "file": "app.js"},
  {"h": "أخطاء شائعة"},
  {"p": "نسيان `.catch` بيسيب الفشل من غير معالجة. ونسيان `return` جوه `.then` بيخلي السلسلة تكمل من غير ما تستنى النتيجة. و`new Promise` حوالين `fetch` بلا داعي — `fetch` بترجع Promise أصلًا."},
  {"tip": "لو الكود بقى فيه `.then` متداخلة، حوّله لـ`async/await`. التداخل بيصعّب التتبع أكتر من أي حاجة."},
  {"warn": "`Promise` بتتنفّذ بمجرد إنشائها، مش عند `.then`. لو محتاج تأجيل، غلّفها في دالة ترجعها."}
 ],
 "quiz": [
  {"q": "إيه حالات Promise؟", "o": ["نجاح وفشل بس", "pending وfulfilled وrejected", "start وend", "مفيش حالات"], "a": 1, "why": "تلات حالات، والنهائية مابتتغيرش."},
  {"q": "إيه الفرق بين Promise.all وallSettled؟", "o": ["مفيش", "all بتفشل لو واحد فشل، وallSettled بترجع حالة كل واحد", "allSettled أسرع", "all للأرقام"], "a": 1, "why": "`allSettled` مابتوقفش على الفشل."},
  {"q": "إيه اللي بيعمله نسيان return في then؟", "o": ["بيسرّع", "السلسلة بتكمل من غير ما تستنى النتيجة", "بيعمل خطأ", "مش مشكلة"], "a": 1, "why": "من غير `return` مش هيستنى الوعد الداخلي."}
 ]
},
{
 "id": 34, "phase": "الدوال المتقدمة", "min": 13, "video": "",
 "title": "async و await بالتفصيل",
 "blocks": [
  {"p": "`async/await` شكل بيخلي كود الوعد يبان زي الكود المتزامن. نفس Promise، لكن القراءة أسهل بكتير."},
  {"h": "القواعد"},
  {"p": "`async` قبل الدالة بيخليها ترجع Promise دايمًا. و`await` جوه الدالة بيوقف التنفيذ لحد ما الوعد يتحل، وبيرجع القيمة أو بيرمي الخطأ."},
  {"code": "async function load() {\n  const res = await fetch('https://api.example.com/lessons');\n  const data = await res.json();\n  return data;\n}\n\nload().then((d) => console.log(d.length));", "file": "app.js"},
  {"h": "الأخطاء"},
  {"p": "`await` اللي فشل بيرمي خطأ، فبتغلّفه في `try/catch`. وده أنضف من سلاسل `.catch`."},
  {"code": "async function load() {\n  try {\n    const res = await fetch('https://api.example.com/lessons');\n    if (!res.ok) throw new Error('الطلب فشل');\n    return await res.json();\n  } catch (e) {\n    console.error('مشكلة:', e.message);\n    return [];\n  }\n}", "file": "app.js"},
  {"h": "await في حلقة"},
  {"p": "`await` جوه `for` بيتنفّذ بالترتيب (واحد ورا التاني). لو مش محتاج الترتيب، استخدم `Promise.all` — أسرع بكتير لأن الطلبات بتمشي مع بعض."},
  {"code": "// بالترتيب: بطيء\nfor (const id of ids) {\n  await loadOne(id);\n}\n\n// مع بعض: أسرع\nawait Promise.all(ids.map((id) => loadOne(id)));", "file": "app.js"},
  {"h": "await في المستوى الأعلى"},
  {"p": "في الموديولات (ملفات ES modules) تقدر تستخدم `await` على المستوى الأعلى. في السكربت العادي، لازم يكون جوه دالة `async` أو تغلّفه في IIFE."},
  {"code": "(async () => {\n  const data = await load();\n  console.log(data);\n})();", "file": "app.js"},
  {"h": "أخطاء شائعة"},
  {"p": "`await` على قيمة مش وعد بيشتغل بس مش مفيد. ونسيان `await` معناه إنك بتشتغل على Promise مش على النتيجة — هتلاقي `undefined` أو كائن غريب. و`async` من غير `try/catch` بيسيب الأخطاء بلا معالجة."},
  {"tip": "اقرا `await` كأنها «استنى النتيجة». لو السطر اللي بعدها محتاج القيمة، يبقى لازم await. لو مستقل، شيله وشغّلهم مع بعض."},
  {"warn": "`await` جوه `forEach` مش بيستنى. `forEach` مابيرجعش Promise، فالحلقة بتخلص قبل ما الطلبات تخلص. استخدم `for...of` أو `Promise.all` مع `map`."}
 ],
 "quiz": [
  {"q": "الدالة اللي عليها async بترجع إيه؟", "o": ["القيمة مباشرة", "Promise", "undefined", "خطأ"], "a": 1, "why": "بترجع Promise دايمًا، حتى لو رجّعت قيمة بسيطة."},
  {"q": "إزاي تعالج خطأ await؟", "o": ["بـtry/catch", "بـif", "بـforEach", "مش بيتعالج"], "a": 0, "why": "الخطأ بيترمي، فبيتمسك بـ`try/catch`."},
  {"q": "ليه await جوه forEach مش بيستنى؟", "o": ["لأن forEach مابترجعش Promise", "لأن await ممنوع", "لأنه بطيء", "بيستنى عادي"], "a": 0, "why": "`forEach` مابتنتظرش الدوال اللي بترجع Promise."}
 ]
},
{
 "id": 35, "phase": "الدوال المتقدمة", "min": 14, "video": "",
 "title": "إرسال بيانات: fetch مع POST",
 "blocks": [
  {"p": "قراءة البيانات لوحدها مش كفاية: أحيانًا بتبعت بيانات للسيرفر (تسجيل، طلب، تعليق). ده بيحصل بـ`POST` مع جسم الطلب."},
  {"h": "الشكل"},
  {"p": "`fetch(url, { method: 'POST', headers, body })`. الهيدر بيقول للسيرفر نوع البيانات، والجسم فيه البيانات كـJSON نصي."},
  {"code": "async function signup(email, password) {\n  const res = await fetch('https://api.example.com/signup', {\n    method: 'POST',\n    headers: { 'Content-Type': 'application/json' },\n    body: JSON.stringify({ email, password })\n  });\n\n  if (!res.ok) throw new Error('فشل التسجيل: ' + res.status);\n  return res.json();\n}", "file": "app.js"},
  {"h": "الميثودز"},
  {"p": "`GET` للقراءة، `POST` للإنشاء، `PUT`/`PATCH` للتعديل، `DELETE` للحذف. الميثود جزء من معنى الطلب، والسيرفر بيعتمد عليه."},
  {"h": "الرموز"},
  {"p": "٢٠٠–٢٩٩ نجاح، ٤٠٠ خطأ من الطلب (بيانات غلط)، ٤٠١ مش مسجّل، ٤٠٣ مش مسموح، ٤٠٤ مش موجود، ٥٠٠ خطأ في السيرفر. الرمز بيساعدك تعرف المشكلة فين."},
  {"h": "المصادقة"},
  {"p": "لو الطلب محتاج تسجيل دخول، بتبعت توكن في الهيدر: `Authorization: 'Bearer ' + token`. التوكن بيجي من عملية تسجيل الدخول، ومتعرضهوش في الكود أو في رابط."},
  {"code": "const res = await fetch('https://api.example.com/me', {\n  headers: { Authorization: 'Bearer ' + token }\n});", "file": "app.js"},
  {"h": "حماية المستخدم"},
  {"p": "الزر يبقى معطّل وانت بتبعت، ويظهر «بيتم الإرسال…»، وبعد الرد يظهر نجاح أو فشل. من غير كده المستخدم هيضغط عشر مرات ويبعت عشر طلبات."},
  {"code": "btn.disabled = true;\nbtn.textContent = 'بيتم الإرسال…';\ntry {\n  await signup(email, pass);\n  msg.textContent = 'تم ✓';\n} catch (e) {\n  msg.textContent = 'حصل خطأ، جرّب تاني.';\n} finally {\n  btn.disabled = false;\n  btn.textContent = 'سجّل';\n}", "file": "app.js"},
  {"tip": "دايمًا افحص `res.ok` قبل ما تقرا الجسم. صفحة خطأ HTML لو حاولت تحوّلها لـJSON هتعمل خطأ مش واضح."},
  {"warn": "متبعتش كلمة سر أو بيانات حساسة في رابط GET. الروابط بتتسجل في السجلات والمتصفح."}
 ],
 "quiz": [
  {"q": "إيه الميثود المناسب لإنشاء بيانات؟", "o": ["GET", "POST", "HEAD", "OPTIONS"], "a": 1, "why": "`POST` للإنشاء، و`GET` للقراءة."},
  {"q": "إيه معنى رمز 401؟", "o": ["نجاح", "مش مسجّل دخول", "مش موجود", "خطأ سيرفر"], "a": 1, "why": "٤٠١ مصادقة ناقصة أو غير صحيحة."},
  {"q": "إيه الهيدر اللي بيقول للسيرفر نوع البيانات؟", "o": ["Accept", "Content-Type", "Authorization", "Cache-Control"], "a": 1, "why": "`Content-Type: application/json` للبيانات JSON."}
 ]
},
{
 "id": 36, "phase": "الصفحة المتقدمة", "min": 12, "video": "",
 "title": "DOM: التنقل بين العناصر",
 "blocks": [
  {"p": "مش دايمًا هتختار عنصر بمحدد. ساعات تحتاج توصل لعنصر من مكان عنصر تاني: الأب، الأبناء، أو الأخ."},
  {"h": "العلاقات"},
  {"p": "`parentElement` الأب، `children` الأبناء (عناصر بس)، `firstElementChild` و`lastElementChild` أول وآخر ابن، و`nextElementSibling` و`previousElementSibling` الأخ واللي قبله."},
  {"code": "const card = document.querySelector('.card');\nconsole.log(card.parentElement.tagName);\nconsole.log(card.children.length);\nconsole.log(card.nextElementSibling);", "file": "app.js"},
  {"h": "children مش childNodes"},
  {"p": "`childNodes` بيرجع كل العقد، بما فيها النصوص والمسافات — وغالبًا مش ده اللي محتاجه. `children` بيرجع العناصر بس، وده اللي بتستخدمه في ٩٩٪ من الحالات."},
  {"h": "المرور على الأبناء"},
  {"p": "`children` قايمة بتشتغل مع `for...of`، وتقدر تحولها لمصفوفة `[...el.children]` عشان تستخدم `map` و`filter`."},
  {"code": "const list = document.getElementById('list');\n[...list.children].forEach((li, i) => {\n  li.dataset.index = i;\n});", "file": "app.js"},
  {"h": "التحقق قبل الاستخدام"},
  {"p": "أي واحدة من دول بترجع `null` لو مفيش عنصر. قبل ما تقرا منها خاصية، افحصها. و`?.` بتختصر الفحص."},
  {"code": "const next = card.nextElementSibling;\nif (next) next.classList.add('next');\n// أو\ncard.nextElementSibling?.classList.add('next');", "file": "app.js"},
  {"h": "الاستخدام العملي"},
  {"p": "لما تدوس على زرار جوه كارت وعايز توصل للكارت نفسه: `e.target.closest('.card')`. `closest` بتطلع لفوق لحد ما تلاقي أول أب مطابق — أداة أساسية في تفويض الأحداث."},
  {"code": "document.addEventListener('click', (e) => {\n  const card = e.target.closest('.card');\n  if (!card) return;\n  card.classList.toggle('selected');\n});", "file": "app.js"},
  {"tip": "لو بتدوّر على عنصر ومش لاقيه، اطبع `.parentElement` و`.children` في الكونسول. الشجرة بتوضّح العلاقات أسرع من التخمين."},
  {"warn": "`nextSibling` بيرجع عقدة نصية (مسافة) مش عنصر. استخدم `nextElementSibling` لو عايز العنصر."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين children وchildNodes؟", "o": ["مفيش", "children عناصر بس، childNodes كل العقد", "childNodes أسرع", "children للنصوص"], "a": 1, "why": "`children` بيستبعد النصوص والمسافات."},
  {"q": "إيه اللي بتعمله closest؟", "o": ["بتدوّر في الأبناء", "بتطلع لفوق لأقرب أب مطابق", "بتختار بالـid", "بتشيل العنصر"], "a": 1, "why": "أساس تفويض الأحداث."},
  {"q": "إيه الفرق بين nextSibling وnextElementSibling؟", "o": ["مفيش", "الأول ممكن يرجع مسافة نصية، والتاني عنصر بس", "التاني أبطأ", "الأول للأبناء"], "a": 1, "why": "`nextSibling` بيشمل عقد النصوص."}
 ]
}
]

EX = {
 31: {
  'brief': 'اكتب دالة سهمية اسمها double بترجع ضعف الرقم، واستخدمها في map على [1,2,3] واطبع النتيجة في #out مفصولة بفاصلة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const double = (n) => n * 2;\n    document.getElementById(\'out\').textContent = [1, 2, 3].map(double).join(\',\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة سهمية', 'js': "return /=>/.test(code);"},
    {'t': 'النتيجة 2,4,6', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='2,4,6';"},
  ]},
 32: {
  'brief': 'اعمل class اسمها Lesson فيها constructor(title) وميثود summary بترجع «الدرس: العنوان»، واعمل نسخة واطبع الناتج في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    class Lesson {\n      constructor(title) { this.title = title; }\n      summary() { return \'الدرس: \' + this.title; }\n    }\n    const l = new Lesson(\'المتغيرات\');\n    document.getElementById(\'out\').textContent = l.summary();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه class وconstructor', 'js': "return /class\\s+Lesson/.test(code)&&/constructor/.test(code);"},
    {'t': 'فيه new Lesson', 'js': "return /new\\s+Lesson/.test(code);"},
    {'t': 'الناتج فيه «الدرس: المتغيرات»', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('الدرس')>-1&&o.textContent.indexOf('المتغيرات')>-1;"},
  ]},
 33: {
  'brief': 'اعمل دالة wait بترجع Promise بيتحل بعد المدة المطلوبة بـsetTimeout، واستخدمها مع then لتغيير نص #out لـ«تم».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function wait(ms) {\n      return new Promise((resolve) => setTimeout(resolve, ms));\n    }\n    wait(10).then(() => {\n      document.getElementById(\'out\').textContent = \'تم\';\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه new Promise', 'js': "return /new\\s+Promise/.test(code);"},
    {'t': 'فيه then', 'js': "return /\\.then\\(/.test(code);"},
  ]},
 34: {
  'brief': 'اكتب دالة async اسمها run بتستنى wait(10) وبعدها تغيّر نص #out لـ«خلص»، واستدعيها.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const wait = (ms) => new Promise((r) => setTimeout(r, ms));\n    async function run() {\n      await wait(10);\n      document.getElementById(\'out\').textContent = \'خلص\';\n    }\n    run();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه async وawait', 'js': "return /async\\s+function|async\\s*\\(/.test(code)&&/await/.test(code);"},
    {'t': 'الدالة بتتنادى', 'js': "return /run\\(\\)/.test(code);"},
  ]},
 35: {
  'brief': 'اكتب دالة async اسمها send بتبعت POST بـfetch مع هيدر Content-Type: application/json وجسم JSON.stringify، وتفحص res.ok.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    async function send(data) {\n      const res = await fetch(\'https://api.example.com/items\', {\n        method: \'POST\',\n        headers: { \'Content-Type\': \'application/json\' },\n        body: JSON.stringify(data)\n      });\n      if (!res.ok) throw new Error(\'فشل الإرسال\');\n      return res.json();\n    }\n    document.getElementById(\'out\').textContent = \'جاهز\';\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه method POST', 'js': "return /method\\s*:\\s*'POST'|method\\s*:\\s*\"POST\"/.test(code);"},
    {'t': 'فيه Content-Type: application/json', 'js': "return /application\\/json/.test(code);"},
    {'t': 'فيه JSON.stringify وفحص res.ok', 'js': "return /JSON\\.stringify/.test(code)&&/res\\.ok/.test(code);"},
  ]},
 36: {
  'brief': 'عندك قايمة #list فيها عناصر: استخدم children للوصول لأبنائها، وحدد data-index لكل عنصر، واطبع عدد الأبناء في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list"><li>أ</li><li>ب</li><li>ج</li></ul>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list"><li>أ</li><li>ب</li><li>ج</li></ul>\n  <p id="out"></p>\n  <script>\n    const list = document.getElementById(\'list\');\n    [...list.children].forEach((li, i) => { li.dataset.index = i; });\n    document.getElementById(\'out\').textContent = list.children.length;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه children', 'js': "return /\\.children/.test(code);"},
    {'t': 'العدد 3', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='3';"},
    {'t': 'data-index اتحدد لكل عنصر', 'js': "var l=doc.getElementById('list');if(!l)return false;var c=[].slice.call(l.children);return c.length===3&&c[2].getAttribute('data-index')==='2';"},
  ]}
}
