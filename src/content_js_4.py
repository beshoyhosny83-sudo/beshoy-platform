# -*- coding: utf-8 -*-
# كورس JavaScript — الدروس 19 إلى 24

LESSONS = [
{
 "id": 19, "phase": "التخزين والبيانات", "min": 12, "video": "",
 "title": "localStorage: تفتكر المستخدم",
 "blocks": [
  {"p": "`localStorage` مساحة تخزين في المتصفح بتفضل بعد ما تقفل الصفحة وترجع تفتحها. بتستخدمها لحاجات زي الوضع الليلي، آخر درس، أو سلة مشتريات."},
  {"h": "الأساسيات"},
  {"p": "أربع عمليات: `setItem(مفتاح, قيمة)` للحفظ، `getItem(مفتاح)` للقراءة، `removeItem(مفتاح)` للحذف، و`clear()` لمسح كل حاجة. القيم بتتخزن نصوص بس."},
  {"code": "localStorage.setItem('theme', 'dark');\nconsole.log(localStorage.getItem('theme'));   // 'dark'\nlocalStorage.removeItem('theme');\nconsole.log(localStorage.getItem('theme'));   // null", "file": "app.js"},
  {"h": "تخزين كائن"},
  {"p": "لو عايز تخزن كائن أو مصفوفة، حوّلها لنص بـ`JSON.stringify` وارجعها بـ`JSON.parse`. من غير كده هتتخزن `[object Object]`."},
  {"code": "const progress = { lessons: [1, 2, 3], points: 40 };\nlocalStorage.setItem('progress', JSON.stringify(progress));\n\nconst back = JSON.parse(localStorage.getItem('progress') || '{}');\nconsole.log(back.points);   // 40", "file": "app.js"},
  {"h": "القيمة الافتراضية"},
  {"p": "`getItem` بترجع `null` لو المفتاح مش موجود. عشان مايطلعش خطأ في `JSON.parse`، استخدم `|| '{}'` أو افحص القيمة الأول."},
  {"code": "const raw = localStorage.getItem('settings');\nconst settings = raw ? JSON.parse(raw) : { theme: 'dark' };", "file": "app.js"},
  {"h": "الحدود"},
  {"p": "المساحة حوالي ٥ ميجابايت لكل موقع، وبتختلف بين المتصفحات. لو امتلأت، `setItem` بتعمل خطأ. وكمان التخزين متاح لأي كود في نفس الموقع — يعني ممنوع تخزن فيه كلمات سر أو بيانات حساسة."},
  {"h": "التزامن بين الأجهزة"},
  {"p": "`localStorage` على الجهاز ده بس. لو عايز التقدم يظهر على كل الأجهزة، لازم تخزين على السيرفر بحساب مستخدم — وده اللي بتعمله المنصات بجد."},
  {"code": "try {\n  localStorage.setItem('big', 'x'.repeat(10 * 1024 * 1024));\n} catch (e) {\n  console.log('المساحة خلصت:', e.name);\n}", "file": "app.js"},
  {"tip": "خزّن أقل قدر ممكن: أرقام ومعرّفات، مش نصوص طويلة. وحاول تختبر التطبيق بعد مسح التخزين، عشان تتأكد إنه بيبدأ صح من غير بيانات."},
  {"warn": "متخزّنش في localStorage أي بيانات حساسة (كلمات سر، توكنات دفع). أي كود في الصفحة يقدر يقراها."}
 ],
 "quiz": [
  {"q": "إيه نوع القيم اللي localStorage بتخزنها؟", "o": ["أي نوع", "نصوص بس", "أرقام بس", "كائنات بس"], "a": 1, "why": "بتخزن نصوص، فالكائنات بتتحول بـJSON.stringify."},
  {"q": "إيه اللي بترجعه getItem لمفتاح مش موجود؟", "o": ["undefined", "null", "نص فاضي", "خطأ"], "a": 1, "why": "بترجع `null`."},
  {"q": "ينفع تخزن كلمة سر في localStorage؟", "o": ["أيوه", "لأ، أي كود في الصفحة يقدر يقراها", "أيوه لو مشفرة", "بس في https"], "a": 1, "why": "التخزين مكشوف لكود الصفحة، ومش مكان للأسرار."}
 ]
},
{
 "id": 20, "phase": "التخزين والبيانات", "min": 12, "video": "",
 "title": "JSON: الصيغة اللي بتتكلم بيها الخدمات",
 "blocks": [
  {"p": "JSON صيغة نصية لتمثيل البيانات. أي API بيرجّع بيانات بيرجّعها JSON، و`localStorage` بتحتاجه عشان تخزن كائنات."},
  {"h": "الشكل"},
  {"p": "كائن بين `{}` فيه مفاتيح بين علامات تنصيص مزدوجة، وقيم ممكن تكون نص أو رقم أو بوليَن أو null أو مصفوفة أو كائن. المفاتيح لازم تكون نص، ومفيش تعليقات، ومفيش فاصلة زيادة في الآخر."},
  {"code": "{\n  \"name\": \"بيشوي\",\n  \"age\": 22,\n  \"skills\": [\"HTML\", \"CSS\"],\n  \"active\": true\n}", "file": "user.json"},
  {"h": "التحويل"},
  {"p": "`JSON.stringify` بتحوّل قيمة JavaScript لنص JSON، و`JSON.parse` بتحوّل نص JSON لقيمة. التحويل التاني بيعمل خطأ لو النص مش JSON صحيح — وده أشهر سبب لأخطاء بعد استدعاء API."},
  {"code": "const user = { name: 'بيشوي', skills: ['HTML'] };\nconst text = JSON.stringify(user);\nconsole.log(text);\nconst back = JSON.parse(text);\nconsole.log(back.skills[0]);   // HTML", "file": "app.js"},
  {"h": "التحويل الآمن"},
  {"p": "لما تقرا نص من مكان خارجي، غلّفه في `try` عشان لو النص تالف ماتوقفش الصفحة."},
  {"code": "function safeParse(text, fallback) {\n  try {\n    return JSON.parse(text);\n  } catch (e) {\n    return fallback;\n  }\n}\nconsole.log(safeParse('{ bad', {}));   // {}", "file": "app.js"},
  {"h": "أشياء مابتنفعش في JSON"},
  {"p": "الدوال و`undefined` بيتشالوا وقت التحويل. والتواريخ بتتحول لنص ISO، فمش هترجع كائن `Date` بعد `parse` — محتاج تحوّلها بنفسك."},
  {"code": "const obj = { fn: () => 1, x: undefined, d: new Date('2026-01-01') };\nconsole.log(JSON.stringify(obj));   // {\"d\":\"2026-01-01T00:00:00.000Z\"}", "file": "app.js"},
  {"tip": "قبل ما تبني على بيانات جاية من API، اطبعها في الكونسول بـ`console.log(data)` واتأكد من شكلها الفعلي. الشكل بيختلف من خدمة لخدمة."},
  {"warn": "`JSON.parse` على نص فاضي بيعمل خطأ. دايمًا افحص إن النص موجود قبل التحويل."}
 ],
 "quiz": [
  {"q": "إيه اللي بتحوله JSON.stringify؟", "o": ["نص لكائن", "قيمة JavaScript لنص JSON", "كائن لملف", "مصفوفة لرقم"], "a": 1, "why": "بتحول القيمة لنص JSON."},
  {"q": "إيه اللي بيحصل للدوال وقت التحويل؟", "o": ["بتتحول لنص", "بتتشال", "بتتحول لرقم", "بتعمل خطأ"], "a": 1, "why": "الدوال و`undefined` بيتشالوا من الناتج."},
  {"q": "إيه اللي لازم تعمله حول JSON.parse لنص خارجي؟", "o": ["تحطه في try/catch", "تحطه في حلقة", "تحوله لرقم", "تطبعه"], "a": 0, "why": "لو النص تالف، `parse` بيعمل خطأ."}
 ]
},
{
 "id": 21, "phase": "التخزين والبيانات", "min": 12, "video": "",
 "title": "الأخطاء: try وcatch",
 "blocks": [
  {"p": "البرامج بتغلط: شبكة بتفصل، JSON تالف، عنصر مش موجود. بدل ما الصفحة تقف، بتمسك الخطأ وتتعامل معاه."},
  {"h": "الصيغة"},
  {"p": "`try { }` فيه الكود اللي ممكن يغلط، و`catch (e) { }` بيستقبل الخطأ، و`finally { }` بيتنفّذ في كل الحالات (مفيد للتنظيف)."},
  {"code": "try {\n  const data = JSON.parse('{ تالف');\n  console.log(data);\n} catch (e) {\n  console.log('فيه مشكلة في البيانات:', e.message);\n} finally {\n  console.log('خلصنا المحاولة');\n}", "file": "app.js"},
  {"h": "الخطأ كائن"},
  {"p": "`e.message` وصف المشكلة، و`e.name` نوعها (`TypeError`, `SyntaxError`)، و`e.stack` مسار الاستدعاء. في التطوير اطبع `e` كله، وفي الإنتاج اعرض رسالة مفيدة للمستخدم من غير تفاصيل تقنية."},
  {"h": "ترميه بنفسك"},
  {"p": "تقدر تعمل خطأ بنفسك بـ`throw new Error('رسالة')`. مفيد لما البيانات مش منطقية، زي إن الدالة محتاجة رقم ووصلها نص."},
  {"code": "function divide(a, b) {\n  if (b === 0) throw new Error('القسمة على صفر مش مسموحة');\n  return a / b;\n}\n\ntry {\n  console.log(divide(10, 0));\n} catch (e) {\n  console.log(e.message);\n}", "file": "app.js"},
  {"h": "الأخطاء المتوقعة"},
  {"p": "`TypeError`: بتقرا خاصية من `undefined`. `SyntaxError`: كود أو JSON غلط. `ReferenceError`: متغير مش معرّف. لما تعرف النوع، بتعرف السبب أسرع."},
  {"h": "إمتى تستخدمه"},
  {"p": "`try/catch` للعمليات اللي ممكن تفشل لأسباب خارجية: طلب شبكة، قراءة تخزين، تحويل نص. مش بديل عن كتابة كود صح، ومش بيتحط حوالين البرنامج كله."},
  {"tip": "في `catch` دايمًا اعمل حاجة: سجّل الخطأ، أو اعرض رسالة، أو ارجع قيمة افتراضية. `catch` فاضي بيخفي المشكلة وبيصعّب اكتشافها."},
  {"warn": "`catch (e) {}` من غير أي كود معناه إن الخطأ هيختفي من غير أثر. ده أسوأ من إن الصفحة تعمل خطأ ظاهر."}
 ],
 "quiz": [
  {"q": "إيه اللي بيتنفّذ في كل الحالات سواء حصل خطأ أو لأ؟", "o": ["try", "catch", "finally", "throw"], "a": 2, "why": "`finally` بيتنفّذ دايمًا."},
  {"q": "إيه نوع الخطأ لما تقرا خاصية من undefined؟", "o": ["SyntaxError", "TypeError", "ReferenceError", "RangeError"], "a": 1, "why": "`TypeError` لأن القيمة مش من النوع المتوقع."},
  {"q": "إيه فايدة throw new Error؟", "o": ["بتوقف الصفحة", "بترمي خطأ بنفسك لما البيانات مش منطقية", "بتطبع في الكونسول", "بتلغي try"], "a": 1, "why": "بتحوّل حالة غير صحيحة لخطأ واضح."}
 ]
},
{
 "id": 22, "phase": "التخزين والبيانات", "min": 11, "video": "",
 "title": "Math و Date: أدوات جاهزة",
 "blocks": [
  {"p": "فيه أدوات جاهزة في JavaScript بتوفر وقت كبير: حسابات رياضية وتواريخ. مش محتاج مكتبة لأغلب الحاجات البسيطة."},
  {"h": "Math"},
  {"p": "`Math.round` بتقرّب لأقرب صحيح، `Math.floor` لتحت، `Math.ceil` لفوق، و`Math.random` رقم عشوائي بين ٠ و١. و`Math.max` و`Math.min` بين قيم."},
  {"code": "console.log(Math.round(4.6));   // 5\nconsole.log(Math.floor(4.9));    // 4\nconsole.log(Math.ceil(4.1));     // 5\nconsole.log(Math.max(3, 9, 2));  // 9", "file": "app.js"},
  {"h": "رقم عشوائي في مدى"},
  {"p": "عشان تجيب رقم صحيح بين ١ و١٠: `Math.floor(Math.random() * 10) + 1`. من غير `floor` هيطلع كسر، ومن غير `+1` هيبدأ من صفر."},
  {"code": "const dice = Math.floor(Math.random() * 6) + 1;\nconsole.log(dice);   // من 1 لـ6", "file": "app.js"},
  {"h": "Date"},
  {"p": "`new Date()` الوقت الحالي، و`new Date('2026-01-22')` تاريخ محدد. `getFullYear` و`getMonth` و`getDate` بتقرا الأجزاء — وخد بالك: الشهور بتبدأ من صفر، فشهر ١ هو `0`."},
  {"code": "const now = new Date();\nconsole.log(now.getFullYear());\nconsole.log(now.getMonth() + 1);   // الشهر الحقيقي\nconsole.log(now.getDate());", "file": "app.js"},
  {"h": "التنسيق"},
  {"p": "`toLocaleDateString('ar-EG')` بتنسّق التاريخ بالعربي. و`toISOString` بترجعه بصيغة موحّدة (`YYYY-MM-DDTHH:mm:ss.sssZ`) — مناسبة للتخزين والمقارنة."},
  {"code": "const d = new Date('2026-01-22T10:30:00');\nconsole.log(d.toLocaleDateString('ar-EG'));\nconsole.log(d.toISOString().slice(0, 10));   // 2026-01-22", "file": "app.js"},
  {"h": "حساب الفرق"},
  {"p": "طرح تاريخين بيرجع رقم بالملي ثانية. عشان تحوّله لأيام: اقسم على (١٠٠٠ × ٦٠ × ٦٠ × ٢٤). ده أساس عدّادات الأيام المتبقية."},
  {"code": "const start = new Date('2026-01-01');\nconst end = new Date('2026-01-11');\nconst days = (end - start) / (1000 * 60 * 60 * 24);\nconsole.log(days);   // 10", "file": "app.js"},
  {"tip": "خزّن التواريخ بصيغة ISO، ونسّقها للعرض بـ`toLocaleDateString`. كده المقارنة سهلة والعرض مفهوم."},
  {"warn": "شهور `Date` بتبدأ من صفر. لو عرضت `getMonth()` مباشرة، هتلاقي الشهر ناقص واحد دايمًا."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه Math.random؟", "o": ["رقم صحيح بين ١ و١٠", "رقم عشري بين ٠ و١", "رقم عشوائي كبير", "بوليَن"], "a": 1, "why": "بين صفر وواحد، وبتضربه في المدى اللي عايزه."},
  {"q": "شهر يناير في Date.getMonth بيساوي كام؟", "o": ["1", "0", "12", "01"], "a": 1, "why": "الشهور بتبدأ من صفر، ف يناير = 0."},
  {"q": "إزاي تحوّل فرق تاريخين لأيام؟", "o": ["اقسم على 1000", "اقسم على (1000×60×60×24)", "اضرب في 24", "استخدم Math.round بس"], "a": 1, "why": "الفرق بالملي ثانية، والقسمة بتحوّله أيام."}
 ]
},
{
 "id": 23, "phase": "التخزين والبيانات", "min": 11, "video": "",
 "title": "setTimeout و setInterval",
 "blocks": [
  {"p": "أحيانًا محتاج تنفّذ كود بعد وقت، أو تكرره كل فترة. `setTimeout` و`setInterval` بتعمل ده."},
  {"h": "setTimeout"},
  {"p": "بتنفّذ دالة مرة واحدة بعد عدد ملي ثانية. ١٠٠٠ = ثانية واحدة."},
  {"code": "setTimeout(() => {\n  console.log('بعد ثانيتين');\n}, 2000);", "file": "app.js"},
  {"h": "setInterval"},
  {"p": "بتنفّذ دالة كل فترة لحد ما توقفها. عدّاد ثواني، تحديث ساعة، أو مؤقّت. مهم جدًا توقفها بـ`clearInterval` لما تخلص، وإلا هتفضل شغالة وتاكل موارد."},
  {"code": "let seconds = 0;\nconst timer = setInterval(() => {\n  seconds++;\n  console.log(seconds);\n  if (seconds === 3) clearInterval(timer);\n}, 1000);", "file": "app.js"},
  {"h": "الإلغاء"},
  {"p": "`setTimeout` بترجع معرّف، و`clearTimeout(id)` بتلغي التنفيذ لو لسه ماجاش. مفيد لما المستخدم يقفل رسالة قبل ما تختفي لوحدها."},
  {"code": "const id = setTimeout(() => console.log('مش هتظهر'), 5000);\nclearTimeout(id);", "file": "app.js"},
  {"h": "مش دقيق ١٠٠٪"},
  {"p": "الوقت مش مضمون بالمللي. المتصفح بينفّذ المهمة لما يبقى فاضي، فالتأخير ممكن يزيد. لو محتاج عدّاد دقيق، احسب الفرق من `Date.now()` بدل ما تجمع تكرارات."},
  {"h": "الواجهة والانتظار"},
  {"p": "طول الانتظار بيضايق المستخدم. خلي التأخير قصير (أقل من ٤٠٠ مللي لأغلب الحركات)، ووضّح إن فيه حاجة بتحصل بدل ما تسيب الشاشة فاضية."},
  {"tip": "استخدم `setTimeout(..., 0)` لما تحتاج تأجّل تنفيذ لبعد ما المتصفح يخلص رسم الصفحة — مفيد بعد تعديل DOM كبير."},
  {"warn": "`setInterval` من غير `clearInterval` في صفحة بتتنقل بين أقسام = عدّادات بتتراكم وتشتغل مع بعض."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين setTimeout وsetInterval؟", "o": ["مفيش فرق", "setTimeout مرة واحدة، setInterval كل فترة", "setInterval أسرع", "setTimeout للأحداث"], "a": 1, "why": "التاني متكرر لحد ما تلغيه."},
  {"q": "إيه اللي بيوقف setInterval؟", "o": ["clearTimeout", "clearInterval", "return", "break"], "a": 1, "why": "`clearInterval` بالمعرّف اللي رجع من `setInterval`."},
  {"q": "هل التوقيت مضمون بالمللي ثانية؟", "o": ["أيوه دقيق", "لأ، بيتأخر حسب انشغال المتصفح", "أيوه في Chrome بس", "لأ، وبيتقدم"], "a": 1, "why": "التنفيذ بيحصل لما المتصفح يبقى فاضي."}
 ]
},
{
 "id": 24, "phase": "التخزين والبيانات", "min": 15, "video": "",
 "title": "fetch: تجيب بيانات من خدمة",
 "blocks": [
  {"p": "`fetch` بتطلب بيانات من عنوان على الإنترنت وترجع وعد (Promise) بالنتيجة. ده أساس أي صفحة بتعرض بيانات من خدمة خارجية."},
  {"h": "الطلب الأساسي"},
  {"p": "`fetch(url)` بترجع Promise، وبعدها `.then(res => res.json())` لتحويل الرد لبيانات، وبعدها `.then(data => ...)` لاستخدامها. و`.catch` لو حصل خطأ شبكة."},
  {"code": "fetch('https://api.example.com/lessons')\n  .then((res) => {\n    if (!res.ok) throw new Error('الطلب فشل: ' + res.status);\n    return res.json();\n  })\n  .then((data) => console.log(data))\n  .catch((err) => console.error(err.message));", "file": "app.js"},
  {"h": "async وawait"},
  {"p": "الشكل الأنضف: `async function` وبعدها `await fetch(...)`. الكود بيبقى مقروء من فوق لتحت زي أي كود عادي، وبتستخدم `try/catch` للأخطاء."},
  {"code": "async function loadLessons() {\n  try {\n    const res = await fetch('https://api.example.com/lessons');\n    if (!res.ok) throw new Error('فشل الطلب');\n    const data = await res.json();\n    console.log(data);\n  } catch (err) {\n    console.error('مشكلة في التحميل:', err.message);\n  }\n}", "file": "app.js"},
  {"h": "res.ok مهم"},
  {"p": "`fetch` مابتعتبرش ردود ٤٠٤ و٥٠٠ أخطاء — بترجع `ok: false` وانت اللي لازم تفحص. من غير الفحص، هتحاول تحوّل صفحة خطأ لـJSON وتلاقي خطأ غريب."},
  {"h": "العرض في الصفحة"},
  {"p": "بعد ما البيانات توصل، ابني العناصر واعرضها. دايمًا غلّف النص بـ`textContent`، ومتستخدمش `innerHTML` مع بيانات خارجية."},
  {"code": "const box = document.getElementById('list');\nbox.textContent = 'بيتحمّل…';\n\nasync function load() {\n  try {\n    const res = await fetch('https://api.example.com/lessons');\n    const data = await res.json();\n    box.innerHTML = '';\n    data.forEach((item) => {\n      const p = document.createElement('p');\n      p.textContent = item.title;\n      box.append(p);\n    });\n  } catch (e) {\n    box.textContent = 'مش قادرين نجيب البيانات دلوقتي. جرّب تاني.';\n  }\n}\n\nload();", "file": "app.js"},
  {"h": "حالات لازم تتعامل معاها"},
  {"p": "حالة تحميل، حالة نجاح، حالة فشل، وحالة «مفيش بيانات». أي واحد منهم ناقص بيخلي المستخدم قدام شاشة فاضية مش فاهم فيها إيه."},
  {"tip": "في التطوير، اطبع شكل الرد الفعلي في الكونسول قبل ما تبني عليه. الشكل بيختلف من خدمة لخدمة، والتخمين بيضيّع وقت."},
  {"warn": "الطلبات بتفشل: شبكة ضعيفة، خدمة واقعة، مهلة انتهت. أي `fetch` من غير `try/catch` أو `.catch` بيسيب المستخدم من غير أي تفسير."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه fetch؟", "o": ["البيانات مباشرة", "Promise", "نص JSON", "كائن Date"], "a": 1, "why": "Promise، وبعدها `.then` أو `await`."},
  {"q": "هل fetch بيعتبر رد 404 خطأ؟", "o": ["أيوه", "لأ، لازم تفحص res.ok بنفسك", "أيوه لو JSON", "بيختلف حسب المتصفح"], "a": 1, "why": "الرد بيوصل و`ok` بتبقى false، والفحص عليك."},
  {"q": "إيه أنضف شكل للتعامل مع fetch؟", "o": ["سلاسل then", "async/await مع try/catch", "حلقة while", "setInterval"], "a": 1, "why": "أقرب للقراءة العادية وأوضح في الأخطاء."}
 ]
}
]

EX = {
 19: {
  'brief': 'احفظ في localStorage مفتاح «theme» بالقيمة «dark»، واقراها واطبعها في #out، وبعدها امسحها واطبع «اتمسحت» في سطر تاني.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    localStorage.setItem(\'theme\', \'dark\');\n    const value = localStorage.getItem(\'theme\');\n    localStorage.removeItem(\'theme\');\n    document.getElementById(\'out\').textContent = value + \' - اتمسحت\';\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه setItem وgetItem وremoveItem', 'js': "return /setItem/.test(code)&&/getItem/.test(code)&&/removeItem/.test(code);"},
    {'t': 'الناتج فيه dark', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('dark')>-1;"},
    {'t': 'المفتاح اتمسح فعلًا', 'js': "try{return localStorage.getItem('theme')===null;}catch(e){return true;}"},
  ]},
 20: {
  'brief': 'حوّل كائن {name:"بيشوي", skills:["HTML"]} لنص JSON، ارجعه كائن، واطبع أول مهارة في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const user = { name: \'بيشوي\', skills: [\'HTML\'] };\n    const text = JSON.stringify(user);\n    const back = JSON.parse(text);\n    document.getElementById(\'out\').textContent = back.skills[0];\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'استخدمت JSON.stringify وJSON.parse', 'js': "return /JSON\\.stringify/.test(code)&&/JSON\\.parse/.test(code);"},
    {'t': 'الناتج HTML', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.trim()==='HTML';"},
  ]},
 21: {
  'brief': 'اعمل دالة divide بترمي خطأ لو المقسوم عليه صفر، واستدعيها جوه try/catch واطبع رسالة الخطأ في #out.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    function divide(a, b) {\n      if (b === 0) throw new Error(\'القسمة على صفر مش مسموحة\');\n      return a / b;\n    }\n    try {\n      divide(10, 0);\n    } catch (e) {\n      document.getElementById(\'out\').textContent = e.message;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه throw new Error', 'js': "return /throw\\s+new\\s+Error/.test(code);"},
    {'t': 'فيه try وcatch', 'js': "return /try\\s*\\{/.test(code)&&/catch\\s*\\(/.test(code);"},
    {'t': 'الناتج فيه رسالة الخطأ', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('القسمة')>-1;"},
  ]},
 22: {
  'brief': 'اطبع في #out رقم عشوائي صحيح بين ١ و٦، وسنة تاريخ 2026-01-22.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    const dice = Math.floor(Math.random() * 6) + 1;\n    const year = new Date(\'2026-01-22\').getFullYear();\n    document.getElementById(\'out\').textContent = dice + \' - \' + year;\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه Math.random مع Math.floor', 'js': "return /Math\\.random/.test(code)&&/Math\\.floor/.test(code);"},
    {'t': 'فيه new Date وgetFullYear', 'js': "return /new\\s+Date/.test(code)&&/getFullYear/.test(code);"},
    {'t': 'الناتج فيه 2026', 'js': "var o=doc.getElementById('out');return !!o&&o.textContent.indexOf('2026')>-1;"},
  ]},
 23: {
  'brief': 'استخدم setInterval لعدّ لـ٣ ثواني وطباعة العدد في #out، وبعدين وقّفه بـclearInterval.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    let seconds = 0;\n    const timer = setInterval(() => {\n      seconds++;\n      document.getElementById(\'out\').textContent = seconds;\n      if (seconds === 3) clearInterval(timer);\n    }, 1000);\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه setInterval وclearInterval', 'js': "return /setInterval/.test(code)&&/clearInterval/.test(code);"},
    {'t': 'العدّاد بيبدأ من صفر وبيزيد', 'js': "return /seconds\s*=\s*0/.test(code)&&/seconds\+\+|seconds\s*\+\s*1|\+\+seconds/.test(code);"},
  ]},
 24: {
  'brief': 'اكتب دالة async اسمها load بتستدعي fetch، وتفحص res.ok، ولو فيه خطأ تطبع «فشل» في #out، ولو تمام تطبع «تم». (مش هننفّذها على شبكة حقيقية).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <p id="out"></p>\n  <script>\n    async function load(url) {\n      const out = document.getElementById(\'out\');\n      try {\n        const res = await fetch(url);\n        if (!res.ok) throw new Error(\'فشل الطلب\');\n        const data = await res.json();\n        out.textContent = \'تم\';\n        return data;\n      } catch (e) {\n        out.textContent = \'فشل\';\n      }\n    }\n    // load(\'https://api.example.com/data\');\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه async وawait', 'js': "return /async/.test(code)&&/await/.test(code);"},
    {'t': 'فيه فحص res.ok', 'js': "return /res\\.ok|\\.ok\\b/.test(code);"},
    {'t': 'فيه try/catch', 'js': "return /try\\s*\\{/.test(code)&&/catch/.test(code);"},
  ]}
}
