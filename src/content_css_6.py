# -*- coding: utf-8 -*-
# كورس CSS — الدروس 22 إلى 26

LESSONS = [
{
 "id": 22, "phase": "ترتيب العناصر", "min": 12, "video": "",
 "title": "display: العنصر بياخد سطر لوحده ولا لأ",
 "blocks": [
  {"p": "قبل أي كلام عن Flexbox أو Grid، لازم تفهم `display`. الخاصية دي بتحدد شكل الصندوق نفسه: بياخد سطر كامل لوحده؟ بيقعد جنب اللي جنبه؟ ولا بيلف حوالين النص؟"},
  {"h": "القيم الأساسية"},
  {"p": "`block` زي `div` و`p` و`h1`: بياخد عرض السطر كله، وبيبدأ من سطر جديد. `inline` زي `span` و`a`: بياخد عرض الكلمة بس، ومابياخدش `width` ولا `height` ولا هوامش رأسية. `inline-block`: بيقعد جنب اللي جنبه زي `inline`، لكن بيتعامل معاه كصندوق كامل، فبتقدر تحدد عرضه وارتفاعه وحشوه."},
  {"code": "<span class=\"tag\">HTML</span>\n<span class=\"tag\">CSS</span>\n<span class=\"tag\">JS</span>", "file": "index.html"},
  {"code": ".tag {\n  display: inline-block;\n  padding: 6px 14px;\n  border-radius: 999px;\n  background: #1B1B22;\n}", "file": "style.css"},
  {"h": "ليه inline مش بياخد width؟"},
  {"p": "لأن `inline` جزء من سطر النص، ومفهومش إنه يكون صندوق مستقل. لو حددت `width` على عنصر `inline`، المتصفح بيتجاهلها. وده أشهر سبب إن حد يقول «كتبت العرض ومحصلش حاجة»."},
  {"h": "التحويل بينهم"},
  {"p": "أي عنصر تقدر تغيّر شكله بـ`display`. لينك `a` ينفع يبقى زرار بشكل كامل: `display: inline-block` مع حشو وخلفية. و`li` في القايمة ينفع يبقى `inline-block` عشان تعمل منيو أفقي من غير Flexbox."},
  {"code": "nav li { display: inline-block; margin-inline-end: 12px; }\nnav a { display: block; padding: 8px 12px; }", "file": "style.css"},
  {"h": "قيم تانية مهمة"},
  {"p": "`none` بيشيل العنصر من الصفحة خالص، ومش بياخد مساحة (عكس `visibility: hidden` اللي بيخفيه ويسيب مكانه). و`flex` و`grid` بيخلّوا العنصر حاوية لترتيب أبنائه، وهنتكلم عنهم في الدروس الجاية."},
  {"tip": "لو محتاج عنصر يقعد جنب التاني وياخد عرض وارتفاع، فكر في `inline-block` كحل سريع، وFlexbox كحل أنضف لو فيه أكتر من عنصرين."},
  {"warn": "`inline-block` بيحسّ بالمسافات في الكود: لو فيه سطر جديد بين عنصرين في HTML، بيظهر فراغ بينهم. الحل: شيل المسافة أو استخدم Flexbox مع `gap`."}
 ],
 "quiz": [
  {"q": "ليه width مش بتشتغل على عنصر display: inline؟", "o": ["لأن المتصفح فيه باج", "لأن inline جزء من سطر النص ومش صندوق مستقل", "لأن لازم height كمان", "لأن width للصور بس"], "a": 1, "why": "`inline` بيتعامل معاه كجزء من النص، فالعرض والارتفاع بيتجاهلوا."},
  {"q": "إيه الفرق بين display: none و visibility: hidden؟", "o": ["مفيش فرق", "none بيشيل المكان، وhidden بيسيب المكان فاضي", "hidden بيشيل المكان، وnone بيسيبه", "الاتنين بيسيبوا المكان"], "a": 1, "why": "`none` بيخرج من التخطيط خالص، `hidden` بيخفيه ويسيب مساحته."},
  {"q": "عايز ٣ لينكات يقعدوا جنب بعض وكل واحد ليه حشو وخلفية. أنسب قيمة؟", "o": ["inline", "block", "inline-block", "none"], "a": 2, "why": "`inline-block` بيقعد جنب غيره وبياخد حشو وأبعاد."}
 ]
},
{
 "id": 23, "phase": "ترتيب العناصر", "min": 14, "video": "",
 "title": "position: relative و absolute و fixed و sticky",
 "blocks": [
  {"p": "`position` بتخرج العنصر من التدفق العادي للصفحة أو بتعدّل مكانه. فيه خمس قيم، وكل واحدة ليها استخدام واضح."},
  {"h": "static: الافتراضي"},
  {"p": "كل عنصر في الصفحة `static` من غير ما تكتب حاجة. معناها إنه بيمشي في التدفق الطبيعي، و`top` و`left` و`right` و`bottom` مش بيأثروا عليه خالص."},
  {"h": "relative"},
  {"p": "`relative` بيسيب مكان العنصر في التدفق زي ما هو، وبيتحرك هو ظاهريًا بـ`top` و`left` من مكانه الأصلي. العناصر التانية مش بتتأثر بحركته، فمكانه القديم بيفضل محجوز. وأهم استخدام له: إنه يبقى «مرجع» للعناصر `absolute` اللي جواه."},
  {"h": "absolute"},
  {"p": "`absolute` بيخرج العنصر من التدفق خالص (مش بياخد مساحة)، وبيتحدد مكانه بالنسبة لأقرب أب عنده `position` غير `static`. لو مفيش أب كده، بيتحدد بالنسبة للصفحة كلها. ده أساس أي عنصر متراكب: شارة على صورة، قايمة منسدلة، أيقونة جوه زرار."},
  {"code": "<div class=\"card\">\n  <img src=\"cover.jpg\" alt=\"غلاف\">\n  <span class=\"badge\">جديد</span>\n</div>", "file": "index.html"},
  {"code": ".card { position: relative; }\n.badge {\n  position: absolute;\n  top: 10px;\n  inset-inline-start: 10px;\n  background: #D4AF37;\n  color: #111;\n  padding: 4px 10px;\n  border-radius: 8px;\n}", "file": "style.css"},
  {"p": "لاحظ `inset-inline-start`: نفس فكرة `left` لكن بتحترم اتجاه الصفحة. في صفحة عربية (RTL) بتبقى على اليمين، وفي صفحة إنجليزية على الشمال. استخدمها بدل `left` و`right` في أي موقع عربي."},
  {"h": "fixed"},
  {"p": "`fixed` بيخرج من التدفق وبيتثبت بالنسبة لنافذة المتصفح، فبيفضل في مكانه وانت بتنزل في الصفحة. الهيدر الثابت والزرار العائم بيستخدموه. خد بالك: لو فيه أب عنده `transform` أو `filter` أو `perspective`، العنصر الـ`fixed` بيتثبت بالنسبة للأب ده مش للشاشة، وده بيلخبط ناس كتير."},
  {"code": ".back-to-top {\n  position: fixed;\n  inset-block-end: 24px;\n  inset-inline-end: 24px;\n}", "file": "style.css"},
  {"h": "sticky"},
  {"p": "`sticky` خليط: العنصر بيتصرف عادي في التدفق، ولما توصل نقطة معينة في السكرول بيتثبت. لازم تحدد له `top` (أو `bottom`) عشان تعرف امتى يثبت. وعشان يشتغل، لازم محدش في الآباء يكون عنده `overflow: hidden`."},
  {"code": ".sidenote {\n  position: sticky;\n  top: 20px;\n}", "file": "style.css"},
  {"tip": "القاعدة العملية: `relative` للأب اللي عايز تحدد جواه حاجة، و`absolute` للحاجة نفسها، و`sticky` للعناوين اللي تفضل باينة وانت بتنزل."},
  {"warn": "لو `absolute` مش راضي يتحرك صح، السبب غالبًا إن مفيش أب عنده `position: relative`، فالعنصر بيتحدد بالنسبة للصفحة كلها وبيطلع في مكان غريب."}
 ],
 "quiz": [
  {"q": "عنصر absolute بيتحدد مكانه بالنسبة لإيه؟", "o": ["الصفحة دايمًا", "أقرب أب عنده position غير static", "العنصر اللي قبله", "الشاشة"], "a": 1, "why": "أقرب أب بـ`position` غير `static`، ولو مفيش فالصفحة."},
  {"q": "ليه بنحط position: relative على الأب؟", "o": ["عشان يبقى مرجع للابن absolute", "عشان يتحرك", "عشان يبقى sticky", "مش لازم"], "a": 0, "why": "الأب بـ`relative` بيبقى نقطة القياس للابن `absolute`."},
  {"q": "إيه اللي لازم يتحدد مع position: sticky؟", "o": ["width", "top أو bottom", "z-index بس", "float"], "a": 1, "why": "من غير `top` أو `bottom` العنصر مش هيعرف يثبت امتى."}
 ]
},
{
 "id": 24, "phase": "ترتيب العناصر", "min": 12, "video": "",
 "title": "z-index: مين فوق مين",
 "blocks": [
  {"p": "لما عنصرين يتداخلوا، مين يظهر فوق؟ الإجابة مش «اللي بعد في الكود» بس. فيه قاعدة اسمها سياق التكديس (stacking context) بتحكم الموضوع كله."},
  {"h": "الترتيب الطبيعي"},
  {"p": "من غير `z-index`، العناصر اللي بعد في الكود بترسم فوق اللي قبلها. والعناصر المحددة بـ`position` (غير `static`) بترسم فوق العناصر العادية."},
  {"h": "z-index"},
  {"p": "`z-index` بياخد رقم صحيح: الأكبر فوق. لكنه بيشتغل بس على العناصر اللي ليها `position` غير `static`، أو عناصر Flex/Grid. لو حطيته على عنصر `static` مش هيعمل حاجة."},
  {"code": ".menu {\n  position: absolute;\n  z-index: 20;\n}\n.overlay {\n  position: fixed;\n  inset: 0;\n  z-index: 10;\n}", "file": "style.css"},
  {"h": "سياق التكديس"},
  {"p": "أي عنصر عنده `z-index` مع `position`، أو `opacity` أقل من ١، أو `transform`، أو `filter`، بيعمل «صندوق» مستقل. أبنائه بيتقارنوا ببعض جوه الصندوق ده بس، ومش بينفعوا يطلعوا فوق حاجة بره الصندوق مهما كان الـ`z-index` بتاعهم كبير."},
  {"p": "ده سبب أشهر مشكلة: قايمة منسدلة بـ`z-index: 9999` بتفضل تحت عنصر تاني، لأن الأب بتاعها عنده `transform` أو `opacity`، فالقايمة محبوسة جوه سياق الأب."},
  {"code": "/* غلط: الأب عامل سياق، فالقايمة محبوسة جواه */\n.hero { transform: translateY(0); }\n.hero .dropdown { position: absolute; z-index: 9999; }", "file": "style.css"},
  {"h": "أرقام عملية"},
  {"p": "متحطش أرقام عشوائية كبيرة. نظّم الطبقات: المحتوى ١، القوايم ١٠، الهيدر الثابت ٢٠، الطبقة اللي بتغطي الصفحة ٣٠، التنبيهات ٤٠. كده أي حد يقرا الكود بيفهم الترتيب."},
  {"tip": "لو `z-index` مش شغال، ابحث في الآباء عن `transform` أو `opacity` أو `filter`. أغلب الحالات سببها سياق تكديس مش رقم غلط."},
  {"warn": "`z-index: 999999` مش حل. لو محتاج أرقام ضخمة، يبقى فيه سياق تكديس محبوس في مكان غلط ولازم تصلح الهيكل."}
 ],
 "quiz": [
  {"q": "z-index بيشتغل على أي عنصر؟", "o": ["أي عنصر", "العناصر اللي position بتاعها غير static أو أبناء Flex/Grid", "الصور بس", "العناصر اللي ليها class"], "a": 1, "why": "`z-index` محتاج سياق: `position` غير `static` أو عنصر Flex/Grid."},
  {"q": "ليه قايمة z-index: 9999 بتفضل تحت عنصر تاني؟", "o": ["الرقم صغير", "الأب بتاعها بيعمل سياق تكديس فبتحبس جواه", "المتصفح باج", "لازم !important"], "a": 1, "why": "سياق التكديس بيحبس الأبناء جوه الأب."},
  {"q": "أي خاصية من دول بتعمل سياق تكديس جديد؟", "o": ["color", "transform", "font-size", "padding"], "a": 1, "why": "`transform` (ومعاها `opacity` أقل من ١ و`filter`) بتعمل سياق تكديس."}
 ]
},
{
 "id": 25, "phase": "ترتيب العناصر", "min": 12, "video": "",
 "title": "float و clear: التاريخ ومتى تتجنبهم",
 "blocks": [
  {"p": "قبل Flexbox وGrid، كان `float` هو الطريقة الوحيدة تعمل أعمدة. لسه موجود في كود كتير، فمحتاج تفهمه، لكنك مش هتستخدمه في مشروع جديد."},
  {"h": "إيه اللي بيعمله float"},
  {"p": "`float: left` أو `right` بيطلّع العنصر من التدفق ويخليه يلزق في ناحية، والنص والعناصر الـ`inline` بيلفوا حواليه. ده أصله: صورة في مقال، النص يلف حواليها."},
  {"code": "<img class=\"thumb\" src=\"cover.jpg\" alt=\"غلاف\">\n<p>كلام طويل بيلف حوالين الصورة...</p>", "file": "index.html"},
  {"code": ".thumb {\n  float: inline-start;  /* بتحترم اتجاه الصفحة */\n  width: 160px;\n  margin-inline-end: 16px;\n}", "file": "style.css"},
  {"h": "مشكلة الأب اللي بيقع"},
  {"p": "لما كل أبناء عنصر يبقوا عائمين (`float`)، الأب بيحسب ارتفاعه صفر، لأنه مش شايف محتوى في التدفق. النتيجة: الخلفية والحدود بيختفوا. الحل الحديث: `display: flow-root` على الأب، أو Flexbox. الحل القديم: clearfix بـ`::after`."},
  {"code": "/* الحل الحديث */\n.card { display: flow-root; }\n\n/* الحل القديم اللي هتلاقيه في كود قديم */\n.clearfix::after {\n  content: \"\";\n  display: block;\n  clear: both;\n}", "file": "style.css"},
  {"h": "clear"},
  {"p": "`clear: both` بيمنع العنصر إنه يلزق جنب عنصر عائم، فبينزل تحته. ده اللي بيستخدم مع clearfix. في التصميم الحديث، `display: flex` على الأب بيلغي الحاجة لكل ده."},
  {"h": "القرار العملي"},
  {"p": "استخدم `float` في حالة واحدة بس: صورة أو شكل صغير عايز النص يلف حواليه. أي ترتيب أعمدة أو كروت أو منيو: Flexbox أو Grid. وده مش تفضيل ذوق، ده لأن `float` مش بيتعامل مع التوزيع والمسافات والترتيب على الموبايل."},
  {"tip": "لو لقيت كود قديم فيه `float: left` لكل الأعمدة، متكسرهوش على طول. بس لو بتضيف ميزة جديدة، حوّل الجزء ده لـFlexbox."},
  {"warn": "`float` + `width: 50%` + `border` = مجموع أكبر من ١٠٠٪، فالعنصر التاني بينزل تحت. الحل: `box-sizing: border-box` أو مسافات بـ`gap` مع Flex."}
 ],
 "quiz": [
  {"q": "ليه ارتفاع الأب بيبقى صفر لو أبنائه float؟", "o": ["لأن float بيخرجهم من التدفق", "لأن الأب مش محدد له height", "لأن المتصفح باج", "لأن لازم overflow"], "a": 0, "why": "العناصر العائمة مش بتدخل في حساب ارتفاع الأب."},
  {"q": "إيه الحل الحديث لمشكلة الأب اللي بيقع؟", "o": ["clearfix", "display: flow-root أو Flexbox", "z-index", "position: absolute"], "a": 1, "why": "`flow-root` بيحتوي العائمين من غير hacks."},
  {"q": "امتى float لسه مناسب؟", "o": ["ترتيب أعمدة", "منيو أفقي", "صورة النص يلف حواليها", "كروت متساوية"], "a": 2, "why": "ده استخدامه الأصلي والباقي بيتعمل بـFlex/Grid."}
 ]
},
{
 "id": 26, "phase": "ترتيب العناصر", "min": 11, "video": "",
 "title": "overflow: لما المحتوى يبقى أكبر من الصندوق",
 "blocks": [
  {"p": "أي صندوق ليه ارتفاع أو عرض محدد، والمحتوى جواه ممكن يبقى أكبر منه. `overflow` بتحدد يحصل إيه في الحالة دي."},
  {"h": "القيم"},
  {"p": "`visible` الافتراضي: المحتوى بيطلع بره الصندوق وباين. `hidden`: بيتقطع ومش باين، ومش بتقدر توصل له بالسكرول. `scroll`: بيتحط شريط تمرير دايمًا حتى لو مش محتاج. `auto`: شريط تمرير بس لو محتاج — ده اللي بتستخدمه في ٩٩٪ من الحالات."},
  {"code": ".chat {\n  height: 320px;\n  overflow-y: auto;\n}", "file": "style.css"},
  {"h": "overflow-x و overflow-y"},
  {"p": "تقدر تحدد كل اتجاه لوحده. `overflow-x: auto` مع `overflow-y: hidden` بيدّيك سكرول أفقي بس، وده مناسب لجدول عريض على الموبايل."},
  {"code": ".table-wrap { overflow-x: auto; }\n.table-wrap table { min-width: 640px; }", "file": "style.css"},
  {"h": "قطع النص بثلاث نقط"},
  {"p": "لو عايز سطر واحد بس والنص الطويل يتقطع بـ«…»، محتاج تلات خواص مع بعض: `white-space: nowrap` عشان مينزلش سطر، و`overflow: hidden`، و`text-overflow: ellipsis`. لو ناقص واحدة، مش هيشتغل."},
  {"code": ".title {\n  white-space: nowrap;\n  overflow: hidden;\n  text-overflow: ellipsis;\n}", "file": "style.css"},
  {"p": "ولأكتر من سطر، استخدم `-webkit-line-clamp` مع `display: -webkit-box`. مدعومة في كل المتصفحات الحديثة."},
  {"code": ".excerpt {\n  display: -webkit-box;\n  -webkit-line-clamp: 3;\n  -webkit-box-orient: vertical;\n  overflow: hidden;\n}", "file": "style.css"},
  {"h": "أثر جانبي مهم"},
  {"p": "`overflow: hidden` على أب بيمنع `position: sticky` جواه من الشغل، وبيمنع الظلال والقوايم المنسدلة من إنها تطلع بره الصندوق. لو حاجة اختفت فجأة، شوف الأب عنده `overflow` ولا لأ."},
  {"tip": "استخدم `overflow: auto` بدل `scroll`، لأن `scroll` بيحط شريط تمرير حتى لو المحتوى مش محتاج، وده بيبان وحش على الموبايل."},
  {"warn": "`overflow-x: auto` على الصفحة كلها معناه إن فيه عنصر أعرض من الشاشة. الأصلح تلاقي العنصر وتصلحه، مش تحط سكرول للصفحة."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين overflow: scroll و auto؟", "o": ["مفيش فرق", "scroll بيحط شريط دايمًا، وauto بس لو محتاج", "auto بيحط شريط دايمًا", "scroll للموبايل بس"], "a": 1, "why": "`scroll` دايمًا، `auto` حسب الحاجة."},
  {"q": "عايز نص طويل يقطع بثلاث نقط في سطر واحد. إيه اللازم؟", "o": ["text-overflow لوحده", "white-space: nowrap + overflow: hidden + text-overflow: ellipsis", "overflow: auto + height", "font-size صغير"], "a": 1, "why": "التلاتة مع بعض، وأي واحدة ناقصة بتوقف الأثر."},
  {"q": "أي مشكلة بيعملها overflow: hidden على الأب؟", "o": ["بيسرّع الصفحة", "بيمنع position: sticky جواه من الشغل", "بيمنع الخلفية", "بيغير الاتجاه"], "a": 1, "why": "الأب اللي فيه `overflow` بيمنع الابن `sticky` من الثبات."}
 ]
}
]

EX = {
 22: {
  'brief': 'اعمل منيو أفقي فيه ٣ لينكات: خلي .menu li تبقى inline-block، و.menu a تبقى block بحشو 8px 12px، وخلفية #1B1B22، ولون #F5F5F5، وزوايا 8px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <ul class="menu">\n    <li><a href="#">الرئيسية</a></li>\n    <li><a href="#">الكورسات</a></li>\n    <li><a href="#">تواصل</a></li>\n  </ul>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .menu { list-style: none; padding: 0; margin: 0; }\n    .menu li { display: inline-block; margin-inline-end: 12px; }\n    .menu a {\n      display: block;\n      padding: 8px 12px;\n      background: #1B1B22;\n      color: #F5F5F5;\n      border-radius: 8px;\n      text-decoration: none;\n    }\n  </style>\n</head>\n<body>\n  <ul class="menu">\n    <li><a href="#">الرئيسية</a></li>\n    <li><a href="#">الكورسات</a></li>\n    <li><a href="#">تواصل</a></li>\n  </ul>\n</body>\n</html>',
  'tests': [
    {'t': '.menu li بقت inline-block', 'js': "return c.get('.menu li','display')==='inline-block';"},
    {'t': '.menu a بقت block', 'js': "return c.get('.menu a','display')==='block';"},
    {'t': 'حشو اللينك 8px 12px', 'js': "return c.get('.menu a','padding')==='8px 12px';"},
    {'t': 'خلفية اللينك #1B1B22', 'js': "return c.get('.menu a','background')==='#1b1b22'||c.get('.menu a','background-color')==='#1b1b22';"},
  ]},
 23: {
  'brief': 'اعمل كارد فيه صورة وشارة: .card تبقى position: relative، و.badge تبقى absolute فوق الشمال بمسافة 10px، مع خلفية #D4AF37 ولون #111 وحشو 4px 10px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="card">\n    <div style="height:160px;background:#222"></div>\n    <span class="badge">جديد</span>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .card { position: relative; width: 280px; }\n    .badge {\n      position: absolute;\n      top: 10px;\n      inset-inline-start: 10px;\n      background: #D4AF37;\n      color: #111;\n      padding: 4px 10px;\n      border-radius: 8px;\n    }\n  </style>\n</head>\n<body>\n  <div class="card">\n    <div style="height:160px;background:#222"></div>\n    <span class="badge">جديد</span>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.card بقت relative', 'js': "return c.get('.card','position')==='relative';"},
    {'t': '.badge بقت absolute', 'js': "return c.get('.badge','position')==='absolute';"},
    {'t': 'الشارة فوق بمسافة 10px', 'js': "return c.get('.badge','top')==='10px';"},
    {'t': 'خلفية الشارة #D4AF37', 'js': "return c.get('.badge','background')==='#d4af37'||c.get('.badge','background-color')==='#d4af37';"},
  ]},
 24: {
  'brief': 'اعمل طبقتين: .menu تبقى absolute بـ z-index 20، و.overlay تبقى fixed بـ inset: 0 و z-index 10، وخلي .card تبقى position: relative عشان القايمة تتحبس جواه.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="card">\n    <div class="menu">قايمة</div>\n  </div>\n  <div class="overlay"></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .card { position: relative; height: 120px; background: #111; }\n    .menu { position: absolute; top: 0; inset-inline-start: 0; z-index: 20; background: #1B1B22; }\n    .overlay { position: fixed; inset: 0; z-index: 10; background: rgba(0,0,0,.4); }\n  </style>\n</head>\n<body>\n  <div class="card">\n    <div class="menu">قايمة</div>\n  </div>\n  <div class="overlay"></div>\n</body>\n</html>',
  'tests': [
    {'t': '.card بقت relative', 'js': "return c.get('.card','position')==='relative';"},
    {'t': '.menu عندها z-index: 20', 'js': "return c.get('.menu','z-index')==='20';"},
    {'t': '.overlay بقت fixed', 'js': "return c.get('.overlay','position')==='fixed';"},
    {'t': '.overlay بتغطي الشاشة بـinset: 0', 'js': "return c.get('.overlay','inset')==='0';"},
  ]},
 25: {
  'brief': 'حط صورة عائمة على الشمال داخل مقال: .thumb تبقى float: inline-start بعرض 160px وهامش 16px، وخلي الأب .article بيكتوي أبنائه بـdisplay: flow-root.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <article class="article">\n    <div class="thumb"></div>\n    <p>كلام طويل بيلف حوالين الصورة.</p>\n  </article>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .article { display: flow-root; background: #101014; padding: 16px; }\n    .thumb {\n      float: inline-start;\n      width: 160px;\n      height: 120px;\n      margin-inline-end: 16px;\n      background: #333;\n    }\n  </style>\n</head>\n<body>\n  <article class="article">\n    <div class="thumb"></div>\n    <p>كلام طويل بيلف حوالين الصورة.</p>\n  </article>\n</body>\n</html>',
  'tests': [
    {'t': '.thumb عائمة على الشمال', 'js': "return (c.get('.thumb','float')||'').indexOf('inline-start')>-1||c.get('.thumb','float')==='left';"},
    {'t': 'عرض الصورة 160px', 'js': "return c.get('.thumb','width')==='160px';"},
    {'t': 'الأب بيكتوي أبنائه', 'js': "return c.get('.article','display')==='flow-root'||/clear\\s*:\\s*both/.test(code);"},
  ]},
 26: {
  'brief': 'اعمل صندوق محادثة .chat بارتفاع 320px وسكرول رأسي بس لما يحتاج، وعنوان .title في سطر واحد بيتقطع بثلاث نقط.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <h2 class="title">عنوان طويل جدًا محتاج يتقطع بثلاث نقط في سطر واحد</h2>\n  <div class="chat"><p>رسالة ١</p><p>رسالة ٢</p><p>رسالة ٣</p></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .chat { height: 320px; overflow-y: auto; background: #101014; padding: 12px; }\n    .title {\n      width: 260px;\n      white-space: nowrap;\n      overflow: hidden;\n      text-overflow: ellipsis;\n    }\n  </style>\n</head>\n<body>\n  <h2 class="title">عنوان طويل جدًا محتاج يتقطع بثلاث نقط في سطر واحد</h2>\n  <div class="chat"><p>رسالة ١</p><p>رسالة ٢</p><p>رسالة ٣</p></div>\n</body>\n</html>',
  'tests': [
    {'t': '.chat ارتفاعه 320px', 'js': "return c.get('.chat','height')==='320px';"},
    {'t': 'سكرول رأسي بـauto', 'js': "return c.get('.chat','overflow-y')==='auto'||c.get('.chat','overflow')==='auto';"},
    {'t': 'العنوان في سطر واحد', 'js': "return (c.get('.title','white-space')||'').indexOf('nowrap')>-1;"},
    {'t': 'النص بيتقطع بثلاث نقط', 'js': "return c.get('.title','text-overflow')==='ellipsis'&&c.get('.title','overflow')==='hidden';"},
  ]}
}
