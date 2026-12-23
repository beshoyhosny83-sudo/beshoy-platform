# -*- coding: utf-8 -*-
# كورس Python — الدروس 11 إلى 20

LESSONS = [
{
 "id": 11, "phase": "البيانات", "min": 12, "video": "",
 "title": "tuples: قايمة ما بتتغيرش",
 "blocks": [
  {"p": "الـtuple زي القايمة لكن مش قابلة للتعديل بعد الإنشاء. مناسبة للبيانات الثابتة اللي لازم تفضل زي ما هي."},
  {"h": "الإنشاء"},
  {"code": "point = (3, 5)\ncolors = (\"أحمر\", \"أخضر\")\nsingle = (7,)     # فاصلة ضرورية لعنصر واحد", "file": "tuple.py"},
  {"p": "`(7)` دي رقم بين أقواس، مش tuple. العنصر الواحد لازم يبقى فيه فاصلة: `(7,)`."},
  {"h": "الاستخدام"},
  {"code": "point = (3, 5)\nx, y = point        # تفكيك\nprint(x, y)\n\nprint(point[0])\nprint(len(point))", "file": "unpack.py"},
  {"h": "الفايدة"},
  {"list": ["أمان: مفيش تعديل بالغلط.", "سرعة أعلى شوية من القايمة.", "تقدر تكون مفتاح في قاموس (القايمة لأ).", "بترجع أكتر من قيمة من دالة بشكل طبيعي."]},
  {"h": "إرجاع أكتر من قيمة"},
  {"code": "def min_max(numbers):\n    return min(numbers), max(numbers)\n\nlow, high = min_max([4, 9, 1])\nprint(low, high)   # 1 9", "file": "minmax.py"},
  {"p": "الدالة بترجع tuple فعلياً، والتفكيك بيوزع القيم على متغيرين. ده النمط الأشهر لاستخدام tuples."},
  {"h": "التحويل"},
  {"code": "items = tuple([1, 2, 3])\nback = list(items)", "file": "convert.py"},
  {"tip": "لو البيانات مجموعة قيم ثابتة زي إحداثيات أو إعدادات، استخدم tuple. لو هتتغير، قايمة."},
  {"warn": "الـtuple نفسها ما بتتغيرش، لكن لو جواها قايمة، القايمة دي ممكن تتعدل. الثبات هنا على مستوى العناصر المباشرة بس."}
 ],
 "quiz": [
  {"q": "إيه tuple بعنصر واحد؟", "o": ["(7)", "(7,)", "[7]", "7"], "a": 1, "why": "الفاصلة هي اللي بتخليها tuple."},
  {"q": "إيه ميزة tuple كـمفتاح قاموس؟", "o": ["إنها أسرع", "إنها غير قابلة للتعديل فمسموح كمفتاح", "إنها بتتقفل", "إنها بتترتب"], "a": 1, "why": "المفاتيح لازم تكون hashable."},
  {"q": "الدالة اللي بترجع قيمتين بترجع إيه؟", "o": ["قايمة", "tuple", "قاموس", "نص"], "a": 1, "why": "الإرجاع المتعدد بيبقى tuple."}
 ]
},
{
 "id": 12, "phase": "البيانات", "min": 13, "video": "",
 "title": "المجموعات (sets) وإزالة التكرار",
 "blocks": [
  {"p": "الـset بيخزن قيم فريدة بدون ترتيب. أسرع طريقة لإزالة التكرار ومعرفة العناصر المشتركة."},
  {"h": "الإنشاء"},
  {"code": "tags = {\"html\", \"css\", \"js\"}\nempty = set()        # مجموعة فاضية\n\nnumbers = {1, 2, 2, 3}\nprint(numbers)       # {1, 2, 3}", "file": "sets.py"},
  {"p": "`{}` لوحدها قاموس فاضي مش set. المجموعة الفاضية بتتعمل بـ`set()`."},
  {"h": "العمليات"},
  {"code": "a = {1, 2, 3}\nb = {3, 4}\n\nprint(a | b)   # اتحاد: {1, 2, 3, 4}\nprint(a & b)   # تقاطع: {3}\nprint(a - b)   # فرق: {1, 2}\nprint(a ^ b)   # اللي في واحد بس", "file": "set_ops.py"},
  {"h": "إزالة التكرار"},
  {"code": "emails = [\"a@x.com\", \"b@x.com\", \"a@x.com\"]\nunique = set(emails)\nprint(len(unique))        # 2\nprint(sorted(unique))     # ترتيب محدد", "file": "dedupe.py"},
  {"p": "`set` بترجع العناصر بترتيب غير مضمون. لو محتاج ترتيب، استخدم `sorted()` بعد التحويل."},
  {"h": "الإضافة والحذف"},
  {"code": "seen = set()\nseen.add(\"html\")\nseen.discard(\"css\")   # مش بيرمي خطأ لو مش موجود\nprint(\"html\" in seen)  # True", "file": "set_edit.py"},
  {"h": "إمتى تستخدمها"},
  {"p": "لما يهمك «هل موجود؟» أو «إيه الفريد؟» مش الترتيب. البحث في set أسرع بكتير من البحث في قايمة كبيرة."},
  {"tip": "لو بتدور على عناصر كثيرة في قايمة كبيرة، حوّلها لـset الأول. التحويل مرة واحدة بيوفر وقت في كل بحث."},
  {"warn": "عناصر الـset لازم تكون غير قابلة للتعديل. متحطش قايمة أو قاموس جواها."}
 ],
 "quiz": [
  {"q": "إزاي تعمل set فاضية؟", "o": ["{}", "set()", "[]", "()"], "a": 1, "why": "{} قاموس فاضي."},
  {"q": "إيه نتيجة {1,2,3} & {3,4}؟", "o": ["{1,2,3,4}", "{3}", "{1,2}", "{4}"], "a": 1, "why": "التقاطع بيرجع المشترك."},
  {"q": "إيه فايدة set في البحث؟", "o": ["أسرع في التحقق من الوجود", "بتحافظ على الترتيب", "بتخزن أنواع مختلفة", "بتوفر ذاكرة"], "a": 0, "why": "البحث في set أسرع من القايمة."}
 ]
},
{
 "id": 13, "phase": "البيانات", "min": 13, "video": "",
 "title": "اختيار الهيكل الصح: قايمة ولا قاموس ولا مجموعة",
 "blocks": [
  {"p": "اختيار الهيكل بيحدد شكل الكود بعد كده. القرار بسيط لو سألت سؤالين: محتاج ترتيب؟ ومحتاج أدور بمفتاح؟"},
  {"h": "المقارنة"},
  {"list": ["قايمة `[]`: مرتبة، بتتعدل، بتقبل تكرار.", "tuple `()`: مرتبة، ثابتة.", "قاموس `{}`: مفاتيح وقيم، بحث سريع بالمفتاح.", "مجموعة `set()`: فريدة، بدون ترتيب، بحث سريع."]},
  {"h": "أمثلة من الواقع"},
  {"code": "lessons = [\"HTML\", \"CSS\"]                       # ترتيب مهم\npoint = (3, 5)                                  # قيم ثابتة\nlesson = {\"title\": \"الدوال\", \"minutes\": 14}      # حقول مسماة\ntags = {\"html\", \"css\"}                          # فريد بدون ترتيب", "file": "choose.py"},
  {"h": "قايمة قواميس"},
  {"code": "lessons = [\n    {\"id\": 1, \"title\": \"المتغيرات\"},\n    {\"id\": 2, \"title\": \"الشروط\"},\n]\nfor item in lessons:\n    print(item[\"title\"])", "file": "records.py"},
  {"p": "ده الشكل الأشهر للبيانات الجاية من API أو ملف: قايمة من سجلات، كل سجل قاموس. الترتيب من القايمة، والحقول من القاموس."},
  {"h": "فهرس سريع"},
  {"code": "by_id = {item[\"id\"]: item for item in lessons}\nprint(by_id[2][\"title\"])   # الشروط", "file": "index.py"},
  {"p": "لو بتدور على عنصر بمعرّف في قايمة كبيرة مرات كتير، اعمل قاموس فهرس مرة واحدة. البحث بيبقى فوري بدل مرور كامل."},
  {"tip": "ابدأ بأبسط هيكل: قايمة. لو لقيت نفسك بتعمل `for` للبحث عن عنصر، حوّلها لقاموس بمفتاح البحث."},
  {"warn": "خلط الأنواع في قايمة واحدة (نصوص وأرقام وقوايم) بيمنع أي معالجة عامة. لو محتاج أنواع مختلفة، قاموس بحقول مسمّاة أوضح."}
 ],
 "quiz": [
  {"q": "إمتى تستخدم قاموس؟", "o": ["لما تحتاج تدور بمفتاح", "لما تحتاج ترتيب", "لما تحتاج تكرار", "لما تحتاج ثبات"], "a": 0, "why": "القاموس بحث سريع بالمفتاح."},
  {"q": "إيه الشكل الشائع لبيانات API؟", "o": ["نص واحد", "قايمة من قواميس", "مجموعة", "tuple أرقام"], "a": 1, "why": "سجلات متعددة بحقول مسمّاة."},
  {"q": "إيه فايدة قاموس الفهرس؟", "o": ["بيوفر بحث كامل لكل عنصر", "بيحافظ على الترتيب", "بيقلل الحجم", "بيلغي الحلقات"], "a": 0, "why": "البحث بالمفتاح فوري بدل المرور على الكل."}
 ]
},
{
 "id": 14, "phase": "البيانات", "min": 14, "video": "",
 "title": "الاختصار: comprehensions",
 "blocks": [
  {"p": "بناء قايمة من قايمة تانية بحلقة وسطر `append` بيتكتب في سطر واحد مفهوم. الاسم: list comprehension."},
  {"h": "المقارنة"},
  {"code": "numbers = [1, 2, 3, 4]\n\n# الطريقة الطويلة\nsquares = []\nfor n in numbers:\n    squares.append(n * n)\n\n# الطريقة المختصرة\nsquares = [n * n for n in numbers]", "file": "comp.py"},
  {"h": "مع شرط"},
  {"code": "numbers = [1, 2, 3, 4, 5]\nevens = [n for n in numbers if n % 2 == 0]\nprint(evens)   # [2, 4]", "file": "comp_if.py"},
  {"h": "قاموس"},
  {"code": "lessons = [{\"id\": 1, \"title\": \"المتغيرات\"}]\nby_id = {l[\"id\"]: l[\"title\"] for l in lessons}\nprint(by_id)", "file": "dict_comp.py"},
  {"h": "مجموعة"},
  {"code": "words = [\"html\", \"css\", \"html\"]\nunique = {w for w in words}\nprint(unique)   # {'html', 'css'}", "file": "set_comp.py"},
  {"h": "تحويل بيانات"},
  {"code": "raw = [\" 10 \", \" 20 \", \"\"]\nnumbers = [int(x) for x in raw if x.strip()]\nprint(numbers)   # [10, 20]", "file": "clean.py"},
  {"p": "الشرط في الآخر بي filtr: العنصر بيعدي بس لو الشرط صح. الترتيب مهم: `[x for x in items if cond]` مش `[x if cond for x in items]`."},
  {"h": "إمتى ما تستخدمهاش"},
  {"p": "لو الاختصار طال أو فيه شرطين متداخلين، اكتب حلقة عادية. القراءة أهم من الاختصار."},
  {"tip": "الاختصار مفيد في التحويل والفلترة البسيطة. لو محتاج تعدّل حاجة أثناء المرور أو تطبع، الحلقة العادية أوضح."},
  {"warn": "الاختصار بيرجع قايمة جديدة دايماً، مش بيعدّل الأصلية. لو محتاج تعديل في المكان، استخدم حلقة على نفس القايمة."}
 ],
 "quiz": [
  {"q": "إيه نتيجة [n*2 for n in [1,2] if n>1]؟", "o": ["[2,4]", "[4]", "[2]", "[1,2]"], "a": 1, "why": "الشرط بيعدّي ٢ بس."},
  {"q": "إزاي تعمل قاموس باختصار؟", "o": ["{k: v for ...}", "[k: v for ...]", "(k: v for ...)", "{k, v for ...}"], "a": 0, "why": "الأقواس المعرّفة للقاموس مع زوج مفتاح وقيمة."},
  {"q": "إمتى نتجنب الاختصار؟", "o": ["لو بقى طويل أو معقد", "لو فيه شرط", "لو فيه تحويل", "دايماً"], "a": 0, "why": "القراءة أهم من قصر السطر."}
 ]
},
{
 "id": 15, "phase": "البيانات", "min": 13, "video": "",
 "title": "النسخ والمراجع والترتيب المتقدم",
 "blocks": [
  {"p": "في Python المتغير اسم بيشاور على كائن. النسخ السطحي بينسخ المستوى الأول بس، والعميق بينسخ كل حاجة."},
  {"h": "المشكلة"},
  {"code": "original = [[1, 2], [3, 4]]\ncopy = original.copy()\ncopy[0].append(99)\nprint(original[0])   # [1, 2, 99] — الأصل اتغير!", "file": "shallow.py"},
  {"h": "الحل"},
  {"code": "import copy\n\ndeep = copy.deepcopy(original)\ndeep[0].append(7)\nprint(original[0])   # ما اتغيرش", "file": "deep.py"},
  {"h": "الترتيب بمفتاح"},
  {"code": "lessons = [\n    {\"title\": \"الدوال\", \"minutes\": 14},\n    {\"title\": \"الشروط\", \"minutes\": 9},\n]\n\nby_time = sorted(lessons, key=lambda l: l[\"minutes\"])\nprint(by_time[0][\"title\"])   # الشروط", "file": "sort_key.py"},
  {"p": "`key` بتاخد دالة بترجع القيمة اللي نرتّب بيها. `lambda l: l[\"minutes\"]` بتقول: رتّب حسب الدقائق مش حسب القاموس نفسه."},
  {"h": "ترتيب تنازلي ومتعدد"},
  {"code": "sorted(lessons, key=lambda l: l[\"minutes\"], reverse=True)\nsorted(lessons, key=lambda l: (-l[\"minutes\"], l[\"title\"]))", "file": "sort_multi.py"},
  {"h": "المقارنة"},
  {"code": "a = [1, 2]\nb = a            # نفس المرجع\nc = a[:]         # نسخة سطحية\nd = list(a)      # نسخة سطحية كمان", "file": "refs.py"},
  {"tip": "لو بتتعامل مع بيانات متداخلة وهتعدّل جواها، استخدم `deepcopy`. لو بتقرا بس، النسخة السطحية كفاية."},
  {"warn": "`copy.copy` على قايمة فيها قوايم بتنسخ المستوى الأول بس. التعديل في القوايم الداخلية بيظهر في الأصل."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله النسخ السطحي؟", "o": ["بينسخ كل المستويات", "بينسخ المستوى الأول بس", "مش بينسخ", "بيحذف الأصل"], "a": 1, "why": "الكائنات الداخلية بتفضل مشتركة."},
  {"q": "إيه وظيفة key في sorted؟", "o": ["بتحدد القيمة اللي نرتّب بيها", "بتحدد الاتجاه", "بتحذف عناصر", "بتنسخ القايمة"], "a": 0, "why": "الدالة بترجع قيمة الترتيب لكل عنصر."},
  {"q": "إمتى نستخدم deepcopy؟", "o": ["مع بيانات متداخلة هنعدّلها", "مع النصوص", "مع الأرقام", "دايماً"], "a": 0, "why": "بتمنع التعديل من التأثير على الأصل."}
 ]
},
{
 "id": 16, "phase": "الدوال", "min": 13, "video": "",
 "title": "الدوال: تعريف واستخدام وإرجاع",
 "blocks": [
  {"p": "الدالة بتجمع كود ليها اسم، بتاخد مدخلات وبترجع نتيجة. تكرار نفس الكود في مكانين هو أول علامة على الحاجة لدالة."},
  {"h": "الشكل"},
  {"code": "def greet(name):\n    return f\"أهلاً {name}\"\n\nmessage = greet(\"بشوي\")\nprint(message)", "file": "func.py"},
  {"p": "`def` بتعرّف، والنقطتين بتبدأ جسم الدالة، و`return` بترجع القيمة. الدالة اللي مفيهاش `return` بترجع `None`."},
  {"h": "أكتر من معامل"},
  {"code": "def area(width, height):\n    return width * height\n\nprint(area(3, 4))          # 12\nprint(area(height=4, width=3))  # 12 بالاسم", "file": "params.py"},
  {"h": "return بتوقف التنفيذ"},
  {"code": "def check(age):\n    if age < 18:\n        return \"صغير\"\n    return \"بالغ\"\n\nprint(check(20))", "file": "early.py"},
  {"p": "أول `return` بتتنفذ بتخرج من الدالة. الكود بعدها ما بيشتغلش، وده بيسمح بالرجوع المبكر بدل تداخل الشروط."},
  {"h": "دالة بدون إرجاع"},
  {"code": "def show(items):\n    for item in items:\n        print(item)\n\nresult = show([1, 2])\nprint(result)   # None", "file": "no_return.py"},
  {"h": "التوثيق"},
  {"code": "def area(width, height):\n    \"\"\"بترجع مساحة المستطيل.\"\"\"\n    return width * height\n\nhelp(area)", "file": "docstring.py"},
  {"tip": "خلي الدالة تعمل حاجة واحدة، واسمها يوصفها: `calculate_total` مش `process`. الدالة الصغيرة سهلة الاختبار وإعادة الاستخدام."},
  {"warn": "`print` مش `return`. الدالة اللي بتطبع وبترجع `None` مش هتشتغل لما تحاول تجمع نتيجتها أو تستخدمها في حساب."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه دالة من غير return؟", "o": ["0", "None", "نص فاضي", "خطأ"], "a": 1, "why": "الغياب عن return معناه None."},
  {"q": "إيه اللي بيعمله return؟", "o": ["بيطبع القيمة", "بيوقف الدالة ويرجع القيمة", "بيعيد الدالة", "بيحفظ القيمة"], "a": 1, "why": "الخروج بالقيمة فوراً."},
  {"q": "إيه فايدة اسم الدالة الواضح؟", "o": ["بيسرّع التشغيل", "بيخلي الكود مفهوم من غير شرح", "بيقلل الأسطر", "بيلغي التوثيق"], "a": 1, "why": "الاسم الجيد بيغني عن التعليقات."}
 ]
},
{
 "id": 17, "phase": "الدوال", "min": 13, "video": "",
 "title": "المعاملات الافتراضية والمسمّاة",
 "blocks": [
  {"p": "المعامل الافتراضي بيخلي الدالة تشتغل لو القيمة مش متمررة. والمعامل المسمّى بيوضح الكود وقت النداء."},
  {"h": "قيمة افتراضية"},
  {"code": "def greet(name, greeting=\"أهلاً\"):\n    return f\"{greeting} {name}\"\n\nprint(greet(\"بشوي\"))\nprint(greet(\"بشوي\", \"صباح الخير\"))\nprint(greet(name=\"بشوي\", greeting=\"مرحبا\"))", "file": "default.py"},
  {"h": "الترتيب"},
  {"p": "المعاملات اللي ليها قيم افتراضية لازم تيجي بعد اللي مفيهاش. `def f(a=1, b)` خطأ في التعريف نفسه."},
  {"h": "الفخ الشهير"},
  {"code": "def add_item(item, items=[]):    # غلط\n    items.append(item)\n    return items\n\nprint(add_item(\"a\"))   # ['a']\nprint(add_item(\"b\"))   # ['a', 'b'] — نفس القايمة!", "file": "mutable_default.py"},
  {"p": "القيمة الافتراضية بتتعمل مرة واحدة وقت تعريف الدالة، مش كل نداء. الحل: خلي القيمة `None` واعمل قايمة جديدة جوه الدالة."},
  {"code": "def add_item(item, items=None):\n    if items is None:\n        items = []\n    items.append(item)\n    return items", "file": "fixed_default.py"},
  {"h": "keyword-only"},
  {"code": "def create(title, *, minutes=10):\n    return {\"title\": title, \"minutes\": minutes}\n\ncreate(\"الدوال\", minutes=14)   # لازم بالاسم", "file": "kwonly.py"},
  {"p": "النجمة `*` بتمنع تمرير المعاملات بعدها بالموقع، فبتجبر المستخدم يكتب اسم المعامل. ده بيقلل الأخطاء في الدوال اللي معاملاتها كتير."},
  {"tip": "متستخدمش قيم متعددة (قايمة أو قاموس) كقيمة افتراضية. `None` وبعدها إنشاء جوه الدالة هو النمط الآمن."},
  {"warn": "تمرير قيمة بالموقع لمعامل ليه قيمة افتراضية ممكن يخليك تمرر غلط لو ترتيب المعاملات اتغير. استخدم الأسماء في الدوال المهمة."}
 ],
 "quiz": [
  {"q": "إمتى بتتعمل القيمة الافتراضية؟", "o": ["كل نداء", "مرة واحدة وقت تعريف الدالة", "بعد أول نداء", "وقت الاستيراد بس"], "a": 1, "why": "القيمة بتتحسب مرة واحدة وتتخزن."},
  {"q": "إيه الحل الآمن لقايمة افتراضية؟", "o": ["[]", "None ثم إنشاء جوه الدالة", "()", "set()"], "a": 1, "why": "بتمنع المشاركة بين النداءات."},
  {"q": "إيه وظيفة النجمة في التعريف؟", "o": ["بتمنع تمرير المعاملات بعدها بالموقع", "بتحدد النوع", "بتخلي المعامل اختياري", "بتلغي المعامل"], "a": 0, "why": "بتخلي المعاملات keyword-only."}
 ]
},
{
 "id": 18, "phase": "الدوال", "min": 13, "video": "",
 "title": "*args و**kwargs: معاملات مرنة",
 "blocks": [
  {"p": "أحياناً مش عارف عدد المعاملات مقدماً. `*args` بتجمع القيم الزيادة في tuple، و`**kwargs` بتجمعها في قاموس."},
  {"h": "args*"},
  {"code": "def total(*prices):\n    return sum(prices)\n\nprint(total(10, 20, 30))   # 60\nprint(total())             # 0", "file": "args.py"},
  {"h": "kwargs**"},
  {"code": "def create_user(**fields):\n    return fields\n\nprint(create_user(name=\"بشوي\", age=22))\n# {'name': 'بشوي', 'age': 22}", "file": "kwargs.py"},
  {"h": "مع بعض"},
  {"code": "def log(message, *values, level=\"info\", **extra):\n    print(level, message, values, extra)\n\nlog(\"تحميل\", 1, 2, level=\"warn\", user=\"admin\")", "file": "mixed.py"},
  {"p": "الترتيب الإجباري: معاملات عادية، بعدها `*args`، بعدها معاملات مسمّاة، بعدها `**kwargs`."},
  {"h": "التفكيك عند النداء"},
  {"code": "def area(width, height):\n    return width * height\n\nsize = (3, 4)\nprint(area(*size))          # 12\n\nopts = {\"width\": 3, \"height\": 4}\nprint(area(**opts))         # 12", "file": "unpack_call.py"},
  {"p": "النجمة عند النداء بتفكك قايمة أو tuple لمعاملات، والنجمتين بتفكك قاموس لمعاملات مسمّاة. مفيدة لما البيانات جاية من مصفوفة أو إعدادات."},
  {"tip": "استخدم `*args` و`**kwargs` لما تبني دالة عامة أو تغلف دالة تانية. في الدوال العادية، معاملات مسماة أوضح."},
  {"warn": "`**kwargs` بتخفي أسماء المعاملات، فالأخطاء الكتابية بتمر من غير ما تلاحظ. لو الأسماء مهمة، عرّفها صريحة."}
 ],
 "quiz": [
  {"q": "إيه نوع *args؟", "o": ["قايمة", "tuple", "قاموس", "set"], "a": 1, "why": "بتتجمع في tuple."},
  {"q": "إيه نوع **kwargs؟", "o": ["tuple", "قاموس", "قايمة", "set"], "a": 1, "why": "بتتجمع في قاموس."},
  {"q": "إيه فايدة area(*size)؟", "o": ["بتفكك tuple لمعاملات", "بتجمع القيم", "بتنسخ", "بتحول لنص"], "a": 0, "why": "النجمة عند النداء بتفكك القيم."}
 ]
},
{
 "id": 19, "phase": "الدوال", "min": 13, "video": "",
 "title": "النطاق: المتغير ده بيشوفه مين",
 "blocks": [
  {"p": "المتغير اللي جوه دالة مش بيبان برّاها. الفهم ده بيمنع أخطاء غريبة وبيخلي الدوال مستقلة."},
  {"h": "النطاق المحلي"},
  {"code": "def compute():\n    result = 5\n    return result\n\ncompute()\n# print(result)  ← NameError", "file": "scope.py"},
  {"h": "النطاق العام"},
  {"code": "counter = 0\n\ndef increment():\n    global counter\n    counter += 1\n\nincrement()\nprint(counter)   # 1", "file": "global.py"},
  {"p": "الدالة بتقدر تقرا المتغير العام من غير إعلان، لكن عشان تعدّله لازم `global`. والاستخدام الزيادة لـ`global` بيخلي تتبع التغييرات صعب."},
  {"h": "البديل الأنضف"},
  {"code": "def increment(value):\n    return value + 1\n\ncounter = increment(counter)", "file": "pure.py"},
  {"p": "تمرير القيمة وإرجاع الناتج أوضح من التعديل العام. الدالة اللي بتعتمد على مدخلاتها بس اسمها دالة نقية، وسهلة الاختبار."},
  {"h": "التداخل"},
  {"code": "def outer():\n    total = 0\n\n    def inner():\n        nonlocal total\n        total += 1\n        return total\n\n    inner()\n    return total", "file": "nonlocal.py"},
  {"p": "`nonlocal` بتخلي الدالة الداخلية تعدّل متغير في الدالة الخارجية. نادرة الاستخدام، ومفيدة في الـdecorators والعدادات."},
  {"tip": "لو لقيت نفسك محتاج `global` كتير، غالباً الحالة مكانها في كائن أو معاملات. الحالة العامة بتخلي البرنامج صعب التتبع."},
  {"warn": "الترتيب مهم: لو استخدمت متغير قبل تعريفه جوه الدالة، Python بترمي `UnboundLocalError`، لأنها بتعتبره محلي من أول سطر."}
 ],
 "quiz": [
  {"q": "إيه اللي بيحصل لو استخدمت متغير محلي برّه الدالة؟", "o": ["بيقيمته", "NameError", "None", "صفر"], "a": 1, "why": "المتغير المحلي مش موجود برّه."},
  {"q": "إيه وظيفة global؟", "o": ["بتسمح بتعديل متغير عام جوه الدالة", "بتنشئ متغير عام", "بتحذف المتغير", "بتنسخه"], "a": 0, "why": "من غيرها التعديل بيعمل متغير محلي جديد."},
  {"q": "إيه البديل الأنضف من global؟", "o": ["تمرير القيمة وإرجاع الناتج", "nonlocal", "متغير بلا تعريف", "قايمة عامة"], "a": 0, "why": "الدالة النقية أوضح وأسهل اختباراً."}
 ]
},
{
 "id": 20, "phase": "الدوال", "min": 13, "video": "",
 "title": "lambda وmap وfilter",
 "blocks": [
  {"p": "`lambda` دالة صغيرة في سطر، من غير اسم. بتستخدم لما تحتاج دالة بسيطة مرة واحدة، زي مفتاح ترتيب أو شرط فلترة."},
  {"h": "الشكل"},
  {"code": "double = lambda n: n * 2\nprint(double(4))   # 8\n\n# نفس الدالة العادية\ndef double(n):\n    return n * 2", "file": "lambda.py"},
  {"p": "الـlambda بترجع تعبير واحد بس. مفيش `return` مكتوبة، ومفيش أكتر من سطر. لو محتاج منطق أكتر، اكتب دالة عادية."},
  {"h": "مع sorted"},
  {"code": "words = [\"بيت\", \"مدرسة\", \"كتاب\"]\nprint(sorted(words, key=lambda w: len(w)))", "file": "lambda_sort.py"},
  {"h": "map وfilter"},
  {"code": "numbers = [1, 2, 3, 4]\n\ndoubled = list(map(lambda n: n * 2, numbers))\nevens = list(filter(lambda n: n % 2 == 0, numbers))\n\nprint(doubled)   # [2, 4, 6, 8]\nprint(evens)     # [2, 4]", "file": "map_filter.py"},
  {"p": "`map` بتطبّق دالة على كل عنصر، و`filter` بتسيب العناصر اللي الشرط بيرجع فيها `True`. النتيجة لازم تتحول لقايمة لو محتاجها."},
  {"h": "الاختصار أوضح"},
  {"code": "# أوضح وأسرع في القراءة\ndoubled = [n * 2 for n in numbers]\nevens = [n for n in numbers if n % 2 == 0]", "file": "comp_better.py"},
  {"p": "الاختصار (comprehension) بيغني عن `map` و`filter` في أغلب الحالات، وأسهل في القراءة. استخدم `map` و`filter` لو الدالة موجودة أصلاً."},
  {"tip": "استخدم lambda في مفتاح الترتيب والفلترة البسيطة. لو الـlambda بقت طويلة أو متداخلة، حوّلها لدالة مسماة."},
  {"warn": "`map` و`filter` في Python 3 بيرجعوا iterators مش قوايم. لو طبعتهم مباشرة هتشوف كائن، ولازم `list()` عشان تشوف العناصر."}
 ],
 "quiz": [
  {"q": "إيه حدود lambda؟", "o": ["تعبير واحد بس", "سطرين", "مفيش حدود", "بدون معاملات"], "a": 0, "why": "الـlambda تعبير واحد بترجعه."},
  {"q": "إيه اللي بترجعه map في Python 3؟", "o": ["قايمة", "iterator", "قاموس", "None"], "a": 1, "why": "لازم تحوّله بـlist لعرض العناصر."},
  {"q": "إيه الأوضح في أغلب الحالات؟", "o": ["map وfilter", "الاختصار comprehension", "lambda دايماً", "الحلقات المتداخلة"], "a": 1, "why": "الاختصار أسهل في القراءة."}
 ]
}
]

EX = {
 11: {
  'brief': 'اعمل tuple فيها إحداثيات، فككها لمتغيرين x وy واطبعهم، واعمل دالة min_max بترجع أقل وأكبر قيمة في قايمة، وفكك الناتج.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    point = (3, 5)\n    x, y = point\n    print(x, y)\n\n    def min_max(numbers):\n        return min(numbers), max(numbers)\n\n    low, high = min_max([4, 9, 1])\n    print(low, high)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه tuple وتفكيك', 'js': "return /\\(\\s*3\\s*,\\s*5\\s*\\)/.test(code)&&/x, y = point/.test(code);"},
    {'t': 'فيه دالة بترجع قيمتين', 'js': "return /def min_max/.test(code)&&/return min\\([\\s\\S]{0,40}max\\(/.test(code);"},
    {'t': 'الناتج بيتفكك', 'js': "return /low, high =/.test(code);"},
  ]},
 12: {
  'brief': 'اعمل قايمة فيها تكرار، حوّلها لـset واطبع عدد الفريد، واستخدم عمليتين من عمليات المجموعات (اتحاد أو تقاطع) واطبع النتيجة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    emails = ["a@x.com", "b@x.com", "a@x.com"]\n    unique = set(emails)\n\n    print(len(unique))\n\n    a = {1, 2, 3}\n    b = {3, 4}\n    print(a & b)\n    print(a | b)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه تحويل لـset', 'js': "return /set\\(emails\\)/.test(code);"},
    {'t': 'بيطبع عدد الفريد', 'js': "return /len\\(unique\\)/.test(code);"},
    {'t': 'فيه عمليات مجموعات', 'js': "return /&/.test(code)&&/\\|/.test(code);"},
  ]},
 13: {
  'brief': 'اعمل قايمة من قواميس فيها id وtitle، والف عليها واطبع العناوين، واعمل قاموس فهرس by_id للبحث بالمعرّف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    lessons = [\n        {"id": 1, "title": "المتغيرات"},\n        {"id": 2, "title": "الشروط"},\n    ]\n\n    for item in lessons:\n        print(item["title"])\n\n    by_id = {item["id"]: item for item in lessons}\n    print(by_id[2]["title"])\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قايمة قواميس', 'js': "return /\\[\\s*\\{/.test(code)&&/\"id\"/.test(code);"},
    {'t': 'بيطبع العناوين في حلقة', 'js': "return /for .* in lessons:/.test(code)&&/\\[\"title\"\\]/.test(code);"},
    {'t': 'فيه قاموس فهرس', 'js': "return /by_id\\s*=\\s*\\{/.test(code);"},
  ]},
 14: {
  'brief': 'استخدم comprehension: قايمة مربعات الأرقام الزوجية من ١ لـ٦، وقاموس من قايمة عناوين بترتيبها كمفتاح، وقايمة نصوص محوّلة لأرقام بعد تجاهل الفراغات.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    squares = [n * n for n in range(1, 7) if n % 2 == 0]\n    print(squares)\n\n    titles = ["المتغيرات", "الشروط"]\n    by_index = {i: t for i, t in enumerate(titles)}\n    print(by_index)\n\n    raw = [" 10 ", " 20 ", ""]\n    numbers = [int(x) for x in raw if x.strip()]\n    print(numbers)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'قايمة بشرط', 'js': "return /\\[n \\* n for n in range\\(1, 7\\) if n % 2 == 0\\]/.test(code);"},
    {'t': 'قاموس باختصار', 'js': "return /\\{i: t for i, t in enumerate/.test(code);"},
    {'t': 'تحويل مع تجاهل الفاضي', 'js': "return /int\\(x\\) for x in raw if x\\.strip\\(\\)/.test(code);"},
  ]},
 15: {
  'brief': 'اعمل قايمة متداخلة، وانسخها بـdeepcopy وعدّل النسخة، وتأكد إن الأصل ما اتغيرش، ورتّب قايمة قواميس حسب minutes تنازلياً باستخدام key وlambda.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import copy\n\n    original = [[1, 2], [3, 4]]\n    deep = copy.deepcopy(original)\n    deep[0].append(99)\n\n    print(original[0])   # [1, 2]\n\n    lessons = [\n        {"title": "الدوال", "minutes": 14},\n        {"title": "الشروط", "minutes": 9},\n    ]\n    ordered = sorted(lessons, key=lambda l: l["minutes"], reverse=True)\n    print(ordered[0]["title"])\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه deepcopy', 'js': "return /copy\\.deepcopy\\(/.test(code);"},
    {'t': 'بيعدّل النسخة مش الأصل', 'js': "return /deep\\[0\\]\\.append/.test(code);"},
    {'t': 'ترتيب بمفتاح lambda وreverse', 'js': "return /key=lambda l: l\\[\"minutes\"\\]/.test(code)&&/reverse=True/.test(code);"},
  ]},
 16: {
  'brief': 'اكتب دالة area بترجع مساحة مستطيل، ودالة check بترجع «صغير» لو العمر أقل من ١٨ و«بالغ» غير كده باستخدام رجوع مبكر، واطبع النتيجتين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    def area(width, height):\n        return width * height\n\n    def check(age):\n        if age < 18:\n            return "صغير"\n        return "بالغ"\n\n    print(area(3, 4))\n    print(check(20))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة area بترجع', 'js': "return /def area\\(width, height\\):/.test(code)&&/return width \\* height/.test(code);"},
    {'t': 'فيه رجوع مبكر في check', 'js': "return /if age < 18:[\\s\\S]{0,40}return/.test(code);"},
    {'t': 'فيه نداء للدالتين', 'js': "return /area\\(3, 4\\)/.test(code)&&/check\\(20\\)/.test(code);"},
  ]},
 17: {
  'brief': 'اكتب دالة greet فيها greeting بقيمة افتراضية، ودالة add_item آمنة تستخدم None بدل قايمة افتراضية وتعمل قايمة جديدة جوه الدالة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    def greet(name, greeting="أهلاً"):\n        return f"{greeting} {name}"\n\n    def add_item(item, items=None):\n        if items is None:\n            items = []\n        items.append(item)\n        return items\n\n    print(greet("بشوي"))\n    print(add_item("a"))\n    print(add_item("b"))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قيمة افتراضية للنص', 'js': "return /def greet\\(name, greeting=/.test(code);"},
    {'t': 'add_item بتستخدم None', 'js': "return /items=None/.test(code)&&/if items is None:/.test(code);"},
    {'t': 'مفيش قايمة افتراضية متغيرة', 'js': "return !/items=\\[\\]/.test(code);"},
  ]},
 18: {
  'brief': 'اكتب دالة total بتاخد *prices وبترجع المجموع، ودالة create_user بتاخد **fields وبترجع القاموس، واستخدم area(*size) لتفكيك tuple.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    def total(*prices):\n        return sum(prices)\n\n    def create_user(**fields):\n        return fields\n\n    def area(width, height):\n        return width * height\n\n    print(total(10, 20, 30))\n    print(create_user(name="بشوي", age=22))\n\n    size = (3, 4)\n    print(area(*size))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه *prices', 'js': "return /def total\\(\\*prices\\)/.test(code);"},
    {'t': 'فيه **fields', 'js': "return /def create_user\\(\\*\\*fields\\)/.test(code);"},
    {'t': 'فيه تفكيك عند النداء', 'js': "return /area\\(\\*size\\)/.test(code);"},
  ]},
 19: {
  'brief': 'اكتب دالة نقية increment(value) بترجع value + 1، واستخدمها لتحديث متغير counter، واشرح في تعليق ليه ده أفضل من global.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    # دالة نقية: بتاخد قيمة وبترجع جديدة، من غير تعديل عام\n    def increment(value):\n        return value + 1\n\n    counter = 0\n    counter = increment(counter)\n    print(counter)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة نقية', 'js': "return /def increment\\(value\\):/.test(code)&&/return value \\+ 1/.test(code);"},
    {'t': 'التحديث بإرجاع القيمة', 'js': "return /counter = increment\\(counter\\)/.test(code);"},
    {'t': 'مفيش global', 'js': "return !/\\bglobal\\b/.test(code);"},
  ]},
 20: {
  'brief': 'استخدم sorted مع key=lambda لترتيب كلمات حسب الطول، واستخدم map وfilter على أرقام لتحصل على المضاعفات والزوجي، واطبع النتايج.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    words = ["بيت", "مدرسة", "كتاب"]\n    print(sorted(words, key=lambda w: len(w)))\n\n    numbers = [1, 2, 3, 4]\n    doubled = list(map(lambda n: n * 2, numbers))\n    evens = list(filter(lambda n: n % 2 == 0, numbers))\n\n    print(doubled)\n    print(evens)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'ترتيب بـlambda على الطول', 'js': "return /key=lambda w: len\\(w\\)/.test(code);"},
    {'t': 'map وfilter محوّلين لقايمة', 'js': "return /list\\(map\\(/.test(code)&&/list\\(filter\\(/.test(code);"},
    {'t': 'بيطبع النتايج', 'js': "return (code.match(/print\\(/g)||[]).length>=3;"},
  ]},
}
