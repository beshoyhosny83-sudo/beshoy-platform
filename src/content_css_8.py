# -*- coding: utf-8 -*-
# كورس CSS — الدروس 34 إلى 40 (Grid)

LESSONS = [
{
 "id": 34, "phase": "Grid", "min": 13, "video": "",
 "title": "Grid: أول شبكة حقيقية",
 "blocks": [
  {"p": "Grid بيقسّم الحاوية لشبكة صفوف وأعمدة، وبيتحكم في الاتنين مع بعض. لو Flexbox بيفكر في سطر، Grid بيفكر في لوحة كاملة."},
  {"h": "التفعيل"},
  {"p": "`display: grid` على الحاوية، وبعدها `grid-template-columns` لتحديد الأعمدة. أي عدد من الأعمدة، وبأي عرض. العناصر بتتملأ الشبكة من أول خانة، صف ورا صف."},
  {"code": "<div class=\"grid\">\n  <div>١</div><div>٢</div><div>٣</div>\n  <div>٤</div><div>٥</div><div>٦</div>\n</div>", "file": "index.html"},
  {"code": ".grid {\n  display: grid;\n  grid-template-columns: 200px 200px 200px;\n  gap: 12px;\n}", "file": "style.css"},
  {"h": "الوحدات"},
  {"p": "أهم وحدة في Grid هي `fr` (جزء من المساحة المتاحة). `1fr 2fr` معناه العمود الأول ياخد ثلث المساحة والتاني التلتين. و`fr` بتتعامل مع المساحة المتبقية بعد الثوابت والمسافات، فمش محتاج تحسب."},
  {"code": ".grid-2 {\n  display: grid;\n  grid-template-columns: 1fr 2fr;\n  gap: 16px;\n}", "file": "style.css"},
  {"h": "repeat"},
  {"p": "لو عايز ٤ أعمدة متساوية، `repeat(4, 1fr)` أسهل من كتابة `1fr` أربع مرات. ولو عايز عدد يتغير حسب العرض، فيه `auto-fit` و`minmax` وهنشوفهم في درس المشروع."},
  {"code": ".grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }", "file": "style.css"},
  {"h": "Grid ولا Flex؟"},
  {"p": "لو عندك صف واحد أو عمود واحد: Flex أبسط. لو عندك صفوف وأعمدة مع بعض (معرض صور، تخطيط صفحة، كروت في شبكة): Grid أنسب وأقل كود. والاتنين بيتستخدموا مع بعض: Grid للتخطيط الكبير وFlex جوه كل خانة."},
  {"tip": "ابدأ بـ`grid-template-columns: repeat(auto-fit, minmax(240px, 1fr))` لأي شبكة كروت. ده أسرع سطر بيعمل شبكة متجاوبة من غير media queries."},
  {"warn": "Grid بيشتغل على الأبناء المباشرين بس. لو عنصر محتاج يمتد على عمودين، لازم يكون ابن مباشر للحاوية أو تستخدم `display: contents` (بحذر)."}
 ],
 "quiz": [
  {"q": "إيه معنى fr؟", "o": ["بكسل", "جزء من المساحة المتاحة", "نسبة من الشاشة", "نسبة من الخط"], "a": 1, "why": "`fr` بتقسّم المساحة المتبقية بعد الثوابت والمسافات."},
  {"q": "إزاي تعمل ٣ أعمدة متساوية؟", "o": ["repeat(3, 1fr)", "3fr", "auto 3", "flex: 3"], "a": 0, "why": "`repeat(3, 1fr)` أسهل وأوضح طريقة."},
  {"q": "امتى تختار Grid على Flex؟", "o": ["لصف واحد", "لشبكة صفوف وأعمدة", "للنصوص", "للصور بس"], "a": 1, "why": "Grid للشبكات في بعدين، Flex للبعد الواحد."}
 ]
},
{
 "id": 35, "phase": "Grid", "min": 12, "video": "",
 "title": "grid-template-columns: repeat و minmax",
 "blocks": [
  {"p": "`grid-template-columns` هي أهم خاصية في Grid. فيها بتحدد شكل الأعمدة، ومنها بتيجي معظم مرونة الشبكات."},
  {"h": "repeat"},
  {"p": "`repeat(عدد, عرض)` بتكرر تعريف العمود. `repeat(3, 1fr)` = تلات أعمدة متساوية. وتقدر تخلط: `repeat(3, 1fr) 200px` = تلاتة متساويين وعمود ثابت ٢٠٠ بكسل."},
  {"code": ".layout {\n  display: grid;\n  grid-template-columns: 240px 1fr; /* قايمة جانبية + محتوى */\n  gap: 20px;\n}", "file": "style.css"},
  {"h": "minmax"},
  {"p": "`minmax(أصغر, أكبر)` بتحدد حد أدنى وحد أقصى للعمود. `minmax(200px, 1fr)` معناه: مينفعش يبقى أقل من ٢٠٠ بكسل، ولو فيه مساحة ياخد أكتر."},
  {"h": "auto-fit و auto-fill"},
  {"p": "مع `repeat(auto-fit, minmax(220px, 1fr))`: المتصفح بيحسب كام عمود يدخل في المساحة، وكل عمود مابين ٢٢٠ بكسل وباقي المساحة. النتيجة شبكة متجاوبة من غير media query. الفرق بين `auto-fit` و`auto-fill`: `auto-fit` بيضغط الأعمدة الفاضية (الكروت بتتمدد)، و`auto-fill` بيسيبها فاضية (الكروت بتحافظ على عرضها)."},
  {"code": ".cards {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));\n  gap: 16px;\n}", "file": "style.css"},
  {"h": "الحد الأقصى للعرض"},
  {"p": "لو عايز الكروت ماتكبرش أكتر من ٣٦٠ بكسل على الشاشات الكبيرة، استخدم `minmax(220px, 360px)` مع `justify-content: center` على الحاوية، أو خلي الحاوية نفسها `max-width` معقول."},
  {"code": ".cards {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(220px, 360px));\n  justify-content: center;\n  gap: 16px;\n}", "file": "style.css"},
  {"tip": "قاعدة عملية: كل شبكة كروت تبدأ بـauto-fit + minmax، ولو الأعمدة طلعت كتير على الشاشة الكبيرة، زوّد الحد الأدنى."},
  {"warn": "`auto-fit` مع عنصر واحد بس بيخلي الكارت ياخد العرض كله، لأنه بيتمدد. لو مش عايز ده، استخدم `auto-fill` أو حدد `max-width` للكارت."}
 ],
 "quiz": [
  {"q": "minmax(200px, 1fr) معناه إيه؟", "o": ["عرض ثابت ٢٠٠", "مش أقل من ٢٠٠ ويمتد لو فيه مساحة", "أكبر من ٢٠٠ بس", "٢٠٠ في كل صف"], "a": 1, "why": "حد أدنى ٢٠٠، وحد أقصى المساحة المتاحة."},
  {"q": "إيه الفرق بين auto-fit و auto-fill؟", "o": ["مفيش فرق", "auto-fit بيضغط الأعمدة الفاضية فتتمدد العناصر، وauto-fill بيسيبها", "auto-fill أسرع", "auto-fit للصور بس"], "a": 1, "why": "`auto-fit` بيلغي الأعمدة الفاضية، `auto-fill` بيحتفظ بيها."},
  {"q": "عايز شبكة كروت متجاوبة من غير media query؟", "o": ["repeat(auto-fit, minmax(220px, 1fr))", "repeat(4, 1fr)", "grid-auto-rows", "flex: 1"], "a": 0, "why": "دي الوصفة القياسية للشبكات المتجاوبة."}
 ]
},
{
 "id": 36, "phase": "Grid", "min": 11, "video": "",
 "title": "الصفوف في Grid: grid-auto-rows والتلقائي",
 "blocks": [
  {"p": "في الغالب بتحدد الأعمدة وبس، والصفوف بتتولد تلقائيًا حسب عدد العناصر. لكن ساعات محتاج تتحكم في ارتفاع الصفوف."},
  {"h": "الصفوف التلقائية"},
  {"p": "`grid-auto-rows` بتحدد ارتفاع الصفوف اللي المتصفح بيولّدها لوحده. `grid-auto-rows: 120px` معناها كل صف ارتفاعه ١٢٠ بكسل. و`minmax(120px, auto)` معناها ١٢٠ على الأقل ويزيد لو المحتوى أكبر."},
  {"code": ".gallery {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));\n  grid-auto-rows: minmax(120px, auto);\n  gap: 12px;\n}", "file": "style.css"},
  {"h": "الصفوف المحددة"},
  {"p": "`grid-template-rows` بتحدد صفوف معروفة بالاسم أو بالعدد. لو الشبكة ليها هيدر ومحتوى وفوتر، تحدد ٣ صفوف وخلاص."},
  {"code": ".page {\n  display: grid;\n  grid-template-rows: auto 1fr auto;\n  min-height: 100vh;\n}", "file": "style.css"},
  {"h": "الفرق بين auto و 1fr في الصفوف"},
  {"p": "`auto` معناها خد حجم المحتوى. `1fr` معناها خد المساحة المتاحة. الفرق ده هو اللي بيخلي الفوتر يلزق في آخر الشاشة حتى لو المحتوى قليل: الهيدر `auto`، المحتوى `1fr`، الفوتر `auto`."},
  {"h": "التدفق التلقائي"},
  {"p": "`grid-auto-flow` بتحدد العناصر تتملأ إزاي: `row` (الافتراضي، صف ورا صف) أو `column` (عمود ورا عمود) أو `dense` اللي بيحاول يملأ الفراغات بعناصر أصغر. `dense` مفيدة في معارض الصور بس ممكن تخربط ترتيب القراءة."},
  {"code": ".masonry { grid-auto-flow: row dense; }", "file": "style.css"},
  {"tip": "لو محتاج كل الكروت نفس الارتفاع، حدد `grid-auto-rows: 1fr` أو خلي الكارت `display: flex; flex-direction: column` مع `height: 100%`."},
  {"warn": "`grid-template-rows` بأرقام ثابتة مع محتوى متغير بيسبب قطع المحتوى. استخدم `auto` أو `minmax` بدل رقم ثابت."}
 ],
 "quiz": [
  {"q": "إزاي تتحكم في ارتفاع الصفوف المولّدة تلقائيًا؟", "o": ["grid-template-columns", "grid-auto-rows", "row-gap", "align-items"], "a": 1, "why": "`grid-auto-rows` للصفوف التلقائية."},
  {"q": "عايز الفوتر يلزق في آخر الشاشة دايمًا؟", "o": ["position: fixed", "grid-template-rows: auto 1fr auto مع min-height: 100vh", "margin-top: auto", "float: bottom"], "a": 1, "why": "الصف الأوسط `1fr` بياكل المساحة الفاضية."},
  {"q": "grid-auto-flow: dense بيعمل إيه؟", "o": ["بيسرّع الصفحة", "بيحاول يملأ الفراغات بعناصر أصغر", "بيلغي المسافات", "بيرتب أبجديًا"], "a": 1, "why": "بيملأ الفراغات، وممكن يخرّب ترتيب القراءة."}
 ]
},
{
 "id": 37, "phase": "Grid", "min": 11, "video": "",
 "title": "المحاذاة في Grid: place-items و gap",
 "blocks": [
  {"p": "في Grid عندك محاذاة على مستويين: العناصر جوه خاناتها، والشبكة كلها جوه الحاوية. الخواص بتتشابه مع Flex بس الأسماء بتختلف شوية."},
  {"h": "محاذاة العناصر جوه الخانة"},
  {"p": "`justify-items` أفقية، `align-items` رأسية، و`place-items` الاتنين مع بعض (`place-items: center` = توسيط كامل). الافتراضي `stretch`: العنصر بيملأ الخانة."},
  {"code": ".grid {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n  place-items: center;\n  gap: 12px;\n}", "file": "style.css"},
  {"h": "محاذاة الشبكة جوه الحاوية"},
  {"p": "`justify-content` و`align-content` بيحركوا الشبكة كلها لما تكون أصغر من الحاوية. مثال: شبكة أعمدة ثابتة `200px 200px` في حاوية أعرض — `justify-content: center` بتوسّط الشبكة."},
  {"code": ".fixed-grid {\n  display: grid;\n  grid-template-columns: 200px 200px;\n  justify-content: center;\n  gap: 16px;\n}", "file": "style.css"},
  {"h": "عنصر واحد بس"},
  {"p": "تقدر تحاذي عنصر واحد بـ`justify-self` و`align-self`. مفيد لما كل العناصر متوسطة وعنصر واحد عايز يمتد على العرض كله."},
  {"code": ".full { justify-self: stretch; }", "file": "style.css"},
  {"h": "gap"},
  {"p": "`gap` في Grid بتحدد المسافة بين الصفوف والأعمدة مع بعض. `row-gap` و`column-gap` للتحكم المنفصل. المسافات مش بتتحسب على الأطراف، فالتخطيط بيفضل نظيف."},
  {"code": ".grid { display: grid; gap: 12px 20px; }", "file": "style.css"},
  {"tip": "`place-items: center` على حاوية Grid هي أسرع طريقة توسّط أي حاجة في نص الشاشة، حاجة واحدة أو كتير."},
  {"warn": "لو العنصر مش متوسّط رغم `place-items: center`، شوف هل عنده `width: 100%` — العنصر اللي واخد العرض كله مش هيتوسّط."}
 ],
 "quiz": [
  {"q": "place-items: center بتعمل إيه؟", "o": ["بتوسّط العناصر أفقيًا بس", "بتوسّط العناصر أفقيًا ورأسيًا جوه خاناتها", "بتوسّط الحاوية", "بتلغي المسافات"], "a": 1, "why": "اختصار لـ`align-items` و`justify-items` مع بعض."},
  {"q": "إزاي توسّط الشبكة كلها جوه حاوية أعرض منها؟", "o": ["place-items", "justify-content: center", "align-self", "margin: auto على كل عنصر"], "a": 1, "why": "`justify-content` بتحرك الشبكة كلها."},
  {"q": "gap في Grid بتحط مسافة على الأطراف؟", "o": ["أيوه", "لأ، بس بين الصفوف والأعمدة", "على اليمين بس", "حسب الاتجاه"], "a": 1, "why": "المسافات داخلية بين الخانات بس."}
 ]
},
{
 "id": 38, "phase": "Grid", "min": 13, "video": "",
 "title": "grid-template-areas: ارسم التخطيط بالاسم",
 "blocks": [
  {"p": "أحلى حاجة في Grid: تكتب التخطيط كأنك بترسمه. بتدي كل منطقة اسم، وبعدين ترسم الشبكة بالاسم ده في `grid-template-areas`."},
  {"h": "المثال الكلاسيكي"},
  {"p": "صفحة فيها هيدر، قايمة جانبية، محتوى، وفوتر. بدل ما تحسب أرقام الأعمدة والصفوف، بترسمها:"},
  {"code": ".page {\n  display: grid;\n  grid-template-columns: 220px 1fr;\n  grid-template-areas:\n    \"header header\"\n    \"side   main\"\n    \"footer footer\";\n  gap: 16px;\n}\n.header { grid-area: header; }\n.side   { grid-area: side; }\n.main   { grid-area: main; }\n.footer { grid-area: footer; }", "file": "style.css"},
  {"code": "<div class=\"page\">\n  <header class=\"header\">هيدر</header>\n  <aside class=\"side\">قايمة</aside>\n  <main class=\"main\">محتوى</main>\n  <footer class=\"footer\">فوتر</footer>\n</div>", "file": "index.html"},
  {"h": "قواعد الرسم"},
  {"p": "كل سطر في `grid-template-areas` = صف. كل كلمة = خانة. تكرار نفس الاسم في خانات جنب بعض أو فوق بعض بيدمجهم في منطقة واحدة. النقطة `.` معناها خانة فاضية. لازم كل الصفوف يكون فيها نفس عدد الخانات، وإلا التعريف بيبقى غلط."},
  {"code": ".grid {\n  grid-template-areas:\n    \"a a .\"\n    \"b c c\";\n}", "file": "style.css"},
  {"h": "التغيير على الموبايل"},
  {"p": "أهم فايدة: على الموبايل تعيد رسم التخطيط بسطر واحد، من غير ما تغيّر HTML ولا ترتيب العناصر. الهيدر فوق، والقايمة تحت المحتوى، والفوتر في الآخر."},
  {"code": "@media (max-width: 760px) {\n  .page {\n    grid-template-columns: 1fr;\n    grid-template-areas:\n      \"header\"\n      \"main\"\n      \"side\"\n      \"footer\";\n  }\n}", "file": "style.css"},
  {"h": "ليه أحسن من order"},
  {"p": "`grid-template-areas` بيحافظ على هيكل واضح ومقروء، وبيخلي الترتيب البصري والمنطقي متطابقين على الشاشات الكبيرة، والتغيير محدود ومفهوم. وكمان بيمنع الأخطاء اللي بتحصل لما تحاول تحسب الأرقام."},
  {"tip": "في أي تخطيط صفحة كامل، استخدم grid-template-areas. هتوفر وقت كبير في المراجعة والتعديل."},
  {"warn": "أسماء المناطق لازم تكون من غير مسافات أو شرطات. استخدم حروف صغيرة وكلمة واحدة: `main`, `sidebar`, `hero`."}
 ],
 "quiz": [
  {"q": "إيه معنى النقطة . في grid-template-areas؟", "o": ["خانة فاضية", "اسم منطقة", "مسافة", "نهاية الصف"], "a": 0, "why": "النقطة بتعني خانة من غير عنصر."},
  {"q": "إزاي تعمل منطقة تمتد على عمودين؟", "o": ["تكرر اسمها في خانتين", "تحط لها width: 200%", "grid-column: span 2 بس", "مش ممكن"], "a": 0, "why": "تكرار الاسم في خانات متجاورة بيدمجهم."},
  {"q": "إيه أهم فايدة لـgrid-template-areas؟", "o": ["أسرع في التحميل", "تغيير التخطيط على الموبايل من غير تغيير HTML", "بتشتغل في كل المتصفحات القديمة", "بتلغي الحاجة للمسافات"], "a": 1, "why": "بتعيد رسم التخطيط بالاسم بسطر واحد."}
 ]
},
{
 "id": 39, "phase": "Grid", "min": 12, "video": "",
 "title": "امتداد العناصر: grid-column و grid-row",
 "blocks": [
  {"p": "ساعات عنصر واحد محتاج ياخد خانتين أو أكتر، زي كارت مميز في نص الشبكة أو صورة كبيرة في معرض."},
  {"h": "الأرقام والخطوط"},
  {"p": "شبكة ٣ أعمدة ليها ٤ خطوط: خط ١ قبل العمود الأول، وخط ٤ بعد العمود التالت. `grid-column: 1 / 3` معناها من الخط ١ للخط ٣، يعني أول عمودين. و`grid-column: span 2` معناها خد عمودين من مكانك."},
  {"code": ".featured {\n  grid-column: 1 / 3;\n  grid-row: span 2;\n}", "file": "style.css"},
  {"h": "span أسهل"},
  {"p": "لو مش مهتم بالأرقام الدقيقة، `span` أسهل وأقل عرضة للخطأ: `grid-column: span 2` بياخد عمودين. وده بيتأقلم مع أي عدد أعمدة في الشبكة."},
  {"code": ".wide { grid-column: span 2; }\n.tall { grid-row: span 2; }", "file": "style.css"},
  {"h": "الأرقام السالبة"},
  {"p": "تقدر تعد من الآخر بـ`-1`. `grid-column: 1 / -1` معناها من أول خط لآخر خط، يعني العرض الكامل مهما كان عدد الأعمدة. مفيد جدًا لعنصر عايز يمتد على الشبكة كلها."},
  {"code": ".full { grid-column: 1 / -1; }", "file": "style.css"},
  {"h": "على الموبايل"},
  {"p": "لو الشبكة بقت عمود واحد، `span 2` مش هينفع. استخدم media query تصلّح الامتداد، أو استخدم `1 / -1` اللي بيشتغل في الحالتين."},
  {"code": "@media (max-width: 640px) {\n  .featured { grid-column: 1 / -1; grid-row: auto; }\n}", "file": "style.css"},
  {"tip": "في معرض صور، استخدم `span 2` لعنصرين أو تلاتة بس عشان تبان مميزة. لو كلهم مميزين، مفيش حاجة مميزة."},
  {"warn": "الامتدادات الكبيرة على شبكة صغيرة بتعمل فراغات غريبة. اختبر الشبكة بأقل عدد أعمدة ممكن."}
 ],
 "quiz": [
  {"q": "grid-column: 1 / -1 معناه إيه؟", "o": ["العمود الأول بس", "من أول خط لآخر خط، العرض الكامل", "عمود واحد", "خطأ في الكتابة"], "a": 1, "why": "`-1` آخر خط في الشبكة، فبياخد العرض كله."},
  {"q": "span 2 بتعمل إيه؟", "o": ["تاخد خانتين من مكانك", "تضاعف العرض مرتين من الشاشة", "تنقل العنصر لخانة ٢", "تلغي المسافة"], "a": 0, "why": "بتمتد خانتين من موضعها الحالي."},
  {"q": "ليه 1 / -1 أأمن من 1 / 3؟", "o": ["أسرع", "بيشتغل مهما كان عدد الأعمدة", "بيشتغل في المتصفحات القديمة", "بيغير الألوان"], "a": 1, "why": "مش مربوط بعدد أعمدة ثابت."}
 ]
},
{
 "id": 40, "phase": "Grid", "min": 15, "video": "",
 "title": "مشروع Grid: معرض صور وتخطيط صفحة",
 "blocks": [
  {"p": "الدرس ده بيجمع Grid في حالتين بتقابلهم كتير: معرض صور بيتظبط لوحده، وتخطيط صفحة كامل بالمناطق."},
  {"h": "المعرض"},
  {"p": "شبكة بـ`auto-fit` و`minmax`، و`grid-auto-rows` بارتفاع أدنى، وعنصرين مميزين بـ`span`."},
  {"code": "<div class=\"gallery\">\n  <img src=\"1.jpg\" alt=\"صورة ١\" class=\"big\">\n  <img src=\"2.jpg\" alt=\"صورة ٢\">\n  <img src=\"3.jpg\" alt=\"صورة ٣\">\n  <img src=\"4.jpg\" alt=\"صورة ٤\">\n</div>", "file": "index.html"},
  {"code": ".gallery {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));\n  grid-auto-rows: 160px;\n  gap: 12px;\n}\n.gallery img {\n  width: 100%;\n  height: 100%;\n  object-fit: cover;\n  border-radius: 12px;\n}\n.gallery .big { grid-column: span 2; grid-row: span 2; }", "file": "style.css"},
  {"p": "`object-fit: cover` مهمة جدًا: بتخلي الصورة تملأ الخانة من غير ما تتشوه، وبتقطع الزايد. من غيرها الصورة هتتمط."},
  {"h": "تخطيط الصفحة"},
  {"p": "نفس التخطيط اللي شرحناه في درس المناطق، بس مع `max-width` للحاوية و`min-height` عشان الفوتر يلزق في الآخر."},
  {"code": ".page {\n  display: grid;\n  grid-template-columns: 240px 1fr;\n  grid-template-areas:\n    \"header header\"\n    \"side main\"\n    \"footer footer\";\n  gap: 20px;\n  max-width: 1100px;\n  margin: 0 auto;\n  min-height: 100vh;\n  grid-template-rows: auto 1fr auto;\n}", "file": "style.css"},
  {"h": "الموبايل"},
  {"p": "على الشاشة الصغيرة: عمود واحد، والمناطق بترتيب منطقي، والصور المميزة تاخد العرض كله."},
  {"code": "@media (max-width: 760px) {\n  .page {\n    grid-template-columns: 1fr;\n    grid-template-areas:\n      \"header\"\n      \"main\"\n      \"side\"\n      \"footer\";\n  }\n  .gallery .big { grid-column: 1 / -1; grid-row: auto; }\n}", "file": "style.css"},
  {"h": "المراجعة"},
  {"p": "اختبر الصفحة على ٣٦٠ بكسل و٧٦٨ و١٤٤٠. لو مفيش سكرول أفقي والصور مش متشوهة والنص مقروء، التخطيط سليم. ولو فيه سكرول، غالبًا صورة أو جدول أعرض من الشاشة."},
  {"tip": "خد صورة سكرين شوت للصفحة على الموبايل قبل ما تخلص. العين بتلقط اللي الكود مابيقولهوش."},
  {"warn": "الصور من غير `height` على الخانة بتعمل صفوف بارتفاعات مختلفة. حدد `grid-auto-rows` أو `aspect-ratio` للصور."}
 ],
 "quiz": [
  {"q": "إيه فايدة object-fit: cover؟", "o": ["بتكبر الصورة", "بتملأ الخانة من غير تشويه مع قطع الزايد", "بتضغط الصورة", "بتغير ألوانها"], "a": 1, "why": "بتحافظ على النسبة وتغطي المساحة."},
  {"q": "إزاي تخلي صورة تاخد خانتين أفقي ورأسي؟", "o": ["grid-column: span 2; grid-row: span 2", "width: 200%", "position: absolute", "flex: 2"], "a": 0, "why": "الامتداد في الاتجاهين بـspan."},
  {"q": "إزاي تختبر إن التخطيط سليم على الموبايل؟", "o": ["تصغر الخط", "تشوف بعرض ٣٦٠ وتتأكد مفيش سكرول أفقي", "تستخدم zoom 50%", "تطبع الصفحة"], "a": 1, "why": "الاختبار الحقيقي هو عرض الجهاز الفعلي."}
 ]
}
]

EX = {
 34: {
  'brief': 'اعمل شبكة .grid بـ٣ أعمدة متساوية باستخدام repeat(3, 1fr) وgap: 12px، وخلي .cell حشو 16px وخلفية #1B1B22.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="grid">\n    <div class="cell">١</div><div class="cell">٢</div><div class="cell">٣</div>\n    <div class="cell">٤</div><div class="cell">٥</div><div class="cell">٦</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .grid {\n      display: grid;\n      grid-template-columns: repeat(3, 1fr);\n      gap: 12px;\n    }\n    .cell { padding: 16px; background: #1B1B22; color: #F5F5F5; }\n  </style>\n</head>\n<body>\n  <div class="grid">\n    <div class="cell">١</div><div class="cell">٢</div><div class="cell">٣</div>\n    <div class="cell">٤</div><div class="cell">٥</div><div class="cell">٦</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.grid بقت grid', 'js': "return c.get('.grid','display')==='grid';"},
    {'t': '٣ أعمدة متساوية', 'js': "return (c.get('.grid','grid-template-columns')||'').replace(/\\s+/g,' ')==='repeat(3, 1fr)';"},
    {'t': 'المسافة 12px', 'js': "return c.get('.grid','gap')==='12px';"},
  ]},
 35: {
  'brief': 'اعمل شبكة .cards متجاوبة: repeat(auto-fit, minmax(220px, 1fr)) مع gap: 16px، وخلي .card حشو 18px وزوايا 14px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="cards">\n    <div class="card">أ</div><div class="card">ب</div><div class="card">ج</div><div class="card">د</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .cards {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));\n      gap: 16px;\n    }\n    .card { padding: 18px; border-radius: 14px; background: #14141A; }\n  </style>\n</head>\n<body>\n  <div class="cards">\n    <div class="card">أ</div><div class="card">ب</div><div class="card">ج</div><div class="card">د</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'الشبكة متجاوبة بـauto-fit', 'js': "return /auto-fit/.test(c.get('.cards','grid-template-columns')||'');"},
    {'t': 'الحد الأدنى 220px', 'js': "return /minmax\\(\\s*220px/.test(c.get('.cards','grid-template-columns')||'');"},
    {'t': 'المسافة 16px', 'js': "return c.get('.cards','gap')==='16px';"},
  ]},
 36: {
  'brief': 'اعمل صفحة .page بـ٣ صفوف: auto 1fr auto، وmin-height: 100vh، وخلي .content ياخد الصف الأوسط.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="page">\n    <header class="top">هيدر</header>\n    <main class="content">محتوى</main>\n    <footer class="bottom">فوتر</footer>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .page {\n      display: grid;\n      grid-template-rows: auto 1fr auto;\n      min-height: 100vh;\n    }\n    .content { padding: 20px; background: #101014; }\n  </style>\n</head>\n<body>\n  <div class="page">\n    <header class="top">هيدر</header>\n    <main class="content">محتوى</main>\n    <footer class="bottom">فوتر</footer>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.page بقت grid', 'js': "return c.get('.page','display')==='grid';"},
    {'t': 'الصفوف auto 1fr auto', 'js': "return (c.get('.page','grid-template-rows')||'').replace(/\\s+/g,' ')==='auto 1fr auto';"},
    {'t': 'الارتفاع الأدنى 100vh', 'js': "return c.get('.page','min-height')==='100vh';"},
  ]},
 37: {
  'brief': 'اعمل شبكة .grid بـ٣ أعمدة وplace-items: center وgap: 10px، وخلي .tile عرضه 80px وارتفاعه 80px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="grid">\n    <div class="tile">أ</div><div class="tile">ب</div><div class="tile">ج</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .grid {\n      display: grid;\n      grid-template-columns: repeat(3, 1fr);\n      place-items: center;\n      gap: 10px;\n    }\n    .tile { width: 80px; height: 80px; background: #1B1B22; display: grid; place-items: center; }\n  </style>\n</head>\n<body>\n  <div class="grid">\n    <div class="tile">أ</div><div class="tile">ب</div><div class="tile">ج</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'العناصر متوسطة في خاناتها', 'js': "return c.get('.grid','place-items')==='center';"},
    {'t': 'المسافة 10px', 'js': "return c.get('.grid','gap')==='10px';"},
    {'t': 'المربع 80x80', 'js': "return c.get('.tile','width')==='80px'&&c.get('.tile','height')==='80px';"},
  ]},
 38: {
  'brief': 'اعمل تخطيط .page بـgrid-template-areas: هيدر فوق، وقايمة جانب ومحتوى، وفوتر تحت — وخلي كل عنصر ياخد منطقته بـgrid-area.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="page">\n    <header class="header">هيدر</header>\n    <aside class="side">قايمة</aside>\n    <main class="main">محتوى</main>\n    <footer class="footer">فوتر</footer>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .page {\n      display: grid;\n      grid-template-columns: 220px 1fr;\n      grid-template-areas:\n        "header header"\n        "side main"\n        "footer footer";\n      gap: 16px;\n    }\n    .header { grid-area: header; }\n    .side { grid-area: side; }\n    .main { grid-area: main; }\n    .footer { grid-area: footer; }\n  </style>\n</head>\n<body>\n  <div class="page">\n    <header class="header">هيدر</header>\n    <aside class="side">قايمة</aside>\n    <main class="main">محتوى</main>\n    <footer class="footer">فوتر</footer>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'المناطق متعرّفة', 'js': "return /grid-template-areas/.test(code)&&/header header/.test(code);"},
    {'t': 'الهيدر واخد منطقته', 'js': "return c.get('.header','grid-area')==='header';"},
    {'t': 'المحتوى واخد منطقته', 'js': "return c.get('.main','grid-area')==='main';"},
    {'t': 'الفوتر واخد منطقته', 'js': "return c.get('.footer','grid-area')==='footer';"},
  ]},
 39: {
  'brief': 'اعمل شبكة .grid بـ٤ أعمدة، وخلي .full ياخد العرض كله بـgrid-column: 1 / -1، و.span2 ياخد عمودين بـspan 2.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="grid">\n    <div class="full">عرض كامل</div>\n    <div class="span2">عمودين</div>\n    <div>عادي</div><div>عادي</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }\n    .full { grid-column: 1 / -1; }\n    .span2 { grid-column: span 2; }\n  </style>\n</head>\n<body>\n  <div class="grid">\n    <div class="full">عرض كامل</div>\n    <div class="span2">عمودين</div>\n    <div>عادي</div><div>عادي</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '٤ أعمدة', 'js': "return /repeat\\(\\s*4/.test(c.get('.grid','grid-template-columns')||'');"},
    {'t': '.full العرض الكامل', 'js': "return (c.get('.full','grid-column')||'').replace(/\\s+/g,' ')==='1 / -1';"},
    {'t': '.span2 بياخد عمودين', 'js': "return (c.get('.span2','grid-column')||'').replace(/\\s+/g,' ')==='span 2';"},
  ]},
 40: {
  'brief': 'اعمل معرض .gallery متجاوب: auto-fit مع minmax(180px, 1fr)، وgrid-auto-rows: 160px، وgap: 12px، وخلي .big تاخد خانتين في الاتجاهين، والصور object-fit: cover.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="gallery">\n    <div class="big"></div><div></div><div></div><div></div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .gallery {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));\n      grid-auto-rows: 160px;\n      gap: 12px;\n    }\n    .gallery .big { grid-column: span 2; grid-row: span 2; }\n    .gallery img, .gallery > div { width: 100%; height: 100%; object-fit: cover; background: #1B1B22; }\n  </style>\n</head>\n<body>\n  <div class="gallery">\n    <div class="big"></div><div></div><div></div><div></div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'الشبكة متجاوبة', 'js': "return /auto-fit/.test(c.get('.gallery','grid-template-columns')||'');"},
    {'t': 'ارتفاع الصفوف 160px', 'js': "return c.get('.gallery','grid-auto-rows')==='160px';"},
    {'t': 'الصورة الكبيرة تاخد خانتين', 'js': "return (c.get('.gallery .big','grid-column')||'')==='span 2'&&(c.get('.gallery .big','grid-row')||'')==='span 2';"},
  ]}
}
