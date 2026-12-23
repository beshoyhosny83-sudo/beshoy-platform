# -*- coding: utf-8 -*-
# كورس React — الدروس 31 إلى 40

LESSONS = [
{
 "id": 31, "phase": "التوجيه", "min": 13, "video": "",
 "title": "حماية المسارات: صفحات لأصحاب الحساب",
 "blocks": [
  {"p": "بعض الصفحات مش للكل: لوحة الطالب، الشهادة، إعدادات الحساب. الحماية في React بتبقى مكوّن بيفحص الجلسة ويقرر يعرض الصفحة أو يحوّل."},
  {"h": "مكوّن الحماية"},
  {"code": "import { Navigate, useLocation } from 'react-router-dom';\n\nfunction RequireAuth({ user, children }) {\n  const location = useLocation();\n\n  if (!user) {\n    return <Navigate to=\"/login\" state={{ from: location.pathname }} replace />;\n  }\n  return children;\n}", "file": "RequireAuth.jsx"},
  {"h": "الاستخدام"},
  {"code": "<Routes>\n  <Route path=\"/login\" element={<Login />} />\n  <Route\n    path=\"/dashboard\"\n    element={\n      <RequireAuth user={user}>\n        <Dashboard />\n      </RequireAuth>\n    }\n  />\n</Routes>", "file": "App.jsx"},
  {"p": "`replace` بتمنع الرجوع للصفحة المحمية في التاريخ. و`state={{ from }}` بتخلي صفحة الدخول تعرف ترجّع المستخدم لفين بعد النجاح."},
  {"h": "الرجوع بعد الدخول"},
  {"code": "const location = useLocation();\nconst from = location.state?.from || '/';\nnavigate(from, { replace: true });", "file": "Login.jsx"},
  {"h": "الحماية الحقيقية"},
  {"p": "الحماية في المتصفح تجربة استخدام بس. أي بيانات حساسة لازم السيرفر يمنعها، لأن المستخدم يقدر يعدّل الكود في متصفحه. الشهادة في المنصة مثلاً بتتولد على السيرفر بعد التحقق من النتيجة."},
  {"tip": "خلي حالة المستخدم في Context مرة واحدة، واستخدم `useUser()` في مكوّن الحماية. كده كل المسارات بتقرأ من نفس المصدر."},
  {"warn": "متخزّنش توكن الدخول في `localStorage` لو فيه بديل آمن زي كوكي HttpOnly. أي سكربت في الصفحة يقدر يقرا التخزين المحلي."}
 ],
 "quiz": [
  {"q": "إيه وظيفة Navigate في مكوّن الحماية؟", "o": ["بتحوّل المستخدم لصفحة تانية", "بتخزن الحالة", "بتجيب بيانات", "بتلغي المسار"], "a": 0, "why": "بتحوّل غير المسجل لصفحة الدخول."},
  {"q": "إيه فايدة state={{ from }}؟", "o": ["بتحفظ مكان الرجوع بعد الدخول", "بتخزن التوكن", "بتلغي التنقل", "بتحدّث الصفحة"], "a": 0, "why": "بترجّع المستخدم للصفحة اللي كان عايزها."},
  {"q": "الحماية في المتصفح كفاية؟", "o": ["أيوه", "لأ، السيرفر لازم يمنع البيانات الحساسة", "بس في الموبايل", "لو استخدمنا Context"], "a": 1, "why": "كود المتصفح قابل للتعديل."}
 ]
},
{
 "id": 32, "phase": "التوجيه", "min": 12, "video": "",
 "title": "تفاصيل التنقل اللي بتفرق",
 "blocks": [
  {"p": "التنقل في تطبيق صفحة واحدة بيسيب المستخدم في نص الصفحة، ومش بيحدّث العنوان. التفاصيل الصغيرة دي بتخلي التطبيق حاسس إنه موقع حقيقي."},
  {"h": "الرجوع لأول الصفحة"},
  {"code": "import { useEffect } from 'react';\nimport { useLocation } from 'react-router-dom';\n\nfunction ScrollToTop() {\n  const { pathname } = useLocation();\n\n  useEffect(() => {\n    window.scrollTo(0, 0);\n  }, [pathname]);\n\n  return null;\n}", "file": "ScrollToTop.jsx"},
  {"h": "عنوان الصفحة"},
  {"code": "function useTitle(title) {\n  useEffect(() => {\n    document.title = title;\n  }, [title]);\n}", "file": "useTitle.js"},
  {"p": "العنوان بيظهر في تاب المتصفح وفي نتائج البحث وفي المشاركة. صفحة من غير عنوان مميز بتضيع."},
  {"h": "صفحة تحميل أثناء التنقل"},
  {"code": "const Courses = lazy(() => import('./pages/Courses.jsx'));\n\n<Suspense fallback={<PageLoader />}>\n  <Routes>...</Routes>\n</Suspense>", "file": "App.jsx"},
  {"h": "الرجوع للخلف"},
  {"code": "const navigate = useNavigate();\n<button type=\"button\" onClick={() => navigate(-1)}>رجوع</button>", "file": "Back.jsx"},
  {"p": "`navigate(-1)` بترجّع خطوة في التاريخ زي زرار المتصفح. مفيدة في صفحات التفاصيل اللي جاية من قايمة."},
  {"tip": "حط `ScrollToTop` مرة واحدة جوه الراوتر. أي مسار جديد هياخد السلوك ده تلقائياً من غير كود إضافي."},
  {"warn": "لو بتستخدم تمرير داخلي (anchor) في نفس الصفحة، `scrollTo(0, 0)` على كل تنقل ممكن يقطع تجربة المستخدم. خلي التمرير مشروط بتغيّر المسار نفسه."}
 ],
 "quiz": [
  {"q": "ليه بنرجّع التمرير لأول الصفحة عند التنقل؟", "o": ["لتحسين الشكل", "لأن التنقل مش بيحمّل صفحة جديدة فبيحتفظ بالتمرير", "لتوفير الذاكرة", "لأن المتصفح بيطلب كده"], "a": 1, "why": "الصفحة الواحدة بتحتفظ بموضع التمرير."},
  {"q": "إيه اللي بيعمله document.title؟", "o": ["بيغيّر عنوان تاب المتصفح", "بيغيّر عنوان الصفحة الداخلي", "بيحفظ الصفحة", "بيحدّث الرابط"], "a": 0, "why": "عنوان التاب بيظهر في البحث والمشاركة."},
  {"q": "إيه فايدة navigate(-1)؟", "o": ["بترجع خطوة في التاريخ", "بتقفل الصفحة", "بتعمل تحديث", "بتحفظ المسار"], "a": 0, "why": "زي زرار الرجوع في المتصفح."}
 ]
},
{
 "id": 33, "phase": "الأنماط والوصولية", "min": 13, "video": "",
 "title": "التنسيق في React: كلاس وملفات وأنماط داخلية",
 "blocks": [
  {"p": "React مش بتغيّر CSS، لكنها بتغيّر طريقة توصيل الكلاسات. الأشهر: ملف CSS عادي بكلاسات، أو CSS Modules بأسماء محلية، أو تنسيق داخلي لحالة ديناميكية."},
  {"h": "كلاسات عادية"},
  {"code": "import './Card.css';\n\nfunction Card({ children }) {\n  return <div className=\"card\">{children}</div>;\n}", "file": "Card.jsx"},
  {"h": "CSS Modules"},
  {"code": "import styles from './Card.module.css';\n\nfunction Card({ children }) {\n  return <div className={styles.card}>{children}</div>;\n}", "file": "Card.jsx"},
  {"p": "الـModules بتعمل أسماء كلاسات فريدة، فمفيش تعارض بين مكوّنات مختلفة. مفيدة في المشاريع الكبيرة اللي فيها ناس كتير."},
  {"h": "كلاس حسب الحالة"},
  {"code": "function Button({ variant = 'primary', loading }) {\n  const classes = ['btn', 'btn--' + variant];\n  if (loading) classes.push('is-loading');\n\n  return (\n    <button type=\"button\" className={classes.join(' ')} disabled={loading}>\n      احفظ\n    </button>\n  );\n}", "file": "Button.jsx"},
  {"h": "تنسيق داخلي"},
  {"code": "function Progress({ value }) {\n  return (\n    <div className=\"bar\">\n      <div className=\"bar__fill\" style={{ width: value + '%' }} />\n    </div>\n  );\n}", "file": "Progress.jsx"},
  {"p": "التنسيق الداخلي مناسب للقيم المحسوبة من البيانات زي العرض أو اللون. أما التنسيق الثابت فمكانه في ملف CSS، عشان يبقى قابل للتعديل والحذف."},
  {"h": "ترتيب الأولويات"},
  {"p": "التنسيق الداخلي أقوى من الكلاس، وده بيخلي التعديل من الـCSS صعب. متستخدمهوش إلا للقيم اللي بتتحسب فعلاً من الحالة."},
  {"tip": "خلي كل مكوّن وملف تنسيقه جنب بعض. لما تلاقي نفسك بتدور على كلاس في ملف تاني، التقسيم محتاج مراجعة."},
  {"warn": "`class` مش هتشتغل في JSX، لازم `className`. ولو بتبني سلسلة كلاسات، استخدم مصفوفة و`join(' ')` عشان مايبقاش فيه مسافات زيادة."}
 ],
 "quiz": [
  {"q": "إيه فايدة CSS Modules؟", "o": ["أسماء كلاسات فريدة تمنع التعارض", "بتسرّع التحميل", "بتلغي CSS", "بتخزن الحالة"], "a": 0, "why": "كلاس المكوّن مش بيتعارض مع غيره."},
  {"q": "إمتى نستخدم التنسيق الداخلي؟", "o": ["لكل تنسيق", "للقيم المحسوبة من البيانات", "مش بنستخدمه", "في الموبايل بس"], "a": 1, "why": "القيم الديناميكية زي العرض أو اللون."},
  {"q": "ليه نستخدم className مش class؟", "o": ["لأن class كلمة محجوزة في JS", "لأنه أسرع", "لأنه أوضح", "لأن CSS مش بتقبل class"], "a": 0, "why": "JSX بيستخدم className لتجنب التعارض مع الكلمة المحجوزة."}
 ]
},
{
 "id": 34, "phase": "الأنماط والوصولية", "min": 13, "video": "",
 "title": "مكوّنات قابلة لإعادة الاستخدام",
 "blocks": [
  {"p": "المكوّن الجيد بيعمل حاجة واحدة، وبيتقبل الاختلاف في الشكل والسلوك من برّه. المكوّن اللي بيتعدل كل مرة بيتقسم مش بيتحسن."},
  {"h": "الخصائص كبدائل"},
  {"code": "function Button({ variant = 'primary', size = 'md', loading = false, children, ...rest }) {\n  return (\n    <button\n      type=\"button\"\n      className={'btn btn--' + variant + ' btn--' + size}\n      disabled={loading || rest.disabled}\n      {...rest}\n    >\n      {loading ? 'بيتحمّل…' : children}\n    </button>\n  );\n}", "file": "Button.jsx"},
  {"p": "`...rest` بيمرر أي خصيصة تانية زي `onClick` و`aria-label`. كده المكوّن بيشتغل في كل الحالات من غير ما تضيف خصيصة لكل استخدام."},
  {"h": "الاستخدام"},
  {"code": "<Button>احفظ</Button>\n<Button variant=\"danger\" onClick={remove}>احذف</Button>\n<Button size=\"sm\" loading>بيتحمّل</Button>", "file": "App.jsx"},
  {"h": "تمرير الكلاس من برّه"},
  {"code": "function Tag({ className = '', children }) {\n  return <span className={'tag ' + className}>{children}</span>;\n}", "file": "Tag.jsx"},
  {"p": "قبول `className` بيخلي المستخدم يعدّل التنسيق من غير ما تعدّل المكوّن. نفس الفكرة في `style` لو محتاج."},
  {"h": "علامات إن المكوّن محتاج تقسيم"},
  {"list": ["بياخد أكتر من ٨ خصائص.", "فيه شروط بتغيّر الشكل كله.", "بيستخدم في مكانين بسلوك مختلف تماماً."]},
  {"tip": "ابدأ بمكوّن بسيط، وزود خصائص لما الاستخدام الحقيقي يطلب. الخصائص اللي بتتضاف قبل الحاجة بتفضل مش مستخدمة وبتعقّد الكود."},
  {"warn": "متستخدمش `{...rest}` قبل `className` و`onClick` لو عايز تمنع المستخدم من استبدالهم. الترتيب بيحدد مين بيكسب."}
 ],
 "quiz": [
  {"q": "إيه فايدة ...rest؟", "o": ["بيمرر الخصائص الزيادة للعنصر", "بيحذف الخصائص", "بيخزن الحالة", "بيغيّر الشكل"], "a": 0, "why": "المكوّن بيقبل أي خصيصة من غير تعريف كل واحدة."},
  {"q": "إمتى نقسم المكوّن؟", "o": ["لما يبقى فيه شروط كتير أو خصائص كتير", "لما يكبر ملف CSS", "لما يبقى فيه صورة", "مش بنقسمه"], "a": 0, "why": "التعقيد الزيادة علامة على الحاجة للتقسيم."},
  {"q": "ليه نقبل className كخصيصة؟", "o": ["لتعديل التنسيق من برّه", "لأنه إجباري", "للسرعة", "لأن CSS Modules بيطلب كده"], "a": 0, "why": "بيدي مرونة في التنسيق بدون تعديل المكوّن."}
 ]
},
{
 "id": 35, "phase": "الأنماط والوصولية", "min": 13, "video": "",
 "title": "الوصولية في React: كيبورد وقارئ شاشة",
 "blocks": [
  {"p": "الوصولية مش إضافة في الآخر، هي جزء من المكوّن. لو المكوّن مش بيتستخدم بالكيبورد، فيه ناس مش هتقدر تستخدمه أصلاً."},
  {"h": "استخدم العنصر الصح"},
  {"code": "// غلط\n<div className=\"btn\" onClick={save}>احفظ</div>\n\n// صح\n<button type=\"button\" onClick={save}>احفظ</button>", "file": "Save.jsx"},
  {"p": "`button` بياخد التركيز والكيبورد ودور العنصر من المتصفح. `div` بيديك شكل بس، ولازم تضيف كل حاجة بنفسك."},
  {"h": "التسميات"},
  {"code": "function Search() {\n  return (\n    <form role=\"search\">\n      <label htmlFor=\"q\">ابحث في الدروس</label>\n      <input id=\"q\" type=\"search\" name=\"q\" />\n      <button type=\"submit\">ابحث</button>\n    </form>\n  );\n}", "file": "Search.jsx"},
  {"p": "الـlabel مربوط بالحقل بـ`htmlFor` و`id`. لو التصميم مش بيسمح بـlabel ظاهر، استخدم `aria-label` على الحقل نفسه."},
  {"h": "حالة العنصر"},
  {"code": "<button type=\"button\" aria-expanded={open} aria-controls=\"menu\">القائمة</button>\n<ul id=\"menu\" hidden={!open}>\n  <li>الرئيسية</li>\n</ul>", "file": "Menu.jsx"},
  {"h": "التركيز في المودال"},
  {"code": "useEffect(() => {\n  if (!open) return;\n  firstFieldRef.current?.focus();\n\n  function onKey(e) {\n    if (e.key === 'Escape') onClose();\n  }\n  window.addEventListener('keydown', onKey);\n  return () => window.removeEventListener('keydown', onKey);\n}, [open, onClose]);", "file": "Modal.jsx"},
  {"p": "المودال لازم يعمل focus جواه عند الفتح، ويقفل بـEsc، ويرجّع التركيز للزرار اللي فتحه عند الإغلاق. من غير ده، مستخدم الكيبورد بيضيع في الصفحة."},
  {"tip": "جرّب صفحتك بالكيبورد لوحده: Tab لكل حاجة، Enter وSpace للتفعيل، Esc للإغلاق. أي حاجة مش شغالة كده، مش جاهزة."},
  {"warn": "متشيلش إطار التركيز (`outline: none`) من غير بديل واضح. مستخدم الكيبورد مش هيعرف هو فين في الصفحة."}
 ],
 "quiz": [
  {"q": "ليه نستخدم button بدل div للزرار؟", "o": ["لأنه أوضح", "لأنه بياخد التركيز والكيبورد والدور تلقائياً", "لأنه أسرع", "لأن CSS بتقبل button بس"], "a": 1, "why": "العنصر الصح بيدي سلوك الوصولية من المتصفح."},
  {"q": "إزاي نربط label بحقل؟", "o": ["بـhtmlFor وid", "بالترتيب بس", "بـclassName", "مش محتاج ربط"], "a": 0, "why": "الربط بيخلي الضغط على التسمية يفعّل الحقل وقارئ الشاشة يقراها."},
  {"q": "إيه اللي لازم يعمله المودال عند الفتح؟", "o": ["ينقل التركيز جواه", "يعمل reload", "يقفل الصفحة", "يمسح الحالة"], "a": 0, "why": "التركيز جوه المودال بيمنع ضياع مستخدم الكيبورد."}
 ]
},
{
 "id": 36, "phase": "الأنماط والوصولية", "min": 13, "video": "",
 "title": "الأخطاء: Error Boundary وشبكة الأمان",
 "blocks": [
  {"p": "خطأ في العرض بيوقّع الشجرة كلها، والمستخدم بيشوف صفحة بيضا. Error Boundary بتمسك الخطأ وبتعرض بديل مفهوم."},
  {"h": "مكوّن الحدود"},
  {"code": "import { Component } from 'react';\n\nclass ErrorBoundary extends Component {\n  state = { hasError: false };\n\n  static getDerivedStateFromError() {\n    return { hasError: true };\n  }\n\n  componentDidCatch(error, info) {\n    console.error('خطأ في العرض', error, info);\n  }\n\n  render() {\n    if (this.state.hasError) {\n      return <p role=\"alert\">حصل خطأ غير متوقع. جرّب تحديث الصفحة.</p>;\n    }\n    return this.props.children;\n  }\n}", "file": "ErrorBoundary.jsx"},
  {"p": "لسه كلاس، لأن React مش بتوفر نسخة hooks للحدود. المكوّن ده الوحيد اللي بيفضل كلاس في أغلب المشاريع."},
  {"h": "الاستخدام"},
  {"code": "<ErrorBoundary>\n  <LessonContent lesson={lesson} />\n</ErrorBoundary>", "file": "App.jsx"},
  {"h": "اللي الحدود مش بتمسكه"},
  {"list": ["أخطاء الأحداث (لازم try/catch جوه الدالة).", "أخطاء طلبات الشبكة غير المعالجة (لازم catch).", "أخطاء في السيرفر (مش بتوصل للمتصفح)."]},
  {"h": "التعامل مع أخطاء الطلبات"},
  {"code": "async function load() {\n  try {\n    const res = await fetch('/api/lessons');\n    if (!res.ok) throw new Error('فشل');\n    setData(await res.json());\n  } catch (e) {\n    setError('مش قادرين نجيب البيانات');\n  }\n}", "file": "load.js"},
  {"tip": "حط Error Boundary حوالين الأجزاء الكبيرة (صفحة، محرر، مودال) مش حوالين كل عنصر. كده خطأ في جزء مش بيوقّع الصفحة كلها."},
  {"warn": "الخطأ في التطوير بيظهر كشاشة حمرا واضحة، وده مقصود. في الإنتاج الحدود هي اللي بتشتغل، فاختبرها قبل النشر."}
 ],
 "quiz": [
  {"q": "إيه اللي بتمسكه Error Boundary؟", "o": ["أخطاء العرض في المكوّنات", "أخطاء الشبكة", "أخطاء الأحداث", "أخطاء السيرفر"], "a": 0, "why": "بتمسك الأخطاء اللي بتحصل أثناء حساب الشكل."},
  {"q": "ليه Error Boundary كلاس؟", "o": ["لأن React مش بتوفر نسخة hooks للحدود", "لأن الكلاس أسرع", "لأنها أقدم", "لأن الـhooks مش شغالة"], "a": 0, "why": "مفيش hook مكافئ للحدود."},
  {"q": "أخطاء الأحداث بتتمسك فين؟", "o": ["try/catch جوه الدالة", "Error Boundary", "المتصفح", "مش بتتمسك"], "a": 0, "why": "الحدود مش بتغطي أخطاء الأحداث."}
 ]
},
{
 "id": 37, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: قايمة مهام بـReact",
 "blocks": [
  {"p": "المشروع ده بيجمع الحالة والقوايم والفورم والتصفية في تطبيق واحد صغير كامل: إضافة، إتمام، حذف، فلترة، وعدّاد."},
  {"h": "الحالة"},
  {"code": "const [tasks, setTasks] = useState([]);\nconst [filter, setFilter] = useState('all');\n\nconst visible = tasks.filter((t) => {\n  if (filter === 'open') return !t.done;\n  if (filter === 'done') return t.done;\n  return true;\n});", "file": "Tasks.jsx"},
  {"p": "القايمة المعروضة بتتحسب من الحالة، مش متخزنة في حالة تانية. كده مستحيل تختلف عن البيانات الأصلية."},
  {"h": "الإضافة"},
  {"code": "const [text, setText] = useState('');\n\nfunction add(e) {\n  e.preventDefault();\n  const value = text.trim();\n  if (!value) return;\n  setTasks((list) => [...list, { id: crypto.randomUUID(), text: value, done: false }]);\n  setText('');\n}", "file": "Tasks.jsx"},
  {"h": "الإتمام والحذف"},
  {"code": "function toggle(id) {\n  setTasks((list) => list.map((t) => (t.id === id ? { ...t, done: !t.done } : t)));\n}\n\nfunction remove(id) {\n  setTasks((list) => list.filter((t) => t.id !== id));\n}", "file": "Tasks.jsx"},
  {"h": "العرض"},
  {"code": "<form onSubmit={add}>\n  <input value={text} onChange={(e) => setText(e.target.value)} placeholder=\"مهمة جديدة\" />\n  <button type=\"submit\">أضف</button>\n</form>\n\n<ul>\n  {visible.map((t) => (\n    <li key={t.id}>\n      <label>\n        <input type=\"checkbox\" checked={t.done} onChange={() => toggle(t.id)} />\n        {t.text}\n      </label>\n      <button type=\"button\" onClick={() => remove(t.id)}>احذف</button>\n    </li>\n  ))}\n</ul>", "file": "Tasks.jsx"},
  {"h": "الحالة الفاضية والعدّاد"},
  {"code": "{!visible.length && <p>مفيش مهام هنا.</p>}\n<p>متبقي {tasks.filter((t) => !t.done).length} مهمة</p>", "file": "Tasks.jsx"},
  {"tip": "خلي كل دالة تغيير تأخد الحالة السابقة بالدالة المحدِّثة. كده التعديلات المتتالية بتشتغل على أحدث نسخة."},
  {"warn": "متستخدمش الفهرس كـkey هنا. الحذف بيغيّر الفهارس، والقيم هتظهر في الصفوف الغلط."}
 ],
 "quiz": [
  {"q": "ليه القايمة المعروضة بتتحسب مش بتتخزن؟", "o": ["لتوفير الذاكرة", "لمنع اختلافها عن البيانات الأصلية", "لأن useState مش بيقبلها", "للسرعة"], "a": 1, "why": "نسخة واحدة من الحقيقة بتمنع التعارض."},
  {"q": "إيه الصح في toggle؟", "o": ["تعديل المهمة مباشرة", "map مع نسخة جديدة للعنصر", "حذف وإضافة", "إعادة تحميل"], "a": 1, "why": "النسخة الجديدة بتخلي React تلاحظ التغيير."},
  {"q": "ليه منستخدمش الفهرس كـkey؟", "o": ["لأنه بطيء", "لأن الحذف بيغيّر الفهارس", "لأنه مش رقم", "لأنه مش فريد"], "a": 1, "why": "الفهرس بيتغير مع الحذف فتتلخبط العناصر."}
 ]
},
{
 "id": 38, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: بحث بيجيب بيانات من السيرفر",
 "blocks": [
  {"p": "المشروع ده بيوصل البحث بالشبكة: المستخدم بيكتب، الكود بيستنى لحظة، بيبعت طلب، بيلغي القديم، وبيعرض الحالات كلها."},
  {"h": "الحالة"},
  {"code": "const [term, setTerm] = useState('');\nconst [state, setState] = useState({ loading: false, error: '', results: [] });", "file": "Search.jsx"},
  {"h": "التأخير والإلغاء"},
  {"code": "useEffect(() => {\n  if (term.trim().length < 2) {\n    setState({ loading: false, error: '', results: [] });\n    return;\n  }\n\n  const controller = new AbortController();\n  const timer = setTimeout(() => {\n    setState((s) => ({ ...s, loading: true, error: '' }));\n    fetch('/api/search?q=' + encodeURIComponent(term), { signal: controller.signal })\n      .then((res) => {\n        if (!res.ok) throw new Error('فشل');\n        return res.json();\n      })\n      .then((results) => setState({ loading: false, error: '', results }))\n      .catch((err) => {\n        if (err.name === 'AbortError') return;\n        setState({ loading: false, error: 'البحث مش شغال دلوقتي', results: [] });\n      });\n  }, 300);\n\n  return () => {\n    clearTimeout(timer);\n    controller.abort();\n  };\n}, [term]);", "file": "Search.jsx"},
  {"p": "التنظيف بيقفل حاجتين: المؤقت (لو المستخدم لسه بيكتب) والطلب (لو اتغير النص). ده اللي بيمنع النتائج القديمة من إنها تظهر."},
  {"h": "العرض"},
  {"code": "{state.loading && <p>بيدوّر…</p>}\n{state.error && <p role=\"alert\">{state.error}</p>}\n{!state.loading && !state.error && !state.results.length && term.length > 1 && (\n  <p>مفيش نتائج لـ «{term}»</p>\n)}\n<ul>\n  {state.results.map((r) => <li key={r.id}>{r.title}</li>)}\n</ul>", "file": "Search.jsx"},
  {"h": "حد أدنى للحروف"},
  {"p": "البحث بيبدأ بعد حرفين. ده بيقلل الطلبات التافهة وبيقلل الضغط على السيرفر، والمستخدم مش بيشوف نتائج غريبة لحرف واحد."},
  {"tip": "خلي الـAPI يرجع معرّف ثابت لكل نتيجة واستخدمه key. الاعتماد على العنوان بيسبب تكرار لما عنصرين ليهم نفس الاسم."},
  {"warn": "`encodeURIComponent` ضروري لأي نص مستخدم داخل رابط. من غيرها، الرموز والمسافات بتكسر الطلب."}
 ],
 "quiz": [
  {"q": "ليه بنستخدم setTimeout مع البحث؟", "o": ["لتأخير الطلب لحد ما الكتابة تهدى", "لتسريع الطلب", "لأن fetch بيطلب كده", "لتخزين النتائج"], "a": 0, "why": "بيقلل عدد الطلبات أثناء الكتابة."},
  {"q": "إيه اللي لازم يتنضف في نهاية التأثير؟", "o": ["المؤقت والطلب", "الحالة بس", "الكونسول", "الرابط"], "a": 0, "why": "التنظيف بيمنع النتائج القديمة والطلبات المتراكمة."},
  {"q": "ليه encodeURIComponent؟", "o": ["لتشفير النص داخل الرابط", "لتسريع الطلب", "لتخزين النص", "لعرض النص"], "a": 0, "why": "الرموز والمسافات بتكسر الطلب من غير تشفير."}
 ]
},
{
 "id": 39, "phase": "المشاريع", "min": 14, "video": "",
 "title": "اختبار مكوّنات React",
 "blocks": [
  {"p": "الاختبار بيحمي المكوّن من الرجوع للخلف. في React بتختبر سلوك المستخدم: بيكتب، بيضغط، وبيشوف إيه اللي ظهر."},
  {"h": "الأدوات"},
  {"p": "Vitest للمشغّل، وReact Testing Library لتعامل مع المكوّن كأنه مستخدم، و`@testing-library/jest-dom` لتحسينات التوقعات زي `toBeInTheDocument`."},
  {"h": "اختبار"},
  {"code": "import { render, screen } from '@testing-library/react';\nimport userEvent from '@testing-library/user-event';\nimport { expect, test } from 'vitest';\nimport Counter from './Counter.jsx';\n\ntest('الزرار بيزود العدد', async () => {\n  render(<Counter />);\n  expect(screen.getByText('العدد: 0')).toBeInTheDocument();\n\n  await userEvent.click(screen.getByRole('button', { name: 'زود' }));\n\n  expect(screen.getByText('العدد: 1')).toBeInTheDocument();\n});", "file": "Counter.test.jsx"},
  {"h": "إيه اللي تختبره"},
  {"list": ["إن الشكل بيظهر بالقيم الصح.", "إن التفاعل بيغيّر الشكل المتوقع.", "إن الحالة الفاضية والخطأ بيظهروا.", "إن الأزرار بتتقفل وقت التحميل."]},
  {"h": "إيه اللي ما تختبرهوش"},
  {"p": "متحاولش تختبر تفاصيل داخلية زي اسم الحالة أو شكل الـDOM بالتفصيل. لو غيّرت التنفيذ من غير تغيير السلوك، الاختبار لازم يفضل ناجح."},
  {"h": "الاستعلام الصح"},
  {"code": "screen.getByRole('button', { name: 'احفظ' })\nscreen.getByLabelText('الإيميل')\nscreen.findByText('بيتحمّل…')", "file": "helpers.js"},
  {"p": "`getByRole` و`getByLabelText` بيختبروا زي المستخدم وقارئ الشاشة. `querySelector('.btn')` بيتكسر مع أي تغيير في التنسيق."},
  {"tip": "اكتب اختبار واحد لكل سلوك مهم. الاختبارات الكتير على نفس الحاجة بتخلي التعديل بطيء من غير فايدة."},
  {"warn": "الاختبار اللي بيعدّي وانت مش متأكد إنه بيختبر حاجة، غالباً مش بيختبر حاجة. غيّر الكود عمداً وشوف الاختبار بيفشل."}
 ],
 "quiz": [
  {"q": "إيه أفضل طريقة للاستعلام في الاختبار؟", "o": ["بـquerySelector على الكلاس", "بـgetByRole وgetByLabelText", "بـinnerHTML", "بالفهرس"], "a": 1, "why": "الاستعلام بالدور والتسمية بيعكس تجربة المستخدم."},
  {"q": "إيه اللي تختبره؟", "o": ["السلوك الظاهر للمستخدم", "أسماء المتغيرات الداخلية", "شكل الـDOM بالتفصيل", "عدد الأسطر"], "a": 0, "why": "الاختبار بيثبت السلوك مش التنفيذ."},
  {"q": "ليه نغيّر الكود عمداً في الاختبار؟", "o": ["للتأكد إن الاختبار بيفشل فعلاً", "لتحسين الأداء", "لتوفير الوقت", "لأنه مطلوب"], "a": 0, "why": "اختبار ما بيفشلش أبداً مش بيثبت حاجة."}
 ]
},
{
 "id": 40, "phase": "المشاريع", "min": 15, "video": "",
 "title": "البناء والنشر وخطة اللي بعده",
 "blocks": [
  {"p": "آخر خطوة: تحويل المشروع لملفات جاهزة، نشرها، والتأكد إن كل حاجة شغالة في الإنتاج مش على جهازك بس."},
  {"h": "البناء"},
  {"p": "`npm run build` بيعمل مجلد `dist` فيه HTML وJS وCSS مضغوطين. `npm run preview` بيشغل النسخة دي محلياً عشان تختبرها قبل النشر."},
  {"h": "الفحص قبل النشر"},
  {"list": ["الكونسول فاضي من الأخطاء.", "المسارات المباشرة بترجع الصفحة الصح.", "الصور والخطوط بتحمّل.", "الصفحة شغالة على عرض ٣٦٠.", "الاختبارات كلها ناجحة."]},
  {"h": "إعداد المسارات على الاستضافة"},
  {"code": "{\n  \"rewrites\": [{ \"source\": \"/(.*)\", \"destination\": \"/index.html\" }]\n}", "file": "vercel.json"},
  {"p": "الإعداد ده بيرجّع `index.html` لأي مسار، فالراوتر في المتصفح بيشتغل صح. من غيره، تحديث صفحة داخلية بيرجع 404."},
  {"h": "متغيرات البيئة"},
  {"code": "const url = import.meta.env.VITE_API_URL;\n\nfetch(url + '/lessons').then((r) => r.json());", "file": "api.js"},
  {"p": "المتغيرات اللي بتبدأ بـ`VITE_` بتوصل للمتصفح. أي مفتاح سري مينفعش يبقى فيها، مكانه على السيرفر."},
  {"h": "بعد النشر"},
  {"p": "افتح الموقع من لينك حقيقي، مش من جهازك. جرّب مسار داخلي مباشرة، وجرّب من موبايل، وشوف الكونسول على النسخة المنشورة."},
  {"h": "خطة اللي بعده"},
  {"list": ["TypeScript: أنواع تمسك أخطاء قبل التشغيل.", "Next.js: عرض على السيرفر وتحسين البحث.", "إدارة حالة أكبر زي Zustand لو التطبيق كبر.", "اختبارات شاملة لمسار المستخدم الكامل."]},
  {"tip": "انشر مشروع صغير كامل بدل ما تفضل تتعلم. أول نشر بيعلمك حاجات مفيش درس بيغطيها."},
  {"warn": "لو الإنتاج شغال والنسخة الجديدة فيها مشكلة، محتاج طريقة رجوع سريعة. خليك عارف إزاي ترجع للنسخة السابقة قبل ما تنشر."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله npm run build؟", "o": ["بيشغّل سيرفر تطوير", "بيعمل ملفات جاهزة للنشر", "بيختبر الكود", "بيثبّت المكتبات"], "a": 1, "why": "البناء بيطلع نسخة محسّنة في dist."},
  {"q": "ليه نحتاج إعداد rewrites؟", "o": ["عشان المسارات الداخلية ترجع index.html", "لتسريع الصور", "لتخزين البيانات", "لتحسين CSS"], "a": 0, "why": "من غيره تحديث مسار داخلي بيرجع 404."},
  {"q": "المفتاح السري مكانه فين؟", "o": ["في متغير VITE_", "على السيرفر", "في الكود", "في localStorage"], "a": 1, "why": "أي متغير VITE_ بيوصل للمتصفح ومكشوف."}
 ]
}
]

EX = {
 31: {
  'brief': 'اكتب مكوّن RequireAuth بياخد user وchildren: لو user فاضي بيرجع Navigate لـ/login مع state فيه from، وإلا بيرجع children.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { Navigate, useLocation } from \'react-router-dom\';\n\n    function RequireAuth({ user, children }) {\n      const location = useLocation();\n\n      if (!user) {\n        return <Navigate to="/login" state={{ from: location.pathname }} replace />;\n      }\n      return children;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه فحص user', 'js': "return /if \\(!user\\)/.test(code);"},
    {'t': 'بيحوّل لـ/login بـreplace', 'js': "return /<Navigate to=\"\\/login\"/.test(code)&&/replace/.test(code);"},
    {'t': 'بيرجع children لو فيه مستخدم', 'js': "return /return children;/.test(code);"},
  ]},
 32: {
  'brief': 'اكتب مكوّن ScrollToTop بيستخدم useLocation وuseEffect عشان يعمل window.scrollTo(0, 0) لما pathname يتغير، وبيرجع null.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useEffect } from \'react\';\n    import { useLocation } from \'react-router-dom\';\n\n    function ScrollToTop() {\n      const { pathname } = useLocation();\n\n      useEffect(() => {\n        window.scrollTo(0, 0);\n      }, [pathname]);\n\n      return null;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه useLocation', 'js': "return /useLocation\\(\\)/.test(code);"},
    {'t': 'الاعتماديات [pathname]', 'js': "return /\\}, \\[pathname\\]\\);/.test(code);"},
    {'t': 'بيرجع null', 'js': "return /return null;/.test(code);"},
  ]},
 33: {
  'brief': 'اكتب مكوّن Button بيبني كلاساته من variant وloading في مصفوفة ويعمل join، وبيستخدم className مع disabled وقت التحميل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Button({ variant = \'primary\', loading = false, children }) {\n      const classes = [\'btn\', \'btn--\' + variant];\n      if (loading) classes.push(\'is-loading\');\n\n      return (\n        <button type="button" className={classes.join(\' \')} disabled={loading}>\n          {children}\n        </button>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيبني الكلاسات في مصفوفة', 'js': "return /const classes = \\['btn'/.test(code);"},
    {'t': 'بيستخدم join', 'js': "return /classes\\.join\\(' '\\)/.test(code);"},
    {'t': 'disabled وقت التحميل', 'js': "return /disabled=\\{loading\\}/.test(code);"},
  ]},
 34: {
  'brief': 'اكتب مكوّن Tag بياخد className بقيمة افتراضية فاضية وchildren، وبيجمع كلاس tag مع className، وبيمرر باقي الخصائص بـ...rest.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function Tag({ className = \'\', children, ...rest }) {\n      return (\n        <span className={\'tag \' + className} {...rest}>\n          {children}\n        </span>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه ...rest', 'js': "return /\\.\\.\\.rest/.test(code);"},
    {'t': 'className بقيمة افتراضية', 'js': "return /className = ''/.test(code);"},
    {'t': 'بيجمع tag مع className', 'js': "return /'tag ' \\+ className/.test(code);"},
  ]},
 35: {
  'brief': 'اكتب مكوّن SearchForm فيه form بدور search، وlabel مربوط بـhtmlFor="q"، وحقل id="q"، وزرار إرسال، وحقل بحث بـaria-label لو مفيش label ظاهر.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function SearchForm() {\n      return (\n        <form role="search">\n          <label htmlFor="q">ابحث في الدروس</label>\n          <input id="q" type="search" name="q" aria-label="بحث" />\n          <button type="submit">ابحث</button>\n        </form>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه role="search"', 'js': "return /role=\"search\"/.test(code);"},
    {'t': 'label مربوط بـhtmlFor وid', 'js': "return /htmlFor=\"q\"/.test(code)&&/id=\"q\"/.test(code);"},
    {'t': 'فيه aria-label على الحقل', 'js': "return /aria-label=/.test(code);"},
  ]},
 36: {
  'brief': 'اكتب كلاس ErrorBoundary فيه state فيه hasError، وgetDerivedStateFromError بيرجع {hasError: true}، وrender بيعرض رسالة بـrole="alert" لو حصل خطأ وإلا children.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { Component } from \'react\';\n\n    class ErrorBoundary extends Component {\n      state = { hasError: false };\n\n      static getDerivedStateFromError() {\n        return { hasError: true };\n      }\n\n      render() {\n        if (this.state.hasError) {\n          return <p role="alert">حصل خطأ غير متوقع.</p>;\n        }\n        return this.props.children;\n      }\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه getDerivedStateFromError', 'js': "return /getDerivedStateFromError/.test(code);"},
    {'t': 'بيرجع hasError true', 'js': "return /\\{ hasError: true \\}/.test(code);"},
    {'t': 'بيعرض role="alert"', 'js': "return /role=\"alert\"/.test(code);"},
  ]},
 37: {
  'brief': 'اكتب مكوّن Tasks فيه إضافة بـsetTasks((list) => [...list, task])، وtoggle بـmap، وremove بـfilter، وقايمة معروضة محسوبة بالفلترة، وkey من id.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function Tasks() {\n      const [tasks, setTasks] = useState([]);\n      const [filter, setFilter] = useState(\'all\');\n\n      const visible = tasks.filter((t) => {\n        if (filter === \'open\') return !t.done;\n        if (filter === \'done\') return t.done;\n        return true;\n      });\n\n      function add(text) {\n        setTasks((list) => [...list, { id: crypto.randomUUID(), text, done: false }]);\n      }\n\n      function toggle(id) {\n        setTasks((list) => list.map((t) => (t.id === id ? { ...t, done: !t.done } : t)));\n      }\n\n      function remove(id) {\n        setTasks((list) => list.filter((t) => t.id !== id));\n      }\n\n      return (\n        <ul>\n          {visible.map((t) => (\n            <li key={t.id}>\n              {t.text}\n              <button type="button" onClick={() => toggle(t.id)}>بدّل</button>\n              <button type="button" onClick={() => remove(t.id)}>احذف</button>\n            </li>\n          ))}\n        </ul>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'الإضافة بالدالة المحدِّثة', 'js': "return /setTasks\\(\\(list\\) => \\[\\.\\.\\.list/.test(code);"},
    {'t': 'toggle بـmap وremove بـfilter', 'js': "return /list\\.map\\(/.test(code)&&/list\\.filter\\(/.test(code);"},
    {'t': 'القايمة المعروضة محسوبة', 'js': "return /const visible = tasks\\.filter/.test(code)&&/key=\\{t\\.id\\}/.test(code);"},
  ]},
 38: {
  'brief': 'اكتب مكوّن Search فيه useEffect بيستنى ٣٠٠ مللي قبل الطلب، وAbortController، وتنظيف بيعمل clearTimeout وabort، وفحص res.ok، وحالة فيها loading وerror وresults.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useEffect, useState } from \'react\';\n\n    function Search() {\n      const [term, setTerm] = useState(\'\');\n      const [state, setState] = useState({ loading: false, error: \'\', results: [] });\n\n      useEffect(() => {\n        if (term.trim().length < 2) {\n          setState({ loading: false, error: \'\', results: [] });\n          return;\n        }\n\n        const controller = new AbortController();\n        const timer = setTimeout(() => {\n          setState((s) => ({ ...s, loading: true, error: \'\' }));\n          fetch(\'/api/search?q=\' + encodeURIComponent(term), { signal: controller.signal })\n            .then((res) => {\n              if (!res.ok) throw new Error(\'فشل\');\n              return res.json();\n            })\n            .then((results) => setState({ loading: false, error: \'\', results }))\n            .catch((err) => {\n              if (err.name === \'AbortError\') return;\n              setState({ loading: false, error: \'البحث مش شغال\', results: [] });\n            });\n        }, 300);\n\n        return () => {\n          clearTimeout(timer);\n          controller.abort();\n        };\n      }, [term]);\n\n      return <input value={term} onChange={(e) => setTerm(e.target.value)} />;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه تأخير 300 مللي', 'js': "return /setTimeout\\(/.test(code)&&/\\}, 300\\)/.test(code);"},
    {'t': 'التنظيف بيقفل المؤقت والطلب', 'js': "return /clearTimeout\\(timer\\)/.test(code)&&/controller\\.abort\\(\\)/.test(code);"},
    {'t': 'فيه encodeURIComponent وفحص res.ok', 'js': "return /encodeURIComponent\\(term\\)/.test(code)&&/!res\\.ok/.test(code);"},
  ]},
 39: {
  'brief': 'اكتب اختبار Counter بـrender وscreen.getByRole، وبيتحقق من النص قبل الكليك وبعده باستخدام userEvent.click.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { render, screen } from \'@testing-library/react\';\n    import userEvent from \'@testing-library/user-event\';\n    import { expect, test } from \'vitest\';\n    import Counter from \'./Counter.jsx\';\n\n    test(\'الزرار بيزود العدد\', async () => {\n      render(<Counter />);\n      expect(screen.getByText(\'العدد: 0\')).toBeInTheDocument();\n\n      await userEvent.click(screen.getByRole(\'button\', { name: \'زود\' }));\n\n      expect(screen.getByText(\'العدد: 1\')).toBeInTheDocument();\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه render وtest', 'js': "return /render\\(<Counter \\/>\\)/.test(code)&&/test\\(/.test(code);"},
    {'t': 'بيستخدم getByRole', 'js': "return /getByRole\\('button'/.test(code);"},
    {'t': 'بيستخدم userEvent.click', 'js': "return /userEvent\\.click\\(/.test(code);"},
  ]},
 40: {
  'brief': 'اكتب ملف إعداد إعادة التوجيه لكل المسارات لـindex.html، وملف api.js بيقرا VITE_API_URL من import.meta.env ويجيب البيانات مع فحص res.ok.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    const url = import.meta.env.VITE_API_URL;\n\n    function getLessons() {\n      return fetch(url + \'/lessons\').then((res) => {\n        if (!res.ok) throw new Error(\'فشل: \' + res.status);\n        return res.json();\n      });\n    }\n\n    const rewrites = { source: \'/(.*)\', destination: \'/index.html\' };\n    console.log(rewrites);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيقرا VITE_API_URL من import.meta.env', 'js': "return /import\\.meta\\.env\\.VITE_API_URL/.test(code);"},
    {'t': 'فيه فحص res.ok', 'js': "return /!res\\.ok/.test(code);"},
    {'t': 'فيه إعداد تحويل لكل المسارات', 'js': "return /destination: '\\/index\\.html'/.test(code);"},
  ]},
}
