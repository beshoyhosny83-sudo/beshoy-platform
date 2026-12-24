# -*- coding: utf-8 -*-
# كورس CSS — الدروس 27 إلى 33 (Flexbox)

LESSONS = [
{
 "id": 27, "phase": "Flexbox", "min": 13, "video": "",
 "title": "Flexbox: الحاوية والمحور الرئيسي",
 "blocks": [
  {"p": "Flexbox نظام ترتيب في بعد واحد: سطر أو عمود. بتفعّله على الحاوية بـ`display: flex`، وبعدها كل ابن مباشر ليها بيتوزّع حسب قواعد Flex."},
  {"h": "حاوية وأبناء"},
  {"p": "العنصر اللي عليه `display: flex` اسمه الحاوية (flex container). أبنائه المباشرين بس هما العناصر المرنة (flex items). الأبناء اللي جوه أبناء تانيين مش داخلين في الحساب."},
  {"code": "<div class=\"row\">\n  <div class=\"box\">أ</div>\n  <div class=\"box\">ب</div>\n  <div class=\"box\">ج</div>\n</div>", "file": "index.html"},
  {"code": ".row {\n  display: flex;\n  gap: 12px;\n}", "file": "style.css"},
  {"h": "المحور الرئيسي والمحور المتعامد"},
  {"p": "Flexbox بيتكلم عن محورين: المحور الرئيسي (main axis) اللي العناصر بتترتب عليه، والمحور المتعامد (cross axis) اللي عمودي عليه. افتراضيًا المحور الرئيسي أفقي من اليمين للشمال في الصفحة العربية."},
  {"p": "خاصية `flex-direction` بتحدد اتجاه المحور الرئيسي: `row` أفقي، `column` رأسي، و`row-reverse` و`column-reverse` بيعكسوا الاتجاه. لما تغيّر `flex-direction`، كل الخواص التانية بتتقلب معاها، لأنها بتشتغل بالنسبة للمحور مش بالنسبة للشاشة."},
  {"code": ".col { display: flex; flex-direction: column; gap: 8px; }", "file": "style.css"},
  {"h": "سلوك افتراضي مهم"},
  {"p": "العناصر المرنة بتتقلص عشان تدخل في السطر، ومابتنزلش سطر جديد لوحدها. لو عايزهم ينزلوا سطر جديد، ده بيتحكم فيه `flex-wrap`، وهنشوفه في درس قادم. وكمان `margin: auto` على عنصر مرن بيدفعه لآخر الحاوية — أسهل طريقة تعمل مسافة مرنة بين مجموعتين."},
  {"code": ".row .push { margin-inline-start: auto; }", "file": "style.css"},
  {"h": "ليه Flexbox مش Grid"},
  {"p": "Flexbox مصمم للترتيب في بعد واحد: منيو، صف أزرار، كارت فيه صورة ونص. Grid مصمم لشبكة في بعدين (صفوف وأعمدة مع بعض). لو بتفكر «صف واحد» فده Flex، ولو بتفكر «شبكة» فده Grid."},
  {"tip": "دايمًا ابدأ بـ`gap` للمسافات بدل الهوامش. أنضف، وبيشتغل مع الاتجاهين، ومش بيعمل هامش زيادة على الأطراف."},
  {"warn": "`display: flex` على الحاوية بيلغي تأثير `float` على الأبناء، وبيخلي `vertical-align` مش شغال. لو عناصر قديمة اتلخبطت بعد ما حوّلت لأب مرن، ده السبب."}
 ],
 "quiz": [
  {"q": "display: flex بيتفعّل على إيه؟", "o": ["على الأبناء", "على الحاوية", "على الصفحة", "على العنصر الوحيد"], "a": 1, "why": "بتحطه على الحاوية، وأبنائها المباشرين بيتوزّعوا."},
  {"q": "flex-direction: column معناه إيه؟", "o": ["العناصر تتخفي", "المحور الرئيسي يبقى رأسي", "العناصر تتوسط", "المسافات تتلغى"], "a": 1, "why": "بيغيّر المحور الرئيسي لرأسي، وكل الخواص بتتقلب معاه."},
  {"q": "إزاي تدفع عنصر لآخر الصف؟", "o": ["float: left", "margin-inline-start: auto", "position: fixed", "z-index"], "a": 1, "why": "`margin: auto` على عنصر مرن بياكل المساحة الفاضية ويدفعه."}
 ]
},
{
 "id": 28, "phase": "Flexbox", "min": 12, "video": "",
 "title": "justify-content: التوزيع على المحور الرئيسي",
 "blocks": [
  {"p": "`justify-content` بتوزّع المساحة الفاضية بين العناصر على المحور الرئيسي. أكتر خاصية هتستخدمها في Flexbox."},
  {"h": "القيم"},
  {"p": "`flex-start` العناصر في أول المحور (الافتراضي). `flex-end` في آخره. `center` في النص. `space-between` أول عنصر في البداية وآخر عنصر في النهاية والمسافات متساوية بينهم. `space-around` مسافة متساوية حوالين كل عنصر (فالأطراف نص المسافة). `space-evenly` مسافات متساوية تمامًا بما فيها الأطراف."},
  {"code": "<header class=\"bar\">\n  <a class=\"brand\" href=\"/\">بيشوي</a>\n  <nav class=\"links\">\n    <a href=\"/courses.html\">الكورسات</a>\n    <a href=\"/about.html\">عن المنصة</a>\n  </nav>\n</header>", "file": "index.html"},
  {"code": ".bar {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  padding: 14px 20px;\n}", "file": "style.css"},
  {"h": "الفرق العملي بين التلاتة"},
  {"p": "`space-between` أفضل لما عندك مجموعتين (لوجو + منيو) وعايزهم على الطرفين. `space-around` و`space-evenly` أفضل لما عندك أزرار متساوية وعايز توزيع متناظر. لو الأطراف لازم يبقوا مساويين للنص، استخدم `space-evenly`."},
  {"h": "justify-content مش بتشتغل لو مفيش مساحة"},
  {"p": "لو العناصر واخدة كل المساحة (مثلًا `flex: 1` على كل واحد)، مفيش مساحة فاضية تتوزع، فـ`justify-content` مش هتعمل فرق. ساعتها التوزيع بيتحكم فيه `flex-grow` و`flex-basis`."},
  {"h": "مع الاتجاه الرأسي"},
  {"p": "لو `flex-direction: column`، `justify-content` بتوزّع رأسي. ده مفيد جدًا لتوسيط كارت في نص الشاشة: الحاوية `column` مع `justify-content: center` و`align-items: center`."},
  {"code": ".hero {\n  display: flex;\n  flex-direction: column;\n  justify-content: center;\n  align-items: center;\n  min-height: 70vh;\n}", "file": "style.css"},
  {"tip": "لو محتاج مسافة واحدة بس بين مجموعتين، `space-between` على الحاوية أو `margin-inline-start: auto` على المجموعة التانية. الاتنين صح، والتاني أوضح في النية."},
  {"warn": "`justify-content: center` على حاوية أوسع من الشاشة بيخلي المحتوى يتقطع من الجنبين. على الموبايل استخدم `flex-start` أو خلي العناصر تلتف."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين space-between و space-evenly؟", "o": ["مفيش فرق", "between مفيش مسافة على الأطراف، even بيسيب مسافات متساوية", "even بيحط العناصر في النص", "between للرأسي بس"], "a": 1, "why": "`between` بيلزق الأطراف، `evenly` بيسيب مسافة مساوية حواليهم."},
  {"q": "justify-content بتوزّع على أي محور؟", "o": ["المحور المتعامد", "المحور الرئيسي", "الاتنين", "مفيش محور"], "a": 1, "why": "التوزيع الرئيسي، والمتعامد بيتحكم فيه `align-items`."},
  {"q": "ليه justify-content: center ممكن ماتعملش فرق؟", "o": ["لأنها مش مدعومة", "لأن مفيش مساحة فاضية أصلًا", "لأن لازم z-index", "لأن الحاوية مش flex"], "a": 1, "why": "لو العناصر واخدة كل المساحة، مفيش حاجة تتوزع."}
 ]
},
{
 "id": 29, "phase": "Flexbox", "min": 12, "video": "",
 "title": "align-items و align-self: المحور المتعامد",
 "blocks": [
  {"p": "`align-items` بتتحكم في مكان العناصر على المحور المتعامد. لو الاتجاه أفقي، فهي بتحدد ارتفاع كل عنصر جوه الحاوية: فوق، نص، تحت، أو ممدود."},
  {"h": "القيم"},
  {"p": "`stretch` الافتراضي: العنصر بيتمدد لياخد ارتفاع الحاوية (لو ملهوش ارتفاع محدد). `flex-start` فوق، `flex-end` تحت، `center` في النص، و`baseline` بيحاذي الخط الأول من النص."},
  {"code": ".bar {\n  display: flex;\n  align-items: center;  /* اللوجو والمنيو على نفس الخط */\n}", "file": "style.css"},
  {"h": "stretch الافتراضي"},
  {"p": "لأن الافتراضي `stretch`، ممكن تلاقي كروت في صف واحد كلهم نفس الارتفاع من غير ما تكتب حاجة. وده مفيد: كروت متساوية الشكل. لكن لو مش عايز ده، حدد `align-items: flex-start`."},
  {"code": ".cards {\n  display: flex;\n  align-items: stretch;  /* كل الكروت بنفس الارتفاع */\n  gap: 16px;\n}\n.cards .card { display: flex; flex-direction: column; }", "file": "style.css"},
  {"h": "align-self"},
  {"p": "`align-self` بتتحكم في عنصر واحد بس، وبتتكتب عليه هو مش على الحاوية. بتلغي `align-items` للعنصر ده. مفيدة لما عنصر واحد عايز يبقى في مكان مختلف عن إخوته."},
  {"code": ".cards .card.featured { align-self: flex-start; }", "file": "style.css"},
  {"h": "محاذاة النص جوه العنصر"},
  {"p": "`align-items` بتحرك الصندوق نفسه، مش النص اللي جواه. لو عايز النص يتوسط جوه صندوق، ده `text-align: center` للنص، أو `display: flex; justify-content: center` على الصندوق لو محتوى متعدد."},
  {"tip": "توسيط كامل لعنصر واحد في الشاشة: الحاوية `display: flex` مع `justify-content: center` و`align-items: center` و`min-height: 100vh`."},
  {"warn": "`align-items: center` على حاوية فيها عناصر بارتفاعات مختلفة بيخلي النص مش على خط واحد. لو ده مطلوب، استخدم `baseline`."}
 ],
 "quiz": [
  {"q": "إيه القيمة الافتراضية لـalign-items؟", "o": ["center", "stretch", "flex-start", "baseline"], "a": 1, "why": "`stretch` بيخلي العنصر يتمدد لارتفاع الحاوية."},
  {"q": "إزاي تعمل عنصر واحد مختلف عن إخوته في المحاذاة؟", "o": ["align-items على الحاوية", "align-self على العنصر", "justify-content", "order"], "a": 1, "why": "`align-self` للعنصر الواحد وبتلغي `align-items`."},
  {"q": "align-items: center بتوسّط إيه؟", "o": ["النص جوه العنصر", "الصندوق نفسه على المحور المتعامد", "المسافات", "الاتجاه"], "a": 1, "why": "بتحرك الصندوق، مش محتواه النصي."}
 ]
},
{
 "id": 30, "phase": "Flexbox", "min": 11, "video": "",
 "title": "flex-wrap و gap: الالتفاف والمسافات",
 "blocks": [
  {"p": "افتراضيًا Flexbox بيحاول يحشر كل العناصر في سطر واحد، وبيقلّصهم لو المساحة مش كفاية. على الموبايل ده بيعمل عناصر ضيقة جدًا ومش مقروءة. الحل: `flex-wrap`."},
  {"h": "flex-wrap"},
  {"p": "`nowrap` الافتراضي: سطر واحد دايمًا. `wrap`: العناصر بتنزل سطر جديد لما المساحة تخلص. `wrap-reverse`: نفس الفكرة بس الأسطر بترتيب معكوس."},
  {"code": ".tags {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 8px;\n}", "file": "style.css"},
  {"h": "gap"},
  {"p": "`gap` بتحدد المسافة بين العناصر والأسطر في سطر واحد. قيمتها واحدة للاتجاهين، أو قيمتين (صفوف ثم أعمدة). بتشتغل في Flexbox وGrid، ومش بتحط مسافة على الأطراف — وده اللي بيفضّلها على الهوامش."},
  {"code": ".grid-cards {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 16px 20px; /* صفوف 16px، أعمدة 20px */\n}", "file": "style.css"},
  {"h": "الفرق بين gap والهامش"},
  {"p": "لو استخدمت `margin` على كل عنصر، هتحتاج تلغي هامش آخر عنصر في كل سطر، وده بيتغير مع عدد العناصر. `gap` بتحل ده من غير أي حسابات. القاعدة: `gap` للمسافة بين العناصر، والهامش للمسافة بين مجموعات."},
  {"h": "الالتفاف مع أعراض ثابتة"},
  {"p": "لو عايز كروت بعرض ثابت تنزل سطر جديد لما تخلص المساحة، حدد `flex: 0 0 260px` مع `flex-wrap: wrap`. لو عايزها تتمدد، استخدم `flex: 1 1 260px` — وهنشرح الأرقام دي في الدرس الجاي."},
  {"code": ".card { flex: 0 0 260px; }", "file": "style.css"},
  {"tip": "أي حاوية فيها عناصر متكررة (تاجات، كروت، أزرار) لازم يكون فيها `flex-wrap: wrap`، وإلا هتتكسر على الشاشات الصغيرة."},
  {"warn": "`flex-wrap: wrap` مع `align-content` الافتراضي `stretch` ممكن يوزّع الأسطر على ارتفاع الحاوية بشكل غريب. لو الأسطر متباعدة، حدد `align-content: flex-start`."}
 ],
 "quiz": [
  {"q": "إيه الافتراضي في flex-wrap؟", "o": ["wrap", "nowrap", "wrap-reverse", "auto"], "a": 1, "why": "`nowrap` بيحشر كل العناصر في سطر واحد."},
  {"q": "إيه ميزة gap على الهوامش؟", "o": ["أسرع", "بتحط مسافة بين العناصر من غير مسافة على الأطراف", "بتشتغل على الصور بس", "بتشتغل في Grid بس"], "a": 1, "why": "مفيش هوامش زايدة على الطرف، ومحتاجش تلغيها يدويًا."},
  {"q": "عايز كروت بعرض ثابت تنزل سطر جديد؟", "o": ["flex-wrap: wrap مع flex-basis ثابت", "position: absolute", "float: left", "overflow: hidden"], "a": 0, "why": "الالتفاف مع أساس ثابت بيعمل صفوف تلقائيًا."}
 ]
},
{
 "id": 31, "phase": "Flexbox", "min": 13, "video": "",
 "title": "flex-grow و flex-shrink و flex-basis",
 "blocks": [
  {"p": "التلات خواص دول بيتحكموا في حجم العنصر المرن: ياخد مساحة زيادة؟ يتقلص لو المساحة ضاقت؟ وإيه حجمه الأساسي قبل أي توزيع؟"},
  {"h": "flex-basis"},
  {"p": "الحجم الأساسي للعنصر على المحور الرئيسي. قيمته ممكن تكون طول (`240px`) أو نسبة (`30%`) أو `auto` (يستخدم `width` لو موجودة، وإلا حجم المحتوى)."},
  {"h": "flex-grow"},
  {"p": "وزن المساحة الزايدة. لو عندك مساحة فاضية ١٠٠ بكسل وعنصرين: واحد `flex-grow: 1` والتاني `flex-grow: 3`، الأول بياخد ٢٥ والتاني ٧٥. القيمة الافتراضية صفر: يعني مش بياخد مساحة زيادة."},
  {"h": "flex-shrink"},
  {"p": "وزن التقلّص لما المساحة تقل. الافتراضي ١: كل العناصر بتتقلص بالتساوي. لو عايز عنصر مايتقلصش خالص (زي أيقونة جنب نص)، حط `flex-shrink: 0`."},
  {"code": ".icon { flex-shrink: 0; }\n.text { flex: 1 1 auto; min-width: 0; }", "file": "style.css"},
  {"p": "لاحظ `min-width: 0` مع النص: العناصر المرنة بترفض تتقلص أقل من حجم محتواها، والنص الطويل بيكسر التخطيط. `min-width: 0` بيسمح بالتقلص ويخلي `text-overflow` تشتغل."},
  {"h": "الاختصار flex"},
  {"p": "`flex` اختصار لـ`grow shrink basis` بالترتيب. أشهر ثلاث قيم: `flex: 1` (ياخد مساحة متساوية ويتقلص)، `flex: auto` (حجمه الأساسي محتواه وبعدين يتوزع)، `flex: none` (بحجمه الثابت ومش بيتقلص ولا يتمدد)."},
  {"code": ".equal { flex: 1; }\n.fixed { flex: none; width: 200px; }\n.auto { flex: auto; }", "file": "style.css"},
  {"h": "أعمدة متساوية"},
  {"p": "تلات أعمدة متساوية: `.col { flex: 1; }` على كل واحد. والنتيجة إنهم بياخدوا نفس العرض مهما اختلف محتواهم — وده اللي بيبان احترافي في الكروت."},
  {"tip": "لو عنصر لازم يفضل بحجمه (أيقونة، صورة صغيرة، زرار)، حط له `flex: none`. لو عنصر لازم ياخد الباقي، حط `flex: 1` مع `min-width: 0`."},
  {"warn": "`flex: 1` بيعني `flex: 1 1 0%`، يعني الأساس صفر. لو عايز الأساس يبقى حجم المحتوى، استخدم `flex: 1 1 auto`. الفرق بيبان في النصوص والصور."}
 ],
 "quiz": [
  {"q": "flex-grow: 3 معناه إيه؟", "o": ["العرض ٣ أضعاف", "بياخد ٣ أضعاف المساحة الزايدة بالنسبة لغيره", "بيتقلص ٣ مرات", "بينزل ٣ أسطر"], "a": 1, "why": "بيوزّع المساحة الزايدة بوزن ٣."},
  {"q": "عايز أيقونة ماتتقلصش جنب نص طويل؟", "o": ["flex-shrink: 0", "flex-grow: 1", "align-self: center", "order: 1"], "a": 0, "why": "`flex-shrink: 0` بيمنع التقلص."},
  {"q": "ليه بنحط min-width: 0 مع نص مرن؟", "o": ["عشان يتمدد", "عشان يسمح بالتقلص ويخلي القطع بثلاث نقط يشتغل", "عشان المسافات", "مش لازم"], "a": 1, "why": "العنصر المرن بيرفض يتقلص أقل من محتواه، و`min-width: 0` بيفك ده."}
 ]
},
{
 "id": 32, "phase": "Flexbox", "min": 11, "video": "",
 "title": "ترتيب العناصر: order و flex-direction",
 "blocks": [
  {"p": "أحيانًا تحتاج تغيّر ترتيب العناصر من غير ما تغيّر HTML. Flexbox بيديك أداتين: `flex-direction` على الحاوية، و`order` على العنصر."},
  {"h": "flex-direction"},
  {"p": "الأربع قيم: `row` (أفقي)، `row-reverse` (أفقي معكوس)، `column` (رأسي)، `column-reverse` (رأسي معكوس). في صفحة عربية `row` بيبدأ من اليمين."},
  {"code": ".sidebar-layout {\n  display: flex;\n  flex-direction: row-reverse; /* المحتوى يمين والقايمة شمال */\n}", "file": "style.css"},
  {"h": "order"},
  {"p": "`order` بتاخد رقم، والافتراضي صفر. العناصر بتترتب من الأصغر للأكبر. الأرقام السالبة بتخلي العنصر يسبق الكل. مفيدة في الموبايل: صورة تطلع فوق النص."},
  {"code": "@media (max-width: 700px) {\n  .hero { flex-direction: column; }\n  .hero .media { order: -1; }  /* الصورة تطلع الأول */\n}", "file": "style.css"},
  {"h": "الترتيب البصري والترتيب المنطقي"},
  {"p": "مهم جدًا: `order` و`reverse` بيغيّروا الشكل بس، مش ترتيب التنقل بالكيبورد ولا ترتيب قراءة قارئ الشاشة. لو الترتيب المنطقي مهم (فورم، قايمة محتوى)، غيّر HTML نفسه بدل ما تلعب بـ`order`."},
  {"code": "<!-- الأفضل: غيّر الترتيب في HTML لو مهم للقراءة -->\n<section class=\"hero\">\n  <div class=\"media\">...</div>\n  <div class=\"text\">...</div>\n</section>", "file": "index.html"},
  {"h": "الحالة العملية الأشهر"},
  {"p": "لوجو ونص وزرار في الهيدر: `display: flex; align-items: center; gap: 12px`، ولو عايز الزرار على الطرف التاني حط عليه `margin-inline-start: auto`. مش محتاج `order` خالص."},
  {"tip": "استخدم `order` في حالات نادرة وبسيطة (تغيير ترتيب كارت على الموبايل بس). لو محتاج ترتيب مختلف كتير، فكر في Grid مع `grid-template-areas`."},
  {"warn": "`order` بيشتت مستخدم الكيبورد: التنقل بيروح للعنصر اللي في HTML الأول، والتركيز بيقفز في الشاشة. خد بالك في العناصر التفاعلية."}
 ],
 "quiz": [
  {"q": "order بيغير إيه؟", "o": ["ترتيب HTML", "الترتيب البصري بس", "لون العنصر", "حجم العنصر"], "a": 1, "why": "الترتيب البصري فقط، والـHTML بيفضل زي ما هو."},
  {"q": "عايز صورة تطلع فوق النص على الموبايل بس؟", "o": ["order: -1 على الصورة في media query", "float: left", "position: fixed", "display: none"], "a": 0, "why": "`order` سالب بيقدّم العنصر بصريًا."},
  {"q": "ليه order ممكن يضر الوصولية؟", "o": ["بيبطّأ الصفحة", "ترتيب الكيبورد وقارئ الشاشة بيفضل زي HTML", "بيغير الألوان", "بيشيل العناصر"], "a": 1, "why": "التنقل المنطقي مش بيتأثر بالترتيب البصري."}
 ]
},
{
 "id": 33, "phase": "Flexbox", "min": 15, "video": "",
 "title": "مشروع Flexbox: هيدر وكروت متساوية",
 "blocks": [
  {"p": "الدرس ده بيجمع كل حاجة: هيدر كامل (لوجو + منيو + زرار) وصف كروت متساوية، والاتنين ينفعوا على الموبايل."},
  {"h": "الهيدر"},
  {"p": "التركيب: حاوية `flex` بمحاذاة رأسية `center`، اللوجو أول، المنيو بعده، والزرار مدفوع للطرف بـ`margin-inline-start: auto`. المسافات بـ`gap` مش هوامش."},
  {"code": "<header class=\"site-header\">\n  <a class=\"logo\" href=\"/\">Beshoy</a>\n  <nav class=\"nav\">\n    <a href=\"/courses.html\">الكورسات</a>\n    <a href=\"/roadmap.html\">المسار</a>\n    <a href=\"/library.html\">المكتبة</a>\n  </nav>\n  <a class=\"cta\" href=\"/register.html\">ابدأ</a>\n</header>", "file": "index.html"},
  {"code": ".site-header {\n  display: flex;\n  align-items: center;\n  gap: 16px;\n  padding: 14px 20px;\n  border-block-end: 1px solid #222;\n}\n.nav { display: flex; gap: 14px; }\n.cta { margin-inline-start: auto; }", "file": "style.css"},
  {"h": "الكروت المتساوية"},
  {"p": "الحاوية `flex` مع `flex-wrap: wrap` و`gap`، وكل كارت `flex: 1 1 240px`. معنى الأرقام: يتمدد ويتقلص، وأساسه ٢٤٠ بكسل. النتيجة إن الكروت بتتقسم بالتساوي وتنزل سطر جديد على الموبايل تلقائيًا."},
  {"code": ".cards {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 16px;\n}\n.cards .card {\n  flex: 1 1 240px;\n  display: flex;\n  flex-direction: column;\n  gap: 10px;\n  padding: 18px;\n  border: 1px solid #26262E;\n  border-radius: 14px;\n}", "file": "style.css"},
  {"h": "الكارت اللي بيمتد"},
  {"p": "عشان الزرار في آخر الكارت دايمًا (حتى لو النص قصير)، نعمل الكارت `flex-direction: column` ونحط على الزرار `margin-block-start: auto`. ده بيدفع الزرار لآخر مساحة متاحة."},
  {"code": ".cards .card .btn { margin-block-start: auto; }", "file": "style.css"},
  {"h": "على الموبايل"},
  {"p": "مش محتاج media query في الغالب: `flex-wrap` و`flex-basis` بيتعاملوا مع العرض الضيق. لكن لو المنيو طويل، خليه ينزل تحت اللوجو أو يبقى قايمة."},
  {"code": "@media (max-width: 640px) {\n  .site-header { flex-wrap: wrap; }\n  .nav { width: 100%; justify-content: flex-start; flex-wrap: wrap; }\n}", "file": "style.css"},
  {"tip": "قبل ما تضيف أي media query، جرّب تصغّر الشاشة وشوف: غالبًا `flex-wrap` و`gap` كفاية، وكود أقل = صيانة أقل."},
  {"warn": "متنساش `box-sizing: border-box` على كل العناصر، وإلا الكروت اللي فيها `border` و`padding` هتطلع أعرض من الحساب وتكسر الصف."}
 ],
 "quiz": [
  {"q": "إزاي تدفع زرار للطرف التاني في الهيدر؟", "o": ["float: right", "margin-inline-start: auto", "position: absolute", "order: 9"], "a": 1, "why": "الهامش التلقائي بياكل المساحة الفاضية ويدفعه."},
  {"q": "flex: 1 1 240px معناه إيه؟", "o": ["عرض ثابت ٢٤٠", "يتمدد ويتقلص وأساسه ٢٤٠", "ياخد ٢٤٠ مساحة زيادة", "مش بيتقلص"], "a": 1, "why": "grow 1، shrink 1، basis 240px."},
  {"q": "إزاي تخلي الزرار في آخر الكارت دايمًا؟", "o": ["position: fixed", "margin-block-start: auto على الزرار مع كارت column", "align-items: center", "height: 100%"], "a": 1, "why": "الهامش الرأسي التلقائي بيدفعه لآخر المساحة."}
 ]
}
]

EX = {
 27: {
  'brief': 'اعمل صف .row فيه ٣ صناديق: خليه display: flex، والمسافة بينهم gap: 12px، وخلي .box حشو 12px وخلفية #1B1B22.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="row">\n    <div class="box">أ</div>\n    <div class="box">ب</div>\n    <div class="box">ج</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .row { display: flex; gap: 12px; }\n    .box { padding: 12px; background: #1B1B22; color: #F5F5F5; }\n  </style>\n</head>\n<body>\n  <div class="row">\n    <div class="box">أ</div>\n    <div class="box">ب</div>\n    <div class="box">ج</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.row بقت flex', 'js': "return c.get('.row','display')==='flex';"},
    {'t': 'المسافة بينهم 12px', 'js': "return c.get('.row','gap')==='12px';"},
    {'t': '.box ليه حشو 12px', 'js': "return c.get('.box','padding')==='12px';"},
  ]},
 28: {
  'brief': 'اعمل هيدر .bar فيه .brand و.cta: خليه flex، والزرار يروح الطرف التاني بـmargin-inline-start: auto، والمحاذاة الرأسية center.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <header class="bar">\n    <a class="brand" href="/">بيشوي</a>\n    <a class="cta" href="/register.html">ابدأ</a>\n  </header>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .bar {\n      display: flex;\n      align-items: center;\n      padding: 14px 20px;\n      border-block-end: 1px solid #222;\n    }\n    .cta { margin-inline-start: auto; }\n  </style>\n</head>\n<body>\n  <header class="bar">\n    <a class="brand" href="/">بيشوي</a>\n    <a class="cta" href="/register.html">ابدأ</a>\n  </header>\n</body>\n</html>',
  'tests': [
    {'t': '.bar بقت flex', 'js': "return c.get('.bar','display')==='flex';"},
    {'t': 'الزرار مدفوع للطرف التاني', 'js': "return (c.get('.cta','margin-inline-start')||'')==='auto'||(c.get('.cta','margin-left')||'')==='auto';"},
    {'t': 'محاذاة رأسية center', 'js': "return c.get('.bar','align-items')==='center';"},
  ]},
 29: {
  'brief': 'اعمل صف .cards فيه ٣ كروت: flex مع align-items: stretch، وخلي .card كارت column بحد 1px ولون #26262E، وكارت .featured يبقى align-self: flex-start.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="cards">\n    <div class="card">أ</div>\n    <div class="card featured">ب</div>\n    <div class="card">ج</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .cards { display: flex; align-items: stretch; gap: 16px; }\n    .card {\n      display: flex;\n      flex-direction: column;\n      padding: 16px;\n      border: 1px solid #26262E;\n      flex: 1;\n    }\n    .featured { align-self: flex-start; }\n  </style>\n</head>\n<body>\n  <div class="cards">\n    <div class="card">أ</div>\n    <div class="card featured">ب</div>\n    <div class="card">ج</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.cards بقت flex', 'js': "return c.get('.cards','display')==='flex';"},
    {'t': 'الكروت بتتمدد بنفس الارتفاع', 'js': "return c.get('.cards','align-items')==='stretch';"},
    {'t': 'الكارت المميز مختلف', 'js': "return c.get('.featured','align-self')==='flex-start';"},
    {'t': '.card عمود', 'js': "return c.get('.card','flex-direction')==='column';"},
  ]},
 30: {
  'brief': 'اعمل حاوية .tags فيها ٦ عناصر: خليها flex مع flex-wrap: wrap وgap: 8px، وخلي .tag حشو 6px 12px وزوايا 999px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="tags">\n    <span class="tag">HTML</span><span class="tag">CSS</span><span class="tag">JS</span>\n    <span class="tag">React</span><span class="tag">Python</span><span class="tag">C</span>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .tags { display: flex; flex-wrap: wrap; gap: 8px; }\n    .tag {\n      padding: 6px 12px;\n      border-radius: 999px;\n      background: #1B1B22;\n      color: #F5F5F5;\n    }\n  </style>\n</head>\n<body>\n  <div class="tags">\n    <span class="tag">HTML</span><span class="tag">CSS</span><span class="tag">JS</span>\n    <span class="tag">React</span><span class="tag">Python</span><span class="tag">C</span>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.tags بتلتف', 'js': "return c.get('.tags','flex-wrap')==='wrap';"},
    {'t': 'المسافة 8px', 'js': "return c.get('.tags','gap')==='8px';"},
    {'t': 'التاج ليه حشو وزوايا', 'js': "return c.get('.tag','padding')==='6px 12px'&&c.get('.tag','border-radius')==='999px';"},
  ]},
 31: {
  'brief': 'اعمل صف .row فيه أيقونة ونص: .icon يبقى flex: none بعرض 40px، و.text يبقى flex: 1 مع min-width: 0.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <div class="row">\n    <span class="icon">★</span>\n    <p class="text">نص طويل جدًا لازم ياخد المساحة الباقية ويتقلص من غير ما يكسر التخطيط</p>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .row { display: flex; align-items: center; gap: 12px; }\n    .icon { flex: none; width: 40px; text-align: center; }\n    .text { flex: 1; min-width: 0; margin: 0; }\n  </style>\n</head>\n<body>\n  <div class="row">\n    <span class="icon">★</span>\n    <p class="text">نص طويل جدًا لازم ياخد المساحة الباقية ويتقلص من غير ما يكسر التخطيط</p>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': '.row بقت flex', 'js': "return c.get('.row','display')==='flex';"},
    {'t': 'الأيقونة مش بتتقلص', 'js': "return c.get('.icon','flex')==='none';"},
    {'t': 'النص بياخد الباقي', 'js': "return (c.get('.text','flex')||'').indexOf('1')===0;"},
    {'t': 'النص مسموح له يتقلص', 'js': "return c.get('.text','min-width')==='0';"},
  ]},
 32: {
  'brief': 'اعمل صف .hero فيه .media و.text: خليه flex، وخلي .media تطلع الأول بـorder: -1، وخلفية .media #222 بارتفاع 140px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <section class="hero">\n    <div class="text">كلام</div>\n    <div class="media"></div>\n  </section>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .hero { display: flex; gap: 16px; align-items: center; }\n    .text { flex: 1; }\n    .media { flex: 1; height: 140px; background: #222; order: -1; }\n  </style>\n</head>\n<body>\n  <section class="hero">\n    <div class="text">كلام</div>\n    <div class="media"></div>\n  </section>\n</body>\n</html>',
  'tests': [
    {'t': '.hero بقت flex', 'js': "return c.get('.hero','display')==='flex';"},
    {'t': 'الصورة طلعت الأول', 'js': "return c.get('.media','order')==='-1';"},
    {'t': 'ارتفاع الصورة 140px', 'js': "return c.get('.media','height')==='140px';"},
  ]},
 33: {
  'brief': 'اعمل هيدر .site-header (flex + gap 16px + align-items: center) فيه .logo و.nav و.cta، وخلي .cta يروح الطرف بـmargin-inline-start: auto، وكروت .cards بتلتف وكل كارت flex: 1 1 240px.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n\n  </style>\n</head>\n<body>\n  <header class="site-header">\n    <a class="logo" href="/">Beshoy</a>\n    <nav class="nav"><a href="/courses.html">الكورسات</a></nav>\n    <a class="cta" href="/register.html">ابدأ</a>\n  </header>\n  <div class="cards">\n    <div class="card">أ</div><div class="card">ب</div><div class="card">ج</div>\n  </div>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n  <style>\n    .site-header { display: flex; align-items: center; gap: 16px; padding: 14px 20px; }\n    .nav { display: flex; gap: 14px; }\n    .cta { margin-inline-start: auto; }\n    .cards { display: flex; flex-wrap: wrap; gap: 16px; padding: 16px; }\n    .cards .card { flex: 1 1 240px; padding: 18px; border: 1px solid #26262E; border-radius: 14px; }\n  </style>\n</head>\n<body>\n  <header class="site-header">\n    <a class="logo" href="/">Beshoy</a>\n    <nav class="nav"><a href="/courses.html">الكورسات</a></nav>\n    <a class="cta" href="/register.html">ابدأ</a>\n  </header>\n  <div class="cards">\n    <div class="card">أ</div><div class="card">ب</div><div class="card">ج</div>\n  </div>\n</body>\n</html>',
  'tests': [
    {'t': 'الهيدر flex بمحاذاة center', 'js': "return c.get('.site-header','display')==='flex'&&c.get('.site-header','align-items')==='center';"},
    {'t': 'الزرار مدفوع للطرف', 'js': "return (c.get('.cta','margin-inline-start')||'')==='auto'||(c.get('.cta','margin-left')||'')==='auto';"},
    {'t': 'الكروت بتلتف', 'js': "return c.get('.cards','flex-wrap')==='wrap';"},
    {'t': 'كل كارت بيتمدد بأساس 240px', 'js': "return (c.get('.cards .card','flex')||'').replace(/\\s+/g,' ')==='1 1 240px';"},
  ]}
}
