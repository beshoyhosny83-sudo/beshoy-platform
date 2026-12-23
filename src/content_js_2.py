# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 7 إلى 12

LESSONS = [
{
 "id": 7, "phase": "الأساسيات", "min": 12, "video": "",
 "title": "حلقة for: كرّر من غير تكرار",
 "blocks": [
  {"p": "لو محتاج تنفّذ نفس الحاجة عشر مرات، مش هتكتبها عشر مرات. الحلقة `for` بتكرر بلوك كود عدد معروف من المرات."},
  {"h": "الشكل"},
  {"p": "`for (البداية; الشرط; الخطوة)`. البداية بتعرّف العداد مرة واحدة، الشرط بيتفحص قبل كل دورة، والخطوة بتتنفّذ بعد كل دورة."},
  {"code": "for (let i = 1; i <= 5; i++) {\n  console.log(i);\n}\n// 1 2 3 4 5", "file": "app.js"},
  {"h": "إزاي بتشتغل بالترتيب"},
  {"p": "١) `let i = 1`. ٢) هل `i <= 5`؟ أيوه. ٣) نفّذ الجسم. ٤) `i++`. ٥) ارجع للشرط. ولما الشرط يبقى `false` الحلقة بتقف."},
  {"h": "العد التنازلي"},
  {"p": "نفس الفكرة بس بالعكس: ابدأ من رقم كبير، واشترط إنه أكبر من صفر، وقلّل بـ`i--`."},
  {"code": "for (let i = 3; i > 0; i--) {\n  console.log(i);\n}\nconsole.log('انطلق');", "file": "app.js"},
  {"h": "المرور على مصفوفة"},
  {"p": "أشهر استخدام: المرور على عناصر مصفوفة. `arr.length` بترجع عدد العناصر، والفهرس بيبدأ من صفر، فآخر فهرس `length - 1`."},
  {"code": "const langs = ['HTML', 'CSS', 'JS'];\nfor (let i = 0; i < langs.length; i++) {\n  console.log(i, langs[i]);\n}", "file": "app.js"},
  {"h": "for...of"},
  {"p": "لما مش محتاج الفهرس، `for...of` أبسط وأقرأ: بيمر على القيم نفسها. ولما تحتاج الفهرس استخدم `for` العادية أو `forEach`."},
  {"code": "for (const lang of ['HTML', 'CSS', 'JS']) {\n  console.log(lang);\n}", "file": "app.js"},
  {"h": "أخطاء شائعة"},
  {"p": "خطأ الحدود: `<` مش `<=` لو بتعد من صفر لـ`length`، وإلا هتقرا عنصر مش موجود (`undefined`). وخطأ الحلقة اللي مابتنتهيش: لو نسيت `i++`، الشرط بيفضل صح والبرنامج بيتعلّق."},
  {"tip": "خلي أسماء العدادات واضحة: `i` للفهرس، و`row` أو `item` لو المعنى أهم. الحلقة المتداخلة محتاجة أسماء مختلفة (`i` و`j`)."},
  {"warn": "متغيّرش `length` جوه الحلقة. لو المصفوفة بتتغير وانت بتلف عليها، النتيجة بتبقى غير متوقعة."}
 ],
 "quiz": [
  {"q": "إيه ترتيب تنفيذ أجزاء for؟", "o": ["شرط ثم بداية ثم خطوة", "بداية ثم شرط ثم جسم ثم خطوة", "جسم ثم بداية", "خطوة ثم شرط"], "a": 1, "why": "البداية مرة، بعدها شرط/جسم/خطوة في كل دورة."},
  {"q": "إيه اللي بيحصل لو نسيت i++ في for؟", "o": ["بيطلع خطأ", "الحلقة مابتنتهيش", "بيتخطى الحلقة", "بيشتغل عادي"], "a": 1, "why": "الشرط بيفضل صح، فالبرنامج بيتعلّق."},
  {"q": "إمتى تستخدم for...of؟", "o": ["لما تحتاج الفهرس", "لما تحتاج القيم بس", "للأرقام فقط", "للشروط"], "a": 1, "why": "أبسط لما مش محتاج الفهرس."}
 ]
},
{
 "id": 8, "phase": "الأساسيات", "min": 11, "video": "",
 "title": "while و do...while",
 "blocks": [
  {"p": "`for` مناسبة لما تعرف عدد المرات. `while` مناسبة لما مش عارف: بتفضل تلف طول ما الشرط صح."},
  {"h": "while"},
  {"p": "بتفحص الشرط الأول، ولو صح بتنفّذ الجسم، وبعدين ترجع تفحص تاني. لو الشرط غلط من الأول، الجسم مابيتنفّذش خالص."},
  {"code": "let count = 0;\nwhile (count < 3) {\n  console.log(count);\n  count++;\n}", "file": "app.js"},
  {"h": "do...while"},
  {"p": "بتنفّذ الجسم مرة واحدة على الأقل، وبعدين تفحص الشرط. مفيدة لما لازم تعمل حاجة قبل ما تعرف إذا كانت محتاجة تتكرر (زي عرض قايمة وانتظار اختيار)."},
  {"code": "let n = 10;\ndo {\n  console.log('هتطبع مرة واحدة على الأقل');\n  n++;\n} while (n < 5);", "file": "app.js"},
  {"h": "خطر الحلقة اللانهائية"},
  {"p": "لو الشرط فضل صح ومفيش حاجة بتغيّره، البرنامج بيتعلّق والمتصفح بيقف. لازم يكون جوه الحلقة حاجة بتقرّب الشرط من الانتهاء. ولو حصل، المتصفح بيسألك توقف الصفحة."},
  {"h": "break وcontinue"},
  {"p": "`break` بتخرج من الحلقة خالص. `continue` بتتخطى الدورة الحالية وتكمل اللي بعدها. مفيدين بس استخدمهم بحساب، لأنهم بيصعّبوا تتبع الكود."},
  {"code": "for (let i = 0; i < 10; i++) {\n  if (i === 3) continue;   // يتخطى 3\n  if (i === 6) break;      // يقف عند 6\n  console.log(i);\n}", "file": "app.js"},
  {"h": "إمتى إيه"},
  {"p": "عدد معروف من التكرار → `for`. شرط بيتغير في وقت غير معروف (لحد ما المستخدم يدوس إلغاء) → `while`. محتاج تنفيذ مرة على الأقل → `do...while`."},
  {"tip": "لو لقيت نفسك بتكتب while مع عداد بيزيد في الآخر، فكر لو `for` أوضح. القراءة أهم من الاختصار."},
  {"warn": "`while (true)` من غير `break` = تعليق مؤكد. لو محتاج حلقة بلا نهاية مقصودة، حط شرط خروج واضح."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين while وdo...while؟", "o": ["مفيش فرق", "do...while بتنفّذ مرة على الأقل حتى لو الشرط غلط", "while أسرع", "do...while للأرقام"], "a": 1, "why": "الفحص في do...while بعد الجسم."},
  {"q": "إيه اللي بيعمله continue؟", "o": ["بيخرج من الحلقة", "بيتخطى الدورة الحالية ويكمل", "بيوقف البرنامج", "بيعيد من الأول"], "a": 1, "why": "بيسيب الدورة الحالية بس."},
  {"q": "إيه سبب الحلقة اللانهائية الأشهر؟", "o": ["نسيان تغيير الشرط", "استخدام let", "زيادة الشروط", "الطباعة الكتير"], "a": 0, "why": "لو مفيش حاجة بتغيّر الشرط، الحلقة مابتخلصش."}
 ]
},
{
 "id": 9, "phase": "الدوال", "min": 12, "video": "",
 "title": "الدوال: كود بتسميه وتستدعيه",
 "blocks": [
  {"p": "الدالة بلوك كود ليه اسم، بتكتبه مرة وتستخدمه كتير. كل حاجة في JavaScript تقريبًا مبنية على الدوال."},
  {"h": "التعريف والاستدعاء"},
  {"p": "بتعرّف بـ`function` وبعدها اسم، وبعدها أقواس، وبعدها جسم بين `{}`. والاستدعاء بكتابة الاسم مع أقواس. من غير الأقواس، بتبقى إشارة للدالة نفسها مش تنفيذ."},
  {"code": "function greet() {\n  console.log('أهلاً');\n}\n\ngreet();   // أهلاً\ngreet();   // أهلاً", "file": "app.js"},
  {"h": "دوال بسطر واحد"},
  {"p": "فيه شكل مختصر (arrow function): `const greet = () => { ... }`. نفس المعنى، وبيفيد لما تمرر دالة كمعامل."},
  {"code": "const greet = () => console.log('أهلاً');\ngreet();", "file": "app.js"},
  {"h": "ليه الدوال مهمة"},
  {"p": "بتمنع التكرار، وبتخلي الكود مقروء (الاسم بيقول إيه اللي بيحصل)، وبتخلي التعديل في مكان واحد. لو لقيت نفس الكود بيتكرر مرتين، حوّله دالة."},
  {"h": "الدالة بترجع قيمة"},
  {"p": "الدالة اللي مالهاش `return` بترجع `undefined`. و`return` بتوقف الدالة وبترجع القيمة. أي كود بعد `return` في نفس المسار مش هيتنفّذ."},
  {"code": "function sum(a, b) {\n  return a + b;\n}\nconst total = sum(2, 3);\nconsole.log(total);   // 5", "file": "app.js"},
  {"h": "الدوال بتقبل دوال"},
  {"p": "في JavaScript الدوال قيم زي الأرقام: تقدر تخزنها في متغير، وتمررها كمعامل، وترجعها من دالة. الخاصية دي هي أساس `map` و`filter` والأحداث."},
  {"code": "const run = (fn) => fn();\nrun(() => console.log('اتنفذت من جوه دالة'));", "file": "app.js"},
  {"tip": "اسم الدالة يبدأ بفعل: `getTotal`, `showError`, `validateEmail`. الاسم الواضح بيغني عن التعليق."},
  {"warn": "دالة بتعمل أكتر من حاجة بتبقى صعبة الاختبار. دالة واحدة، مهمة واحدة."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه دالة من غير return؟", "o": ["null", "undefined", "0", "خطأ"], "a": 1, "why": "الدالة من غير `return` بترجع `undefined`."},
  {"q": "إيه فايدة الدوال؟", "o": ["بتسرّع المتصفح", "بتمنع التكرار وبتخلي الكود مقروء", "بتقلل الملفات", "بتخفي الكود"], "a": 1, "why": "تجميع منطق مكرر في مكان واحد باسم واضح."},
  {"q": "إيه اللي بيوقف الدالة وبيرجع قيمة؟", "o": ["break", "continue", "return", "console.log"], "a": 2, "why": "`return` بتنهي الدالة وبترجع القيمة."}
 ]
},
{
 "id": 10, "phase": "الدوال", "min": 12, "video": "",
 "title": "المعاملات والقيم الافتراضية",
 "blocks": [
  {"p": "المعاملات (parameters) هي المدخلات اللي الدالة بتشتغل بيها. الفهم الصح ليها بيمنع أخطاء كتير."},
  {"h": "المعامل والقيمة"},
  {"p": "اللي بتكتبه في تعريف الدالة اسمه معامل، واللي بتبعته وقت الاستدعاء اسمه قيمة (argument). لو بعت أقل، الناقص بيبقى `undefined`؛ ولو بعت أكتر، الزيادة بتتجاهل."},
  {"code": "function greet(name) {\n  console.log('أهلاً ' + name);\n}\ngreet('بيشوي');   // أهلاً بيشوي\ngreet();          // أهلاً undefined", "file": "app.js"},
  {"h": "القيم الافتراضية"},
  {"p": "تقدر تحدد قيمة افتراضية بـ`=` في التعريف. بتتستخدم لو القيمة مبعوتة `undefined`. ده بيحمي من الأخطاء ومن ظهور `undefined` في الواجهة."},
  {"code": "function greet(name = 'يا صديقي') {\n  console.log('أهلاً ' + name);\n}\ngreet();          // أهلاً يا صديقي", "file": "app.js"},
  {"h": "الترتيب مهم"},
  {"p": "المعاملات بتتطابق بالترتيب. لو الدالة بتاخد `(a, b)` وبعتّ `(b, a)`، النتيجة غلط. لما المعاملات تكتر، استخدم كائن واحد فيه أسماء — أوضح وأأمن."},
  {"code": "function makeUser({ name, age = 18 }) {\n  return name + ' - ' + age;\n}\nconsole.log(makeUser({ name: 'بيشوي' }));", "file": "app.js"},
  {"h": "المعاملات بتتنسخ"},
  {"p": "لما تمرر قيمة بسيطة (رقم أو نص)، الدالة بتشتغل على نسخة، والتغيير جواها مش بيأثر بره. لكن الكائنات والمصفوفات بتتمرر بالإشارة، فالتعديل جواها بيأثر بره — وده مصدر أخطاء شائع."},
  {"code": "function addItem(list) {\n  list.push('جديد');   // بيأثر على المصفوفة الأصلية\n}\nconst arr = [];\naddItem(arr);\nconsole.log(arr);   // ['جديد']", "file": "app.js"},
  {"h": "عدد غير معروف من المعاملات"},
  {"p": "`...numbers` بتجمع أي عدد من القيم في مصفوفة. مفيدة في دالة جمع أو دالة بتستقبل اختيارات."},
  {"code": "function total(...numbers) {\n  return numbers.reduce((a, b) => a + b, 0);\n}\nconsole.log(total(1, 2, 3));   // 6", "file": "app.js"},
  {"tip": "أكتر من تلات معاملات = إشارة إنك محتاج كائن. الكائن بيخلي الاستدعاء مقروء: `saveUser({ name, email, age })`."},
  {"warn": "متعدّلش المصفوفة أو الكائن اللي جاي كمعامل إلا لو ده مقصود وموثّق. الأفضل ترجع نسخة جديدة."}
 ],
 "quiz": [
  {"q": "إيه قيمة معامل مبعوتش؟", "o": ["null", "undefined", "0", "نص فاضي"], "a": 1, "why": "المعامل الناقص بيبقى `undefined`، وبتشتغل القيمة الافتراضية لو موجودة."},
  {"q": "إمتى بتتستخدم القيمة الافتراضية؟", "o": ["دايمًا", "لما القيمة تكون undefined", "لما تكون null", "لما تكون صفر"], "a": 1, "why": "القيمة الافتراضية بتشتغل مع `undefined` بس."},
  {"q": "تمرير مصفوفة لدالة وتغييرها جواها بيأثر على الأصل؟", "o": ["لأ", "أيوه، لأن المصفوفات بتتمرر بالإشارة", "بس لو const", "بس لو فاضية"], "a": 1, "why": "الكائنات والمصفوفات بالإشارة، فالتعديل بيأثر بره."}
 ]
},
{
 "id": 11, "phase": "الدوال", "min": 12, "video": "",
 "title": "النطاق (scope): المتغير بيتشاف فين",
 "blocks": [
  {"p": "النطاق معناه: من فين تقدر توصل للمتغير. فهمه بيمنع أخطاء غريبة زي «المتغير موجود هنا ومش موجود هناك»."},
  {"h": "النطاق العالمي"},
  {"p": "أي متغير معرّف بره أي دالة أو بلوك بيبقى في النطاق العالمي، وأي حاجة في الصفحة تقدر توصله. الإكثار منه خطر: أي كود يقدر يغيّره."},
  {"h": "نطاق الدالة والبلوك"},
  {"p": "`let` و`const` جوه `{}` بتبقى محبوسة في البلوك ده. `var` بتتسرّب بره البلوك لكن بتفضل محبوسة جوه الدالة — وده أحد أسباب إننا مانستخدمهاش."},
  {"code": "if (true) {\n  let inside = 'جوه';\n  var leaked = 'بره؟';\n}\n// console.log(inside);  // خطأ: مش موجود\nconsole.log(leaked);     // 'بره؟'", "file": "app.js"},
  {"h": "الدالة بتشوف اللي بره"},
  {"p": "الدالة تقدر تقرا المتغيرات اللي في نطاق أعلى منها. لكن اللي بره مايشوفش اللي جوه الدالة. ولو عرّفت نفس الاسم جوه، بيحجب اللي بره (shadowing)."},
  {"code": "const name = 'بره';\nfunction show() {\n  const name = 'جوه';\n  console.log(name);   // جوه\n}\nshow();\nconsole.log(name);     // بره", "file": "app.js"},
  {"h": "hoisting"},
  {"p": "تعريفات الدوال و`var` بتترفع لأول النطاق، فتقدر تستدعي دالة قبل تعريفها في الكود. لكن `let` و`const` بتفضل في حالة «مش متاحة» لحد سطر التعريف، فاستخدامها قبله بيعمل خطأ."},
  {"code": "console.log(typeof greet);   // function\ngreet();\nfunction greet() { console.log('أهلاً'); }\n\n// console.log(x);  // خطأ\n// let x = 1;", "file": "app.js"},
  {"h": "ليه ده مهم"},
  {"p": "لو لقيت `undefined` في مكان غريب، أو خطأ «is not defined»، فالمشكلة في النطاق أو الترتيب. اقرا الكود من فوق لتحت واسأل: المتغير ده معرّف فين بالنسبة للمكان اللي بستخدمه فيه؟"},
  {"tip": "قلّل المتغيرات العالمية لأقل عدد. خلي كل حاجة جوه دالتها أو في نطاق مكوّنها، والكود هيبقى أسهل في التتبع."},
  {"warn": "متعرّفش متغير من غير `let` أو `const`: ده بيعمله عالمي بالغلط، وبيلخبط أي كود تاني بنفس الاسم."}
 ],
 "quiz": [
  {"q": "متغير let معرّف جوه بلوك if — فين بيتشاف؟", "o": ["في الصفحة كلها", "جوه البلوك بس", "في الدالة كلها", "في الملف بس"], "a": 1, "why": "`let` و`const` محبوسين في البلوك."},
  {"q": "إيه اللي بيحصل لو استخدمت let قبل تعريفه؟", "o": ["بيبقى undefined", "بيطلع خطأ", "بيشتغل عادي", "بيتجاهله"], "a": 1, "why": "بيفضل في حالة غير متاحة لحد سطر التعريف."},
  {"q": "ليه بنقلل المتغيرات العالمية؟", "o": ["أسرع", "أي كود يقدر يغيّرها فبتقل الأخطاء لو قلّت", "بتاخد ذاكرة أكتر", "مش مهم"], "a": 1, "why": "التعرض للتغيير من أي مكان بيصعّب التتبع."}
 ]
},
{
 "id": 12, "phase": "المصفوفات والكائنات", "min": 13, "video": "",
 "title": "المصفوفات: تخزين قايمة قيم",
 "blocks": [
  {"p": "المصفوفة (array) قايمة مرتبة من القيم. بتستخدمها لكل حاجة فيها أكثر من عنصر: دروس، منتجات، رسائل."},
  {"h": "التعريف والوصول"},
  {"p": "بتتكتب بين أقواس مربعة، والعناصر مفصولة بفواصل. الوصول بالفهرس اللي بيبدأ من صفر. `length` بترجع العدد."},
  {"code": "const langs = ['HTML', 'CSS', 'JS'];\nconsole.log(langs[0]);      // HTML\nconsole.log(langs.length);  // 3\nconsole.log(langs[langs.length - 1]);  // JS", "file": "app.js"},
  {"h": "التعديل"},
  {"p": "`push` بتضيف في الآخر، `pop` بتشيل من الآخر، `unshift` بتضيف في الأول، `shift` بتشيل من الأول. المصفوفة المعرّفة بـ`const` بتقبل التعديل ده، لأن الاسم ثابت مش المحتوى."},
  {"code": "const list = ['أ'];\nlist.push('ب');      // ['أ','ب']\nlist.pop();          // ['أ']\nlist.unshift('س');   // ['س','أ']", "file": "app.js"},
  {"h": "البحث"},
  {"p": "`includes` بتقول موجود ولا لأ، و`indexOf` بترجع مكانه أو `-1`. `indexOf` على عنصر مش موجود بترجع `-1`، وهي سبب خطأ شائع لو اتفحصت كـ`true`."},
  {"code": "const nums = [10, 20, 30];\nconsole.log(nums.includes(20));   // true\nconsole.log(nums.indexOf(30));    // 2\nconsole.log(nums.indexOf(99));    // -1", "file": "app.js"},
  {"h": "المرور والتحويل"},
  {"p": "`forEach` بتمر على العناصر، `map` بترجع مصفوفة جديدة بعد تحويل كل عنصر، و`filter` بترجع العناصر اللي تحقق شرط. `join` بتدمج العناصر في نص."},
  {"code": "const prices = [100, 250, 80];\nconst withTax = prices.map((p) => p * 1.14);\nconst big = prices.filter((p) => p > 100);\nconsole.log(withTax);\nconsole.log(big);\nconsole.log(prices.join(' - '));", "file": "app.js"},
  {"h": "نسخ ولا إشارة"},
  {"p": "`const copy = arr` مش نسخة، ده اسم تاني لنفس المصفوفة. لو عدّلت في واحدة، التانية بتتغير. النسخة الحقيقية `[...arr]` أو `arr.slice()`."},
  {"code": "const a = [1, 2];\nconst b = a;        // نفس المصفوفة\nconst c = [...a];   // نسخة\nb.push(3);\nconsole.log(a.length);  // 3\nconsole.log(c.length);  // 2", "file": "app.js"},
  {"tip": "استخدم `map` و`filter` بدل حلقات بتعدّل مصفوفة تانية. الكود بيبقى أقصر وأوضح، ومفيش أخطاء فهارس."},
  {"warn": "`arr[arr.length]` بيضيف في الآخر، لكن `push` أوضح. وقراءة فهرس مش موجود بترجع `undefined` مش خطأ — خد بالك."}
 ],
 "quiz": [
  {"q": "إيه فهرس أول عنصر في المصفوفة؟", "o": ["1", "0", "-1", "حسب المصفوفة"], "a": 1, "why": "الفهارس بتبدأ من صفر."},
  {"q": "إيه اللي بترجعه indexOf لو العنصر مش موجود؟", "o": ["null", "undefined", "-1", "0"], "a": 2, "why": "`-1`، وده بيفشل لو اتفحص كـtrue."},
  {"q": "إيه الفرق بين map وforEach؟", "o": ["مفيش فرق", "map بترجع مصفوفة جديدة، وforEach مابترجعش", "forEach أسرع", "map للكائنات"], "a": 1, "why": "`map` بتحوّل وبترجع مصفوفة جديدة."}
 ]
}
]

EX = {
 7: {
  'brief': 'استخدم حلقة for تطبع الأرقام من ١ لـ٥ في عنصر #out مفصولة بمسافة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    var text = \'\';\n    for (let i = 1; i <= 5; i++) {\n      text += i + \' \';\n    }\n    document.getElementById(\'out\').textContent = text.trim();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه حلقة for', 'js': "return /for\\s*\\(/.test(code);"},
    {'t': 'النتيجة 1 2 3 4 5', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim().replace(/\\s+/g,' ')==='1 2 3 4 5';"},
  ]},
 8: {
  'brief': 'استخدم while لعدّ من ٠ لـ٢ في عنصر #out، وبعدها do...while تنفّذ مرة واحدة على الأقل وتكتب «تم».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    var out = [];\n    let n = 0;\n    while (n < 3) {\n      out.push(n);\n      n++;\n    }\n    do {\n      out.push(\'تم\');\n    } while (false);\n    document.getElementById(\'out\').textContent = out.join(\' \');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه while', 'js': "return /while\\s*\\(/.test(code);"},
    {'t': 'فيه do...while', 'js': "return /do\\s*\\{/.test(code)&&/\\}\\s*while/.test(code);"},
    {'t': 'النتيجة فيها 0 1 2 وتم', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('0 1 2')>-1&&t.indexOf('تم')>-1;"},
  ]},
 9: {
  'brief': 'اعمل دالة اسمها sum بتاخد رقمين وبترجع مجموعهما، واستدعيها بـ2 و3 واطبع الناتج في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function sum(a, b) {\n      return a + b;\n    }\n    document.getElementById(\'out\').textContent = sum(2, 3);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة اسمها sum', 'js': "return /function\\s+sum\\s*\\(/.test(code);"},
    {'t': 'الدالة فيها return', 'js': "return /return/.test(code);"},
    {'t': 'الناتج 5', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='5';"},
  ]},
 10: {
  'brief': 'اعمل دالة greet بتاخد اسم بقيمة افتراضية «يا صديقي»، واطبع ناتج استدعائها من غير معامل في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function greet(name = \'يا صديقي\') {\n      return \'أهلاً \' + name;\n    }\n    document.getElementById(\'out\').textContent = greet();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قيمة افتراضية للمعامل', 'js': "return /function\\s+greet\\s*\\(\\s*name\\s*=\\s*/.test(code);"},
    {'t': 'الناتج فيه «يا صديقي»', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('يا صديقي')>-1;"},
  ]},
 11: {
  'brief': 'اكتب كود فيه متغير عالمي name = «بره»، ودالة show فيها متغير محلي بنفس الاسم = «جوه» وبتطبع المحلي في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const name = \'بره\';\n    function show() {\n      const name = \'جوه\';\n      document.getElementById(\'out\').textContent = name;\n    }\n    show();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة show', 'js': "return /function\\s+show\\s*\\(/.test(code);"},
    {'t': 'الناتج «جوه» مش «بره»', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='جوه';"},
  ]},
 12: {
  'brief': 'اعمل مصفوفة فيها [100, 250, 80]، واطبع مجموع العناصر اللي أكبر من 100 في #out، وعدد العناصر الكلي.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const prices = [100, 250, 80];\n    const big = prices.filter((p) => p > 100);\n    const total = big.reduce((a, b) => a + b, 0);\n    document.getElementById(\'out\').textContent = total + \' من \' + prices.length;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مصفوفة بالأسعار', 'js': "return /\\[\\s*100\\s*,\\s*250\\s*,\\s*80\\s*\\]/.test(code);"},
    {'t': 'استخدمت filter', 'js': "return /filter/.test(code);"},
    {'t': 'الناتج فيه 250 و3', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('250')>-1&&t.indexOf('3')>-1;"},
  ]}
}
