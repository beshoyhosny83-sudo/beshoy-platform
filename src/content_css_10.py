# -*- coding: utf-8 -*-
# كورس CSS — الدروس 46 إلى 50 (الحركة والتنظيم)

LESSONS = [
{
 "id": 46, "phase": "الحركة والتنظيم", "min": 12, "video": "",
 "title": "transition: حركة ناعمة بين حالتين",
 "blocks": [
  {"p": "`transition` بتخلي التغيير في خاصية CSS يحصل بالتدريج بدل ما يحصل فجأة. زر يغمق لما تقف عليه، كارت يرتفع شوية، قايمة تفتح بنعومة."},
  {"h": "الأساسيات"},
  {"p": "أربع قيم: الخاصية، المدة، دالة التوقيت، والتأخير. `transition: background 0.2s ease` معناها: لون الخلفية يتغير في ٢٠٠ مللي بنعومة."},
  {"code": ".btn {\n  background: #1B1B22;\n  transition: background 0.2s ease, transform 0.2s ease;\n}\n.btn:hover {\n  background: #D4AF37;\n  transform: translateY(-2px);\n}", "file": "style.css"},
  {"h": "إيه اللي ينفع تتعمله transition"},
  {"p": "أي خاصية قيمتها أرقام أو ألوان: `color`، `background`، `opacity`، `transform`، `box-shadow`، `width`، `height`، `padding`. أما `display` فمابتنفعش (بتنتقل بين قيم مش أرقام)، ومكانها إما `opacity` + `visibility` أو تقنية `@starting-style` في المتصفحات الحديثة."},
  {"h": "دوال التوقيت"},
  {"p": "`ease` الافتراضية: بداية سريعة ونهاية هادية. `linear`: سرعة ثابتة. `ease-in` بتبدأ بطيئة. `ease-out` بتنتهي بطيئة — ودي الأفضل للإحساس بالسرعة في الواجهات. و`cubic-bezier()` بتديك تحكم كامل."},
  {"code": ".card { transition: box-shadow 0.25s ease-out; }\n.card:hover { box-shadow: 0 12px 30px rgba(0,0,0,.35); }", "file": "style.css"},
  {"h": "المدة المناسبة"},
  {"p": "بين ١٥٠ و٣٠٠ مللي لأغلب التفاعلات. أقل من ١٠٠ بيبقى غير ملحوظ، وأكتر من ٥٠٠ بيحس إن الموقع بطيء. الحركة اللي بتعملها في كل حاجة بتضايق المستخدم."},
  {"h": "الوصولية"},
  {"p": "فيه مستخدمين حساسين للحركة. لازم تحترم إعدادهم:"},
  {"code": "@media (prefers-reduced-motion: reduce) {\n  * { transition: none !important; animation: none !important; }\n}", "file": "style.css"},
  {"h": "أخطاء شائعة"},
  {"p": "`transition: all` بتخلي كل خاصية تتحرك، وده بيعمل حركة في حاجات مش عايزها (زي تغيّر حجم الخط) وبيبطّأ الأداء. حدد الخواص اللي بتحتاجها بس. وكمان متعملش transition على `width` لو ينفع `transform: scaleX()`، لأن الأول بيعمل إعادة حساب للتخطيط."},
  {"tip": "حرّك `transform` و`opacity` بس في الحركات المتكررة. دول بيتعاملوا معاهم كارت الرسم (GPU) ومش بيعملوا إعادة تخطيط، فالموقع بيفضل سريع."},
  {"warn": "transition مش هتشتغل لو العنصر بيظهر ويختفي بـdisplay. تحتاج العنصر موجود في الصفحة دايمًا، وتتحكم في `opacity` و`visibility`."}
 ],
 "quiz": [
  {"q": "transition: background 0.2s ease بتعمل إيه؟", "o": ["تغير اللون فورًا", "تغيّر لون الخلفية في ٢٠٠ مللي بنعومة", "تحرك العنصر", "تخفيه"], "a": 1, "why": "بتعمل انتقال تدريجي للخاصية في المدة المحددة."},
  {"q": "أي خاصية مابتنفعش معاها transition؟", "o": ["opacity", "transform", "display", "color"], "a": 2, "why": "`display` بتنتقل بين قيم مش أرقام، فمفيش انتقال."},
  {"q": "إيه أسرع خواص للحركة أداءً؟", "o": ["width و height", "transform و opacity", "margin و padding", "font-size"], "a": 1, "why": "دول بيتنفذوا على GPU من غير إعادة تخطيط."}
 ]
},
{
 "id": 47, "phase": "الحركة والتنظيم", "min": 13, "video": "",
 "title": "animation و keyframes: حركة متعددة الخطوات",
 "blocks": [
  {"p": "`transition` بتحرك بين حالتين. `animation` بتعمل حركة بمراحل متعددة، وتقدر تشغّلها لوحدها من غير تفاعل، وتكررها بلا نهاية."},
  {"h": "التعريف"},
  {"p": "بتعرّف الحركة بـ`@keyframes` مع اسم، وبتحدد الحالة في ٠٪ و٥٠٪ و١٠٠٪. وبعدين تستدعيها على العنصر بـ`animation`."},
  {"code": "@keyframes pulse {\n  0%   { transform: scale(1); opacity: 1; }\n  50%  { transform: scale(1.06); opacity: 0.85; }\n  100% { transform: scale(1); opacity: 1; }\n}", "file": "style.css"},
  {"code": ".dot {\n  animation: pulse 1.8s ease-in-out infinite;\n}", "file": "style.css"},
  {"h": "قيم animation"},
  {"p": "الاسم، المدة، التوقيت، التأخير، عدد التكرارات (`infinite` أو رقم)، الاتجاه (`alternate` بيعكس كل دورة)، وحالة البداية والنهاية (`forwards` بيخلي العنصر يفضل على آخر حالة)."},
  {"code": ".fade-up {\n  animation: fadeUp 0.6s ease-out 0.1s both;\n}\n@keyframes fadeUp {\n  from { opacity: 0; transform: translateY(16px); }\n  to   { opacity: 1; transform: translateY(0); }\n}", "file": "style.css"},
  {"p": "`both` اختصار ذكي: بيطبّق حالة البداية قبل ما الحركة تبدأ، وحالة النهاية بعد ما تخلص. من غيرها العنصر بيظهر فجأة الأول."},
  {"h": "حركة عند التحميل"},
  {"p": "أشهر استخدام: العناصر تظهر واحدة ورا التانية بـ`animation-delay` متزايد. خد بالك: تأخير كبير بيخلي المستخدم يستنى محتوى مخفي، فخليه أقل من ٤٠٠ مللي."},
  {"code": ".card:nth-child(2) { animation-delay: 0.08s; }\n.card:nth-child(3) { animation-delay: 0.16s; }", "file": "style.css"},
  {"h": "الوصولية والأداء"},
  {"p": "نفس قاعدة `transition`: احترم `prefers-reduced-motion`. وحرّك `transform` و`opacity` بس. الحركة اللي بتشتغل بلا نهاية على عناصر كتير بتاكل بطارية الموبايل، فخليها على عنصر واحد أو اتنين."},
  {"code": "@media (prefers-reduced-motion: reduce) {\n  .dot { animation: none; }\n}", "file": "style.css"},
  {"tip": "قبل ما تكتب حركة، اسأل: بتوصل معلومة ولا بتزيّن بس؟ الحركة اللي بتوضّح تغيير حالة (تحميل، نجاح، خطأ) مفيدة. الحركة الزخرفية الزايدة بتشتت."},
  {"warn": "`animation` مع `!important` أو على كل العناصر بـ`*` بيبطّأ الصفحة. اكتب حركة محددة للعنصر اللي محتاجها."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين transition و animation؟", "o": ["مفيش فرق", "transition بين حالتين، وanimation بمراحل متعددة وتشتغل لوحدها", "animation أسرع", "transition للصور بس"], "a": 1, "why": "`animation` بتعرف مراحل وتكرر وتشتغل تلقائيًا."},
  {"q": "قيمة both في animation بتعمل إيه؟", "o": ["بتكرر مرتين", "بتطبّق حالة البداية قبل الحركة وحالة النهاية بعدها", "بتعكس الاتجاه", "بتوقف الحركة"], "a": 1, "why": "بتمنع القفزة قبل وبعد الحركة."},
  {"q": "إزاي تحترم المستخدم اللي طلب تقليل الحركة؟", "o": ["تستخدم linear", "media query لـprefers-reduced-motion تلغي الحركة", "تقلل المدة لـ50ms", "مش ممكن"], "a": 1, "why": "الشرط ده هو الطريقة الرسمية."}
 ]
},
{
 "id": 48, "phase": "الحركة والتنظيم", "min": 12, "video": "",
 "title": "متغيرات CSS: لون واحد لكل الموقع",
 "blocks": [
  {"p": "لو غيّرت اللون الذهبي في موقع كامل، هتدور عليه في كل ملف؟ متغيرات CSS بتحل ده: بتعرّف القيمة مرة، وتستخدمها في كل حاجة."},
  {"h": "التعريف والاستخدام"},
  {"p": "المتغير بيتكتب باسم بيبدأ بـ`--`، وبيتقرأ بـ`var()`. أفضل مكان للتعريف هو `:root` عشان يبقى متاح لكل الصفحة."},
  {"code": ":root {\n  --gold: #D4AF37;\n  --bg: #08080B;\n  --card: #14141A;\n  --text: #F5F5F5;\n  --muted: #9A9AA5;\n  --radius: 14px;\n}", "file": "style.css"},
  {"code": ".btn {\n  background: var(--gold);\n  color: #111;\n  border-radius: var(--radius);\n}", "file": "style.css"},
  {"h": "القيمة الاحتياطية"},
  {"p": "`var(--gold, #D4AF37)` معناها: لو المتغير مش معرّف، استخدم اللون ده. مفيدة لو بتستخدم متغيرات مش متأكد إنها موجودة في كل الصفحات."},
  {"h": "المتغيرات والوضع الليلي"},
  {"p": "أقوى استخدام: تعيد تعريف المتغيرات في سياق تاني، فكل العناصر تتغير من غير ما تلمسها. الوضع الليلي بيبقى خمس سطور."},
  {"code": "html[data-theme=\"light\"] {\n  --bg: #F7F7F9;\n  --text: #111;\n  --card: #FFFFFF;\n}", "file": "style.css"},
  {"h": "الوراثة والنطاق"},
  {"p": "المتغيرات بتتورث زي أي خاصية. لو عرّفت متغير على `.card`، أبنائه بيشوفوه، وبره الكارت مش موجود. ده بيسمح بتخصيص محلي: كارت واحد بزاوية مختلفة بـ`--radius: 24px` جواه."},
  {"code": ".card.special { --radius: 24px; }", "file": "style.css"},
  {"h": "المتغيرات في JavaScript"},
  {"p": "تقدر تقرا وتكتب المتغيرات من JS، وده بيفيد في الثيم والحركة:"},
  {"code": "document.documentElement.style.setProperty('--gold', '#E3C87E');", "file": "app.js"},
  {"tip": "عرّف كل الألوان والمسافات الأساسية في `:root`. لو لاحظت نفس الرقم بيتكرر في الملف أكتر من مرتين، يبقى مكانه متغير."},
  {"warn": "المتغيرات مش بتشتغل جوه `@media` كتعريف للقيمة اللي بتتغير تلقائيًا؛ لازم تعيد تعريفها في السياق (`html[data-theme]` أو media query) وتستخدمها في العناصر."}
 ],
 "quiz": [
  {"q": "إزاي بتقرأ متغير CSS؟", "o": ["$var(--gold)", "var(--gold)", "--gold", "get(--gold)"], "a": 1, "why": "الدالة `var()` هي اللي بتقرأ المتغير."},
  {"q": "فين أفضل مكان لتعريف المتغيرات العامة؟", "o": [":root", "body", ".container", "html, body"], "a": 0, "why": "`:root` بيخليها متاحة على مستوى الصفحة كلها."},
  {"q": "إيه فايدة var(--gold, #D4AF37)؟", "o": ["بتغير اللون", "قيمة احتياطية لو المتغير مش معرّف", "بتكرر المتغير", "بتلغيه"], "a": 1, "why": "الجزء التاني بيتستخدم لو الأول مش موجود."}
 ]
},
{
 "id": 49, "phase": "الحركة والتنظيم", "min": 13, "video": "",
 "title": "تنظيم ملفات CSS وأسماء الكلاسات",
 "blocks": [
  {"p": "مشروع CSS اللي بيكبر من غير نظام بيبقى كابوس: كلاسات متكررة، تعارضات، و`!important` في كل مكان. التنظيم مش رفاهية، هو الفرق بين مشروع بتقدر تعدّله ومشروع بتخاف تلمسه."},
  {"h": "تقسيم الملفات"},
  {"p": "افصل: ملف أساسيات (reset + متغيرات)، ملف مكونات (أزرار، كروت، فورمات)، ملف صفحات (هوم، كورس)، وملف تجاوب لو كبر. ولو المشروع صغير، ملف واحد بأقسام واضحة وتعليقات."},
  {"code": "/* ١) الأساسيات */\n*, *::before, *::after { box-sizing: border-box; }\n:root { --gold: #D4AF37; }\n\n/* ٢) التخطيط */\n.wrap { max-width: 1100px; margin: 0 auto; padding-inline: 16px; }\n\n/* ٣) المكونات */\n.btn { /* ... */ }\n.card { /* ... */ }\n\n/* ٤) الصفحات */\n.page-home .hero { /* ... */ }", "file": "style.css"},
  {"h": "أسماء الكلاسات: BEM"},
  {"p": "طريقة BEM: `block__element--modifier`. الكتلة (`card`)، العنصر جواها (`card__title`)، والحالة أو النسخة (`card--featured`). الفايدة: الاسم بيقول مكانه، ومفيش تعارض مع كلاسات تانية."},
  {"code": "<article class=\"card card--featured\">\n  <h3 class=\"card__title\">كورس HTML</h3>\n  <p class=\"card__meta\">٥٠ درس</p>\n</article>", "file": "index.html"},
  {"code": ".card { padding: 18px; border-radius: var(--radius); }\n.card__title { font-size: 1.125rem; }\n.card__meta { color: var(--muted); }\n.card--featured { border-color: var(--gold); }", "file": "style.css"},
  {"h": "متحطش CSS في HTML"},
  {"p": "الـinline styles (`style=\"...\"`) صعب تعدّلها وصعب تعملها تجاوب، وبتكسر الترتيب. استخدمها في حالات نادرة جدًا (قيمة بتتحسب من JS). وكمان `!important` مش حل للتعارضات — التعارض معناه إن ترتيب الملف أو الأولويات محتاج مراجعة."},
  {"h": "الترتيب والأولوية"},
  {"p": "الأولوية في CSS: inline، ثم `#id`، ثم `.class` و`[attr]` و`:hover`، ثم العنصر نفسه. لما كل حاجة بنفس الأولوية، اللي بعد بيكسب. عشان كده بنكتب من العام للخاص: الأساسيات، ثم المكونات، ثم الاستثناءات."},
  {"h": "تنظيف"},
  {"p": "قبل ما تخلص: ابحث عن الكلاسات اللي مش مستخدمة في HTML، وشيلها. الملف الأصغر أسهل في القراءة وأسرع في التحميل. ولو بتستخدم أداة زي PurgeCSS، خد بالك من الكلاسات اللي بتتولد من JS."},
  {"tip": "قاعدة عملية: لو مش لاقي مكان لكلاس جديد، يبقى المكوّن ده محتاج يتقسم لمكونين. الاسم الطويل اللي مش عارف تحطه إشارة على مشكلة تصميم مش مشكلة تسمية."},
  {"warn": "كلاسات عامة زي `.title` أو `.box` بتتعارض بسرعة في مشروع كبير. اربط الاسم بمكونه: `.card__title` مش `.title`."}
 ],
 "quiz": [
  {"q": "إيه شكل تسمية BEM؟", "o": ["block-element_modifier", "block__element--modifier", "BlockElementModifier", "block-element-modifier"], "a": 1, "why": "شرطتين للعنصر، وشرطتين للنسخة."},
  {"q": "ليه بنتجنب !important؟", "o": ["بطيء", "بيكسر نظام الأولويات ويصعّب الصيانة", "مش مدعوم", "بيغير الألوان"], "a": 1, "why": "بيخلي أي تعديل بعد كده محتاج !important تاني."},
  {"q": "إيه ترتيب الكتابة الأفضل؟", "o": ["من الخاص للعام", "من العام للخاص", "عشوائي", "حسب الحروف"], "a": 1, "why": "الأساسيات ثم المكونات ثم الاستثناءات."}
 ]
},
{
 "id": 50, "phase": "الحركة والتنظيم", "min": 18, "video": "",
 "title": "المشروع النهائي: صفحة كاملة متجاوبة",
 "blocks": [
  {"p": "الدرس ده بيجمع كل حاجة في الكورس: متغيرات، تخطيط Grid وFlex، مكونات، حركة بسيطة، وتجاوب من ٣٦٠ بكسل للشاشة الكبيرة."},
  {"h": "هيكل المشروع"},
  {"p": "صفحة هبوط لكورس: هيدر، قسم ترحيبي، شبكة مميزات، قسم آراء، ودعوة للتسجيل، وفوتر."},
  {"code": "<header class=\"site-header\">...</header>\n<main>\n  <section class=\"hero\">...</section>\n  <section class=\"features\">...</section>\n  <section class=\"cta\">...</section>\n</main>\n<footer class=\"site-footer\">...</footer>", "file": "index.html"},
  {"h": "الأساسيات والمتغيرات"},
  {"code": ":root {\n  --bg: #08080B;\n  --card: #14141A;\n  --gold: #D4AF37;\n  --text: #F5F5F5;\n  --muted: #9A9AA5;\n  --radius: 16px;\n}\n*, *::before, *::after { box-sizing: border-box; }\nbody {\n  margin: 0;\n  background: var(--bg);\n  color: var(--text);\n  font-family: Cairo, system-ui, sans-serif;\n  line-height: 1.8;\n}", "file": "style.css"},
  {"h": "الحاوية والتخطيط"},
  {"code": ".wrap { width: 100%; max-width: 1100px; margin: 0 auto; padding-inline: clamp(16px, 4vw, 40px); }\n\n.hero { display: grid; gap: 24px; align-items: center; padding-block: clamp(32px, 6vw, 72px); }\n@media (min-width: 900px) {\n  .hero { grid-template-columns: 1.1fr 0.9fr; }\n}", "file": "style.css"},
  {"h": "المميزات"},
  {"code": ".features {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n  gap: 16px;\n}\n.feature {\n  background: var(--card);\n  border: 1px solid #24242C;\n  border-radius: var(--radius);\n  padding: 20px;\n  transition: transform 0.2s ease-out, border-color 0.2s ease-out;\n}\n.feature:hover { transform: translateY(-3px); border-color: var(--gold); }", "file": "style.css"},
  {"h": "الوصولية"},
  {"p": "تباين كافي بين النص والخلفية، `:focus-visible` واضح للكيبورد، `alt` لكل صورة، وحقول الفورم ليها `label`، واحترام `prefers-reduced-motion`. الحاجات دي مش كماليات: جزء من إن الموقع ينفع لناس كلها."},
  {"code": "a:focus-visible, button:focus-visible {\n  outline: 2px solid var(--gold);\n  outline-offset: 3px;\n}\n@media (prefers-reduced-motion: reduce) {\n  * { transition: none !important; animation: none !important; }\n}", "file": "style.css"},
  {"h": "قايمة المراجعة النهائية"},
  {"p": "١) مفيش سكرول أفقي على ٣٦٠ بكسل. ٢) الأزرار ٤٤ بكسل على الأقل. ٣) كل صورة ليها `alt` و`max-width: 100%`. ٤) الألوان متغيرات. ٥) الكلاسات بأسماء واضحة. ٦) الحركة بسيطة ومحترمة للإعدادات. ٧) الصفحة مقروءة بخط ١٦ بكسل على الأقل. ٨) الترتيب في HTML منطقي من غير `order` معقد."},
  {"h": "الخطوة الجاية"},
  {"p": "بعد ما تخلص الصفحة دي، جرّب تعيد بناء صفحة كورس من المنصة بنفسك من غير ما تبص على الكود. لو قدرت، تبقى فهمت الأساسيات كفاية تنتقل لـJavaScript وتخلي الصفحة تتفاعل."},
  {"tip": "المشروع النهائي مش امتحان، ده تمرين. لو حاجة مش راضية تشتغل، صغّر المشكلة: عنصر واحد، خاصية واحدة، وشوف النتيجة. أغلب مشاكل CSS بتتحل بالتجربة الصغيرة."},
  {"warn": "متضيفش كل حاجة مرة واحدة. ابنِ القسم، شوفه على ٣٦٠ بكسل، بعدين كبّر. التعديل الصغير أسهل في التصحيح من صفحة كاملة متلخبطة."}
 ],
 "quiz": [
  {"q": "إيه أفضل ترتيب لبناء صفحة متجاوبة؟", "o": ["اكتب كل حاجة وبعدين اختبر", "ابني قسم وقسم واختبر كل واحد على الموبايل", "ابدأ بالديسكتوب بس", "انسخ تصميم جاهز"], "a": 1, "why": "التدريج بيمنع تراكم الأخطاء ويخلي التصحيح أسهل."},
  {"q": "إيه فايدة :focus-visible؟", "o": ["بيلغي التركيز", "بيوضّح مكان التركيز لمستخدم الكيبورد", "بيخفي اللينكات", "بيغير اللون"], "a": 1, "why": "بيخلي التنقل بالكيبورد واضح ومفهوم."},
  {"q": "إيه أهم اختبار قبل ما تخلص أي صفحة؟", "o": ["الشكل على الديسكتوب", "مفيش سكرول أفقي على ٣٦٠ بكسل وكل حاجة مقروءة", "سرعة التحميل بس", "عدد الألوان"], "a": 1, "why": "الموبايل هو الاختبار الحقيقي لأغلب الزوار."}
 ]
}
]

EX = {
 46: {
  'brief': 'خلي .btn فيه transition على background وtransform بمدة 0.2s، وحالة :hover تغيّر الخلفية لـ#D4AF37 وتحط transform: translateY(-2px).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <button class="btn">ابدأ</button>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .btn {\n      background: #1B1B22;\n      color: #F5F5F5;\n      padding: 12px 20px;\n      border: 0;\n      border-radius: 10px;\n      transition: background 0.2s ease, transform 0.2s ease;\n    }\n    .btn:hover { background: #D4AF37; transform: translateY(-2px); }\n  </style>\n</head>\n<body>\n  <button class="btn">ابدأ</button>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه transition على background', 'js': "return /transition\\s*:[^;]*background/.test(code);"},
    {'t': 'المدة 0.2s', 'js': "return /0\\.2s/.test(c.get('.btn','transition')||'');"},
    {'t': 'الهوفر بيغير الخلفية', 'js': "return (c.get('.btn:hover','background')||'')==='#d4af37'||(c.get('.btn:hover','background-color')||'')==='#d4af37';"},
    {'t': 'الهوفر بيرفع الزرار', 'js': "return /translatey\\(\\s*-2px\\s*\\)/i.test(c.get('.btn:hover','transform')||'');"},
  ]},
 47: {
  'brief': 'اعمل حركة pulse بـ@keyframes (٠٪ و٥٠٪ و١٠٠٪) وخلي .dot يشغّلها 1.8s بـinfinite، مع media query لـprefers-reduced-motion تلغي الحركة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <span class="dot">•</span>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    @keyframes pulse {\n      0% { transform: scale(1); opacity: 1; }\n      50% { transform: scale(1.06); opacity: 0.85; }\n      100% { transform: scale(1); opacity: 1; }\n    }\n    .dot { animation: pulse 1.8s ease-in-out infinite; display: inline-block; }\n    @media (prefers-reduced-motion: reduce) {\n      .dot { animation: none; }\n    }\n  </style>\n</head>\n<body>\n  <span class="dot">•</span>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه @keyframes اسمها pulse', 'js': "return /@keyframes\\s+pulse/.test(code);"},
    {'t': 'الحركة مدة 1.8s', 'js': "return /1\\.8s/.test(c.get('.dot','animation',null)||'');"},
    {'t': 'الحركة متكررة infinite', 'js': "return /infinite/.test(c.get('.dot','animation',null)||'');"},
    {'t': 'بتحترم تقليل الحركة', 'js': "return /prefers-reduced-motion/.test(code);"},
  ]},
 48: {
  'brief': 'عرّف متغيرات في :root (--gold: #D4AF37 و--radius: 14px)، واستخدمها في .btn للخلفية وزوايا الحواف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <button class="btn">ابدأ</button>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    :root {\n      --gold: #D4AF37;\n      --radius: 14px;\n    }\n    .btn {\n      background: var(--gold);\n      color: #111;\n      border-radius: var(--radius);\n      padding: 12px 20px;\n      border: 0;\n    }\n  </style>\n</head>\n<body>\n  <button class="btn">ابدأ</button>\n</body>\n</html>',
  'tests': [
    {'t': 'المتغير معرّف في :root', 'js': "return /:root\\s*\\{[^}]*--gold\\s*:\\s*#D4AF37/.test(code);"},
    {'t': 'الزرار بيستخدم المتغير', 'js': "return /var\\(\\s*--gold\\s*\\)/.test(code);"},
    {'t': 'الزوايا بتستخدم المتغير', 'js': "return /var\\(\\s*--radius\\s*\\)/.test(code);"},
  ]},
 49: {
  'brief': 'استخدم تسمية BEM: كارت .card وفيه .card__title و.card__meta، وكارت مميز .card--featured بحد لونه #D4AF37.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <article class="card card--featured">\n    <h3 class="card__title">كورس HTML</h3>\n    <p class="card__meta">٥٠ درس</p>\n  </article>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .card { padding: 18px; border: 1px solid #24242C; border-radius: 14px; }\n    .card__title { font-size: 1.125rem; margin: 0 0 6px; }\n    .card__meta { color: #9A9AA5; margin: 0; }\n    .card--featured { border-color: #D4AF37; }\n  </style>\n</head>\n<body>\n  <article class="card card--featured">\n    <h3 class="card__title">كورس HTML</h3>\n    <p class="card__meta">٥٠ درس</p>\n  </article>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه كلاس .card__title', 'js': "return c.has('.card__title');"},
    {'t': 'فيه كلاس .card__meta', 'js': "return c.has('.card__meta');"},
    {'t': 'فيه كلاس .card--featured', 'js': "return c.has('.card--featured');"},
    {'t': 'الكارت المميز حده ذهبي', 'js': "return (c.get('.card--featured','border-color')||'')==='#d4af37';"},
  ]},
 50: {
  'brief': 'اجمع كل حاجة: :root فيه --gold و--radius، وbox-sizing عالمي، وحاوية .wrap بـmax-width: 1100px، وشبكة .features بـauto-fit وminmax(240px, 1fr) وgap: 16px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="wrap">\n    <div class="features"><div class="feature">أ</div><div class="feature">ب</div></div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    :root { --gold: #D4AF37; --radius: 16px; }\n    *, *::before, *::after { box-sizing: border-box; }\n    body { margin: 0; background: #08080B; color: #F5F5F5; }\n    .wrap { width: 100%; max-width: 1100px; margin: 0 auto; padding-inline: 20px; }\n    .features {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 16px;\n    }\n    .feature {\n      background: #14141A;\n      border: 1px solid #24242C;\n      border-radius: var(--radius);\n      padding: 20px;\n    }\n  </style>\n</head>\n<body>\n  <div class="wrap">\n    <div class="features"><div class="feature">أ</div><div class="feature">ب</div></div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'المتغيرات معرّفة في :root', 'js': "return /:root\\s*\\{[^}]*--gold/.test(code);"},
    {'t': 'box-sizing عالمي', 'js': "return /\\*[^{]*\\{[^}]*box-sizing\\s*:\\s*border-box/.test(code);"},
    {'t': 'الحاوية بعرض أقصى 1100px', 'js': "return c.get('.wrap','max-width')==='1100px';"},
    {'t': 'الشبكة auto-fit مع minmax', 'js': "return /auto-fit/.test(c.get('.features','grid-template-columns')||'')&&/minmax\\(\\s*240px/.test(c.get('.features','grid-template-columns')||'');"},
    {'t': 'المسافة 16px', 'js': "return c.get('.features','gap')==='16px';"},
  ]}
}
