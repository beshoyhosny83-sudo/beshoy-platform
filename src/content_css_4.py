# -*- coding: utf-8 -*-
# كورس CSS — الدروس 13 إلى 17

LESSONS = [
{
 "id": 13, "phase": "النصوص والألوان", "min": 11, "video": "",
 "title": "محاذاة النص وتزيينه: text-align و text-decoration",
 "blocks": [
  {"p": "المحاذاة والتزيين تفاصيل صغيرة بتفرق كتير في الشكل النهائي. وسوء استخدامهم من أشهر أسباب الصفحات اللي بتبان «مش مضبوطة»."},
  {"h": "text-align"},
  {"p": "`start` و`end` هما الأفضل لأنهم بيتبعوا اتجاه الصفحة: في العربي `start` يعني يمين، وفي الإنجليزي شمال. `right` و`left` ثابتين ومش بيتأثروا بالاتجاه، فبيكسروا الصفحات متعددة اللغات."},
  {"code": ".prose { text-align: start; }\n.center { text-align: center; }\n.price { text-align: end; }", "file": "style.css"},
  {"p": "متستخدمش `justify` في العربي على شاشات ضيقة: بيخلق مسافات غريبة بين الكلمات وبيكسر الإيقاع. لو مستخدمه، ضيف `text-align-last: start` أو سيبه للنصوص العريضة بس."},
  {"h": "text-decoration"},
  {"p": "بتضيف خط تحت النص أو فوقه أو تشيله. أشهر استخدام: شيل الخط من اللينكات في القوائم (`text-decoration: none`). ولو شلته، لازم تعوّض التمييز بتغيير لون أو وزن عند `:hover`."},
  {"code": "a { text-decoration: none; }\na:hover { text-decoration: underline; }\n.strike { text-decoration: line-through; }", "file": "style.css"},
  {"p": "ممكن تتحكم في لون وسُمك ونوع الخط: `text-decoration-color` و`text-decoration-thickness`. `text-underline-offset` بتزحزح الخط تحت النص عشان ميزحمش الحروف العربية."},
  {"code": "a {\n  text-decoration: underline;\n  text-decoration-color: #D4AF37;\n  text-underline-offset: 4px;\n}", "file": "style.css"},
  {"h": "text-shadow"},
  {"p": "ظل خفيف بيحسّن قراءة النص فوق صورة. الصيغة: الإزاحة الأفقية، الرأسية، التمويه، واللون. خليه خفيف جداً، لأن الظل القوي بيوحّل النص."},
  {"code": ".hero h1 {\n  text-shadow: 0 2px 12px rgba(0,0,0,.6);\n}", "file": "style.css"},
  {"tip": "لو شلت الخط تحت اللينك، حسّن التمييز: لون مختلف أو وزن أثقل. اللينك اللي مش باين إنه لينك مشكلة وصولية حقيقية."},
  {"warn": "متستخدمش `text-align: justify` على العربي في عمود ضيق. المسافات هتبان غير منتظمة، وأحياناً الكلمات هتتباعد بشكل غريب."}
 ],
 "quiz": [
  {"q": "ليه text-align: start أفضل من right؟", "o": ["أسرع", "بيتبع اتجاه الصفحة تلقائيًا", "أجمل", "بيشتغل على الموبايل بس"], "a": 1, "why": "`start` بيتحول يمين في العربي وشمال في الإنجليزي."},
  {"q": "إزاي تشيل الخط من اللينك؟", "o": ["text-decoration: none", "border: none", "font-style: normal", "color: inherit"], "a": 0, "why": "`text-decoration: none` بتشيل الخط الافتراضي."},
  {"q": "text-underline-offset بتعمل إيه؟", "o": ["بتلوّن الخط", "بتزحزح الخط تحت النص", "بتشيل الخط", "بتخلي الخط عريض"], "a": 1, "why": "بتبعد الخط عن الحروف شوية عشان القراءة تبقى أريح."}
 ]
},
{
 "id": 14, "phase": "النصوص والألوان", "min": 13, "video": "",
 "title": "الألوان: hex و rgb و hsl وإزاي تختار",
 "blocks": [
  {"p": "CSS بتفهم الألوان بأكتر من صيغة. الصيغة مش بتغيّر اللون، لكنها بتغيّر طريقة تفكيرك فيه: بعض الصيغ أسهل في التعديل، وبعضها أوضح في القراءة."},
  {"h": "أسماء الألوان"},
  {"p": "فيه ١٤٠ اسم لون جاهز زي `red` و`tomato` و`gold`. سريعة للتجربة، ومش مناسبة للتصميم الحقيقي لأن درجاتها محدودة ومش متناسقة."},
  {"h": "hex"},
  {"p": "الصيغة الأشهر: `#` وبعدها ست خانات (أحمر أخضر أزرق). `#D4AF37` ده الذهبي بتاع المنصة. وممكن تكتبها مختصرة بثلاث خانات لما كل قناة مكررة: `#FFCC00` = `#FC0`."},
  {"code": "color: #D4AF37;\nbackground: #08080B;\nborder-color: #2A2A33;", "file": "style.css"},
  {"h": "rgb و rgba"},
  {"p": "`rgb(212 175 55)` نفس اللون بأرقام من ٠ لـ٢٥٥. و`rgba(0,0,0,.5)` بتضيف الشفافية كرقم من ٠ لـ١. الصيغة الحديثة `rgb(0 0 0 / 50%)` بتعمل نفس الحاجة."},
  {"code": "background: rgba(212, 175, 55, .12);\nbox-shadow: 0 8px 24px rgb(0 0 0 / 45%);", "file": "style.css"},
  {"h": "hsl: أسهل صيغة للتعديل"},
  {"p": "`hsl` بتحدد الدرجة على عجلة الألوان (٠–٣٦٠)، والتشبّع (نسبة اللون)، والإضاءة (نسبة الضوء). الميزة إنك تقدر تعمل عيلة ألوان متناسقة بتغيير الإضاءة بس: نفس الدرجة، إضاءات مختلفة."},
  {"code": "--gold: hsl(45 62% 52%);\n--gold-dark: hsl(45 62% 38%);\n--gold-light: hsl(45 62% 72%);", "file": "style.css"},
  {"h": "الشفافية والطبقات"},
  {"p": "لو عايز لون شفاف من غير ما تحسب rgba، استخدم `color-mix()` في المتصفحات الحديثة، أو خزّن اللون في متغير واستخدمه مع `rgb(... / ...)`. الأسهل: عرّف المتغيرات واشتغل بيها."},
  {"code": ":root {\n  --gold: #D4AF37;\n  --bg: #08080B;\n  --line: rgba(255,255,255,.08);\n}", "file": "style.css"},
  {"tip": "لو بتصمم ثيم أسود وذهبي، استخدم درجتين أو تلاتة من الذهبي (غامق، أساسي، فاتح) بدل لون واحد. العمق بييجي من التدرّج مش من لون واحد مسطح."},
  {"warn": "متستخدمش الشفافية بدل الألوان الغامقة في النص. نص بشفافية ٥٠٪ فوق خلفية داكنة بيبقى غير مقروء، وده مش تصميم ناعم — ده نص ضايع."}
 ],
 "quiz": [
  {"q": "إيه شكل اللون بـhex المختصر؟", "o": ["#D4AF37", "#FC0", "rgb(255,204,0)", "gold"], "a": 1, "why": "الاختصار بثلاث خانات لما كل قناة متكررة."},
  {"q": "إيه أسهل صيغة لعمل عيلة ألوان متناسقة؟", "o": ["hex", "hsl", "rgb", "أسماء الألوان"], "a": 1, "why": "بتغيّر الإضاءة والتشبع وتحافظ على نفس الدرجة."},
  {"q": "rgba(0,0,0,.5) معناها إيه؟", "o": ["أسود معتم", "أسود بشفافية ٥٠٪", "أبيض شفاف", "رمادي غامق"], "a": 1, "why": "الرقم الأخير هو الشفافية من ٠ لـ١."}
 ]
},
{
 "id": 15, "phase": "النصوص والألوان", "min": 12, "video": "",
 "title": "التباين: إزاي تتأكد إن النص مقروء فعلًا",
 "blocks": [
  {"p": "التباين هو الفرق بين لون النص ولون الخلفية. لو الفرق قليل، النص بيختفي — مش على شاشتك، عند الناس اللي بتقرا في الشمس أو عندهم ضعف نظر أو شاشة رخيصة."},
  {"h": "الأرقام اللي تهم"},
  {"p": "معيار WCAG بيطلب نسبة تباين ٤.٥:١ على الأقل للنص العادي، و٣:١ للنص الكبير (٢٤ بكسل أو ١٨.٦٦ عريض). وللعناصر التفاعلية زي الحدود والأيقونات المهمة: ٣:١."},
  {"h": "إزاي تحسبها"},
  {"p": "الحساب معتمد على سطوع الألوان النسبي. مش محتاج تحسبها بإيدك: افتح WebAIM Contrast Checker، حط لون النص والخلفية، وشوف النسبة والتقييم (Pass/Fail). جرّب لحد ما توصل لدرجة مقبولة."},
  {"code": "/* تباين ضعيف: ٢.٨:١ */\ncolor: #999;\nbackground: #fff;\n\n/* مقبول: ٧:١ */\ncolor: #595959;\nbackground: #fff;", "file": "style.css"},
  {"h": "الثيم الداكن"},
  {"p": "في الثيم الداكن، النص الرمادي الفاتح على الأسود بيكسر القاعدة بسرعة. خلي النص الأساسي قريب من الأبيض (`#EDEDF2`)، والنص الثانوي مش أقل من `#9A9AA8`، والحدود أوضح شوية من اللي بتحبه عينك."},
  {"code": "body {\n  background: #08080B;\n  color: #EDEDF2;        /* تباين عالي */\n}\n.muted {\n  color: #9A9AA8;        /* نص ثانوي */\n}", "file": "style.css"},
  {"h": "التباين مش اللون بس"},
  {"p": "الفرق في الحجم والوزن بيساعد كمان. نص صغير رمادي بتباين ٤.٥ مقبول نظريًا، لكنه متعب. لو النص مهم، كبّره أو غلّظه بدل ما تلعب في اللون."},
  {"tip": "قبل ما تنشر، شوف الصفحة في وضع الإضاءة العالية على الموبايل، أو صوّرها وقلّل سطوع الصورة. اللي بيفضل مقروء ده هو اللي مضمون."},
  {"warn": "التباين الضعيف مش اختيار جمالي. حد من كل ١٢ راجل عنده مشكلة في تمييز الألوان، ونص رمادي على رمادي بيبقى غير موجود بالنسبة له."}
 ],
 "quiz": [
  {"q": "إيه الحد الأدنى لتباين النص العادي؟", "o": ["٢:١", "٣:١", "٤.٥:١", "٧:١"], "a": 2, "why": "المعيار المتفق عليه ٤.٥:١ للنص العادي."},
  {"q": "إيه أفضل أداة للتحقق من التباين؟", "o": ["أدوات المطوّر بس", "WebAIM Contrast Checker", "برنامج تصميم", "مفيش أداة"], "a": 1, "why": "بتحسب النسبة بدقة وبتقولك Pass أو Fail."},
  {"q": "نص ثانوي على خلفية سودا — إيه الأنسب؟", "o": ["رمادي فاتح جداً", "رمادي متوسط بتباين مقبول زي #9A9AA8", "أسود", "لون الشفافية ٣٠٪"], "a": 1, "why": "لازم يفضل بتباين كافي مع الأسود."}
 ]
},
{
 "id": 16, "phase": "النصوص والألوان", "min": 12, "video": "",
 "title": "الحدود والزوايا: border و border-radius",
 "blocks": [
  {"p": "الحدود هي اللي بتفصل العناصر عن بعضها، والزوايا الدائرية هي اللي بتخلي الشكل أنعم. الاتنين تفاصيل بسيطة، لكنهم بيحددوا شخصية التصميم."},
  {"h": "border"},
  {"p": "الحد بيتكتب بثلاث قيم: السُمك، النوع، واللون. النوع الأشهر `solid`، وفيه `dashed` و`dotted`. من غير النوع، الحد مش بيظهر حتى لو كتبت السُمك واللون."},
  {"code": ".card {\n  border: 1px solid #2A2A33;\n}\n.divider {\n  border-top: 1px dashed #3A3A45;\n}", "file": "style.css"},
  {"p": "ممكن تنسّق كل جهة لوحدها: `border-top` و`border-inline-start`. `border-inline-start` بيتبع اتجاه الصفحة، فبيبقى يمين في العربي وشمال في الإنجليزي — أفضل من `border-right`."},
  {"h": "border-radius"},
  {"p": "بتدوّر الزوايا. قيمة واحدة للكل، أو أربع قيم بالترتيب: أعلى يمين، أعلى شمال، أسفل شمال، أسفل يمين (في الاتجاه الطبيعي). `999px` بتعمل شكل كبسولة كاملة."},
  {"code": ".btn { border-radius: 10px; }\n.pill { border-radius: 999px; }\n.avatar { border-radius: 50%; }", "file": "style.css"},
  {"p": "`border-radius: 50%` بتحوّل المربع لدائرة، بشرط إن العرض والارتفاع متساويين. لو مستطيل، هتطلع شكل بيضاوي."},
  {"h": "الحدود والمساحة"},
  {"p": "الحد بيزوّد الحجم الافتراضي للعنصر. مع `box-sizing: border-box` الحد بيدخل جوه العرض المحدد، فالقياسات بتفضل ثابتة. هنشوف دي بالتفصيل في درس الصندوق."},
  {"code": "* { box-sizing: border-box; }\n.card {\n  width: 320px;\n  padding: 20px;\n  border: 1px solid #2A2A33;\n  border-radius: 14px;\n}", "file": "style.css"},
  {"tip": "خلي نصف قطر الزوايا متسق: نفس القيمة لكل الكاردات والأزرار. الاختلاف العشوائي بيدّي إحساس إن التصميم مش مضبوط."},
  {"warn": "لو بتستخدم `border` مع `outline` في نفس الوقت للتأكيد على التركيز، اعرف إن `outline` مش بياخد مساحة ومش بيتأثر بالزوايا الدائرية في المتصفحات القديمة."}
 ],
 "quiz": [
  {"q": "إيه القيم التلاتة في border المختصر؟", "o": ["اللون، العرض، النوع", "السُمك، النوع، اللون", "النوع، اللون، الحجم", "الحجم، الزاوية، اللون"], "a": 1, "why": "الترتيب الشائع: سُمك ثم نوع ثم لون."},
  {"q": "إزاي تعمل شكل كبسولة (نصف دائرة في الأطراف)؟", "o": ["border-radius: 50%", "border-radius: 999px", "border-radius: 4px", "border: none"], "a": 1, "why": "قيمة كبيرة جداً بتخلي الأطراف دائرية بالكامل."},
  {"q": "إزاي تعمل دائرة من صورة؟", "o": ["border-radius: 8px", "border-radius: 50% مع عرض وارتفاع متساويين", "border: circle", "transform: round"], "a": 1, "why": "50% مع مربع متساوي الأضلاع بيعمل دائرة."}
 ]
},
{
 "id": 17, "phase": "النصوص والألوان", "min": 11, "video": "",
 "title": "الظلال: box-shadow و text-shadow",
 "blocks": [
  {"p": "الظل بيدي إحساس بالعمق: العنصر بيبان طالع من الصفحة. الظل الزيادة بيدّي إحساس بالرخص، والظل المدروس بيدي فخامة. الفرق في الشفافية والتمويه."},
  {"h": "الصيغة"},
  {"p": "`box-shadow: x y blur spread color`. الإزاحة الأفقية والرأسية، ثم التمويه، ثم الانتشار (اختياري)، ثم اللون. الإزاحة الرأسية الموجبة بتحط الظل تحت، وده اللي بيدي إحساس إن العنصر مرفوع."},
  {"code": ".card {\n  box-shadow: 0 10px 30px rgba(0,0,0,.35);\n}", "file": "style.css"},
  {"h": "ظل واحد ولا أكتر"},
  {"p": "ممكن تحط أكتر من ظل بفاصلة. الظل القريب الخفيف بيدي تحديد، والبعيد الواسع بيدي عمق. الجمع بينهم بيدي نتيجة أقرب للواقع من ظل واحد."},
  {"code": ".card {\n  box-shadow:\n    0 1px 2px rgba(0,0,0,.4),\n    0 16px 40px rgba(0,0,0,.35);\n}", "file": "style.css"},
  {"h": "inset: الظل الداخلي"},
  {"p": "كلمة `inset` بتحط الظل جوه العنصر، وبتستخدم لعمل إحساس بالحفر أو لإبراز حدود حقل داخل حاوية."},
  {"code": ".field {\n  box-shadow: inset 0 1px 3px rgba(0,0,0,.5);\n}", "file": "style.css"},
  {"h": "الظل الملون"},
  {"p": "الظل مش لازم يبقى أسود. ظل بلون العنصر نفسه بشفافية منخفضة بيدي إحساس بتوهّج ناعم، وده مناسب للأزرار الذهبية في ثيمنا."},
  {"code": ".btn-gold {\n  background: #D4AF37;\n  color: #111;\n  box-shadow: 0 8px 24px rgba(212,175,55,.28);\n}", "file": "style.css"},
  {"h": "الأداء"},
  {"p": "الظلال الكبيرة على عناصر كتير بتقلل أداء التمرير، خصوصاً على الموبايل. لو عندك عشرين كارد بظل ضخم، قلّل التمويه أو استخدم حدود بدل الظل في الشاشات الصغيرة."},
  {"tip": "للإحساس بالفخامة: ظل قريب جداً (١–٢ بكسل) بأسود شفاف ٤٠٪ + ظل بعيد واسع بشفافية ٢٥٪. مش ظل واحد غامق."},
  {"warn": "الظل مش بديل عن الحد. في الثيم الداكن، الظل الأسود على خلفية سودا مش بيبان خالص — استخدم حد فاتح شفاف عشان تفصل العناصر."}
 ],
 "quiz": [
  {"q": "إيه ترتيب قيم box-shadow؟", "o": ["اللون ثم التمويه", "الإزاحة الأفقية والرأسية ثم التمويه ثم اللون", "التمويه ثم اللون فقط", "اللون ثم الإزاحة"], "a": 1, "why": "x ثم y ثم blur ثم spread ثم اللون."},
  {"q": "إيه اللي بتعمله inset؟", "o": ["بتحط الظل جوه العنصر", "بتخفيه", "بتكبّره", "بتغيّر اللون"], "a": 0, "why": "`inset` بتخلي الظل داخلي."},
  {"q": "ليه الظل الأسود مش مفيد على خلفية سودا؟", "o": ["بطيء", "مش بيبان لأن مفيش فرق في السطوع", "بيغيّر الحجم", "بيشتغل على الموبايل بس"], "a": 1, "why": "الظل الأسود على أسود مش بيدي أي فصل بصري."}
 ]
},
]

EX = {
 13: {
  'brief': 'خلّي النص محاذي start، وشيل الخط من اللينك مع إبقاء تمييزه بوزن 600، وضيف text-underline-offset للينك اللي في .foot.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <p class="prose">نص</p>\n  <a href="/">لينك</a>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .prose { text-align: start; }\n    a { text-decoration: none; font-weight: 600; }\n  </style>\n</head>\n<body>\n  <p class="prose">نص</p>\n  <a href="/">لينك</a>\n</body>\n</html>',
  'tests': [
    {'t': '.prose محاذاته start', 'js': "return c.get('.prose','text-align')==='start';"},
    {'t': 'اللينك من غير خط تحت', 'js': "return c.get('a','text-decoration')==='none';"},
    {'t': 'اللينك بوزن 600', 'js': "return c.get('a','font-weight')==='600';"},
  ]},
 14: {
  'brief': 'عرّف متغيرين في :root للذهبي (#D4AF37) والخلفية (#08080B)، واستخدمهم في لون h1 وخلفية body، وحط خلفية شفافة بـrgba على .chip.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <h1>عنوان</h1>\n  <span class="chip">جديد</span>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    :root { --gold: #D4AF37; --bg: #08080B; }\n    body { background: var(--bg); }\n    h1 { color: var(--gold); }\n    .chip { background: rgba(212,175,55,.12); }\n  </style>\n</head>\n<body>\n  <h1>عنوان</h1>\n  <span class="chip">جديد</span>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه :root فيه --gold و --bg', 'js': "return /:root\\s*\\{[^}]*--gold/.test(code)&&/--bg/.test(code);"},
    {'t': 'h1 بيستخدم var(--gold)', 'js': "return /var\\(\\s*--gold\\s*\\)/.test(c.get('h1','color')||'');"},
    {'t': '.chip خلفيتها rgba', 'js': "return /rgba?\\(/.test(c.get('.chip','background')||c.get('.chip','background-color')||'');"},
  ]},
 15: {
  'brief': 'حط تباين صح للثيم الداكن: خلفية body #08080B، لون النص #EDEDF2، والنص الثانوي .muted بلون أفتح من #777 (زي #9A9AA8).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <p>نص</p>\n  <p class="muted">نص ثانوي</p>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    body { background: #08080B; color: #EDEDF2; }\n    .muted { color: #9A9AA8; }\n  </style>\n</head>\n<body>\n  <p>نص</p>\n  <p class="muted">نص ثانوي</p>\n</body>\n</html>',
  'tests': [
    {'t': 'خلفية body داكنة', 'js': "return c.get('body','background')==='#08080b'||c.get('body','background-color')==='#08080b';"},
    {'t': 'لون النص الأساسي فاتح', 'js': "var v=c.get('body','color')||'';return ['#ededf2','#ffffff','#fff','#f5f5f5'].indexOf(v)>-1;"},
    {'t': '.muted لونه مش غامق أوي (مش #777 أو أغمق)', 'js': "return ['#9a9aa8','#a0a0b0','#b0b0bd','#cccccc'].indexOf(c.get('.muted','color')||'')>-1;"},
  ]},
 16: {
  'brief': 'اعمل كارد بحد 1px solid #2A2A33 وزوايا 14px وحشو 20px، وزرار بشكل كبسولة (border-radius: 999px) بحد ذهبي.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="card">كارد</div>\n  <button class="pill">زرار</button>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    * { box-sizing: border-box; }\n    .card { border: 1px solid #2A2A33; border-radius: 14px; padding: 20px; }\n    .pill { border: 1px solid #D4AF37; border-radius: 999px; padding: 10px 20px; }\n  </style>\n</head>\n<body>\n  <div class="card">كارد</div>\n  <button class="pill">زرار</button>\n</body>\n</html>',
  'tests': [
    {'t': '.card فيه border 1px solid', 'js': "return /1px\\s+solid/.test(c.get('.card','border')||'');"},
    {'t': '.card زواياه 14px', 'js': "return c.get('.card','border-radius')==='14px';"},
    {'t': '.pill زواياه 999px', 'js': "return c.get('.pill','border-radius')==='999px';"},
    {'t': 'فيه box-sizing: border-box', 'js': "return /box-sizing\\s*:\\s*border-box/.test(code);"},
  ]},
 17: {
  'brief': 'حط على .card ظلين: قريب خفيف وبعيد واسع، وعلى .btn-gold ظل بلون ذهبي شفاف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="card">كارد</div>\n  <button class="btn-gold">اشترك</button>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .card {\n      box-shadow: 0 1px 2px rgba(0,0,0,.4), 0 16px 40px rgba(0,0,0,.35);\n    }\n    .btn-gold {\n      background: #D4AF37;\n      box-shadow: 0 8px 24px rgba(212,175,55,.28);\n    }\n  </style>\n</head>\n<body>\n  <div class="card">كارد</div>\n  <button class="btn-gold">اشترك</button>\n</body>\n</html>',
  'tests': [
    {'t': '.card فيه أكتر من ظل', 'js': "return (c.get('.card','box-shadow')||'').split('),').length>=2;"},
    {'t': '.btn-gold ظله بلون ذهبي (rgba)', 'js': "return /rgba\\(\\s*212/.test(c.get('.btn-gold','box-shadow')||'');"},
    {'t': 'الظل فيه تمويه (رقم تالت)', 'js': "return /(^|[,\\s])\\d+(px)?\\s+\\d+px\\s+\\d+px/.test(c.get('.card','box-shadow')||'');"},
  ]},
}
