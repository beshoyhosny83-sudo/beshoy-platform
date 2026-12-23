# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 37 إلى 42

LESSONS = [
{
 "id": 37, "phase": "الصفحة المتقدمة", "min": 12, "video": "",
 "title": "تفويض الأحداث: مستمع واحد لقايمة كاملة",
 "blocks": [
  {"p": "لو عندك قايمة بعشرين عنصر وعايز ترد على كليك أي واحد، مش محتاج عشرين مستمع. حط مستمع واحد على الأب واستفد من إن الحدث بيطلع لفوق."},
  {"h": "الفكرة"},
  {"p": "الأحداث في المتصفح بتطلع من العنصر اللي اتحصل عليه الحدث لفوق (bubbling) لحد `document`. يعني لو حطيت المستمع على الأب، هتستقبل أحداث كل الأبناء."},
  {"code": "<ul id=\"list\">\n  <li data-id=\"1\">درس ١ <button class=\"del\">حذف</button></li>\n  <li data-id=\"2\">درس ٢ <button class=\"del\">حذف</button></li>\n</ul>", "file": "index.html"},
  {"code": "const list = document.getElementById('list');\n\nlist.addEventListener('click', (e) => {\n  const btn = e.target.closest('.del');\n  if (!btn) return;\n  const li = btn.closest('li');\n  li.remove();\n});", "file": "app.js"},
  {"h": "ليه أحسن"},
  {"p": "١) مستمع واحد بدل عشرين، فالأداء أحسن. ٢) العناصر اللي بتتضاف بعدين بتشتغل من غير ما تضيف لها مستمع. ٣) لما تشيل عنصر، مش محتاج تشيل مستمعه."},
  {"h": "closest هو المفتاح"},
  {"p": "`e.target` ممكن يكون عنصر جوه الزرار (زي أيقونة). `closest` بيطلع لفوق لأقرب أب مطابق، فبتعرف إن الكليك كان جوه الزرار فعلًا. من غيره، الكليك على الأيقونة مش هيشتغل."},
  {"code": "document.querySelector('.menu').addEventListener('click', (e) => {\n  const link = e.target.closest('a');\n  if (!link) return;\n  console.log('هتفتح', link.getAttribute('href'));\n});", "file": "app.js"},
  {"h": "إيقاف الانتشار"},
  {"p": "`e.stopPropagation()` بتمنع الحدث إنه يطلع لفوق. استخدمها بحساب: بتمنع مستمعات الأب من الشغل، وممكن تكسر سلوك متوقع. في تفويض الأحداث غالبًا مش محتاجها."},
  {"code": "btn.addEventListener('click', (e) => {\n  e.stopPropagation();   // الكليك ميروحش للأب\n});", "file": "app.js"},
  {"h": "الاستخدامات"},
  {"p": "قوايم ديناميكية، جداول، قوايم منسدلة، كروت فيها أزرار — أي حاجة بتتكرر أو بتتغير. القاعدة: عناصر كتير بنفس السلوك = مستمع واحد على الأب."},
  {"tip": "استخدم `data-*` لتخزين معرّف العنصر، واقرا `closest('[data-id]').dataset.id` جوه المستمع. كده الكود بيعرف بيشتغل على مين."},
  {"warn": "`e.target` ممكن يكون عنصر جوه اللي بتقصده. دايمًا استخدم `closest` قبل ما تفترض إن الهدف هو العنصر نفسه."}
 ],
 "quiz": [
  {"q": "إيه فايدة تفويض الأحداث؟", "o": ["بيسرّع التحميل", "مستمع واحد بيغطي عناصر كتير حتى اللي بتتضاف بعدين", "بيلغي الحاجة للأحداث", "بيخفي العناصر"], "a": 1, "why": "بيشتغل مع العناصر الديناميكية بمستمع واحد."},
  {"q": "ليه بنستخدم closest جوه المستمع؟", "o": ["للتنسيق", "لأن e.target ممكن يكون عنصر جوه المقصود", "لتسريع الحدث", "لإلغاء الحدث"], "a": 1, "why": "بيطلع لأقرب أب مطابق مهما كان الهدف الداخلي."},
  {"q": "إيه اللي بتعمله stopPropagation؟", "o": ["بتوقف الصفحة", "بتمنع الحدث من الانتشار للأب", "بتشيل المستمع", "بتعيد الحدث"], "a": 1, "why": "بتمنع الـbubbling، وبتحتاج حرص."}
 ]
},
{
 "id": 38, "phase": "الصفحة المتقدمة", "min": 12, "video": "",
 "title": "قراءة الفورم: FormData والقيم",
 "blocks": [
  {"p": "الفورم ممكن يكون فيه عشر حقول. بدل ما تقرا كل واحد لوحده، `FormData` بتجمعهم في خطوة."},
  {"h": "القراءة المباشرة"},
  {"p": "`input.value` بتقرا حقل واحد. لكل حقل في الفورم، وده مناسب لو الحقول قليلة أو محتاج تتحقق من كل واحد على حدة."},
  {"code": "const email = document.getElementById('email').value.trim();\nconst pass = document.getElementById('password').value;", "file": "app.js"},
  {"h": "FormData"},
  {"p": "`new FormData(form)` بتجمع كل الحقول اللي ليها `name`. و`Object.fromEntries(fd)` بتحوّلها لكائن عادي تقدر تشتغل بيه."},
  {"code": "<form id=\"signup\">\n  <input name=\"name\" type=\"text\" required>\n  <input name=\"email\" type=\"email\" required>\n  <input name=\"age\" type=\"number\">\n  <button type=\"submit\">سجّل</button>\n</form>", "file": "index.html"},
  {"code": "document.getElementById('signup').addEventListener('submit', (e) => {\n  e.preventDefault();\n  const data = Object.fromEntries(new FormData(e.target));\n  console.log(data);   // { name: '...', email: '...', age: '22' }\n});", "file": "app.js"},
  {"h": "كل القيم نصوص"},
  {"p": "القيم الجاية من الفورم نصوص دايمًا، حتى لو `type=\"number\"`. حوّلها بـ`Number` قبل الحساب، وافحص `NaN`."},
  {"code": "const age = Number(data.age);\nif (Number.isNaN(age)) {\n  console.log('السن لازم يكون رقم');\n}", "file": "app.js"},
  {"h": "الملفات"},
  {"p": "`FormData` بتنفع كمان لرفع الملفات: `fd.append('file', input.files[0])`. ولو بتبعتها بـ`fetch`، متحددش `Content-Type` — المتصفح بيحدده مع البoundary الصح."},
  {"code": "const fd = new FormData();\nfd.append('file', input.files[0]);\nawait fetch('/upload', { method: 'POST', body: fd });", "file": "app.js"},
  {"h": "إعادة الضبط"},
  {"p": "`form.reset()` بترجّع الحقول لقيمها الافتراضية. مفيدة بعد إرسال ناجح، بس خد بالك: بتمسح كل حاجة، فاستخدمها بعد ما تتأكد إن العملية نجحت."},
  {"tip": "دايمًا حط `name` لكل حقل محتاجه. من غير `name` الحقل مش هيظهر في FormData خالص."},
  {"warn": "متستخدمش `new FormData(form)` مع فورم فيه أزرار ليها `name` — الأزرار هتظهر كقيم. استخدم `type=\"button\"` للأزرار اللي مش للإرسال."}
 ],
 "quiz": [
  {"q": "إيه اللي بتجمعه FormData؟", "o": ["الحقول اللي ليها name", "كل الحقول", "الأزرار بس", "النصوص بس"], "a": 0, "why": "الحقول من غير `name` مش بتظهر."},
  {"q": "إيه نوع قيم الفورم؟", "o": ["أرقام", "نصوص دايمًا", "حسب النوع", "بوليَن"], "a": 1, "why": "حتى `type=number` بيرجع نص، فحوّل بنفسك."},
  {"q": "لما ترفع ملف بـFormData مع fetch، تحدد Content-Type؟", "o": ["أيوه JSON", "لأ، المتصفح بيحدده", "أيوه multipart/form-data يدوي", "مش مهم"], "a": 1, "why": "المتصفح بيحط الـboundary الصح لوحده."}
 ]
},
{
 "id": 39, "phase": "الصفحة المتقدمة", "min": 11, "video": "",
 "title": "sessionStorage و الكوكيز",
 "blocks": [
  {"p": "`localStorage` مش الخيار الوحيد. فيه `sessionStorage` للجلسة الحالية، وكوكيز للبيانات اللي السيرفر محتاج يشوفها."},
  {"h": "sessionStorage"},
  {"p": "نفس واجهة `localStorage` بالظبط، لكن البيانات بتتمسح لما التاب يتقفل. مفيدة لبيانات مؤقتة: خطوات فورم، فلتر اختاره المستخدم في الجلسة دي."},
  {"code": "sessionStorage.setItem('draft', 'نص مسودة');\nconsole.log(sessionStorage.getItem('draft'));", "file": "app.js"},
  {"h": "الكوكيز"},
  {"p": "الكوكيز نصوص صغيرة بتتبعت مع كل طلب للسيرفر. `document.cookie` بتقرا وتكتب، لكن شكلها مش مريح. بتستخدم لما السيرفر محتاج يعرف حاجة عن المستخدم قبل ما يرد."},
  {"code": "document.cookie = 'theme=dark; path=/; max-age=31536000; SameSite=Lax';\nconsole.log(document.cookie);", "file": "app.js"},
  {"p": "الخصائص المهمة: `path=/` تبقى متاحة لكل الموقع، `max-age` مدة البقاء بالثواني، و`SameSite=Lax` حماية من طلبات المواقع التانية. الكوكيز الحساسة (جلسة الدخول) لازم تكون `HttpOnly` و`Secure` — ودي بتتحدد من السيرفر مش من JavaScript."},
  {"h": "المقارنة"},
  {"p": "`localStorage`: بيانات دائمة على الجهاز، حجم أكبر، متاحة لكود الصفحة. `sessionStorage`: نفس الفكرة بس للجلسة. الكوكيز: حجم صغير، بتتبعت مع كل طلب، وممكن تكون محمية من JavaScript."},
  {"h": "إمتى تستخدم إيه"},
  {"p": "وضع ليلي، تقدّم على الجهاز، إعدادات → `localStorage`. مسودة فورم جاري → `sessionStorage`. جلسة دخول يقراها السيرفر → كوكي (أو توكن في نظام مصادقة). أسرار → ولا واحدة من دول."},
  {"tip": "قبل ما تخزن، اسأل: هل البيانات دي محتاجها بعد ما التاب يتقفل؟ لو لأ، `sessionStorage` أنضف وبتنضف لوحدها."},
  {"warn": "قراءة الكوكيز من JavaScript ممكن تتعطل لو الكوكي `HttpOnly`. ودي ميزة أمنية، مش عيب — متحاولش تلتف حولها."}
 ],
 "quiz": [
  {"q": "إيه الفرق الأساسي بين localStorage وsessionStorage؟", "o": ["الحجم", "sessionStorage بتتمسح لما التاب يتقفل", "sessionStorage أسرع", "مفيش فرق"], "a": 1, "why": "البقاء مرتبط بالجلسة."},
  {"q": "إيه اللي بيتبعت مع كل طلب للسيرفر؟", "o": ["localStorage", "sessionStorage", "الكوكيز", "مفيش"], "a": 2, "why": "الكوكيز بتتبعت تلقائيًا مع الطلبات."},
  {"q": "إيه فايدة SameSite في الكوكي؟", "o": ["بيسرّع", "حماية من إرسال الكوكي مع طلبات مواقع تانية", "بيخليها دائمة", "بيخفيها"], "a": 1, "why": "حماية من CSRF جزئيًا."}
 ]
},
{
 "id": 40, "phase": "الصفحة المتقدمة", "min": 12, "video": "",
 "title": "debounce و throttle: تهدئة الأحداث",
 "blocks": [
  {"p": "حدث `input` بيشتغل مع كل حرف، و`scroll` مع كل بكسل. لو كل حدث بيعمل شغل تقيل، الصفحة بتتلخ. `debounce` و`throttle` بيحلّوا ده."},
  {"h": "debounce"},
  {"p": "بتأجّل التنفيذ لحد ما الأحداث توقف لفترة. المستخدم بيكتب: مش بننفّذ غير لما يسكت. مثالي للبحث والتحقق من حقل."},
  {"code": "function debounce(fn, delay = 300) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), delay);\n  };\n}\n\nconst search = debounce((term) => {\n  console.log('بندور على:', term);\n}, 400);\n\ninput.addEventListener('input', (e) => search(e.target.value));", "file": "app.js"},
  {"h": "throttle"},
  {"p": "بتنفّذ مرة كل فترة حتى لو الأحداث مستمرة. مناسبة للـ`scroll` والـ`resize`: تنفيذ كل ٢٠٠ مللي مثلًا بدل كل حدث."},
  {"code": "function throttle(fn, limit = 200) {\n  let waiting = false;\n  return (...args) => {\n    if (waiting) return;\n    fn(...args);\n    waiting = true;\n    setTimeout(() => { waiting = false; }, limit);\n  };\n}\n\nwindow.addEventListener('scroll', throttle(() => {\n  console.log('اتمرر', window.scrollY);\n}, 200));", "file": "app.js"},
  {"h": "الفرق في جملة"},
  {"p": "debounce: «استنى لحد ما يهدى». throttle: «نفّذ مرة كل فترة». الأول للانتهاء، والتاني للاستمرار."},
  {"h": "الاستخدامات"},
  {"p": "debounce: بحث، تحقق من بريد، حفظ تلقائي، حساب حجم. throttle: سكرول، تحريك عناصر، تتبع المؤشر، تحديث تخطيط."},
  {"tip": "لو الحدث بيحصل عشرات المرات في الثانية، فيه شغل مش لازم يتكرر. أضف debounce أو throttle من أول يوم، مش بعد ما الصفحة تتلخ."},
  {"warn": "debounce بيأجّل التنفيذ، فلو المستخدم مستني رد فوري (زي زرار «حفظ») متستخدمهوش. الأزرار لازم تتنفّذ فورًا."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله debounce؟", "o": ["بينفّذ كل حدث", "بيأجّل التنفيذ لحد ما الأحداث تهدى", "بيلغي الحدث", "بيكرر التنفيذ"], "a": 1, "why": "بيستنى فترة سكون قبل التنفيذ."},
  {"q": "إيه الأنسب للـscroll؟", "o": ["debounce", "throttle", "مفيش حاجة", "setInterval دايمًا"], "a": 1, "why": "`throttle` بتنفّذ بمعدل ثابت مع الأحداث المستمرة."},
  {"q": "ينفع debounce على زرار حفظ؟", "o": ["أيوه", "لأ، المستخدم مستني تنفيذ فوري", "أيوه لو بطيء", "مش مهم"], "a": 1, "why": "التأجيل بيحس إن الزرار مش شغال."}
 ]
},
{
 "id": 41, "phase": "التصحيح والتنظيم", "min": 12, "video": "",
 "title": "تصحيح الأخطاء بأدوات المتصفح",
 "blocks": [
  {"p": "المبرمج بيمر على أخطاء كل يوم. الفرق إن المحترف بيلاقيها بسرعة، مش إنه مابيغلطش."},
  {"h": "تبويب Console"},
  {"p": "فيه الأخطاء والتحذيرات و`console.log`. الخطأ الأحمر فيه رسالة ومسار الملف ورقم السطر. اضغط عليه بيوديك للسطر بالظبط."},
  {"h": "أنواع الرسائل"},
  {"p": "`TypeError`: بتستخدم حاجة مش موجودة أو بنوع غلط. `ReferenceError`: متغير مش معرّف. `SyntaxError`: الكود نفسه فيه غلطة. `Network error`: الطلب فشل."},
  {"h": "Breakpoints"},
  {"p": "من تبويب Sources تقدر توقف الكود عند سطر معين، وتشوف قيم المتغيرات في اللحظة دي. أقوى أداة في التصحيح: بدل التخمين، بتشوف الحقيقة."},
  {"code": "function total(items) {\n  debugger;   // هيوقف هنا لو الأدوات مفتوحة\n  return items.reduce((a, b) => a + b, 0);\n}", "file": "app.js"},
  {"h": "تبويب Network"},
  {"p": "بيوريك كل الطلبات: العنوان، الحالة، الوقت، والرد. لو بيانات مش ظاهرة، شوف الطلب: رجع ٤٠٤؟ ٥٠٠؟ الشكل مختلف عن اللي متوقعه؟ ده أسرع تشخيص لمشاكل API."},
  {"h": "طريقة عملية"},
  {"p": "١) اقرا رسالة الخطأ كلها، مش أول كلمة. ٢) روح للسطر المذكور. ٣) اطبع القيم المشكوك فيها قبل السطر. ٤) صغّر المشكلة: عطّل جزء وشوف. ٥) لو مش واضح، اكتب أصغر مثال بيكرر المشكلة."},
  {"h": "رسائل الخطأ مابتفهمش"},
  {"p": "`Cannot read properties of undefined (reading 'x')` معناها: الحاجة اللي قبل `.x` مش موجودة. دوّر على مصدرها الأول، مش على `.x`."},
  {"tip": "استخدم `console.table` للمصفوفات و`console.time('name')` و`console.timeEnd('name')` لقياس سرعة جزء من الكود."},
  {"warn": "متسيبش `console.log` في الكود النهائي بكميات كبيرة. بطّأ الصفحة شوية، وبيكشف تفاصيل داخلية للمستخدم."}
 ],
 "quiz": [
  {"q": "إيه نوع الخطأ لما تقرا خاصية من undefined؟", "o": ["SyntaxError", "TypeError", "ReferenceError", "NetworkError"], "a": 1, "why": "`TypeError` لأن النوع مش متوقع."},
  {"q": "إيه فايدة breakpoints؟", "o": ["بتسرّع الكود", "بتوقف التنفيذ عند سطر وتشوف القيم", "بتشيل الأخطاء", "بتنشر الكود"], "a": 1, "why": "بتمكّنك من رؤية الحالة الحقيقية في لحظة معينة."},
  {"q": "فين تشوف حالة الطلبات والردود؟", "o": ["Console", "Sources", "Network", "Elements"], "a": 2, "why": "تبويب Network بيوريك كل طلب ورده."}
 ]
},
{
 "id": 42, "phase": "التصحيح والتنظيم", "min": 13, "video": "",
 "title": "تنظيم المشروع: ملفات ودوال",
 "blocks": [
  {"p": "مشروع JavaScript صغير بيبقى ملف واحد. لما يكبر، الملف الواحد بيبقى صعب. التنظيم بيخلي التعديل آمن والقراءة أسهل."},
  {"h": "تقسيم الملفات"},
  {"p": "افصل حسب المسؤولية: `storage.js` للتخزين، `api.js` للطلبات، `ui.js` للعرض، و`app.js` بيربط الكل. كل ملف بيعمل حاجة واحدة."},
  {"code": "// storage.js\nexport function save(key, value) {\n  localStorage.setItem(key, JSON.stringify(value));\n}\nexport function load(key, fallback = null) {\n  try {\n    return JSON.parse(localStorage.getItem(key)) ?? fallback;\n  } catch (e) {\n    return fallback;\n  }\n}", "file": "storage.js"},
  {"code": "// app.js\nimport { save, load } from './storage.js';\n\nconst lessons = load('lessons', []);\nlessons.push({ id: 1, title: 'المتغيرات' });\nsave('lessons', lessons);", "file": "app.js"},
  {"h": "ES modules"},
  {"p": "`export` بتصدّر دالة أو قيمة، و`import` بتجيبها. في HTML لازم السكربت يكون `type=\"module\"`. والمتصفح بيحمّل الملفات دي مرة واحدة ويعمل كاش لها."},
  {"code": "<script type=\"module\" src=\"app.js\"></script>", "file": "index.html"},
  {"h": "الدوال الصغيرة"},
  {"p": "الدالة اللي بتعمل حاجة واحدة بتتقرا وب تتختبر وتتصلح أسهل. لو الدالة بقت أطول من شاشة، فيها أكتر من مسؤولية — قسّمها."},
  {"h": "أسماء وتنظيم"},
  {"p": "الأسماء بتقول النية: `renderLessons` أوضح من `draw`. والمتغيرات في أعلى نطاقها. والثوابت في مكان واحد في أول الملف."},
  {"h": "التعليقات"},
  {"p": "علّق على «ليه»، مش «إيه». الكود بيقول إيه اللي بيحصل؛ التعليق بيقول ليه اخترت الحل ده، أو ليه فيه حالة خاصة. التعليق اللي بيكرر الكود بيبقى ضوضاء."},
  {"tip": "لو لقيت نفسك بتنسخ كود من ملف لملف، ده مكان دالة مشتركة. التكرار بيبقى مشكلة أول ما تحتاج تعدّل."},
  {"warn": "`type=\"module\"` بيشتغل بقيود أمان (CORS) — لازم تفتح الصفحة من سيرفر، مش من ملف مباشر على الجهاز."}
 ],
 "quiz": [
  {"q": "إيه فايدة export وimport؟", "o": ["بتسرّع", "بتقسم الكود لملفات وتشارك الدوال", "بتخفي الكود", "بتلغي الحاجة للسكربت"], "a": 1, "why": "وحدات بتشارك الكود بين الملفات."},
  {"q": "إيه نوع السكربت المطلوب للموديولات؟", "o": ["text/javascript", "module", "defer", "async"], "a": 1, "why": "`type=\"module\"` مطلوب."},
  {"q": "التعليق المفيد بيقول إيه؟", "o": ["إيه اللي الكود بيعمله", "ليه اتعمل كده", "اسم المبرمج", "تاريخ التعديل"], "a": 1, "why": "الكود بيوضّح «إيه»، والتعليق يوضّح «ليه»."}
 ]
}
]

EX = {
 37: {
  'brief': 'اعمل تفويض أحداث: مستمع واحد على #list يمسك الكليك على .del ويشيل أقرب li، واستخدم closest.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list">\n    <li>أ <button class="del">حذف</button></li>\n    <li>ب <button class="del">حذف</button></li>\n  </ul>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list">\n    <li>أ <button class="del">حذف</button></li>\n    <li>ب <button class="del">حذف</button></li>\n  </ul>\n  <script>\n    document.getElementById(\'list\').addEventListener(\'click\', (e) => {\n      const btn = e.target.closest(\'.del\');\n      if (!btn) return;\n      btn.closest(\'li\').remove();\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مستمع على الأب #list', 'js': "return /getElementById\\('list'\\)\\.addEventListener|#list/.test(code);"},
    {'t': 'فيه closest', 'js': "return /closest/.test(code);"},
    {'t': 'الكليك بيشيل العنصر', 'js': "var l=doc.getElementById('list');var b=doc.querySelector('.del');if(!l||!b)return false;var w=doc.defaultView;b.dispatchEvent(new w.Event('click',{bubbles:true}));return l.children.length===1;"},
  ]},
 38: {
  'brief': 'على submit للفورم، امنع الافتراضي، واقرا القيم بـFormData وObject.fromEntries، واطبع الاسم في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form id="f"><input name="name" value="بيشوي"><button type="submit">تم</button></form>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form id="f"><input name="name" value="بيشوي"><button type="submit">تم</button></form>\n  <p id="out"></p>\n  <script>\n    const form = document.getElementById(\'f\');\n    form.addEventListener(\'submit\', (e) => {\n      e.preventDefault();\n      const data = Object.fromEntries(new FormData(form));\n      document.getElementById(\'out\').textContent = data.name;\n    });\n    form.dispatchEvent(new Event(\'submit\'));\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه FormData وObject.fromEntries', 'js': "return /new\\s+FormData/.test(code)&&/Object\\.fromEntries/.test(code);"},
    {'t': 'فيه preventDefault', 'js': "return /preventDefault/.test(code);"},
    {'t': 'الناتج فيه الاسم', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('بيشوي')>-1;"},
  ]},
 39: {
  'brief': 'احفظ في sessionStorage مفتاح «draft» بالقيمة «مسودة»، واقراها، واحفظ كوكي theme=dark بـpath=/، واطبع قيمة المسودة في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    sessionStorage.setItem(\'draft\', \'مسودة\');\n    document.cookie = \'theme=dark; path=/; SameSite=Lax\';\n    document.getElementById(\'out\').textContent = sessionStorage.getItem(\'draft\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه sessionStorage', 'js': "return /sessionStorage\\.setItem/.test(code);"},
    {'t': 'فيه كوكي theme', 'js': "return /document\\.cookie/.test(code)&&/theme=dark/.test(code);"},
    {'t': 'الناتج «مسودة»', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='مسودة';"},
  ]},
 40: {
  'brief': 'اكتب دالة debounce بترجع دالة مؤجلة بـsetTimeout وclearTimeout، واستخدمها على حدث input في حقل، وحدّث #out بالنص بعد التأجيل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <input id="q" type="text">\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <input id="q" type="text">\n  <p id="out"></p>\n  <script>\n    function debounce(fn, delay = 300) {\n      let timer;\n      return (...args) => {\n        clearTimeout(timer);\n        timer = setTimeout(() => fn(...args), delay);\n      };\n    }\n    const q = document.getElementById(\'q\');\n    const show = debounce((v) => {\n      document.getElementById(\'out\').textContent = v;\n    }, 50);\n    q.addEventListener(\'input\', (e) => show(e.target.value));\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه clearTimeout وsetTimeout', 'js': "return /clearTimeout/.test(code)&&/setTimeout/.test(code);"},
    {'t': 'فيه addEventListener على input', 'js': "return /addEventListener\\(\\s*'input'/.test(code);"},
  ]},
 41: {
  'brief': 'عندك مصفوفة دروس: استخدم console.table لعرضها، واطبع عددها في #out، وقيّم سرعة حلقة بـconsole.time وconsole.timeEnd.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const lessons = [{ title: \'أ\' }, { title: \'ب\' }];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const lessons = [{ title: \'أ\' }, { title: \'ب\' }];\n    console.table(lessons);\n    console.time(\'loop\');\n    for (let i = 0; i < 1000; i++) { /* شغل */ }\n    console.timeEnd(\'loop\');\n    document.getElementById(\'out\').textContent = lessons.length;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه console.table', 'js': "return /console\\.table/.test(code);"},
    {'t': 'فيه console.time وtimeEnd', 'js': "return /console\\.time\\(/.test(code)&&/console\\.timeEnd/.test(code);"},
    {'t': 'الناتج 2', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='2';"},
  ]},
 42: {
  'brief': 'اكتب دالتين مساعدتين: save(key, value) بتحول لـJSON وتخزن، وload(key, fallback) بترجع القيمة أو الافتراضي، واستخدمهم في تخزين مصفوفة وقراءتها وطباعة طولها في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function save(key, value) {\n      localStorage.setItem(key, JSON.stringify(value));\n    }\n    function load(key, fallback = null) {\n      try {\n        return JSON.parse(localStorage.getItem(key)) ?? fallback;\n      } catch (e) {\n        return fallback;\n      }\n    }\n    save(\'lessons\', [1, 2, 3]);\n    document.getElementById(\'out\').textContent = load(\'lessons\', []).length;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالتين save وload', 'js': "return /function\\s+save/.test(code)&&/function\\s+load/.test(code);"},
    {'t': 'فيه JSON.stringify وJSON.parse', 'js': "return /JSON\\.stringify/.test(code)&&/JSON\\.parse/.test(code);"},
    {'t': 'الناتج 3', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='3';"},
  ]}
}
