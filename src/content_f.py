# -*- coding: utf-8 -*-
# كورس HTML — دروس جديدة (٣٤–٣٧)

LESSONS = [
{
 "id": 34, "phase": "النص", "min": 9, "video": "",
 "title": "التعليقات ومسافات الكود: إزاي تنظم ملفك",
 "blocks": [
  {"p": "التعليق كلام في الكود المتصفح بيتجاهله تماماً، مش بيظهر للزائر. بنستخدمه لتلات حاجات: نعلّم أقسام الملف، نوضّح سطر معقّد، ونوقف كود مؤقتاً بدون ما نمسحه."},
  {"h": "شكل التعليق"},
  {"p": "التعليق في HTML بيتكتب بين `<!--` و`-->`، وينفع يكون في سطر واحد أو في كذا سطر. مش بيتعرض في الصفحة، لكنه موجود في مصدر الصفحة."},
  {"code": "<!-- رأس الموقع، هيتكرر في كل الصفحات -->\n<header>\n  <h1>بيشوي حسني فور بروجرامينج</h1>\n</header>\n\n<!-- <p>كلام قديم، هستخدمه بعدين</p> -->", "file": "index.html"},
  {"h": "التعليق مش مكان أسرار"},
  {"p": "أي حد بيفتح الصفحة ويشوف مصدرها بيقرا تعليقاتك. متكتبش فيها كلمة سر ولا مفتاح API ولا ملاحظة عن عميل. ولو الكود ده على GitHub، التعليق بيبقى في تاريخ المشروع للأبد."},
  {"h": "المسافات: المتصفح بيختصرها"},
  {"p": "أي عدد من المسافات أو الأسطر بين الكلمات بيتعرض كمسافة واحدة. عشان كده تقدر تقسّم كودك على أسطر بشكل مريح، والمتصفح مش هيتأثر. المسافات دي اسمها whitespace."},
  {"code": "<p>كلمة      كلمة\n\nكلمة</p>\n<!-- هتظهر: كلمة كلمة كلمة -->", "file": "index.html"},
  {"p": "الاستثناء الوحيد اللي شفته: `pre`. جواها المسافات والأسطر بتتحفظ زي ما هي، عشان كده الكود بيتعرض صح."},
  {"h": "الترتيب والمسافة البادئة"},
  {"p": "حط كل عنصر ابن جوه أبوه بمسافتين زيادة. مش إجبار على المتصفح، لكنه بيخليك تشوف الشجرة بعينك: فين العنصر بيبدأ وفين بيقفل. وأول ما الشجرة تتلخبط، الأخطاء بتزيد."},
  {"code": "<main>\n  <section>\n    <h2>العنوان</h2>\n    <p>فقرة جوه القسم.</p>\n  </section>\n</main>", "file": "index.html"},
  {"tip": "قبل ما تسلّم أي صفحة، امسح التعليقات المؤقتة اللي فيها كود ميت. سيب بس التعليقات اللي بتشرح قرار."},
  {"warn": "التعليق مينفعش يتداخل: `<!-- <!-- --> -->` غلط. لو محتاج تعطّل جزء فيه تعليق، شيله بالكامل أو غيّر طريقة التعطيل."}
 ],
 "quiz": [
  {"q": "إزاي تكتب تعليق في HTML؟", "o": ["// تعليق", "/* تعليق */", "<!-- تعليق -->", "# تعليق"], "a": 2, "why": "صيغة التعليق في HTML هي `<!-- -->`."},
  {"q": "التعليق بيظهر للزائر؟", "o": ["أيوه زي النص", "لأ، بس موجود في مصدر الصفحة", "أيوه بلون رمادي", "لأ ومش موجود في المصدر"], "a": 1, "why": "المتصفح بيتجاهله، لكن أي حد يشوف المصدر بيقراه."},
  {"q": "إيه اللي بيحصل للمسافات الزايدة بين الكلمات؟", "o": ["بتتعرض زي ما هي", "بتتحول لمسافة واحدة", "بتتشال خالص", "بتعمل سطر جديد"], "a": 1, "why": "المتصفح بيختصر أي مسافات متكررة لمسافة واحدة."}
 ]
},
{
 "id": 35, "phase": "القوايم والروابط", "min": 11, "video": "",
 "title": "لينكات الإيميل والتليفون: mailto و tel",
 "blocks": [
  {"p": "لينك مش لازم يودّي لصفحة. ممكن يفتح برنامج الإيميل، أو يتصل برقم، أو يفتح واتساب. الشكل واحد: وسم `a` مع `href`، لكن قيمة `href` ليها بروتوكول مختلف."},
  {"h": "mailto: يفتح الإيميل"},
  {"p": "لو حطيت `mailto:` قبل العنوان، الضغط على اللينك بيفتح برنامج البريد عنده وبيحط العنوان جاهز. وممكن تضيف موضوع الرسالة كمان بـ`subject`."},
  {"code": "<a href=\"mailto:beshoyhosny83@gmail.com\">ابعتلي إيميل</a>\n<a href=\"mailto:beshoyhosny83@gmail.com?subject=استفسار عن الكورس\">استفسار</a>", "file": "contact.html"},
  {"p": "الجزء اللي بعد علامة الاستفهام اسمه query string، وبيتبعت كباراميترات. لو الموضوع فيه مسافات، المتصفح بيكودّها تلقائيًا، لكن لو بتكتبها بإيدك حط `%20` مكان المسافة."},
  {"h": "tel: يتصل"},
  {"p": "`tel:` بيفتح تطبيق الاتصال بالرقم. على الموبايل ده بيبقى مفيد جداً، وعلى الكمبيوتر ممكن يفتح سكايب أو ميفتحش حاجة لو مفيش تطبيق. اكتب الرقم بصيغة دولية من غير مسافات."},
  {"code": "<a href=\"tel:+201551454381\">+20 155 145 4381</a>", "file": "contact.html"},
  {"p": "لاحظ إن النص الظاهر ممكن يكون مقروء (فيها مسافات)، لكن الرقم في `href` لازم يكون نضيف: علامة زائد وكود الدولة والرقم بس."},
  {"h": "روابط التواصل التانية"},
  {"p": "واتساب: لينك زي `https://wa.me/201551454381` بيفتح محادثة مع الرقم. تلجرام: `https://t.me/username`. دي لينكات عادية بـ`https`، مش بروتوكول خاص."},
  {"code": "<a href=\"https://wa.me/201551454381\" target=\"_blank\" rel=\"noopener\">كلّمني على واتساب</a>", "file": "contact.html"},
  {"tip": "خلي لينك الإيميل في الفوتر دايماً، لأنه أول حاجة بيدوّر عليها العميل. وحط جنبه لينك تليفون للشغل السريع."},
  {"warn": "لينك `mailto` بيفتح برنامج البريد عند الزائر، ومش بيبعت رسالة لوحده. ولو الزائر مش عامل إعداد بريد على جهازه، ممكن ميحصلش حاجة — عشان كده وجود فورم على الموقع مهم."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله لينك mailto؟", "o": ["بيبعت الإيميل على طول", "بيفتح برنامج البريد بعنوان المرسل إليه جاهز", "بيفتح صفحة ويب", "بيحمّل ملف"], "a": 1, "why": "الرسالة مش بتتبعت غير لما المستخدم يبعتها من برنامجه."},
  {"q": "إزاي تحط موضوع الرسالة في لينك الإيميل؟", "o": ["mailto:mail?subject=الموضوع", "mailto:mail#الموضوع", "mailto:mail/الموضوع", "مينفعش"], "a": 0, "why": "بعد علامة الاستفهام بتيجي الباراميترات زي subject."},
  {"q": "الشكل الصح للرقم في لينك tel؟", "o": ["tel:0100 000 0000", "tel:+201551454381", "tel:+20 155 145 4381", "tel:201551454381 (بدون +)"], "a": 1, "why": "علامة زائد وكود الدولة والرقم من غير مسافات."}
 ]
},
{
 "id": 36, "phase": "القوايم والروابط", "min": 12, "video": "",
 "title": "target و rel: اللينك يفتح فين وأمانه",
 "blocks": [
  {"p": "كل لينك ليه سلوك افتراضي: بيفتح في نفس التبويب. لو عايزه يفتح في تبويب جديد، فيه خاصية `target`. ومعها بتيجي مسؤولية أمان اسمها `rel`."},
  {"h": "target=\"_blank\""},
  {"p": "القيمة `_blank` بتفتح اللينك في تبويب أو نافذة جديدة. مفيدة للينكات الخارجية اللي مش عايز الزائر يسيب موقعك عشانها. ومش مناسبة لكل لينك: التنقل جوه موقعك لازم يفضل في نفس التبويب."},
  {"code": "<a href=\"https://github.com/beshoyhosny83-sudo\" target=\"_blank\" rel=\"noopener\">حسابي على GitHub</a>", "file": "index.html"},
  {"h": "rel=\"noopener\": ليه مهمة"},
  {"p": "الصفحة الجديدة لما بتتفتح بـ`_blank`، المتصفح القديم كان بيديها وصول محدود لصفحتك عن طريق `window.opener`. `noopener` بتقطع الوصول ده، فالصفحة الجديدة متقدرش تغيّر صفحتك ولا تعمل تحويل مفاجئ."},
  {"p": "و`noreferrer` بتمنع إرسال عنوان صفحتك للجهة التانية. `noopener` كافية للحماية، و`noreferrer` زيادة في الخصوصية. الأحدث من المتصفحات بيعامل `_blank` كأنها `noopener` تلقائي، لكن الأفضل تكتبها بوضوح عشان المتصفحات القديمة."},
  {"code": "<a href=\"https://example.com\" target=\"_blank\" rel=\"noopener noreferrer\">موقع خارجي</a>", "file": "index.html"},
  {"h": "rel=\"nofollow\" و sponsored"},
  {"p": "لما تحط لينك مدفوع أو لينك في تعليق مستخدم، جوجل بيطلب منك تعليمه بـ`rel=\"sponsored\"` أو `nofollow` عشان متبانش كأنك بتوصي بيه. مش قاعدة إجبارية، لكنها ممارسة صح في السيو."},
  {"h": "target على الأسماء"},
  {"p": "ممكن تحط اسم بدل `_blank`، والمتصفح بيفتح اللينك في نفس التبويب المسمّى بالاسم ده. مفيدة في حالات نادرة زي معاينة في نافذة جانبية، ومش محتاجها في البداية."},
  {"tip": "قاعدة بسيطة: لينك جوه موقعك من غير target، لينك خارجي بـ`_blank` و`rel=\"noopener\"`."},
  {"warn": "`target=\"_blank\"` من غير `rel=\"noopener\"` على لينك خارجي بتسيب ثغرة في المتصفحات القديمة، والمراجعات الأمنية بتعتبرها ملاحظة جدية."}
 ],
 "quiz": [
  {"q": "إزاي تخلي اللينك يفتح في تبويب جديد؟", "o": ["target=\"_new\"", "target=\"_blank\"", "rel=\"blank\"", "href=\"_blank\""], "a": 1, "why": "القيمة المعتمدة هي `_blank`."},
  {"q": "إيه وظيفة rel=\"noopener\"؟", "o": ["بتسرّع التحميل", "بتمنع الصفحة الجديدة من الوصول لصفحتك عن طريق window.opener", "بتخفي اللينك", "بتفتحه في نفس التبويب"], "a": 1, "why": "بتقطع الوصول ده وتمنع التلاعب بالصفحة الأصلية."},
  {"q": "لينك مدفوع أو إعلان — إيه الأنسب؟", "o": ["rel=\"nofollow\" أو sponsored", "target=\"_blank\" بس", "مفيش حاجة", "rel=\"dofollow\""], "a": 0, "why": "تعليم اللينك كمدفوع ممارسة صح في السيو."}
 ]
},
{
 "id": 37, "phase": "الوسائط", "min": 10, "video": "",
 "title": "figure و figcaption: صورة بتعليق",
 "blocks": [
  {"p": "صورة في صفحة غالباً ليها تعليق: اسم، مصدر، أو شرح. لو حطيت الصورة والتعليق كفقرتين منفصلتين، الربط بينهم مش واضح للمتصفح ولا لقارئ الشاشة. الوسم `figure` بيحل ده."},
  {"h": "الشكل"},
  {"p": "`figure` حاوية للوسيط (صورة، رسم، كود، جدول)، و`figcaption` جواها وبتكون أول عنصر أو آخر عنصر. التعليق ده جزء من الصورة دلالياً."},
  {"code": "<figure>\n  <img src=\"images/hero.jpg\" alt=\"صفحة الموقع على الموبايل\">\n  <figcaption>الشكل ١: الصفحة على شاشة ٣٦٠ بكسل.</figcaption>\n</figure>", "file": "article.html"},
  {"h": "الفرق عن alt"},
  {"p": "`alt` نص بديل للصورة لما متتحمّلش أو لقارئ الشاشة. `figcaption` تعليق ظاهر لكل الناس. لو الصورة مش محتاجة تعليق ظاهر، متحطش `figcaption`؛ ولو الصورة زخرفية ومش ليها معنى، سيبة `alt=\"\"` فاضي."},
  {"h": "أكتر من صورة في figure واحدة"},
  {"p": "ينفع تحط مجموعة صور جوه `figure` واحد وتعليق واحد يشرحهم. مناسب للمقارنات قبل وبعد، أو خطوات مرقّمة بالصور."},
  {"code": "<figure>\n  <img src=\"images/before.png\" alt=\"قبل التعديل\">\n  <img src=\"images/after.png\" alt=\"بعد التعديل\">\n  <figcaption>قبل وبعد تحسين سرعة الصفحة.</figcaption>\n</figure>", "file": "article.html"},
  {"h": "التنسيق"},
  {"p": "افتراضيًا `figure` ليها هامش علوي وسفلي. بالـCSS بتتحكم في المسافة والمحاذاة، وممكن تخلي التعليق بخط أصغر ولون أهدى عشان ميزاحمش الصورة."},
  {"code": "figure {\n  margin: 24px 0;\n}\nfigcaption {\n  font-size: 13px;\n  color: #8A8A99;\n  margin-top: 8px;\n}", "file": "style.css"},
  {"tip": "لو الصورة جزء من الشرح (زي رسم بياني)، التعليق مش رفاهية: بيقول الرقم والمعنى. اكتبه كأنه بيوصف الصورة للي مش شايفها."},
  {"warn": "متحطش `figcaption` بره `figure`. الوسم ده معناه إنه تعليق على الشكل اللي جواه، ولو حطيته لوحده بيبقى بلا معنى."}
 ],
 "quiz": [
  {"q": "فين مكان figcaption الصح؟", "o": ["بره figure", "جوه figure كأول أو آخر عنصر", "جوه img", "في head"], "a": 1, "why": "لازم تكون جوه `figure` عشان التعليق يبقى مرتبط بالوسيط."},
  {"q": "إيه الفرق بين alt و figcaption؟", "o": ["مفيش فرق", "alt نص بديل لما الصورة متظهرش، وfigcaption تعليق ظاهر", "figcaption للصور الكبيرة بس", "alt بيتكتب في CSS"], "a": 1, "why": "الاتنين ليهم وظيفة مختلفة تماماً."},
  {"q": "صورة زخرفية ملهاش معنى — إيه الصح؟", "o": ["alt=\"\" فاضي", "alt=\"صورة\"", "من غير alt خالص", "figcaption فاضي"], "a": 0, "why": "alt فاضي بيقول لقارئ الشاشة يتجاهلها."}
 ]
},
]

EX = {
 34: {
  'brief': 'حط تعليق في أول الملف بيشرح إن ده تمرين، وتعليق تاني معلّم على قسم، وبعدهم عنوان h2 وفقرة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <!-- تمرين التعليقات -->\n  <!-- قسم المقدمة -->\n  <h2>مقدمة</h2>\n  <p>دي فقرة عادية تحت العنوان.</p>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه تعليقين على الأقل', 'js': "return (code.match(/<!--[\\s\\S]*?-->/g)||[]).length>=2;"},
    {'t': 'فيه h2 مكتوب جواه كلام', 'js': "var h=doc.querySelector('h2');return !!h&&h.textContent.trim().length>2;"},
    {'t': 'فيه فقرة بعد العنوان', 'js': "return !!doc.querySelector('h2 + p');"},
    {'t': 'التعليقات مش ظاهرة كنص', 'js': "return (doc.body.textContent||'').indexOf('<!--')===-1;"},
  ]},
 35: {
  'brief': 'اعمل فقرة فيها لينك إيميل mailto، ولينك تليفون tel بصيغة دولية صح، ولينك واتساب wa.me.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p>\n    <a href="mailto:beshoyhosny83@gmail.com">ابعتلي إيميل</a>\n    <a href="tel:+201551454381">اتصل</a>\n    <a href="https://wa.me/201551454381" target="_blank" rel="noopener">واتساب</a>\n  </p>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه لينك mailto', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return /^mailto:[^@\\s]+@[^\\s]+/.test(a.getAttribute('href')||'')});"},
    {'t': 'فيه لينك tel بصيغة دولية (يبدأ +)', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return /^tel:\\+\\d{8,}/.test(a.getAttribute('href')||'')});"},
    {'t': 'فيه لينك واتساب wa.me', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return /wa\\.me\\//.test(a.getAttribute('href')||'')});"},
  ]},
 36: {
  'brief': 'حط لينك خارجي واحد يفتح في تبويب جديد مع rel صح، ولينك داخلي يفتح في نفس التبويب.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p><a href="https://github.com" target="_blank" rel="noopener noreferrer">GitHub</a></p>\n  <p><a href="about.html">عن المنصة</a></p>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه لينك خارجي بـ target="_blank"', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return a.getAttribute('target')==='_blank'&&/^https:/.test(a.getAttribute('href')||'')});"},
    {'t': 'اللينك الخارجي معاه rel فيها noopener', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return a.getAttribute('target')==='_blank'&&/noopener/.test(a.getAttribute('rel')||'')});"},
    {'t': 'فيه لينك داخلي من غير target', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return !a.hasAttribute('target')&&/\\.html$/.test(a.getAttribute('href')||'')});"},
  ]},
 37: {
  'brief': 'اعمل figure جواه صورة وتعليق figcaption بيوصفها، وخلي للصورة alt كمان.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <figure>\n    <img src="images/shot.png" alt="شكل الصفحة على الموبايل">\n    <figcaption>الشكل ١: الصفحة على شاشة ٣٦٠ بكسل.</figcaption>\n  </figure>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه figure', 'js': "return !!doc.querySelector('figure');"},
    {'t': 'جواه صورة ليها alt', 'js': "var i=doc.querySelector('figure img');return !!i&&(i.getAttribute('alt')||'').trim().length>3;"},
    {'t': 'جواه figcaption مكتوب فيه كلام', 'js': "var f=doc.querySelector('figure figcaption');return !!f&&f.textContent.trim().length>5;"},
    {'t': 'figcaption جوه figure مش بره', 'js': "return doc.querySelectorAll('figure > figcaption').length>=1&&doc.querySelectorAll('body > figcaption').length===0;"},
  ]},
}
