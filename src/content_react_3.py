# -*- coding: utf-8 -*-
# كورس React — الدروس 21 إلى 30

LESSONS = [
{
 "id": 21, "phase": "الأداء", "min": 12, "video": "",
 "title": "إعادة العرض: إمتى تقلق فعلاً",
 "blocks": [
  {"p": "كل تغيير حالة بيعيد عرض المكوّن وكل أبنائه. ده طبيعي وسريع في أغلب الحالات، والمشكلة بتبدأ لما فيه حسابات تقيلة أو قوايم طويلة بتعيد كل مرة."},
  {"h": "إيه اللي بيعيد العرض"},
  {"list": ["تغيير حالة في المكوّن نفسه.", "تغيير props جاية من الأب.", "تغيير قيمة في سياق بيقرأ منه.", "إعادة عرض الأب (بيعيد عرض أبنائه حتى لو props ما اتغيرتش، إلا لو اتغلفوا بـmemo)."]},
  {"h": "قيس قبل ما تحسّن"},
  {"p": "أداة React DevTools فيها خيار Highlight updates بيوريك إيه اللي بيعيد العرض. وقبلها، قيس الوقت: لو الصفحة بتستجيب في أقل من ٥٠ مللي، مفيش حاجة تتحسن."},
  {"code": "// قياس سريع في المتصفح\nconst t0 = performance.now();\nrenderExpensiveList(items);\nconsole.log('استغرق', Math.round(performance.now() - t0), 'مللي');", "file": "measure.js"},
  {"h": "المكسب الحقيقي"},
  {"p": "أكبر مكسب عادةً مش من memo، لكن من تقليل الشغل: قايمة أطول من اللازم، حسابات متكررة في كل صف، أو صورة كبيرة مش محسّنة."},
  {"h": "علامات إن فيه مشكلة"},
  {"list": ["الكتابة في حقل بتبقى بطيئة.", "التمرير بيهنج في قايمة طويلة.", "الكونسول فيه تحذير عن تحديثات كتير في وقت قصير."]},
  {"tip": "التحسين من غير قياس بيضيف تعقيد من غير فايدة. اتأكد إن فيه مشكلة الأول، وبعدين حسّن المكان اللي بيستهلك الوقت."},
  {"warn": "`React.memo` مش بتمنع إعادة العرض لو الخصيصة كائن أو دالة بيتعملوا من جديد في كل عرض. ساعتها محتاج useMemo وuseCallback كمان."}
 ],
 "quiz": [
  {"q": "إيه اللي بيسبب إعادة عرض الابن؟", "o": ["تغيير props أو إعادة عرض الأب", "تغيير CSS", "تحميل صورة", "فتح الكونسول"], "a": 0, "why": "الأب بيعيد عرض أبنائه، وتغيير props بيغير شكلهم."},
  {"q": "إيه أول خطوة قبل التحسين؟", "o": ["إضافة memo لكل مكان", "قياس المشكلة", "حذف المكوّنات", "استخدام Redux"], "a": 1, "why": "من غير قياس مش هتعرف فيه مشكلة أصلاً."},
  {"q": "إيه أكبر مكسب أداء عادةً؟", "o": ["تقليل الشغل نفسه", "زيادة المكوّنات", "استخدام CSS", "تكرار الحسابات"], "a": 0, "why": "تقليل العمل المطلوب أقوى من تغليف المكوّنات."}
 ]
},
{
 "id": 22, "phase": "الأداء", "min": 13, "video": "",
 "title": "useMemo: احسب مرة واحدة",
 "blocks": [
  {"p": "`useMemo` بتخزن نتيجة حساب غالي وبتعيده بس لما الاعتماديات تتغير. من غيرها، الحساب بيتنفذ مع كل عرض."},
  {"h": "الاستخدام"},
  {"code": "import { useMemo, useState } from 'react';\n\nfunction Search({ lessons }) {\n  const [term, setTerm] = useState('');\n\n  const results = useMemo(() => {\n    return lessons.filter((l) => l.title.includes(term));\n  }, [lessons, term]);\n\n  return (\n    <div>\n      <input value={term} onChange={(e) => setTerm(e.target.value)} />\n      <p>{results.length} نتيجة</p>\n    </div>\n  );\n}", "file": "Search.jsx"},
  {"h": "إمتى تستخدمها"},
  {"list": ["فلترة أو ترتيب مصفوفة كبيرة.", "حساب مجاميع أو إحصائيات.", "بناء كائن أو مصفوفة بتتمرر لمكوّن مغلف بـmemo."]},
  {"h": "إمتى ما تستخدمهاش"},
  {"p": "لو الحساب بسيط (جمع رقمين، قراءة خاصية)، `useMemo` بتضيف تعقيد وذاكرة أكتر من الفايدة. والحساب البسيط بيتنفذ أسرع من مقارنة الاعتماديات نفسها."},
  {"code": "// مش محتاج useMemo\nconst fullName = first + ' ' + last;\nconst total = price * qty;\n\n// محتاج useMemo\nconst sorted = useMemo(() => [...items].sort(byScore), [items]);", "file": "memo.js"},
  {"h": "المصفوفة بتتبني من جديد"},
  {"p": "الفايدة الكبيرة في `useMemo` مش الوقت، هي ثبات المرجع. لو بتبني مصفوفة بتتمرر لابن مغلف بـ`memo`، `useMemo` بتمنع الابن من إعادة العرض كل مرة."},
  {"tip": "استخدم useMemo لما تلاقي حساب متكرر بيستهلك وقت في الـprofiler. مش لكل سطر."},
  {"warn": "`useMemo` مش ضمان دائم: React ممكن ترمي القيمة المخزنة في حالات نادرة. اعتبرها تحسين أداء، مش مكان لتخزين حالة."}
 ],
 "quiz": [
  {"q": "إيه وظيفة useMemo؟", "o": ["بتخزن نتيجة حساب لحد ما الاعتماديات تتغير", "بتخزن حالة", "بتنفذ التأثيرات", "بتغيّر الـDOM"], "a": 0, "why": "تخزين نتيجة بين عمليات العرض."},
  {"q": "إمتى مش محتاج useMemo؟", "o": ["في حساب بسيط زي ضرب رقمين", "في فلترة قايمة كبيرة", "في ترتيب بيانات", "في بناء كائن لمكوّن memo"], "a": 0, "why": "الحسابات البسيطة أرخص من التخزين."},
  {"q": "إيه فايدة useMemo غير السرعة؟", "o": ["ثبات مرجع الكائن أو المصفوفة", "تقليل عدد المكوّنات", "منع الأخطاء", "تحسين CSS"], "a": 0, "why": "المرجع الثابت بيمنع إعادة عرض الأبناء المغلفين بـmemo."}
 ]
},
{
 "id": 23, "phase": "الأداء", "min": 13, "video": "",
 "title": "useCallback وReact.memo: منع إعادة العرض",
 "blocks": [
  {"p": "الدالة اللي بتتعمل في كل عرض ليها مرجع جديد، فالابن المغلف بـ`memo` بيعتبر إن props اتغيرت ويعيد العرض. `useCallback` بتثبت مرجع الدالة."},
  {"h": "المشكلة"},
  {"code": "function Parent() {\n  const [count, setCount] = useState(0);\n\n  // مرجع جديد كل عرض\n  const handleSave = () => console.log(count);\n\n  return (\n    <div>\n      <button type=\"button\" onClick={() => setCount(count + 1)}>{count}</button>\n      <SaveButton onSave={handleSave} />\n    </div>\n  );\n}", "file": "Parent.jsx"},
  {"h": "الحل"},
  {"code": "import { useCallback, useState, memo } from 'react';\n\nconst SaveButton = memo(function SaveButton({ onSave }) {\n  return <button type=\"button\" onClick={onSave}>احفظ</button>;\n});\n\nfunction Parent() {\n  const [count, setCount] = useState(0);\n  const handleSave = useCallback(() => setCount((c) => c + 1), []);\n\n  return (\n    <div>\n      <p>{count}</p>\n      <SaveButton onSave={handleSave} />\n    </div>\n  );\n}", "file": "Parent.jsx"},
  {"h": "مقارنة مخصصة"},
  {"code": "const Row = memo(\n  function Row({ item }) {\n    return <li>{item.title}</li>;\n  },\n  (prev, next) => prev.item.id === next.item.id\n);", "file": "Row.jsx"},
  {"p": "الدالة التانية في `memo` بتحدد إمتى نتجاهل إعادة العرض. استخدمها بس لو المقارنة الافتراضية غلط أو بطيئة."},
  {"h": "الاعتماديات في useCallback"},
  {"p": "نفس قاعدة `useEffect`: أي قيمة بتستخدمها الدالة جواها لازم تبقى في الاعتماديات، وإلا هتشتغل بقيمة قديمة."},
  {"code": "const handleRemove = useCallback((id) => {\n  setItems((items) => items.filter((i) => i.id !== id));\n}, []);", "file": "List.jsx"},
  {"p": "استخدام الدالة المحدِّثة جوه `useCallback` بيخلي الاعتماديات فاضية، لأن الدالة بتاخد الحالة الأحدث من React نفسها."},
  {"tip": "متغلّفش كل مكوّن بـmemo. ابدأ من المكان اللي القياس أثبت إنه بطيء، وبعدها ثبّت الدوال اللي بتتمرر له."},
  {"warn": "`memo` بتقارن الـprops بمقارنة سطحية. لو بتمرر كائن جديد كل عرض، المقارنة بتفشل دايمًا والتغليف بلا فايدة."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله useCallback؟", "o": ["بتثبت مرجع الدالة بين عمليات العرض", "بتنفذ الدالة مرة واحدة", "بتخزن نتيجة حساب", "بتلغي الأحداث"], "a": 0, "why": "نفس المرجع بيمنع الابن المغلف بـmemo من إعادة العرض."},
  {"q": "إمتى نستخدم مقارنة مخصصة في memo؟", "o": ["دايماً", "لما المقارنة الافتراضية مش مناسبة", "لما المكوّن صغير", "مش بنستخدمها"], "a": 1, "why": "بتحدد شروط تجاهل إعادة العرض."},
  {"q": "إيه فايدة الدالة المحدِّثة جوه useCallback؟", "o": ["بتسرّع الدالة", "بتخلي الاعتماديات فاضية مع أحدث حالة", "بتمنع الأخطاء", "بتخزن القيمة"], "a": 1, "why": "الدالة بتاخد الحالة الأحدث من React بدل إغلاق قيمة قديمة."}
 ]
},
{
 "id": 24, "phase": "الأداء", "min": 13, "video": "",
 "title": "تقسيم الكود: lazy وSuspense",
 "blocks": [
  {"p": "كل ما التطبيق يكبر، ملف الـJavaScript بيكبر معاه، والزائر بينزّل كود صفحات مش هيفتحها. التقسيم بيحمّل الجزء المطلوب بس."},
  {"h": "التحميل عند الحاجة"},
  {"code": "import { lazy, Suspense } from 'react';\n\nconst LessonEditor = lazy(() => import('./LessonEditor.jsx'));\n\nfunction LessonPage({ open }) {\n  return (\n    <div>\n      <h1>الدرس</h1>\n      {open && (\n        <Suspense fallback={<p>بيتحمّل المحرر…</p>}>\n          <LessonEditor />\n        </Suspense>\n      )}\n    </div>\n  );\n}", "file": "LessonPage.jsx"},
  {"p": "`lazy` بترجع مكوّناً بيحمّل ملفه عند أول عرض. `Suspense` بتعرض `fallback` وقت التحميل. من غير `Suspense`، React هترمي خطأ."},
  {"h": "تقسيم حسب المسار"},
  {"code": "const Home = lazy(() => import('./pages/Home.jsx'));\nconst Courses = lazy(() => import('./pages/Courses.jsx'));\nconst Exam = lazy(() => import('./pages/Exam.jsx'));", "file": "routes.jsx"},
  {"p": "تقسيم حسب المسار هو الأنفع في أغلب المواقع: الزائر بينزّل كود الصفحة اللي بيفتحها بس. الصفحة الرئيسية بتتحمل أسرع، والصفحات التانية بتتحمل لما تفتح."},
  {"h": "حاجات تستاهل التقسيم"},
  {"list": ["محرر أكواد أو مكتبة رسم.", "صفحات داخلية مش الكل بيفتحها.", "مودالات كبيرة.", "مكتبات تقيلة زي خرائط أو تقارير."]},
  {"h": "متقسّمش زيادة"},
  {"p": "كل ملف منفصل = طلب شبكة إضافي. تقسيم كل مكوّن صغير بيبطّأ التطبيق بدل ما يسرّعه. قسّم عند حدود واضحة: صفحة، نافذة، مكتبة كبيرة."},
  {"tip": "شوف حجم الملفات في تقرير البناء (`npm run build`) وشوف أكبر ملف. هو ده أول مكان يستاهل التقسيم."},
  {"warn": "`lazy` محتاجة أن الملف يكون export default، أو تحدد الـnamed export بنفسك: `lazy(() => import('./X.jsx').then(m => ({ default: m.X })))`."}
 ],
 "quiz": [
  {"q": "إيه وظيفة lazy؟", "o": ["بتحمّل المكوّن عند أول عرض", "بتخزن الحالة", "بتلغي المكوّن", "بتسرّع CSS"], "a": 0, "why": "تحميل مؤجل للكود المطلوب فقط."},
  {"q": "إيه اللي لازم يغلف lazy؟", "o": ["Suspense مع fallback", "Provider", "Fragment", "ErrorBoundary"], "a": 0, "why": "Suspense بيعرض بديل وقت التحميل."},
  {"q": "إيه عيب التقسيم الزيادة؟", "o": ["طلبات شبكة كتير", "زيادة حجم الملف", "بطء CSS", "مشكلة في الحالة"], "a": 0, "why": "كل ملف منفصل بيحتاج طلب إضافي."}
 ]
},
{
 "id": 25, "phase": "المراجع والنماذج", "min": 13, "video": "",
 "title": "useRef للوصول لعنصر في الصفحة",
 "blocks": [
  {"p": "محتاج تعمل focus على حقل، أو تعمل scroll لعنصر، أو تشغّل فيديو؟ `useRef` بتديك مرجع مباشر لعنصر DOM من غير ما تعيد العرض."},
  {"h": "الاستخدام"},
  {"code": "import { useRef } from 'react';\n\nfunction SearchForm() {\n  const inputRef = useRef(null);\n\n  function focusInput() {\n    inputRef.current.focus();\n  }\n\n  return (\n    <div>\n      <input ref={inputRef} type=\"search\" />\n      <button type=\"button\" onClick={focusInput}>ركّز على البحث</button>\n    </div>\n  );\n}", "file": "SearchForm.jsx"},
  {"p": "`inputRef.current` بتبقى العنصر بعد أول عرض. قبل العرض بتكون `null`، فمتحاولش تقراها في جسم المكوّن."},
  {"h": "التمرير لعنصر"},
  {"code": "function Chat({ messages }) {\n  const endRef = useRef(null);\n\n  useEffect(() => {\n    endRef.current?.scrollIntoView({ behavior: 'smooth' });\n  }, [messages.length]);\n\n  return (\n    <div>\n      {messages.map((m) => <p key={m.id}>{m.text}</p>)}\n      <div ref={endRef} />\n    </div>\n  );\n}", "file": "Chat.jsx"},
  {"h": "تمرير المرجع لمكوّن"},
  {"p": "في React 19، المكوّن بياخد `ref` كخصيصة عادية. في النسخ الأقدم، لازم تغلف المكوّن بـ`forwardRef` عشان تقدر تمرر المرجع."},
  {"code": "function Field({ label, ...rest }) {\n  return (\n    <label>\n      {label}\n      <input {...rest} />\n    </label>\n  );\n}", "file": "Field.jsx"},
  {"h": "متى ما تستخدمهاش"},
  {"p": "متحاولش تقرا قيمة حقل من الـref عشان تعرضها. القيمة المعروضة مكانها الحالة، والـref للحاجات اللي مش جزء من العرض: focus، scroll، تحكم في فيديو."},
  {"tip": "استخدم `ref.current?.` دايمًا مع optional chaining، لأن المرجع ممكن يكون null في أول عرض أو بعد إزالة العنصر."},
  {"warn": "التعديل على DOM مباشرة من خلال ref بيتخطى React. لو عدّلت نص أو كلاس React مسؤولة عنه، التعديل هيضيع في أول إعادة عرض."}
 ],
 "quiz": [
  {"q": "إيه وظيفة useRef مع عنصر؟", "o": ["بتديك مرجع للعنصر من غير إعادة عرض", "بتخزن الحالة", "بتعيد العرض", "بتلغي الأحداث"], "a": 0, "why": "مرجع مباشر للعنصر."},
  {"q": "إمتى ref.current بيبقى متاح؟", "o": ["قبل العرض", "بعد أول عرض", "بعد التحميل الكامل بس", "دايماً"], "a": 1, "why": "العنصر بيتحط في المرجع بعد العرض."},
  {"q": "إمتى نستخدم ref بدل الحالة؟", "o": ["لعرض قيمة الحقل", "لأشياء مش جزء من العرض زي focus وscroll", "لكل حاجة", "في الفورمات بس"], "a": 1, "why": "الـref للحاجات اللي مش محتاجة إعادة عرض."}
 ]
},
{
 "id": 26, "phase": "المراجع والنماذج", "min": 12, "video": "",
 "title": "useRef للقيم اللي ما بتحتاجش عرض",
 "blocks": [
  {"p": "مش كل قيمة لازم تعيد العرض لما تتغير. بعض القيم بتتغير كتير وبتحتاج تتقرا وقت الحدث بس: وقت آخر ضغطة، مؤقت، عدّاد محاولات."},
  {"h": "الفرق عن الحالة"},
  {"code": "function Form() {\n  const [value, setValue] = useState('');\n  const renders = useRef(0);\n\n  renders.current += 1;\n\n  return (\n    <div>\n      <input value={value} onChange={(e) => setValue(e.target.value)} />\n      <p>عدد العروض: {renders.current}</p>\n    </div>\n  );\n}", "file": "Form.jsx"},
  {"p": "`renders.current` بيتغير من غير ما يعيد العرض. الحالة بتعيد العرض، والـref بيحتفظ بالقيمة بين العروض من غير ما يسببها."},
  {"h": "مؤقت في ref"},
  {"code": "function Search() {\n  const [term, setTerm] = useState('');\n  const timer = useRef(null);\n\n  function change(e) {\n    const value = e.target.value;\n    setTerm(value);\n    clearTimeout(timer.current);\n    timer.current = setTimeout(() => runSearch(value), 300);\n  }\n\n  return <input value={term} onChange={change} />;\n}", "file": "Search.jsx"},
  {"h": "آخر قيمة"},
  {"code": "function Tracker({ value }) {\n  const previous = useRef(value);\n\n  useEffect(() => {\n    previous.current = value;\n  }, [value]);\n\n  return <p>كان {previous.current} وبقى {value}</p>;\n}", "file": "Tracker.jsx"},
  {"h": "قاعدة الاختيار"},
  {"list": ["القيمة بتظهر في الصفحة؟ حالة.", "القيمة بتتقرا وقت حدث بس؟ ref.", "تغيير القيمة لازم يعيد العرض؟ حالة."]},
  {"tip": "الـref بتخليك تقرا أحدث قيمة جوه دالة قديمة من غير ما تضيفها للاعتماديات. مفيدة في مؤقتات وطلبات الشبكة."},
  {"warn": "قراءة `ref.current` في جسم المكوّن للعرض غير موثوقة، لأن React ما بتعيدش العرض لما الـref يتغير. لو القيمة بتظهر للمستخدم، خليها حالة."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين الحالة والـref؟", "o": ["الحالة بتعيد العرض والـref لأ", "الـref أسرع", "الحالة بتتمسح", "مفيش فرق"], "a": 0, "why": "تغيير الحالة بيعيد العرض، والـref بيحتفظ بالقيمة بس."},
  {"q": "إمتى نستخدم ref لقيمة؟", "o": ["لما القيمة تظهر في الصفحة", "لما القيمة تتحتاج في حدث أو مؤقت بس", "لكل قيمة", "للقيم اللي بتتحفظ"], "a": 1, "why": "القيم غير المعروضة مش محتاجة إعادة عرض."},
  {"q": "ليه قراءة ref.current في العرض غير موثوقة؟", "o": ["لأنها بطيئة", "لأن React مش بتعيد العرض لما الـref يتغير", "لأنها null دايماً", "لأنها بتتمسح"], "a": 1, "why": "مفيش إعادة عرض مرتبطة بتغيير الـref."}
 ]
},
{
 "id": 27, "phase": "المراجع والنماذج", "min": 14, "video": "",
 "title": "نموذج كامل: تحقق ورسائل خطأ",
 "blocks": [
  {"p": "نموذج محترم بيقول للمستخدم إيه الغلط وفين، وبيمنعه من الإرسال لحد ما البيانات تبقى سليمة، وبيمنع الضغط المتكرر."},
  {"h": "الحالة"},
  {"code": "const [form, setForm] = useState({ email: '', password: '' });\nconst [errors, setErrors] = useState({});\nconst [sending, setSending] = useState(false);", "file": "Signup.jsx"},
  {"h": "التحقق"},
  {"code": "function validate(values) {\n  const next = {};\n  if (!values.email.includes('@')) next.email = 'اكتب إيميل صحيح';\n  if (values.password.length < 8) next.password = 'كلمة السر ٨ حروف على الأقل';\n  return next;\n}", "file": "validate.js"},
  {"h": "الإرسال"},
  {"code": "async function submit(e) {\n  e.preventDefault();\n  const next = validate(form);\n  setErrors(next);\n  if (Object.keys(next).length) return;\n\n  setSending(true);\n  try {\n    await sendSignup(form);\n    setDone(true);\n  } catch (err) {\n    setErrors({ form: 'مش قادرين نرسل. جرّب تاني.' });\n  } finally {\n    setSending(false);\n  }\n}", "file": "Signup.jsx"},
  {"h": "العرض"},
  {"code": "<label>\n  الإيميل\n  <input\n    name=\"email\"\n    value={form.email}\n    onChange={change}\n    aria-invalid={!!errors.email}\n    aria-describedby={errors.email ? 'email-error' : undefined}\n  />\n</label>\n{errors.email && <p id=\"email-error\" className=\"error\">{errors.email}</p>}", "file": "Signup.jsx"},
  {"p": "`aria-invalid` و`aria-describedby` بيربطوا رسالة الخطأ بالحقل، فقارئ الشاشة بيقول للمستخدم إيه المشكلة. ده مش تفصيلة شكل، هو الفرق بين فورم مفهوم وفورم غامض."},
  {"h": "منع الضغط المتكرر"},
  {"p": "زرار الإرسال بيتقفل بـ`disabled={sending}` وقت الإرسال. من غير كده، المستخدم بيضغط مرتين وبيتبعت طلبين."},
  {"tip": "خلي التحقق في دالة منفصلة بتاخد القيم وبترجع الأخطاء. تقدر تختبرها لوحدها، وتستخدمها في الفورم وفي أي مكان تاني."},
  {"warn": "التحقق في المتصفح للراحة بس. أي بيانات بتوصل السيرفر لازم تتحقق تاني هناك، لأن حد يقدر يبعت الطلب من غير صفحتك."}
 ],
 "quiz": [
  {"q": "إيه فايدة aria-describedby؟", "o": ["بيربط رسالة الخطأ بالحقل لقارئ الشاشة", "بيغير لون الحقل", "بيلغي التحقق", "بيخزن القيمة"], "a": 0, "why": "بيربط الحقل برسالته في الوصولية."},
  {"q": "ليه بنقفل زرار الإرسال وقت الإرسال؟", "o": ["لتحسين الشكل", "لمنع إرسال طلبات مكررة", "لتوفير الذاكرة", "لأنه مش شغال"], "a": 1, "why": "الضغط المتكرر بيبعت طلبات متعددة."},
  {"q": "التحقق في المتصفح كفاية؟", "o": ["أيوه", "لأ، لازم تحقق تاني على السيرفر", "بس في الموبايل", "لو الفورم طويل"], "a": 1, "why": "أي حد يقدر يبعت الطلب من غير الصفحة."}
 ]
},
{
 "id": 28, "phase": "المراجع والنماذج", "min": 13, "video": "",
 "title": "الحالة المركّبة: كائنات ومصفوفات جوه بعض",
 "blocks": [
  {"p": "الحالة الحقيقية نادراً ما تكون رقم. غالباً كائن فيه كائنات ومصفوفات، والتحديث الآمن بيحتاج نسخ المستوى اللي بتغيّره."},
  {"h": "الشكل"},
  {"code": "const [profile, setProfile] = useState({\n  name: 'بشوي',\n  address: { city: 'القاهرة', street: 'شارع ٩' },\n  skills: ['HTML', 'CSS'],\n});", "file": "Profile.jsx"},
  {"h": "تحديث مستوى جوه مستوى"},
  {"code": "function setCity(city) {\n  setProfile({\n    ...profile,\n    address: { ...profile.address, city },\n  });\n}", "file": "Profile.jsx"},
  {"p": "لازم تنسخ كل مستوى في الطريق. لو كتبت `{ ...profile, address: profile.address }` وعدّلت `city` بعدها، بتعدّل الأصل."},
  {"h": "تحديث مصفوفة جوه كائن"},
  {"code": "function addSkill(skill) {\n  setProfile({ ...profile, skills: [...profile.skills, skill] });\n}\n\nfunction removeSkill(skill) {\n  setProfile({ ...profile, skills: profile.skills.filter((s) => s !== skill) });\n}", "file": "Profile.jsx"},
  {"h": "التحديث بالدالة"},
  {"code": "setProfile((p) => ({\n  ...p,\n  address: { ...p.address, city },\n}));", "file": "Profile.jsx"},
  {"p": "الدالة بتاخد أحدث حالة، وده مهم لو أكتر من تحديث حصل في نفس الحدث."},
  {"h": "متى تقسم الحالة"},
  {"p": "لو التحديث بقى معقد جداً، قسّم الحالة لأجزاء مستقلة: `name` حالة، و`address` حالة، و`skills` حالة. كل جزء بيتحدث لوحده، والكود بيبقى أوضح."},
  {"tip": "استخدم `useReducer` لما الحالة المركّبة بتتغير بأكتر من طريقة. منطق التحديث كله بيبقى في دالة واحدة قابلة للاختبار."},
  {"warn": "النسخ السطحي `{ ...obj }` بينسخ المستوى الأول بس. أي كائن أو مصفوفة جوه الكائن بيفضل مشترك مع الأصل، فتعديله بيغيّر الأصل."}
 ],
 "quiz": [
  {"q": "إزاي تحدّث حقل جوه كائن جوه كائن؟", "o": ["تعدّل الحقل مباشرة", "تنسخ كل مستوى في الطريق", "تحذف الحالة", "تستخدم ref"], "a": 1, "why": "كل مستوى محتاج نسخة جديدة عشان التغيير يظهر."},
  {"q": "إيه اللي بيعمله النسخ السطحي؟", "o": ["بينسخ كل المستويات", "بينسخ المستوى الأول بس", "مش بينسخ حاجة", "بيحذف الأصل"], "a": 1, "why": "الكائنات الداخلية بتفضل مشتركة."},
  {"q": "إمتى نقسم الحالة لأجزاء؟", "o": ["لما التحديث يبقى معقد جداً", "دايماً", "لما الحالة صغيرة", "مش بنقسمها"], "a": 0, "why": "التقسيم بيبسّط التحديث والقراءة."}
 ]
},
{
 "id": 29, "phase": "التوجيه", "min": 13, "video": "",
 "title": "React Router: صفحات في تطبيق واحد",
 "blocks": [
  {"p": "تطبيق React صفحة واحدة، والتنقل بين الصفحات بيحصل من غير تحميل جديد. React Router بتربط الرابط بمكوّن، فكل مسار بيعرض مكوّنه."},
  {"h": "التثبيت"},
  {"p": "ثبّت المكتبة بأمر `npm install react-router-dom`، وبعدها غلّف التطبيق بـ`BrowserRouter` وحدد المسارات."},
  {"h": "المسارات"},
  {"code": "import { BrowserRouter, Routes, Route } from 'react-router-dom';\n\nfunction App() {\n  return (\n    <BrowserRouter>\n      <Routes>\n        <Route path=\"/\" element={<Home />} />\n        <Route path=\"/courses\" element={<Courses />} />\n        <Route path=\"/courses/:id\" element={<CoursePage />} />\n      </Routes>\n    </BrowserRouter>\n  );\n}", "file": "App.jsx"},
  {"h": "التنقل"},
  {"code": "import { Link, NavLink } from 'react-router-dom';\n\nfunction Nav() {\n  return (\n    <nav>\n      <Link to=\"/\">الرئيسية</Link>\n      <NavLink to=\"/courses\" className={({ isActive }) => (isActive ? 'is-active' : '')}>\n        الكورسات\n      </NavLink>\n    </nav>\n  );\n}", "file": "Nav.jsx"},
  {"p": "`Link` بتغيّر الرابط من غير إعادة تحميل الصفحة. لو استخدمت `<a href>`, المتصفح بيعمل طلب جديد وبيضيع حالة التطبيق."},
  {"h": "التنقل من كود"},
  {"code": "import { useNavigate } from 'react-router-dom';\n\nfunction SaveButton() {\n  const navigate = useNavigate();\n  return (\n    <button type=\"button\" onClick={() => navigate('/courses')}>\n      ارجع للكورسات\n    </button>\n  );\n}", "file": "SaveButton.jsx"},
  {"h": "صفحة 404"},
  {"code": "<Route path=\"*\" element={<NotFound />} />", "file": "App.jsx"},
  {"tip": "حدد مسار `*` من الأول. من غيره، أي رابط غلط بيعرض صفحة فاضية والمستخدم مش فاهم حصل إيه."},
  {"warn": "على السيرفر لازم كل المسارات ترجع `index.html`. من غير الإعداد ده، تحديث الصفحة على مسار داخلي بيرجع 404 من السيرفر."}
 ],
 "quiz": [
  {"q": "إيه وظيفة Route؟", "o": ["بتربط مسار بمكوّن", "بتعمل رابط", "بتخزن الحالة", "بتجيب بيانات"], "a": 0, "why": "كل مسار بيعرض المكوّن المحدد له."},
  {"q": "ليه نستخدم Link مش a؟", "o": ["لأن a مش شغال", "لأن Link بتغيّر الرابط من غير إعادة تحميل", "لأن Link أسرع في CSS", "لأن a ممنوع"], "a": 1, "why": "التحميل الجديد بيضيع حالة التطبيق."},
  {"q": "إيه فايدة المسار *؟", "o": ["بيعرض صفحة 404", "بيعمل تحويل", "بيحمي المسارات", "بيخزن المسار"], "a": 0, "why": "بيلتقط أي رابط غير معروف."}
 ]
},
{
 "id": 30, "phase": "التوجيه", "min": 13, "video": "",
 "title": "مسارات ديناميكية ومعاملات الرابط",
 "blocks": [
  {"p": "صفحة درس واحدة بتخدم ستين درس. المعامل في الرابط (`/learn/js/12`) هو اللي بيحدد أي درس، والمكوّن بيقراه ويجيب بياناته."},
  {"h": "تعريف المسار"},
  {"code": "<Route path=\"/learn/:course/:lesson\" element={<LessonPage />} />", "file": "App.jsx"},
  {"h": "قراءة المعاملات"},
  {"code": "import { useParams } from 'react-router-dom';\n\nfunction LessonPage() {\n  const { course, lesson } = useParams();\n\n  useEffect(() => {\n    loadLesson(course, lesson);\n  }, [course, lesson]);\n\n  return <h1>{course} — درس {lesson}</h1>;\n}", "file": "LessonPage.jsx"},
  {"p": "المعاملات بتيجي كنصوص دايمًا، حتى لو شكلها رقم. لو محتاج رقم، حوّله بنفسك وتأكد إنه صالح."},
  {"h": "حالة في الرابط"},
  {"code": "import { useSearchParams } from 'react-router-dom';\n\nfunction Search() {\n  const [params, setParams] = useSearchParams();\n  const term = params.get('q') || '';\n\n  return (\n    <input\n      value={term}\n      onChange={(e) => setParams({ q: e.target.value })}\n    />\n  );\n}", "file": "Search.jsx"},
  {"p": "الفلتر أو البحث في الرابط معناه إن المستخدم يقدر يشارك النتيجة، والرجوع للخلف بيرجّعه لنفس الحالة. ده مكسب كبير بمجهود صغير."},
  {"h": "معامل غير صالح"},
  {"code": "const id = Number(lesson);\nif (!Number.isInteger(id) || id < 1) {\n  return <p>رقم الدرس مش صحيح.</p>;\n}", "file": "LessonPage.jsx"},
  {"tip": "خلي كل حالة صفحة مهمة في الرابط: الفلتر، الصفحة، التبويب. الحالة اللي في الرابط بتفضل بعد التحديث والمشاركة."},
  {"warn": "المعاملات جاية من المستخدم. اتحقق منها قبل أي استخدام: رقم صالح، قيمة من قايمة معروفة، أو معرّف موجود فعلاً."}
 ],
 "quiz": [
  {"q": "إيه useParams؟", "o": ["بتقرا معاملات المسار", "بتغيّر المسار", "بتخزن الحالة", "بتعمل رابط"], "a": 0, "why": "بترجع قيم المتغيرات في المسار."},
  {"q": "إيه نوع قيم المعاملات؟", "o": ["أرقام", "نصوص دايمًا", "بوليان", "كائنات"], "a": 1, "why": "لازم تحوّلها لو محتاج رقم."},
  {"q": "ليه نحط البحث في الرابط؟", "o": ["للمشاركة والرجوع لنفس الحالة", "لأنه أسرع", "لتوفير الذاكرة", "لأن الحالة مش شغالة"], "a": 0, "why": "الرابط بيحفظ الحالة ويسمح بمشاركتها."}
 ]
}
]

EX = {
 21: {
  'brief': 'اكتب مكوّن Search فيه حالة term وقايمة results محسوبة، وعلّق بسطر واحد يوضح إن القياس قبل التحسين أهم. المطلوب: قايمة من lessons بتتفلتر بـterm.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    // قيس الأول: التحسين من غير قياس تعقيد بلا فايدة\n    function Search({ lessons }) {\n      const [term, setTerm] = useState(\'\');\n      const results = lessons.filter((l) => l.title.includes(term));\n\n      return (\n        <div>\n          <input value={term} onChange={(e) => setTerm(e.target.value)} />\n          <p>{results.length} نتيجة</p>\n        </div>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه حالة term', 'js': "return /useState\\(''\\)/.test(code);"},
    {'t': 'الفلترة بتحصل في العرض', 'js': "return /lessons\\.filter\\(/.test(code);"},
    {'t': 'فيه تعليق عن القياس', 'js': "return /قيس/.test(code);"},
  ]},
 22: {
  'brief': 'اكتب مكوّن Search بيستخدم useMemo لفلترة lessons حسب term، والاعتماديات [lessons, term]، وبيعرض عدد النتائج.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useMemo, useState } from \'react\';\n\n    function Search({ lessons }) {\n      const [term, setTerm] = useState(\'\');\n\n      const results = useMemo(() => {\n        return lessons.filter((l) => l.title.includes(term));\n      }, [lessons, term]);\n\n      return (\n        <div>\n          <input value={term} onChange={(e) => setTerm(e.target.value)} />\n          <p>{results.length} نتيجة</p>\n        </div>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه useMemo', 'js': "return /useMemo\\(\\(\\) =>/.test(code);"},
    {'t': 'الاعتماديات [lessons, term]', 'js': "return /\\}, \\[lessons, term\\]\\);/.test(code);"},
    {'t': 'الفايدة إن المرجع ثابت', 'js': "return /useMemo/.test(code)&&/filter/.test(code);"},
  ]},
 23: {
  'brief': 'اكتب مكوّن SaveButton مغلف بـmemo، وأب فيه حالة count ودالة handleSave مغلفة بـuseCallback بترجع setCount((c) => c + 1)، ويمررها كـonSave.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { memo, useCallback, useState } from \'react\';\n\n    const SaveButton = memo(function SaveButton({ onSave }) {\n      return <button type="button" onClick={onSave}>احفظ</button>;\n    });\n\n    function Parent() {\n      const [count, setCount] = useState(0);\n      const handleSave = useCallback(() => setCount((c) => c + 1), []);\n\n      return (\n        <div>\n          <p>{count}</p>\n          <SaveButton onSave={handleSave} />\n        </div>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'SaveButton مغلف بـmemo', 'js': "return /memo\\(function SaveButton/.test(code);"},
    {'t': 'الدالة مغلفة بـuseCallback', 'js': "return /useCallback\\(\\(\\) => setCount\\(\\(c\\) => c \\+ 1\\), \\[\\]\\)/.test(code);"},
    {'t': 'بتمرر الدالة للابن', 'js': "return /<SaveButton onSave=\\{handleSave\\} \\/>/.test(code);"},
  ]},
 24: {
  'brief': 'اكتب ملف مسارات فيه Home وCourses محمّلين بـlazy، وSuspense بيعرض fallback فيه «بيتحمّل»، وRoutes فيها مسارين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { lazy, Suspense } from \'react\';\n    import { Routes, Route } from \'react-router-dom\';\n\n    const Home = lazy(() => import(\'./pages/Home.jsx\'));\n    const Courses = lazy(() => import(\'./pages/Courses.jsx\'));\n\n    function App() {\n      return (\n        <Suspense fallback={<p>بيتحمّل…</p>}>\n          <Routes>\n            <Route path="/" element={<Home />} />\n            <Route path="/courses" element={<Courses />} />\n          </Routes>\n        </Suspense>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه lazy للمسارات', 'js': "return /lazy\\(\\(\\) => import\\(/.test(code);"},
    {'t': 'فيه Suspense بـfallback', 'js': "return /<Suspense fallback=\\{/.test(code);"},
    {'t': 'فيه مسارين على الأقل', 'js': "return (code.match(/<Route /g)||[]).length>=2;"},
  ]},
 25: {
  'brief': 'اكتب مكوّن SearchForm فيه useRef للـinput، وزرار بينادي focus على ref.current، والحقل مربوط بـref.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useRef } from \'react\';\n\n    function SearchForm() {\n      const inputRef = useRef(null);\n\n      function focusInput() {\n        inputRef.current.focus();\n      }\n\n      return (\n        <div>\n          <input ref={inputRef} type="search" />\n          <button type="button" onClick={focusInput}>ركّز</button>\n        </div>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه useRef(null)', 'js': "return /useRef\\(null\\)/.test(code);"},
    {'t': 'الحقل مربوط بـref', 'js': "return /ref=\\{inputRef\\}/.test(code);"},
    {'t': 'الدالة بتنادي focus', 'js': "return /inputRef\\.current\\.focus\\(\\)/.test(code);"},
  ]},
 26: {
  'brief': 'اكتب مكوّن Search فيه حالة term وref اسمه timer، ودالة change بتعمل clearTimeout وتضبط setTimeout جديد بـ300 مللي.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useRef, useState } from \'react\';\n\n    function Search() {\n      const [term, setTerm] = useState(\'\');\n      const timer = useRef(null);\n\n      function change(e) {\n        const value = e.target.value;\n        setTerm(value);\n        clearTimeout(timer.current);\n        timer.current = setTimeout(() => console.log(value), 300);\n      }\n\n      return <input value={term} onChange={change} />;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه ref للمؤقت', 'js': "return /useRef\\(null\\)/.test(code)&&/timer/.test(code);"},
    {'t': 'بيستخدم clearTimeout على timer.current', 'js': "return /clearTimeout\\(timer\\.current\\)/.test(code);"},
    {'t': 'بيضبط مؤقت جديد 300', 'js': "return /setTimeout\\([\\s\\S]{0,80}300\\)/.test(code);"},
  ]},
 27: {
  'brief': 'اكتب دالة validate(values) بترجع كائن أخطاء: إيميل من غير @ خطأ، وكلمة سر أقل من ٨ حروف خطأ، وكائن فاضي لو سليم. واربط الحقل بـaria-invalid.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    function validate(values) {\n      const next = {};\n      if (!values.email.includes(\'@\')) next.email = \'اكتب إيميل صحيح\';\n      if (values.password.length < 8) next.password = \'كلمة السر ٨ حروف على الأقل\';\n      return next;\n    }\n\n    function Field({ errors }) {\n      return <input aria-invalid={!!errors.email} aria-describedby="email-error" />;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة validate', 'js': "return /function validate\\(values\\)/.test(code);"},
    {'t': 'بترجع كائن أخطاء فاضي لو سليم', 'js': "return /const next = \\{\\}/.test(code)&&/return next/.test(code);"},
    {'t': 'فيه aria-invalid', 'js': "return /aria-invalid=\\{/.test(code);"},
  ]},
 28: {
  'brief': 'اكتب دالة setCity بتحدّث profile.address.city بنسخ المستوى الأول والتاني، ودالة addSkill تضيف مهارة لمصفوفة جوه الكائن بنسخة جديدة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useState } from \'react\';\n\n    function Profile() {\n      const [profile, setProfile] = useState({\n        name: \'بشوي\',\n        address: { city: \'القاهرة\', street: \'شارع ٩\' },\n        skills: [\'HTML\'],\n      });\n\n      function setCity(city) {\n        setProfile({\n          ...profile,\n          address: { ...profile.address, city },\n        });\n      }\n\n      function addSkill(skill) {\n        setProfile({ ...profile, skills: [...profile.skills, skill] });\n      }\n\n      return <p>{profile.address.city} — {profile.skills.length}</p>;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيستخدم التحديث بدالة', 'js': "return /setProfile\\(\\{/.test(code);"},
    {'t': 'بينسخ العنوان قبل التعديل', 'js': "return /address: \\{ \\.\\.\\.profile\\.address, city \\}/.test(code);"},
    {'t': 'المهارة بتتضاف بنسخة جديدة', 'js': "return /skills: \\[\\.\\.\\.profile\\.skills, skill\\]/.test(code);"},
  ]},
 29: {
  'brief': 'اكتب App فيه BrowserRouter وRoutes فيها الرئيسية و/courses ومسار * لصفحة NotFound، وNav فيه Link وNavLink لكل مسار.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { BrowserRouter, Routes, Route, Link, NavLink } from \'react-router-dom\';\n\n    function Nav() {\n      return (\n        <nav>\n          <Link to="/">الرئيسية</Link>\n          <NavLink to="/courses">الكورسات</NavLink>\n        </nav>\n      );\n    }\n\n    function App() {\n      return (\n        <BrowserRouter>\n          <Nav />\n          <Routes>\n            <Route path="/" element={<p>الرئيسية</p>} />\n            <Route path="/courses" element={<p>الكورسات</p>} />\n            <Route path="*" element={<p>الصفحة مش موجودة</p>} />\n          </Routes>\n        </BrowserRouter>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه BrowserRouter وRoutes', 'js': "return /<BrowserRouter>/.test(code)&&/<Routes>/.test(code);"},
    {'t': 'فيه مسار *', 'js': "return /path=\"\\*\"/.test(code);"},
    {'t': 'فيه Link وNavLink', 'js': "return /<Link to=/.test(code)&&/<NavLink to=/.test(code);"},
  ]},
 30: {
  'brief': 'اكتب LessonPage بتقرا course وlesson من useParams، وتتحقق إن lesson رقم صالح، وتعرض عنوان، وتستخدم useSearchParams لقراءة q.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="root"></div>\n  <script type="text/babel">\n    import { useParams, useSearchParams } from \'react-router-dom\';\n\n    function LessonPage() {\n      const { course, lesson } = useParams();\n      const [params] = useSearchParams();\n      const id = Number(lesson);\n\n      if (!Number.isInteger(id) || id < 1) {\n        return <p>رقم الدرس مش صحيح.</p>;\n      }\n\n      return (\n        <h1>\n          {course} — درس {id} {params.get(\'q\') && <span>(بحث)</span>}\n        </h1>\n      );\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيقرا course وlesson', 'js': "return /const \\{ course, lesson \\} = useParams\\(\\)/.test(code);"},
    {'t': 'بيتحقق من الرقم', 'js': "return /Number\\.isInteger\\(id\\)/.test(code);"},
    {'t': 'بيستخدم useSearchParams', 'js': "return /useSearchParams\\(\\)/.test(code);"},
  ]},
}
