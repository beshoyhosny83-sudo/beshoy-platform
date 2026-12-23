# -*- coding: utf-8 -*-
# كورس React — الدروس 11 إلى 20

LESSONS = [
{
 "id": 11, "phase": "الحالة", "min": 13, "video": "",
 "title": "تحديث الحالة الصح: نسخة جديدة مش تعديل",
 "blocks": [
  {"p": "React بتقارن القيمة القديمة بالجديدة عشان تعرف إن فيه تغيير. لو عدّلت نفس الكائن، القيمة القديمة والجديدة بيبقوا نفس الحاجة، فمفيش إعادة عرض."},
  {"h": "الغلط الشائع"},
  {"code": "function Notes() {\n  const [notes, setNotes] = useState([{ id: 1, text: 'أول ملاحظة' }]);\n\n  function addWrong() {\n    notes.push({ id: Date.now(), text: 'جديدة' });\n    setNotes(notes);\n  }\n}", "file": "Notes.jsx"},
  {"p": "`push` بتعدل نفس المصفوفة، و`setNotes(notes)` بتبعت نفس المرجع، فReact مش بتلاقي فرق ومش بتعيد العرض."},
  {"h": "الصح"},
  {"code": "function add(text) {\n  setNotes([...notes, { id: Date.now(), text }]);\n}\n\nfunction remove(id) {\n  setNotes(notes.filter((n) => n.id !== id));\n}\n\nfunction rename(id, text) {\n  setNotes(notes.map((n) => (n.id === id ? { ...n, text } : n)));\n}", "file": "Notes.jsx"},
  {"h": "تحديث كائن جوه الحالة"},
  {"code": "const [user, setUser] = useState({ name: 'بشوي', city: 'القاهرة' });\n\nfunction setCity(city) {\n  setUser({ ...user, city });\n}", "file": "Profile.jsx"},
  {"p": "النسخة السطحية `{ ...user, city }` بتاخد كل الحقول القديمة وبتستبدل واحد. لو الكائن فيه كائن جوه كائن، لازم تنسخ المستوى الداخلي كمان."},
  {"h": "الدالة المحدِّثة"},
  {"p": "لو التحديث بيعتمد على القيمة السابقة، مرّر دالة بدل القيمة. كده التحديثات المتتالية في نفس الحدث بتتطبق على الأحدث مش على قيمة قديمة."},
  {"code": "// ممكن يفشل لو اتنادى مرتين ورا بعض\nsetCount(count + 1);\n\n// الصح\nsetCount((c) => c + 1);", "file": "Counter.jsx"},
  {"tip": "القاعدة: متعدّلش الحالة مباشرة أبداً. دايمًا ابني نسخة جديدة بـ`...` أو `map` أو `filter`."},
  {"warn": "النسخة السطحية بتنسخ المستوى الأول بس. تعديل كائن جوه كائن منسوخ بيغيّر الأصل، وده بيسبب أخطاء صعبة التتبع."}
 ],
 "quiz": [
  {"q": "ليه push على الحالة مش بتعيد العرض؟", "o": ["لأن push بطيئة", "لأن المرجع نفسه ما اتغيرش", "لأن المصفوفات مش حالة", "لأن React مش بتدعم المصفوفات"], "a": 1, "why": "React بتقارن المراجع، ونفس المرجع معناه مفيش تغيير."},
  {"q": "إزاي تضيف عنصر لحالة مصفوفة؟", "o": ["push", "setItems([...items, item])", "items[items.length] = item", "concat على نفس المصفوفة"], "a": 1, "why": "النسخة الجديدة بتخلي React تلاحظ التغيير."},
  {"q": "إمتى نستخدم الدالة المحدِّثة setCount(c => c + 1)؟", "o": ["دايماً", "لما التحديث يعتمد على القيمة السابقة", "لما القيمة صفر", "مش بنستخدمها"], "a": 1, "why": "بتمنع الاعتماد على قيمة قديمة في التحديثات المتتالية."}
 ]
},
{
 "id": 12, "phase": "الحالة", "min": 14, "video": "",
 "title": "الفورم في React: الحقول المحكومة",
 "blocks": [
  {"p": "الحقل المحكوم (controlled input) قيمته جاية من الحالة، وكل كتابة بتحدّث الحالة. كده الحالة هي المصدر الوحيد، وتقدر تعرض أو تتحقق أو تمسح بسهولة."},
  {"h": "حقل واحد"},
  {"code": "function NameField() {\n  const [name, setName] = useState('');\n\n  return (\n    <label>\n      الاسم\n      <input value={name} onChange={(e) => setName(e.target.value)} />\n    </label>\n  );\n}", "file": "NameField.jsx"},
  {"p": "من غير `value` الحقل بيبقى غير محكوم: المتصفح بيحتفظ بالقيمة، وReact مش عارفة بيها. ومن غير `onChange` الحقل بيتقفل ومش هتقدر تكتب فيه."},
  {"h": "حقول كتير بحالة واحدة"},
  {"code": "function Signup() {\n  const [form, setForm] = useState({ name: '', email: '' });\n\n  function change(e) {\n    const { name, value } = e.target;\n    setForm({ ...form, [name]: value });\n  }\n\n  return (\n    <form>\n      <input name=\"name\" value={form.name} onChange={change} />\n      <input name=\"email\" type=\"email\" value={form.email} onChange={change} />\n    </form>\n  );\n}", "file": "Signup.jsx"},
  {"p": "`[name]: value` بيستخدم اسم الحقل مفتاحاً. دالة واحدة بتخدم كل الحقول، وأي حقل جديد بيتضاف بمجرد ما تحط `name`."},
  {"h": "التحقق"},
  {"code": "function submit(e) {\n  e.preventDefault();\n  if (form.name.trim().length < 3) {\n    setError('الاسم قصير أوي');\n    return;\n  }\n  setError('');\n  send(form);\n}", "file": "Signup.jsx"},
  {"h": "حقل غير محكوم"},
  {"p": "لو محتاج قيمة حقل من غير ما تعيد العرض مع كل حرف (زي حقل بحث كبير)، استخدم `useRef` واقرأ `ref.current.value` وقت الإرسال. لكن الحقول المحكومة أوضح في أغلب الحالات."},
  {"tip": "خلي الحالة كائن واحد للفورم كله. كده الإرسال بياخد نسخة كاملة، والتفريغ بعد الإرسال سطر واحد."},
  {"warn": "`e.target.value` دايمًا نص. لو محتاج رقم، حوّله بنفسك (`Number(...)`) أو اتعامل معاه كنص لحد الإرسال."}
 ],
 "quiz": [
  {"q": "إيه الحقل المحكوم؟", "o": ["حقل قيمته من الحالة وبتتحدث بالحدث", "حقل مخفي", "حقل من غير onChange", "حقل للقراءة بس"], "a": 0, "why": "الحالة هي مصدر القيمة، والحدث بيحدّثها."},
  {"q": "إيه اللي يحصل لو حطيت value من غير onChange؟", "o": ["بيشتغل عادي", "الحقل بيتقفل ومش هتقدر تكتب", "القيمة بتتمسح", "الصفحة بتعمل reload"], "a": 1, "why": "React بتمنع التغيير لأن القيمة محكومة بحالة مش بتتغير."},
  {"q": "إيه فايدة [name]: value؟", "o": ["بتسرّع الكتابة", "بتحدّث الحقل المطابق لاسمه في الحالة", "بتخزن الحقل", "بتلغي التحقق"], "a": 1, "why": "المفتاح المحسوب بيخلي دالة واحدة لكل الحقول."}
 ]
},
{
 "id": 13, "phase": "التأثيرات", "min": 13, "video": "",
 "title": "useEffect: كود بيشتغل بعد العرض",
 "blocks": [
  {"p": "العرض لازم يبقى نقي: يحسب الشكل من البيانات وميعملش حاجة برّه. أي شغل جانبي (طلب شبكة، مؤقت، تعديل عنوان الصفحة) مكانه في `useEffect`."},
  {"h": "الشكل الأساسي"},
  {"code": "import { useEffect } from 'react';\n\nfunction PageTitle({ title }) {\n  useEffect(() => {\n    document.title = title;\n  }, [title]);\n\n  return <h1>{title}</h1>;\n}", "file": "PageTitle.jsx"},
  {"p": "الدالة بتشتغل بعد ما React تعرض المكوّن. المصفوفة `[title]` بتقول: شغّلها تاني لما `title` يتغير بس."},
  {"h": "ثلاث حالات للاعتماديات"},
  {"list": ["`[]` — مرة واحدة بعد أول عرض.", "`[a, b]` — بعد أول عرض، وكل مرة `a` أو `b` يتغيروا.", "من غير مصفوفة — بعد كل عرض (نادراً ما تكون صح)."]},
  {"h": "مثال: تحميل بيانات"},
  {"code": "function Lessons() {\n  const [lessons, setLessons] = useState([]);\n  const [loading, setLoading] = useState(true);\n\n  useEffect(() => {\n    let alive = true;\n    fetch('/api/lessons')\n      .then((res) => res.json())\n      .then((data) => {\n        if (alive) setLessons(data);\n      })\n      .finally(() => {\n        if (alive) setLoading(false);\n      });\n    return () => {\n      alive = false;\n    };\n  }, []);\n\n  if (loading) return <p>بيتحمّل…</p>;\n  return <ul>{lessons.map((l) => <li key={l.id}>{l.title}</li>)}</ul>;\n}", "file": "Lessons.jsx"},
  {"h": "الشغل الجانبي مش في العرض"},
  {"p": "لو نداء الشبكة كتبته في جسم المكوّن، بيتنفذ مع كل عرض وبيعمل طلبات لا نهائية. الـ`useEffect` بيمنع ده لأنه بيتشغل بعد العرض وبيتحكم في تكراره."},
  {"tip": "اسأل نفسك قبل ما تكتب useEffect: «التأثير ده نتيجة إيه؟» الإجابة هي مصفوفة الاعتماديات."},
  {"warn": "في وضع التطوير StrictMode بيشغّل التأثير مرتين عمداً عشان يكشف مشاكل التنظيف. ده طبيعي ومش بيحصل في الإنتاج."}
 ],
 "quiz": [
  {"q": "إمتى بيتشغل useEffect؟", "o": ["قبل العرض", "بعد العرض", "أثناء الحساب", "قبل تحميل الصفحة"], "a": 1, "why": "التأثيرات بتشتغل بعد ما الشكل يترسم."},
  {"q": "إيه معنى المصفوفة الفاضية []؟", "o": ["بيشتغل بعد كل عرض", "بيشتغل مرة واحدة بعد أول عرض", "مش بيشتغل", "بيشتغل قبل العرض"], "a": 1, "why": "مفيش اعتماديات يعني التنفيذ مرة واحدة."},
  {"q": "ليه طلب الشبكة مكانه في useEffect؟", "o": ["لأنه أسرع", "لأنه شغل جانبي مش جزء من حساب الشكل", "لأن fetch مش بتشتغل في المكوّن", "لأنه بيمنع الأخطاء"], "a": 1, "why": "الشغل الجانبي خارج حساب العرض."}
 ]
},
{
 "id": 14, "phase": "التأثيرات", "min": 14, "video": "",
 "title": "جلب بيانات آمن: تحميل وخطأ وإلغاء",
 "blocks": [
  {"p": "طلب الشبكة ممكن ينجح، أو يفشل، أو يرجع بعد ما المستخدم مشي من الصفحة. الكود الصح بيتعامل مع التلاتة."},
  {"h": "حالة كاملة"},
  {"code": "function LessonPage({ id }) {\n  const [state, setState] = useState({ loading: true, error: '', data: null });\n\n  useEffect(() => {\n    const controller = new AbortController();\n    setState({ loading: true, error: '', data: null });\n\n    fetch('/api/lessons/' + id, { signal: controller.signal })\n      .then((res) => {\n        if (!res.ok) throw new Error('فشل: ' + res.status);\n        return res.json();\n      })\n      .then((data) => setState({ loading: false, error: '', data }))\n      .catch((err) => {\n        if (err.name === 'AbortError') return;\n        setState({ loading: false, error: 'مش قادرين نجيب الدرس.', data: null });\n      });\n\n    return () => controller.abort();\n  }, [id]);\n\n  if (state.loading) return <p>بيتحمّل…</p>;\n  if (state.error) return <p role=\"alert\">{state.error}</p>;\n  return <h1>{state.data.title}</h1>;\n}", "file": "LessonPage.jsx"},
  {"h": "ليه AbortController"},
  {"p": "لو المستخدم بدّل الدرس بسرعة، الطلب القديم ممكن يرجع بعد الجديد ويكتب فوقه. الإلغاء في دالة التنظيف بيمنع النتيجة القديمة من إنها توصل."},
  {"h": "زرار إعادة المحاولة"},
  {"code": "const [tries, setTries] = useState(0);\n\nuseEffect(() => {\n  // نفس كود التحميل\n}, [id, tries]);\n\nreturn <button type=\"button\" onClick={() => setTries(tries + 1)}>جرّب تاني</button>;", "file": "LessonPage.jsx"},
  {"p": "الاعتمادية `tries` بتخلي التأثير يتنفذ تاني لما تتغير. ده أبسط نمط لإعادة المحاولة من غير تكرار الكود."},
  {"h": "الطلب مش بيتعمل مرتين"},
  {"p": "لو حطيت `state` جوه الاعتماديات، التأثير هيتشغل مع كل تحديث حالة ويدخل في حلقة. حط بس القيم اللي الطلب بيعتمد عليها: المعرّف أو الفلتر."},
  {"tip": "اجمع حالة الطلب في كائن واحد (`loading, error, data`). كده مستحيل تعرض حالة متناقضة زي «بيتحمّل» مع بيانات موجودة."},
  {"warn": "`fetch` مش بترمي خطأ على 404 أو 500. لازم تفحص `res.ok`، وإلا هتعرض رد خطأ كأنه بيانات."}
 ],
 "quiz": [
  {"q": "إيه فايدة AbortController هنا؟", "o": ["بيلغي الطلب القديم عند تغيير المعرّف", "بيسرّع الطلب", "بيخزن الرد", "بيكرر الطلب"], "a": 0, "why": "بيمنع نتيجة قديمة من إنها تكتب فوق الأحدث."},
  {"q": "ليه بنجمع loading وerror وdata في كائن واحد؟", "o": ["لتوفير الذاكرة", "لمنع حالات متناقضة", "لأن useState بيقبل كائن بس", "للسرعة"], "a": 1, "why": "الحالة الموحدة بتضمن إن الواجهة متسقة."},
  {"q": "إيه اللي يحصل لو حطيت state في الاعتماديات؟", "o": ["مفيش حاجة", "حلقة طلبات لا نهائية", "بيشتغل مرة واحدة", "خطأ في البناء"], "a": 1, "why": "كل تحديث حالة بيعيد تشغيل التأثير اللي بيحدّث الحالة."}
 ]
},
{
 "id": 15, "phase": "التأثيرات", "min": 13, "video": "",
 "title": "التنظيف: إيقاف اللي بدأته",
 "blocks": [
  {"p": "أي حاجة بدأتها في تأثير (مؤقت، مستمع حدث، اتصال) لازم تقفلها. دالة التنظيف اللي بترجعها من `useEffect` بتشتغل قبل التنفيذ الجاي وعند خروج المكوّن."},
  {"h": "مؤقت"},
  {"code": "function Countdown({ seconds }) {\n  const [left, setLeft] = useState(seconds);\n\n  useEffect(() => {\n    const id = setInterval(() => {\n      setLeft((n) => (n > 0 ? n - 1 : 0));\n    }, 1000);\n\n    return () => clearInterval(id);\n  }, [seconds]);\n\n  return <p>{left} ثانية</p>;\n}", "file": "Countdown.jsx"},
  {"p": "من غير `clearInterval`، كل تغيير في `seconds` بيسيب مؤقت شغال، والعدّاد بيسرع مع كل مرة."},
  {"h": "مستمع حدث"},
  {"code": "useEffect(() => {\n  function onScroll() {\n    setAtTop(window.scrollY < 10);\n  }\n  window.addEventListener('scroll', onScroll);\n  return () => window.removeEventListener('scroll', onScroll);\n}, []);", "file": "Sticky.jsx"},
  {"h": "اشتراك في خدمة"},
  {"code": "useEffect(() => {\n  const unsubscribe = store.subscribe(() => setValue(store.get()));\n  return unsubscribe;\n}, []);", "file": "Store.jsx"},
  {"h": "ترتيب التنفيذ"},
  {"list": ["أول عرض: التأثير بيشتغل.", "الاعتمادية اتغيرت: التنظيف القديم بيشتغل، وبعده التأثير الجديد.", "المكوّن اتشال من الصفحة: التنظيف بيشتغل مرة أخيرة."]},
  {"tip": "اكتب دالة التنظيف في نفس لحظة كتابة التأثير. لو التأثير بدأ حاجة، التنظيف لازم يقفلها."},
  {"warn": "النسخة القديمة من React كانت بتطلب إلغاء الاشتراكات في componentWillUnmount. في الـhooks التنظيف هو نفس الفكرة وبيمنع تسريب الذاكرة."}
 ],
 "quiz": [
  {"q": "إمتى بتشتغل دالة التنظيف؟", "o": ["قبل كل تنفيذ جديد وعند خروج المكوّن", "بعد العرض بس", "وقت الخطأ بس", "مش بتشتغل"], "a": 0, "why": "بتشتغل قبل التنفيذ التالي وعند إزالة المكوّن."},
  {"q": "إيه اللي يحصل من غير clearInterval؟", "o": ["مفيش مشكلة", "مؤقتات متراكمة وسرعة غير طبيعية", "الصفحة بتقفل", "الحالة بتتمسح"], "a": 1, "why": "كل تنفيذ بيسيب مؤقت شغال."},
  {"q": "إزاي تشيل مستمع حدث؟", "o": ["بـremoveEventListener بنفس الدالة", "بتسيبه", "بـdelete", "بإعادة تحميل الصفحة"], "a": 0, "why": "لازم نفس مرجع الدالة المستخدمة في الإضافة."}
 ]
},
{
 "id": 16, "phase": "التأثيرات", "min": 13, "video": "",
 "title": "الاعتماديات: أشهر أخطاء useEffect",
 "blocks": [
  {"p": "معظم مشاكل `useEffect` سببها الاعتماديات: ناقصة فبيقرأ قيمة قديمة، أو زيادة فبيشتغل بلا داعي، أو كائن بيتعمل من جديد في كل عرض."},
  {"h": "الخطأ الأول: اعتمادية ناقصة"},
  {"code": "// غلط: بيقرأ userId القديم\nuseEffect(() => {\n  load(userId);\n}, []);\n\n// صح\nuseEffect(() => {\n  load(userId);\n}, [userId]);", "file": "Profile.jsx"},
  {"h": "الخطأ التاني: كائن أو دالة في الاعتماديات"},
  {"code": "// غلط: options كائن جديد كل عرض → التأثير بيشتغل كل عرض\nuseEffect(() => {\n  fetchLessons(options);\n}, [options]);\n\n// صح: اعتمد على القيم الحقيقية\nuseEffect(() => {\n  fetchLessons({ page, term });\n}, [page, term]);", "file": "Search.jsx"},
  {"p": "الكائن `{ page, term }` بيعمل مرجع جديد كل عرض، فالمقارنة بتفشل والتأثير بيتكرر. القيم البسيطة (نص، رقم، بوليان) بتتقارن بالقيمة."},
  {"h": "الخطأ التالت: التأثير بيعدّل حاجة هو بيعتمد عليها"},
  {"code": "// حلقة\nuseEffect(() => {\n  setCount(count + 1);\n}, [count]);", "file": "Loop.jsx"},
  {"h": "قاعدة الدوال"},
  {"p": "لو محتاج تستخدم دالة جوه التأثير، عرّفها جوه التأثير نفسه. لو لازم تكون بره، غلّفها بـ`useCallback` عشان مرجعها ما يتغيرش في كل عرض."},
  {"code": "useEffect(() => {\n  function load() {\n    fetchLessons(page).then(setLessons);\n  }\n  load();\n}, [page]);", "file": "Lessons.jsx"},
  {"tip": "سيب React تقولك: أداة ESLint الخاصة بالـhooks بتنبّهك على أي اعتمادية ناقصة. متكتمش التحذير، صلّح السبب."},
  {"warn": "متستخدمش `// eslint-disable-next-line` عشان تخفي اعتمادية ناقصة. التحذير ده غالباً بيشاور على خطأ حقيقي هيظهر عند المستخدم."}
 ],
 "quiz": [
  {"q": "إيه نتيجة الاعتمادية الناقصة؟", "o": ["التأثير بيقرأ قيمة قديمة", "التأثير بيتكرر", "خطأ في البناء", "مفيش تأثير"], "a": 0, "why": "التأثير ما بيعرفش إن القيمة اتغيرت فبيشتغل بالقديمة."},
  {"q": "ليه الكائن في الاعتماديات مشكلة؟", "o": ["مش بيتقارن بالقيمة فبيتعمل من جديد كل عرض", "لأنه بطيء", "لأن React مش بتدعم الكائنات", "لأنه بيتنسخ"], "a": 0, "why": "كل عرض بيعمل مرجع جديد فيتعامل معاه كتغيير."},
  {"q": "إزاي تتعامل مع دالة مستخدمة في التأثير؟", "o": ["تحطها في الاعتماديات بس", "تعرّفها جوه التأثير أو تغلفها بـuseCallback", "تحذفها", "تحولها لمتغير عام"], "a": 1, "why": "كده مرجعها ثابت أو مش محتاج اعتمادية."}
 ]
},
{
 "id": 17, "phase": "التنظيم", "min": 13, "video": "",
 "title": "رفع الحالة لفوق لما مكوّنين يحتاجوها",
 "blocks": [
  {"p": "لما مكوّنين محتاجين نفس البيانات، الحالة بتترفع لأقرب أب مشترك بينهم. الأب بيملك الحالة، والابنين بياخدوا القيمة ودالة التغيير."},
  {"h": "قبل الرفع"},
  {"code": "function SearchBox() {\n  const [term, setTerm] = useState('');\n  return <input value={term} onChange={(e) => setTerm(e.target.value)} />;\n}\n\nfunction Results() {\n  const [term, setTerm] = useState('');\n  return <p>بتبحث عن: {term}</p>;\n}", "file": "Bad.jsx"},
  {"p": "نسختين من نفس الحالة ما بيعرفوش بعض، فأي كتابة في البحث مش بتوصل للنتائج."},
  {"h": "بعد الرفع"},
  {"code": "function LessonsPage() {\n  const [term, setTerm] = useState('');\n  const results = filterLessons(term);\n\n  return (\n    <div>\n      <SearchBox value={term} onChange={setTerm} />\n      <Results items={results} term={term} />\n    </div>\n  );\n}\n\nfunction SearchBox({ value, onChange }) {\n  return <input value={value} onChange={(e) => onChange(e.target.value)} />;\n}", "file": "LessonsPage.jsx"},
  {"h": "القيمة والدالة"},
  {"p": "المكوّن الابن بيبقى «محكوم»: بياخد القيمة من فوق وبيبعت التغيير لفوق. ده النمط اللي بيخلي المكوّن قابل لإعادة الاستخدام، لأنه مش بيملك الحالة."},
  {"h": "متى ما ترفعش"},
  {"p": "لو الحالة بتخص مكوّن واحد بس ومش محتاجة حد تاني، سيبها جواه. رفع كل حاجة لفوق بيعمل ملف أب ضخم وprops كتير بلا فايدة."},
  {"tip": "اسأل: مين أول أب مشترك بيحتاج القيمة؟ الحالة تروح عنده بالظبط، مش أعلى."},
  {"warn": "لو لقيت نفسك بتمرر props عبر خمس مستويات، دي إشارة لاستخدام Context أو إعادة تقسيم المكوّنات."}
 ],
 "quiz": [
  {"q": "إمتى نرفع الحالة لفوق؟", "o": ["دايماً", "لما أكتر من مكوّن يحتاج نفس البيانات", "لما البيانات كبيرة", "لما فيه CSS"], "a": 1, "why": "الرفع بيوحّد مصدر البيانات بين المكوّنات المحتاجة."},
  {"q": "إيه شكل المكوّن المحكوم؟", "o": ["بيملك حالته", "بياخد القيمة ودالة التغيير من الأب", "مش بياخد props", "بيستخدم localStorage"], "a": 1, "why": "القيمة من فوق والتغيير بيرجع لفوق."},
  {"q": "إيه عيب رفع كل الحالة؟", "o": ["ملف أب ضخم وprops كتير", "بطء التحميل", "مشكلة في CSS", "مفيش عيب"], "a": 0, "why": "الحالة تترفع لأقرب أب محتاج بس."}
 ]
},
{
 "id": 18, "phase": "التنظيم", "min": 13, "video": "",
 "title": "تمرير الدوال وprops drilling",
 "blocks": [
  {"p": "الحالة في الأب والحدث في الابن البعيد: بتمرر دالة في السلسلة لحد ما توصل. الطريقة شغالة، لكن لما تطول بتبقى مزعجة."},
  {"h": "التمرير المباشر"},
  {"code": "function App() {\n  const [cart, setCart] = useState([]);\n  function add(item) {\n    setCart((c) => [...c, item]);\n  }\n  return <CoursePage onAdd={add} />;\n}\n\nfunction CoursePage({ onAdd }) {\n  return <LessonCard onAdd={onAdd} />;\n}\n\nfunction LessonCard({ onAdd }) {\n  return <button type=\"button\" onClick={() => onAdd({ id: 1 })}>أضف</button>;\n}", "file": "App.jsx"},
  {"h": "المشكلة"},
  {"p": "`CoursePage` مش محتاج `onAdd`، هو بس بيمررها. مع كل مستوى بيتضاف سطر بلا قيمة، وأي تغيير في الاسم بيلزم تعديل كل الملفات."},
  {"h": "الحل الأول: تقليل المستويات"},
  {"p": "لو الحالة اترفعت لمستوى قريب من مكان الاستخدام، السلسلة بتقصر. ده أرخص حل وأقل تعقيد."},
  {"h": "الحل التاني: Context"},
  {"code": "const CartContext = createContext(null);\n\nfunction App() {\n  const [cart, setCart] = useState([]);\n  return (\n    <CartContext.Provider value={{ cart, add: (i) => setCart((c) => [...c, i]) }}>\n      <CoursePage />\n    </CartContext.Provider>\n  );\n}", "file": "App.jsx"},
  {"p": "Context بتخلي أي مكوّن جوه الشجرة يقرأ القيمة من غير تمرير. مناسبة للبيانات العامة اللي بتحتاجها حاجات كتير: المستخدم، الثيم، السلة."},
  {"h": "تمرير مكوّن كامل"},
  {"p": "أحياناً الحل الأنضف إنك تمرر المكوّن نفسه كـ`children` بدل ما تمرر دالة عبر مستويات. المكوّن الأب بيركب الجزء اللي محتاج الحالة، والابن الأوسط ما بيعرفش حاجة عنها."},
  {"tip": "ابدأ بالتمرير العادي. Context لما تلاقي نفس القيمة بتتمرر في ٣ مستويات أو أكتر، أو لما المكوّنات الوسطى بتبقى مليانة props مش بتستخدمها."},
  {"warn": "Context مش حل لكل حاجة. لو حطيت كل الحالة فيه، كل مكوّن بيقرأ منها هيعيد العرض عند أي تغيير، والكود بيبقى غامض من غير مسار واضح للبيانات."}
 ],
 "quiz": [
  {"q": "إيه props drilling؟", "o": ["تمرير props عبر مستويات كتير", "تكرار المكوّنات", "استخدام Context", "تخزين الحالة"], "a": 0, "why": "سلسلة تمرير طويلة لمكوّنات وسيطة مش محتاجة القيمة."},
  {"q": "إمتى Context مناسب؟", "o": ["لكل حالة في التطبيق", "لبيانات مشتركة بين مكوّنات كتير", "للحالة المحلية", "لطلبات الشبكة"], "a": 1, "why": "بيوفر تمرير قيم مشتركة عبر مستويات."},
  {"q": "إيه بديل بسيط قبل Context؟", "o": ["رفع الحالة لمستوى أقرب", "استخدام localStorage", "تكرار الكود", "حذف المكوّنات"], "a": 0, "why": "تقليل المستويات بيحل أغلب الحالات."}
 ]
},
{
 "id": 19, "phase": "التنظيم", "min": 14, "video": "",
 "title": "useReducer للحالات المركّبة",
 "blocks": [
  {"p": "لما الحالة فيها حالات كتير مرتبطة، وكل حدث بيغيّر أكتر من قيمة، `useReducer` بيجمع التغييرات في مكان واحد واضح."},
  {"h": "الشكل"},
  {"code": "function reducer(state, action) {\n  switch (action.type) {\n    case 'start':\n      return { ...state, loading: true, error: '' };\n    case 'success':\n      return { loading: false, error: '', data: action.data };\n    case 'fail':\n      return { loading: false, error: action.message, data: null };\n    default:\n      return state;\n  }\n}", "file": "reducer.js"},
  {"h": "الاستخدام"},
  {"code": "function Lessons() {\n  const [state, dispatch] = useReducer(reducer, { loading: true, error: '', data: null });\n\n  useEffect(() => {\n    dispatch({ type: 'start' });\n    fetch('/api/lessons')\n      .then((r) => r.json())\n      .then((data) => dispatch({ type: 'success', data }))\n      .catch(() => dispatch({ type: 'fail', message: 'حصل خطأ' }));\n  }, []);\n\n  if (state.loading) return <p>بيتحمّل…</p>;\n  if (state.error) return <p role=\"alert\">{state.error}</p>;\n  return <ul>{state.data.map((l) => <li key={l.id}>{l.title}</li>)}</ul>;\n}", "file": "Lessons.jsx"},
  {"h": "ليه أنضف من useState"},
  {"p": "مع `useState` كنت محتاج ثلاث دالات منفصلة، وكل واحدة لازم تعرف تعمل إيه في التانيين. مع `useReducer` كل الانتقالات مكتوبة في دالة واحدة، وتقدر تختبرها لوحدها."},
  {"h": "اختبار الـreducer"},
  {"code": "import { reducer } from './reducer.js';\n\nconst before = { loading: false, error: '', data: null };\nconst after = reducer(before, { type: 'start' });\nconsole.log(after.loading === true);", "file": "reducer.test.js"},
  {"p": "الـreducer دالة نقية: نفس المدخلات بترجع نفس الناتج، ومفيش شبكة ولا تخزين جواها. وده اللي بيخليها سهلة الاختبار."},
  {"tip": "استخدم useReducer لو عندك ٣ أحداث أو أكتر بتغيّر نفس الحالة. لو حدث واحد بيغيّر قيمة واحدة، useState أبسط."},
  {"warn": "متعدّلش `state` جوه الـreducer، ارجع كائن جديد. التعديل المباشر بيكسر المقارنة وبيعرض واجهة غلط."}
 ],
 "quiz": [
  {"q": "إمتى useReducer أنسب من useState؟", "o": ["لما الحالة بسيطة", "لما فيه أحداث كتير بتغيّر نفس الحالة", "لما البيانات جاية من السيرفر", "دايماً"], "a": 1, "why": "بيجمع الانتقالات في دالة واحدة واضحة."},
  {"q": "إيه خصائص الـreducer الصح؟", "o": ["دالة نقية بترجع حالة جديدة", "بتعدل الحالة مباشرة", "بتعمل طلبات شبكة", "بتحفظ في localStorage"], "a": 0, "why": "النقاء بيخليها قابلة للاختبار."},
  {"q": "إيه اللي بترجعه useReducer؟", "o": ["الحالة بس", "الحالة ودالة dispatch", "مصفوفة حالات", "دالة تغيير واحدة"], "a": 1, "why": "dispatch بتبعت الأحداث للـreducer."}
 ]
},
{
 "id": 20, "phase": "التنظيم", "min": 14, "video": "",
 "title": "Context: مشاركة قيمة بدون تمرير",
 "blocks": [
  {"p": "Context بتخلي قيمة متاحة لأي مكوّن جوه شجرة معينة. بتتجنب تمرير نفس الخصيصة في كل مستوى."},
  {"h": "إنشاء السياق"},
  {"code": "import { createContext, useContext, useState } from 'react';\n\nconst ThemeContext = createContext('light');", "file": "theme.js"},
  {"h": "المزوّد"},
  {"code": "function App() {\n  const [theme, setTheme] = useState('light');\n\n  return (\n    <ThemeContext.Provider value={{ theme, setTheme }}>\n      <Header />\n      <Main />\n    </ThemeContext.Provider>\n  );\n}", "file": "App.jsx"},
  {"h": "الاستخدام"},
  {"code": "function Header() {\n  const { theme, setTheme } = useContext(ThemeContext);\n\n  return (\n    <header className={'header header--' + theme}>\n      <button type=\"button\" onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}>\n        بدّل الثيم\n      </button>\n    </header>\n  );\n}", "file": "Header.jsx"},
  {"p": "`useContext` بترجع القيمة من أقرب مزوّد فوق المكوّن. لو مفيش مزوّد، بترجع القيمة الافتراضية اللي اتعمل بيها `createContext`."},
  {"h": "قيمة افتراضية آمنة"},
  {"p": "خلي القيمة الافتراضية واضحة زي `null`، وبعدها ارمي خطأ لو المكوّن استخدم بره المزوّد. كده الخطأ بيظهر بدري وواضح بدل ما يبوظ العرض في مكان تاني."},
  {"code": "function useTheme() {\n  const ctx = useContext(ThemeContext);\n  if (!ctx) throw new Error('useTheme لازم يتستخدم جوه ThemeContext.Provider');\n  return ctx;\n}", "file": "useTheme.js"},
  {"h": "ملف منفصل"},
  {"p": "حط `createContext` في ملف لوحده، والـhook بتاعه كمان. كده أي مكوّن بيستورد الـhook من غير ما يعمل import circular مع ملف الأب."},
  {"tip": "اعمل hook صغير لكل سياق (`useTheme`, `useCart`). المكوّنات بتستورد الـhook، ومش محتاجة تعرف شكل الـcontext نفسه."},
  {"warn": "كل مكوّن بيقرأ من السياق بيعيد العرض لما قيمة المزوّد تتغير. لو القيمة كائن بيتعمل من جديد في كل عرض، كل المستهلكين هيعيدوا العرض باستمرار."}
 ],
 "quiz": [
  {"q": "إيه وظيفة useContext؟", "o": ["بتقرأ قيمة أقرب مزوّد للسياق", "بتعمل سياق جديد", "بتخزن الحالة", "بتلغي التمرير"], "a": 0, "why": "بترجع القيمة من المزوّد الأعلى."},
  {"q": "ليه نحط القيمة الافتراضية null مع فحص؟", "o": ["لتوفير الذاكرة", "لظهور خطأ واضح لو استُخدم بره المزوّد", "للسرعة", "لأنها إجبارية"], "a": 1, "why": "الفحص بيمنع أخطاء غامضة بعيدة عن السبب."},
  {"q": "إيه اللي بيسبب إعادة عرض زيادة مع Context؟", "o": ["قيمة المزوّد كائن جديد كل عرض", "استخدام hook", "وجود مزوّد واحد", "قراءة السياق"], "a": 0, "why": "المرجع الجديد بيتعامل معاه كتغيير في كل عرض."}
 ]
}
]

EX = {
 11: {
  'brief': 'اكتب مكوّن Notes فيه حالة مصفوفة، ودالة add(text) تضيف عنصر جديد بنسخة جديدة من المصفوفة، ودالة remove(id) تحذف بـfilter، واعرض العناصر بـmap مع key.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function Notes() {\n      const [notes, setNotes] = useState([]);\n\n      function add(text) {\n        setNotes([...notes, { id: Date.now(), text }]);\n      }\n\n      function remove(id) {\n        setNotes(notes.filter((n) => n.id !== id));\n      }\n\n      return (\n        <ul>\n          {notes.map((n) => (\n            <li key={n.id}>\n              {n.text}\n              <button type="button" onClick={() => remove(n.id)}>احذف</button>\n            </li>\n          ))}\n        </ul>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'الإضافة بنسخة جديدة مش push', 'js': "return /setNotes\\(\\[\\s*\\.\\.\\.notes/.test(code)&&!/notes\\.push/.test(code);"},
    {'t': 'الحذف بـfilter', 'js': "return /notes\\.filter\\(/.test(code);"},
    {'t': 'العرض بـmap وkey', 'js': "return /notes\\.map\\(/.test(code)&&/key=\\{n\\.id\\}/.test(code);"},
  ]},
 12: {
  'brief': 'اكتب مكوّن Signup فيه حالة كائن {name, email}، ودالة change واحدة بتستخدم [name]: value، وحقلين محكومين بـvalue وonChange.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function Signup() {\n      const [form, setForm] = useState({ name: \'\', email: \'\' });\n\n      function change(e) {\n        const { name, value } = e.target;\n        setForm({ ...form, [name]: value });\n      }\n\n      return (\n        <form>\n          <input name="name" value={form.name} onChange={change} />\n          <input name="email" type="email" value={form.email} onChange={change} />\n        </form>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'الحالة كائن فيه name وemail', 'js': "return /useState\\(\\{\\s*name:/.test(code)&&/email:/.test(code);"},
    {'t': 'التحديث بالمفتاح المحسوب', 'js': "return /\\[name\\]\\s*:\\s*value/.test(code);"},
    {'t': 'الحقول محكومة', 'js': "return /value=\\{form\\.name\\}/.test(code)&&/onChange=\\{change\\}/.test(code);"},
  ]},
 13: {
  'brief': 'اكتب مكوّن PageTitle بياخد title ويستخدم useEffect عشان يحدّث document.title، والاعتماديات تكون [title]، وبيرجع h1 بالعنوان.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useEffect } from \'react\';\n\n    function PageTitle({ title }) {\n      useEffect(() => {\n        document.title = title;\n      }, [title]);\n\n      return <h1>{title}</h1>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه useEffect بيحدّث العنوان', 'js': "return /useEffect\\(/.test(code)&&/document\\.title\\s*=/.test(code);"},
    {'t': 'الاعتماديات [title]', 'js': "return /\\}, \\[title\\]\\);/.test(code);"},
    {'t': 'بيرجع h1 بالعنوان', 'js': "return /<h1>\\{title\\}<\\/h1>/.test(code);"},
  ]},
 14: {
  'brief': 'اكتب مكوّن Lessons بيعمل جلب بيانات في useEffect فيه فحص res.ok وAbortController مع تنظيف، وحالة فيها loading وerror وdata، وبيعرض حالة التحميل والخطأ والقايمة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useEffect, useState } from \'react\';\n\n    function Lessons() {\n      const [state, setState] = useState({ loading: true, error: \'\', data: [] });\n\n      useEffect(() => {\n        const controller = new AbortController();\n        setState({ loading: true, error: \'\', data: [] });\n\n        fetch(\'/api/lessons\', { signal: controller.signal })\n          .then((res) => {\n            if (!res.ok) throw new Error(\'فشل\');\n            return res.json();\n          })\n          .then((data) => setState({ loading: false, error: \'\', data }))\n          .catch((err) => {\n            if (err.name === \'AbortError\') return;\n            setState({ loading: false, error: \'حصل خطأ\', data: [] });\n          });\n\n        return () => controller.abort();\n      }, []);\n\n      if (state.loading) return <p>بيتحمّل…</p>;\n      if (state.error) return <p role="alert">{state.error}</p>;\n      return <ul>{state.data.map((l) => <li key={l.id}>{l.title}</li>)}</ul>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه فحص res.ok', 'js': "return /!res\\.ok/.test(code);"},
    {'t': 'فيه AbortController وتنظيف', 'js': "return /new AbortController\\(\\)/.test(code)&&/return \\(\\) => controller\\.abort\\(\\)/.test(code);"},
    {'t': 'بيعرض حالة الخطأ بـrole', 'js': "return /role=\"alert\"/.test(code);"},
  ]},
 15: {
  'brief': 'اكتب مكوّن Countdown فيه useEffect بيعمل setInterval بينقص العداد، وبيرجع دالة تنظيف بتنادي clearInterval.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useEffect, useState } from \'react\';\n\n    function Countdown({ seconds }) {\n      const [left, setLeft] = useState(seconds);\n\n      useEffect(() => {\n        const id = setInterval(() => {\n          setLeft((n) => (n > 0 ? n - 1 : 0));\n        }, 1000);\n\n        return () => clearInterval(id);\n      }, [seconds]);\n\n      return <p>{left} ثانية</p>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه setInterval', 'js': "return /setInterval\\(/.test(code);"},
    {'t': 'فيه تنظيف بـclearInterval', 'js': "return /return \\(\\) => clearInterval\\(id\\)/.test(code);"},
    {'t': 'التحديث بدالة محدِّثة', 'js': "return /setLeft\\(\\(n\\) =>/.test(code);"},
  ]},
 16: {
  'brief': 'اكتب مكوّن Lessons فيه useEffect بيحمّل الدروس حسب page، والاعتماديات [page] بس، والدالة load معرّفة جوه التأثير، وبيرجع p فيه رقم الصفحة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useEffect, useState } from \'react\';\n\n    function Lessons({ page }) {\n      const [lessons, setLessons] = useState([]);\n\n      useEffect(() => {\n        function load() {\n          fetch(\'/api/lessons?page=\' + page)\n            .then((r) => r.json())\n            .then(setLessons);\n        }\n        load();\n      }, [page]);\n\n      return <p>صفحة {page}: {lessons.length} درس</p>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'الدالة معرّفة جوه التأثير', 'js': "return /useEffect\\(\\(\\) => \\{\\s*function load\\(/.test(code);"},
    {'t': 'الاعتماديات [page] بس', 'js': "return /\\}, \\[page\\]\\);/.test(code);"},
    {'t': 'مفيش تعطيل للتحذير', 'js': "return !/eslint-disable/.test(code);"},
  ]},
 17: {
  'brief': 'ارفع الحالة: اعمل LessonsPage فيه حالة term، ومررها لـSearchBox كـvalue مع دالة onChange، ولـResults كـterm، وخلي SearchBox مكوّن محكوم بدون حالة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function SearchBox({ value, onChange }) {\n      return <input value={value} onChange={(e) => onChange(e.target.value)} />;\n    }\n\n    function Results({ term }) {\n      return <p>بتبحث عن: {term}</p>;\n    }\n\n    function LessonsPage() {\n      const [term, setTerm] = useState(\'\');\n\n      return (\n        <div>\n          <SearchBox value={term} onChange={setTerm} />\n          <Results term={term} />\n        </div>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'الحالة في الأب', 'js': "return /function LessonsPage[\\s\\S]*useState\\(''\\)/.test(code);"},
    {'t': 'SearchBox محكوم بـvalue وonChange', 'js': "return /function SearchBox\\(\\{\\s*value,\\s*onChange\\s*\\}\\)/.test(code)&&/value=\\{value\\}/.test(code);"},
    {'t': 'Results بياخد term', 'js': "return /<Results term=\\{term\\} \\/>/.test(code);"},
  ]},
 18: {
  'brief': 'اعمل CartContext بـcreateContext، ومزوّد في App بيدي {cart, add}، واستخدمه في LessonCard بـuseContext عشان تضيف عنصر.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { createContext, useContext, useState } from \'react\';\n\n    const CartContext = createContext(null);\n\n    function App() {\n      const [cart, setCart] = useState([]);\n      const add = (item) => setCart((c) => [...c, item]);\n\n      return (\n        <CartContext.Provider value={{ cart, add }}>\n          <LessonCard />\n        </CartContext.Provider>\n      );\n    }\n\n    function LessonCard() {\n      const { add } = useContext(CartContext);\n      return <button type="button" onClick={() => add({ id: 1 })}>أضف</button>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه createContext', 'js': "return /createContext\\(/.test(code);"},
    {'t': 'فيه Provider بقيمة', 'js': "return /<CartContext\\.Provider value=/.test(code);"},
    {'t': 'الابن بيقرأ بـuseContext', 'js': "return /useContext\\(CartContext\\)/.test(code);"},
  ]},
 19: {
  'brief': 'اكتب reducer بياخد state وaction وبيتعامل مع start وsuccess وfail، وبيرجع كائن جديد في كل حالة، مع default بيرجع state.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function reducer(state, action) {\n      switch (action.type) {\n        case \'start\':\n          return { ...state, loading: true, error: \'\' };\n        case \'success\':\n          return { loading: false, error: \'\', data: action.data };\n        case \'fail\':\n          return { loading: false, error: action.message, data: null };\n        default:\n          return state;\n      }\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه switch على action.type', 'js': "return /switch\\s*\\(action\\.type\\)/.test(code);"},
    {'t': 'بيرجع نسخة جديدة من الحالة', 'js': "return /\\.\\.\\.state/.test(code);"},
    {'t': 'فيه default بيرجع state', 'js': "return /default:\\s*return state;/.test(code);"},
  ]},
 20: {
  'brief': 'اعمل ThemeContext بقيمة افتراضية، ومزوّد في App بيدي {theme, setTheme}، وhook اسمه useTheme بيقرأ السياق ويرمي خطأ لو مفيش مزوّد، واستخدمه في Header.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { createContext, useContext, useState } from \'react\';\n\n    const ThemeContext = createContext(null);\n\n    function useTheme() {\n      const ctx = useContext(ThemeContext);\n      if (!ctx) throw new Error(\'useTheme لازم يتستخدم جوه المزوّد\');\n      return ctx;\n    }\n\n    function App() {\n      const [theme, setTheme] = useState(\'light\');\n      return (\n        <ThemeContext.Provider value={{ theme, setTheme }}>\n          <Header />\n        </ThemeContext.Provider>\n      );\n    }\n\n    function Header() {\n      const { theme, setTheme } = useTheme();\n      return (\n        <button type="button" onClick={() => setTheme(theme === \'light\' ? \'dark\' : \'light\')}>\n          {theme}\n        </button>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه createContext بقيمة افتراضية null', 'js': "return /createContext\\(null\\)/.test(code);"},
    {'t': 'الـhook بيرمي خطأ لو مفيش مزوّد', 'js': "return /function useTheme[\\s\\S]*throw new Error/.test(code);"},
    {'t': 'الاستخدام من الـhook', 'js': "return /useTheme\\(\\)/.test(code)&&/ThemeContext\\.Provider/.test(code);"},
  ]},
}
