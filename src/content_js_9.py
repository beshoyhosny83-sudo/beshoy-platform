# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 49 إلى 54 (مشاريع)

LESSONS = [
{
 "id": 49, "phase": "بناء الواجهات", "min": 14, "video": "",
 "title": "مشروع: قايمة مهام بتتحفظ في المتصفح",
 "blocks": [
  {"p": "المشروع ده بيجمع كل حاجة اتعلمتها: مصفوفة بيانات، عرض بـ`createElement`، أحداث، وحفظ في `localStorage`. القايمة بتفضل موجودة بعد إعادة تحميل الصفحة."},
  {"h": "الشكل"},
  {"code": "<div class=\"app\">\n  <form id=\"form\">\n    <input id=\"input\" type=\"text\" placeholder=\"مهمة جديدة\" required>\n    <button type=\"submit\">أضف</button>\n  </form>\n  <ul id=\"list\"></ul>\n  <p id=\"count\" role=\"status\"></p>\n</div>", "file": "index.html"},
  {"h": "البيانات والحفظ"},
  {"code": "const KEY = 'tasks';\nlet tasks = JSON.parse(localStorage.getItem(KEY) || '[]');\n\nfunction save() {\n  localStorage.setItem(KEY, JSON.stringify(tasks));\n}", "file": "app.js"},
  {"h": "الإضافة"},
  {"code": "document.getElementById('form').addEventListener('submit', (e) => {\n  e.preventDefault();\n  const input = document.getElementById('input');\n  const text = input.value.trim();\n  if (!text) return;\n  tasks.push({ id: Date.now(), text, done: false });\n  input.value = '';\n  save();\n  render();\n});", "file": "app.js"},
  {"h": "العرض"},
  {"code": "function item(task) {\n  const li = document.createElement('li');\n  li.dataset.id = task.id;\n  li.classList.toggle('is-done', task.done);\n\n  const span = document.createElement('span');\n  span.textContent = task.text;\n\n  const del = document.createElement('button');\n  del.type = 'button';\n  del.dataset.act = 'del';\n  del.textContent = 'احذف';\n\n  li.append(span, del);\n  return li;\n}\n\nfunction render() {\n  const list = document.getElementById('list');\n  list.replaceChildren(...tasks.map(item));\n  const left = tasks.filter((t) => !t.done).length;\n  document.getElementById('count').textContent = left + ' مهمة متبقية';\n}\nrender();", "file": "app.js"},
  {"h": "الحذف والتبديل بمستمع واحد"},
  {"code": "document.getElementById('list').addEventListener('click', (e) => {\n  const btn = e.target.closest('button');\n  if (!btn) return;\n  const id = Number(btn.closest('li').dataset.id);\n  if (btn.dataset.act === 'del') {\n    tasks = tasks.filter((t) => t.id !== id);\n  } else {\n    tasks = tasks.map((t) => (t.id === id ? { ...t, done: !t.done } : t));\n  }\n  save();\n  render();\n});", "file": "app.js"},
  {"p": "المستمع على `ul` مش على كل زرار. ده تفويض الأحداث: مستمع واحد بيشتغل مع أي عدد من العناصر، وحتى مع العناصر اللي بتتضاف بعدين."},
  {"tip": "خلي `render()` هي المصدر الوحيد للشكل. أي تغيير في البيانات بينتهي بـ`save(); render();` فالواجهة ما بتخرجش عن البيانات."},
  {"warn": "`JSON.parse` على نص تالف بيرمي خطأ ويوقف السكربت. غلّفها بـ`try/catch` وارجع لمصفوفة فاضية لو التخزين اتخرب."}
 ],
 "quiz": [
  {"q": "ليه بنستخدم تفويض الأحداث على القايمة؟", "o": ["لأنه أسرع في التحميل", "مستمع واحد بيغطي العناصر الحالية والجديدة", "لأن الأزرار مش بتقبل مستمعات", "عشان نشيل الأحداث"], "a": 1, "why": "العناصر الجديدة بتتضاف بعد العرض، والمستمع على الحاوية بيغطيها."},
  {"q": "إيه فايدة JSON.stringify مع localStorage؟", "o": ["بتضغط البيانات", "بتحوّل المصفوفة لنص قابل للتخزين", "بتأمّن البيانات", "بتفرز العناصر"], "a": 1, "why": "التخزين بيحفظ نصوص بس، والتحويل العكسي بـJSON.parse."},
  {"q": "إيه اللي يخلي الواجهة متطابقة مع البيانات؟", "o": ["تحديث الـDOM يدوي في كل مكان", "إن كل تغيير ينتهي بـsave ثم render", "إعادة تحميل الصفحة", "حفظ العناصر نفسها"], "a": 1, "why": "مسار واحد للتحديث بيمنع اختلاف الشكل عن البيانات."}
 ]
},
{
 "id": 50, "phase": "بناء الواجهات", "min": 13, "video": "",
 "title": "مشروع: بحث فوري وفلترة نتائج",
 "blocks": [
  {"p": "البحث الفوري معناه إن النتائج بتتغير وانت بتكتب، من غير زرار. الأساس بسيط: تقرأ النص، تفلتر المصفوفة، تعرض النتيجة."},
  {"h": "البيانات"},
  {"code": "const items = [\n  { title: 'أساسيات HTML', level: 'أساسي' },\n  { title: 'تنسيق CSS', level: 'أساسي' },\n  { title: 'الدوال في JS', level: 'متوسط' },\n];", "file": "app.js"},
  {"h": "دالة الفلترة"},
  {"code": "function filterList(term) {\n  const t = term.trim().toLowerCase();\n  if (!t) return items;\n  return items.filter((item) => item.title.toLowerCase().includes(t));\n}", "file": "app.js"},
  {"h": "توصيل الحقل"},
  {"code": "const input = document.getElementById('search');\ninput.addEventListener('input', (e) => {\n  render(filterList(e.target.value));\n});", "file": "app.js"},
  {"h": "تأخير بسيط (debounce)"},
  {"p": "لو الفلترة تقيلة، اديها ٢٠٠ مللي قبل ما تشتغل. كل حرف جديد بيلغي المؤقت القديم، فالفلترة بتحصل بعد ما الكتابة تهدى."},
  {"code": "let timer;\ninput.addEventListener('input', (e) => {\n  const value = e.target.value;\n  clearTimeout(timer);\n  timer = setTimeout(() => render(filterList(value)), 200);\n});", "file": "app.js"},
  {"h": "حالة مفيش نتائج"},
  {"code": "function render(list) {\n  const box = document.getElementById('list');\n  const empty = document.getElementById('empty');\n  box.replaceChildren(...list.map((item) => {\n    const p = document.createElement('p');\n    p.textContent = item.title;\n    return p;\n  }));\n  empty.hidden = list.length > 0;\n}", "file": "app.js"},
  {"tip": "طبّع النص قبل المقارنة: `trim()` للفراغات و`toLowerCase()` لحالة الحروف. المقارنة الخام بتخلي «HTML» و«html» نتيجتين مختلفتين."},
  {"warn": "متستخدمش `innerHTML` لبناء النتائج، لأن نص البحث ممكن يوصل لصفحتك. `textContent` بيعرضه كنص عادي."}
 ],
 "quiz": [
  {"q": "إيه وظيفة debounce في البحث؟", "o": ["بتزود النتائج", "بتأخر التنفيذ لحد ما الكتابة تهدى", "بتخزن البحث", "بتفرز النتائج"], "a": 1, "why": "بتقلل عدد مرات الفلترة أثناء الكتابة السريعة."},
  {"q": "ليه بنطبّع النص بـtoLowerCase؟", "o": ["عشان الترتيب", "عشان المقارنة متبقاش حساسة لحالة الحروف", "عشان العربي", "عشان السرعة"], "a": 1, "why": "البحث لازم يلاقي النتيجة مهما كانت حالة الحروف."},
  {"q": "لو البحث مفيش له نتائج، إيه الصح؟", "o": ["صندوق فاضي", "رسالة واضحة للمستخدم", "خطأ في الكونسول", "إعادة تحميل"], "a": 1, "why": "الحالة الفاضية لازم تتشرح للمستخدم."}
 ]
},
{
 "id": 51, "phase": "بناء الواجهات", "min": 14, "video": "",
 "title": "مشروع: فورم على خطوتين مع تحقق",
 "blocks": [
  {"p": "الفورم الطويل بيتقسم خطوات عشان المستخدم يشوف جزء صغير كل مرة. الخطوات كلها في نفس الصفحة، والتنقل بينها بتغيير `hidden` بس."},
  {"h": "الخطوات"},
  {"code": "<form id=\"signup\" novalidate>\n  <fieldset data-step=\"1\">\n    <label>الاسم <input name=\"name\" required minlength=\"3\"></label>\n    <button type=\"button\" data-next>التالي</button>\n  </fieldset>\n  <fieldset data-step=\"2\" hidden>\n    <label>الإيميل <input name=\"email\" type=\"email\" required></label>\n    <button type=\"submit\">إرسال</button>\n  </fieldset>\n  <p id=\"out\" role=\"status\"></p>\n</form>", "file": "index.html"},
  {"h": "التحقق قبل الانتقال"},
  {"code": "const form = document.getElementById('signup');\nlet step = 1;\n\nfunction showStep(n) {\n  step = n;\n  form.querySelectorAll('fieldset').forEach((fs) => {\n    fs.hidden = Number(fs.dataset.step) !== n;\n  });\n}\n\nform.addEventListener('click', (e) => {\n  if (!e.target.matches('[data-next]')) return;\n  const current = form.querySelector('fieldset[data-step=\"' + step + '\"]');\n  const bad = [...current.querySelectorAll('input')].find((i) => !i.checkValidity());\n  if (bad) {\n    bad.reportValidity();\n    return;\n  }\n  showStep(step + 1);\n});", "file": "app.js"},
  {"h": "قراءة كل الحقول مرة واحدة"},
  {"code": "form.addEventListener('submit', (e) => {\n  e.preventDefault();\n  const data = Object.fromEntries(new FormData(form).entries());\n  document.getElementById('out').textContent = 'أهلاً ' + data.name + '، هنبعت على ' + data.email;\n});", "file": "app.js"},
  {"h": "ليه novalidate"},
  {"p": "من غير `novalidate` المتصفح بيمنع الإرسال ويظهر رسالته قبل ما الكود بتاعك يشتغل. لما تحطها، انت اللي بتقرر امتى تتحقق وامتى تعرض الرسالة."},
  {"tip": "خلي كل خطوة `fieldset` فيه حقوله. ساعتها التحقق بيتم على حقول الخطوة الحالية بس، والمستخدم مش هيتفاجئ بحقل في خطوة تانية."},
  {"warn": "التحقق في المتصفح للراحة بس. أي بيانات بتوصل السيرفر لازم تتحقق تاني هناك، لأن حد يقدر يبعت الطلب من غير صفحتك."}
 ],
 "quiz": [
  {"q": "إيه فايدة novalidate على الفورم؟", "o": ["بيلغي التحقق", "بيخليك تتحكم في توقيت التحقق ورسالته", "بيسرّع الإرسال", "بيخفي الحقول"], "a": 1, "why": "بيمنع المتصفح من اعتراض الإرسال قبل كودك."},
  {"q": "إيه اللي بيرجّع كل قيم الفورم مرة واحدة؟", "o": ["form.values", "new FormData(form)", "form.fields", "localStorage"], "a": 1, "why": "FormData بتحتوي كل الحقول، وObject.fromEntries بتحولها لكائن."},
  {"q": "التحقق في المتصفح كفاية؟", "o": ["أيوه", "لأ، لازم تحقق تاني على السيرفر", "بس في الموبايل", "لو الفورم طويل"], "a": 1, "why": "أي حد يقدر يبعت طلب من غير الصفحة."}
 ]
},
{
 "id": 52, "phase": "بناء الواجهات", "min": 14, "video": "",
 "title": "مشروع: سلة مشتريات وحساب الإجمالي",
 "blocks": [
  {"p": "السلة عبارة عن مصفوفة عناصر، وكل عنصر فيه سعر وكمية. الشغل الحقيقي مش العرض، هو الحساب الصح لما الكمية تتغير."},
  {"h": "بيانات السلة"},
  {"code": "const products = [\n  { id: 1, name: 'دفتر', price: 2500 },\n  { id: 2, name: 'قلم', price: 800 },\n];\nlet cart = [];", "file": "app.js"},
  {"h": "الإضافة"},
  {"code": "function addToCart(id) {\n  const found = cart.find((line) => line.id === id);\n  if (found) {\n    found.qty += 1;\n  } else {\n    const product = products.find((p) => p.id === id);\n    if (!product) return;\n    cart.push({ ...product, qty: 1 });\n  }\n  render();\n}", "file": "app.js"},
  {"h": "الحساب"},
  {"code": "function total() {\n  return cart.reduce((sum, line) => sum + line.price * line.qty, 0);\n}\n\nfunction money(piasters) {\n  return (piasters / 100).toFixed(2) + ' ج.م';\n}", "file": "app.js"},
  {"p": "خزّن السعر بأصغر وحدة (قرش) وبأرقام صحيحة. الأرقام العشرية في JS بتجمع أخطاء صغيرة: `0.1 + 0.2` مش بيساوي `0.3` بالظبط."},
  {"h": "العرض"},
  {"code": "function render() {\n  const box = document.getElementById('cart');\n  box.replaceChildren(...cart.map((line) => {\n    const row = document.createElement('p');\n    row.textContent = line.name + ' × ' + line.qty + ' = ' + money(line.price * line.qty);\n    return row;\n  }));\n  document.getElementById('total').textContent = 'الإجمالي: ' + money(total());\n}", "file": "app.js"},
  {"h": "الكمية لما توصل صفر"},
  {"code": "function decrease(id) {\n  const line = cart.find((l) => l.id === id);\n  if (!line) return;\n  line.qty -= 1;\n  if (line.qty <= 0) cart = cart.filter((l) => l.id !== id);\n  render();\n}", "file": "app.js"},
  {"tip": "لو الحساب مهم، احسبه على السيرفر كمان وقت الدفع. حساب المتصفح للعرض، والسيرفر هو اللي بيحدد المبلغ النهائي."},
  {"warn": "متخزّنش السعر النهائي في السلة المحلية وتبعت به للسيرفر. السعر بيتحدد من عندك، لأن المستخدم يقدر يعدل التخزين."}
 ],
 "quiz": [
  {"q": "ليه بنخزن السعر بالقرش مش بالجنيه؟", "o": ["أسهل في القراءة", "لتجنب أخطاء الأرقام العشرية في الجمع", "لأن المتصفح مش بيعرف العشري", "لتوفير مساحة"], "a": 1, "why": "الأرقام الصحيحة بتجمع بدون أخطاء تقريب."},
  {"q": "إيه اللي بيحصل لو المنتج موجود في السلة واتضاف تاني؟", "o": ["بيتكرر صف جديد", "الكمية بتزيد", "بيتشال", "مفيش حاجة"], "a": 1, "why": "find بيحدد الصف الموجود وتزيد كميته."},
  {"q": "الإجمالي النهائي للدفع بيتحسب فين؟", "o": ["في المتصفح بس", "على السيرفر", "في CSS", "في localStorage"], "a": 1, "why": "المستخدم يقدر يعدل بيانات المتصفح، فالسيرفر هو المرجع."}
 ]
},
{
 "id": 53, "phase": "بناء الواجهات", "min": 14, "video": "",
 "title": "مشروع: اختبار قصير بمؤقت وحفظ النتيجة",
 "blocks": [
  {"p": "الاختبار بيجمع حاجة من كل درس: مصفوفة أسئلة، عرض سؤال واحد، تصحيح، مؤقت، ونتيجة نهائية. ونفس الفكرة اللي شغالة في اختبارات المنصة دي."},
  {"h": "الأسئلة"},
  {"code": "const questions = [\n  { q: 'إيه نوع const؟', options: ['نص', 'رقم ثابت', 'مصفوفة', 'دالة'], answer: 1 },\n  { q: 'إيه اللي بيرجع من querySelector؟', options: ['مصفوفة', 'أول عنصر مطابق', 'عدد العناصر', 'نص'], answer: 1 },\n];", "file": "app.js"},
  {"h": "عرض سؤال واحد"},
  {"code": "let index = 0;\nconst answers = [];\n\nfunction render() {\n  const box = document.getElementById('quiz');\n  const item = questions[index];\n  box.textContent = '';\n  const h = document.createElement('h2');\n  h.textContent = item.q;\n  box.append(h);\n  item.options.forEach((text, i) => {\n    const btn = document.createElement('button');\n    btn.type = 'button';\n    btn.dataset.i = i;\n    btn.textContent = text;\n    box.append(btn);\n  });\n}", "file": "app.js"},
  {"h": "التصحيح"},
  {"code": "function check(list) {\n  return list.reduce((score, choice, i) => (choice === questions[i].answer ? score + 1 : score), 0);\n}\n\ndocument.getElementById('quiz').addEventListener('click', (e) => {\n  const btn = e.target.closest('button[data-i]');\n  if (!btn) return;\n  answers[index] = Number(btn.dataset.i);\n  index += 1;\n  if (index < questions.length) {\n    render();\n  } else {\n    finish();\n  }\n});", "file": "app.js"},
  {"h": "المؤقت"},
  {"code": "let left = 60;\nconst timer = setInterval(() => {\n  left -= 1;\n  document.getElementById('time').textContent = left + ' ثانية';\n  if (left <= 0) {\n    clearInterval(timer);\n    finish();\n  }\n}, 1000);", "file": "app.js"},
  {"p": "`setInterval` بيرجع رقم، و`clearInterval` بتمنع التكرار. من غير الإيقاف، المؤقت بيفضل شغال حتى بعد ما الاختبار يخلص."},
  {"h": "النتيجة"},
  {"code": "function finish() {\n  clearInterval(timer);\n  const score = check(answers);\n  document.getElementById('result').textContent = score + ' من ' + questions.length;\n}", "file": "app.js"},
  {"tip": "خلي التصحيح في دالة بتاخد الإجابات وبترجع الدرجة. كده تقدر تجربها بأي إجابات من غير ما تفتح الصفحة."},
  {"warn": "الاختبار المحلي للتعلم بس. أي اختبار بتديه شهادة لازم يتصحح على السيرفر، وإلا المستخدم يقدر يعدل الدرجة في متصفحه."}
 ],
 "quiz": [
  {"q": "إيه وظيفة clearInterval؟", "o": ["بتوقف التكرار", "بتصفّر العداد", "بتعيد التشغيل", "بتخزن الوقت"], "a": 0, "why": "بتمنع المؤقت من التكرار بعد ما خلص دوره."},
  {"q": "ليه دالة check بتاخد الإجابات كمعامل؟", "o": ["لتقليل الكود", "عشان تقدر تختبرها بأي إجابات", "لأنها أسرع", "عشان المؤقت"], "a": 1, "why": "الدالة النقية سهلة الاختبار ومن غير آثار جانبية."},
  {"q": "الاختبار اللي بيدي شهادة يتصحح فين؟", "o": ["في المتصفح", "على السيرفر", "في الاثنين بنفس النتيجة", "في قاعدة البيانات بس"], "a": 1, "why": "تصحيح المتصفح قابل للتعديل من المستخدم."}
 ]
},
{
 "id": 54, "phase": "بناء الواجهات", "min": 12, "video": "",
 "title": "مشروع: لوحة إحصائيات بأشرطة نسبية",
 "blocks": [
  {"p": "أي إحصائيات بتتحول لأشرطة بنسبة من أعلى قيمة. الحساب بسيط، والسر إن العرض كله بيتولد من البيانات."},
  {"h": "البيانات"},
  {"code": "const stats = [\n  { label: 'HTML', value: 12 },\n  { label: 'CSS', value: 18 },\n  { label: 'JS', value: 9 },\n];", "file": "app.js"},
  {"h": "الشريط"},
  {"code": "function bar(value, max) {\n  const wrap = document.createElement('div');\n  wrap.className = 'bar';\n  const fill = document.createElement('div');\n  fill.className = 'bar__fill';\n  fill.style.width = Math.round((value / max) * 100) + '%';\n  wrap.append(fill);\n  return wrap;\n}", "file": "app.js"},
  {"h": "العرض"},
  {"code": "function render() {\n  const chart = document.getElementById('chart');\n  const max = Math.max(...stats.map((s) => s.value));\n  chart.replaceChildren(...stats.map((s) => {\n    const row = document.createElement('div');\n    row.className = 'row';\n    const label = document.createElement('span');\n    label.textContent = s.label + ': ' + s.value;\n    row.append(label, bar(s.value, max));\n    return row;\n  }));\n}\nrender();", "file": "app.js"},
  {"h": "تنسيق الأشرطة"},
  {"code": ".bar {\n  background: #e8e8ef;\n  border-radius: 999px;\n  height: 12px;\n  overflow: hidden;\n}\n\n.bar__fill {\n  background: #4b3fdb;\n  height: 100%;\n  transition: width 300ms ease;\n}", "file": "styles.css"},
  {"h": "حالة كل القيم صفر"},
  {"p": "لو كل القيم صفر، `Math.max` بترجع صفر، والقسمة على صفر بتطلع `NaN`. احمي الحالة دي: لو `max` صفر، خلي العرض صفر بدل ما تكسر التنسيق."},
  {"code": "const max = Math.max(...stats.map((s) => s.value)) || 1;", "file": "app.js"},
  {"tip": "خلي الشريط بنسبة من الأعلى قيمة مش من المجموع. النسبة من المجموع بتخلي كل الأشرطة قصيرة لو فيه قيمة واحدة كبيرة."},
  {"warn": "العرض بالنسبة المئوية جوه حاوية بعرض معروف. لو الحاوية عرضها تلقائي، النسبة بتتحسب على حاجة مش متوقعة والشريط بيطلع غلط."}
 ],
 "quiz": [
  {"q": "ليه بنقسم على أعلى قيمة مش على المجموع؟", "o": ["أسرع", "عشان أكبر شريط يبقى كامل العرض", "عشان العربي", "لتقليل الأخطاء"], "a": 1, "why": "التطبيع على الأعلى بيوضح الفروق بين القيم."},
  {"q": "إيه اللي يحصل لو أعلى قيمة صفر والقسمنا عليها؟", "o": ["صفر", "NaN ويكسر التنسيق", "100%", "خطأ في الصفحة"], "a": 1, "why": "القسمة على صفر في JS بتطلع NaN."},
  {"q": "إيه اللي بيحدد عرض الشريط؟", "o": ["الكلاس", "style.width بالنسبة المئوية", "الـHTML", "الـlocalStorage"], "a": 1, "why": "العرض بيتحسب من البيانات وبيتحط كتنسيق داخلي."}
 ]
}
]

EX = {
 49: {
  'brief': 'اعمل دالة addTask(text) تضيف مهمة لمصفوفة tasks، ودالة render تعرض المهام في #list كعناصر li، وكل li فيه زرار حذف فيه data-act="del". لازم render تفاضي القايمة قبل العرض.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list"></ul>\n  <script>\n    let tasks = [];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <ul id="list"></ul>\n  <script>\n    let tasks = [];\n    function item(task) {\n      const li = document.createElement(\'li\');\n      const span = document.createElement(\'span\');\n      span.textContent = task.text;\n      const del = document.createElement(\'button\');\n      del.type = \'button\';\n      del.dataset.act = \'del\';\n      del.textContent = \'احذف\';\n      li.append(span, del);\n      return li;\n    }\n    function render() {\n      const list = document.getElementById(\'list\');\n      list.replaceChildren(...tasks.map(item));\n    }\n    function addTask(text) {\n      tasks.push({ text: text });\n      render();\n    }\n    addTask(\'اقرأ درس المصفوفات\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة addTask', 'js': "return /function\\s+addTask|addTask\\s*=/.test(code);"},
    {'t': 'المهمة بتظهر في القايمة', 'js': "var l=doc.getElementById('list');return !!l&&l.children.length>=1&&l.textContent.indexOf('اقرأ درس المصفوفات')>-1;"},
    {'t': 'فيه زرار حذف', 'js': "var l=doc.getElementById('list');return !!l&&!!l.querySelector('button[data-act=\"del\"]');"},
  ]},
 50: {
  'brief': 'اعمل دالة filterList(term) بترجع من مصفوفة items العناصر اللي عنوانها فيه النص من غير حساسية لحالة الحروف، ودالة render(list) تعرض العناوين في #list وتظهر #empty لو مفيش نتائج.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <input id="search" type="search">\n  <div id="list"></div>\n  <p id="empty" hidden>مفيش نتائج</p>\n  <script>\n    const items = [{ title: \'أساسيات HTML\' }, { title: \'تنسيق CSS\' }];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <input id="search" type="search">\n  <div id="list"></div>\n  <p id="empty" hidden>مفيش نتائج</p>\n  <script>\n    const items = [{ title: \'أساسيات HTML\' }, { title: \'تنسيق CSS\' }];\n    function filterList(term) {\n      const t = term.trim().toLowerCase();\n      if (!t) return items;\n      return items.filter((item) => item.title.toLowerCase().includes(t));\n    }\n    function render(list) {\n      const box = document.getElementById(\'list\');\n      box.replaceChildren(...list.map((item) => {\n        const p = document.createElement(\'p\');\n        p.textContent = item.title;\n        return p;\n      }));\n      document.getElementById(\'empty\').hidden = list.length > 0;\n    }\n    const input = document.getElementById(\'search\');\n    input.addEventListener(\'input\', (e) => render(filterList(e.target.value)));\n    render(items);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة filterList', 'js': "return /function\\s+filterList|filterList\\s*=/.test(code);"},
    {'t': 'الفلترة مش حساسة لحالة الحروف', 'js': "var w=doc.defaultView;if(typeof w.filterList!=='function')return false;return w.filterList('css').length===1&&w.filterList('HTML').length===1;"},
    {'t': 'حالة مفيش نتائج', 'js': "var w=doc.defaultView;if(typeof w.render!=='function')return false;w.render([]);var e=doc.getElementById('empty');return !!e&&e.hidden===false;"},
  ]},
 51: {
  'brief': 'اعمل فورم خطوتين: زرار data-next ينقل للخطوة ٢ بس لو حقل الاسم مليان، وزرار الإرسال يعرض الاسم في #out ويوقف الإرسال الافتراضي.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form id="signup" novalidate>\n    <fieldset data-step="1">\n      <input name="name" required minlength="3">\n      <button type="button" data-next>التالي</button>\n    </fieldset>\n    <fieldset data-step="2" hidden>\n      <button type="submit">إرسال</button>\n    </fieldset>\n    <p id="out" role="status"></p>\n  </form>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <form id="signup" novalidate>\n    <fieldset data-step="1">\n      <input name="name" required minlength="3">\n      <button type="button" data-next>التالي</button>\n    </fieldset>\n    <fieldset data-step="2" hidden>\n      <button type="submit">إرسال</button>\n    </fieldset>\n    <p id="out" role="status"></p>\n  </form>\n  <script>\n    const form = document.getElementById(\'signup\');\n    let step = 1;\n    function showStep(n) {\n      step = n;\n      form.querySelectorAll(\'fieldset\').forEach((fs) => {\n        fs.hidden = Number(fs.dataset.step) !== n;\n      });\n    }\n    form.addEventListener(\'click\', (e) => {\n      if (!e.target.matches(\'[data-next]\')) return;\n      const current = form.querySelector(\'fieldset[data-step="\' + step + \'"]\');\n      const bad = [...current.querySelectorAll(\'input\')].find((i) => !i.checkValidity());\n      if (bad) {\n        bad.reportValidity();\n        return;\n      }\n      showStep(step + 1);\n    });\n    form.addEventListener(\'submit\', (e) => {\n      e.preventDefault();\n      const data = Object.fromEntries(new FormData(form).entries());\n      document.getElementById(\'out\').textContent = \'أهلاً \' + data.name;\n    });\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'الانتقال للخطوة ٢ بعد ملء الاسم', 'js': "var w=doc.defaultView;var f=doc.getElementById('signup');var inp=f.querySelector('input[name=name]');inp.value='بشوي';f.querySelector('[data-next]').dispatchEvent(new w.Event('click',{bubbles:true}));return f.querySelector('fieldset[data-step=\"2\"]').hidden===false;"},
    {'t': 'مفيش انتقال لو الاسم فاضي', 'js': "var w=doc.defaultView;var f=doc.getElementById('signup');f.querySelector('input[name=name]').value='';f.querySelector('[data-next]').dispatchEvent(new w.Event('click',{bubbles:true}));return f.querySelector('fieldset[data-step=\"2\"]').hidden===true;"},
    {'t': 'الإرسال بيعرض الاسم', 'js': "var w=doc.defaultView;var f=doc.getElementById('signup');f.querySelector('input[name=name]').value='بشوي';f.dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));return doc.getElementById('out').textContent.indexOf('بشوي')>-1;"},
  ]},
 52: {
  'brief': 'اعمل دالة addToCart(id) تزود الكمية لو المنتج موجود أو تضيفه بكمية ١، ودالة total() بترجع مجموع price*qty، ودالة render تعرض عدد الأسطر في #cart والإجمالي في #total.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="cart"></div>\n  <p id="total"></p>\n  <script>\n    const products = [{ id: 1, name: \'دفتر\', price: 2500 }, { id: 2, name: \'قلم\', price: 800 }];\n    let cart = [];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="cart"></div>\n  <p id="total"></p>\n  <script>\n    const products = [{ id: 1, name: \'دفتر\', price: 2500 }, { id: 2, name: \'قلم\', price: 800 }];\n    let cart = [];\n    function addToCart(id) {\n      const found = cart.find((line) => line.id === id);\n      if (found) {\n        found.qty += 1;\n      } else {\n        const product = products.find((p) => p.id === id);\n        if (!product) return;\n        cart.push({ ...product, qty: 1 });\n      }\n      render();\n    }\n    function total() {\n      return cart.reduce((sum, line) => sum + line.price * line.qty, 0);\n    }\n    function render() {\n      const box = document.getElementById(\'cart\');\n      box.replaceChildren(...cart.map((line) => {\n        const row = document.createElement(\'p\');\n        row.textContent = line.name + \' × \' + line.qty;\n        return row;\n      }));\n      document.getElementById(\'total\').textContent = \'الإجمالي: \' + total();\n    }\n    addToCart(1);\n    addToCart(1);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة addToCart', 'js': "return /function\\s+addToCart|addToCart\\s*=/.test(code);"},
    {'t': 'التكرار بيزود الكمية مش السطر', 'js': "var w=doc.defaultView;var box=doc.getElementById('cart');return box.children.length===1&&box.textContent.indexOf('× 2')>-1;"},
    {'t': 'الإجمالي صح', 'js': "var w=doc.defaultView;if(typeof w.total!=='function')return false;return w.total()===5000;"},
  ]},
 53: {
  'brief': 'اعمل دالة check(list) بتقارن إجابات المستخدم بالمفاتيح وبترجع عدد الصح، ودالة render تعرض نص السؤال الحالي وأربع أزرار اختيار في #quiz.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="quiz"></div>\n  <p id="result"></p>\n  <script>\n    const questions = [\n      { q: \'إيه نوع const؟\', options: [\'نص\', \'رقم ثابت\', \'مصفوفة\', \'دالة\'], answer: 1 },\n      { q: \'إيه اللي بيرجع من querySelector؟\', options: [\'مصفوفة\', \'أول عنصر مطابق\', \'عدد\', \'نص\'], answer: 1 },\n    ];\n    let index = 0;\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="quiz"></div>\n  <p id="result"></p>\n  <script>\n    const questions = [\n      { q: \'إيه نوع const؟\', options: [\'نص\', \'رقم ثابت\', \'مصفوفة\', \'دالة\'], answer: 1 },\n      { q: \'إيه اللي بيرجع من querySelector؟\', options: [\'مصفوفة\', \'أول عنصر مطابق\', \'عدد\', \'نص\'], answer: 1 },\n    ];\n    let index = 0;\n    function check(list) {\n      return list.reduce((score, choice, i) => (choice === questions[i].answer ? score + 1 : score), 0);\n    }\n    function render() {\n      const box = document.getElementById(\'quiz\');\n      const item = questions[index];\n      box.textContent = \'\';\n      const h = document.createElement(\'h2\');\n      h.textContent = item.q;\n      box.append(h);\n      item.options.forEach((text, i) => {\n        const btn = document.createElement(\'button\');\n        btn.type = \'button\';\n        btn.dataset.i = i;\n        btn.textContent = text;\n        box.append(btn);\n      });\n    }\n    render();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة check', 'js': "return /function\\s+check|check\\s*=/.test(code);"},
    {'t': 'التصحيح بيرجع عدد الصح', 'js': "var w=doc.defaultView;if(typeof w.check!=='function')return false;return w.check([1,0])===1&&w.check([1,1])===2;"},
    {'t': 'أربع أزرار اختيار للسؤال الحالي', 'js': "var q=doc.getElementById('quiz');return !!q&&q.querySelectorAll('button').length===4&&q.textContent.indexOf('const')>-1;"},
  ]},
 54: {
  'brief': 'اعمل دالة bar(value, max) بترجع عنصر div كلاسه bar جواه div كلاسه bar__fill وعرضه بالنسبة المئوية، ودالة render تعرض شريط لكل عنصر في stats جوه #chart.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="chart"></div>\n  <script>\n    const stats = [{ label: \'HTML\', value: 12 }, { label: \'CSS\', value: 18 }];\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <div id="chart"></div>\n  <script>\n    const stats = [{ label: \'HTML\', value: 12 }, { label: \'CSS\', value: 18 }];\n    function bar(value, max) {\n      const wrap = document.createElement(\'div\');\n      wrap.className = \'bar\';\n      const fill = document.createElement(\'div\');\n      fill.className = \'bar__fill\';\n      fill.style.width = Math.round((value / max) * 100) + \'%\';\n      wrap.append(fill);\n      return wrap;\n    }\n    function render() {\n      const chart = document.getElementById(\'chart\');\n      const max = Math.max(...stats.map((s) => s.value)) || 1;\n      chart.replaceChildren(...stats.map((s) => {\n        const row = document.createElement(\'div\');\n        row.append(bar(s.value, max));\n        return row;\n      }));\n    }\n    render();\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة bar', 'js': "return /function\\s+bar|bar\\s*=/.test(code);"},
    {'t': 'عرض الشريط نسبة من الأعلى قيمة', 'js': "var w=doc.defaultView;if(typeof w.bar!=='function')return false;var el=w.bar(5,10);var f=el.querySelector('.bar__fill');return !!f&&f.style.width==='50%';"},
    {'t': 'رسم شريط لكل عنصر', 'js': "var c=doc.getElementById('chart');return !!c&&c.querySelectorAll('.bar').length===2;"},
  ]},
}
