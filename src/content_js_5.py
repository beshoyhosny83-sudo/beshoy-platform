# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 25 إلى 30

LESSONS = [
{
 "id": 25, "phase": "النصوص والقوالب", "min": 12, "video": "",
 "title": "قوالب النصوص (template literals)",
 "blocks": [
  {"p": "لو بتجمع نصوص بمتغيرات، `+` بتخلي الكود مليان علامات. قوالب النصوص (backtick) بتنضّف ده خالص."},
  {"h": "التركيب"},
  {"p": "النص بين علامتين backtick `، وأي متغير جوه `${}` بيتحول لقيمته. أي تعبير جوه `${}` بيتحسب، مش بس متغيرات."},
  {"code": "const name = 'بيشوي';\nconst count = 3;\nconsole.log(`أهلاً ${name}، عندك ${count} دروس`);\nconsole.log(`المجموع: ${count * 2}`);", "file": "app.js"},
  {"h": "أسطر متعددة"},
  {"p": "من غير backtick، السطر الجديد محتاج `\\n`. مع القوالب، بتكتب السطر زي ما هو والنص بيحتفظ بالتنسيق."},
  {"code": "const card = `\n  <article>\n    <h2>${name}</h2>\n    <p>${count} دروس</p>\n  </article>\n`;\nconsole.log(card);", "file": "app.js"},
  {"h": "استخدام عملي"},
  {"p": "بناء HTML من بيانات، رسائل خطأ فيها تفاصيل، وعناوين ديناميكية. القوالب بتخلي النص مقروء وانت بتقراه كأنه النتيجة النهائية."},
  {"code": "const lessons = [\n  { title: 'المتغيرات', done: true },\n  { title: 'الشروط', done: false }\n];\n\nconst html = lessons\n  .map((l) => `<li class=\"${l.done ? 'done' : ''}\">${l.title}</li>`)\n  .join('');\n\nconsole.log(html);", "file": "app.js"},
  {"h": "خد بالك من الأمان"},
  {"p": "لو بتحط نص جاي من مستخدم جوه قالب HTML وتبعته لـ`innerHTML`، ممكن يبقى فيه كود خبيث. الحل: استخدم `textContent`، أو نظّف النص، أو ابني العناصر بـ`createElement`."},
  {"h": "علامة backtick جوه النص"},
  {"p": "لو محتاج backtick جوه القالب، اكتبه بهروب: `` \\` ``. ولو محتاج `${` كنص عادي، اكتب `\\${`."},
  {"tip": "استخدم القوالب لأي نص فيه متغير واحد على الأقل. `'أهلاً ' + name` أطول وأصعب في القراءة من `` `أهلاً ${name}` ``."},
  {"warn": "قالب فيه نص من مستخدم + `innerHTML` = ثغرة XSS. القوالب سهّلت الكتابة، وماسهّلتش الأمان."}
 ],
 "quiz": [
  {"q": "إيه اللي بيتكتب جوه ${}؟", "o": ["نص ثابت", "تعبير أو متغير بيتحسب", "تعليق", "اسم ملف"], "a": 1, "why": "أي تعبير JavaScript بيتحسب ويتحول لنص."},
  {"q": "إيه ميزة القوالب عن علامات التنصيص؟", "o": ["أسرع", "بتسمح بمتغيرات وأسطر متعددة", "بتشتغل في المتصفحات القديمة", "بتلغي الحاجة للأقواس"], "a": 1, "why": "الأسطر المتعددة والـ`${}` أهم ميزتين."},
  {"q": "قالب فيه نص مستخدم وبيروح لـinnerHTML — إيه الخطر؟", "o": ["بطء", "XSS", "مفيش خطر", "مشكلة تنسيق"], "a": 1, "why": "النص ممكن يحتوي كود HTML/JS خبيث."}
 ]
},
{
 "id": 26, "phase": "البيانات المتقدمة", "min": 12, "video": "",
 "title": "sort وترتيب المصفوفات",
 "blocks": [
  {"p": "`sort` بترتّب المصفوفة في مكانها (بتعدّلها). وسلوكها الافتراضي فيه مفاجأة لازم تعرفها."},
  {"h": "السلوك الافتراضي"},
  {"p": "من غير دالة مقارنة، `sort` بتحوّل العناصر لنصوص وترتبها أبجديًا. عشان كده `[10, 9, 100]` بتطلع `[10, 100, 9]` — لأن `'10'` أصغر من `'9'` أبجديًا."},
  {"code": "console.log([10, 9, 100].sort());   // [10, 100, 9]", "file": "app.js"},
  {"h": "دالة المقارنة"},
  {"p": "بتاخد عنصرين وبترجع رقم: سالب يعني الأول قبل التاني، موجب يعني العكس، صفر يعني متساويين. عشان ترتب أرقام تصاعدي: `(a, b) => a - b`."},
  {"code": "const nums = [10, 9, 100];\nconsole.log([...nums].sort((a, b) => a - b));   // [9, 10, 100]\nconsole.log([...nums].sort((a, b) => b - a));   // [100, 10, 9]", "file": "app.js"},
  {"h": "ترتيب الكائنات"},
  {"p": "لما العناصر كائنات، بتقارن خاصية معينة: ترتيب الدروس بالعنوان، أو الطلبة بالدرجات. وللنصوص العربية، استخدم `localeCompare` بدل `>` و`<` عشان الترتيب يبقى صح."},
  {"code": "const lessons = [{ t: 'الشروط', n: 2 }, { t: 'المتغيرات', n: 1 }];\n\nconst byN = [...lessons].sort((a, b) => a.n - b.n);\nconst byTitle = [...lessons].sort((a, b) => a.t.localeCompare(b.t, 'ar'));\n\nconsole.log(byN[0].t);   // المتغيرات", "file": "app.js"},
  {"h": "من غير تعديل الأصل"},
  {"p": "`sort` بتعدّل المصفوفة نفسها. لو محتاج الأصل زي ما هو، اعمل نسخة الأول: `[...arr].sort(...)` أو `arr.slice().sort(...)`."},
  {"h": "reverse"},
  {"p": "`reverse` بتعكس الترتيب في مكانها كمان. غالبًا تحتاج الاتنين مع بعض: ترتيب تصاعدي ثم عكس."},
  {"code": "const arr = [1, 2, 3];\nconsole.log([...arr].sort((a, b) => b - a));\nconsole.log(arr);   // [1,2,3] الأصل زي ما هو", "file": "app.js"},
  {"tip": "دايمًا اكتب دالة مقارنة صريحة. حتى لو الأرقام بسيطة، `(a,b)=>a-b` بتوضّح النية وبتمنع المفاجأة الأبجدية."},
  {"warn": "`sort` على مصفوفة جاية من مصدر مشترك بتغيّرها لكل حاجة تانية بتستخدمها. خد نسخة لو مش متأكد."}
 ],
 "quiz": [
  {"q": "إيه ناتج [10, 9, 100].sort()؟", "o": ["[9, 10, 100]", "[10, 100, 9]", "[100, 10, 9]", "خطأ"], "a": 1, "why": "الترتيب الافتراضي أبجدي على النصوص."},
  {"q": "إزاي ترتب أرقام تصاعدي؟", "o": ["sort()", "sort((a,b)=>a-b)", "sort((a,b)=>b-a)", "reverse()"], "a": 1, "why": "دالة المقارنة بترجع الفرق."},
  {"q": "sort بتعدّل المصفوفة الأصلية؟", "o": ["لأ", "أيوه", "بس للأرقام", "بس لو const"], "a": 1, "why": "بتعدّل في مكانها، فخد نسخة لو محتاج الأصل."}
 ]
},
{
 "id": 27, "phase": "البيانات المتقدمة", "min": 12, "video": "",
 "title": "Spread و Rest: النقط التلاتة",
 "blocks": [
  {"p": "الرمز `...` بيعمل حاجتين مختلفين حسب مكانه: بيفرد عناصر (spread) أو بيجمعها (rest)."},
  {"h": "Spread: تفريد"},
  {"p": "في مصفوفة أو كائن، `...` بيفرد المحتوى. مفيد في النسخ والدمج وتمرير عناصر كمعاملات."},
  {"code": "const a = [1, 2];\nconst b = [3, 4];\nconsole.log([...a, ...b]);        // [1,2,3,4]\nconsole.log([0, ...a]);           // [0,1,2]", "file": "app.js"},
  {"h": "نسخة سطحية"},
  {"p": "`[...arr]` نسخة من المصفوفة، و`{ ...obj }` نسخة من الكائن. النسخة دي سطحية: العناصر البسيطة بتتنسخ، لكن الكائنات الداخلية بتفضل مشتركة."},
  {"code": "const user = { name: 'بيشوي', role: 'admin' };\nconst updated = { ...user, role: 'student' };\nconsole.log(updated);   // role اتغيرت من غير تعديل الأصل", "file": "app.js"},
  {"h": "Rest: تجميع"},
  {"p": "في تعريف دالة أو تفكيك، `...` بيجمع الباقي. في الدالة بيجمع أي عدد من المعاملات في مصفوفة، وفي التفكيك بيجمع باقي الخصائص في كائن."},
  {"code": "function total(...nums) {\n  return nums.reduce((a, b) => a + b, 0);\n}\nconsole.log(total(1, 2, 3, 4));   // 10", "file": "app.js"},
  {"code": "const { name, ...rest } = { name: 'بيشوي', age: 22, city: 'القاهرة' };\nconsole.log(name);   // بيشوي\nconsole.log(rest);   // { age: 22, city: 'القاهرة' }", "file": "app.js"},
  {"h": "نسخة عميقة"},
  {"p": "النسخة السطحية مش كافية لو الكائن جواه كائنات. في المتصفحات الحديثة: `structuredClone(obj)` بتعمل نسخة عميقة، وأسهل من أي حل يدوي."},
  {"code": "const original = { user: { name: 'أ' } };\nconst deep = structuredClone(original);\ndeep.user.name = 'ب';\nconsole.log(original.user.name);   // أ", "file": "app.js"},
  {"tip": "استخدم spread بدل `push` و`concat` لبناء مصفوفات جديدة. الكود بيبقى تعبيري ومفيش تعديل على الأصل."},
  {"warn": "`{ ...obj }` مش نسخة عميقة. لو الكائن متداخل، التعديل في النسخة بيأثر على الأصل."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله ... في مصفوفة؟", "o": ["بيجمع", "بيفرد العناصر", "بيحذف", "بيحوّل لنص"], "a": 1, "why": "في السياق ده هو spread بيفرد."},
  {"q": "إيه فايدة ...nums في تعريف دالة؟", "o": ["بيفرد", "بيجمع باقي المعاملات في مصفوفة", "بيحذف المعاملات", "بيحوّل لرقم"], "a": 1, "why": "rest بيجمع المدخلات."},
  {"q": "هل { ...obj } نسخة عميقة؟", "o": ["أيوه", "لأ، سطحية", "أيوه لو const", "بيختلف"], "a": 1, "why": "الكائنات الداخلية بتفضل مشتركة."}
 ]
},
{
 "id": 28, "phase": "البيانات المتقدمة", "min": 12, "video": "",
 "title": "Destructuring: تفكيك البيانات",
 "blocks": [
  {"p": "التفكيك (destructuring) طريقة تاخد قيم من مصفوفة أو كائن في متغيرات بأسمائها، في سطر واحد."},
  {"h": "من كائن"},
  {"p": "بتكتب أسماء المفاتيح بين `{}`. ولو عايز اسم متغير مختلف، `{ name: userName }`. ولو المفتاح مش موجود، القيمة `undefined` وبتقدر تحط افتراضي."},
  {"code": "const user = { name: 'بيشوي', age: 22 };\nconst { name, age } = user;\nconsole.log(name, age);\n\nconst { name: userName, city = 'القاهرة' } = user;\nconsole.log(userName, city);", "file": "app.js"},
  {"h": "من مصفوفة"},
  {"p": "بتكتب أسماء بين `[]` بالترتيب. `const [first, second] = arr`. وللتخطي: `const [, second] = arr`. والباقي بـ`...rest`."},
  {"code": "const langs = ['HTML', 'CSS', 'JS'];\nconst [first, , third] = langs;\nconsole.log(first, third);   // HTML JS\n\nconst [head, ...others] = langs;\nconsole.log(others);   // ['CSS','JS']", "file": "app.js"},
  {"h": "في معاملات الدالة"},
  {"p": "أشهر استخدام عملي: تفكيك الكائن في تعريف الدالة، فتبقى الأسماء واضحة من غير ترتيب معاملات."},
  {"code": "function showCard({ title, done = false }) {\n  return `${title} - ${done ? 'خلص' : 'لسه'}`;\n}\nconsole.log(showCard({ title: 'الشروط' }));", "file": "app.js"},
  {"h": "في الحلقات"},
  {"p": "مع `Object.entries` بتفكك الزوج لـ`[key, value]` في الحلقة، وده بيخلي الكود أوضح من `entry[0]` و`entry[1]`."},
  {"code": "const scores = { html: 90, css: 85 };\nfor (const [course, score] of Object.entries(scores)) {\n  console.log(`${course}: ${score}`);\n}", "file": "app.js"},
  {"h": "القيم الافتراضية"},
  {"p": "الافتراضي بيشتغل لو القيمة `undefined` بس. لو القيمة `null`، الافتراضي مش بيشتغل — وده فرق بيغلط فيه الناس."},
  {"tip": "استخدم التفكيك في أول الدالة عشان توضّح إيه اللي بتستخدمه من الكائن. الكود بيبقى أقرأ بكتير من `user.name` مكررة."},
  {"warn": "التفكيك من `undefined` بيعمل خطأ: `const { a } = undefined`. افحص القيمة أو استخدم `|| {}` الأول."}
 ],
 "quiz": [
  {"q": "إزاي تاخد خاصية name في متغير اسمه userName؟", "o": ["{ name: userName }", "{ userName: name }", "[name, userName]", "{ name = userName }"], "a": 0, "why": "الشكل `{ المفتاح: الاسم الجديد }`."},
  {"q": "إمتى بتشتغل القيمة الافتراضية في التفكيك؟", "o": ["لما القيمة null", "لما القيمة undefined", "دايمًا", "لما تكون صفر"], "a": 1, "why": "الافتراضي بيشتغل مع `undefined` بس."},
  {"q": "إيه معنى const [first, ...rest] = arr؟", "o": ["first أول عنصر وrest الباقي كمصفوفة", "first وrest نفس القيمة", "rest أول عنصر", "خطأ"], "a": 0, "why": "أول عنصر متغير، والباقي في مصفوفة."}
 ]
},
{
 "id": 29, "phase": "البيانات المتقدمة", "min": 12, "video": "",
 "title": "Map و Set",
 "blocks": [
  {"p": "`Map` و`Set` نوعين بيانات إضافيين: Map تخزين بمفتاح أي نوع، وSet مجموعة قيم بدون تكرار."},
  {"h": "Map"},
  {"p": "زي الكائن بس المفاتيح ممكن تكون أي حاجة (حتى كائن)، وبيحافظ على ترتيب الإضافة. `set` للإضافة، `get` للقراءة، `has` للفحص، و`delete` للحذف."},
  {"code": "const map = new Map();\nmap.set('html', 90);\nmap.set('css', 85);\n\nconsole.log(map.get('html'));   // 90\nconsole.log(map.has('js'));     // false\nconsole.log(map.size);          // 2\nmap.delete('css');", "file": "app.js"},
  {"h": "المرور على Map"},
  {"p": "`Map` بتشتغل مع `for...of` وبتدي `[key, value]`، و`keys()` و`values()` و`entries()` متاحة. مفيدة لما تحتاج تحافظ على ترتيب الإضافة."},
  {"code": "for (const [k, v] of map) {\n  console.log(k, v);\n}", "file": "app.js"},
  {"h": "Set"},
  {"p": "مجموعة قيم فريدة. لو ضفت قيمة موجودة، مابيتعملش حاجة. أسرع طريقة تشيل التكرار من مصفوفة: `[...new Set(arr)]`."},
  {"code": "const tags = ['html', 'css', 'html'];\nconst unique = [...new Set(tags)];\nconsole.log(unique);   // ['html','css']", "file": "app.js"},
  {"h": "الفحص السريع"},
  {"p": "`Set` مفيدة للفحص: `set.has(x)` أسرع من `arr.includes(x)` في القوايم الكبيرة، لأن البحث في Set مباشر مش مرور على كل العناصر."},
  {"code": "const allowed = new Set(['html', 'css']);\nconsole.log(allowed.has('css'));   // true", "file": "app.js"},
  {"h": "إمتى إيه"},
  {"p": "كائن عادي: بيانات ثابتة معروفة الأسماء. Map: مفاتيح متغيرة أو مش نصوص أو تحتاج تحافظ على الترتيب وعدد. Set: قايمة قيم فريدة أو فحص سريع."},
  {"tip": "لو بتعمل قايمة تحقق (بلوك/سماح) أو تشيل تكرار، Set هي الأداة. لو بتبني قاموس بيانات بمفاتيح متغيرة، Map."},
  {"warn": "`JSON.stringify` على Map أو Set بترجع `{}` — مش بيتحولوا لJSON. حوّلهم لمصفوفة الأول لو محتاج تخزنهم."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين Map والكائن العادي؟", "o": ["مفيش فرق", "Map مفاتيحها أي نوع وبتضمن الترتيب", "Map أبطأ دايmًا", "الكائن بياخد أرقام بس"], "a": 1, "why": "Map بتقبل أي مفتاح وبتضمن ترتيب الإضافة."},
  {"q": "إزاي تشيل التكرار من مصفوفة؟", "o": ["[...new Set(arr)]", "arr.unique()", "Set(arr)", "arr.filter()"], "a": 0, "why": "Set بتحتفظ بالقيم الفريدة، والـspread بيرجعها مصفوفة."},
  {"q": "إيه ناتج JSON.stringify(new Set([1,2]))؟", "o": ["[1,2]", "{}", "Set", "خطأ"], "a": 1, "why": "Set مش بيتحول لJSON، بيرجع كائن فاضي."}
 ]
},
{
 "id": 30, "phase": "البيانات المتقدمة", "min": 13, "video": "",
 "title": "المصفوفات المتداخلة: بناء بيانات حقيقية",
 "blocks": [
  {"p": "البيانات الحقيقية بتتداخل: مصفوفة وحدات، كل وحدة فيها دروس، كل درس فيه أسئلة. التعامل مع الشكل ده مهارة أساسية."},
  {"h": "الشكل"},
  {"p": "مصفوفة جواها كائنات، وكل كائن فيه مصفوفة تانية. عشان توصل لحاجة، بتتبع المسار: `data[0].lessons[1].title`."},
  {"code": "const units = [\n  {\n    name: 'الأساسيات',\n    lessons: [\n      { title: 'المتغيرات', done: true },\n      { title: 'الشروط', done: false }\n    ]\n  }\n];\n\nconsole.log(units[0].lessons[1].title);   // الشروط", "file": "app.js"},
  {"h": "المرور المتداخل"},
  {"p": "لما تحتاج كل الدروس في كل الوحدات، بتلف على الوحدات وكل واحدة بترجع دروسها، وتدمج النتيجة. `flatMap` بتعمل ده في خطوة."},
  {"code": "const allLessons = units.flatMap((u) => u.lessons);\nconsole.log(allLessons.length);            // 2\nconsole.log(allLessons.filter((l) => l.done).length);   // 1", "file": "app.js"},
  {"h": "flat"},
  {"p": "`flat()` بتفرد مصفوفة متداخلة مستوى واحد، و`flat(2)` مستويين، و`flat(Infinity)` كل المستويات. لو المصدر مش متساوي التداخل، `flat(Infinity)` أنضف."},
  {"code": "console.log([1, [2, [3]]].flat());          // [1,2,[3]]\nconsole.log([1, [2, [3]]].flat(Infinity));  // [1,2,3]", "file": "app.js"},
  {"h": "البحث في بيانات متداخلة"},
  {"p": "لو محتاج تلاقي عنصر جوه وحدات، الأوضح إنك تفرد الأول بعدين تبحث، بدل حلقات متداخلة. الكود بيبقى أقصر وأسهل في التصحيح."},
  {"code": "const target = allLessons.find((l) => l.title === 'الشروط');\nconsole.log(target);", "file": "app.js"},
  {"h": "التعديل من غير كسر الأصل"},
  {"p": "لو محتاج تعدّل درس واحد في بيانات متداخلة، الأسهل والأأمن إنك تبني نسخة جديدة بـ`map` على كل مستوى، بدل ما تعدّل في مكانك."},
  {"code": "const updated = units.map((u) => ({\n  ...u,\n  lessons: u.lessons.map((l) =>\n    l.title === 'الشروط' ? { ...l, done: true } : l\n  )\n}));", "file": "app.js"},
  {"tip": "قبل ما تكتب كود على بيانات متداخلة، اطبع شكلها في الكونسول واكتب المسار على ورقة. دقيقة تفكير بتوفر عشر دقايق تصحيح."},
  {"warn": "مسار طويل زي `a[0].b[1].c` بيكسر لو أي جزء `undefined`. افحص بـ`?.` (optional chaining) في البيانات اللي جاية من الخارج."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله flatMap؟", "o": ["بترتب", "بتحوّل وتفرد مستوى في خطوة", "بتشيل التكرار", "بتجمع"], "a": 1, "why": "تحويل ثم فرد، بدل map ثم flat."},
  {"q": "إيه flat(Infinity)؟", "o": ["بترجع مصفوفة فاضية", "بتفرد كل المستويات", "بتعمل خطأ", "بتحول لأرقام"], "a": 1, "why": "تفرد كل التداخل مهما كان عمقه."},
  {"q": "إيه فايدة ?. مع بيانات متداخلة؟", "o": ["بتسرّع", "بتمنع الخطأ لو جزء من المسار undefined", "بتعدل القيمة", "بتطبع"], "a": 1, "why": "optional chaining بيرجع undefined بدل ما يعمل خطأ."}
 ]
}
]

EX = {
 25: {
  'brief': 'استخدم قالب نص لطباعة «أهلاً بيشوي، عندك 3 دروس» في #out من متغيرين name وcount.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const name = \'بيشوي\';\n    const count = 3;\n    document.getElementById(\'out\').textContent = `أهلاً ${name}، عندك ${count} دروس`;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قالب نص فيه ${}', 'js': "return /`[^`]*\\$\\{/.test(code);"},
    {'t': 'النص الناتج صح', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('بيشوي')>-1&&o.textContent.indexOf('3')>-1;"},
  ]},
 26: {
  'brief': 'عندك [10, 9, 100]: رتّبها تصاعدي بدالة مقارنة واطبع النتيجة في #out مفصولة بفاصلة، من غير ما تغيّر الأصل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const nums = [10, 9, 100];\n    const sorted = [...nums].sort((a, b) => a - b);\n    document.getElementById(\'out\').textContent = sorted.join(\',\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة مقارنة', 'js': "return /sort\\(\\s*\\(\\s*a\\s*,\\s*b\\s*\\)\\s*=>/.test(code);"},
    {'t': 'النتيجة 9,10,100', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='9,10,100';"},
  ]},
 27: {
  'brief': 'عندك كائن user فيه name وrole: اعمل نسخة جديدة بـspread غيّر فيها role لـ«student» واطبع النسخة والأصل في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const user = { name: \'بيشوي\', role: \'admin\' };\n    const updated = { ...user, role: \'student\' };\n    document.getElementById(\'out\').textContent = updated.role + \' / \' + user.role;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه spread للكائن', 'js': "return /\\.\\.\\.\\s*user/.test(code);"},
    {'t': 'النسخة student والأصل admin', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('student')>-1&&t.indexOf('admin')>-1;"},
  ]},
 28: {
  'brief': 'فكّك الكائن {name:"بيشوي", age:22} في متغيرين، وفكّك المصفوفة ["HTML","CSS"] في أول عنصر والباقي، واطبع الكل في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const { name, age } = { name: \'بيشوي\', age: 22 };\n    const [first, ...rest] = [\'HTML\', \'CSS\'];\n    document.getElementById(\'out\').textContent = name + \' \' + age + \' \' + first + \' \' + rest.join(\',\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه تفكيك كائن', 'js': "return /const\\s*\\{[^}]*name[^}]*\\}\\s*=/.test(code);"},
    {'t': 'فيه تفكيك مصفوفة مع rest', 'js': "return /const\\s*\\[[^\\]]*\\[?\\s*\\.\\.\\./.test(code)||/\\.\\.\\.rest/.test(code);"},
    {'t': 'الناتج فيه الاسم والعنصر الأول', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('بيشوي')>-1&&t.indexOf('HTML')>-1;"},
  ]},
 29: {
  'brief': 'اعمل Set من ["html","css","html"] واطبع عدد القيم الفريدة، واعمل Map وحط فيها "html" => 90 واطبع القيمة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const unique = new Set([\'html\', \'css\', \'html\']);\n    const map = new Map();\n    map.set(\'html\', 90);\n    document.getElementById(\'out\').textContent = unique.size + \' - \' + map.get(\'html\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه new Set وnew Map', 'js': "return /new\\s+Set/.test(code)&&/new\\s+Map/.test(code);"},
    {'t': 'العدد 2 والقيمة 90', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('2')>-1&&t.indexOf('90')>-1;"},
  ]},
 30: {
  'brief': 'عندك وحدات فيها دروس متداخلة: استخدم flatMap لجمع كل الدروس، واطبع عدد الدروس اللي خلصت في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const units = [\n      { name: \'أ\', lessons: [{ title: \'س١\', done: true }, { title: \'س٢\', done: false }] },\n      { name: \'ب\', lessons: [{ title: \'س٣\', done: true }] }\n    ];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const units = [\n      { name: \'أ\', lessons: [{ title: \'س١\', done: true }, { title: \'س٢\', done: false }] },\n      { name: \'ب\', lessons: [{ title: \'س٣\', done: true }] }\n    ];\n    const all = units.flatMap((u) => u.lessons);\n    const doneCount = all.filter((l) => l.done).length;\n    document.getElementById(\'out\').textContent = doneCount + \' من \' + all.length;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'استخدمت flatMap', 'js': "return /flatMap/.test(code);"},
    {'t': 'النتيجة 2 من 3', 'js': "var o=doc.getElementById('out');var t=o?o.textContent:'';return t.indexOf('2')>-1&&t.indexOf('3')>-1;"},
  ]}
}
