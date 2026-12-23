# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 13 إلى 18

LESSONS = [
{
 "id": 13, "phase": "المصفوفات والكائنات", "min": 13, "video": "",
 "title": "الكائنات: بيانات ليها أسماء",
 "blocks": [
  {"p": "المصفوفة مرتبة بالفهرس، لكن ساعات تحتاج تخزن بيانات بأسماء: اسم، بريد، سن. الكائن (object) بيعمل ده."},
  {"h": "التعريف والوصول"},
  {"p": "الكائن بين `{}`، وفيه أزواج مفتاح وقيمة. الوصول بنقطة `user.name`، أو بأقواس مربعة `user['name']` لو المفتاح متغير."},
  {"code": "const user = {\n  name: 'بيشوي',\n  age: 22,\n  isStudent: true\n};\n\nconsole.log(user.name);        // بيشوي\nconsole.log(user['age']);      // 22", "file": "app.js"},
  {"h": "التعديل والإضافة"},
  {"p": "تقدر تضيف خاصية جديدة أو تعدّل موجودة، وتشيل بـ`delete`. ولو الكائن معرّف بـ`const`، التعديل مسموح — الثابت هو الاسم مش المحتوى."},
  {"code": "user.city = 'القاهرة';\nuser.age = 23;\ndelete user.isStudent;\nconsole.log(user);", "file": "app.js"},
  {"h": "الكائنات جوه المصفوفات"},
  {"p": "ده الشكل اللي بتجيبه أي بيانات حقيقية: مصفوفة من كائنات. كل عنصر كائن ليه نفس المفاتيح، والقيم مختلفة."},
  {"code": "const lessons = [\n  { id: 1, title: 'المتغيرات', done: true },\n  { id: 2, title: 'الشروط', done: false }\n];\n\nconst done = lessons.filter((l) => l.done);\nconsole.log(done.length);   // 1", "file": "app.js"},
  {"h": "المرور على المفاتيح"},
  {"p": "`Object.keys(obj)` بترجع المفاتيح، و`Object.values(obj)` القيم، و`Object.entries(obj)` أزواج مفتاح وقيمة. `for...in` بيمر على المفاتيح — بس خد بالك إنه بيشمل الموروث، فالأفضل `Object.keys`."},
  {"code": "const scores = { html: 90, css: 85 };\nconsole.log(Object.keys(scores));     // ['html','css']\nconsole.log(Object.values(scores));   // [90,85]\nfor (const [k, v] of Object.entries(scores)) {\n  console.log(k, v);\n}", "file": "app.js"},
  {"h": "الكائنات بتتمرر بالإشارة"},
  {"p": "`const copy = obj` مش نسخة. عشان تعمل نسخة سطحية استخدم `{ ...obj }`. ولو الكائن فيه كائنات جواه، النسخة السطحية بتشارك الكائنات الداخلية."},
  {"code": "const a = { n: 1 };\nconst b = { ...a };\nb.n = 2;\nconsole.log(a.n);   // 1", "file": "app.js"},
  {"tip": "استخدم الكائن لما البيانات ليها معنى بالأسماء، والمصفوفة لما الترتيب مهم. البيانات الحقيقية غالبًا الاتنين مع بعض."},
  {"warn": "قراءة خاصية مش موجودة بترجع `undefined` مش خطأ. لو بتبني عليها، افحصها قبل الاستخدام."}
 ],
 "quiz": [
  {"q": "إزاي توصل لخاصية فيها مسافة في الاسم؟", "o": ["بالنقطة", "بأقواس مربعة ونص", "مش ممكن", "بـget"], "a": 1, "why": "`obj['اسم فيه مسافة']` هي الطريقة."},
  {"q": "إيه اللي بترجعه Object.keys؟", "o": ["القيم", "المفاتيح", "الأزواج", "العدد"], "a": 1, "why": "المفاتيح بس، والقيم في `Object.values`."},
  {"q": "const copy = obj بتعمل نسخة؟", "o": ["أيوه", "لأ، اسم تاني لنفس الكائن", "نسخة سطحية", "نسخة عميقة"], "a": 1, "why": "لازم `{ ...obj }` أو `Object.assign` للنسخ السطحي."}
 ]
},
{
 "id": 14, "phase": "المصفوفات والكائنات", "min": 14, "video": "",
 "title": "map و filter و reduce",
 "blocks": [
  {"p": "التلات دوال دول بيغطّوا أغلب شغل المصفوفات: تحويل، اختيار، وتجميع. لو فهمتهم، هتكتب كود أقصر بكتير من الحلقات."},
  {"h": "map: تحويل كل عنصر"},
  {"p": "بترجع مصفوفة جديدة بنفس الطول، وكل عنصر فيها ناتج الدالة على العنصر الأصلي. المصفوفة الأصلية مابتتغيرش."},
  {"code": "const prices = [100, 200];\nconst withTax = prices.map((p) => p * 1.14);\nconsole.log(withTax);   // [114, 228]", "file": "app.js"},
  {"h": "filter: اختيار عناصر"},
  {"p": "بترجع مصفوفة جديدة بالعناصر اللي الدالة رجّعت لها `true`. الطول ممكن يقل أو يبقى صفر."},
  {"code": "const lessons = [{ n: 'HTML', done: true }, { n: 'CSS', done: false }];\nconst done = lessons.filter((l) => l.done);\nconsole.log(done);   // [{ n: 'HTML', done: true }]", "file": "app.js"},
  {"h": "reduce: تجميع قيمة واحدة"},
  {"p": "بتمر على العناصر وبتحمل معاها قيمة متراكمة. المعامل الأول دالة `(المجموع, العنصر)`، والتاني القيمة الابتدائية. من غير القيمة الابتدائية، أول عنصر بيبقى البداية وممكن تطلع نتيجة غريبة على مصفوفة فاضية."},
  {"code": "const nums = [10, 20, 30];\nconst total = nums.reduce((sum, n) => sum + n, 0);\nconsole.log(total);   // 60", "file": "app.js"},
  {"h": "سلسلة عمليات"},
  {"p": "أقوى استخدام: تربطهم مع بعض. فلترة ثم تحويل ثم جمع، في سطرين مقروءين."},
  {"code": "const orders = [\n  { total: 250, paid: true },\n  { total: 90, paid: false },\n  { total: 400, paid: true }\n];\n\nconst paidTotal = orders\n  .filter((o) => o.paid)\n  .map((o) => o.total)\n  .reduce((a, b) => a + b, 0);\n\nconsole.log(paidTotal);   // 650", "file": "app.js"},
  {"h": "find وsome وevery"},
  {"p": "`find` بترجع أول عنصر يحقق الشرط (أو `undefined`)، و`some` بترجع `true` لو فيه عنصر واحد على الأقل، و`every` بترجع `true` لو كلهم. دول أسرع من فلترة ثم قراءة أول عنصر."},
  {"code": "const users = [{ name: 'أ', active: false }, { name: 'ب', active: true }];\nconsole.log(users.find((u) => u.active));   // { name: 'ب', active: true }\nconsole.log(users.some((u) => u.active));   // true\nconsole.log(users.every((u) => u.active));  // false", "file": "app.js"},
  {"h": "الأصل مابيتغيرش"},
  {"p": "الدوال دي كلها بترجع مصفوفة أو قيمة جديدة، ومابتعدّلش الأصل. الخاصية دي بتخلي الكود أأمن وأسهل في التتبع."},
  {"tip": "لو محتاج تعدّل عناصر مصفوفة، `map`. لو محتاج تشيل عناصر، `filter`. لو محتاج رقم واحد من الكل، `reduce`."},
  {"warn": "`reduce` من غير قيمة ابتدائية على مصفوفة فاضية بيعمل خطأ. حط `0` أو القيمة المناسبة دايمًا."}
 ],
 "quiz": [
  {"q": "map بترجع إيه؟", "o": ["نفس المصفوفة معدّلة", "مصفوفة جديدة بنفس الطول", "قيمة واحدة", "عدد"], "a": 1, "why": "مصفوفة جديدة بنفس عدد العناصر."},
  {"q": "إيه اللي بترجعه filter لو مفيش عنصر مطابق؟", "o": ["null", "undefined", "مصفوفة فاضية", "خطأ"], "a": 2, "why": "بترجع مصفوفة فاضية، مش null."},
  {"q": "إيه المعامل التاني لـreduce؟", "o": ["الفهرس", "القيمة الابتدائية", "المصفوفة", "الشرط"], "a": 1, "why": "القيمة الابتدائية للمجمّع."}
 ]
},
{
 "id": 15, "phase": "المصفوفات والكائنات", "min": 12, "video": "",
 "title": "النصوص: دوال بتشتغل معاك",
 "blocks": [
  {"p": "النص في JavaScript ليه دوال جاهزة كتير. معرفتها بيوفر وقت كبير في الفورمات والتحقق والعرض."},
  {"h": "الأساسيات"},
  {"p": "`length` عدد الحروف، `trim()` بتشيل المسافات من الطرفين، `toUpperCase()` و`toLowerCase()` بتغيّر الحالة. الدوال دي بترجع نص جديد ومابتغيّرش الأصل."},
  {"code": "const raw = '  Beshoy  ';\nconsole.log(raw.length);        // 11\nconsole.log(raw.trim());        // 'Beshoy'\nconsole.log(raw.trim().length); // 6", "file": "app.js"},
  {"h": "القطع والبحث"},
  {"p": "`slice(start, end)` بتقطع جزء (النهاية مش داخلة)، و`includes` بتدور على جزء، و`startsWith` و`endsWith` بتفحص البداية والنهاية. `indexOf` بترجع المكان أو `-1`."},
  {"code": "const email = 'beshoy@example.com';\nconsole.log(email.includes('@'));       // true\nconsole.log(email.startsWith('beshoy')); // true\nconsole.log(email.slice(0, 6));          // 'beshoy'\nconsole.log(email.indexOf('@'));         // 6", "file": "app.js"},
  {"h": "التقسيم والدمج"},
  {"p": "`split(فاصل)` بتحوّل النص لمصفوفة، و`join(فاصل)` بترجع مصفوفة لنص. الاتنين أساس التنظيف والعرض."},
  {"code": "const tags = 'html, css, js';\nconst list = tags.split(',').map((t) => t.trim());\nconsole.log(list);            // ['html','css','js']\nconsole.log(list.join(' | ')); // 'html | css | js'", "file": "app.js"},
  {"h": "الاستبدال"},
  {"p": "`replace` بتستبدل أول تطابق، و`replaceAll` كل التطابقات. لو محتاج نمط معقد، استخدم تعبير نمطي (regex) — وهنشوفه في درس لاحق."},
  {"code": "const path = 'learn/html/lesson';\nconsole.log(path.replace('html', 'css'));   // learn/css/lesson\nconsole.log('a-b-c'.replaceAll('-', ' '));  // a b c", "file": "app.js"},
  {"h": "النصوص مش قابلة للتغيير"},
  {"p": "أي دالة على النص بترجع نص جديد. `str[0] = 'X'` مش هيعمل حاجة. عشان تعدّل، بتعيد التعيين: `str = 'X' + str.slice(1)`."},
  {"tip": "قبل أي مقارنة نص من المستخدم، استخدم `trim()` و`toLowerCase()`. «Ahmed» و«ahmed » هما نفس الاسم فعلًا."},
  {"warn": "`length` على نص عربي بتحسب الحروف كما هي مكتوبة في الذاكرة، وبعض الرموز التعبيرية بتاخد أكتر من خانة. لو بتعد الحروف لعرض، خد بالك من الفرق."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه trim؟", "o": ["بتعدل النص الأصلي", "نص جديد من غير مسافات الأطراف", "عدد المسافات", "مصفوفة"], "a": 1, "why": "بترجع نص جديد ومابتغيّرش الأصل."},
  {"q": "إيه فايدة split؟", "o": ["بتدمج مصفوفة", "بتحوّل نص لمصفوفة بفاصل", "بتقطع أول حرف", "بتشيل المسافات"], "a": 1, "why": "التقسيم على فاصل، والعكس في `join`."},
  {"q": "إيه اللي بيحصل عند str[0] = 'X'؟", "o": ["بيتغير أول حرف", "مفيش تغيير، النصوص غير قابلة للتعديل", "بيطلع خطأ", "بيتحول لمصفوفة"], "a": 1, "why": "لازم تعيد التعيين بنص جديد."}
 ]
},
{
 "id": 16, "phase": "الصفحة والأحداث", "min": 14, "video": "",
 "title": "DOM: تقرا الصفحة وتغيّرها",
 "blocks": [
  {"p": "DOM هو تمثيل الصفحة في الذاكرة كشجرة عناصر. JavaScript بتشتغل على الشجرة دي، وأي تغيير فيها بيظهر للمستخدم فورًا."},
  {"h": "الاختيار"},
  {"p": "`getElementById` للأid، و`querySelector` لأول عنصر مطابق لمحدد CSS، و`querySelectorAll` لكل العناصر المطابقة (بترجع قايمة مش مصفوفة حقيقية)."},
  {"code": "const title = document.getElementById('title');\nconst firstLink = document.querySelector('nav a');\nconst allLinks = document.querySelectorAll('nav a');\nconsole.log(allLinks.length);", "file": "app.js"},
  {"h": "التعديل"},
  {"p": "`textContent` للنص، `innerHTML` لHTML، و`classList` للكلاسات: `add` و`remove` و`toggle`. و`style` للتنسيق المباشر (بس الأفضل كلاس)."},
  {"code": "title.textContent = 'عنوان جديد';\ntitle.classList.add('active');\ntitle.classList.toggle('hidden');", "file": "app.js"},
  {"h": "الإنشاء والإضافة"},
  {"p": "`document.createElement('li')` بتعمل عنصر، وبعد ما تحط محتواه تضافة بـ`append`. و`remove()` بتشيل عنصر موجود."},
  {"code": "const list = document.getElementById('list');\nconst li = document.createElement('li');\nli.textContent = 'درس جديد';\nlist.append(li);", "file": "app.js"},
  {"h": "القراءة من الصفحة"},
  {"p": "`value` بتقرا قيمة حقل إدخال، و`dataset` بتقرا خصائص `data-*`، و`getAttribute` بتقرا أي خاصية. القيم دي دايمًا نص (حتى لو المستخدم كتب رقم)."},
  {"code": "<input id=\"name\" type=\"text\" value=\"بيشوي\">\n<div id=\"card\" data-id=\"7\"></div>", "file": "index.html"},
  {"code": "console.log(document.getElementById('name').value);\nconsole.log(document.getElementById('card').dataset.id);   // '7'", "file": "app.js"},
  {"h": "الأداء"},
  {"p": "كل تعديل على DOM بيكلّف. لو بتضيف عشرين عنصر، جمّعهم في DocumentFragment أو ابني HTML واحد وحطه مرة واحدة، بدل ما تضيف عنصر عنصر."},
  {"tip": "لو بتدوّر على عنصر ومش لاقيه، اطبع `document.querySelector(...)` في الكونسول. لو `null`، المشكلة في المحدد أو إن السكربت بيشتغل قبل الصفحة."},
  {"warn": "`querySelectorAll` بترجع قايمة مش مصفوفة، فمفيهاش `map` و`filter`. حوّلها بـ`[...list]` أو `Array.from`."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه querySelectorAll؟", "o": ["مصفوفة", "قايمة عناصر مش مصفوفة حقيقية", "أول عنصر", "نص"], "a": 1, "why": "NodeList، ومحتاجة تحويل لاستخدام دوال المصفوفات."},
  {"q": "إزاي تضيف كلاس لعنصر؟", "o": ["el.class = 'x'", "el.classList.add('x')", "el.style.class = 'x'", "el.add('x')"], "a": 1, "why": "`classList.add` هي الطريقة الصحيحة."},
  {"q": "قيمة input بتتقرا من فين؟", "o": ["textContent", "innerHTML", "value", "dataset"], "a": 2, "why": "`value` هي اللي فيها اللي المستخدم كتبه."}
 ]
},
{
 "id": 17, "phase": "الصفحة والأحداث", "min": 13, "video": "",
 "title": "الأحداث: رد فعل على المستخدم",
 "blocks": [
  {"p": "الحدث (event) أي حاجة بتحصل في الصفحة: كليك، كتابة، تحميل، إرسال فورم. `addEventListener` بيربط حدث بدالة بتتنفّذ لما يحصل."},
  {"h": "الربط"},
  {"p": "`element.addEventListener('click', الدالة)`. الدالة بتتنفّذ مع كل حدث، وبتستقبل كائن الحدث اللي فيه تفاصيل: مين اتضغط، فين، وأي عنصر."},
  {"code": "<button id=\"btn\" type=\"button\">اضغط</button>\n<p id=\"out\"></p>", "file": "index.html"},
  {"code": "const btn = document.getElementById('btn');\nbtn.addEventListener('click', () => {\n  document.getElementById('out').textContent = 'اتضغط ✓';\n});", "file": "app.js"},
  {"h": "أحداث مهمة"},
  {"p": "`click` للضغط، `input` لكل تغيير في حقل، `submit` لإرسال فورم، `keydown` للكيبورد، و`DOMContentLoaded` لما الصفحة تخلص تحميل. متستخدمش `onclick` في HTML — الأسلوب ده بيدمج السلوك في الشكل ويصعّب الصيانة."},
  {"code": "document.getElementById('search').addEventListener('input', (e) => {\n  console.log('بتكتب:', e.target.value);\n});", "file": "app.js"},
  {"h": "كائن الحدث"},
  {"p": "`e.target` العنصر اللي حصل عليه الحدث، و`e.preventDefault()` بتمنع السلوك الافتراضي (زي إعادة تحميل الصفحة عند إرسال فورم)."},
  {"code": "document.getElementById('form').addEventListener('submit', (e) => {\n  e.preventDefault();\n  console.log('بنعالج البيانات من غير ما الصفحة تتحمل');\n});", "file": "app.js"},
  {"h": "الفصل بين الدالة والتنفيذ"},
  {"p": "لما تكتب `btn.addEventListener('click', handler)` بتبعت الدالة نفسها. لو كتبت `handler()` بتبقى بتنفّذها فورًا وبتبعت النتيجة (غالبًا `undefined`). الغلطة دي شائعة جدًا."},
  {"code": "function handler() { console.log('اتنفذت'); }\nbtn.addEventListener('click', handler);    // صح\n// btn.addEventListener('click', handler()); // غلط", "file": "app.js"},
  {"h": "التنظيف"},
  {"p": "لو ضفت مستمع لعنصر بيتمسح، أو كررت الإضافة في كل عرض، هتتراكم المستمعات وتتنفّذ أكتر من مرة. استخدم `removeEventListener` أو أضف المستمع مرة واحدة."},
  {"tip": "استخدم تفويض الأحداث: حط المستمع على الأب واستفد من `e.target`، بدل ما تضيف مستمع لكل عنصر في قايمة طويلة."},
  {"warn": "`innerHTML` مع نص من المستخدم في دالة حدث = ثغرة XSS. اكتب بـ`textContent` أو أنشئ عناصر بـ`createElement`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين handler وhandler() في addEventListener؟", "o": ["مفيش فرق", "handler بتبعت الدالة، وhandler() بتنفّذها فورًا", "handler() أسرع", "handler للأحداث بس"], "a": 1, "why": "لازم تبعت الدالة نفسها مش ناتج تنفيذها."},
  {"q": "إيه فايدة e.preventDefault؟", "o": ["بتوقف الكود", "بتمنع السلوك الافتراضي زي إعادة تحميل الفورم", "بتشيل العنصر", "بتلغي الحدث"], "a": 1, "why": "بتمنع السلوك الافتراضي للمتصفح."},
  {"q": "أي حدث بيشتغل مع كل حرف بيتكتب؟", "o": ["click", "submit", "input", "load"], "a": 2, "why": "`input` بيشتغل مع كل تغيير في الحقل."}
 ]
},
{
 "id": 18, "phase": "الصفحة والأحداث", "min": 14, "video": "",
 "title": "التحقق من الفورم خطوة بخطوة",
 "blocks": [
  {"p": "أي فورم محتاج تحقق: الاسم مش فاضي، البريد شكله صح، كلمة السر طويلة كفاية. التحقق في JavaScript بيدي رسالة فورية للمستخدم قبل ما البيانات تتبعت."},
  {"h": "الهيكل"},
  {"p": "فورم فيه حقل لكل قيمة، ومكان للرسالة. نمنع الإرسال الافتراضي، نقرا القيم، نفحص، ونعرض النتيجة."},
  {"code": "<form id=\"signup\" novalidate>\n  <label for=\"email\">البريد</label>\n  <input id=\"email\" type=\"email\" required>\n  <p id=\"msg\" role=\"status\"></p>\n  <button type=\"submit\">سجّل</button>\n</form>", "file": "index.html"},
  {"code": "const form = document.getElementById('signup');\nconst msg = document.getElementById('msg');\n\nform.addEventListener('submit', (e) => {\n  e.preventDefault();\n  const email = document.getElementById('email').value.trim();\n\n  if (!email) {\n    msg.textContent = 'اكتب بريدك الأول.';\n    return;\n  }\n  if (!email.includes('@') || !email.includes('.')) {\n    msg.textContent = 'البريد مش شكله صح.';\n    return;\n  }\n  msg.textContent = 'تمام، بنبعت البيانات…';\n});", "file": "app.js"},
  {"h": "ليه novalidate"},
  {"p": "الخاصية `novalidate` بتوقف رسائل المتصفح الافتراضية، عشان تبقى الرسائل بتاعتك موحّدة وبنفس لغة الموقع. لكن سيب `required` و`type=\"email\"` في HTML — بيفيدوا الوصولية والمتصفح."},
  {"h": "ترتيب الفحص"},
  {"p": "افحص شرط واحد في المرة، وارجع (`return`) بعد أول رسالة. كده المستخدم بيشوف مشكلة واحدة واضحة بدل قايمة أخطاء."},
  {"h": "رسالة مفيدة"},
  {"p": "«خطأ» مش رسالة. «كلمة السر لازم ٨ حروف على الأقل» بتقول للمستخدم يعمل إيه. والرسالة تتحط في عنصر بـ`role=\"status\"` عشان قارئ الشاشة يعلنها."},
  {"code": "msg.textContent = 'كلمة السر لازم ٨ حروف على الأقل.';\nmsg.className = 'formmsg bad';", "file": "app.js"},
  {"h": "التحقق على السيرفر كمان"},
  {"p": "أي تحقق في المتصفح ممكن يتخطى (حد يقفل JavaScript أو يبعت طلب مباشر). التحقق في المتصفح للراحة، والتحقق الحقيقي على السيرفر. الاتنين مطلوبين."},
  {"tip": "استخدم `trim()` قبل أي فحص. مسافة واحدة بتخلي الحقل «مليان» وهو فاضي فعلًا."},
  {"warn": "متعتمدش على `alert` للرسائل. بتوقف الصفحة، وشكلها مش من موقعك، ومابتظهرش لقارئ الشاشة بنفس الوضوح."}
 ],
 "quiz": [
  {"q": "إيه فايدة novalidate على الفورم؟", "o": ["بيلغي التحقق", "بيوقف رسائل المتصفح الافتراضية عشان تعرض رسايلك", "بيسرّع الإرسال", "بيخفي الفورم"], "a": 1, "why": "بتخليك تتحكم في شكل الرسائل."},
  {"q": "ليه بنستخدم trim قبل الفحص؟", "o": ["لتسريع الكود", "عشان المسافات ماتتحسبش قيمة", "لتغيير الحروف", "مش مهم"], "a": 1, "why": "حقل فيه مسافة بس بيبقى فاضي فعلًا."},
  {"q": "هل التحقق في المتصفح كفاية؟", "o": ["أيوه", "لأ، لازم تحقق على السيرفر كمان", "أيوه لو الفورم كبير", "بيختلف حسب المتصفح"], "a": 1, "why": "تحقق المتصفح ممكن يتخطى، والسيرفر هو الحكم."}
 ]
}
]

EX = {
 13: {
  'brief': 'اعمل كائن user فيه name وage، وأضف خاصية city، واطبع «الاسم - السن - المدينة» في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const user = { name: \'بيشوي\', age: 22 };\n    user.city = \'القاهرة\';\n    document.getElementById(\'out\').textContent =\n      user.name + \' - \' + user.age + \' - \' + user.city;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه كائن فيه name وage', 'js': "return /name\\s*:/.test(code)&&/age\\s*:/.test(code);"},
    {'t': 'اتضافت خاصية city', 'js': "return /city/.test(code);"},
    {'t': 'الناتج فيه الاسم والمدينة', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('بيشوي')>-1&&t.indexOf('القاهرة')>-1;"},
  ]},
 14: {
  'brief': 'عندك مصفوفة [10, 20, 30, 40]: استخدم filter للاحتفاظ بالأكبر من 15، وmap لضرب كل عنصر في 2، وreduce لجمع الناتج، واطبعه في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const nums = [10, 20, 30, 40];\n    const total = nums\n      .filter((n) => n > 15)\n      .map((n) => n * 2)\n      .reduce((a, b) => a + b, 0);\n    document.getElementById(\'out\').textContent = total;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه filter وmap وreduce', 'js': "return /filter/.test(code)&&/map/.test(code)&&/reduce/.test(code);"},
    {'t': 'الناتج 180', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='180';"},
  ]},
 15: {
  'brief': 'عندك نص «  html, css, js  »: نظّفه بـtrim، قسّمه بـsplit على الفاصلة، نظّف كل جزء، واطبع الأجزاء مفصولة بـ« | » في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const raw = \'  html, css, js  \';\n    const list = raw.trim().split(\',\').map((t) => t.trim());\n    document.getElementById(\'out\').textContent = list.join(\' | \');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'استخدمت trim وsplit', 'js': "return /trim\\(\\)/.test(code)&&/split/.test(code);"},
    {'t': 'الناتج html | css | js', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='html | css | js';"},
  ]},
 16: {
  'brief': 'عندك قايمة فاضية #list: اعمل عنصر li فيه «درس جديد» وأضفه للقايمة، وغيّر نص #title لـ«قايمة الدروس».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <h2 id="title">عنوان</h2>\n  <ul id="list"></ul>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <h2 id="title">عنوان</h2>\n  <ul id="list"></ul>\n  <script>\n    document.getElementById(\'title\').textContent = \'قايمة الدروس\';\n    const li = document.createElement(\'li\');\n    li.textContent = \'درس جديد\';\n    document.getElementById(\'list\').append(li);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'العنوان اتغير', 'js': "var t=doc.getElementById('title');return !!t&&t.textContent.trim()==='قايمة الدروس';"},
    {'t': 'العنصر اتضاف للقايمة', 'js': "var l=doc.getElementById('list');return !!l&&l.children.length===1&&l.children[0].textContent.trim()==='درس جديد';"},
    {'t': 'استخدمت createElement', 'js': "return /createElement/.test(code);"},
  ]},
 17: {
  'brief': 'عندك زرار #btn: اربط حدث click يغيّر نص #out لـ«اتضغط ✓»، واستخدم addEventListener.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <button id="btn" type="button">اضغط</button>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <button id="btn" type="button">اضغط</button>\n  <p id="out"></p>\n  <script>\n    document.getElementById(\'btn\').addEventListener(\'click\', () => {\n      document.getElementById(\'out\').textContent = \'اتضغط ✓\';\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه addEventListener على click', 'js': "return /addEventListener\\(\\s*'click'/.test(code)||/addEventListener\\(\\s*\"click\"/.test(code);"},
    {'t': 'الكليك بيغير النص', 'js': "var b=doc.getElementById('btn');var o=doc.getElementById('out');if(!b||!o)return false;b.dispatchEvent(new b.ownerDocument.defaultView.Event('click'));return o.textContent.indexOf('اتضغط')>-1;"},
  ]},
 18: {
  'brief': 'اعمل تحقق: لو حقل #email فاضي اطبع «اكتب بريدك» في #msg، ولو مفيش @ اطبع «البريد مش صح»، وإلا «تمام». وامنع إرسال الفورم الافتراضي.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form id="signup"><input id="email" type="email"><button type="submit">سجّل</button></form>\n  <p id="msg"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form id="signup"><input id="email" type="email"><button type="submit">سجّل</button></form>\n  <p id="msg"></p>\n  <script>\n    const form = document.getElementById(\'signup\');\n    const msg = document.getElementById(\'msg\');\n    form.addEventListener(\'submit\', (e) => {\n      e.preventDefault();\n      const email = document.getElementById(\'email\').value.trim();\n      if (!email) { msg.textContent = \'اكتب بريدك\'; return; }\n      if (!email.includes(\'@\')) { msg.textContent = \'البريد مش صح\'; return; }\n      msg.textContent = \'تمام\';\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه preventDefault', 'js': "return /preventDefault/.test(code);"},
    {'t': 'الحقل الفاضي بيطلع رسالة', 'js': "var f=doc.getElementById('signup');var m=doc.getElementById('msg');if(!f||!m)return false;f.dispatchEvent(new f.ownerDocument.defaultView.Event('submit'));return m.textContent.indexOf('اكتب بريدك')>-1;"},
    {'t': 'بريد من غير @ بيطلع رسالة', 'js': "var f=doc.getElementById('signup');var m=doc.getElementById('msg');var i=doc.getElementById('email');if(!f||!m||!i)return false;i.value='test';f.dispatchEvent(new f.ownerDocument.defaultView.Event('submit'));return m.textContent.indexOf('مش صح')>-1;"},
  ]}
}
