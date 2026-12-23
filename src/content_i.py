# -*- coding: utf-8 -*-
# كورس HTML — دروس جديدة (٤٦–٥٠)

LESSONS = [
{
 "id": 46, "phase": "الوصولية", "min": 12, "video": "",
 "title": "ARIA: لما HTML لوحدها مش كفاية",
 "blocks": [
  {"p": "ARIA اختصار Accessible Rich Internet Applications، وهي خصائص بتضيف معنى للعناصر اللي HTML مفيهاش وسم ليها. زي صندوق بيفتح ويقفل، أو شريط تقدم، أو تنبيه. القاعدة الأولى فيها: متستخدمهاش لو فيه وسم HTML بيعمل الشغل."},
  {"h": "القاعدة الذهبية"},
  {"p": "«HTML الأول» — لو محتاج زرار، استخدم `button`. لو محتاج عنوان، استخدم `h2`. الوسوم الأصلية بتيجي ومعاها دعم كامل من المتصفح وقارئ الشاشة: التركيز بالكيبورد، الضغط بالمسافة، والتنقل. لما تحاول تقلدها بـ`div` وARIA، بتكتب اللي المتصفح كان بيعمله مجانًا."},
  {"h": "role: إيه ده"},
  {"p": "`role` بتقول للقارئ نوع العنصر. مثلاً `role=\"navigation\"` على حاوية. أكتر استخدام مفيد: `role=\"alert\"` لرسالة خطأ لازم تتقرا فورًا، و`role=\"status\"` لرسالة تأكيد."},
  {"code": "<p role=\"alert\">كلمة السر لازم تكون ٨ حروف على الأقل.</p>", "file": "form.html"},
  {"h": "aria-label و aria-labelledby"},
  {"p": "لما العنصر ملهوش نص ظاهر مفهوم — زي زرار فيه أيقونة بس — بتحط `aria-label` بوصف قصير. ولو الوصف موجود في عنصر تاني، تستخدم `aria-labelledby` وتحط `id` بتاعه."},
  {"code": "<button aria-label=\"إغلاق النافذة\">✕</button>\n\n<h2 id=\"cartTitle\">عربة الشراء</h2>\n<section aria-labelledby=\"cartTitle\">...</section>", "file": "ui.html"},
  {"h": "aria-expanded و aria-hidden"},
  {"p": "`aria-expanded` بتقول إن حاجة مفتوحة أو مقفولة، وبتتغير بالجافاسكريبت لما الحالة تتغير. و`aria-hidden=\"true\"` بتخفي عنصر من قارئ الشاشة — بتستخدمها للأيقونات الزخرفية اللي ملهاش معنى."},
  {"code": "<button aria-expanded=\"false\" aria-controls=\"menuList\">القائمة</button>\n<ul id=\"menuList\" hidden>...</ul>\n<span aria-hidden=\"true\">◆</span>", "file": "nav.html"},
  {"h": "الوصولية مش تزيين"},
  {"p": "ARIA غلط أسوأ من عدمها: عنصر بـ`role=\"button\"` من غير معالجة الكيبورد بيبقى زرار وهمي مش بيتضغط بالمسافة. القاعدة: استخدم الوسم الصح، وضيف ARIA بس لما تحتاج توضيح مش موجود في الوسم."},
  {"tip": "اختبر صفحتك بقارئ شاشة واحد على الأقل مرة في المشروع. على ويندوز Narrator مدمج ومجاني، وعلى الموبايل VoiceOver وTalkBack موجودين."},
  {"warn": "متحطش aria-label على عنصر عنده نص ظاهر بنفس المعنى، لأن القارئ بيقول الاتنين وبتبقى جملة مكررة مربكة."}
 ],
 "quiz": [
  {"q": "القاعدة الأولى في ARIA إيه؟", "o": ["استخدم ARIA في كل حاجة", "استخدم HTML الأصلية الأول، وARIA بس عند الحاجة", "ARIA للصور بس", "ARIA للجافاسكريبت"], "a": 1, "why": "الوسوم الأصلية مدعومة كاملة، وARIA بتضيف معنى ناقص."},
  {"q": "زرار فيه أيقونة بس — إيه الصح؟", "o": ["aria-label بوصف", "نص مخفي بلون الخلفية", "title بس", "مفيش حاجة"], "a": 0, "why": "`aria-label` بيوصف الزرار لقارئ الشاشة."},
  {"q": "إيه وظيفة aria-expanded؟", "o": ["بتخفي العنصر", "بتقول إن العنصر المرتبط مفتوح ولا مقفول", "بتكبر الخط", "بتغير اللون"], "a": 1, "why": "بتوصف حالة الفتح والقفل للقائمة أو الأكورديون."}
 ]
},
{
 "id": 47, "phase": "الوصولية", "min": 12, "video": "",
 "title": "الكيبورد والتباين: اختبار الصفحة بعين تانية",
 "blocks": [
  {"p": "فيه ناس بتستخدم الموقع من غير ماوس خالص، وناس تانية عندها حساسية للألوان أو ضعف نظر. الاختبارين اللي في الدرس ده بيكشفوا أغلب المشاكل في دقايق."},
  {"h": "اختبار الكيبورد"},
  {"p": "افتح صفحتك واستخدم Tab بس. لازم تشوف: كل لينك وزرار بياخد تركيز واضح، الترتيب منطقي من فوق لتحت، ومفيش عنصر بياخد تركيز ومش ظاهر. ولازم تقدر توصل لكل حاجة مهمة من غير ماوس."},
  {"code": ":focus-visible {\n  outline: 2px solid #D4AF37;\n  outline-offset: 3px;\n}", "file": "style.css"},
  {"p": "متشيلش الـoutline من غير ما تحط بديل. `outline: none` من غير بديل معناها إن مستخدم الكيبورد مش عارف هو واقف فين — ودي من أشهر مشاكل الوصولية."},
  {"h": "الترتيب والتركيز"},
  {"p": "ترتيب التركيز بيتبع ترتيب العناصر في HTML، مش مكانها على الشاشة. لو رتبت العناصر بـ`position` أو `flex` بشكل مختلف عن الترتيب في الكود، مستخدم الكيبورد هيتنقل بشكل غير منطقي. الحل: رتّب الـHTML بالمنطق، والتصميم يتبع."},
  {"h": "التباين"},
  {"p": "نسبة التباين (contrast ratio) بتقيس الفرق بين لون النص ولون الخلفية. الحد الأدنى المقبول للنص العادي ٤.٥:١، وللنص الكبير ٣:١. رمادي فاتح على خلفية بيضاء بيكسر القاعدة دي بسرعة، وبيبقى غير مقروء في الشمس."},
  {"code": "/* تباين ضعيف */\ncolor: #999; background: #fff;   /* ٢.٨:١ */\n\n/* تباين مقبول */\ncolor: #595959; background: #fff; /* ٧:١ */", "file": "style.css"},
  {"h": "أدوات الفحص"},
  {"p": "في أدوات المطوّر، تبويب Lighthouse بيعمل تقرير وصولية كامل بدرجة وملاحظات. وموقع WebAIM Contrast Checker بيحسب نسبة التباين لأي لونين. وفي إضافة axe DevTools بتلاقي المشاكل جوه الصفحة نفسها."},
  {"h": "حاجات بتتنسي"},
  {"p": "الصور اللي فيها نص (زي بانر مكتوب في صورة) مش بتتكبر مع إعدادات المتصفح. الأزرار الصغيرة صعب تضغطها بإصبع أو بإيد بترتجف. والفيديو من غير ترجمة بيبقى بلا فايدة للي مش سامع. الحاجات دي مش رفاهية، هي فرق بين حد يقدر يستخدم موقعك وحد لأ."},
  {"tip": "اختبار ٣٠ ثانية: اضغط Tab من أول الصفحة لآخرها، وبعدين صغّر الشاشة لـ٣٦٠، وبعدين شوف الصفحة في الشمس. اللي هيبان في التلاتة ده أغلب مشاكل الوصولية."},
  {"warn": "التباين الضعيف مش مشكلة جمالية. نص رمادي فاتح على أسود ممكن يبان حلو على شاشتك، وعند حد تاني بيبقى غير مقروء تماماً."}
 ],
 "quiz": [
  {"q": "إيه الحد الأدنى لتباين النص العادي؟", "o": ["١:١", "٣:١", "٤.٥:١", "١٠:١"], "a": 2, "why": "٤.٥:١ هو الحد المقبول للنص العادي."},
  {"q": "ليه ممنوع نشيل outline من غير بديل؟", "o": ["بيبطّأ الصفحة", "مستخدم الكيبورد مش هيعرف هو واقف فين", "بيغيّر الألوان", "بيأثر على السيو"], "a": 1, "why": "الـoutline هو مؤشر التركيز الوحيد لمستخدم الكيبورد."},
  {"q": "ترتيب التركيز بيتبع إيه؟", "o": ["مكان العنصر على الشاشة", "ترتيب العناصر في HTML", "حجم العنصر", "اللون"], "a": 1, "why": "الترتيب من الكود، عشان كده لازم الكود يبقى منطقي."}
 ]
},
{
 "id": 48, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع ١: موقع من تلات صفحات مترابطة",
 "blocks": [
  {"p": "أول مشروع حقيقي: موقع صغير من تلات صفحات، كل صفحة ليها هيكل كامل، والتنقل بينهم شغال. المشروع ده بيجمع ٩٠٪ من اللي اتعلمته: هيكل، عناوين، روابط، صور، وهيكل دلالي."},
  {"h": "المطلوب"},
  {"p": "تلات صفحات: `index.html` (الرئيسية)، `about.html` (عن الموقع)، `contact.html` (تواصل). كل صفحة فيها: هيدر فيه اسم الموقع وقائمة تنقل، ومحتوى رئيسي، وفوتر فيه سنة وحقوق. والقائمة تكون في كل الصفحات بنفس الشكل."},
  {"code": "<header>\n  <a href=\"index.html\">اسم الموقع</a>\n  <nav aria-label=\"التنقل الرئيسي\">\n    <a href=\"index.html\">الرئيسية</a>\n    <a href=\"about.html\">عن الموقع</a>\n    <a href=\"contact.html\">تواصل</a>\n  </nav>\n</header>", "file": "index.html"},
  {"h": "الترتيب اللي تشتغل بيه"},
  {"p": "ابدأ بالهيكل: اعمل الملفات التلاتة، وحط في كل واحد الهيدر والفوتر بنفس المحتوى. بعدين املأ محتوى الرئيسية، وبعدها عن الموقع، وبعدها صفحة التواصل. في الآخر اختبر كل لينك في كل صفحة — ٦ تنقلات على الأقل."},
  {"h": "المسارات النسبية"},
  {"p": "بما إن الملفات في نفس المجلد، اللينك بيتكتب باسم الملف بس: `about.html`. لو حطيت شرطة في الأول `/about.html`، المتصفح هيدوّر عليه في جذر السيرفر ومش هيلاقيه وانت بتفتح الملف من جهازك."},
  {"code": "<!-- صح وانت شغال محلياً -->\n<a href=\"about.html\">عن الموقع</a>\n\n<!-- هيبوظ لو فتحت الملف من جهازك -->\n<a href=\"/about.html\">عن الموقع</a>", "file": "index.html"},
  {"h": "قائمة التنقل"},
  {"p": "حط اللينكات في `nav` جوه `ul`، وده الهيكل الأكثر أماناً لقارئ الشاشة، وبيديك تحكم أفضل في التنسيق بعدين. واللينك الخاص بالصفحة الحالية علّمه بـ`aria-current=\"page\"`."},
  {"code": "<nav aria-label=\"التنقل الرئيسي\">\n  <ul>\n    <li><a href=\"index.html\" aria-current=\"page\">الرئيسية</a></li>\n    <li><a href=\"about.html\">عن الموقع</a></li>\n  </ul>\n</nav>", "file": "index.html"},
  {"h": "قبل ما تسلّم"},
  {"p": "اتأكد من: كل صفحة ليها `title` مختلف، وكل صورة ليها `alt`، والعناوين مرتبة بـ`h1` واحد لكل صفحة، وكل لينك شغال، والصفحة مقروءة على شاشة ٣٦٠. لو كل ده تمام، المشروع خلص."},
  {"tip": "استخدم نفس الهيدر والفوتر بالنص في كل الصفحات. لما تعدّل لينك، عدّله في التلاتة — وده اللي بيفكّرك ليه المنصات الكبيرة بتستخدم قوالب."},
  {"warn": "لو نسيت تحدّث قائمة التنقل في صفحة واحدة، هتبقى عندك صفحة بدون طريق رجوع. اختبر التنقل من كل صفحة، مش من الصفحة الرئيسية بس."}
 ],
 "quiz": [
  {"q": "لينك لصفحة في نفس المجلد بيتكتب إزاي؟", "o": ["/about.html", "about.html", "../about.html", "http://about.html"], "a": 1, "why": "المسار النسبي للملف اللي في نفس المجلد هو اسم الملف."},
  {"q": "إزاي تعلّم اللينك الخاص بالصفحة الحالية؟", "o": ["بكلاس active بس", "بـ aria-current=\"page\"", "بـ target", "بـ rel"], "a": 1, "why": "`aria-current` بيقول لقارئ الشاشة إن ده اللينك الحالي."},
  {"q": "إيه أهم اختبار قبل التسليم؟", "o": ["الألوان", "إن كل لينك شغال والتنقل من كل صفحة", "حجم الملف", "عدد الصور"], "a": 1, "why": "لينك مكسور بيوقف المستخدم في نص الطريق."}
 ]
},
{
 "id": 49, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع ٢: صفحة سيرة ذاتية (CV)",
 "blocks": [
  {"p": "صفحة سيرة ذاتية على النت بتفرق عن ملف PDF: اللينك بتاعها بيتفتح في أي مكان، وبتتحدث في ثانية، وجوجل بيقراها. في المشروع ده هتعملها HTML نضيف من غير أي مكتبة."},
  {"h": "الهيكل"},
  {"p": "الهيدر: اسمك ومسمّاك وطرق التواصل. بعدين ملخص قصير، ثم الخبرات، ثم المهارات، ثم التعليم. كل قسم `section` بعنوان `h2`، وكل وظيفة `article` بعنوان `h3` وتواريخها."},
  {"code": "<header>\n  <h1>بيشوي حسني</h1>\n  <p>مطوّر واجهات أمامية</p>\n  <ul class=\"contact\">\n    <li><a href=\"mailto:beshoyhosny83@gmail.com\">beshoyhosny83@gmail.com</a></li>\n    <li><a href=\"tel:+201551454381\">+20 155 145 4381</a></li>\n  </ul>\n</header>", "file": "cv.html"},
  {"h": "الخبرات"},
  {"p": "لكل وظيفة: المسمّى، الشركة، الفترة، وبعدين ٢–٣ نقاط بإنجازات محددة. «طوّرت ٥ مواقع ورفعت سرعة التحميل ٤٠٪» أقوى من «كنت مسؤول عن تطوير المواقع»."},
  {"code": "<section>\n  <h2>الخبرات</h2>\n  <article>\n    <h3>مطوّر واجهات — عمل حر</h3>\n    <p><time datetime=\"2024-01\">يناير ٢٠٢٤</time> — الآن</p>\n    <ul>\n      <li>بنيت ٨ مواقع تعليمية بالعربي تعمل أوفلاين.</li>\n      <li>حسّنت سرعة التحميل بنسبة ٤٠٪.</li>\n    </ul>\n  </article>\n</section>", "file": "cv.html"},
  {"h": "المهارات"},
  {"p": "قائمة `ul` بسيطة، مقسّمة لو أردت: لغات، أدوات، ومهارات ناعمة. متكتبش شريط تقدم ٩٠٪ من غير مصدر — الناس بقت بتضحك عليها. اكتب المهارة، وخلاص."},
  {"h": "حاجات بتبوّظ السيرة"},
  {"p": "صورة كبيرة بتاخد نص الصفحة، جدول لتنسيق الأعمدة (استخدم CSS)، ملف PDF بس من غير صفحة HTML، وإيميل مكتوب كنص مش لينك. الحاجات دي بتبعد اللي بيقرا."},
  {"h": "النشر"},
  {"p": "ارفع الصفحة على Vercel أو GitHub Pages، وخلّي اللينك في السيرة اللي بتبعتها. ولما تحدّثها، اللينك بيفضل واحد. وحط `<meta name=\"description\">` باسمك ومجالك عشان تظهر بشكل محترم في البحث."},
  {"tip": "قبل ما تنشر، افتح الصفحة على الموبايل. معظم اللي بيقرا السيرة بيفتحها من اللينك اللي في رسالة واتساب، يعني من الموبايل."},
  {"warn": "متحطش رقم تليفونك وعنوانك بالتفصيل لو الصفحة مفهرسة ومتاحة للكل. الإيميل كفاية، ورقم التليفون اختياري حسب استخدامك."}
 ],
 "quiz": [
  {"q": "إيه الصح لتنظيم أعمدة السيرة؟", "o": ["جدول", "أقسام section وCSS للترتيب", "صور", "div متداخلة كتير"], "a": 1, "why": "الجداول للبيانات، والترتيب بـCSS."},
  {"q": "إزاي تكتب الإيميل في السيرة؟", "o": ["نص عادي", "لينك mailto", "صورة", "في التعليقات"], "a": 1, "why": "لينك mailto بيسهّل التواصل بضغطة."},
  {"q": "أقوى صياغة للإنجاز؟", "o": ["كنت مسؤول عن التطوير", "طوّرت ٥ مواقع ورفعت السرعة ٤٠٪", "شغلت في شركة", "مهارات متعددة"], "a": 1, "why": "الأرقام المحددة أقوى من الوصف العام."}
 ]
},
{
 "id": 50, "phase": "المشاريع", "min": 16, "video": "",
 "title": "مشروع ٣: صفحة مطعم كاملة",
 "blocks": [
  {"p": "المشروع الأخير بيجمع كل حاجة: هيكل دلالي، وسائط، جدول للمنيو، فورم للحجز، وميتا صح. ده الشكل اللي بيطلبه عميل حقيقي في أول شغلانة."},
  {"h": "الأقسام"},
  {"p": "هيدر بلوجو وقائمة، هيرو بصورة كبيرة وعنوان، قسم «عننا»، منيو، معرض صور، فورم حجز، وموقع على الخريطة في iframe، وفوتر بساعات العمل. كل قسم `section` بعنوان واضح."},
  {"code": "<main>\n  <section id=\"hero\">\n    <h1>مطعم النيل</h1>\n    <p>أكل بيتي مصري، من ١٩٩٨.</p>\n    <a class=\"btn\" href=\"#book\">احجز طاولة</a>\n  </section>\n  <section id=\"about\"><h2>عننا</h2><p>...</p></section>\n  <section id=\"menu\"><h2>المنيو</h2>...</section>\n  <section id=\"book\"><h2>احجز طاولة</h2>...</section>\n</main>", "file": "index.html"},
  {"h": "المنيو كجدول"},
  {"p": "المنيو بيانات ليها صفوف وأعمدة: الصنف، الوصف، السعر. جدول فيه `caption` و`thead` هو الاختيار الصح. وممكن تعمله مجموعات بـ`tbody` لكل قسم (مقبلات، أطباق رئيسية، حلويات)."},
  {"code": "<table>\n  <caption>المنيو</caption>\n  <thead><tr><th scope=\"col\">الصنف</th><th scope=\"col\">السعر</th></tr></thead>\n  <tbody>\n    <tr><th scope=\"row\">كشري</th><td>٦٥ ج.م</td></tr>\n    <tr><th scope=\"row\">ملوخية</th><td>٨٥ ج.م</td></tr>\n  </tbody>\n</table>", "file": "index.html"},
  {"h": "فورم الحجز"},
  {"p": "الاسم، التليفون، التاريخ، الوقت، عدد الأشخاص. التاريخ `type=\"date\"`، والعدد `type=\"number\"` بـ`min=\"1\" max=\"12\"`. والفورم `method=\"post\"` لأن الحجز بيغيّر حاجة على السيرفر."},
  {"code": "<form action=\"/book\" method=\"post\">\n  <label>الاسم <input type=\"text\" name=\"name\" required></label>\n  <label>التليفون <input type=\"tel\" name=\"phone\" required></label>\n  <label>التاريخ <input type=\"date\" name=\"date\" required></label>\n  <label>عدد الأشخاص <input type=\"number\" name=\"people\" min=\"1\" max=\"12\" required></label>\n  <button type=\"submit\">ابعت الحجز</button>\n</form>", "file": "index.html"},
  {"h": "الخريطة والصورة"},
  {"p": "الخريطة بـ`iframe` من جوجل مابس، مع `title` بيوصفها و`loading=\"lazy\"`. صورة الهيرو ليها `alt` وصيغة حديثة، ومقاسها مناسب عشان الصفحة متبقاش تقيلة."},
  {"code": "<iframe src=\"https://www.google.com/maps/embed?pb=...\" width=\"600\" height=\"400\"\n        style=\"border:0\" loading=\"lazy\" title=\"موقع المطعم على الخريطة\"></iframe>", "file": "index.html"},
  {"h": "الميتا والسيو المحلي"},
  {"p": "العنوان فيه اسم المطعم والمدينة، والوصف فيه النوع والحي. وضيف بيانات منظّمة من نوع Restaurant لو عايز تظهر بشكل أحسن في البحث — ودي خطوة متقدمة بس مفيدة جداً للأعمال المحلية."},
  {"tip": "لما تسلّم صفحة لعميل، ابعت معاها لينك معاينة على الموبايل. العميل بيحكم من الموبايل، ولو ظبطت هناك هيعتبر الشغل احترافي."},
  {"warn": "متنساش `title` على الـiframe. من غيره قارئ الشاشة بيقول «إطار» ومش بيقول إيه جواه، وده بيبقى مربك جداً في صفحة فيها أكتر من إطار."}
 ],
 "quiz": [
  {"q": "المنيو يتعمل بإيه؟", "o": ["div لكل صنف", "جدول فيه caption وthead", "صور", "قائمة ul بس"], "a": 1, "why": "المنيو بيانات صفوف وأعمدة، فالجدول أنسب."},
  {"q": "فورم الحجز يبقى method إيه؟", "o": ["get", "post", "أي حاجة", "مفيش"], "a": 1, "why": "الحجز بيغيّر حالة على السيرفر، فـPOST."},
  {"q": "ليه iframe الخريطة محتاج title؟", "o": ["عشان السيو", "عشان قارئ الشاشة يوصف الإطار", "عشان السرعة", "عشان الشكل"], "a": 1, "why": "الـtitle بيوصف محتوى الإطار لغير المبصرين."}
 ]
},
]

EX = {
 46: {
  'brief': 'اعمل زرار فيه أيقونة بس وله aria-label، وزرار تاني فيه aria-expanded="false" و aria-controls، وحط role="alert" على رسالة خطأ.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <button aria-label="إغلاق">✕</button>\n  <button aria-expanded="false" aria-controls="menu">القائمة</button>\n  <ul id="menu" hidden><li>عنصر</li></ul>\n  <p role="alert">كلمة السر قصيرة.</p>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه زرار عليه aria-label', 'js': "var b=doc.querySelector('button[aria-label]');return !!b&&b.getAttribute('aria-label').length>2;"},
    {'t': 'فيه زرار بـ aria-expanded و aria-controls', 'js': "var b=doc.querySelector('button[aria-expanded]');return !!b&&b.hasAttribute('aria-controls');"},
    {'t': 'فيه عنصر role=alert', 'js': "return !!doc.querySelector('[role=alert]');"},
  ]},
 47: {
  'brief': 'حط في الصفحة زرارين ولينك، وأضف CSS يدي :focus-visible إطار واضح، وخلي لون النص تباينه قوي (مش رمادي فاتح).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    body { background: #fff; color: #222; }\n    :focus-visible { outline: 2px solid #D4AF37; outline-offset: 3px; }\n  </style>\n</head>\n<body>\n  <a href="/x.html">لينك</a>\n  <button>زرار</button>\n  <button>زرار تاني</button>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قاعدة :focus-visible فيها outline', 'js': "return c.get(':focus-visible','outline')!==null||c.get(':focus-visible','outline-width')!==null||c.get(':focus-visible','outline-color')!==null;"},
    {'t': 'لون النص تباينه قوي (مش أفتح من #777)', 'js': "var v=c.get('body','color')||'';return ['#222','#111','#000','#333','#1a1a1a'].indexOf(v)>-1;"},
    {'t': 'فيه لينك وزرارين في الصفحة', 'js': "return doc.querySelectorAll('a').length>=1&&doc.querySelectorAll('button').length>=2;"},
  ]},
 48: {
  'brief': 'اعمل صفحة رئيسية لموقع من تلات صفحات: header فيه nav بثلاث لينكات (index/about/contact)، وmain فيه h1، وfooter. واللينك الحالي عليه aria-current="page".',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>موقعي</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>موقعي — الرئيسية</title>\n</head>\n<body>\n  <header>\n    <nav aria-label="التنقل الرئيسي">\n      <ul>\n        <li><a href="index.html" aria-current="page">الرئيسية</a></li>\n        <li><a href="about.html">عن الموقع</a></li>\n        <li><a href="contact.html">تواصل</a></li>\n      </ul>\n    </nav>\n  </header>\n  <main>\n    <h1>أهلاً في موقعي</h1>\n    <p>موقع من تلات صفحات.</p>\n  </main>\n  <footer><p>© ٢٠٢٦</p></footer>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه nav جوه header', 'js': "return !!doc.querySelector('header nav');"},
    {'t': 'فيه ٣ لينكات للمسارات المطلوبة', 'js': "var want=['index.html','about.html','contact.html'];var got=[].slice.call(doc.querySelectorAll('nav a')).map(function(a){return a.getAttribute('href')});return want.every(function(w){return got.indexOf(w)>-1});"},
    {'t': 'اللينك الحالي عليه aria-current=page', 'js': "var a=doc.querySelector('nav a[aria-current]');return !!a&&a.getAttribute('aria-current')==='page';"},
    {'t': 'فيه main وfooter', 'js': "return !!doc.querySelector('main h1')&&!!doc.querySelector('footer');"},
  ]},
 49: {
  'brief': 'اعمل سيرة ذاتية: h1 بالاسم، وقسم خبرات فيه article فيه h3 وتواريخ بـtime، وقسم مهارات فيه ul، ولينك mailto.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>السيرة الذاتية</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>السيرة الذاتية</title>\n</head>\n<body>\n  <header><h1>بيشوي حسني</h1><a href="mailto:beshoyhosny83@gmail.com">راسلني</a></header>\n  <section>\n    <h2>الخبرات</h2>\n    <article>\n      <h3>مطوّر واجهات — عمل حر</h3>\n      <p><time datetime="2024-01">يناير ٢٠٢٤</time> — الآن</p>\n      <ul><li>بنيت ٨ مواقع.</li></ul>\n    </article>\n  </section>\n  <section>\n    <h2>المهارات</h2>\n    <ul><li>HTML</li><li>CSS</li></ul>\n  </section>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه h1 واحد بالاسم', 'js': "return doc.querySelectorAll('h1').length===1;"},
    {'t': 'فيه article فيه h3 جوه section عنوانه h2', 'js': "return !!doc.querySelector('section h2')&&!!doc.querySelector('section article h3');"},
    {'t': 'فيه time بتاريخ', 'js': "var t=doc.querySelector('time[datetime]');return !!t;"},
    {'t': 'فيه لينك mailto', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return /^mailto:/.test(a.getAttribute('href')||'')});"},
    {'t': 'فيه قائمة مهارات ul', 'js': "return doc.querySelectorAll('section ul li').length>=2;"},
  ]},
 50: {
  'brief': 'اعمل صفحة مطعم: h1، وقسم منيو فيه table بـcaption وthead، وقسم حجز فيه فورم method=post فيه تاريخ وعدد أشخاص بمدى، وiframe بخريطة عليها title.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>مطعم</title>\n</head>\n<body>\n\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>مطعم النيل — القاهرة</title>\n</head>\n<body>\n  <main>\n    <h1>مطعم النيل</h1>\n    <section>\n      <h2>المنيو</h2>\n      <table>\n        <caption>المنيو</caption>\n        <thead><tr><th scope="col">الصنف</th><th scope="col">السعر</th></tr></thead>\n        <tbody><tr><th scope="row">كشري</th><td>٦٥ ج.م</td></tr></tbody>\n      </table>\n    </section>\n    <section>\n      <h2>احجز</h2>\n      <form action="/book" method="post">\n        <label>التاريخ <input type="date" name="date" required></label>\n        <label>عدد الأشخاص <input type="number" name="people" min="1" max="12" required></label>\n        <button type="submit">ابعت</button>\n      </form>\n    </section>\n    <iframe src="https://maps.google.com/maps?q=cairo&output=embed" title="موقع المطعم" loading="lazy"></iframe>\n  </main>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه h1', 'js': "return !!doc.querySelector('h1');"},
    {'t': 'فيه جدول فيه caption وthead', 'js': "return !!doc.querySelector('table caption')&&!!doc.querySelector('table thead th');"},
    {'t': 'فيه فورم post فيه date وnumber بمدى', 'js': "return Array.prototype.some.call(doc.querySelectorAll('form'),function(f){var d=f.querySelector('input[type=date]'),n=f.querySelector('input[type=number]');return (f.getAttribute('method')||'').toLowerCase()==='post'&&d&&n&&n.getAttribute('min')&&n.getAttribute('max');});"},
    {'t': 'فيه iframe عليه title', 'js': "var i=doc.querySelector('iframe');return !!i&&(i.getAttribute('title')||'').length>3;"},
  ]},
}
