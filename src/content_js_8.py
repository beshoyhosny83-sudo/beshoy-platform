# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 43 إلى 48

LESSONS = [
{
 "id": 43, "phase": "بناء الواجهات", "min": 13, "video": "",
 "title": "دالة تبني كارت من بيانات",
 "blocks": [
  {"p": "أي قايمة في أي موقع بتتعرض بنفس الشكل مع بيانات مختلفة. الحل: دالة بتاخد بيانات وبترجع عنصر جاهز، وتستخدمها في حلقة."},
  {"h": "الفكرة"},
  {"p": "دالة `createCard(item)` بتبني عنصر، تحط فيه القيم، وبترجعه. وبعدين `map` على المصفوفة و`append` للنتيجة."},
  {"code": "function createCard(lesson) {\n  const card = document.createElement('article');\n  card.className = 'card';\n  card.dataset.id = lesson.id;\n\n  const title = document.createElement('h3');\n  title.textContent = lesson.title;\n\n  const meta = document.createElement('p');\n  meta.className = 'card__meta';\n  meta.textContent = lesson.done ? 'خلصت ✓' : 'لسه';\n\n  card.append(title, meta);\n  return card;\n}", "file": "app.js"},
  {"code": "const list = document.getElementById('list');\nlist.textContent = '';\nlessons.map(createCard).forEach((card) => list.append(card));", "file": "app.js"},
  {"h": "ليه createElement مش innerHTML"},
  {"p": "`createElement` + `textContent` آمن: النص بيتكتب كنص، ومش بيتفسّر كHTML. لو البيانات جاية من مستخدم، `innerHTML` بتبقى ثغرة. وكمان `createElement` بيخليك تربط أحداث بسهولة."},
  {"h": "تفريغ القايمة"},
  {"p": "قبل ما تعرض قايمة جديدة، فرّغ القديمة: `list.textContent = ''` أو `list.replaceChildren()`. من غير التفريغ، العناصر بتتراكم مع كل تحديث."},
  {"code": "function render(lessons) {\n  const list = document.getElementById('list');\n  list.replaceChildren(...lessons.map(createCard));\n}", "file": "app.js"},
  {"h": "حالة فاضية"},
  {"p": "لو المصفوفة فاضية، اعرض رسالة بدل صندوق فاضي: «مفيش دروس هنا لسه». الحالة الفاضية جزء من التصميم مش استثناء."},
  {"code": "if (!lessons.length) {\n  list.textContent = 'مفيش دروس هنا لسه.';\n  return;\n}", "file": "app.js"},
  {"h": "نفس الدالة لكل مكان"},
  {"p": "نفس الدالة بتستخدمها في الصفحة الرئيسية وصفحة الكورس وصفحة البحث. الفايدة إن أي تعديل في شكل الكارت بيحصل في مكان واحد."},
  {"tip": "خلي دالة البناء تاخد البيانات وبس، ومتقراش من `localStorage` جواها. الفصل ده بيخليها قابلة للاستخدام في أي مكان."},
  {"warn": "لو بتضيف مستمع حدث لكل كارت، عدد المستمعات بيكبر مع كل إعادة عرض. استخدم تفويض الأحداث على الحاوية."}
 ],
 "quiz": [
  {"q": "ليه createElement أأمن من innerHTML؟", "o": ["أسرع", "النص بيتكتب كنص مش HTML", "بيشتغل في المتصفحات القديمة", "بيوفر ذاكرة"], "a": 1, "why": "مفيش تفسير لHTML، فمفيش XSS من النص."},
  {"q": "إيه اللي لازم تعمله قبل عرض قايمة جديدة؟", "o": ["تفريغ الحاوية", "تضيف فوق القديم", "تعمل reload", "تحذف الصفحة"], "a": 0, "why": "من غير التفريغ العناصر بتتراكم."},
  {"q": "إيه أفضل مكان لقراءة البيانات في التصميم؟", "o": ["جوه دالة البناء", "بره الدالة، والدالة تاخدها كمعامل", "في HTML", "في CSS"], "a": 1, "why": "الفصل بيخلي الدالة قابلة لإعادة الاستخدام والاختبار."}
 ]
},
{
 "id": 44, "phase": "بناء الواجهات", "min": 13, "video": "",
 "title": "تبويبات ومودال: تغيير الحالة",
 "blocks": [
  {"p": "التبويبات والمودال مش صفحات جديدة، هي حالات في نفس الصفحة: جزء ظاهر وجزء مخفي. التحكم فيها بـclass واحد."},
  {"h": "التبويبات"},
  {"p": "كل زرار ليه `data-tab`، وكل قسم ليه `id`. عند الكليك: نشيل الكلاس النشط من الكل، ونحطه على المختار، ونخفي كل الأقسام ونظهر قسم واحد."},
  {"code": "<div class=\"tabs\">\n  <button class=\"tab is-active\" data-tab=\"html\">HTML</button>\n  <button class=\"tab\" data-tab=\"css\">CSS</button>\n</div>\n<section id=\"html\" class=\"panel is-active\">محتوى HTML</section>\n<section id=\"css\" class=\"panel\">محتوى CSS</section>", "file": "index.html"},
  {"code": "document.querySelectorAll('.tab').forEach((tab) => {\n  tab.addEventListener('click', () => {\n    document.querySelectorAll('.tab').forEach((t) => t.classList.remove('is-active'));\n    document.querySelectorAll('.panel').forEach((p) => p.classList.remove('is-active'));\n    tab.classList.add('is-active');\n    document.getElementById(tab.dataset.tab).classList.add('is-active');\n  });\n});", "file": "app.js"},
  {"h": "المودال"},
  {"p": "صندوق مخفي بيظهر لما تدوس زرار. الحالة كلها في كلاس على الحاوية. مهم: المودال لازم يتقفل بـEsc، وبالكليك على الخلفية، وبزرار إغلاق واضح."},
  {"code": "function openModal(id) {\n  const m = document.getElementById(id);\n  m.classList.add('is-open');\n  m.querySelector('.modal__close').focus();\n}\nfunction closeModal(m) {\n  m.classList.remove('is-open');\n}", "file": "app.js"},
  {"code": "document.addEventListener('keydown', (e) => {\n  if (e.key === 'Escape') {\n    document.querySelectorAll('.modal.is-open').forEach(closeModal);\n  }\n});", "file": "app.js"},
  {"h": "الحالة في مكان واحد"},
  {"p": "بدل ما توزّع `style.display = 'block'` في الكود، خلي الحالة كلها في كلاس (`is-open`, `is-active`). التنسيق في CSS، والمنطق في JavaScript. ده بيمنع تعارضات غريبة."},
  {"h": "الوصولية"},
  {"p": "الزرار يبقى `button` مش `div`. والمودال يبقى `role=\"dialog\"` و`aria-modal=\"true\"`. ورجّع التركيز للزرار اللي فتحه بعد الإغلاق. الحاجات دي بتخلي الكيبورد وقارئ الشاشة يشتغلوا."},
  {"tip": "سمّ الكلاسات بحسب المعنى (`is-active`) مش الشكل (`bg-gold`). لو غيّرت التصميم، الأسماء تفضل صح."},
  {"warn": "متعتمدش على `:hover` لفتح تبويب أو مودال. الموبايل مفيش فيه hover، والمستخدم مش هيعرف إن فيه حاجة مخفية."}
 ],
 "quiz": [
  {"q": "إيه أفضل طريقة للحالة؟", "o": ["style مباشر على كل عنصر", "كلاس واحد بيتضاف ويتشال", "متغيرات عالمية بس", "تغيير HTML"], "a": 1, "why": "الحالة في كلاس، والتنسيق في CSS."},
  {"q": "إيه اللي لازم يقفل المودال؟", "o": ["Esc والخلفية وزرار إغلاق", "زرار الإغلاق بس", "تحميل الصفحة", "مفيش"], "a": 0, "why": "تلات طرق متوقعة للمستخدم."},
  {"q": "ليه الزرار يبقى button مش div؟", "o": ["أسرع", "عشان الكيبورد وقارئ الشاشة", "عشان الشكل", "مش مهم"], "a": 1, "why": "`button` بيشتغل تلقائيًا مع الكيبورد والأدوات المساعدة."}
 ]
},
{
 "id": 45, "phase": "بناء الواجهات", "min": 12, "video": "",
 "title": "حالات الواجهة: تحميل ونجاح وخطأ",
 "blocks": [
  {"p": "أي عملية بتاخد وقت محتاجة أربع حالات واضحة: بتحمّل، نجحت، فشلت، ومفيش بيانات. نسيان أي واحدة بيخلي المستخدم قدام شاشة فاضية مش فاهم فيها إيه."},
  {"h": "الحالات الأربع"},
  {"p": "١) تحميل: رسالة أو شكل بيحمّل. ٢) نجاح: البيانات ظاهرة. ٣) فشل: رسالة واضحة وزرار «جرّب تاني». ٤) فاضي: «مفيش حاجة هنا» بدل مساحة فاضية."},
  {"code": "function showLoading(on) {\n  document.getElementById('loading').hidden = !on;\n}\nfunction showError(msg) {\n  const el = document.getElementById('error');\n  el.textContent = msg;\n  el.hidden = !msg;\n}", "file": "app.js"},
  {"h": "الترتيب الصح"},
  {"p": "قبل الطلب: شغّل التحميل، وامسح رسالة الخطأ القديمة. بعد النجاح: خفّ التحميل واعرض البيانات. بعد الفشل: خفّ التحميل واعرض رسالة، وسيب البيانات القديمة لو موجودة."},
  {"code": "async function load() {\n  showLoading(true);\n  showError('');\n  try {\n    const data = await getLessons();\n    render(data);\n  } catch (e) {\n    showError('مش قادرين نجيب البيانات. جرّب تاني.');\n  } finally {\n    showLoading(false);\n  }\n}", "file": "app.js"},
  {"h": "رسائل مفيدة"},
  {"p": "«حصل خطأ» مش رسالة. «مش قادرين نجيب الدروس، اتأكد من النت وجرّب تاني» بتقول للمستخدم يعمل إيه. ولو فيه سبب معروف (زي مش مسجّل دخول)، قوله."},
  {"h": "الزرار المعطّل"},
  {"p": "لو العملية بتتبعت مرة واحدة (زي الدفع)، عطّل الزرار لحد ما تخلص. ده بيمنع الإرسال المكرر، وبيدي إحساس إن فيه حاجة بتحصل."},
  {"code": "btn.disabled = true;\ntry {\n  await submit(data);\n  msg.textContent = 'تم ✓';\n} finally {\n  btn.disabled = false;\n}", "file": "app.js"},
  {"h": "قرّاء الشاشة"},
  {"p": "حط الرسائل في عنصر بـ`role=\"status\"` أو `aria-live=\"polite\"` عشان تتعلن تلقائيًا. من غير كده، المستخدم الكفيف مش عارف إن فيه رسالة ظهرت."},
  {"tip": "اختبر الحالة الفاشلة قبل الناجحة. اقطع الشبكة من أدوات المطور وشوف الشكل — أغلب المواقع بتنسى الحالة دي."},
  {"warn": "متعرضش تفاصيل تقنية للمستخدم زي مسار ملف أو رمز خطأ داخلي. اكتب رسالة بشرية، وسجّل التفاصيل في الكونسول."}
 ],
 "quiz": [
  {"q": "إيه الحالات الأربع لأي تحميل بيانات؟", "o": ["تحميل ونجاح وفشل وفاضي", "نجاح وفشل بس", "تحميل ونجاح", "فاضي ونجاح"], "a": 0, "why": "كل حالة محتاجة عرض واضح."},
  {"q": "إيه فايدة تعطيل الزرار وقت الإرسال؟", "o": ["شكل أحسن", "منع الإرسال المكرر", "تسريع الطلب", "تقليل البيانات"], "a": 1, "why": "المستخدم بيدوس كذا مرة لو الزرار شغال."},
  {"q": "إيه اللي بيعلن الرسائل لقارئ الشاشة؟", "o": ["role=status / aria-live", "class=red", "id=msg", "style=display"], "a": 0, "why": "الخصائص دي بتخلي الرسالة تتعلن تلقائيًا."}
 ]
},
{
 "id": 46, "phase": "بناء الواجهات", "min": 12, "video": "",
 "title": "الوصولية في JavaScript",
 "blocks": [
  {"p": "الوصولية مش حاجة إضافية، هي إن الموقع ينفع لناس كلها: مستخدمي الكيبورد، وقارئ الشاشة، وأصحاب الحساسية للحركة."},
  {"h": "التركيز"},
  {"p": "لما تفتح مودال أو تنقل بين تبويبات، انقل التركيز للمكان الجديد: `element.focus()`. ولما تقفل، رجّع التركيز للزرار اللي فتحه. من غير كده، المستخدم الكفيف بيتوه في الصفحة."},
  {"code": "function openMenu() {\n  menu.hidden = false;\n  menu.querySelector('a').focus();\n}\nfunction closeMenu() {\n  menu.hidden = true;\n  openBtn.focus();\n}", "file": "app.js"},
  {"h": "الكيبورد"},
  {"p": "أي حاجة بتتعمل بالماوس لازم تتعمل بالكيبورد. لو الزرار `div` مع `onclick`، مش هيتنقل له بالـTab. استخدم `button` و`a` و`input` الأصلية، وهي بتشتغل تلقائيًا."},
  {"code": "<button class=\"btn\" type=\"button\">افتح</button>\n<!-- مش -->\n<div class=\"btn\" onclick=\"open()\">افتح</div>", "file": "index.html"},
  {"h": "aria-live"},
  {"p": "لو بتحدّث جزء من الصفحة من غير تنقّل (نتيجة بحث، رسالة نجاح)، حطه في عنصر `aria-live=\"polite\"` عشان قارئ الشاشة يعلن التغيير."},
  {"code": "<p id=\"status\" role=\"status\" aria-live=\"polite\"></p>", "file": "index.html"},
  {"h": "الحركة"},
  {"p": "احترم إعداد المستخدم بـ`prefers-reduced-motion` في CSS. ولو الحركة بتعملها JavaScript، افحص الإعداد بـ`matchMedia` وقلّل الحركة."},
  {"code": "const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;\nif (!reduce) animate();", "file": "app.js"},
  {"h": "الصور والنصوص البديلة"},
  {"p": "لو بتضيف صور من JavaScript، حط `alt` وصفي. ولو الصورة زخرفية، `alt=\"\"`. ولو بتضيف زرار أيقونة من غير نص، حط `aria-label`."},
  {"code": "const img = document.createElement('img');\nimg.src = 'cover.jpg';\nimg.alt = 'غلاف الدرس: المتغيرات';", "file": "app.js"},
  {"tip": "جرّب تستخدم الصفحة بالكيبورد بس: Tab وEnter وEsc. لو وقفت في مكان، يبقى فيه مشكلة وصولية."},
  {"warn": "`display: none` بيخفي من قارئ الشاشة كمان. لو عايز تخفي بصريًا وتسيبها للقارئ، استخدم كلاس «sr-only» مش `display: none`."}
 ],
 "quiz": [
  {"q": "إيه اللي لازم يحصل بعد إغلاق مودال؟", "o": ["تحميل الصفحة", "رجوع التركيز للزرار اللي فتحه", "مسح الصفحة", "مفيش"], "a": 1, "why": "التركيز لازم يرجع لمكانه المنطقي."},
  {"q": "إيه فايدة aria-live؟", "o": ["بتغير اللون", "بتعلن تغيير المحتوى لقارئ الشاشة", "بتسرّع", "بتخفي"], "a": 1, "why": "إعلان تلقائي للتحديثات."},
  {"q": "ليه الزرار يبقى button مش div بـonclick؟", "o": ["أسرع", "عشان يشتغل بالكيبورد وقارئ الشاشة تلقائيًا", "عشان الشكل", "مش مهم"], "a": 1, "why": "العناصر الأصلية بتدي سلوك الوصولية مجانًا."}
 ]
},
{
 "id": 47, "phase": "بناء الواجهات", "min": 12, "video": "",
 "title": "أداء الواجهة: شغل أقل ونتیجه أسرع",
 "blocks": [
  {"p": "الصفحة البطيئة بتضايق المستخدم وتضر السيو. أغلب البطء مش من JavaScript نفسها، بل من شغل متكرر مش لازم."},
  {"h": "قلّل التعديل على DOM"},
  {"p": "كل تعديل بيخلي المتصفح يعيد حساب التخطيط. بدل ما تضيف عنصر عنصر، ابني كل حاجة مرة واحدة وحطها في الآخر."},
  {"code": "// بطيء: تعديل لكل عنصر\nitems.forEach((t) => list.append(makeItem(t)));\n\n// أسرع: بناء مرة واحدة\nconst frag = document.createDocumentFragment();\nitems.forEach((t) => frag.append(makeItem(t)));\nlist.append(frag);", "file": "app.js"},
  {"h": "اقرا بعدين اكتب"},
  {"p": "لو بتقرا `offsetHeight` أو `getBoundingClientRect` جوه حلقة بتعدّل فيها الـDOM، المتصفح بيعيد الحساب كل مرة. اجمع القراءات الأول، بعدين نفّذ التعديلات."},
  {"h": "أجّل الشغل التقيل"},
  {"p": "حسابات تقيلة على `scroll` أو `input` بتوقف الصفحة. استخدم `debounce`/`throttle`، أو `requestAnimationFrame` للحركات."},
  {"code": "let ticking = false;\nwindow.addEventListener('scroll', () => {\n  if (ticking) return;\n  ticking = true;\n  requestAnimationFrame(() => {\n    update();\n    ticking = false;\n  });\n});", "file": "app.js"},
  {"h": "متعملش شغل مش مستخدم"},
  {"p": "متبنيش قسم مش ظاهر، ومتحمّلش صورة مش في الشاشة (`loading=\"lazy\"`)، ومتشغّلش طلب مع كل حرف (`debounce`). الشغل اللي المستخدم مش شايفه هو اللي بيبطّأ اللي شايفه."},
  {"h": "القياس"},
  {"p": "استخدم `console.time` و`performance.now()` لقياس الأجزاء، وتبويب Performance في أدوات المطور لرؤية الشغل الفعلي. متحسّنش من غير قياس، ممكن تحسّن حاجة مش مؤثرة."},
  {"code": "const t0 = performance.now();\nrender(data);\nconsole.log('الرسم خد', (performance.now() - t0).toFixed(1), 'مللي');", "file": "app.js"},
  {"tip": "لو الصفحة بطيئة، شوف الأول حجم الصور والخطوط. غالبًا المشكلة هناك مش في الكود."},
  {"warn": "متعملش تحسين مبكر لكل حاجة. قِس الأول، وحسّن اللي بيبان في القياس. التحسين الأعمى بيصعّب الكود من غير فايدة."}
 ],
 "quiz": [
  {"q": "إيه فايدة DocumentFragment؟", "o": ["بيحفظ البيانات", "بيجمّع التعديلات ويدخلها مرة واحدة", "بيسرّع الشبكة", "بيخفي العناصر"], "a": 1, "why": "بيقلل عمليات إعادة التخطيط."},
  {"q": "إمتى تستخدم requestAnimationFrame؟", "o": ["للطلبات", "للحركات والتحديثات المرتبطة بالرسم", "للتخزين", "للمصادقة"], "a": 1, "why": "بيربط الشغل بمعدل رسم الشاشة."},
  {"q": "ليه بنقيس قبل التحسين؟", "o": ["عشان الكود يبقى أطول", "عشان نحسّن الجزء المؤثر فعلًا", "مش لازم", "عشان السيو"], "a": 1, "why": "التحسين بلا قياس ممكن يضيع وقت على حاجة مش مؤثرة."}
 ]
},
{
 "id": 48, "phase": "بناء الواجهات", "min": 12, "video": "",
 "title": "قايمة مراجعة قبل ما تسلّم أي كود",
 "blocks": [
  {"p": "المراجعة النهائية هي الفرق بين كود بيشتغل على جهازك وكود بيشتغل عند الناس. القايمة دي بتوفر وقت كبير."},
  {"h": "١) الوظيفة"},
  {"p": "كل زرار بيعمل حاجة؟ كل لينك بيروح مكان موجود؟ الفورم بيبعت صح؟ الرسائل بتظهر في الحالات الصح؟ جرّب السيناريو الكامل من الأول للآخر، مش الأجزاء بس."},
  {"h": "٢) الحالات"},
  {"p": "جرّب: بيانات فاضية، بيانات كبيرة، شبكة مقطوعة، إدخال غلط، ضغط الزرار مرتين بسرعة، والرجوع للصفحة بعد وقت. الحالات دي هي اللي بتكسر المواقع."},
  {"h": "٣) الأخطاء في الكونسول"},
  {"p": "افتح الكونسول وتأكد إنه فاضي من الأخطاء الحمراء. أي خطأ، حتى لو الصفحة شغالة، معناه إن فيه حاجة مش صح وهتظهر في حالة تانية."},
  {"h": "٤) الموبايل"},
  {"p": "جرّب على عرض ٣٦٠: مفيش سكرول أفقي، الأزرار سهلة اللمس، النص مقروء، والمودال مش طالع بره الشاشة."},
  {"h": "٥) الوصولية"},
  {"p": "Tab بيمشي على كل حاجة تفاعلية، التركيز واضح، الصور ليها `alt`، والأزرار `button` مش `div`. وجرّب Esc يقفل أي حاجة مفتوحة."},
  {"h": "٦) الكود"},
  {"p": "مفيش `console.log` زيادة، مفيش كود متعلّق (commented out)، الأسماء واضحة، والدوال صغيرة. وكل `catch` بيعمل حاجة."},
  {"code": "// قبل التسليم: ابحث في الملفات عن\n// console.log(\n// debugger\n// alert(\n// وأي كود متعلّق", "file": "app.js"},
  {"h": "٧) البيانات"},
  {"p": "مفيش بيانات حساسة في الكود، مفيش توكن مكتوب، ومفيش مفاتيح في الملفات اللي بتتنشر. والتحقق موجود في المتصفح وعلى السيرفر."},
  {"tip": "خلي القايمة دي عادة. عشر دقايق مراجعة بيوفروا ساعات دعم وإحراج."},
  {"warn": "«شغال عندي» مش اختبار. جرّب في تاب جديد، وبعد مسح التخزين، وعلى متصفح تاني."}
 ],
 "quiz": [
  {"q": "ليه نجرّب ببيانات فاضية؟", "o": ["لأنها أسرع", "لأن الحالة الفاضية من أكتر الحالات اللي بتكسر الواجهات", "مش مهمة", "لتوفير الوقت"], "a": 1, "why": "الحالة الفاضية لازم تتعرض برسالة واضحة."},
  {"q": "أي خطأ في الكونسول لازم يتصلح؟", "o": ["الأحمر بس", "أي خطأ، حتى لو الصفحة شغالة", "مفيش لازم", "أخطاء الشبكة بس"], "a": 1, "why": "الخطأ معناه حالة مش متعالجة."},
  {"q": "إيه اللي لازم يتشال قبل التسليم؟", "o": ["التعليقات كلها", "console.log وdebugger والكود المتعطّل", "الدوال", "الكلاسات"], "a": 1, "why": "ضوضاء ومعلومات داخلية مش مكانها الإنتاج."}
 ]
}
]

EX = {
 43: {
  'brief': 'اعمل دالة createCard بتاخد كائن فيه title وdone وبترجع عنصر article فيه h3 بالعنوان وp بحالة الإنجاز، واستخدمها لعرض مصفوفة في #list.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="list"></div>\n  <script>\n    const lessons = [{ title: \'المتغيرات\', done: true }, { title: \'الشروط\', done: false }];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="list"></div>\n  <script>\n    const lessons = [{ title: \'المتغيرات\', done: true }, { title: \'الشروط\', done: false }];\n    function createCard(lesson) {\n      const card = document.createElement(\'article\');\n      const title = document.createElement(\'h3\');\n      title.textContent = lesson.title;\n      const meta = document.createElement(\'p\');\n      meta.textContent = lesson.done ? \'خلصت\' : \'لسه\';\n      card.append(title, meta);\n      return card;\n    }\n    const list = document.getElementById(\'list\');\n    list.replaceChildren(...lessons.map(createCard));\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة createCard', 'js': "return /function\\s+createCard|createCard\\s*=/.test(code);"},
    {'t': 'اتعرض كرتين', 'js': "var l=doc.getElementById('list');return !!l&&l.children.length===2;"},
    {'t': 'الكارت فيه عنوان وحالة', 'js': "var l=doc.getElementById('list');if(!l||!l.children[0])return false;var c=l.children[0];return !!c.querySelector('h3')&&c.textContent.indexOf('المتغيرات')>-1;"},
  ]},
 44: {
  'brief': 'اعمل تبويبين وأقسامهم: عند الكليك على .tab شيل is-active من الكل وحطها على الزرار والقسم المطابق لـdata-tab.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div class="tabs">\n    <button class="tab is-active" data-tab="a">أ</button>\n    <button class="tab" data-tab="b">ب</button>\n  </div>\n  <section id="a" class="panel is-active">محتوى أ</section>\n  <section id="b" class="panel">محتوى ب</section>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div class="tabs">\n    <button class="tab is-active" data-tab="a">أ</button>\n    <button class="tab" data-tab="b">ب</button>\n  </div>\n  <section id="a" class="panel is-active">محتوى أ</section>\n  <section id="b" class="panel">محتوى ب</section>\n  <script>\n    document.querySelectorAll(\'.tab\').forEach((tab) => {\n      tab.addEventListener(\'click\', () => {\n        document.querySelectorAll(\'.tab\').forEach((t) => t.classList.remove(\'is-active\'));\n        document.querySelectorAll(\'.panel\').forEach((p) => p.classList.remove(\'is-active\'));\n        tab.classList.add(\'is-active\');\n        document.getElementById(tab.dataset.tab).classList.add(\'is-active\');\n      });\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مستمع على التبويبات', 'js': "return /querySelectorAll\\('\\.tab'\\)/.test(code)&&/addEventListener/.test(code);"},
    {'t': 'بيستخدم dataset.tab', 'js': "return /dataset\\.tab/.test(code);"},
    {'t': 'الكليك بيغيّر الحالة', 'js': "var tabs=doc.querySelectorAll('.tab');var w=doc.defaultView;if(tabs.length<2)return false;tabs[1].dispatchEvent(new w.Event('click',{bubbles:true}));return tabs[1].classList.contains('is-active')&&!tabs[0].classList.contains('is-active');"},
  ]},
 45: {
  'brief': 'اكتب دالة load تعرض التحميل، وتحاول جلب بيانات من دالة getData بترجع Promise، وتعرض «تم» في #status، ولو فشلت تعرض رسالة خطأ، وفي الحالةين تخفي التحميل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="loading" hidden>بيتحمّل…</p>\n  <p id="status" role="status"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="loading" hidden>بيتحمّل…</p>\n  <p id="status" role="status"></p>\n  <script>\n    const getData = () => Promise.resolve([1, 2]);\n    async function load() {\n      const loading = document.getElementById(\'loading\');\n      const status = document.getElementById(\'status\');\n      loading.hidden = false;\n      status.textContent = \'\';\n      try {\n        await getData();\n        status.textContent = \'تم\';\n      } catch (e) {\n        status.textContent = \'مش قادرين نجيب البيانات. جرّب تاني.\';\n      } finally {\n        loading.hidden = true;\n      }\n    }\n    load();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه try/catch/finally', 'js': "return /try\\s*\\{/.test(code)&&/catch/.test(code)&&/finally/.test(code);"},
    {'t': 'بيتحكم في عنصر التحميل', 'js': "return /loading/.test(code);"},
  ]},
 46: {
  'brief': 'اعمل زرار بيفتح قايمة #menu (يشيل hidden) وينقل التركيز لأول لينك، وزرار إغلاق بيرجع التركيز لزرار الفتح.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <button id="open" type="button">افتح</button>\n  <nav id="menu" hidden><a href="#">لينك</a><button id="close" type="button">إغلاق</button></nav>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <button id="open" type="button">افتح</button>\n  <nav id="menu" hidden><a href="#">لينك</a><button id="close" type="button">إغلاق</button></nav>\n  <script>\n    const openBtn = document.getElementById(\'open\');\n    const menu = document.getElementById(\'menu\');\n    openBtn.addEventListener(\'click\', () => {\n      menu.hidden = false;\n      menu.querySelector(\'a\').focus();\n    });\n    document.getElementById(\'close\').addEventListener(\'click\', () => {\n      menu.hidden = true;\n      openBtn.focus();\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه focus بعد الفتح', 'js': "return /focus\\(\\)/.test(code);"},
    {'t': 'الفتح بيشيل hidden', 'js': "return /hidden\\s*=\\s*false/.test(code);"},
    {'t': 'الإغلاق بيرجع التركيز', 'js': "return /openBtn\\.focus|getElementById\\('open'\\)\\.focus/.test(code);"},
  ]},
 47: {
  'brief': 'اعرض مصفوفة في #list باستخدام DocumentFragment مرة واحدة، وقِس الوقت بـperformance.now واطبع المدة في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="list"></div>\n  <p id="out"></p>\n  <script>\n    const items = [\'أ\', \'ب\', \'ج\'];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="list"></div>\n  <p id="out"></p>\n  <script>\n    const items = [\'أ\', \'ب\', \'ج\'];\n    const t0 = performance.now();\n    const frag = document.createDocumentFragment();\n    items.forEach((t) => {\n      const p = document.createElement(\'p\');\n      p.textContent = t;\n      frag.append(p);\n    });\n    document.getElementById(\'list\').append(frag);\n    document.getElementById(\'out\').textContent = Math.round(performance.now() - t0) + \' مللي\';\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه createDocumentFragment', 'js': "return /createDocumentFragment/.test(code);"},
    {'t': 'فيه performance.now', 'js': "return /performance\\.now/.test(code);"},
    {'t': 'العناصر اتعرضت', 'js': "var l=doc.getElementById('list');return !!l&&l.children.length===3;"},
  ]},
 48: {
  'brief': 'اعمل دالة checkList بتتأكد إن فيه عناصر في #list وترجع رسالة مناسبة («فيه عناصر» أو «مفيش عناصر»)، واطبع النتيجة في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="list"><p>عنصر</p></div>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="list"><p>عنصر</p></div>\n  <p id="out"></p>\n  <script>\n    function checkList() {\n      const list = document.getElementById(\'list\');\n      if (!list) return \'مفيش حاوية\';\n      return list.children.length ? \'فيه عناصر\' : \'مفيش عناصر\';\n    }\n    document.getElementById(\'out\').textContent = checkList();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة checkList', 'js': "return /function\\s+checkList|checkList\\s*=/.test(code);"},
    {'t': 'الناتج «فيه عناصر»', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='فيه عناصر';"},
  ]}
}
