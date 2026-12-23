# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 1 إلى 6

LESSONS = [
{
 "id": 1, "phase": "البداية", "min": 11, "video": "",
 "title": "إيه هي JavaScript وفين بتشتغل",
 "blocks": [
  {"p": "HTML بيبني الهيكل، وCSS بتنسّقه، وJavaScript بتخلي الصفحة تتفاعل: ترد على كليك، تتحقق من فورم، تجيب بيانات، وتغيّر المحتوى من غير ما تعمل تحديث للصفحة."},
  {"h": "فين بتشتغل"},
  {"p": "JavaScript بتشتغل في مكانين: جوه المتصفح (عشان تتعامل مع الصفحة والزائر)، وعلى السيرفر بـNode.js (عشان تبني خدمات وواجهات). الأساس واحد في الحالتين: نفس اللغة ونفس المفاهيم."},
  {"p": "في المتصفح، الكود بيشتغل في محرّك JavaScript المدمج، وبيوصله حاجتين: الصفحة نفسها (عناصرها) وشوية أدوات زي `console` و`fetch` و`localStorage`."},
  {"h": "إزاي تضيف كود JavaScript لصفحة"},
  {"p": "بتحط الكود جوه وسم `script`. والأفضل إنه يبقى في ملف خارجي بامتداد `.js` وبتحطه في آخر `body` أو في `head` مع `defer`."},
  {"code": "<!DOCTYPE html>\n<html lang=\"ar\" dir=\"rtl\">\n<head>\n  <meta charset=\"utf-8\">\n  <title>أول سكربت</title>\n</head>\n<body>\n  <h1 id=\"title\">أهلاً</h1>\n  <script src=\"app.js\" defer></script>\n</body>\n</html>", "file": "index.html"},
  {"code": "// app.js\nconsole.log('السكربت اشتغل');", "file": "app.js"},
  {"h": "ليه defer"},
  {"p": "`defer` معناها: حمّل الملف في الخلفية، ونفّذه بعد ما الصفحة تخلص تحميل. من غيرها ممكن الكود يشتغل قبل ما العناصر تكون موجودة، وتلاقي خطأ إن العنصر `null`. أو حط السكربت في آخر `body`."},
  {"h": "أول تجربة"},
  {"p": "افتح الصفحة، واضغط كليك يمين ثم Inspect، وروح على تبويب Console. أي `console.log` هتشوفه هناك. الكونسول أهم أداة عندك: بتقرا الأخطاء وتجرب أوامر بسرعة."},
  {"h": "مش Java"},
  {"p": "الاسم مضلّل: JavaScript مش ليها علاقة بـJava. الاتنين مختلفين في كل حاجة تقريبًا، والاسم كان تسويق في التسعينات. متخلطهمش."},
  {"tip": "استخدم الكونسول دايمًا وانت بتتعلم: اكتب سطر، شوف النتيجة، عدّل. التجربة السريعة أسرع من القراءة بس."},
  {"warn": "من غير ما تفهم اللي بتكتبه، الكود هيشتغل مرة ويبوظ في حالة تانية. اسأل نفسك دايمًا: إيه اللي هيحصل لو القيمة دي كانت فاضية؟"}
 ],
 "quiz": [
  {"q": "فين بتشتغل JavaScript؟", "o": ["في المتصفح بس", "في المتصفح وعلى السيرفر بـNode.js", "على السيرفر بس", "في قاعدة البيانات"], "a": 1, "why": "نفس اللغة بتشتغل في المتصفح وفي Node.js على السيرفر."},
  {"q": "إيه فايدة defer في وسم script؟", "o": ["بيسرّع التحميل بس", "بينفّذ الكود بعد ما الصفحة تخلص تحميل", "بيخفي السكربت", "بيلغي الكود"], "a": 1, "why": "بيضمن إن العناصر موجودة قبل ما الكود يشتغل."},
  {"q": "فين بتشوف مخرجات console.log؟", "o": ["في الصفحة نفسها", "في تبويب Console في أدوات المطور", "في ملف تلقائي", "في عنوان الصفحة"], "a": 1, "why": "الكونسول هو المكان اللي بيظهر فيه `console.log`."}
 ]
},
{
 "id": 2, "phase": "البداية", "min": 12, "video": "",
 "title": "console وربط الكود بالصفحة",
 "blocks": [
  {"p": "في الدرس ده هتتعلم تقرا وتكتب في الصفحة من JavaScript: تطبع في الكونسول، وتغيّر نص عنصر موجود."},
  {"h": "الطباعة"},
  {"p": "`console.log` بتطبع أي قيمة. `console.error` للغلطات، و`console.table` لعرض مصفوفة أو كائن في جدول مقروء. الطباعة مش للمستخدم، دي لك وانت بتشتغل."},
  {"code": "console.log('مرحبا');\nconsole.log(2 + 3);\nconsole.table(['HTML', 'CSS', 'JS']);", "file": "app.js"},
  {"h": "الوصول لعنصر"},
  {"p": "`document.getElementById('id')` بترجع العنصر اللي عنده الـid ده، أو `null` لو مش موجود. `document.querySelector('.cls')` بترجع أول عنصر مطابق لأي محدد CSS."},
  {"code": "<h1 id=\"title\">عنوان قديم</h1>\n<p class=\"lead\">فقرة</p>", "file": "index.html"},
  {"code": "var t = document.getElementById('title');\nt.textContent = 'عنوان جديد';\n\ndocument.querySelector('.lead').textContent = 'فقرة اتغيرت';", "file": "app.js"},
  {"h": "textContent وinnerHTML"},
  {"p": "`textContent` بتغيّر النص بس، وآمنة. `innerHTML` بتفسّر النص كـHTML، فلو جواها كود من مستخدم ممكن يبقى خطر. استخدم `textContent` إلا لو محتاج تضيف وسوم فعلًا."},
  {"h": "لو العنصر مش موجود"},
  {"p": "لو الـid غلط، `getElementById` بترجع `null`، ولو حاولت تقرا منها خاصية هيطلع خطأ `Cannot read properties of null`. عشان كده دايمًا اسأل: العنصر موجود فعلًا؟"},
  {"code": "var box = document.getElementById('missing');\nconsole.log(box);            // null\n// box.textContent = 'x';    // خطأ", "file": "app.js"},
  {"tip": "قبل ما تكتب سطر بيغيّر عنصر، اكتب console.log للعنصر وشوفه في الكونسول. لو طلع null، المشكلة في الـid أو إن السكربت بيشتغل قبل الصفحة."},
  {"warn": "`innerHTML` مع نص جاي من مستخدم = ثغرة XSS. أي نص من حد تاني يتكتب بـ`textContent`."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه getElementById لو العنصر مش موجود؟", "o": ["undefined", "null", "خطأ", "عنصر فاضي"], "a": 1, "why": "بترجع `null`، وأي قراءة منها بعد كده بتعمل خطأ."},
  {"q": "إيه الأأمن لتغيير نص عنصر؟", "o": ["innerHTML", "textContent", "outerHTML", "document.write"], "a": 1, "why": "`textContent` بيكتب نص خام من غير تفسير HTML."},
  {"q": "إيه فايدة console.table؟", "o": ["بتطبع جدول مقروء للمصفوفات والكائنات", "بتعمل جدول في الصفحة", "بتحفظ البيانات", "بتوقف الكود"], "a": 0, "why": "عرض منظم في الكونسول، مفيد للمراجعة السريعة."}
 ]
},
{
 "id": 3, "phase": "الأساسيات", "min": 12, "video": "",
 "title": "المتغيرات: let وconst",
 "blocks": [
  {"p": "المتغير اسم بيشاور على قيمة. بتخزن فيه رقم أو نص أو أي حاجة، وبتستخدمه بعدين بدل ما تكرر القيمة."},
  {"h": "let وconst"},
  {"p": "`let` بتعرّف متغير قيمته ممكن تتغير. `const` بتعرّف قيمة ثابتة، ولو حاولت تعيد تعيينها بيطلع خطأ. القاعدة العملية: `const` افتراضيًا، و`let` لما تحتاج تغيّر."},
  {"code": "const name = 'بيشوي';\nlet score = 0;\nscore = score + 10;   // عادي\n// name = 'آخر';      // خطأ", "file": "app.js"},
  {"h": "ليه مش var"},
  {"p": "`var` الطريقة القديمة، وفيها مشاكل: نطاقها أوسع من المتوقع، وبتتنطط فوق تعريفها (hoisting) بشكل مربك. المتصفحات لسه بتدعمها، لكن الكود الجديد بيستخدم `let` و`const`."},
  {"h": "الأسماء"},
  {"p": "الاسم لازم يبدأ بحرف أو `_` أو `$`، وميكونش فيه مسافات، وميكونش كلمة محجوزة زي `let` أو `class`. استخدم camelCase: `userName`, `totalPrice`. والاسم الواضح أهم من القصير."},
  {"code": "const totalPrice = 250;\nconst userName = 'Beshoy';\nconst isReady = true;", "file": "app.js"},
  {"h": "const مش معناها إن المحتوى مقفول"},
  {"p": "`const` بتمنع إعادة تعيين الاسم لقيمة تانية، لكن لو القيمة كائن أو مصفوفة، محتواها ممكن يتغير. ده فرق مهم بيغلط فيه الناس."},
  {"code": "const list = ['HTML'];\nlist.push('CSS');       // مسموح\n// list = [];           // خطأ", "file": "app.js"},
  {"tip": "ابدأ كل متغير بـconst. لو الكود طلب تغيير القيمة، ساعتها حوّله لـlet. كده بتقلل الأخطاء من غير مجهود."},
  {"warn": "متعرّفش متغير وتسيبه من غير قيمة وانت مش محتاج: `let x;` بعدين تنسى تحطله قيمة، فتلاقي `undefined` في مكان مش متوقع."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين let وconst؟", "o": ["مفيش فرق", "let ممكن تتغير، وconst لأ", "const أسرع", "let للأرقام بس"], "a": 1, "why": "`const` بتمنع إعادة التعيين بعد التعريف."},
  {"q": "ينفع أعدل محتوى مصفوفة معرّفة بـconst؟", "o": ["لأ", "أيوه، const بتمنع إعادة التعيين مش التعديل", "بس لو فيها أرقام", "بس بعد let"], "a": 1, "why": "المحتوى ممكن يتغير، الاسم هو اللي ثابت."},
  {"q": "إيه أفضل نمط تسمية؟", "o": ["snake_case", "camelCase", "UPPERCASE للكل", "أسماء من حرف واحد"], "a": 1, "why": "camelCase هو الشائع في JavaScript وواضح."}
 ]
},
{
 "id": 4, "phase": "الأساسيات", "min": 12, "video": "",
 "title": "الأنواع: نص ورقم وبوليَن",
 "blocks": [
  {"p": "كل قيمة في JavaScript ليها نوع. أهم تلاتة في البداية: النص (`string`)، الرقم (`number`)، والقيمة المنطقية (`boolean`)."},
  {"h": "النص"},
  {"p": "النص بين علامات تنصيص مفردة أو مزدوجة أو backtick. الـbacktick بيسمح بكتابة متغير جوه النص بـ`${}` — ودي الطريقة الأنضف لتركيب النصوص."},
  {"code": "const name = 'بيشوي';\nconst age = 22;\nconsole.log(`اسمي ${name} وعمري ${age}`);", "file": "app.js"},
  {"h": "الرقم"},
  {"p": "JavaScript نوع رقم واحد للأعداد العشرية والكسور، ومفيش نوع منفصل للأعداد الصحيحة. وفيه قيم خاصة: `NaN` (مش رقم) و`Infinity`."},
  {"code": "console.log(10 / 2);      // 5\nconsole.log(10 / 0);      // Infinity\nconsole.log('a' * 2);     // NaN", "file": "app.js"},
  {"h": "البوليَن"},
  {"p": "قيمتين بس: `true` و`false`. بتنتج من المقارنات (`5 > 3`)، وبتستخدم في الشروط. متكتبهاش كنص: `'true'` نص، و`true` قيمة منطقية."},
  {"h": "typeof"},
  {"p": "`typeof` بترجع نوع القيمة كنص. مفيدة وانت بتفهم ليه حاجة مش شغالة: لو `typeof x` رجّعت `'string'` وانت متوقع رقم، يبقى القيمة جاية من حقل نصي."},
  {"code": "console.log(typeof 'مرحبا');  // string\nconsole.log(typeof 42);       // number\nconsole.log(typeof true);     // boolean\nconsole.log(typeof undefined); // undefined", "file": "app.js"},
  {"h": "التحويل بين الأنواع"},
  {"p": "`Number('12')` بتحوّل النص لرقم، و`String(12)` بتحوّل الرقم لنص. ولو النص مش رقم، `Number` بترجع `NaN`. التحويل التلقائي بيحصل أحيانًا وبيسبب مفاجآت، فحوّل بنفسك."},
  {"code": "console.log(Number('12') + 1);   // 13\nconsole.log('12' + 1);           // '121'\nconsole.log(Number('abc'));      // NaN", "file": "app.js"},
  {"tip": "أي قيمة جاية من المستخدم (حقل فورم) بتبقى نص. حوّلها لرقم قبل أي حساب بـNumber، وتأكد إنها مش NaN."},
  {"warn": "`+` مع نص بيعمل دمج مش جمع. لو `'5' + 2` طلعت `'52'`، فده السبب."}
 ],
 "quiz": [
  {"q": "إيه ناتج '5' + 2 في JavaScript؟", "o": ["7", "'52'", "52", "NaN"], "a": 1, "why": "`+` مع نص بيدمج، فالناتج نص."},
  {"q": "إيه نوع NaN؟", "o": ["string", "number", "boolean", "undefined"], "a": 1, "why": "`NaN` من نوع `number` رغم إنها معناها «مش رقم»."},
  {"q": "إزاي تحوّل نص لرقم؟", "o": ["String(x)", "Number(x)", "Boolean(x)", "x.toString()"], "a": 1, "why": "`Number` بتحوّل، وبترجع `NaN` لو النص مش رقم."}
 ]
},
{
 "id": 5, "phase": "الأساسيات", "min": 12, "video": "",
 "title": "العمليات الحسابية والمقارنات",
 "blocks": [
  {"p": "العمليات الحسابية في JavaScript واضحة، لكن فيه نقطتين بيغلط فيهم المبتدئ: الباقي (`%`)، والفرق بين `==` و`===`."},
  {"h": "العمليات الأساسية"},
  {"p": "الجمع `+`، الطرح `-`، الضرب `*`، القسمة `/`، والباقي `%`. الباقي مهم جدًا: بيقولك فاضل إيه بعد القسمة. بيستخدم في معرفة الزوجي والفردي، وفي التقسيم على دفعات."},
  {"code": "console.log(10 % 3);   // 1\nconsole.log(10 % 2);   // 0  (زوجي)\nconsole.log(2 + 3 * 4); // 14 (الضرب الأول)", "file": "app.js"},
  {"h": "الأولوية"},
  {"p": "الضرب والقسمة قبل الجمع والطرح، ولو عايز تغيّر الترتيب استخدم أقواس. الأقواس بتوضّح النية حتى لو مش ضرورية."},
  {"h": "المقارنات"},
  {"p": "`>` أصغر/أكبر، `>=`، `<`، `<=`. والتساوي فيه نسختين: `==` بتقارن بعد تحويل النوع، و`===` بتقارن النوع والقيمة مع بعض. استخدم `===` دايمًا، لأن `==` بتعمل مفاجآت زي إن `'5' == 5` صح."},
  {"code": "console.log(5 == '5');    // true  (تحويل تلقائي)\nconsole.log(5 === '5');   // false (نوعين مختلفين)\nconsole.log(5 !== '5');   // true", "file": "app.js"},
  {"h": "العمليات المنطقية"},
  {"p": "`&&` (و): صح لو الاتنين صح. `||` (أو): صح لو واحد على الأقل صح. `!` (نفي): بيعكس القيمة. بتستخدمها في الشروط المركبة."},
  {"code": "const age = 20;\nconst hasId = true;\nconsole.log(age >= 18 && hasId);   // true\nconsole.log(age < 18 || hasId);    // true", "file": "app.js"},
  {"h": "الزيادة والنقصان"},
  {"p": "`x++` بتزيد واحد، و`x--` بتنقص واحد. و`x += 5` معناها `x = x + 5`. الاختصارات دي مقروءة أكتر في العدادات."},
  {"code": "let count = 0;\ncount++;\ncount += 5;\nconsole.log(count);  // 6", "file": "app.js"},
  {"tip": "خلي `===` عادة من أول يوم. لو محتاج تحويل، حوّل بنفسك بـNumber أو String، عشان تعرف بالظبط إيه اللي بيحصل."},
  {"warn": "`==` مع `null` و`undefined` بيعتبرهم متساويين. ده بيلخبط المنطق، و`===` بتفرّق بينهم صح."}
 ],
 "quiz": [
  {"q": "إيه ناتج 10 % 3؟", "o": ["3", "1", "0", "3.33"], "a": 1, "why": "١٠ على ٣ = ٣ والباقي ١."},
  {"q": "إيه الفرق بين == و===؟", "o": ["مفيش فرق", "== بيقارن بعد تحويل النوع، و=== بيقارن النوع والقيمة", "=== أبطأ", "== للأرقام بس"], "a": 1, "why": "`===` أدق وبتمنع المفاجآت."},
  {"q": "إيه ناتج 2 + 3 * 4؟", "o": ["20", "14", "24", "9"], "a": 1, "why": "الضرب الأول: ١٢ + ٢ = ١٤."}
 ]
},
{
 "id": 6, "phase": "الأساسيات", "min": 13, "video": "",
 "title": "الشروط: if و else",
 "blocks": [
  {"p": "الشروط هي اللي بتخلي البرنامج ياخد قرار: لو كذا اعمل كذا، وإلا اعمل حاجة تانية. كل تفاعل في أي موقع مبني على الشروط."},
  {"h": "الصيغة"},
  {"p": "`if (شرط) { ... }` بينفّذ الكود لو الشرط قيمته `true`. و`else` بينفّذ لما الشرط يبقى `false`. و`else if` بتضيف شروط تانية بالترتيب."},
  {"code": "const score = 72;\nif (score >= 70) {\n  console.log('ناجح');\n} else {\n  console.log('محتاج مراجعة');\n}", "file": "app.js"},
  {"code": "const grade = 85;\nif (grade >= 90) {\n  console.log('امتياز');\n} else if (grade >= 75) {\n  console.log('جيد جدًا');\n} else if (grade >= 60) {\n  console.log('جيد');\n} else {\n  console.log('محتاج تحسين');\n}", "file": "app.js"},
  {"h": "الترتيب مهم"},
  {"p": "الشروط بتتفحص من فوق لتحت، وأول شرط صح بينفّذ وباقي الشروط بتتتخطى. عشان كده رتّبها من الأصعب/الأعلى للأقل. لو بدأت بـ`>= 60` الأول، حد جايب ٩٥ هيطلع «جيد»."},
  {"h": "القيم اللي بتتحسب false"},
  {"p": "في الشرط، القيم دي بتتحسب `false`: `false`، `0`، `''` (نص فاضي)، `null`، `undefined`، `NaN`. أي حاجة تانية بتتحسب `true`، حتى النص `'0'`."},
  {"code": "const name = '';\nif (name) {\n  console.log('فيه اسم');\n} else {\n  console.log('الاسم فاضي');   // هيظهر ده\n}", "file": "app.js"},
  {"h": "العامل الثلاثي"},
  {"p": "لما القرار بسيط وقيمتين، `? :` أسرع في الكتابة: `شرط ? قيمة لو صح : قيمة لو غلط`. متستخدمهاش في منطق معقد، لأنها بتصعّب القراءة."},
  {"code": "const age = 20;\nconst label = age >= 18 ? 'بالغ' : 'قاصر';\nconsole.log(label);", "file": "app.js"},
  {"h": "switch"},
  {"p": "لما بتقارن نفس المتغير بقيم محددة كتير، `switch` أنضف من سلسلة `else if`. ولازم `break` بعد كل حالة، وإلا التنفيذ بيكمل للحالة اللي بعدها."},
  {"code": "const day = 'الجمعة';\nswitch (day) {\n  case 'الجمعة':\n    console.log('إجازة');\n    break;\n  default:\n    console.log('يوم عمل');\n}", "file": "app.js"},
  {"tip": "اقرا الشرط بصوت عالي: «لو النتيجة أكبر من أو تساوي ٧٠». لو مش قادر تقراه ببساطة، أعِد كتابته."},
  {"warn": "`if (x = 5)` مش مقارنة، ده تعيين، وهيحسب `true` دايمًا. المقارنة `===`. الغلطة دي بتضيّع وقت طويل في التصحيح."}
 ],
 "quiz": [
  {"q": "إيه اللي بيحصل لو بدأت بسلسلة else if بشرط >= 60 وبعدها >= 90؟", "o": ["بيشتغل صح", "حد جايب ٩٥ هيطلع في أول شرط صح", "بيطلع خطأ", "مفيش فرق"], "a": 1, "why": "أول شرط صح بينفّذ، والباقي بيتتخطى."},
  {"q": "أي قيمة بتتحسب false في الشرط؟", "o": ["'0'", "0", "'false'", "[]"], "a": 1, "why": "الرقم صفر بيتحسب false، لكن النص '0' بيتحسب true."},
  {"q": "إيه اللي لازم بعد كل case في switch؟", "o": ["return", "break", "else", "console.log"], "a": 1, "why": "من غير `break` التنفيذ بيكمل للحالة اللي بعدها."}
 ]
}
]

EX = {
 1: {
  'brief': 'اكتب سكربت بيطبع في الكونسول «السكربت اشتغل»، وبيحط في العنصر #title النص «أهلاً بيك».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <h1 id="title">قديم</h1>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <h1 id="title">قديم</h1>\n  <script>\n    console.log(\'السكربت اشتغل\');\n    document.getElementById(\'title\').textContent = \'أهلاً بيك\';\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'العنوان اتغير للنص المطلوب', 'js': "var h=doc.getElementById('title');return !!h&&h.textContent.trim()==='أهلاً بيك';"},
    {'t': 'فيه console.log في الكود', 'js': "return /console\\.log/.test(code);"},
  ]},
 2: {
  'brief': 'اكتب سكربت بيغيّر نص العنصر #title لـ«عنوان جديد» ونص العنصر .lead لـ«فقرة اتغيرت» باستخدام textContent.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <h1 id="title">عنوان قديم</h1>\n  <p class="lead">فقرة</p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <h1 id="title">عنوان قديم</h1>\n  <p class="lead">فقرة</p>\n  <script>\n    document.getElementById(\'title\').textContent = \'عنوان جديد\';\n    document.querySelector(\'.lead\').textContent = \'فقرة اتغيرت\';\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'العنوان اتغير', 'js': "var h=doc.getElementById('title');return !!h&&h.textContent.trim()==='عنوان جديد';"},
    {'t': 'الفقرة اتغيرت', 'js': "var p=doc.querySelector('.lead');return !!p&&p.textContent.trim()==='فقرة اتغيرت';"},
    {'t': 'استخدمت textContent', 'js': "return /textContent/.test(code);"},
  ]},
 3: {
  'brief': 'عرّف const اسمها name بالقيمة «بيشوي»، وlet اسمها score بتبدأ صفر وتزيد ١٠، واطبع الناتج في العنصر #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const name = \'بيشوي\';\n    let score = 0;\n    score = score + 10;\n    document.getElementById(\'out\').textContent = name + \' - \' + score;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه const للاسم', 'js': "return /const\\s+name\\s*=/.test(code);"},
    {'t': 'فيه let للنتيجة', 'js': "return /let\\s+score\\s*=/.test(code);"},
    {'t': 'الناتج مكتوب في الصفحة', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('بيشوي')>-1&&o.textContent.indexOf('10')>-1;"},
  ]},
 4: {
  'brief': 'استخدم typeof على تلات قيم (نص، رقم، بوليَن) واطبع النتيجة في #out في سطر واحد مفصول بشرطة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    var types = typeof \'مرحبا\' + \' - \' + typeof 42 + \' - \' + typeof true;\n    document.getElementById(\'out\').textContent = types;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه typeof في الكود', 'js': "return /typeof/.test(code);"},
    {'t': 'النتيجة فيها string وnumber وboolean', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('string')>-1&&t.indexOf('number')>-1&&t.indexOf('boolean')>-1;"},
  ]},
 5: {
  'brief': 'احسب 10 % 3 واطبعه، وقارن 5 و\'5\' بـ=== واطبع النتيجة، في عنصر #out مفصولين بشرطة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    var rest = 10 % 3;\n    var same = 5 === \'5\';\n    document.getElementById(\'out\').textContent = rest + \' - \' + same;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه عملية الباقي %', 'js': "return /%/.test(code);"},
    {'t': 'استخدمت ===', 'js': "return /===/.test(code);"},
    {'t': 'النتيجة 1 و false', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('1')>-1&&t.indexOf('false')>-1;"},
  ]},
 6: {
  'brief': 'عرّف درجة score = 72، ولو أكبر من أو تساوي 70 اطبع «ناجح» في #out، وإلا اطبع «محتاج مراجعة».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const score = 72;\n    if (score >= 70) {\n      document.getElementById(\'out\').textContent = \'ناجح\';\n    } else {\n      document.getElementById(\'out\').textContent = \'محتاج مراجعة\';\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه شرط if', 'js': "return /if\\s*\\(/.test(code);"},
    {'t': 'فيه else', 'js': "return /else/.test(code);"},
    {'t': 'النتيجة «ناجح»', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='ناجح';"},
  ]}
}
