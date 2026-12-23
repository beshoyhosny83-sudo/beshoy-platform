# -*- coding: utf-8 -*-
# كورس CSS — الدروس 18 إلى 21

LESSONS = [
{
 "id": 18, "phase": "الصندوق والمسافات", "min": 14, "video": "",
 "title": "صندوق العنصر: المحتوى والحشو والحدود والهامش",
 "blocks": [
  {"p": "كل عنصر في الصفحة، من أصغر كلمة لأكبر قسم، هو صندوق مستطيل. الصندوق ده فيه أربع طبقات من جوه لبره: المحتوى، ثم الحشو، ثم الحدود، ثم الهامش. فهم الطبقات دي هو ٩٠٪ من التحكم في المسافات."},
  {"h": "الطبقات الأربع"},
  {"p": "المحتوى هو النص أو الصورة. الحشو (`padding`) مسافة جوه الصندوق بين المحتوى والحدود. الحدود (`border`) الخط اللي حوالين الصندوق. والهامش (`margin`) مسافة بره الصندوق بتفصله عن اللي جنبه."},
  {"code": ".card {\n  padding: 20px;      /* جوه */\n  border: 1px solid #2A2A33;\n  margin: 16px;       /* بره */\n}", "file": "style.css"},
  {"h": "الفرق العملي بين padding وmargin"},
  {"p": "الحشو بيكبر مساحة الخلفية والحدود، لأنه جزء من العنصر. الهامش بيبقى بره، والخلفية مش بتوصله. لو العنصر ليه لون خلفية وعايز المسافة تبقى بنفس اللون، استخدم الحشو. ولو عايز تفصله عن جاره، استخدم الهامش."},
  {"code": "<button class=\"btn\">اشترك</button>\n<button class=\"btn\">تفاصيل</button>", "file": "index.html"},
  {"code": ".btn {\n  background: #D4AF37;\n  color: #111;\n  padding: 12px 20px;  /* المسافة جوه بلون الزرار */\n  margin-inline-end: 8px; /* فاصل بين الزرارين */\n}", "file": "style.css"},
  {"h": "حساب الحجم"},
  {"p": "افتراضيًا، العرض اللي بتحدده هو عرض المحتوى بس. الحشو والحدود بيتزادوا عليه. عنصر `width: 300px` بحشو ٢٠ بكسل من كل ناحية وحد ١ بكسل هيبقى عرضه الحقيقي ٣٤٢ بكسل. ده اللي بيلخبط أغلب المبتدئين."},
  {"code": "/* العرض الظاهر = 300 + 20 + 20 + 1 + 1 = 342px */\n.box {\n  width: 300px;\n  padding: 20px;\n  border: 1px solid #000;\n}", "file": "style.css"},
  {"h": "اختصارات الحشو والهامش"},
  {"p": "قيمة واحدة للكل، أو قيمتين (رأسي ثم أفقي)، أو أربع قيم بالترتيب: فوق، يمين، تحت، شمال. و`margin: 0 auto` بتوسّط العنصر أفقيًا لو ليه عرض محدد."},
  {"code": ".a { padding: 12px; }\n.b { padding: 12px 24px; }\n.c { padding: 8px 16px 24px 16px; }\n.center { width: 800px; margin: 0 auto; }", "file": "style.css"},
  {"tip": "لو محتار تبدأ من فين: ابدأ بالحشو للعناصر اللي ليها خلفية أو حدود، والهامش للفصل بين الكتل. وبعدها شوف الشكل."},
  {"warn": "الهامش مش بيتحسب في عرض العنصر، فمش بيمنع السكرول الأفقي. العنصر اللي عرضه ١٠٠٪ وليه هامش أفقي هيعمل سكرول على الموبايل."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين padding وmargin؟", "o": ["مفيش فرق", "padding جوه الصندوق وmargin بره", "margin جوه وpadding بره", "الاتنين للحدود"], "a": 1, "why": "الحشو جوه العنصر، والهامش بيفصله عن غيره."},
  {"q": "عنصر width 200px وحشو 10px من كل ناحية وحد 1px — عرضه الحقيقي كام؟", "o": ["200", "220", "222", "202"], "a": 2, "why": "٢٠٠ + ١٠ + ١٠ + ١ + ١ = ٢٢٢ بكسل."},
  {"q": "إزاي توسّط عنصر ليه عرض ثابت؟", "o": ["margin: 0 auto", "padding: auto", "text-align: center", "float: center"], "a": 0, "why": "`margin: 0 auto` بتوزّع المساحة المتبقية على الجانبين."}
 ]
},
{
 "id": 19, "phase": "الصندوق والمسافات", "min": 12, "video": "",
 "title": "box-sizing: ليه كل مشاريعك محتاجة border-box",
 "blocks": [
  {"p": "المشكلة اللي شفتها في الدرس اللي فات — إن العرض الظاهر أكبر من اللي كتبته — ليها حل بسطر واحد بيتكتب في كل مشروع محترم. اسمه `box-sizing: border-box`."},
  {"h": "السلوك الافتراضي"},
  {"p": "القيمة الافتراضية `content-box` معناها إن `width` بتاعة المحتوى بس، والحشو والحدود بيتزادوا عليها. عشان كده عنصر بعرض ٥٠٪ وحشو ٢٠ بكسل بيطلع أعرض من نص الشاشة، والتصميم بيكسر."},
  {"h": "الحل"},
  {"p": "مع `border-box`، العرض اللي بتحدده بيشمل المحتوى والحشو والحدود. يعني `width: 300px` بتفضل ٣٠٠ بكسل مهما زوّدت حشو أو حدود. الحساب بيبقى بديهي، وده اللي بيمنع أغلب مشاكل التخطيط."},
  {"code": "*, *::before, *::after {\n  box-sizing: border-box;\n}", "file": "style.css"},
  {"p": "بنحطها على كل العناصر (`*`) وبرضه على `::before` و`::after`، لأن العناصر الوهمية دي بتتولد من غير ما تعلنها في HTML، ولو مش واخدة نفس القاعدة هيبقى فيه اختلاف."},
  {"h": "قبل وبعد"},
  {"p": "من غير border-box: عنصرين جنب بعض كل واحد ٥٠٪ وحشو ٢٠ بكسل = مجموع أعرض من الشاشة، والثاني بينزل تحت. مع border-box: الاتنين بيدخلوا في ٥٠٪ بالظبط."},
  {"code": ".row { display: flex; gap: 16px; }\n.half {\n  width: 50%;\n  padding: 20px;\n  border: 1px solid #333;\n}\n/* مع border-box العرض ثابت 50% ومش بيتأثر بالحشو */", "file": "style.css"},
  {"h": "استثناءات"},
  {"p": "الحشو بياخد مساحة من المحتوى الداخلي، فلو عندك صورة عايزها تملأ العنصر بالكامل من غير مسافة، متحطش حشو على العنصر نفسه — حط الحشو على حاوية حولين الصورة أو استخدم `object-fit`."},
  {"tip": "حط القاعدة دي في أول ملف CSS في أي مشروع جديد. بعدها كل قياساتك هتبقى متوقعة، وهتوفّر ساعات تصحيح."},
  {"warn": "لو بتشتغل على مشروع قديم مبني على content-box، متحطش border-box على كل حاجة مرة واحدة. القياسات كلها هتتغير، والتصميم هيتلخبط. حوّل الجزء اللي بتشتغل عليه بس."}
 ],
 "quiz": [
  {"q": "إيه الافتراضي في CSS لـbox-sizing؟", "o": ["border-box", "content-box", "padding-box", "margin-box"], "a": 1, "why": "الافتراضي content-box، والعرض بيشمل المحتوى بس."},
  {"q": "مع border-box، width: 300px معناها إيه؟", "o": ["المحتوى ٣٠٠ بس", "العنصر كله ٣٠٠ بما فيه الحشو والحدود", "٣٠٠ + الحشو", "٣٠٠ - الحشو"], "a": 1, "why": "الحشو والحدود بيدخلوا جوه الـ٣٠٠."},
  {"q": "ليه بنحطها على ::before و::after؟", "o": ["اختياري", "لأن العناصر الوهمية بتتولد من غير القاعدة", "لأنها أسرع", "عشان الطباعة"], "a": 1, "why": "لازم كل العناصر بما فيها الوهمية تاخد نفس الحساب."}
 ]
},
{
 "id": 20, "phase": "الصندوق والمسافات", "min": 11, "video": "",
 "title": "padding بالتفصيل: المسافات الداخلية",
 "blocks": [
  {"p": "الحشو هو المسافة بين المحتوى وحدود العنصر. بيدي المحتوى تنفّس، وبيخلي العناصر القابلة للضغط أكبر وأسهل في الاستخدام، خصوصاً على الموبايل."},
  {"h": "أشكال الكتابة"},
  {"p": "قيمة واحدة للجهات الأربع، أو قيمتين (فوق/تحت ثم يمين/شمال)، أو تلاتة (فوق، أفقي، تحت)، أو أربعة (فوق، يمين، تحت، شمال). الأربعة بتتكتب بالترتيب مع عقارب الساعة بدءًا من فوق."},
  {"code": ".a { padding: 16px; }\n.b { padding: 12px 24px; }\n.c { padding: 8px 16px 20px; }\n.d { padding: 4px 8px 12px 8px; }", "file": "style.css"},
  {"h": "الاتجاه بدل يمين وشمال"},
  {"p": "في صفحة عربية، `padding-right` و`padding-left` مش هيتصرفوا صح لو الصفحة اتقلبت لإنجليزي. الأفضل `padding-inline-start` و`padding-inline-end`، لأنهم بيتبعوا اتجاه الصفحة. وفيه `padding-block-start` و`padding-block-end` للرأسي."},
  {"code": ".note {\n  padding-inline-start: 14px;\n  border-inline-start: 3px solid #D4AF37;\n}", "file": "style.css"},
  {"h": "أهداف اللمس"},
  {"p": "على الموبايل، أي زرار أو لينك محتاج مساحة ضغط ٤٤×٤٤ بكسل على الأقل. الحشو هو أسهل طريقة توصل بيها للحجم ده من غير ما تغيّر حجم الخط."},
  {"code": ".btn {\n  font-size: 1rem;\n  padding: 12px 20px;   /* الارتفاع الناتج ~44px */\n}", "file": "style.css"},
  {"h": "الحشو مش بيورّث"},
  {"p": "لو حطيت حشو على حاوية، الأبناء مش بياخدوه — بيبقى مسافة جوه الحاوية بس. ولو عايز كل عنصر جوه يبقى ليه نفس المسافة، حط القاعدة على الأبناء مباشرة أو استخدم `gap` في Flex/Grid."},
  {"code": ".list { display: flex; flex-direction: column; gap: 12px; }\n.list > a { padding: 10px 12px; }", "file": "style.css"},
  {"tip": "لو بتعمل زرار أو كارت، ابدأ بحشو ١٢–٢٠ بكسل أفقيًا. ده بيغطي أغلب الحالات، وبتعدّل بعدها حسب الشكل."},
  {"warn": "الحشو بيزوّد حجم العنصر مع content-box، وممكن يكسر التخطيط. مع border-box الحساب ثابت — وده سبب تاني إنك تحط border-box من الأول."}
 ],
 "quiz": [
  {"q": "padding: 12px 24px معناها إيه؟", "o": ["١٢ فوق وتحت و٢٤ يمين وشمال", "١٢ يمين وشمال و٢٤ فوق وتحت", "١٢ و٢٤ و١٢ و٢٤", "٢٤ في الأربع جهات"], "a": 0, "why": "القيمة الأولى رأسي والثانية أفقي."},
  {"q": "إيه الأنسب للاتجاه في صفحة عربية؟", "o": ["padding-right", "padding-inline-start", "padding-left", "padding-start"], "a": 1, "why": "الخصائص المنطقية بتتبع اتجاه الصفحة."},
  {"q": "أقل مساحة لمس مريحة على الموبايل؟", "o": ["٢٤×٢٤", "٣٠×٣٠", "٤٤×٤٤", "٦٠×٦٠"], "a": 2, "why": "٤٤ بكسل هو الحد الأدنى الشائع لأهداف اللمس."}
 ]
},
{
 "id": 21, "phase": "الصندوق والمسافات", "min": 12, "video": "",
 "title": "margin وانهيار الهوامش: المشكلة اللي بتخبّط الكل",
 "blocks": [
  {"p": "الهامش بيفصل العناصر، لكنه بيتصرف بشكل غريب في حالة واحدة: لما عنصرين رأسيين متتاليين ليهم هوامش، المتصفح بياخد الأكبر منهم مش مجموعهم. ده اسمه انهيار الهوامش."},
  {"h": "الانهيار"},
  {"p": "لو عندك فقرة تحتها ٣٠ بكسل، وعنوان فوقه ٢٠ بكسل، المسافة بينهم هتبقى ٣٠ مش ٥٠. المتصفح بياخد الأكبر. وده مش خطأ، ده سلوك معتمد في CSS."},
  {"code": "h2 { margin-bottom: 20px; }\np  { margin-top: 30px; }\n/* المسافة بينهم 30px مش 50px */", "file": "style.css"},
  {"h": "إمتى بيحصل"},
  {"p": "بيحصل بين العناصر الرأسية المتجاورة، وبين الأب وأول ابن لو مفيش حشو أو حد بينهم. ومش بيحصل مع Flex وGrid، ولا مع عناصر عائمة، ولا لو فيه حشو أو حد فاصل."},
  {"h": "الحلول العملية"},
  {"p": "أول حل: استخدم `gap` مع Flex أو Grid بدل الهوامش، وبكده تتحكم في المسافة بدقة. تاني حل: خلّي الهوامش في اتجاه واحد بس (تحت كل عنصر) عشان تمنع التعارض من الأساس. تالت حل: استخدم `padding` على الحاوية بدل هامش الابن الأول."},
  {"code": ".stack {\n  display: flex;\n  flex-direction: column;\n  gap: 20px;\n}\n.stack > * { margin: 0; }", "file": "style.css"},
  {"h": "الهامش السالب"},
  {"p": "الهامش ممكن يبقى بالسالب، وساعتها بيسحب العنصر للداخل أو للأعلى. بيستخدم في الحيل البصرية زي تداخل الكاردات، لكنه بيصعّب القراءة على المبتدئ — استخدمه بحساب."},
  {"code": ".pull-up { margin-top: -20px; }", "file": "style.css"},
  {"tip": "قاعدة سهلة تمنع ٩٠٪ من مشاكل الهوامش: `margin` في اتجاه واحد بس (عادة تحت)، والمسافات بين العناصر بـ`gap` في Flex/Grid."},
  {"warn": "الانهيار ممكن يخلّي عنصر جوه حاوية يطلع بهامشه بره الحاوية، وده بيلخبط الخلفيات. الحل: `padding` على الحاوية أو `display: flow-root` عليها."}
 ],
 "quiz": [
  {"q": "عنصرين رأسيين، الأول تحته ٣٠ والتاني فوقه ٢٠ — المسافة كام؟", "o": ["٥٠", "٣٠", "٢٠", "١٠"], "a": 1, "why": "المتصفح بياخد الأكبر من الهامشين المتلاقيين."},
  {"q": "إمتى مبيحصلش انهيار هوامش؟", "o": ["دايمًا بيحصل", "مع Flex وGrid", "مع الفقرات بس", "لو الهوامش كبيرة"], "a": 1, "why": "Flex وGrid بيعاملوا المسافات بطريقة مختلفة."},
  {"q": "إيه أفضل بديل للمسافات بين عناصر متتالية؟", "o": ["هوامش على كل عنصر", "gap في Flex/Grid", "br", "padding على الأب بس"], "a": 1, "why": "`gap` بيدي مسافة محددة من غير تعارض."}
 ]
},
]

EX = {
 18: {
  'brief': 'اعمل كارد فيه حشو 20px وحد 1px وزوايا 12px وهامش 16px، وخلفية #111، وخلي الصندوق width: 300px مع box-sizing: border-box.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="card">كارت</div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    * { box-sizing: border-box; }\n    .card {\n      width: 300px;\n      padding: 20px;\n      border: 1px solid #2A2A33;\n      border-radius: 12px;\n      margin: 16px;\n      background: #111;\n    }\n  </style>\n</head>\n<body>\n  <div class="card">كارت</div>\n</body>\n</html>',
  'tests': [
    {'t': '.card حشو 20px', 'js': "return c.get('.card','padding')==='20px';"},
    {'t': '.card هامش 16px', 'js': "return c.get('.card','margin')==='16px';"},
    {'t': '.card عرضه 300px', 'js': "return c.get('.card','width')==='300px';"},
    {'t': 'فيه box-sizing: border-box', 'js': "return /box-sizing\\s*:\\s*border-box/.test(code);"},
  ]},
 19: {
  'brief': 'حط القاعدة العالمية box-sizing: border-box على * و ::before و ::after، وخلي .half عرضه 50% بحشو 20px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="row"><div class="half">أ</div><div class="half">ب</div></div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    *, *::before, *::after { box-sizing: border-box; }\n    .row { display: flex; gap: 16px; }\n    .half { width: 50%; padding: 20px; border: 1px solid #333; }\n  </style>\n</head>\n<body>\n  <div class="row"><div class="half">أ</div><div class="half">ب</div></div>\n</body>\n</html>',
  'tests': [
    {'t': 'القاعدة على *', 'js': "return /\\*\\s*\\{[^}]*box-sizing\\s*:\\s*border-box/.test(code)||/\\*\\s*,[^{]*\\{[^}]*box-sizing\\s*:\\s*border-box/.test(code);"},
    {'t': 'القاعدة على ::before', 'js': "return /::before/.test(code);"},
    {'t': 'القاعدة على ::after', 'js': "return /::after/.test(code);"},
    {'t': '.half عرضه 50%', 'js': "return c.get('.half','width')==='50%';"},
  ]},
 20: {
  'brief': 'اعمل زرار بحشو 12px رأسي و20px أفقي، وحط على .note حشو بداية 14px باستخدام الخاصية المنطقية (padding-inline-start).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <button class="btn">اشترك</button>\n  <div class="note">ملاحظة</div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .btn { padding: 12px 20px; background: #D4AF37; color: #111; border: 0; }\n    .note { padding-inline-start: 14px; border-inline-start: 3px solid #D4AF37; }\n  </style>\n</head>\n<body>\n  <button class="btn">اشترك</button>\n  <div class="note">ملاحظة</div>\n</body>\n</html>',
  'tests': [
    {'t': '.btn حشو 12px 20px', 'js': "return c.get('.btn','padding')==='12px 20px';"},
    {'t': '.note فيه padding-inline-start', 'js': "return c.get('.note','padding-inline-start')==='14px';"},
    {'t': 'مفيش padding-right/left في .note', 'js': "return c.get('.note','padding-right')===null&&c.get('.note','padding-left')===null;"},
  ]},
 21: {
  'brief': 'استخدم Flex column مع gap: 20px بدل الهوامش، وخلّي أولاد الحاوية margin: 0، وحط على .pull-up هامش سالب -20px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="stack"><h2>عنوان</h2><p>فقرة</p></div>\n  <div class="pull-up">مسحوب لفوق</div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .stack { display: flex; flex-direction: column; gap: 20px; }\n    .stack > * { margin: 0; }\n    .pull-up { margin-top: -20px; }\n  </style>\n</head>\n<body>\n  <div class="stack"><h2>عنوان</h2><p>فقرة</p></div>\n  <div class="pull-up">مسحوب لفوق</div>\n</body>\n</html>',
  'tests': [
    {'t': '.stack فيه display: flex', 'js': "return c.get('.stack','display')==='flex';"},
    {'t': '.stack فيه gap: 20px', 'js': "return c.get('.stack','gap')==='20px';"},
    {'t': 'أولاد .stack هوامشهم 0', 'js': "return c.get('.stack > *','margin')==='0';"},
    {'t': '.pull-up هامش سالب', 'js': "return /^-/.test(c.get('.pull-up','margin-top')||'');"},
  ]},
}
