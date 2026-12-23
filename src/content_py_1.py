# -*- coding: utf-8 -*-
# كورس Python — الدروس 1 إلى 10

LESSONS = [
{
 "id": 1, "phase": "البداية", "min": 12, "video": "",
 "title": "Python إيه وليه بنتعلمها",
 "blocks": [
  {"p": "Python لغة بتتقرا زي الإنجليزي تقريباً، وبتشتغل في مجالات كتير: سكربتات صغيرة، تحليل بيانات، ذكاء اصطناعي، خوادم ويب، وأتمتة مهام يومية."},
  {"h": "أول برنامج"},
  {"code": "print(\"أهلاً بيك في Python\")\nprint(2 + 3)", "file": "hello.py"},
  {"p": "سطر واحد بيكفي عشان تطبع نص أو تحسب. مفيش أقواس حوالين الكود، ومفيش `;` في آخر السطر، والمسافات البادئة (indentation) هي اللي بتحدد الأجزاء جوه بعض."},
  {"h": "إزاي بتشتغل"},
  {"p": "بتكتب ملف `.py`، وبتشغّله بـ`python3 file.py`. Python بتقرا الملف سطر سطر من فوق لتحت وبتنفذ."},
  {"h": "ليه Python"},
  {"list": ["قراءة سهلة، فبتفهم الكود بعد شهور.", "مكتبات جاهزة لكل حاجة تقريباً.", "بتشتغل على ويندوز وماك ولينكس.", "مناسبة لأول لغة برمجة وللشغل الحقيقي."]},
  {"h": "المسافات البادئة"},
  {"code": "if 5 > 3:\n    print(\"خمسة أكبر\")\n    print(\"والسطر ده جوه الشرط\")\nprint(\"والسطر ده بره الشرط\")", "file": "indent.py"},
  {"p": "الأربع مسافات قبل السطر معناها إنه جوه الشرط. لو المسافة غلط، Python بترمي `IndentationError`. ده أهم فرق بينها وبين لغات تانية."},
  {"tip": "اكتب كل مثال بإيدك مش بالنسخ. أول أسبوع الهدف إن إيدك تتعود على المسافات والنقطتين."},
  {"warn": "Python حساسة لحالة الحروف: `Print` مش زي `print`. ولو شغّلت الملف بأمر `python` على نظام فيه نسختين، استخدم `python3` عشان تبقى واضح."}
 ],
 "quiz": [
  {"q": "إيه اللي بيحدد الأجزاء جوه بعض في Python؟", "o": ["الأقواس {}", "المسافات البادئة", "الفاصلة المنقوطة", "الكلمات المحجوزة"], "a": 1, "why": "Python بتستخدم الإزاحة بدل الأقواس."},
  {"q": "إزاي تشغّل ملف بايثون؟", "o": ["python3 file.py", "file.py --run", "run file.py", "python file"], "a": 0, "why": "بتنادي المفسّر وبتديله اسم الملف."},
  {"q": "إيه اللي بيحصل لو المسافات غلط؟", "o": ["بيشتغل عادي", "IndentationError", "بيتجاهل السطر", "بيطبع تحذير"], "a": 1, "why": "الإزاحة جزء من صيغة اللغة."}
 ]
},
{
 "id": 2, "phase": "البداية", "min": 13, "video": "",
 "title": "المتغيرات والأنواع الأساسية",
 "blocks": [
  {"p": "المتغير اسم بيشاور على قيمة. في Python مش بتعلن نوع المتغير، النوع بيتبقى من القيمة نفسها."},
  {"h": "الأنواع الأساسية"},
  {"code": "name = \"بشوي\"      # نص str\nage = 22           # عدد صحيح int\nheight = 1.75      # عدد عشري float\nis_student = True  # منطقي bool\nnothing = None     # لا شيء", "file": "types.py"},
  {"h": "معرفة النوع"},
  {"code": "print(type(name))    # <class 'str'>\nprint(type(age))     # <class 'int'>\nprint(isinstance(age, int))  # True", "file": "types.py"},
  {"h": "أسماء المتغيرات"},
  {"list": ["حروف صغيرة وكبيرة وأرقام و`_`، ومتبدأش برقم.", "بنكتبها بـ`snake_case`: `user_name` مش `userName`.", "الاسم بيوصف المحتوى: `total_price` أحسن من `x`."]},
  {"h": "التحويل بين الأنواع"},
  {"code": "number = int(\"42\")       # 42\nprice = float(\"19.5\")     # 19.5\ntext = str(100)          # \"100\"\nflag = bool(0)           # False", "file": "convert.py"},
  {"p": "`input()` بترجع نص دايماً، فلو عايز رقم لازم تحوّله بنفسك. أغلب أخطاء المبتدئين بتيجي من هنا."},
  {"h": "إعادة التعيين"},
  {"code": "count = 1\ncount = count + 1   # أو count += 1\nprint(count)        # 2", "file": "counter.py"},
  {"tip": "خلي اسم المتغير يوصف معناه مش نوعه. `total` أوضح من `number2`، و`is_ready` أوضح من `flag`."},
  {"warn": "الأرقام العشرية في Python ليها دقة محدودة: `0.1 + 0.2` بيطلع `0.30000000000000004`. للحسابات المالية استخدم `Decimal` أو اشتغل بالقروش كأعداد صحيحة."}
 ],
 "quiz": [
  {"q": "إيه نوع القيمة 22؟", "o": ["str", "int", "float", "bool"], "a": 1, "why": "الأعداد الصحيحة نوعها int."},
  {"q": "إيه اللي بترجعه input()؟", "o": ["رقم", "نص", "قيمة منطقية", "None"], "a": 1, "why": "لازم تحوّل النص لرقم لو محتاج حساب."},
  {"q": "إيه نتيجة bool(0)؟", "o": ["True", "False", "0", "خطأ"], "a": 1, "why": "الصفر بيتحول لـFalse."}
 ]
},
{
 "id": 3, "phase": "البداية", "min": 13, "video": "",
 "title": "النصوص وطرق التعامل معها",
 "blocks": [
  {"p": "النص في Python سلسلة حروف، وليه طرق جاهزة كتير بتغنيك عن كتابة حلقات يدوية."},
  {"h": "الإنشاء"},
  {"code": "first = 'نص بعلامة واحدة'\nsecond = \"نص بعلامتين\"\nlong = \"\"\"نص\nعلى أكتر من سطر\"\"\"", "file": "strings.py"},
  {"h": "الطرق المهمة"},
  {"code": "title = \"  كورس Python  \"\nprint(title.strip())          # بدون فراغات الأطراف\nprint(title.strip().upper())  # كورس PYTHON\nprint(title.replace(\"Python\", \"JS\"))\nprint(\"python\" in title.lower())  # True\nprint(len(title.strip()))", "file": "strings.py"},
  {"h": "التقسيم والوصل"},
  {"code": "line = \"html,css,js\"\nparts = line.split(\",\")     # ['html', 'css', 'js']\nprint(\" | \".join(parts))     # html | css | js", "file": "split.py"},
  {"h": "الفهرسة والتقطيع"},
  {"code": "word = \"Python\"\nprint(word[0])      # P\nprint(word[-1])     # n\nprint(word[0:3])    # Pyt\nprint(word[::-1])   # nohtyP", "file": "slice.py"},
  {"p": "الفهرس بيبدأ من صفر، و`-1` معناها آخر حرف. التقطيع `[start:end]` بياخد من `start` لحد قبل `end`."},
  {"h": "النص غير قابل للتعديل"},
  {"code": "word = \"Python\"\n# word[0] = \"J\"  ← TypeError\nword = \"J\" + word[1:]   # الطريقة الصح\nprint(word)", "file": "immutable.py"},
  {"tip": "لو بتعمل سلسلة نصية في حلقة، اجمعها في قايمة وبعدين `\"\".join(...)`. الجمع بـ`+` في كل لفة أبطأ بكتير."},
  {"warn": "`split()` من غير معامل بتقسم على أي مسافة وتشيل الفراغات الزيادة. `split(\" \")` بتقسم على مسافة واحدة بس، والنتيجة مختلفة."}
 ],
 "quiz": [
  {"q": "إيه نتيجة \"Python\"[-1]؟", "o": ["P", "n", "خطأ", "None"], "a": 1, "why": "الفهرس السالب بيعد من الآخر."},
  {"q": "إيه اللي بيعمله strip()؟", "o": ["بيشيل حروف من النص", "بيشيل الفراغات من الأطراف", "بيقسّم النص", "بيحوّل لحروف كبيرة"], "a": 1, "why": "بيشيل الفراغات (وأي محارف محددة) من الطرفين."},
  {"q": "النص في Python قابل للتعديل؟", "o": ["أيوه", "لأ، لازم تبني نص جديد", "بس في النسخ الحديثة", "لو كان طويل"], "a": 1, "why": "النصوص غير قابلة للتعديل."}
 ]
},
{
 "id": 4, "phase": "البداية", "min": 12, "video": "",
 "title": "الأرقام والعمليات الحسابية",
 "blocks": [
  {"p": "العمليات الحسابية في Python واضحة، لكن فيه فرق مهم بين القسمة العادية وقسمة الأعداد الصحيحة."},
  {"h": "العمليات"},
  {"code": "print(7 + 2)    # 9\nprint(7 - 2)    # 5\nprint(7 * 2)    # 14\nprint(7 / 2)    # 3.5\nprint(7 // 2)   # 3\nprint(7 % 2)    # 1\nprint(7 ** 2)   # 49", "file": "math.py"},
  {"p": "`/` بترجع عدد عشري دايماً، و`//` بترجع الجزء الصحيح، و`%` بترجع الباقي. الباقي مفيد في معرفة الزوجي والفردي وفي التقسيم على صفحات."},
  {"h": "الاختصارات"},
  {"code": "total = 10\ntotal += 5    # 15\ntotal -= 3    # 12\ntotal *= 2    # 24\ntotal //= 5   # 4", "file": "short.py"},
  {"h": "التقريب"},
  {"code": "print(round(3.14159, 2))   # 3.14\nprint(abs(-7))             # 7\nprint(max(3, 9, 4))        # 9\nprint(min(3, 9, 4))        # 3", "file": "round.py"},
  {"h": "أولوية العمليات"},
  {"p": "الأقواس الأول، وبعدها الأس، وبعدها الضرب والقسمة، وبعدها الجمع والطرح. لو مش متأكد، حط أقواس: `(a + b) / 2` أوضح من الاعتماد على الترتيب."},
  {"h": "حساب نسبة"},
  {"code": "done = 7\ntotal = 10\npercent = round(done / total * 100)\nprint(str(percent) + \"%\")   # 70%", "file": "percent.py"},
  {"tip": "لو محتاج دقة مالية، اشتغل بالقروش كأعداد صحيحة أو استخدم `Decimal`. الأعداد العشرية العادية بتجمع أخطاء صغيرة."},
  {"warn": "القسمة على صفر بترمي `ZeroDivisionError` وبتوقف البرنامج. اتحقق من المقام قبل القسمة لو القيمة جاية من المستخدم."}
 ],
 "quiz": [
  {"q": "إيه نتيجة 7 // 2؟", "o": ["3.5", "3", "4", "1"], "a": 1, "why": "القسمة الصحيحة بترجع الجزء الصحيح."},
  {"q": "إيه نتيجة 7 % 2؟", "o": ["3", "1", "3.5", "0"], "a": 1, "why": "الباقي من القسمة."},
  {"q": "إيه اللي بيحصل في القسمة على صفر؟", "o": ["صفر", "ZeroDivisionError", "None", "ما لا نهاية"], "a": 1, "why": "Python بترمي استثناء وبتوقف التنفيذ."}
 ]
},
{
 "id": 5, "phase": "البداية", "min": 13, "video": "",
 "title": "طباعة النصوص وتنسيقها",
 "blocks": [
  {"p": "أي برنامج بيتكلم مع المستخدم من خلال نص مرتب. f-strings هي الطريقة الحديثة والأنضف لتنسيق النصوص."},
  {"h": "الطريقة الحديثة"},
  {"code": "name = \"بشوي\"\nlessons = 12\nprint(f\"أهلاً {name}، خلّصت {lessons} درس\")", "file": "fstring.py"},
  {"p": "حرف `f` قبل النص بيخلي أي `{ }` جواه يتقيّم ككود. تقدر تحط عمليات حسابية ونداءات دوال جوه الأقواس."},
  {"h": "التنسيق بالأرقام"},
  {"code": "price = 1234.5\nprint(f\"{price:.2f}\")     # 1234.50\nprint(f\"{price:,.2f}\")    # 1,234.50\nprint(f\"{42:03d}\")        # 042\nprint(f\"{'نص':>10}\")      # مسافات قبل النص", "file": "format.py"},
  {"h": "الطرق القديمة"},
  {"code": "print(\"أهلاً \" + name)          # جمع نصوص\nprint(\"أهلاً {}\".format(name))  # format\nprint(\"أهلاً %s\" % name)        # النسبة المئوية", "file": "old.py"},
  {"p": "الجمع بـ`+` شغال مع النصوص بس، ومش بيحوّل الأرقام. `\"عندك \" + 5` بيرمي خطأ، بينما `f\"عندك {5}\"` شغال."},
  {"h": "الأسطر والمسافات"},
  {"code": "print(\"سطر أول\\nسطر تاني\")\nprint(\"اسم\", \"عمر\", sep=\" | \")\nprint(\"بيتحمّل\", end=\"\")\nprint(\"…\")", "file": "lines.py"},
  {"tip": "استخدم f-strings دايماً في الكود الجديد. أوضح وأسرع من `format` ومن الجمع."},
  {"warn": "متستخدمش `print` جوه دالة بترجع قيمة. الطباعة مش إرجاع: الدالة اللي بتطبع وبترجع `None` مش هتشتغل صح لما حد يستخدم نتيجتها."}
 ],
 "quiz": [
  {"q": "إيه اللي بيخلي {name} يتقيّم في النص؟", "o": ["علامة f قبل النص", "الأقواس", "علامة %", "join"], "a": 0, "why": "f-string بتقيّم التعبيرات جوه الأقواس."},
  {"q": "إيه معنى :.2f؟", "o": ["عدد صحيح", "رقم بخانتين عشريتين", "نص", "نسبة"], "a": 1, "why": "تنسيق الأرقام بخانتين بعد العلامة."},
  {"q": "إيه نتيجة \"عندك \" + 5؟", "o": ["عندك 5", "TypeError", "عندك None", "5"], "a": 1, "why": "مش مسموح جمع نص ورقم."}
 ]
},
{
 "id": 6, "phase": "التحكم في المسار", "min": 13, "video": "",
 "title": "الشروط: if وelif وelse",
 "blocks": [
  {"p": "الشروط بتخلي البرنامج ياخد قرار. الشرط في Python بيتكتب من غير أقواس، وبعده نقطتين، والكود جواه بمسافة بادئة."},
  {"h": "الشكل"},
  {"code": "score = 85\n\nif score >= 90:\n    print(\"ممتاز\")\nelif score >= 70:\n    print(\"جيد\")\nelse:\n    print(\"محتاج مراجعة\")", "file": "grade.py"},
  {"p": "`elif` بتتفحص بس لو اللي قبلها فشل، والترتيب مهم. لو بدأت بـ`score >= 70` الأول، الـ90 هتتحسب «جيد»."},
  {"h": "عمليات المقارنة"},
  {"code": "print(5 > 3)     # True\nprint(5 == 5)    # True\nprint(5 != 4)    # True\nprint(3 <= 3)    # True", "file": "compare.py"},
  {"h": "الربط المنطقي"},
  {"code": "age = 20\nhas_id = True\n\nif age >= 18 and has_id:\n    print(\"مسموح بالدخول\")\n\nif age < 18 or not has_id:\n    print(\"مش مسموح\")", "file": "logic.py"},
  {"h": "الشروط المتداخلة"},
  {"code": "if user:\n    if user[\"active\"]:\n        print(\"أهلاً\")\n\n# أوضح: شرط واحد مركب\nif user and user[\"active\"]:\n    print(\"أهلاً\")", "file": "nested.py"},
  {"p": "التداخل الزيادة بيصعّب القراءة. لو دخلت أكتر من مستويين، فكر في دالة منفصلة أو شرط مركب."},
  {"h": "قيم بتتحسب True أو False"},
  {"code": "items = []\nif not items:\n    print(\"القايمة فاضية\")\n\nname = \"\"\nif not name:\n    print(\"الاسم فاضي\")", "file": "truthy.py"},
  {"p": "القايمة الفاضية والنص الفاضي والصفر و`None` كلهم بيتحسبوا `False`. ده بيخلي الكود أقصر، بس خد بالك: `0` و`False` مش دايماً نفس المعنى."},
  {"tip": "اكتب الشرط بصيغة إيجابية واضحة. `if not is_closed` أوضح من `if is_closed == False`."},
  {"warn": "`=` للتعيين و`==` للمقارنة. كتابة `if x = 5` بترمي خطأ، وده مفيد لأنه بيمسك الغلطة بدري."}
 ],
 "quiz": [
  {"q": "إيه وظيفة elif؟", "o": ["بتتفحص لو اللي قبلها فشل", "بتتنفذ دايماً", "بتلغي الشرط", "بتعيد الكود"], "a": 0, "why": "سلسلة شروط بترتيب."},
  {"q": "إيه نتيجة bool([])؟", "o": ["True", "False", "خطأ", "None"], "a": 1, "why": "القايمة الفاضية بتتحسب False."},
  {"q": "إيه الفرق بين = و==؟", "o": ["مفيش فرق", "الأول تعيين والتاني مقارنة", "العكس", "التاني للرياضيات"], "a": 1, "why": "التعيين بيحط قيمة، والمقارنة بترجع True/False."}
 ]
},
{
 "id": 7, "phase": "التحكم في المسار", "min": 13, "video": "",
 "title": "حلقة for والتكرار على البيانات",
 "blocks": [
  {"p": "`for` في Python بتلف على عناصر أي حاجة قابلة للتكرار: قايمة، نص، قاموس، أو نطاق أرقام. مفيش عدّاد يدوي زي لغات تانية."},
  {"h": "على قايمة"},
  {"code": "lessons = [\"HTML\", \"CSS\", \"JS\"]\n\nfor lesson in lessons:\n    print(f\"الدرس: {lesson}\")", "file": "loop.py"},
  {"h": "على نطاق أرقام"},
  {"code": "for i in range(3):\n    print(i)      # 0 1 2\n\nfor i in range(1, 4):\n    print(i)      # 1 2 3\n\nfor i in range(10, 0, -2):\n    print(i)      # 10 8 6 4 2", "file": "range.py"},
  {"p": "`range(stop)` بتوقف قبل `stop`. و`range(start, stop, step)` بتحدد البداية والخطوة، والخطوة ممكن تكون سالبة."},
  {"h": "مع الفهرس"},
  {"code": "for index, lesson in enumerate(lessons, start=1):\n    print(index, lesson)", "file": "enumerate.py"},
  {"p": "`enumerate` بتديك الفهرس والقيمة مع بعض، فمش محتاج تعدّاد يدوي. ده أنضف وأقل عرضة للخطأ."},
  {"h": "التراكم"},
  {"code": "total = 0\nfor price in [250, 100, 400]:\n    total += price\nprint(total)   # 750", "file": "sum.py"},
  {"h": "الحلقة على نص"},
  {"code": "for letter in \"Python\":\n    print(letter)", "file": "letters.py"},
  {"tip": "لو بتجمع قايمة من حلقة، ابدأ بقايمة فاضية واعمل `append`. ولو بتجمع رقم، ابدأ بصفر وجمع."},
  {"warn": "متعدّلش القايمة اللي بتلف عليها جواها. خد نسخة `for x in items[:]` أو اجمع النتيجة في قايمة جديدة."}
 ],
 "quiz": [
  {"q": "إيه نتيجة range(3)؟", "o": ["1 2 3", "0 1 2", "0 1 2 3", "3"], "a": 1, "why": "range بتوقف قبل القيمة المحددة."},
  {"q": "إيه فايدة enumerate؟", "o": ["بتديك الفهرس والقيمة مع بعض", "بترتب القايمة", "بتعد العناصر", "بتقسم النص"], "a": 0, "why": "بتوفر عدّاد يدوي."},
  {"q": "ليه منعدّلش القايمة أثناء اللف عليها؟", "o": ["لأنها أبطأ", "لأن النتيجة تبقى غير متوقعة", "لأن Python بتمنعها", "لأنها بتتمسح"], "a": 1, "why": "التعديل أثناء التكرار بيخلي الفهرس يتخطى عناصر."}
 ]
},
{
 "id": 8, "phase": "التحكم في المسار", "min": 13, "video": "",
 "title": "while وbreak وcontinue",
 "blocks": [
  {"p": "`while` بتلف طول ما الشرط صح. مناسبة لما مش عارف عدد اللفات مقدماً، زي القراءة لحد ما المستخدم يكتب «خروج»."},
  {"h": "الشكل"},
  {"code": "count = 0\nwhile count < 3:\n    print(count)\n    count += 1", "file": "while.py"},
  {"p": "لو نسيت `count += 1`، الشرط بيفضل صح والحلقة ما بتخلصش. ده اسمه حلقة لا نهائية، وأشهر سبب لتعليق البرنامج."},
  {"h": "break وcontinue"},
  {"code": "for n in range(10):\n    if n == 5:\n        break        # اخرج من الحلقة\n    if n % 2 == 0:\n        continue     # تخطى باقي اللفة\n    print(n)         # 1 3", "file": "control.py"},
  {"h": "while مع إدخال"},
  {"code": "while True:\n    command = input(\"اكتب أمر: \").strip()\n    if command == \"خروج\":\n        break\n    print(\"الأمر:\", command)", "file": "cli.py"},
  {"p": "`while True` مع `break` نمط شائع: بتلف لحد ما تحصل على الحالة اللي بتوقفها. المهم إن كل مسار في الحلقة يوصل لـ`break` أو لتغيير الشرط."},
  {"h": "else مع الحلقات"},
  {"code": "for n in [2, 4, 6]:\n    if n % 2:\n        print(\"فيه فردي\")\n        break\nelse:\n    print(\"كله زوجي\")", "file": "loopelse.py"},
  {"p": "`else` بعد الحلقة بتتنفذ بس لو الحلقة خلصت من غير `break`. مفيدة في البحث: لو مالقيتش حاجة، نفّذ حاجة تانية."},
  {"tip": "لو محتاج تعدّاد، `for` مع `range` أوضح من `while`. استخدم `while` لما الشرط نفسه هو اللي بيحدد الاستمرار."},
  {"warn": "الحلقة اللي ما بتخلصش بتوقف البرنامج. لو بتجرب `while`، ضيف حد أقصى للّفات في أول تجربة."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله break؟", "o": ["بيخرج من الحلقة", "بيتخطى اللفة", "بيعيد الحلقة", "بيوقف البرنامج"], "a": 0, "why": "بيقطع التكرار فوراً."},
  {"q": "إيه اللي بيعمله continue؟", "o": ["بيخرج من الحلقة", "بيتخطى باقي اللفة ويكمل", "بيوقف البرنامج", "بيعيد الشرط"], "a": 1, "why": "بيروح للفة التالية من غير تنفيذ الباقي."},
  {"q": "إمتى بتتنفذ else بعد الحلقة؟", "o": ["دايماً", "لو الحلقة خلصت من غير break", "لو فيه خطأ", "لو الحلقة فاضية"], "a": 1, "why": "else مرتبطة بعدم حدوث break."}
 ]
},
{
 "id": 9, "phase": "البيانات", "min": 13, "video": "",
 "title": "القوايم: تخزين وتعديل مجموعة قيم",
 "blocks": [
  {"p": "القايمة (list) هي أكثر هيكل بيانات هتستخدمه. بتخزن عناصر بترتيب، وبتقدر تضيف وتحذف وتعدّل."},
  {"h": "الإنشاء والوصول"},
  {"code": "lessons = [\"HTML\", \"CSS\", \"JS\"]\nprint(lessons[0])    # HTML\nprint(lessons[-1])   # JS\nprint(len(lessons))  # 3", "file": "list.py"},
  {"h": "التعديل"},
  {"code": "lessons.append(\"Python\")     # في الآخر\nlessons.insert(1, \"Git\")     # في مكان محدد\nlessons.remove(\"CSS\")        # بالحذف بالقيمة\nlast = lessons.pop()          # سحب آخر عنصر\nlessons[0] = \"HTML5\"          # تعديل بالموقع", "file": "list_edit.py"},
  {"h": "الترتيب والعكس"},
  {"code": "scores = [70, 95, 80]\nscores.sort()               # تصاعدي، بيعدل القايمة\nprint(sorted(scores, reverse=True))\nscores.reverse()", "file": "sort.py"},
  {"p": "`sort()` بتعدّل القايمة نفسها وبترجع `None`. `sorted()` بترجع قايمة جديدة وبتسيب الأصلية زي ما هي. الخلط بينهم بيسيب قوايم فاضية بالغلط."},
  {"h": "التقطيع"},
  {"code": "numbers = [1, 2, 3, 4, 5]\nprint(numbers[1:3])    # [2, 3]\nprint(numbers[:2])     # [1, 2]\nprint(numbers[2:])     # [3, 4, 5]\nprint(numbers[::-1])   # معكوسة", "file": "slice_list.py"},
  {"h": "البحث والعد"},
  {"code": "print(\"JS\" in lessons)        # True\nprint(lessons.index(\"JS\"))   # الموقع\nprint([1, 2, 2].count(2))    # 2", "file": "search.py"},
  {"tip": "خلي عناصر القايمة من نفس النوع لما تقدر. القايمة اللي فيها نصوص وأرقام وقوايم بتصعّب المرور عليها بعدين."},
  {"warn": "`a = b` مع القوايم بينسخ المرجع مش المحتوى. تعديل `a` بيعدّل `b`. لو محتاج نسخة مستقلة: `a = b.copy()` أو `a = b[:]`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين sort وsorted؟", "o": ["sort بتعدل القايمة وsorted بترجع جديدة", "العكس", "مفيش فرق", "sorted للمتون بس"], "a": 0, "why": "sort في المكان، sorted بترجع قايمة جديدة."},
  {"q": "إيه نتيجة [1,2,3][::-1]؟", "o": ["[1,2,3]", "[3,2,1]", "[2,3]", "خطأ"], "a": 1, "why": "الخطوة السالبة بتعكس الترتيب."},
  {"q": "إيه اللي يحصل مع a = b للقوايم؟", "o": ["نسخة مستقلة", "نفس المرجع", "خطأ", "نسخة سطحية"], "a": 1, "why": "التعيين بينسخ المرجع فقط."}
 ]
},
{
 "id": 10, "phase": "البيانات", "min": 14, "video": "",
 "title": "القواميس: بيانات بمفاتيح",
 "blocks": [
  {"p": "القاموس بيخزن قيم بمفاتيح بدل المواقع. مناسب لما تحتاج تدور على قيمة باسمها زي `user[\"name\"]`."},
  {"h": "الإنشاء"},
  {"code": "user = {\n    \"name\": \"بشوي\",\n    \"age\": 22,\n    \"skills\": [\"HTML\", \"CSS\"],\n}\nprint(user[\"name\"])\nprint(user.get(\"city\", \"غير محدد\"))", "file": "dict.py"},
  {"p": "`user[\"city\"]` بترمي `KeyError` لو المفتاح مش موجود، لكن `get` بترجع قيمة افتراضية بهدوء. استخدم `get` لما المفتاح ممكن يكون ناقص."},
  {"h": "التعديل"},
  {"code": "user[\"city\"] = \"القاهرة\"      # إضافة أو تعديل\nuser[\"age\"] = 23\ndel user[\"skills\"]             # حذف\nprint(list(user.keys()))\nprint(list(user.values()))\nprint(list(user.items()))", "file": "dict_edit.py"},
  {"h": "المرور على القاموس"},
  {"code": "for key, value in user.items():\n    print(key, \"=\", value)", "file": "dict_loop.py"},
  {"h": "القاموس المتداخل"},
  {"code": "courses = {\n    \"js\": {\"lessons\": 60, \"level\": \"متوسط\"},\n    \"css\": {\"lessons\": 50, \"level\": \"مبتدئ\"},\n}\nprint(courses[\"js\"][\"lessons\"])   # 60", "file": "nested_dict.py"},
  {"h": "العدّ بالقاموس"},
  {"code": "text = \"html css js css\"\ncounts = {}\nfor word in text.split():\n    counts[word] = counts.get(word, 0) + 1\nprint(counts)   # {'html': 1, 'css': 2, 'js': 1}", "file": "count.py"},
  {"p": "`counts.get(word, 0) + 1` هو النمط القياسي للعد. من غير القيمة الافتراضية، أول ظهور للكلمة هيرمي `KeyError`."},
  {"tip": "المفاتيح لازم تكون من نوع غير قابل للتعديل (نص أو رقم أو tuple). القوايم مينفعش تكون مفاتيح."},
  {"warn": "ترتيب القاموس محفوظ بترتيب الإضافة، لكن متعتمدش على الترتيب في المنطق. لو محتاج ترتيب محدد، رتّب المفاتيح بنفسك."}
 ],
 "quiz": [
  {"q": "إيه فايدة get؟", "o": ["بترجع قيمة افتراضية لو المفتاح مش موجود", "بتحذف المفتاح", "بترتب القاموس", "بتضيف مفتاح"], "a": 0, "why": "بتمنع KeyError."},
  {"q": "إيه اللي بيطلع من items()؟", "o": ["المفاتيح بس", "القيم بس", "أزواج المفتاح والقيمة", "عدد العناصر"], "a": 2, "why": "أزواج بتتفك في حلقة."},
  {"q": "إيه نوع المفاتيح المسموح؟", "o": ["أي نوع", "أنواع غير قابلة للتعديل", "نصوص بس", "أرقام بس"], "a": 1, "why": "المفاتيح لازم تكون hashable."}
 ]
}
]

EX = {
 1: {
  'brief': 'اكتب برنامج بيطبع سطر «أهلاً بيك في Python» وسطر تاني فيه ناتج جمع ٢ + ٣ باستخدام print.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    print("أهلاً بيك في Python")\n    print(2 + 3)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه print للنص', 'js': "return /print\\(\\s*[\"']/.test(code);"},
    {'t': 'فيه print لجمع', 'js': "return /print\\(\\s*2\\s*\\+\\s*3\\s*\\)/.test(code);"},
    {'t': 'مفيش فاصلة منقوطة في آخر السطر', 'js': "return !/print\\([^)]*\\);/.test(code);"},
  ]},
 2: {
  'brief': 'اعمل متغيرات: name نص، age رقم صحيح، height رقم عشري، is_student قيمة منطقية، واطبع نوع كل واحد باستخدام type.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    name = "بشوي"\n    age = 22\n    height = 1.75\n    is_student = True\n\n    print(type(name))\n    print(type(age))\n    print(type(height))\n    print(type(is_student))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه متغير نص ورقم', 'js': "return /name\\s*=\\s*[\"']/.test(code)&&/age\\s*=\\s*\\d+/.test(code);"},
    {'t': 'فيه رقم عشري ومنطقي', 'js': "return /height\\s*=\\s*\\d+\\.\\d+/.test(code)&&/is_student\\s*=\\s*(True|False)/.test(code);"},
    {'t': 'بيطبع الأنواع بـtype', 'js': "return (code.match(/type\\(/g)||[]).length>=3;"},
  ]},
 3: {
  'brief': 'اعمل متغير نص فيه مسافات زيادة، واطبع نسخة بدون المسافات وبحروف كبيرة، وقسّمه بـsplit ووصّل الأجزاء بـjoin.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    text = "  html css js  "\n\n    print(text.strip())\n    print(text.strip().upper())\n    parts = text.strip().split()\n    print(" | ".join(parts))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيستخدم strip', 'js': "return /\\.strip\\(\\)/.test(code);"},
    {'t': 'بيستخدم upper', 'js': "return /\\.upper\\(\\)/.test(code);"},
    {'t': 'بيستخدم split وjoin', 'js': "return /\\.split\\(/.test(code)&&/\\.join\\(/.test(code);"},
  ]},
 4: {
  'brief': 'اطبع ناتج قسمة عادية وقسمة صحيحة وباقي القسمة لـ٧ و٢، واستخدم الاختصار += مرة واحدة على الأقل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    print(7 / 2)\n    print(7 // 2)\n    print(7 % 2)\n\n    total = 10\n    total += 5\n    print(total)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه القسمة العادية والصحيحة', 'js': "return /7\\s*\\/\\s*2/.test(code)&&/7\\s*\\/\\/\\s*2/.test(code);"},
    {'t': 'فيه باقي القسمة', 'js': "return /7\\s*%\\s*2/.test(code);"},
    {'t': 'فيه اختصار +=', 'js': "return /\\+=/.test(code);"},
  ]},
 5: {
  'brief': 'اعمل متغيرات name وlessons، واطبع جملة بـf-string فيها الاسم وعدد الدروس، واطبع رقم عشري بخانتين باستخدام التنسيق :.2f.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    name = "بشوي"\n    lessons = 12\n    price = 1234.5\n\n    print(f"أهلاً {name}، خلّصت {lessons} درس")\n    print(f"{price:.2f}")\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه f-string بالاسم', 'js': "return /f\"[^\"]*\\{name\\}/.test(code)||/f'[^']*\\{name\\}/.test(code);"},
    {'t': 'فيه تنسيق .2f', 'js': "return /:\\.2f/.test(code);"},
    {'t': 'مفيش جمع نص مع رقم', 'js': "return !/[\"']\\s*\\+\\s*lessons/.test(code);"},
  ]},
 6: {
  'brief': 'اعمل متغير score واكتب شرط if وelif وelse بيطبع «ممتاز» لو ٩٠ أو أكتر، «جيد» لو ٧٠ أو أكتر، وغير كده «محتاج مراجعة».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    score = 85\n\n    if score >= 90:\n        print("ممتاز")\n    elif score >= 70:\n        print("جيد")\n    else:\n        print("محتاج مراجعة")\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه if وelif وelse', 'js': "return /if .*:/.test(code)&&/elif .*:/.test(code)&&/else:/.test(code);"},
    {'t': 'الشرط بيستخدم المقارنة', 'js': "return /score\\s*>=\\s*90/.test(code);"},
    {'t': 'الترتيب صح: ٩٠ قبل ٧٠', 'js': "return code.indexOf('90')<code.indexOf('70');"},
  ]},
 7: {
  'brief': 'اعمل قايمة lessons، والف عليها بـfor واطبع كل درس مع رقمه باستخدام enumerate يبدأ من ١، واجمع عدد الدروس في متغير total.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    lessons = ["HTML", "CSS", "JS"]\n    total = 0\n\n    for index, lesson in enumerate(lessons, start=1):\n        print(index, lesson)\n        total += 1\n\n    print(total)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه for على القايمة', 'js': "return /for .* in .*:/.test(code);"},
    {'t': 'بيستخدم enumerate', 'js': "return /enumerate\\(/.test(code);"},
    {'t': 'بيجمع في total', 'js': "return /total\\s*\\+=\\s*1/.test(code);"},
  ]},
 8: {
  'brief': 'اكتب حلقة while بتلف لحد ما العداد يوصل ٣، جواها شرط break لو العداد ٥ وشرط continue للأرقام الزوجية، واطبع الأرقام الفردية.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    count = 0\n\n    while count < 10:\n        count += 1\n        if count == 5:\n            break\n        if count % 2 == 0:\n            continue\n        print(count)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه while بشرط', 'js': "return /while .*:/.test(code);"},
    {'t': 'العداد بيتزود جوه الحلقة', 'js': "return /count\\s*\\+=\\s*1/.test(code);"},
    {'t': 'فيه break وcontinue', 'js': "return /break/.test(code)&&/continue/.test(code);"},
  ]},
 9: {
  'brief': 'اعمل قايمة، ضيف عليها عنصر بـappend، احذف عنصر بـremove، اطبع نسخة مرتبة بـsorted بدون تعديل الأصلية، واطبع أول عنصرين بتقطيع.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    lessons = ["HTML", "CSS", "JS"]\n\n    lessons.append("Python")\n    lessons.remove("CSS")\n\n    print(sorted(lessons))\n    print(lessons[:2])\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه append وremove', 'js': "return /\\.append\\(/.test(code)&&/\\.remove\\(/.test(code);"},
    {'t': 'بيستخدم sorted مش sort', 'js': "return /sorted\\(/.test(code)&&!/\\.sort\\(\\)/.test(code);"},
    {'t': 'فيه تقطيع', 'js': "return /\\[\\s*:2\\s*\\]|\\[:2\\]/.test(code);"},
  ]},
 10: {
  'brief': 'اعمل قاموس user فيه name وage، اطبع الاسم، استخدم get لمفتاح مش موجود بقيمة افتراضية، ضيف مفتاح city، والف على items واطبع كل زوج.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    user = {"name": "بشوي", "age": 22}\n\n    print(user["name"])\n    print(user.get("city", "غير محدد"))\n\n    user["city"] = "القاهرة"\n\n    for key, value in user.items():\n        print(key, "=", value)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قاموس بمفتاحين', 'js': "return /\\{\\s*\"name\"/.test(code)&&/\"age\"/.test(code);"},
    {'t': 'بيستخدم get بقيمة افتراضية', 'js': "return /\\.get\\([^)]*,[^)]*\\)/.test(code);"},
    {'t': 'بيضيف مفتاح ويلف على items', 'js': "return /user\\[\"city\"\\]\\s*=/.test(code)&&/\\.items\\(\\)/.test(code);"},
  ]},
}
