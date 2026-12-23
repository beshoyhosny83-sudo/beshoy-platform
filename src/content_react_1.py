# -*- coding: utf-8 -*-
# كورس React — الدروس 1 إلى 10

LESSONS = [
{
 "id": 1, "phase": "أساسيات React", "min": 12, "video": "",
 "title": "React إيه بالظبط وليه بنستخدمها",
 "blocks": [
  {"p": "قبل React، أي تغيير في الصفحة كنت بتعمله بإيدك: تختار العنصر، تعدل نصه، تضيف كلاس، تحذف صف. لما الصفحة تكبر، الكود ده بيتحول لشبكة من التعديلات اللي بتتصادم."},
  {"h": "المشكلة"},
  {"code": "// الطريقة القديمة: انت مسؤول عن كل خطوة\nconst count = document.getElementById('count');\nconst total = document.getElementById('total');\n\nfunction addItem() {\n  items.push({ name: 'درس جديد' });\n  count.textContent = items.length;\n  total.textContent = price * items.length;\n  renderList();\n}", "file": "app.js"},
  {"p": "لو نسيت سطر واحد من التعديلات، الصفحة بتعرض بيانات قديمة. المشكلة مش في الكود نفسه، هي إن مفيش مكان واحد بيوصف الشكل النهائي."},
  {"h": "فكرة React"},
  {"p": "بتكتب دالة بترجع شكل الواجهة حسب البيانات، وReact هي اللي بتحدّث الصفحة لما البيانات تتغير. انت بتوصف النتيجة، مش الخطوات."},
  {"code": "function Counter() {\n  return (\n    <div className=\"counter\">\n      <p>عدد الدروس: {items.length}</p>\n      <p>الإجمالي: {price * items.length}</p>\n    </div>\n  );\n}", "file": "Counter.jsx"},
  {"p": "البيانات اتغيرت؟ نفس الدالة بتشتغل تاني، وReact بتحسب الفرق وبتعدّل اللي اتغير بس في الصفحة."},
  {"h": "مكوّنات مش صفحات"},
  {"p": "الصفحة بتتقسم لمكوّنات صغيرة: هيدر، كارت درس، قايمة، زرار. كل مكوّن بيعرف شغله وبس، وبتجمعهم زي قطع ليغو."},
  {"h": "إمتى تحتاج React"},
  {"p": "لو الصفحة فيها حالة بتتغير كتير وبيانات بتتكرر وتتفاعل، React بتوفر عليك كتير. لو صفحة ثابتة بتعرض نص وصور، HTML وCSS كفاية ومش محتاج أي مكتبة."},
  {"tip": "خلي في دماغك السؤال: «الشكل النهائي بيتبني من أنهي بيانات؟». الإجابة دي هي اللي بتكتبها في المكوّن."},
  {"warn": "React مش بديل عن HTML وCSS وJavaScript. هي طبقة فوقهم، ولو الأساس ضعيف هتتعب في كل خطوة."}
 ],
 "quiz": [
  {"q": "إيه الفكرة الأساسية في React؟", "o": ["بتسرّع تحميل الصفحة", "بتوصف الشكل من البيانات وبتحدّث الصفحة لوحدها", "بتلغي الحاجة لـHTML", "بتخزن البيانات على السيرفر"], "a": 1, "why": "انت بتوصف النتيجة، وReact بتحدّث الصفحة عند تغيّر البيانات."},
  {"q": "إمتى مش محتاج React؟", "o": ["في صفحة ثابتة نص وصور", "في أي مشروع كبير", "لو بتستخدم CSS", "لو بتستخدم فورم"], "a": 0, "why": "الصفحات الثابتة مش محتاجة إدارة حالة."},
  {"q": "المكوّن في React إيه؟", "o": ["ملف CSS", "دالة بترجع جزء من الواجهة", "ملف إعدادات", "طلب شبكة"], "a": 1, "why": "المكوّن دالة بترجع JSX بيمثل جزء من الشكل."}
 ]
},
{
 "id": 2, "phase": "أساسيات React", "min": 13, "video": "",
 "title": "أول مكوّن وJSX: كتابة HTML جوه JavaScript",
 "blocks": [
  {"p": "المكوّن دالة اسمها بيبدأ بحرف كبير، وبترجع JSX. وJSX شكل بيشبه HTML لكنه بيتحول لدوال JavaScript قبل ما المتصفح يشوفه."},
  {"h": "أول مكوّن"},
  {"code": "function Welcome() {\n  return (\n    <div className=\"welcome\">\n      <h1>أهلاً بيك</h1>\n      <p>ابدأ من الدرس الأول.</p>\n    </div>\n  );\n}\n\nexport default Welcome;", "file": "Welcome.jsx"},
  {"p": "الاسم بحرف كبير مش عادة: React بتفرّق بين عنصر HTML مكتوب بحروف صغيرة ومكوّن بحرف كبير. `<welcome />` مش هتشتغل."},
  {"h": "التعبيرات جوه JSX"},
  {"code": "function LessonMeta({ title, minutes }) {\n  return (\n    <p className=\"meta\">\n      الدرس: {title} — {minutes * 60} ثانية\n    </p>\n  );\n}", "file": "LessonMeta.jsx"},
  {"p": "أي تعبير JavaScript بين `{ }` بيتحسب وبيتحط في المكان ده. تقدر تحط متغير، أو حساب، أو نداء دالة. لكن مش تقدر تحط `if` أو `for` كجملة، لأن دي مش تعبيرات."},
  {"h": "الفرق عن HTML"},
  {"list": ["`class` بتبقى `className`، و`for` بتبقى `htmlFor`.", "الوسوم الفاضية بتتقفل: `<img />` و`<input />`.", "كل التنسيقات بأسماء camelCase: `tabIndex` مش `tabindex`."]},
  {"code": "function Avatar() {\n  return (\n    <img className=\"avatar\" src=\"/me.png\" alt=\"صورتي\" width={64} height={64} />\n  );\n}", "file": "Avatar.jsx"},
  {"h": "مكوّن جوه مكوّن"},
  {"code": "function App() {\n  return (\n    <main>\n      <Welcome />\n      <LessonMeta title=\"المتغيرات\" minutes={12} />\n    </main>\n  );\n}", "file": "App.jsx"},
  {"tip": "خلي اسم الملف زي اسم المكوّن. لما تلاقي `<LessonMeta />` في الكود تعرف على طول تروح لملف `LessonMeta.jsx`."},
  {"warn": "لو رجّعت أكتر من عنصر من غير حاوية، هتلاقي خطأ. لازم عنصر واحد بيرجع، أو Fragment زي `<>...</>`."}
 ],
 "quiz": [
  {"q": "ليه اسم المكوّن لازم يبدأ بحرف كبير؟", "o": ["للتنظيم بس", "عشان React تفرقه عن وسوم HTML", "عشان الأداء", "عشان الـCSS"], "a": 1, "why": "الحرف الكبير بيقول لـReact إنه مكوّن مش وسم HTML."},
  {"q": "إيه الصح بدل class في JSX؟", "o": ["class", "className", "classes", "class-name"], "a": 1, "why": "className هي الخاصية اللي React بتستخدمها."},
  {"q": "إيه اللي مش مسموح جوه JSX بين الأقواس؟", "o": ["حساب رياضي", "نداء دالة", "جملة if كاملة", "متغير"], "a": 2, "why": "JSX بيقبل تعبيرات، وif جملة مش تعبير."}
 ]
},
{
 "id": 3, "phase": "أساسيات React", "min": 13, "video": "",
 "title": "تشغيل مشروع React على جهازك",
 "blocks": [
  {"p": "أي مشروع React محتاج خطوة تحويل قبل المتصفح: JSX بيتحول لJavaScript عادي. أداة Vite بتعمل ده وبتشغّل سيرفر تطوير فيه تحديث تلقائي."},
  {"h": "الخطوات"},
  {"list": ["`npm create vite@latest my-app -- --template react`", "`cd my-app`", "`npm install`", "`npm run dev`"]},
  {"p": "بعد آخر أمر هيطلع لك لينك زي `http://localhost:5173`. افتحه، وكل تعديل بتحفظه بيظهر في المتصفح على طول."},
  {"h": "الملفات المهمة"},
  {"list": ["`index.html` فيه `<div id=\"root\"></div>` — نقطة البداية.", "`src/main.jsx` بيوصل React بالصفحة.", "`src/App.jsx` المكوّن الأساسي اللي بتكتب فيه.", "`package.json` فيه الأوامر والمكتبات."]},
  {"h": "نقطة الدخول"},
  {"code": "import { StrictMode } from 'react';\nimport { createRoot } from 'react-dom/client';\nimport App from './App.jsx';\n\ncreateRoot(document.getElementById('root')).render(\n  <StrictMode>\n    <App />\n  </StrictMode>\n);", "file": "main.jsx"},
  {"p": "`createRoot` بتاخد عنصر الصفحة، و`render` بتحط جواه شجرة المكوّنات. `StrictMode` بيشغّل تحذيرات إضافية في التطوير عشان تلاقي المشاكل بدري، ومش بيأثر على النسخة النهائية."},
  {"h": "الأمر النهائي"},
  {"code": "import App from './App.jsx';\n\nexport default function Root() {\n  return <App />;\n}", "file": "Root.jsx"},
  {"h": "البناء للنشر"},
  {"p": "`npm run build` بتحط الملفات الجاهزة في مجلد `dist`، و`npm run preview` بتشغلها محلياً عشان تتأكد إنها شغالة زي الإنتاج."},
  {"tip": "شغّل المشروع وانت بتتعلم. كل مثال في الكورس تقدر تلصقه في `App.jsx` وتشوف نتيجته في نفس اللحظة."},
  {"warn": "لو ظهر خطأ في الطرفية عن `React` مش معرّف، اتأكد إنك بتستورد اللي بتستخدمه، أو إن نسخة React حديثة بتشتغل من غير استيراد صريح."}
 ],
 "quiz": [
  {"q": "إيه وظيفة Vite؟", "o": ["بتحفظ البيانات", "بتحوّل JSX وتشغّل سيرفر تطوير", "بتعمل تصميم", "بتختبر الكود"], "a": 1, "why": "أداة بناء وتطوير بتحوّل JSX وتحدّث المتصفح تلقائياً."},
  {"q": "فين نقطة بداية شجرة React؟", "o": ["index.html", "main.jsx", "App.css", "package.json"], "a": 1, "why": "main.jsx بيستدعي createRoot ويربط الشجرة بالصفحة."},
  {"q": "إيه اللي بيعمله npm run build؟", "o": ["بيشغّل سيرفر التطوير", "بيعمل ملفات جاهزة للنشر في dist", "بيحذف الملفات", "بيثبّت المكتبات"], "a": 1, "why": "البناء بيطلع نسخة محسّنة للنشر."}
 ]
},
{
 "id": 4, "phase": "أساسيات React", "min": 12, "video": "",
 "title": "قواعد JSX اللي بتوقف المبتدئين",
 "blocks": [
  {"p": "أغلب أخطاء أول أسبوع في React مش منطق، هي JSX. القواعد قليلة، ولو عرفتها بتوفر على نفسك ساعات."},
  {"h": "عنصر واحد بس"},
  {"p": "الدالة بترجع عنصر واحد. لو محتاج ترجّع أكتر من عنصر، غلّفهم في `<div>` أو في Fragment."},
  {"code": "function Header() {\n  return (\n    <>\n      <h1>المنصة</h1>\n      <p>كورسات برمجة بالعربي</p>\n    </>\n  );\n}", "file": "Header.jsx"},
  {"p": "`<>...</>` مش بتضيف عنصر في الصفحة، هي بس بتجمع العناصر عشان الـreturn يقبلهم."},
  {"h": "الوسوم الفاضية"},
  {"code": "function Divider() {\n  return (\n    <div className=\"row\">\n      <input type=\"text\" placeholder=\"اسمك\" />\n      <br />\n    </div>\n  );\n}", "file": "Divider.jsx"},
  {"h": "الشرط جوه JSX"},
  {"p": "مفيش `if` جوه JSX، لكن فيه تعبير شرطي `? :` و`&&`. والدوال العادية زي `map` شغالة عادي."},
  {"code": "function Note({ done, title }) {\n  return (\n    <li className={done ? 'is-done' : ''}>\n      {title} {done && <span>✓</span>}\n    </li>\n  );\n}", "file": "Note.jsx"},
  {"h": "التعليقات والمسافات"},
  {"code": "function Help() {\n  return (\n    <p>\n      {/* ده تعليق جوه JSX */}\n      اضغط على الزرار عشان تبدأ\n    </p>\n  );\n}", "file": "Help.jsx"},
  {"tip": "لو الأخطاء كترت، قسّم الـJSX لمكوّنات صغيرة. الملف الطويل بيخفي مكان الخطأ."},
  {"warn": "متنساش الأقواس حوالين الـreturn لو كتبته في سطر جديد. `return` لوحدها في سطر وبعده JSX بترجع `undefined`."}
 ],
 "quiz": [
  {"q": "إيه فايدة الـFragment <>؟", "o": ["بتضيف div", "بتجمع عناصر من غير عنصر إضافي في الصفحة", "بتسرّع العرض", "بتخزن الحالة"], "a": 1, "why": "بتسمح بترجيع أكتر من عنصر من غير حاوية حقيقية."},
  {"q": "إزاي تكتب شرط جوه JSX؟", "o": ["بـif كاملة", "بتعبير شرطي ? : أو &&", "بـfor", "بـswitch"], "a": 1, "why": "JSX بيقبل تعبيرات، والتعبير الشرطي تعبير."},
  {"q": "إيه اللي يحصل لو رجّعت عنصرين من غير حاوية؟", "o": ["بيشتغل عادي", "خطأ لأن الـreturn بيرجع عنصر واحد", "بيختفي واحد منهم", "بيتحولوا لـdiv"], "a": 1, "why": "المكوّن لازم يرجّع عنصر واحد."}
 ]
},
{
 "id": 5, "phase": "المكوّنات والخصائص", "min": 13, "video": "",
 "title": "الخصائص (props): تمرير البيانات للمكوّن",
 "blocks": [
  {"p": "المكوّن بلا خصائص زي دالة بلا معاملات: نفس الشكل كل مرة. الـprops هي الطريقة اللي بتدي بيها كل مكوّن بياناته."},
  {"h": "التمرير"},
  {"code": "function App() {\n  return (\n    <main>\n      <LessonCard title=\"المتغيرات\" minutes={12} level=\"مبتدئ\" />\n      <LessonCard title=\"الدوال\" minutes={14} level=\"متوسط\" />\n    </main>\n  );\n}", "file": "App.jsx"},
  {"h": "الاستقبال"},
  {"code": "function LessonCard({ title, minutes, level }) {\n  return (\n    <article className=\"card\">\n      <h3>{title}</h3>\n      <p>{minutes} دقيقة — {level}</p>\n    </article>\n  );\n}", "file": "LessonCard.jsx"},
  {"p": "التفكيك في المعامل (`{ title }`) بياخد القيم بالاسم. لو حبيت تستقبل الكائن كله، اكتب `props` واستخدم `props.title`."},
  {"h": "قيم افتراضية"},
  {"code": "function Badge({ text, tone = 'info' }) {\n  return <span className={'badge badge--' + tone}>{text}</span>;\n}", "file": "Badge.jsx"},
  {"p": "لو الخصيصة مش متمررة، القيمة الافتراضية بتشتغل. القيم الافتراضية بتخلي المكوّن يشتغل لوحده من غير ما كل مكان يستخدمه يبعت كل حاجة."},
  {"h": "props للقراءة بس"},
  {"p": "المكوّن ما بيعدلش الـprops اللي جواه. لو محتاج يغيّر قيمة، دي حالة (`state`) جوّاه، أو دالة بيستقبلها من الأب وبيناديها."},
  {"code": "function SaveButton({ onSave, label }) {\n  return (\n    <button type=\"button\" onClick={onSave}>\n      {label}\n    </button>\n  );\n}", "file": "SaveButton.jsx"},
  {"tip": "خلي الخصائص قليلة وواضحة. لو المكوّن بياخد عشرة props، غالباً بيعمل أكتر من شغلة وبيحتاج يتقسم."},
  {"warn": "متمررش كائن جديد في كل عرض لو مش محتاج: المكوّن هيعيد العرض كل مرة، وده بيأثر على الأداء في القوايم الكبيرة."}
 ],
 "quiz": [
  {"q": "إيه الـprops؟", "o": ["حالة داخلية", "بيانات بتتمرر من الأب للمكوّن", "ملف تنسيق", "دالة شبكة"], "a": 1, "why": "props مدخلات المكوّن من الأب."},
  {"q": "المكوّن يقدر يعدّل الـprops؟", "o": ["أيوه", "لأ، هي للقراءة بس", "لو كان object", "لو كان رقم"], "a": 1, "why": "تعديل props بيكسر اتجاه البيانات."},
  {"q": "إيه فايدة القيمة الافتراضية للخصيصة؟", "o": ["بتسرّع العرض", "بتخلي المكوّن يشتغل لو الخصيصة مش متمررة", "بتخزن القيمة", "بتلغي التحقق"], "a": 1, "why": "بتمنع قيم فاضية غير متوقعة."}
 ]
},
{
 "id": 6, "phase": "المكوّنات والخصائص", "min": 12, "video": "",
 "title": "children: مكوّن بياخد محتوى جواه",
 "blocks": [
  {"p": "لما بتكتب `<Card>نص</Card>`، النص ده بيوصل للمكوّن في خصيصة اسمها `children`. دي طريقة بناء مكوّنات مرنة بتتحط حوالين أي محتوى."},
  {"h": "الاستخدام"},
  {"code": "function App() {\n  return (\n    <Card title=\"ملاحظة\">\n      <p>الدرس الجاي فيه تمرين.</p>\n    </Card>\n  );\n}", "file": "App.jsx"},
  {"h": "المكوّن"},
  {"code": "function Card({ title, children }) {\n  return (\n    <section className=\"card\">\n      <h2 className=\"card__title\">{title}</h2>\n      <div className=\"card__body\">{children}</div>\n    </section>\n  );\n}", "file": "Card.jsx"},
  {"p": "`children` ممكن تكون نص، أو عنصر، أو أكتر من عنصر، أو حتى مكوّن كامل. المكوّن ما بيعرفش إيه جواه، وهو ده اللي بيخليه قابل لإعادة الاستخدام."},
  {"h": "أكتر من عنصر"},
  {"code": "function Layout({ children }) {\n  return <div className=\"layout\">{children}</div>;\n}\n\nfunction Page() {\n  return (\n    <Layout>\n      <h1>الكورسات</h1>\n      <p>اختار كورس وابدأ.</p>\n    </Layout>\n  );\n}", "file": "Layout.jsx"},
  {"h": "children كدالة"},
  {"p": "لو محتاج المكوّن يبعت بيانات للمحتوى اللي جواه، خلي `children` دالة بتاخد البيانات وبترجع JSX. النمط ده اسمه render prop."},
  {"code": "function Toggle({ children }) {\n  const [on, setOn] = useState(false);\n  return (\n    <div>\n      <button type=\"button\" onClick={() => setOn(!on)}>بدّل</button>\n      {children(on)}\n    </div>\n  );\n}", "file": "Toggle.jsx"},
  {"tip": "ابدأ بـ`children` قبل ما تفكر في خصائص كتير. أغلب المكوّنات العامة (Card، Modal، Layout) بتشتغل بـ`children` وبس."},
  {"warn": "`children` مش مصفوفة دايماً. لو محتاج تعدل عليهم، استخدم `Children.toArray(children)` من React."}
 ],
 "quiz": [
  {"q": "إيه children؟", "o": ["خصيصة فيها المحتوى اللي بين الوسمين", "حالة داخلية", "حدث", "ملف"], "a": 0, "why": "children بتحتوي المحتوى الممرر بين وسمي المكوّن."},
  {"q": "ليه children بتخلي المكوّن مرن؟", "o": ["لأنها أسرع", "لأن المكوّن مش محتاج يعرف المحتوى جواه", "لأنها بتخزن البيانات", "لأنها بتلغي props"], "a": 1, "why": "المكوّن بيغلف أي محتوى من غير معرفة تفاصيله."},
  {"q": "إيه فايدة children كدالة؟", "o": ["بتسرّع العرض", "بتبعت بيانات من المكوّن للمحتوى", "بتخزن الحالة", "بتلغي الأحداث"], "a": 1, "why": "نمط render prop بيمرر قيم للمحتوى."}
 ]
},
{
 "id": 7, "phase": "المكوّنات والخصائص", "min": 13, "video": "",
 "title": "العرض الشرطي: إظهار وإخفاء الأجزاء",
 "blocks": [
  {"p": "الواجهة بتعرض حاجات مختلفة حسب الحالة: تحميل، خطأ، بيانات، فاضي. JSX بيديك ثلاث طرق واضحة للتعامل مع الحالات دي."},
  {"h": "&& لإظهار شرطي"},
  {"code": "function Inbox({ messages }) {\n  return (\n    <div>\n      {messages.length > 0 && <p>عندك {messages.length} رسالة</p>}\n    </div>\n  );\n}", "file": "Inbox.jsx"},
  {"p": "لو الشرط `false`، React مش بتعرض حاجة. خد بالك من الأرقام: `0 && <p>` بتعرض `0`، لأن الصفر قيمة بتتعرض. اكتب الشرط بشكل منطقي: `messages.length > 0`."},
  {"h": "التعبير الثلاثي لاختيار واحد من اتنين"},
  {"code": "function Status({ online }) {\n  return (\n    <span className={online ? 'is-on' : 'is-off'}>\n      {online ? 'متصل' : 'غير متصل'}\n    </span>\n  );\n}", "file": "Status.jsx"},
  {"h": "الرجوع المبكر أنضف"},
  {"p": "لو الحالة مختلفة تماماً، ارجع من أول الدالة. الكود بعد كده بيبقى للحالة العادية بس، وده أسهل في القراءة من تداخل الشروط."},
  {"code": "function LessonView({ loading, error, lesson }) {\n  if (loading) return <p>بيتحمّل…</p>;\n  if (error) return <p role=\"alert\">حصل خطأ في التحميل.</p>;\n  if (!lesson) return <p>الدرس مش موجود.</p>;\n\n  return (\n    <article>\n      <h1>{lesson.title}</h1>\n      <p>{lesson.body}</p>\n    </article>\n  );\n}", "file": "LessonView.jsx"},
  {"h": "null مش دايماً صح"},
  {"p": "ترجيع `null` بيخفي المكوّن بس بيسيب مكانه في الشجرة. لو محتاج تخفي عنصر جوه قايمة، `null` مناسب. لو محتاج تمنع تحميل بيانات أصلاً، غيّر الشروط قبل النداء."},
  {"tip": "اكتب الحالات بالترتيب اللي المستخدم بيشوفها: تحميل، خطأ، فاضي، بيانات. الترتيب ده بيمنع نسيان حالة."},
  {"warn": "متستخدمش `&&` مع قيمة ممكن تكون صفر أو نص فاضي، لأنها بتظهر في الصفحة بدل ما تختفي."}
 ],
 "quiz": [
  {"q": "إيه اللي بيتعرض في JSX لما الشرط قبل && يكون صفر؟", "o": ["لا شيء", "الرقم 0", "خطأ", "p فاضي"], "a": 1, "why": "الصفر قيمة بتتعرض في JSX، فالشرط لازم يكون منطقي."},
  {"q": "إمتى نستخدم الرجوع المبكر؟", "o": ["لما الحالة مختلفة تماماً", "دايماً", "في القوايم بس", "مش بنستخدمه"], "a": 0, "why": "الرجوع المبكر بيخلي باقي الدالة للحالة العادية."},
  {"q": "إيه اللي يرجعه المكوّن لو رجّع null؟", "o": ["نص فاضي", "لا شيء، بس المكان بيفضل في الشجرة", "خطأ", "div فاضي"], "a": 1, "why": "null بتخفي العنصر من غير حذف موقعه."}
 ]
},
{
 "id": 8, "phase": "المكوّنات والخصائص", "min": 13, "video": "",
 "title": "عرض القوايم وkey",
 "blocks": [
  {"p": "أي قايمة في React بتتعرض بـ`map` وبترجع عنصر لكل عنصر في المصفوفة. وكل عنصر محتاج `key` فريد."},
  {"h": "الأساس"},
  {"code": "function LessonList({ lessons }) {\n  return (\n    <ul>\n      {lessons.map((lesson) => (\n        <li key={lesson.id}>{lesson.title}</li>\n      ))}\n    </ul>\n  );\n}", "file": "LessonList.jsx"},
  {"h": "ليه key"},
  {"p": "الـkey بتعرّف React بالعنصر عبر عمليات التحديث. لما القايمة تتغير، React بتقارن الـkeys وتعرف مين اتضاف ومين اتشال ومين اتحرك، فبتحدّث اللي اتغير بس."},
  {"h": "غلطة استخدام الفهرس"},
  {"code": "// غلط لما القايمة بتتغير ترتيب أو بتتحذف منها\n{items.map((item, index) => <li key={index}>{item.name}</li>)}", "file": "Wrong.jsx"},
  {"p": "لو استخدمت الفهرس كـkey مع حذف أو ترتيب، React بتحسب العناصر غلط، فبتلاقي قيم قديمة في الحقول أو حالة غلط. استخدم معرّف ثابت من البيانات."},
  {"h": "قايمة بمعرّف ثابت"},
  {"code": "function Notes({ notes, onDelete }) {\n  return (\n    <ul className=\"notes\">\n      {notes.map((note) => (\n        <li key={note.id}>\n          {note.text}\n          <button type=\"button\" onClick={() => onDelete(note.id)}>احذف</button>\n        </li>\n      ))}\n    </ul>\n  );\n}", "file": "Notes.jsx"},
  {"h": "حالة القايمة الفاضية"},
  {"code": "function Notes({ notes, onDelete }) {\n  if (!notes.length) return <p>مفيش ملاحظات لسه.</p>;\n  return <ul>{notes.map((n) => <li key={n.id}>{n.text}</li>)}</ul>;\n}", "file": "Notes.jsx"},
  {"tip": "لو البيانات جاية من السيرفر ومفيهاش معرّف، اعمله عند التحميل مرة واحدة. مينفعش تعمل `Math.random()` في العرض، لأن القيمة بتتغير كل مرة."},
  {"warn": "الـkey مش خصيصة بتوصل للمكوّن. لو محتاج القيمة جوه المكوّن، مررها كخصيصة تانية باسم تاني."}
 ],
 "quiz": [
  {"q": "إيه وظيفة key؟", "o": ["تنسيق العنصر", "تعريف العنصر عبر التحديثات", "ترتيب القايمة", "تحفظ الحالة"], "a": 1, "why": "React بتقارن الـkeys لتعرف التغييرات."},
  {"q": "إمتى يكون الفهرس key غلط؟", "o": ["دايماً", "لما القايمة بتتغير ترتيبها أو بتتحذف منها", "لما القايمة ثابتة", "لما البيانات كبيرة"], "a": 1, "why": "الفهرس بيتغير مع الحذف والترتيب فتتلخبط الحالة."},
  {"q": "لو مفيش معرّف في البيانات؟", "o": ["استخدم Math.random في العرض", "اعمل معرّف مرة عند التحميل", "استخدم النص نفسه", "استخدم الفهرس دايماً"], "a": 1, "why": "المعرّف لازم يكون ثابت عبر العرض."}
 ]
},
{
 "id": 9, "phase": "الحالة", "min": 13, "video": "",
 "title": "useState: أول حالة في مكوّنك",
 "blocks": [
  {"p": "الحالة هي بيانات المكوّن اللي بتتغير مع الاستخدام، ولما تتغير الواجهة بتتحدث لوحدها. `useState` هي الأداة الأساسية للحالة."},
  {"h": "الاستخدام"},
  {"code": "import { useState } from 'react';\n\nfunction Counter() {\n  const [count, setCount] = useState(0);\n\n  return (\n    <div>\n      <p>العدد: {count}</p>\n      <button type=\"button\" onClick={() => setCount(count + 1)}>زود</button>\n    </div>\n  );\n}", "file": "Counter.jsx"},
  {"p": "`useState(0)` بترجع قيمتين: القيمة الحالية، ودالة بتغيّرها. الدالة مش بتغيّر المتغير، هي بتطلب من React تعيد العرض بالقيمة الجديدة."},
  {"h": "ليه مش متغير عادي"},
  {"code": "// ده مش هيعيد العرض\nlet count = 0;\n\nfunction Broken() {\n  count += 1;\n  return <p>{count}</p>;\n}", "file": "Broken.jsx"},
  {"p": "المتغير العادي بيتغير في الذاكرة بس، وReact مش عارفة إن حاجة اتغيرت. الحالة بتخلي React تعرف وتعيد العرض."},
  {"h": "أكتر من حالة"},
  {"code": "function Form() {\n  const [name, setName] = useState('');\n  const [agree, setAgree] = useState(false);\n\n  return (\n    <form>\n      <input value={name} onChange={(e) => setName(e.target.value)} />\n      <label>\n        <input type=\"checkbox\" checked={agree} onChange={(e) => setAgree(e.target.checked)} />\n        موافق\n      </label>\n      <p>{name} — {agree ? 'موافق' : 'مش موافق'}</p>\n    </form>\n  );\n}", "file": "Form.jsx"},
  {"h": "الحالة مش بتتخزن بين الصفحات"},
  {"p": "الحالة بتفضل طول ما المكوّن موجود في الصفحة. لو عملت تحديث للصفحة، الحالة بترجع لقيمتها الابتدائية، لأنها في الذاكرة مش في تخزين."},
  {"tip": "ابدأ بأقل عدد حالات. أي قيمة تقدر تحسبها من حالة تانية، احسبها في العرض ومتخزنهاش، عشان مايحصلش تعارض بين نسختين."},
  {"warn": "متستخدمش `useState` جوه شروط أو حلقات. الـhooks لازم تتنادى بنفس الترتيب في كل عرض."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه useState؟", "o": ["قيمة واحدة", "القيمة الحالية ودالة لتغييرها", "كائن props", "عنصر DOM"], "a": 1, "why": "مصفوفة فيها القيمة وsetter."},
  {"q": "ليه متغير عادي مش كفاية؟", "o": ["أبطأ", "React مش هتعرف إنه اتغير فمش هتعيد العرض", "بيختفي", "مش بيشتغل في JSX"], "a": 1, "why": "تغيير المتغير مش بيوصل لـReact."},
  {"q": "فين بتنحفظ الحالة؟", "o": ["في localStorage", "في ذاكرة المكوّن طول وجوده", "على السيرفر", "في الكوكيز"], "a": 1, "why": "الحالة في الذاكرة وبتضيع مع تحديث الصفحة."}
 ]
},
{
 "id": 10, "phase": "الحالة", "min": 13, "video": "",
 "title": "الحالة والأحداث: زرار بيعمل حاجة",
 "blocks": [
  {"p": "الحالة لوحدها مش كفاية، محتاج حدث يغيّرها. في React بتربط الحدث بدالة، والدالة بتحدّث الحالة، والعرض بيتحدث تلقائياً."},
  {"h": "حدث مع دالة"},
  {"code": "function Like() {\n  const [liked, setLiked] = useState(false);\n\n  function toggle() {\n    setLiked(!liked);\n  }\n\n  return (\n    <button type=\"button\" onClick={toggle}>\n      {liked ? 'أعجبني ✓' : 'أعجبني'}\n    </button>\n  );\n}", "file": "Like.jsx"},
  {"p": "`onClick={toggle}` بتمرر الدالة نفسها. `onClick={toggle()}` بتنفذها وقت العرض وده غلط شائع."},
  {"h": "تمرير قيمة للدالة"},
  {"code": "function List({ items, onPick }) {\n  return (\n    <ul>\n      {items.map((item) => (\n        <li key={item.id}>\n          <button type=\"button\" onClick={() => onPick(item.id)}>{item.title}</button>\n        </li>\n      ))}\n    </ul>\n  );\n}", "file": "List.jsx"},
  {"p": "لما تحتاج تمرر قيمة، غلّف النداء في دالة سهمية. كده الدالة بتتنفذ عند الكليك مش عند العرض."},
  {"h": "الأحداث المتاحة"},
  {"list": ["`onClick` للضغط، و`onSubmit` للفورم.", "`onChange` للإدخال، و`onFocus` و`onBlur` للتركيز.", "`onKeyDown` للكيبورد، و`onMouseEnter` للمرور بالماوس."]},
  {"h": "منع السلوك الافتراضي"},
  {"code": "function Search({ onSearch }) {\n  const [term, setTerm] = useState('');\n\n  function submit(e) {\n    e.preventDefault();\n    onSearch(term);\n  }\n\n  return (\n    <form onSubmit={submit}>\n      <input value={term} onChange={(e) => setTerm(e.target.value)} />\n      <button type=\"submit\">ابحث</button>\n    </form>\n  );\n}", "file": "Search.jsx"},
  {"tip": "خلي الدالة اللي بتغيّر الحالة صغيرة وباسم واضح (`toggle`, `submit`, `remove`). لو الدالة بقت طويلة، قسّمها."},
  {"warn": "`onSubmit` بيتنادى حتى لو ضغطت Enter. متعتمدش على زرار الإرسال لوحده، وحط المنطق في دالة الفورم."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين onClick={toggle} وonClick={toggle()}؟", "o": ["مفيش فرق", "التانية بتنفذ الدالة وقت العرض", "الأولى غلط", "التانية أسرع"], "a": 1, "why": "الأقواس بتنفذ الدالة فوراً بدل تمريرها كمرجع."},
  {"q": "إزاي تمرر قيمة للدالة في الحدث؟", "o": ["onClick={fn(id)}", "onClick={() => fn(id)}", "onClick={id}", "onClick=fn"], "a": 1, "why": "الدالة السهمية بتأجل التنفيذ لحد الحدث."},
  {"q": "إيه فايدة preventDefault في الفورم؟", "o": ["بتمنع إعادة تحميل الصفحة", "بتخزن البيانات", "بتلغي الحالة", "بتغيّر الرابط"], "a": 0, "why": "الفورم الافتراضي بيعيد تحميل الصفحة، والحدث بيتعامل مع البيانات بدلاً منها."}
 ]
}
]

EX = {
 1: {
  'brief': 'اكتب مكوّن اسمه Welcome بيرجع div فيه h1 بالنص «أهلاً بيك» وp بالنص «ابدأ من الدرس الأول»، وصدّره بـexport default.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Welcome() {\n      return (\n        <div className="welcome">\n          <h1>أهلاً بيك</h1>\n          <p>ابدأ من الدرس الأول.</p>\n        </div>\n      );\n    }\n\n    export default Welcome;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مكوّن Welcome', 'js': "return /function\\s+Welcome|const\\s+Welcome/.test(code);"},
    {'t': 'بيرجع h1 وp', 'js': "return /<h1>/.test(code)&&/<p>/.test(code);"},
    {'t': 'مصدّر بـexport default', 'js': "return /export\\s+default\\s+Welcome/.test(code);"},
  ]},
 2: {
  'brief': 'اكتب مكوّن LessonCard بياخد title وminutes من props وبيرجع article كلاسه card فيه h3 بالعنوان وp بعدد الدقائق مضروبة في ٦٠.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function LessonCard({ title, minutes }) {\n      return (\n        <article className="card">\n          <h3>{title}</h3>\n          <p>{minutes * 60} ثانية</p>\n        </article>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مكوّن LessonCard', 'js': "return /function\\s+LessonCard|const\\s+LessonCard/.test(code);"},
    {'t': 'بيستخدم className مش class', 'js': "return /className=\"card\"/.test(code)&&!/class=\"card\"/.test(code);"},
    {'t': 'فيه تعبير حسابي جوه JSX', 'js': "return /\\{\\s*minutes\\s*\\*\\s*60\\s*\\}/.test(code);"},
  ]},
 3: {
  'brief': 'اكتب ملف main.jsx: استورد createRoot وStrictMode وApp، واعمل root على العنصر #root واعرض <App /> جوه StrictMode.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { StrictMode } from \'react\';\n    import { createRoot } from \'react-dom/client\';\n    import App from \'./App.jsx\';\n\n    createRoot(document.getElementById(\'root\')).render(\n      <StrictMode>\n        <App />\n      </StrictMode>\n    );\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه createRoot على #root', 'js': "return /createRoot\\(document\\.getElementById\\('root'\\)\\)/.test(code);"},
    {'t': 'بيعرض App', 'js': "return /<App\\s*\\/>/.test(code);"},
    {'t': 'فيه StrictMode', 'js': "return /<StrictMode>/.test(code);"},
  ]},
 4: {
  'brief': 'اكتب مكوّن Header بيرجع Fragment فيه h1 وp، وزرار بيعرض ✓ لما done تبقى true باستخدام &&.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Header({ done }) {\n      return (\n        <>\n          <h1>المنصة</h1>\n          <p>كورسات برمجة بالعربي</p>\n          {done && <span>✓</span>}\n        </>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه Fragment', 'js': "return /<>[\\s\\S]*<\\/>/.test(code);"},
    {'t': 'فيه h1 وp جوه الـFragment', 'js': "return /<h1>/.test(code)&&/<p>/.test(code);"},
    {'t': 'بيستخدم && للعرض الشرطي', 'js': "return /\\{\\s*done\\s*&&\\s*<span>/.test(code);"},
  ]},
 5: {
  'brief': 'اكتب مكوّن Badge بياخد text وtone بقيمة افتراضية info، وبيرجع span كلاسه badge badge--tone.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Badge({ text, tone = \'info\' }) {\n      return <span className={\'badge badge--\' + tone}>{text}</span>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قيمة افتراضية للـtone', 'js': "return /tone\\s*=\\s*'info'/.test(code);"},
    {'t': 'الكلاس بيتبني من tone', 'js': "return /badge--'\\s*\\+\\s*tone|badge--\\$\\{tone\\}/.test(code);"},
    {'t': 'بيرجع span فيه text', 'js': "return /<span/.test(code)&&/\\{text\\}/.test(code);"},
  ]},
 6: {
  'brief': 'اكتب مكوّن Card بياخد title وchildren، وبيرجع section فيه h2 بالعنوان وdiv كلاسه card__body جواه children.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Card({ title, children }) {\n      return (\n        <section className="card">\n          <h2>{title}</h2>\n          <div className="card__body">{children}</div>\n        </section>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بياخد children', 'js': "return /\\{\\s*title\\s*,\\s*children\\s*\\}/.test(code);"},
    {'t': 'بيعرض children جوه div', 'js': "return /card__body\">\\s*\\{children\\}/.test(code);"},
    {'t': 'فيه section وh2', 'js': "return /<section/.test(code)&&/<h2>/.test(code);"},
  ]},
 7: {
  'brief': 'اكتب مكوّن LessonView بياخد loading وerror وlesson: لو loading بيرجع p فيه «بيتحمّل»، لو error بيرجع p فيه role="alert"، ولو lesson فاضي بيرجع رسالة، وإلا يعرض h1 بالعنوان.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function LessonView({ loading, error, lesson }) {\n      if (loading) return <p>بيتحمّل…</p>;\n      if (error) return <p role="alert">حصل خطأ في التحميل.</p>;\n      if (!lesson) return <p>الدرس مش موجود.</p>;\n\n      return <h1>{lesson.title}</h1>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه رجوع مبكر للتحميل', 'js': "return /if\\s*\\(\\s*loading\\s*\\)\\s*return/.test(code);"},
    {'t': 'فيه role="alert" للخطأ', 'js': "return /role=\"alert\"/.test(code);"},
    {'t': 'بيتحقق من lesson فاضي', 'js': "return /!lesson/.test(code);"},
  ]},
 8: {
  'brief': 'اكتب مكوّن Notes بيعرض قايمة ul من notes بـmap، وكل li ليه key={note.id} وزرار بيبعت id لـonDelete، ولو القايمة فاضية يعرض رسالة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Notes({ notes, onDelete }) {\n      if (!notes.length) return <p>مفيش ملاحظات لسه.</p>;\n\n      return (\n        <ul>\n          {notes.map((note) => (\n            <li key={note.id}>\n              {note.text}\n              <button type="button" onClick={() => onDelete(note.id)}>احذف</button>\n            </li>\n          ))}\n        </ul>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيستخدم map على notes', 'js': "return /notes\\.map\\(/.test(code);"},
    {'t': 'فيه key من note.id', 'js': "return /key=\\{note\\.id\\}/.test(code);"},
    {'t': 'فيه حالة قايمة فاضية', 'js': "return /!notes\\.length|notes\\.length\\s*===\\s*0/.test(code);"},
  ]},
 9: {
  'brief': 'اكتب مكوّن Counter بيستخدم useState(0)، وبيعرض العدد في p وزرار بيزوده بـ1 عند الكليك.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function Counter() {\n      const [count, setCount] = useState(0);\n\n      return (\n        <div>\n          <p>العدد: {count}</p>\n          <button type="button" onClick={() => setCount(count + 1)}>زود</button>\n        </div>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه useState بقيمة ابتدائية 0', 'js': "return /useState\\(0\\)/.test(code);"},
    {'t': 'فيه تفكيك للقيمة والدالة', 'js': "return /const\\s*\\[\\s*count\\s*,\\s*setCount\\s*\\]/.test(code);"},
    {'t': 'الزرار بيزود العدد', 'js': "return /setCount\\(count\\s*\\+\\s*1\\)/.test(code);"},
  ]},
 10: {
  'brief': 'اكتب مكوّن Like بيستخدم حالة liked، وزرار onClick بيده دالة toggle بتقلب الحالة، والنص بيتغير بين «أعجبني» و«أعجبني ✓».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function Like() {\n      const [liked, setLiked] = useState(false);\n\n      function toggle() {\n        setLiked(!liked);\n      }\n\n      return (\n        <button type="button" onClick={toggle}>\n          {liked ? \'أعجبني ✓\' : \'أعجبني\'}\n        </button>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه حالة liked', 'js': "return /useState\\(false\\)/.test(code);"},
    {'t': 'فيه دالة toggle بتقلب الحالة', 'js': "return /function\\s+toggle|const\\s+toggle/.test(code)&&/setLiked\\(!liked\\)/.test(code);"},
    {'t': 'onClick بياخد مرجع الدالة مش نداء', 'js': "return /onClick=\\{toggle\\}/.test(code);"},
  ]},
}
