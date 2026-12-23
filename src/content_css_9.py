# -*- coding: utf-8 -*-
# كورس CSS — الدروس 41 إلى 45 (الموبايل والريسبونسف)

LESSONS = [
{
 "id": 41, "phase": "الموبايل والريسبونسف", "min": 13, "video": "",
 "title": "media queries: تنسيق مختلف لكل شاشة",
 "blocks": [
  {"p": "الموقع المتجاوب معناه إنه يشتغل كويس على أي عرض: موبايل، تابلت، لابتوب. `@media` هي الأداة اللي بتخليك تكتب تنسيق معين لشرط معين."},
  {"h": "التركيب"},
  {"p": "بتبدأ بـ`@media` وبعدها الشرط، وبعدها بلوك CSS عادي. الشرط الأشهر هو العرض: `max-width` يعني «لما الشاشة أصغر من كذا»، و`min-width` يعني «لما الشاشة أكبر من كذا»."},
  {"code": "@media (max-width: 760px) {\n  .sidebar { display: none; }\n  .cards { grid-template-columns: 1fr; }\n}", "file": "style.css"},
  {"h": "النقاط الشائعة"},
  {"p": "مفيش أرقام مقدسة، لكن فيه نقاط عملية منتشرة: ٣٦٠–٤٣٠ موبايل صغير، ٧٦٨ تابلت رأسي، ١٠٢٤ تابلت أفقي، ١٢٨٠ شاشة كبيرة. الأهم إنك تختبر عند عرض المحتوى بيتكسر عنده، مش رقم جهاز معين."},
  {"h": "max-width ولا min-width"},
  {"p": "`max-width` بيبدأ من الشاشة الكبيرة وينزل (desktop-first)، و`min-width` بيبدأ من الموبايل ويطلع (mobile-first). التاني أنضف وأخف، لأن التنسيق الأساسي بيبقى للموبايل وبعدين بتضيف بس اللي يكبر."},
  {"code": "/* mobile-first */\n.cards { grid-template-columns: 1fr; }\n@media (min-width: 700px) {\n  .cards { grid-template-columns: repeat(2, 1fr); }\n}\n@media (min-width: 1024px) {\n  .cards { grid-template-columns: repeat(3, 1fr); }\n}", "file": "style.css"},
  {"h": "شروط تانية"},
  {"p": "تقدر تختبر اتجاه الصفحة `(orientation: landscape)`، أو دقة الشاشة، أو `prefers-reduced-motion` (المستخدم طلب تقليل الحركة)، أو `prefers-color-scheme: dark` للوضع الليلي التلقائي. الأخيرين مهمين للوصولية."},
  {"code": "@media (prefers-reduced-motion: reduce) {\n  * { animation: none !important; transition: none !important; }\n}", "file": "style.css"},
  {"h": "ترتيب القواعد"},
  {"p": "لو كتبت `max-width` و`min-width` في نفس الملف بترتيب غلط، القواعد بتتغلب على بعض. القاعدة: رتّب الـmedia queries من الأصغر للأكبر في النهج mobile-first، أو العكس في desktop-first — بس متخلطش."},
  {"tip": "قبل ما تكتب أي media query، جرّب `auto-fit` و`minmax` و`flex-wrap` و`clamp`. أغلب التجاوب بيتحل من غيرهم، والكود بيبقى أقل."},
  {"warn": "`@media (max-width: 760px)` على الموبايل بس مش كفاية. اختبر فعليًا على ٣٦٠ بكسل، لأن فيه عناصر بتتكسر قبل كده."}
 ],
 "quiz": [
  {"q": "min-width: 700px معناها إيه؟", "o": ["لما الشاشة أصغر من ٧٠٠", "لما الشاشة أكبر من أو تساوي ٧٠٠", "عرض العنصر ٧٠٠", "أقصى عرض ٧٠٠"], "a": 1, "why": "`min-width` شرط بيبدأ من العرض ده وطالع."},
  {"q": "ليه mobile-first أنضف؟", "o": ["أسرع في التحميل", "التنسيق الأساسي للموبايل وبعدين بتضيف للشاشات الكبيرة", "بيشتغل على المتصفحات القديمة", "بيقلل الألوان"], "a": 1, "why": "بتبدأ بالأصغر وتضيف بس، فالملف بيبقى أبسط."},
  {"q": "أي شرط بيحترم طلب المستخدم بتقليل الحركة؟", "o": ["prefers-color-scheme", "prefers-reduced-motion", "orientation", "min-width"], "a": 1, "why": "ده الشرط اللي بيقلل الأنيميشن لأصحاب الحساسية للحركة."}
 ]
},
{
 "id": 42, "phase": "الموبايل والريسبونسف", "min": 12, "video": "",
 "title": "وحدات مرنة: rem وem وvw وclamp",
 "blocks": [
  {"p": "لو كتبت كل المقاسات بالبكسل، الموقع هيبقى صلب. الوحدات النسبية بتخلي المقاسات تتأقلم مع حجم خط المستخدم وعرض الشاشة."},
  {"h": "البكسل (px)"},
  {"p": "البكسل ثابت ومباشر، ومناسب للحدود والظلال والأيقونات الصغيرة. لكنه مش بيتأقلم مع إعدادات المستخدم، فمش مناسب لحجم الخط والمسافات الكبيرة."},
  {"h": "rem"},
  {"p": "`rem` = حجم خط العنصر الجذري (`html`)، والافتراضي ١٦ بكسل. `1.5rem` = ٢٤ بكسل. لو المستخدم كبّر الخط من إعدادات المتصفح، كل حاجة بالـ`rem` بتكبر معاه — وده مطلوب للوصولية."},
  {"code": "html { font-size: 16px; }\nh1 { font-size: 2rem; }      /* 32px */\np { font-size: 1rem; }        /* 16px */\n.section { padding: 3rem 1.5rem; }", "file": "style.css"},
  {"h": "الوحدة em"},
  {"p": "`em` = حجم خط العنصر نفسه (أو الأب). `padding: 1em` على عنصر خطه ٢٠ بكسل = ٢٠ بكسل. مفيد لما تحب المسافة تتكبر مع النص، بس بيتشعّب في التداخل، فالأغلب استخدم `rem`."},
  {"h": "النسب المئوية وvw"},
  {"p": "`%` بيتحسب من الأب، فمفيد في الأعراض. `vw` و`vh` نسبة من عرض وارتفاع نافذة المتصفح: `100vw` = عرض الشاشة. خد بالك: `100vw` بيحسب شريط التمرير، فممكن يعمل سكرول أفقي. الأنضف `100%` مع `box-sizing: border-box`."},
  {"code": ".hero { min-height: 70vh; }\n.wrap { width: 100%; max-width: 1100px; margin: 0 auto; }", "file": "style.css"},
  {"h": "clamp"},
  {"p": "`clamp(أصغر, مفضّل, أكبر)` بتخلي القيمة تتغير مع العرض بحدود. `clamp(1.5rem, 2vw + 1rem, 2.5rem)` معناها: مش أقل من ١.٥rem، ولا أكبر من ٢.٥rem، وبينهم بتكبر مع الشاشة. أداة ممتازة للعناوين من غير media queries."},
  {"code": "h1 { font-size: clamp(1.75rem, 1.2rem + 2vw, 3rem); }\n.wrap { padding-inline: clamp(16px, 4vw, 40px); }", "file": "style.css"},
  {"h": "القاعدة العملية"},
  {"p": "الخطوط والمسافات الكبيرة بـ`rem` أو `clamp`، الأعراض بالنسبة أو `fr`، والحدود والظلال بالبكسل. كده الموقع بيتأقلم مع المستخدم ومع الشاشة."},
  {"tip": "لو عايز عنوان يكبر مع الشاشة من غير ما يبقى ضخم على الديسكتوب، `clamp` أسرع وأدق من ثلاث media queries."},
  {"warn": "`vh` على الموبايل بيتأثر بظهور شريط العنوان، فـ`100vh` ممكن يعمل سكرول. استخدم `min-height: 100svh` (وحدة viewport الصغيرة) في المتصفحات الحديثة."}
 ],
 "quiz": [
  {"q": "1rem بتساوي إيه؟", "o": ["١ بكسل", "حجم خط العنصر الجذري (١٦ بكسل افتراضيًا)", "حجم خط العنصر نفسه", "١٪ من الشاشة"], "a": 1, "why": "`rem` مرتبطة بخط `html`."},
  {"q": "clamp(1rem, 2vw, 2rem) معناها إيه؟", "o": ["قيمة ثابتة ٢rem", "بين ١ و٢ rem حسب عرض الشاشة", "٢rem على الموبايل بس", "خطأ"], "a": 1, "why": "حد أدنى وحد أقصى وقيمة مرنة بينهم."},
  {"q": "ليه 100vw ممكن يعمل سكرول أفقي؟", "o": ["لأنه بيحسب شريط التمرير", "لأنه مش مدعوم", "لأنه بيساوي ١٠٠٪ من الأب", "لأنه بيحسب الحدود"], "a": 0, "why": "`vw` بيشمل عرض شريط التمرير في بعض المتصفحات."}
 ]
},
{
 "id": 43, "phase": "الموبايل والريسبونسف", "min": 12, "video": "",
 "title": "الصور المتجاوبة: max-width و aspect-ratio",
 "blocks": [
  {"p": "أكبر سبب لسكرول أفقي في المواقع المبتدئة هو صورة أعرض من الشاشة. حلّها سطرين، بس لازم تفهم ليه."},
  {"h": "القاعدة الأساسية"},
  {"p": "`max-width: 100%` بتخلي الصورة ماتزيدش عن عرض الأب. و`height: auto` بتحافظ على نسبة الأبعاد. الاتنين مع بعض = صورة متجاوبة دايمًا."},
  {"code": "img {\n  max-width: 100%;\n  height: auto;\n  display: block;\n}", "file": "style.css"},
  {"p": "`display: block` مهمة كمان: الصور `inline` افتراضيًا، وده بيسيب مسافة صغيرة تحتها بسبب محاذاة الخط. `block` بيشيلها."},
  {"h": "aspect-ratio"},
  {"p": "`aspect-ratio` بتحدد نسبة العرض للارتفاع قبل ما الصورة تتحمّل، فبتمنع «القفزة» اللي بتحصل لما الصورة توصل. `aspect-ratio: 16 / 9` للفيديو والكروت."},
  {"code": ".thumb {\n  width: 100%;\n  aspect-ratio: 16 / 9;\n  object-fit: cover;\n  border-radius: 12px;\n}", "file": "style.css"},
  {"h": "object-fit"},
  {"p": "لما الصورة تتحط في خانة بنسبة مختلفة عن نسبتها، فيه تلات حلول: `fill` (بيمطها، وحش)، `contain` (بتحطها كاملة وبسيب فراغ)، `cover` (بتملأ الخانة وتقطع الزايد). في الكروت والصور المصغرة: `cover`."},
  {"h": "صور بأحجام مختلفة"},
  {"p": "`srcset` بتدي المتصفح أكتر من نسخة من الصورة، وهو بيختار الأنسب لعرض الشاشة وكثافتها. ده بيوفر بيانات على الموبايل وبيحسّن السرعة."},
  {"code": "<img src=\"photo-800.jpg\"\n     srcset=\"photo-400.jpg 400w, photo-800.jpg 800w, photo-1600.jpg 1600w\"\n     sizes=\"(max-width: 700px) 100vw, 700px\"\n     alt=\"مشهد من القاهرة\" loading=\"lazy\" width=\"800\" height=\"450\">", "file": "index.html"},
  {"p": "`loading=\"lazy\"` بتأجّل تحميل الصور اللي تحت الشاشة. و`width` و`height` بيدّوا المتصفح الأبعاد قبل التحميل عشان مايحصلش قفزة في التخطيط."},
  {"tip": "دايمًا حط `alt` وصفي. لو الصورة زخرفية بس، `alt=\"\"` — وده بيخلي قارئ الشاشة يتخطاها."},
  {"warn": "`max-width: 100%` مش هتشتغل لو الصورة جوه حاوية عريضة أو جدول مش متجاوب. ساعتها صلّح الحاوية نفسها."}
 ],
 "quiz": [
  {"q": "إيه الحل السريع لصورة أعرض من الشاشة؟", "o": ["width: 100% فقط", "max-width: 100% و height: auto", "position: absolute", "overflow: hidden على الصفحة"], "a": 1, "why": "بتمنع الزيادة وتحافظ على النسبة."},
  {"q": "object-fit: cover بيعمل إيه؟", "o": ["بيمط الصورة", "بيملأ الخانة ويقطع الزايد", "بيسيب فراغ", "بيحول الصورة"], "a": 1, "why": "بيملأ المساحة من غير تشويه."},
  {"q": "ليه بنحط width و height على الصورة في HTML؟", "o": ["عشان تتحمل أسرع", "عشان المتصفح يحجز المكان ومايحصلش قفزة", "عشان الـSEO بس", "مش مهمين"], "a": 1, "why": "بيحجزوا الأبعاد قبل التحميل ويمنعوا الـlayout shift."}
 ]
},
{
 "id": 44, "phase": "الموبايل والريسبونسف", "min": 13, "video": "",
 "title": "تصميم من الموبايل للأكبر (mobile-first)",
 "blocks": [
  {"p": "في الطريقة دي بتبدأ تصميمك على أضيق شاشة، وبعدين تزوّد تفاصيل كل ما الشاشة تكبر. السبب مش ذوق: أغلب الزوار على الموبايل، والتصميم من الصغير بيجبرك تحدد المهم الأول."},
  {"h": "الترتيب"},
  {"p": "١) HTML بترتيب منطقي. ٢) تنسيق أساسي بعمود واحد. ٣) `@media (min-width: 700px)` تضيف عمودين. ٤) `@media (min-width: 1024px)` تضيف القايمة الجانبية. كل خطوة بتضيف، مش بتلغي."},
  {"code": "/* الأساس: موبايل */\n.page { display: grid; grid-template-columns: 1fr; gap: 16px; padding: 16px; }\n\n@media (min-width: 700px) {\n  .page { grid-template-columns: 1fr 1fr; padding: 24px; }\n}\n\n@media (min-width: 1024px) {\n  .page { grid-template-columns: 240px 1fr; padding: 32px; max-width: 1100px; margin: 0 auto; }\n}", "file": "style.css"},
  {"h": "الحجم المناسب للمس"},
  {"p": "الأزرار واللينكات على الموبايل لازم تبقى كبيرة كفاية للمس: ٤٤×٤٤ بكسل على الأقل، ومسافة ٨ بكسل بينهم. الأزرار الصغيرة بتخلي المستخدم يغلط ويغضب."},
  {"code": ".btn { min-height: 44px; padding: 10px 18px; }\n.nav a { padding: 12px; }", "file": "style.css"},
  {"h": "حجم خط النص"},
  {"p": "أقل من ١٦ بكسل في الفورمات بيخلي iOS يعمل zoom تلقائي لما المستخدم يدوس على الحقل. خلي `font-size` للحقول ١٦ بكسل أو أكبر."},
  {"code": "input, textarea, select { font-size: 16px; }", "file": "style.css"},
  {"h": "أخطاء شائعة"},
  {"p": "قايمة منسدلة على hover بس: الموبايل مفيش فيه hover، فمحتاج كليك. نص صغير جدًا. صورة عريضة. جدول مش متجاوب. زرار ثابت بيغطي المحتوى. اختبر كل ده بعرض ٣٦٠ بكسل قبل ما تنشر."},
  {"h": "اختبار حقيقي"},
  {"p": "افتح أدوات المطوّر، اختار عرض ٣٦٠، ومرّ على الصفحة من فوق لتحت. شوف: فيه سكرول أفقي؟ الأزرار سهلة؟ النص مقروء؟ الصور كاملة؟ لو أي حاجة لأ، صلّحها وهي أصغر."},
  {"tip": "صوّر الشاشة على ٣٦٠ و٣٩٠ قبل ما تقول «خلصت». الصورة بتوريك حاجات الكود مايقولهاش."},
  {"warn": "متستخدمش `hover` كطريقة وحيدة لفتح حاجة مهمة. على الموبايل مفيش hover، والمستخدم مش هيعرف إن فيه قايمة أصلًا."}
 ],
 "quiz": [
  {"q": "mobile-first معناه إيه؟", "o": ["تصميم للموبايل بس", "تبدأ بالتنسيق الأساسي للموبايل وتضيف للشاشات الكبيرة", "تخفي العناصر على الديسكتوب", "تستخدم px بس"], "a": 1, "why": "الأساس للموبايل، والتوسعات بـmin-width."},
  {"q": "إيه أصغر حجم مناسب لزرار على الموبايل؟", "o": ["٢٠×٢٠", "٣٠×٣٠", "٤٤×٤٤", "١٠×١٠"], "a": 2, "why": "٤٤ بكسل حد أدنى معروف لسهولة اللمس."},
  {"q": "ليه font-size الحقول لازم يبقى ١٦px أو أكتر؟", "o": ["عشان الشكل", "عشان iOS مايعملش zoom تلقائي", "عشان الـSEO", "عشان السرعة"], "a": 1, "why": "أقل من ١٦ بيكبّر الصفحة تلقائيًا على iOS."}
 ]
},
{
 "id": 45, "phase": "الموبايل والريسبونسف", "min": 12, "video": "",
 "title": "الجداول والنصوص الطويلة على الموبايل",
 "blocks": [
  {"p": "الجداول أعداء التجاوب الأول. جدول بـ٦ أعمدة مستحيل يدخل في ٣٦٠ بكسل. فيه حلين، وكل واحد ليه استخدامه."},
  {"h": "الحل الأول: سكرول للجدول"},
  {"p": "تحط الجدول جوه حاوية بـ`overflow-x: auto`، والجدول يبقى له `min-width`. المستخدم بيسحب أفقي جوه الجدول بس، والصفحة نفسها مابتتحركش."},
  {"code": "<div class=\"table-wrap\">\n  <table>...</table>\n</div>", "file": "index.html"},
  {"code": ".table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }\n.table-wrap table { min-width: 640px; width: 100%; border-collapse: collapse; }", "file": "style.css"},
  {"h": "الحل التاني: تحويل الجدول لكروت"},
  {"p": "على الشاشة الصغيرة، كل صف يبقى كارت، وكل خانة يبقى عندها اسمها من `data-label` بـ`::before`. ده أنضف للقراءة لكنه بياخد مساحة أكتر."},
  {"code": "<td data-label=\"السعر\">٢٥٠ جنيه</td>", "file": "index.html"},
  {"code": "@media (max-width: 640px) {\n  table, thead, tbody, tr, td, th { display: block; }\n  thead { display: none; }\n  tr { border: 1px solid #26262E; border-radius: 12px; margin-block-end: 12px; }\n  td::before {\n    content: attr(data-label) \": \";\n    font-weight: 700;\n    color: #D4AF37;\n  }\n}", "file": "style.css"},
  {"h": "النصوص الطويلة"},
  {"p": "اللينكات الطويلة أو الروابط من غير مسافات بتكسر التخطيط. `overflow-wrap: anywhere` بتحل ده. ولو عايز النص الطويل يتقطع بثلاث نقط، ده اللي عملناه في درس `overflow`."},
  {"code": "p, li, td { overflow-wrap: anywhere; }\n.prose { max-width: 68ch; line-height: 1.9; }", "file": "style.css"},
  {"p": "`max-width: 68ch` بتخلي سطر النص مريح للقراءة (بين ٦٠ و٧٥ حرف). السطر الطويل جدًا بيتعب العين، خصوصًا في المحتوى العربي."},
  {"h": "الفيديو"},
  {"p": "الفيديو فيه نفس مشكلة الصور. الحل: عرض ١٠٠٪ مع `aspect-ratio` أو حاوية `position: relative` و`padding-bottom: 56.25%` للطرق القديمة."},
  {"code": "video, iframe { width: 100%; aspect-ratio: 16 / 9; border: 0; }", "file": "style.css"},
  {"tip": "اختبر أي جدول على ٣٦٠ بكسل. لو الأعمدة ضاقت جدًا، حوّله لكروت على الشاشة الصغيرة — القراءة أهم من شكل الجدول."},
  {"warn": "`overflow-x: auto` على الصفحة كلها مش حل. الحاوية اللي فيها الجدول بس هي اللي تاخد السكرول."}
 ],
 "quiz": [
  {"q": "إيه أنضف حل لجدول عريض على الموبايل؟", "o": ["تصغير الخط", "حاوية بـoverflow-x: auto أو تحويله لكروت", "إخفاء الجدول", "استخدام float"], "a": 1, "why": "الاتنين مقبولين حسب المحتوى."},
  {"q": "إيه فايدة max-width: 68ch للنص؟", "o": ["أسرع", "سطر مريح للقراءة", "بيمنع الصور", "بيغير الخط"], "a": 1, "why": "بين ٦٠ و٧٥ حرف هو المدى المريح للقراءة."},
  {"q": "إزاي تمنع لينك طويل من كسر التخطيط؟", "o": ["font-size صغير", "overflow-wrap: anywhere", "position: absolute", "z-index"], "a": 1, "why": "بتسمح للنص الطويل بالانكسار جوه المساحة."}
 ]
}
]

EX = {
 41: {
  'brief': 'اكتب تنسيق أساسي للكروت بعمود واحد، وبعدين media query بـmin-width: 700px تخليها عمودين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="cards"><div class="card">أ</div><div class="card">ب</div></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .cards { display: grid; grid-template-columns: 1fr; gap: 16px; }\n    .card { padding: 16px; border: 1px solid #26262E; border-radius: 12px; }\n    @media (min-width: 700px) {\n      .cards { grid-template-columns: repeat(2, 1fr); }\n    }\n  </style>\n</head>\n<body>\n  <div class="cards"><div class="card">أ</div><div class="card">ب</div></div>\n</body>\n</html>',
  'tests': [
    {'t': 'الأساس عمود واحد', 'js': "return c.get('.cards','grid-template-columns',null)==='1fr';"},
    {'t': 'فيه media query بـmin-width: 700px', 'js': "return /@media\\s*\\(\\s*min-width\\s*:\\s*700px\\s*\\)/.test(code);"},
    {'t': 'على الشاشة الكبيرة عمودين', 'js': "return c.get('.cards','grid-template-columns','700px')==='repeat(2, 1fr)';"},
  ]},
 42: {
  'brief': 'خلي h1 حجمه clamp(1.75rem, 1.2rem + 2vw, 3rem)، والحاوية .wrap حشو أفقي clamp(16px, 4vw, 40px).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="wrap"><h1>عنوان</h1></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    h1 { font-size: clamp(1.75rem, 1.2rem + 2vw, 3rem); }\n    .wrap { padding-inline: clamp(16px, 4vw, 40px); }\n  </style>\n</head>\n<body>\n  <div class="wrap"><h1>عنوان</h1></div>\n</body>\n</html>',
  'tests': [
    {'t': 'العنوان بـclamp', 'js': "return /clamp\\(\\s*1\\.75rem/.test(c.get('h1','font-size')||'');"},
    {'t': 'حشو الحاوية بـclamp', 'js': "return /clamp\\(\\s*16px/.test(c.get('.wrap','padding-inline')||'');"},
    {'t': 'فيه vw في القيمة', 'js': "return /vw/.test(code);"},
  ]},
 43: {
  'brief': 'خلي كل الصور max-width: 100% وheight: auto وdisplay: block، وخلي .thumb نسبة 16/9 مع object-fit: cover.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="thumb"></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    img { max-width: 100%; height: auto; display: block; }\n    .thumb {\n      width: 100%;\n      aspect-ratio: 16 / 9;\n      object-fit: cover;\n      background: #1B1B22;\n      border-radius: 12px;\n    }\n  </style>\n</head>\n<body>\n  <div class="thumb"></div>\n</body>\n</html>',
  'tests': [
    {'t': 'الصور متجاوبة', 'js': "return c.get('img','max-width')==='100%'&&c.get('img','height')==='auto';"},
    {'t': 'الصور block', 'js': "return c.get('img','display')==='block';"},
    {'t': 'نسبة الصورة المصغرة 16/9', 'js': "return (c.get('.thumb','aspect-ratio')||'').replace(/\\s+/g,' ')==='16 / 9';"},
    {'t': 'object-fit: cover', 'js': "return c.get('.thumb','object-fit')==='cover';"},
  ]},
 44: {
  'brief': 'اكتب تنسيق mobile-first: الأزرار min-height: 44px وحشو 10px 18px، والحقول font-size: 16px، وبعدين media query min-width: 900px تخلي .page عمودين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="page"><button class="btn">ابدأ</button><input type="text" aria-label="اسمك"></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .btn { min-height: 44px; padding: 10px 18px; font-size: 16px; }\n    input { font-size: 16px; padding: 12px; }\n    .page { display: grid; grid-template-columns: 1fr; gap: 16px; }\n    @media (min-width: 900px) {\n      .page { grid-template-columns: 1fr 1fr; }\n    }\n  </style>\n</head>\n<body>\n  <div class="page"><button class="btn">ابدأ</button><input type="text" aria-label="اسمك"></div>\n</body>\n</html>',
  'tests': [
    {'t': 'الزرار 44px على الأقل', 'js': "return c.get('.btn','min-height')==='44px';"},
    {'t': 'الحقول بخط 16px', 'js': "return c.get('input','font-size')==='16px';"},
    {'t': 'media query بـmin-width: 900px', 'js': "return /@media\\s*\\(\\s*min-width\\s*:\\s*900px\\s*\\)/.test(code);"},
  ]},
 45: {
  'brief': 'لف الجدول في حاوية .table-wrap بـoverflow-x: auto، وخلي الجدول min-width: 640px، وخلي الخلايا overflow-wrap: anywhere.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="table-wrap">\n    <table><tr><th>الاسم</th><th>السعر</th></tr><tr><td>كورس</td><td>مجاني</td></tr></table>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .table-wrap { overflow-x: auto; }\n    .table-wrap table { min-width: 640px; width: 100%; border-collapse: collapse; }\n    td, th { overflow-wrap: anywhere; padding: 10px; border: 1px solid #26262E; }\n  </style>\n</head>\n<body>\n  <div class="table-wrap">\n    <table><tr><th>الاسم</th><th>السعر</th></tr><tr><td>كورس</td><td>مجاني</td></tr></table>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'الحاوية بسكرول أفقي', 'js': "return c.get('.table-wrap','overflow-x')==='auto'||c.get('.table-wrap','overflow')==='auto';"},
    {'t': 'الجدول بعرض أدنى 640px', 'js': "return c.get('.table-wrap table','min-width')==='640px';"},
    {'t': 'الخلايا بتكسر النص الطويل', 'js': "return c.get('td, th','overflow-wrap')==='anywhere'||c.get('td','overflow-wrap')==='anywhere';"},
  ]}
}
