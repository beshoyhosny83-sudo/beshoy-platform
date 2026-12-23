# -*- coding: utf-8 -*-
# كورس HTML — دروس جديدة (٤٢–٤٥)

LESSONS = [
{
 "id": 42, "phase": "الفورمات", "min": 12, "video": "",
 "title": "pattern و min و max: تحقق دقيق من الإدخال",
 "blocks": [
  {"p": "التحقق الأساسي (`required` و`type=\"email\"`) بيغطي حاجات كتير، لكن أحياناً عندك قاعدة خاصة: رقم قومي ١٤ رقم، كود مكوّن من ٦ حروف، عمر من ١٨ لـ٦٥. الخصائص دي بتعمل الشغل من غير سطر JavaScript."},
  {"h": "pattern: تعبير نمطي"},
  {"p": "`pattern` بياخد تعبير نمطي (regular expression)، والمتصفح بيرفض الإدخال لو مش مطابق. التعبير بيتحسب كأنه محصور بين بداية ونهاية، فمش محتاج `^` و`$`."},
  {"code": "<input type=\"text\" name=\"code\" pattern=\"[A-Z]{3}-[0-9]{3}\"\n       title=\"اكتب الكود بالشكل ABC-123\" required>", "file": "form.html"},
  {"p": "لازم تحط `title` بيشرح الشكل المطلوب، لأن المتصفح بيعرضه في رسالة الخطأ. من غير `title` الرسالة بتقول «الشكل غير مطابق» والمستخدم مش عارف المطلوب."},
  {"h": "min و max و step"},
  {"p": "على `input type=\"number\"`، `min` و`max` بيحددوا المدى، و`step` بيحدد الخطوة. على `type=\"date\"`، `min` و`max` بيحددوا أول وآخر تاريخ مسموح."},
  {"code": "<input type=\"number\" name=\"age\" min=\"18\" max=\"65\" step=\"1\" required>\n<input type=\"date\" name=\"start\" min=\"2026-01-01\" max=\"2026-12-31\">", "file": "form.html"},
  {"p": "ملاحظة مهمة: `min` و`max` مش بيمنعوا الكتابة اليدوية بره المدى في بعض المتصفحات، لكنهم بيمنعوا الإرسال ويظهروا رسالة. وللأمان، التحقق لازم يتكرر على السيرفر دايماً."},
  {"h": "minlength و maxlength"},
  {"p": "بيحددوا أقل وأكبر عدد حروف للنص. `maxlength` بيمنع الكتابة الزيادة من الأساس، و`minlength` بيتحقق وقت الإرسال. مفيدين في كلمة السر واسم المستخدم."},
  {"code": "<input type=\"password\" name=\"pass\" minlength=\"8\" maxlength=\"64\" required>", "file": "form.html"},
  {"h": "حاجات مهمة للحقول"},
  {"p": "`autocomplete` بيساعد المتصفح يملأ الحقل صح: `email`، `name`، `tel`، `current-password`. و`inputmode` بيغيّر شكل الكيبورد على الموبايل: `numeric` للأرقام، `tel` للتليفون. الاتنين بيحسّنوا التجربة بشكل ملحوظ."},
  {"code": "<input type=\"text\" name=\"phone\" inputmode=\"tel\" autocomplete=\"tel\" pattern=\"\\+?[0-9]{10,15}\">", "file": "form.html"},
  {"tip": "اختبر التعبير النمطي قبل ما تنشره: اكتب في الحقل قيمة صح وقيمة غلط، وشوف المتصفح بيقبل إيه. التعبيرات دي أسهل حاجة تتكتب غلط."},
  {"warn": "`pattern` مش بديل عن التحقق على السيرفر. أي حد يقدر يبعت الطلب مباشرة بدون المتصفح، فالتحقق النهائي دايماً على السيرفر."}
 ],
 "quiz": [
  {"q": "إيه وظيفة pattern؟", "o": ["بيحدد عدد الحروف", "بيتحقق إن الإدخال مطابق لتعبير نمطي", "بيلوّن الحقل", "بيمنع النسخ"], "a": 1, "why": "`pattern` بياخد regex والمدخل لازم يطابقه."},
  {"q": "إيه اللي بيحدد أقل وأكبر قيمة رقم؟", "o": ["minlength و maxlength", "min و max", "pattern", "step بس"], "a": 1, "why": "`min` و`max` للقيمة الرقمية أو التاريخ."},
  {"q": "ليه لازم تحط title مع pattern؟", "o": ["عشان التصميم", "عشان المتصفح يعرض شرح الشكل المطلوب في رسالة الخطأ", "عشان السيو", "مش لازم"], "a": 1, "why": "`title` بيظهر للمستخدم في رسالة التحقق."}
 ]
},
{
 "id": 43, "phase": "الفورمات", "min": 11, "video": "",
 "title": "fieldset و legend: تنظيم الفورم الكبير",
 "blocks": [
  {"p": "فورم فيه ١٥ حقل بيلخبط المستخدم. التجميع بيحوّله لأجزاء صغيرة مفهومة. وفي HTML عندك وسوم مخصوصة للتجميع، مش مجرد عناوين شكلية."},
  {"h": "fieldset و legend"},
  {"p": "`fieldset` بيجمّع مجموعة حقول مرتبطة، و`legend` عنوان المجموعة وبيتعرض جوه إطار الـ`fieldset` نفسه. الارتباط ده مهم لقارئ الشاشة: لما المستخدم يدخل على حقل، بينطق له اسم المجموعة."},
  {"code": "<fieldset>\n  <legend>بيانات التواصل</legend>\n  <label>الاسم <input type=\"text\" name=\"name\" required></label>\n  <label>الإيميل <input type=\"email\" name=\"email\" required></label>\n</fieldset>", "file": "contact.html"},
  {"p": "افتراضيًا `fieldset` ليه إطار وخط. تقدر تشيلهم بـCSS لو التصميم مش محتاجهم، لكن متشيلش الوسم نفسه لأن فايدته دلالية."},
  {"h": "الاختيار من متعدد"},
  {"p": "مجموعة أزرار الراديو ليها نفس الـ`name` عشان المتصفح يفهم إنها اختيار واحد من مجموعة. ولفّها في `fieldset` بـ`legend` بيخلي السؤال واضح."},
  {"code": "<fieldset>\n  <legend>المستوى اللي بتدرسه</legend>\n  <label><input type=\"radio\" name=\"grade\" value=\"1\"> أولى ثانوي</label>\n  <label><input type=\"radio\" name=\"grade\" value=\"2\"> تانية ثانوي</label>\n  <label><input type=\"radio\" name=\"grade\" value=\"3\"> تالتة ثانوي</label>\n</fieldset>", "file": "contact.html"},
  {"h": "تعطيل مجموعة كاملة"},
  {"p": "خاصية `disabled` على `fieldset` بتعطّل كل الحقول اللي جواه مرة واحدة. مفيدة لما جزء من الفورم مش متاح غير بعد خطوة معيّنة، وبتوفر عليك تعطيل كل حقل لوحده."},
  {"code": "<fieldset disabled>\n  <legend>الدفع</legend>\n  <label>رقم الكارت <input type=\"text\" name=\"card\"></label>\n</fieldset>", "file": "checkout.html"},
  {"h": "ترتيب الحقول"},
  {"p": "خلّي ترتيب الحقول منطقي: من العام للخاص، ومن السهل للصعب. ومتحطش حقل إجباري في آخر الفورم بعد حقول اختيارية كتير، لأن المستخدم بيزهق. وأي حقل إجباري علّمه بوضوح."},
  {"tip": "استخدم `fieldset` لكل مجموعة من ٣ حقول أو أكتر ليها موضوع مشترك. أقل من كده، التجميع بيبقى زيادة."},
  {"warn": "`legend` لازم يكون أول عنصر جوه `fieldset`. لو حطيته في النص أو الآخر، بعض المتصفحات بتعرضه غلط وقارئ الشاشة ممكن ميشوفهوش."}
 ],
 "quiz": [
  {"q": "إيه وظيفة legend؟", "o": ["عنوان جوه الجدول", "عنوان المجموعة جوه fieldset", "زرار إرسال", "نص مخفي"], "a": 1, "why": "`legend` عنوان الـ`fieldset` وبيتعرض جواه."},
  {"q": "إزاي تعطّل مجموعة حقول مرة واحدة؟", "o": ["disabled على كل حقل", "disabled على fieldset", "readonly على legend", "مينفعش"], "a": 1, "why": "`disabled` على `fieldset` بيسري على كل الحقول جواه."},
  {"q": "أزرار الراديو بتشتغل كمجموعة إزاي؟", "o": ["بكلاسات مختلفة", "بنفس خاصية name", "بنفس الـid", "بـfieldset بس"], "a": 1, "why": "المتصفح بيجمّعهم بنفس الـname، والـfieldset بيوضّح السؤال."}
 ]
},
{
 "id": 44, "phase": "الفورمات", "min": 12, "video": "",
 "title": "GET و POST: البيانات بتوصل إزاي",
 "blocks": [
  {"p": "لما المستخدم يدوس إرسال، المتصفح بيجمع قيم الحقول وبيبعتهم للسيرفر بطريقة محددة في خاصية `method`. الطريقة دي بتغيّر شكل البيانات، وأثرها على الأمان واللينك."},
  {"h": "action و method"},
  {"p": "`action` عنوان السيرفر اللي هيستقبل البيانات، و`method` طريقة الإرسال. لو مش محددين، الافتراضي `GET` و`action` هو نفس الصفحة — وده مصدر لخبط كبير."},
  {"code": "<form action=\"https://example.com/submit\" method=\"post\">\n  <label>الاسم <input type=\"text\" name=\"name\" required></label>\n  <button type=\"submit\">إرسال</button>\n</form>", "file": "contact.html"},
  {"h": "GET: البيانات في اللينك"},
  {"p": "في `GET` البيانات بتتحول لباراميترات في اللينك بعد علامة استفهام: `?name=ali&email=ali%40mail.com`. الفايدة إن اللينك بيبقى قابل للمشاركة والحفظ، والعيب إن البيانات ظاهرة في اللينك وفي سجل المتصفح، وليها حد أقصى للطول."},
  {"p": "استخدم `GET` في البحث والفلترة والترقيم — أي حاجة عايز اللينك فيها يوصف النتيجة. ومتستخدمهوش لكلمة سر أو بيانات شخصية."},
  {"code": "<form action=\"/search\" method=\"get\">\n  <label>ابحث <input type=\"search\" name=\"q\"></label>\n  <button type=\"submit\">بحث</button>\n</form>\n<!-- النتيجة: /search?q=html -->", "file": "search.html"},
  {"h": "POST: البيانات في جسم الطلب"},
  {"p": "في `POST` البيانات بتتبعت في جسم الطلب، ومش بتظهر في اللينك. أطول، وأأمن شكلياً، ومش بيتحفظ في سجل المتصفح. استخدمه لأي حاجة بتغيّر حاجة على السيرفر: تسجيل، تعليق، طلب، دفع."},
  {"h": "enctype ورفع الملفات"},
  {"p": "لو الفورم فيه رفع ملف، لازم `enctype=\"multipart/form-data\"` وإلا الملف بيتبعت كاسم بس."},
  {"code": "<form action=\"/upload\" method=\"post\" enctype=\"multipart/form-data\">\n  <label>صورة <input type=\"file\" name=\"photo\" accept=\"image/*\"></label>\n  <button type=\"submit\">رفع</button>\n</form>", "file": "upload.html"},
  {"h": "أخطاء شائعة"},
  {"p": "الغلطة الأولى: فورم بيسجّل مستخدمين بـ`GET` فكلمة السر بتظهر في اللينك. التانية: نسيان `name` على الحقل، فالقيمة مش بتتبعت أصلاً. التالتة: زرار جوه الفورم من غير `type=\"button\"` فيتصرف كزرار إرسال ويبعت الفورم وانت مش قاصد."},
  {"tip": "قاعدة سريعة: بيقرا بس؟ GET. بيغيّر حاجة؟ POST. وكل حقل عايزه يوصل لازم يكون ليه name."},
  {"warn": "POST مش تشفير. البيانات بتبقى مقروءة على الشبكة إلا لو الموقع شغال HTTPS. من غير HTTPS، GET وPOST الاتنين مكشوفين."}
 ],
 "quiz": [
  {"q": "إيه الفرق الأساسي بين GET و POST؟", "o": ["GET أسرع بس", "GET بيحط البيانات في اللينك، وPOST في جسم الطلب", "POST للصور بس", "مفيش فرق"], "a": 1, "why": "مكان البيانات هو الفرق الجوهري."},
  {"q": "فورم بحث عايز اللينك يوصف النتيجة — إيه الأنسب؟", "o": ["GET", "POST", "PUT", "أي حاجة"], "a": 0, "why": "`GET` بيخلي اللينك قابل للمشاركة والحفظ."},
  {"q": "لازم إيه عشان ترفع ملف؟", "o": ["method=get", "enctype=\"multipart/form-data\" مع method=post", "input type=text", "مفيش حاجة"], "a": 1, "why": "من غير الـenctype الملف مش بيتبعت صح."}
 ]
},
{
 "id": 45, "phase": "الميتا والسيو", "min": 12, "video": "",
 "title": "canonical و robots و sitemap: تحكم في الفهرسة",
 "blocks": [
  {"p": "بعد ما الصفحة تبقى جاهزة، جوجل محتاج يعرف: أنهي نسخة من الصفحة هي الأصل، وأنهي صفحات يتفهرس، وفين باقي الصفحات. التلات أدوات دي بتجاوب على الأسئلة دي."},
  {"h": "canonical: النسخة الأصلية"},
  {"p": "لو نفس المحتوى موجود على أكتر من لينك (بـ`www` ومن غيرها، أو بـ`?utm_source`)، جوجل بيعتبرهم صفحات مكررة. وسم `canonical` بيقول: النسخة الأصلية هي دي."},
  {"code": "<link rel=\"canonical\" href=\"https://example.com/courses/html.html\">", "file": "head"},
  {"p": "لازم يكون اللينك مطلق وكامل (بـhttps)، ومطابق للصفحة نفسها. لو حطيت لينك غلط، ممكن الصفحة تختفي من نتائج البحث لصالح صفحة تانية."},
  {"h": "robots meta: امنع الفهرسة"},
  {"p": "الوسم `robots` بيتحط في `head` وبيمنع جوجل من فهرسة الصفحة أو متابعة لينكاتها. مفيد لصفحات الحساب والنتائج الداخلية، مش للصفحات اللي عايز الناس توصلها من البحث."},
  {"code": "<meta name=\"robots\" content=\"noindex, follow\">\n<meta name=\"robots\" content=\"noindex, nofollow\">", "file": "head"},
  {"p": "`noindex` معناها متعرضش الصفحة في النتائج، و`nofollow` معناها متتبعش اللينكات اللي جواها. استخدم `noindex, follow` لو الصفحة مش للفهرسة بس لينكاتها مفيدة."},
  {"h": "sitemap: خريطة الموقع"},
  {"p": "ملف `sitemap.xml` فيه كل لينكات موقعك اللي عايز تفهرسها. بترفعه في جذر الموقع، وبتذكره في `robots.txt`. بيستعجل الفهرسة، خصوصاً للمواقع الجديدة."},
  {"code": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n  <url><loc>https://example.com/</loc><priority>1.0</priority></url>\n  <url><loc>https://example.com/courses/html.html</loc><priority>0.9</priority></url>\n</urlset>", "file": "sitemap.xml"},
  {"code": "User-agent: *\nAllow: /\nSitemap: https://example.com/sitemap.xml", "file": "robots.txt"},
  {"h": "الفرق بين robots.txt و meta robots"},
  {"p": "`robots.txt` بيقول للزواحف إيه اللي مسموح تزوره — صفحة ممنوعة فيه مش بتتقرا أصلاً، فمش هتشوف وسم `noindex` اللي جواها. `meta robots` بيتقرا بعد الزيارة وبيمنع الفهرسة. لو عايز صفحة متتفهرسش، استخدم `noindex` وسيبها متاحة للزحف."},
  {"tip": "قبل أي إطلاق، شوف `sitemap.xml` و`robots.txt` بعينك في المتصفح، وسجّل الموقع في Google Search Console وابعت الخريطة يدويًا."},
  {"warn": "لو منعت مجلد كامل في robots.txt وفيه صفحات عليها noindex، جوجل مش هيشوف الـnoindex، وممكن يفهرس اللينك بدون محتوى. اختار أداة واحدة لكل حالة."}
 ],
 "quiz": [
  {"q": "إيه وظيفة canonical؟", "o": ["بيخفي الصفحة", "بيحدد النسخة الأصلية بين صفحات متشابهة", "بيسرّع التحميل", "بيضيف صورة"], "a": 1, "why": "بيحل مشكلة المحتوى المكرر."},
  {"q": "إزاي تمنع فهرسة صفحة؟", "o": ["meta robots بـ noindex", "تحذفها", "تحطها في sitemap", "تحطها في robots.txt بس"], "a": 0, "why": "`noindex` هو الوسم المخصص لمنع الفهرسة."},
  {"q": "فين بيتحط ملف sitemap؟", "o": ["في أي مجلد", "في جذر الموقع", "جوه head", "في robots.txt بس"], "a": 1, "why": "لازم يكون على المسار `/sitemap.xml` في الجذر."}
 ]
},
]

EX = {
 42: {
  'brief': 'اعمل حقل رقم بمدى من ١ لـ١٠٠، وحقل كود بـpattern بيقبل ٣ حروف كبيرة وشرطة و٣ أرقام، وحقل كلمة سر بـminlength=8.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form>\n    <label>العدد <input type="number" name="n" min="1" max="100"></label>\n    <label>الكود <input type="text" name="code" pattern="[A-Z]{3}-[0-9]{3}" title="ABC-123"></label>\n    <label>كلمة السر <input type="password" name="pass" minlength="8"></label>\n  </form>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه number بـ min و max', 'js': "var i=doc.querySelector('input[type=number]');return !!i&&i.getAttribute('min')==='1'&&i.getAttribute('max')==='100';"},
    {'t': 'فيه حقل عليه pattern', 'js': "var i=doc.querySelector('input[pattern]');return !!i&&/\\[A-Z\\]\\{3\\}/.test(i.getAttribute('pattern')||'');"},
    {'t': 'حقل pattern عليه title', 'js': "var i=doc.querySelector('input[pattern]');return !!i&&(i.getAttribute('title')||'').length>3;"},
    {'t': 'فيه password بـ minlength 8', 'js': "var i=doc.querySelector('input[type=password]');return !!i&&i.getAttribute('minlength')==='8';"},
  ]},
 43: {
  'brief': 'اعمل fieldset فيه legend، وجواه ٣ أزرار راديو بنفس الـname لاختيار المستوى، وحقل نص.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form>\n    <fieldset>\n      <legend>المستوى</legend>\n      <label><input type="radio" name="grade" value="1"> أولى</label>\n      <label><input type="radio" name="grade" value="2"> تانية</label>\n      <label><input type="radio" name="grade" value="3"> تالتة</label>\n    </fieldset>\n    <label>اسمك <input type="text" name="name"></label>\n  </form>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه fieldset جواه legend مكتوب', 'js': "var l=doc.querySelector('fieldset > legend');return !!l&&l.textContent.trim().length>2;"},
    {'t': 'فيه ٣ راديو بنفس الـname', 'js': "var r=doc.querySelectorAll('input[type=radio][name=grade]');return r.length===3;"},
    {'t': 'الراديو جوه fieldset', 'js': "return doc.querySelectorAll('fieldset input[type=radio]').length>=3;"},
    {'t': 'فيه حقل نص بره الـfieldset', 'js': "return !!doc.querySelector('input[type=text]');"},
  ]},
 44: {
  'brief': 'اعمل فورم بحث بـmethod=get وname=q، وفورم تسجيل بـmethod=post فيه إيميل وكلمة سر وزر إرسال.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form action="/search" method="get">\n    <label>بحث <input type="search" name="q"></label>\n    <button type="submit">ابحث</button>\n  </form>\n  <form action="/login" method="post">\n    <label>الإيميل <input type="email" name="email"></label>\n    <label>كلمة السر <input type="password" name="pass"></label>\n    <button type="submit">دخول</button>\n  </form>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه فورم بحث method=get', 'js': "return Array.prototype.some.call(doc.querySelectorAll('form'),function(f){return (f.getAttribute('method')||'').toLowerCase()==='get'});"},
    {'t': 'حقل البحث اسمه q', 'js': "return !!doc.querySelector('form input[name=q]');"},
    {'t': 'فيه فورم method=post فيه إيميل وباسورد', 'js': "return Array.prototype.some.call(doc.querySelectorAll('form'),function(f){return (f.getAttribute('method')||'').toLowerCase()==='post'&&f.querySelector('input[type=email]')&&f.querySelector('input[type=password]')});"},
    {'t': 'كل فورم فيه زرار إرسال', 'js': "return Array.prototype.every.call(doc.querySelectorAll('form'),function(f){return !!f.querySelector('button[type=submit]')});"},
  ]},
 45: {
  'brief': 'حط في head: canonical بلينك مطلق، وmeta robots بـnoindex للصفحة دي. واعمل ملف robots.txt كتعليق في الصفحة بيذكر sitemap.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <link rel="canonical" href="https://example.com/courses/html.html">\n  <meta name="robots" content="noindex, follow">\n</head>\n<body>\n  <!-- robots.txt: Sitemap: https://example.com/sitemap.xml -->\n  <h1>صفحة</h1>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه canonical بلينك مطلق https', 'js': "var l=doc.querySelector('link[rel=canonical]');return !!l&&/^https:\\/\\//.test(l.getAttribute('href')||'');"},
    {'t': 'فيه meta robots فيها noindex', 'js': "var m=doc.querySelector('meta[name=robots]');return !!m&&/noindex/.test(m.getAttribute('content')||'');"},
    {'t': 'canonical و meta جوه head', 'js': "return !!doc.querySelector('head link[rel=canonical]')&&!!doc.querySelector('head meta[name=robots]');"},
    {'t': 'فيه تعليق بيذكر sitemap', 'js': "return /sitemap\\.xml/.test(code);"},
  ]},
}
