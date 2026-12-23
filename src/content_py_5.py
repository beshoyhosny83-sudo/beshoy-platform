# -*- coding: utf-8 -*-
# كورس Python — الدروس 41 إلى 50

LESSONS = [
{
 "id": 41, "phase": "المتقدم", "min": 13, "video": "",
 "title": "أدوات على البيانات: zip وany وall",
 "blocks": [
  {"p": "فيه دوال مدمجة بتختصر شغل متكرر على البيانات: دمج قوايم، فحص شرط على الكل، أو على واحد بس."},
  {"h": "zip"},
  {"code": "names = [\"HTML\", \"CSS\"]\ncounts = [50, 50]\n\nfor name, count in zip(names, counts):\n    print(name, count)\n\npairs = list(zip(names, counts))\nprint(pairs)   # [('HTML', 50), ('CSS', 50)]", "file": "zip.py"},
  {"p": "`zip` بتدمج قوايم عنصر بعنصر وتوقف عند أقصر واحدة. لو الأطوال مختلفة، العناصر الزيادة بتتجاهل من غير تحذير."},
  {"h": "any وall"},
  {"code": "scores = [80, 95, 70]\n\nprint(all(s >= 60 for s in scores))   # True\nprint(any(s >= 90 for s in scores))   # True\nprint(all(s >= 90 for s in scores))   # False", "file": "any_all.py"},
  {"h": "sum وmax بمفتاح"},
  {"code": "lessons = [\n    {\"title\": \"الدوال\", \"minutes\": 14},\n    {\"title\": \"الشروط\", \"minutes\": 9},\n]\n\ntotal = sum(l[\"minutes\"] for l in lessons)\nlongest = max(lessons, key=lambda l: l[\"minutes\"])\nprint(total, longest[\"title\"])", "file": "sum_max.py"},
  {"h": "enumerate وreversed"},
  {"code": "for i, name in enumerate([\"HTML\", \"CSS\"]):\n    print(i, name)\n\nfor name in reversed([\"HTML\", \"CSS\"]):\n    print(name)", "file": "enum_rev.py"},
  {"h": "الدمج مع الاختصار"},
  {"p": "أقوى استخدام لما تجمع الأدوات دي في تعبير واحد: `any(len(l[\"title\"]) > 20 for l in lessons)` بتفحص شرط على كل العناصر بدون حلقة مكتوبة."},
  {"tip": "لو لقيت نفسك بتكتب حلقة بتجمع أو بتفحص، اسأل الأول: فيه دالة مدمجة بتعمل ده؟ `sum` و`any` و`all` و`max` بتوفر أسطر وأخطاء."},
  {"warn": "`all([])` بترجع `True` و`any([])` بترجع `False`. السلوك ده منطقي رياضياً لكنه بيسبب أخطاء لو القايمة فاضية والمتوقع حاجة تانية. افحص الفراغ لو مهم."}
 ],
 "quiz": [
  {"q": "إمتى بتوقف zip؟", "o": ["عند أقصر قايمة", "عند أطول قايمة", "بعد ١٠ عناصر", "مش بتوقف"], "a": 0, "why": "بتوقف عند نهاية أقصر قايمة."},
  {"q": "إيه نتيجة all([])؟", "o": ["True", "False", "خطأ", "None"], "a": 0, "why": "الشرط محقق على المجموعة الفاضية تلقائياً."},
  {"q": "إيه فايدة max بمفتاح؟", "o": ["بتختار العنصر الأكبر حسب قيمة محددة", "بترتب القايمة", "بتجمع القيم", "بتحذف عناصر"], "a": 0, "why": "المفتاح بيحدد أساس المقارنة."}
 ]
},
{
 "id": 42, "phase": "المتقدم", "min": 14, "video": "",
 "title": "generators: بيانات بالتدريج",
 "blocks": [
  {"p": "الدالة العادية بتحسب كل النتيجة وترجعها مرة واحدة. الـgenerator بيرجع عنصر في كل مرة، وبيوفر الذاكرة في البيانات الكبيرة."},
  {"h": "yield"},
  {"code": "def lesson_numbers(count):\n    for i in range(1, count + 1):\n        yield i\n\nfor n in lesson_numbers(3):\n    print(n)", "file": "gen.py"},
  {"p": "`yield` بترجع قيمة وتوقف الدالة مؤقتاً. لما تطلب العنصر التالي، الدالة بتكمل من نفس المكان. الحالة محفوظة من غير ما تحسب كل حاجة."},
  {"h": "الذاكرة"},
  {"code": "def read_lines(path):\n    with open(path, encoding=\"utf-8\") as f:\n        for line in f:\n            yield line.rstrip()\n\nfor line in read_lines(\"big.txt\"):\n    print(line)", "file": "read_gen.py"},
  {"p": "الدالة دي بتقرا سطر واحد في الذاكرة في كل مرة. لو الملف جيجابايت، الطريقة العادية بتحمّله كله، والـgenerator بيشتغل بذاكرة ثابتة."},
  {"h": "تعبير generator"},
  {"code": "numbers = [1, 2, 3]\ntotal = sum(n * 2 for n in numbers)   # بدون أقواس قايمة\nprint(total)", "file": "genexp.py"},
  {"h": "الاستهلاك مرة واحدة"},
  {"code": "gen = (n for n in [1, 2, 3])\nprint(list(gen))   # [1, 2, 3]\nprint(list(gen))   # [] — خلص", "file": "once.py"},
  {"p": "الـgenerator بيتقرا مرة واحدة بس. لو محتاج تمر عليه أكتر من مرة، حوّله لقايمة أو أعد إنشاءه."},
  {"tip": "استخدم generator لما البيانات كبيرة أو بتيجي بالتدريج. القايمة أوضح وأسرع في البيانات الصغيرة."},
  {"warn": "الـgenerator مش بيشتغل إلا لما حد يطلب منه عنصر. لو فيه كود جواه مطلوب يتنفذ فوراً، لازم تستدعيه بنفسك."}
 ],
 "quiz": [
  {"q": "إيه وظيفة yield؟", "o": ["بترجع قيمة وتوقف الدالة مؤقتاً", "بتطبع القيمة", "بتخزن في قايمة", "بتنهي الدالة"], "a": 0, "why": "بتحافظ على حالة الدالة بين العناصر."},
  {"q": "إيه ميزة generator في الذاكرة؟", "o": ["بيشتغل بذاكرة ثابتة مع البيانات الكبيرة", "بيخزن كل حاجة", "أسرع دايماً", "بيوفر ملفات"], "a": 0, "why": "بيولّد عنصر في كل مرة."},
  {"q": "إيه اللي يحصل لو استهلكت generator مرتين؟", "o": ["المرة التانية فاضية", "بيعيد من الأول", "خطأ", "بيتضاعف"], "a": 0, "why": "بيتقرا مرة واحدة بس."}
 ]
},
{
 "id": 43, "phase": "المتقدم", "min": 14, "video": "",
 "title": "decorators: تغليف دالة بدالة",
 "blocks": [
  {"p": "الـdecorator دالة بتاخد دالة وبترجع نسخة معدّلة منها. بتضيف سلوك (تسجيل، قياس وقت، تحقق) من غير ما تلمس كود الدالة الأصلية."},
  {"h": "الفكرة"},
  {"code": "def log_calls(func):\n    def wrapper(*args, **kwargs):\n        print(f\"بنشغّل {func.__name__}\")\n        return func(*args, **kwargs)\n    return wrapper\n\n\n@log_calls\ndef add(a, b):\n    return a + b\n\nprint(add(2, 3))", "file": "decorator.py"},
  {"p": "`@log_calls` معناها `add = log_calls(add)`. الدالة الأصلية بتتحفظ جوه `wrapper`، والمنادى بيستدعي النسخة المغلفة."},
  {"h": "قياس الوقت"},
  {"code": "import time\nfrom functools import wraps\n\n\ndef timed(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        start = time.perf_counter()\n        result = func(*args, **kwargs)\n        print(f\"{func.__name__}: {time.perf_counter() - start:.3f} ثانية\")\n        return result\n    return wrapper", "file": "timed.py"},
  {"p": "`@wraps(func)` بتحافظ على اسم الدالة ووصفها. من غيرها، الدالة المغلفة بتاخد اسم `wrapper`، وده بيلخبط التسجيل ورسائل الخطأ."},
  {"h": "decorator بمعامل"},
  {"code": "def retry(times):\n    def decorator(func):\n        @wraps(func)\n        def wrapper(*args, **kwargs):\n            for attempt in range(times):\n                try:\n                    return func(*args, **kwargs)\n                except Exception:\n                    if attempt == times - 1:\n                        raise\n        return wrapper\n    return decorator\n\n\n@retry(times=3)\ndef load():\n    return \"بيانات\"", "file": "retry.py"},
  {"h": "الاستخدام الواقعي"},
  {"list": ["تسجيل وقت تنفيذ الدوال البطيئة.", "إعادة المحاولة في طلبات الشبكة.", "التحقق من الصلاحيات قبل التنفيذ.", "التخزين المؤقت لنتائج الدوال."]},
  {"tip": "خلي الـdecorator بسيط وبيرجع نفس شكل الدالة. أي decorator بيغيّر نوع الإرجاع بيكسر الكود اللي بينادي الدالة."},
  {"warn": "لو الـdecorator مش محافظ على اسم الدالة بـ`@wraps`، الـtraceback هيوريك `wrapper` في كل مكان، والتصحيح بيبقى صعب."}
 ],
 "quiz": [
  {"q": "إيه الـdecorator؟", "o": ["دالة بتاخد دالة وبترجع نسخة معدّلة", "متغير عام", "نوع بيانات", "ملف إعدادات"], "a": 0, "why": "بتغلف الدالة وتضيف سلوك."},
  {"q": "إيه فايدة @wraps؟", "o": ["بتحافظ على اسم الدالة ووصفها", "بتسرّع التنفيذ", "بتخزن النتيجة", "بتمنع الأخطاء"], "a": 0, "why": "بتحافظ على معلومات الدالة الأصلية."},
  {"q": "إيه شكل decorator بمعامل؟", "o": ["دالة بترجع decorator", "دالة بترجع قيمة", "كلاس", "قايمة"], "a": 0, "why": "طبقة إضافية بتاخد الإعدادات."}
 ]
},
{
 "id": 44, "phase": "المتقدم", "min": 13, "video": "",
 "title": "iterators: إزاي التكرار بيشتغل من جوه",
 "blocks": [
  {"p": "أي حاجة بتشتغل مع `for` ليها بروتوكول: بترجع iterator من `__iter__`، والـiterator بيرجع عنصر من `__next__` أو يوقف التكرار."},
  {"h": "البروتوكول"},
  {"code": "numbers = [1, 2, 3]\nit = iter(numbers)\n\nprint(next(it))   # 1\nprint(next(it))   # 2\nprint(next(it))   # 3\n# next(it)  ← StopIteration", "file": "iter.py"},
  {"p": "`for` بتعمل الشغل ده لوحدها: بتجيب iterator، بتنادي `next` في كل لفة، وبتوقف لما تلاقي `StopIteration`."},
  {"h": "فئة قابلة للتكرار"},
  {"code": "class Countdown:\n    def __init__(self, start):\n        self.start = start\n\n    def __iter__(self):\n        n = self.start\n        while n > 0:\n            yield n\n            n -= 1\n\nfor n in Countdown(3):\n    print(n)", "file": "countdown.py"},
  {"h": "iterator مقابل iterable"},
  {"list": ["iterable: بتقدر تعمل عليها `for` (زي القايمة).", "iterator: ليه `__next__` وبيتحرك لقدام.", "الـiterator الواحد بيتستهلك مرة واحدة."]},
  {"h": "itertools"},
  {"code": "from itertools import islice, chain\n\nprint(list(islice(range(100), 5)))   # أول ٥\nprint(list(chain([1, 2], [3])))     # دمج", "file": "itertools.py"},
  {"tip": "لو بتكتب فئة فيها بيانات متتابعة، `__iter__` بـ`yield` أبسط من كتابة `__next__` يدوياً وإدارة الحالة بنفسك."},
  {"warn": "الفئة اللي `__iter__` بترجع `self` بتبقى iterator، ومش هتشتغل صح لو استخدمتها في حلقتين ورا بعض. الأفضل `__iter__` ترجع generator جديد كل مرة."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه next()؟", "o": ["العنصر التالي", "كل العناصر", "الطول", "الفهرس"], "a": 0, "why": "بترجع عنصر واحد أو ترمي StopIteration."},
  {"q": "إيه الفرق بين iterable وiterator؟", "o": ["الiterable بيتمشي عليه، والiterator بيتحرك لقدام", "مفيش فرق", "الiterator أسرع", "الiterable للقوايم بس"], "a": 0, "why": "الiterable بيرجع iterator."},
  {"q": "إيه فايدة yield في __iter__؟", "o": ["بتخلي التكرار أبسط من إدارة الحالة يدوياً", "بتسرّع الفئة", "بتخزن البيانات", "بتمنع التكرار"], "a": 0, "why": "Python بتدير الحالة."}
 ]
},
{
 "id": 45, "phase": "المتقدم", "min": 13, "video": "",
 "title": "context managers: with اللي بتكتبه بنفسك",
 "blocks": [
  {"p": "`with` شغالة مع أي كائن فيه `__enter__` و`__exit__`. تقدر تعمل أدواتك اللي بتفتح وتقفل تلقائياً."},
  {"h": "بالفئة"},
  {"code": "class Timer:\n    def __enter__(self):\n        import time\n        self.start = time.perf_counter()\n        return self\n\n    def __exit__(self, exc_type, exc, tb):\n        import time\n        print(f\"استغرق {time.perf_counter() - self.start:.3f} ثانية\")\n        return False\n\n\nwith Timer():\n    total = sum(range(100000))", "file": "timer.py"},
  {"p": "`__exit__` بتتنفذ دايماً، حتى لو حصل خطأ جوه الكتلة. ترجيع `False` معناها إن الخطأ يفضل ماشي، و`True` معناها إنك مسكته."},
  {"h": "بالدالة"},
  {"code": "from contextlib import contextmanager\n\n\n@contextmanager\ndef open_read(path):\n    f = open(path, encoding=\"utf-8\")\n    try:\n        yield f\n    finally:\n        f.close()\n\n\nwith open_read(\"notes.txt\") as f:\n    print(f.read())", "file": "cm.py"},
  {"p": "`@contextmanager` بتخليك تكتب manager بدالة واحدة: كل اللي قبل `yield` هو الفتح، واللي بعده هو الإغلاق، والكود اللي جوه `with` بيتنفذ وقت الـ`yield`."},
  {"h": "إمتى تستخدمه"},
  {"list": ["فتح وإغلاق اتصال أو ملف.", "قفل ومفتاح لمورد مشترك.", "تغيير إعداد مؤقت ورجوعه.", "قياس وقت تنفيذ جزء."]},
  {"tip": "استخدم `contextlib` بدل الفئة لو المنطق بسيط. الفئة أفضل لو محتاج تحفظ حالة أكتر أو تدير أخطاء بتفصيل."},
  {"warn": "الكود بعد `yield` لازم يكون في `finally` عشان يتنفذ حتى لو حصل خطأ جوه `with`. من غير كده، المورد بيفضل مفتوح."}
 ],
 "quiz": [
  {"q": "إيه اللي لازم يكون في الكائن عشان يشتغل مع with؟", "o": ["__enter__ و__exit__", "__init__ بس", "__str__", "__len__"], "a": 0, "why": "البروتوكول بيتطلب الطريقتين."},
  {"q": "إمتى بتتنفذ __exit__؟", "o": ["دايماً عند الخروج من الكتلة", "لو فيه خطأ بس", "لو نجحت بس", "قبل الدخول"], "a": 0, "why": "التنظيف مضمون في كل الحالات."},
  {"q": "إيه اللي بيحصل قبل yield في @contextmanager؟", "o": ["كود الفتح", "كود الإغلاق", "كود التنظيف", "مفيش حاجة"], "a": 0, "why": "ما قبل yield هو الدخول."}
 ]
},
{
 "id": 46, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: سكربت لتنظيم ملفات مجلد",
 "blocks": [
  {"p": "سكربت صغير بيفرز ملفات مجلد لمجلدات حسب الامتداد. مشروع كامل بيجمع المسارات والقاموس والتكرار ومعالجة الأخطاء."},
  {"h": "الهيكل"},
  {"code": "from pathlib import Path\n\nGROUPS = {\n    \"images\": {\".jpg\", \".png\", \".webp\"},\n    \"docs\": {\".pdf\", \".docx\", \".txt\"},\n    \"code\": {\".py\", \".js\", \".html\", \".css\"},\n}\n\ndef group_for(suffix):\n    for name, suffixes in GROUPS.items():\n        if suffix.lower() in suffixes:\n            return name\n    return \"other\"", "file": "organize.py"},
  {"h": "الحركة"},
  {"code": "def organize(folder):\n    base = Path(folder)\n    moved = 0\n\n    for path in base.iterdir():\n        if not path.is_file():\n            continue\n\n        target = base / group_for(path.suffix)\n        target.mkdir(exist_ok=True)\n        path.rename(target / path.name)\n        moved += 1\n\n    return moved", "file": "organize.py"},
  {"h": "التشغيل الآمن"},
  {"code": "import sys\n\ndef main():\n    if len(sys.argv) < 2:\n        print(\"الاستخدام: python organize.py <folder>\")\n        return 1\n\n    moved = organize(sys.argv[1])\n    print(f\"اتنقل {moved} ملف\")\n    return 0\n\nif __name__ == \"__main__\":\n    sys.exit(main())", "file": "organize.py"},
  {"h": "الاحتياط"},
  {"p": "قبل أي سكربت بينقل ملفات، جرّبه على مجلد تجريبي. وأضف خيار `--dry-run` بيطبع اللي هيتنقل من غير ما ينقل فعلاً."},
  {"code": "def organize(folder, dry_run=False):\n    for path in Path(folder).iterdir():\n        target = Path(folder) / group_for(path.suffix)\n        if dry_run:\n            print(path.name, \"→\", target.name)\n            continue\n        target.mkdir(exist_ok=True)\n        path.rename(target / path.name)", "file": "organize.py"},
  {"tip": "أي سكربت بيعدّل ملفات المستخدم لازم يطبع اللي بيعمله ويكون عنده وضع تجريبي. الثقة بتتبني من الشفافية."},
  {"warn": "`rename` بينقل الملف فعلاً. لو الهدف فيه ملف بنفس الاسم، الملف القديم بيتكتب فوقه. افحص الوجود قبل النقل لو البيانات مهمة."}
 ],
 "quiz": [
  {"q": "إيه فايدة dry-run؟", "o": ["بيطبع اللي هيتنقل من غير تنفيذ", "بيسرّع النقل", "بيحذف الملفات", "بينسخ"], "a": 0, "why": "بيسمح بالمراجعة قبل التغيير."},
  {"q": "إيه اللي بيحدد مجموعة الملف؟", "o": ["الامتداد", "الاسم", "الحجم", "التاريخ"], "a": 0, "why": "القاموس بيربط الامتداد بمجموعة."},
  {"q": "إيه الخطر في rename؟", "o": ["ممكن يكتب فوق ملف موجود", "بطيء", "بينسخ الملف", "بيحذف المجلد"], "a": 0, "why": "لازم فحص وجود الهدف."}
 ]
},
{
 "id": 47, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: تحليل CSV وتقرير",
 "blocks": [
  {"p": "مشروع بيقرا ملف نتائج، يحسب إحصائيات، ويطبع تقرير مرتب. ده الشكل اللي بيتكرر في أي شغل بيانات."},
  {"h": "القراءة"},
  {"code": "import csv\n\ndef load(path):\n    with open(path, encoding=\"utf-8\", newline=\"\") as f:\n        return [\n            {\"title\": row[\"title\"], \"score\": int(row[\"score\"])}\n            for row in csv.DictReader(f)\n        ]", "file": "report.py"},
  {"h": "الإحصائيات"},
  {"code": "def summarize(rows):\n    scores = [r[\"score\"] for r in rows]\n    return {\n        \"count\": len(scores),\n        \"average\": round(sum(scores) / len(scores), 1),\n        \"best\": max(rows, key=lambda r: r[\"score\"])[\"title\"],\n        \"passed\": sum(1 for s in scores if s >= 70),\n    }", "file": "report.py"},
  {"h": "التقرير"},
  {"code": "def print_report(stats):\n    print(f\"عدد الدروس: {stats['count']}\")\n    print(f\"المتوسط: {stats['average']}\")\n    print(f\"الأفضل: {stats['best']}\")\n    print(f\"نجح: {stats['passed']} من {stats['count']}\")", "file": "report.py"},
  {"h": "الحالات الطرفية"},
  {"code": "def summarize(rows):\n    if not rows:\n        return {\"count\": 0, \"average\": 0, \"best\": \"—\", \"passed\": 0}\n    ...", "file": "report.py"},
  {"p": "الملف الفاضي بيسبب `ZeroDivisionError` في المتوسط و`ValueError` في `max`. معالجة الحالة الفاضية في الأول بتمنع الانهيار."},
  {"h": "الكتابة"},
  {"code": "with open(\"report.txt\", \"w\", encoding=\"utf-8\") as f:\n    f.write(f\"المتوسط: {stats['average']}\\n\")", "file": "report.py"},
  {"tip": "افصل القراءة والحساب والعرض في تلات دوال. تقدر تختبر الحساب ببيانات ثابتة، وتغيّر شكل التقرير من غير ما تلمس المنطق."},
  {"warn": "`int(row[\"score\"])` بترمي `ValueError` لو الخلية فاضية أو فيها نص. استخدم `try/except` أو تحقق من القيمة قبل التحويل."}
 ],
 "quiz": [
  {"q": "ليه نفصل القراءة والحساب والعرض؟", "o": ["لاختبار الحساب لوحده وتغيير العرض بسهولة", "للسرعة", "لتوفير الذاكرة", "لأن Python بتطلب كده"], "a": 0, "why": "الفصل بيسهّل الاختبار والتعديل."},
  {"q": "إيه اللي بيحصل مع ملف فاضي في المتوسط؟", "o": ["ZeroDivisionError", "صفر", "None", "خطأ في القراءة"], "a": 0, "why": "القسمة على عدد صفر عناصر."},
  {"q": "إيه خطر int على خلية فاضية؟", "o": ["ValueError", "صفر", "None", "يتجاهل"], "a": 0, "why": "التحويل بيفشل على النص الفاضي."}
 ]
},
{
 "id": 48, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: جلب بيانات من API وتخزينها",
 "blocks": [
  {"p": "سكربت بيجيب بيانات من API، يخزّنها في JSON، ويقراها بعدين من غير طلب شبكة. مفيد للتقارير والبيانات اللي مش بتتغير كتير."},
  {"h": "الجلب"},
  {"code": "import requests\n\ndef fetch(url):\n    try:\n        response = requests.get(url, timeout=10)\n        response.raise_for_status()\n        return response.json()\n    except requests.RequestException as err:\n        print(\"فشل الجلب:\", err)\n        return None", "file": "fetch.py"},
  {"h": "التخزين"},
  {"code": "import json\nfrom datetime import datetime, timezone\nfrom pathlib import Path\n\ndef save(data, path=\"cache.json\"):\n    payload = {\n        \"fetched_at\": datetime.now(timezone.utc).isoformat(),\n        \"data\": data,\n    }\n    Path(path).write_text(\n        json.dumps(payload, ensure_ascii=False, indent=2),\n        encoding=\"utf-8\",\n    )", "file": "store.py"},
  {"p": "تخزين وقت الجلب مع البيانات بيسهل معرفة إذا كانت البيانات قديمة. من غيره، الملف بيبقى بلا تاريخ ومش عارف تعتمد عليه."},
  {"h": "القراءة"},
  {"code": "def load(path=\"cache.json\"):\n    p = Path(path)\n    if not p.exists():\n        return None\n    return json.loads(p.read_text(encoding=\"utf-8\"))", "file": "load.py"},
  {"h": "الاستخدام"},
  {"code": "cached = load()\ndata = cached[\"data\"] if cached else fetch(URL)\nif data and not cached:\n    save(data)", "file": "use.py"},
  {"tip": "خلي التخزين مؤقت بحت: البيانات الأصلية هي المصدر، والملف مجرد نسخة للسرعة. أي تعديل بيحصل على المصدر مش على الملف."},
  {"warn": "متخزّنش توكنات أو بيانات مستخدمين في ملف JSON محلي. الملف نص مكشوف لأي حد على الجهاز."}
 ],
 "quiz": [
  {"q": "ليه بنخزن وقت الجلب؟", "o": ["لمعرفة إذا كانت البيانات قديمة", "لتسريع القراءة", "لتقليل الحجم", "لأن JSON بيطلب"], "a": 0, "why": "التاريخ بيحدد صلاحية البيانات."},
  {"q": "إيه وظيفة raise_for_status هنا؟", "o": ["بتحوّل رد الخطأ لاستثناء", "بتعيد الطلب", "بتخزن الرد", "بتغلق الاتصال"], "a": 0, "why": "بتمنع تخزين رد خطأ كأنه بيانات."},
  {"q": "إيه اللي مينفعش يتخزن في ملف محلي؟", "o": ["التوكنات وبيانات المستخدمين", "أسماء الدروس", "الأعداد", "التواريخ"], "a": 0, "why": "الملف نص مكشوف."}
 ]
},
{
 "id": 49, "phase": "المشاريع", "min": 14, "video": "",
 "title": "مشروع: هيكل واختبارات",
 "blocks": [
  {"p": "المشروع المنظم بيتقسم ملفات: منطق، واجهة، واختبارات. ده اللي بيخلي المشروع يكبر من غير ما ينهار."},
  {"h": "الهيكل"},
  {"list": ["`project/` المجلد الأساسي.", "`project/app/` كود التطبيق.", "`project/tests/` الاختبارات.", "`requirements.txt` و`README.md`."]},
  {"h": "المنطق"},
  {"code": "# app/stats.py\ndef average(numbers):\n    if not numbers:\n        return 0\n    return sum(numbers) / len(numbers)\n\n\ndef passed(scores, minimum=70):\n    return sum(1 for s in scores if s >= minimum)", "file": "stats.py"},
  {"h": "الاختبار"},
  {"code": "import unittest\n\nfrom app.stats import average, passed\n\n\nclass TestStats(unittest.TestCase):\n    def test_average_normal(self):\n        self.assertEqual(average([10, 20]), 15)\n\n    def test_average_empty(self):\n        self.assertEqual(average([]), 0)\n\n    def test_passed_counts(self):\n        self.assertEqual(passed([90, 60, 75]), 2)", "file": "test_stats.py"},
  {"h": "التشغيل"},
  {"p": "من جذر المشروع: `python3 -m unittest discover -s tests`. الأمر بيلاقي كل الملفات اللي بتبدأ بـ`test_` ويشغّل الاختبارات."},
  {"h": "README"},
  {"p": "اكتب في `README.md`: المشروع بيعمل إيه، إزاي يتثبت ويتشغّل، وإزاي تتشغل الاختبارات. أي حد جديد (أو انت بعد شهر) هتحتاج الأسطر دي."},
  {"tip": "اكتب اختبار لكل دالة فيها منطق. الواجهة (طباعة، ملفات، شبكة) مش محتاجة تغطية كاملة، لكن المنطق لازم."},
  {"warn": "الملف اللي فيه كود التشغيل والتجربة لازم يبقى تحت `if __name__ == \"__main__\"`، وإلا الاختبارات هتشغّل كود مش مطلوب وقت الاستيراد."}
 ],
 "quiz": [
  {"q": "فين مكان الاختبارات؟", "o": ["مجلد tests", "جوه ملفات الكود", "مجلد الكاش", "ملف README"], "a": 0, "why": "الفصل بيخلي التشغيل واكتشاف الاختبارات أسهل."},
  {"q": "إيه الأمر اللي بيشغّل كل الاختبارات؟", "o": ["python3 -m unittest discover", "python3 test.py", "pip test", "python3 run"], "a": 0, "why": "discover بيلاقي كل ملفات الاختبار."},
  {"q": "ليه حارس __main__ مهم مع الاختبارات؟", "o": ["بيمنع تنفيذ كود التشغيل عند الاستيراد", "بيسرّع الاختبارات", "بيخفي الأخطاء", "بيطبع النتايج"], "a": 0, "why": "الاستيراد ما بينفذش كود التشغيل."}
 ]
},
{
 "id": 50, "phase": "المشاريع", "min": 14, "video": "",
 "title": "خطة اللي بعده: من سكربتات لتطبيقات",
 "blocks": [
  {"p": "بعد الخمسين درس، بقيت تقدر تكتب سكربتات حقيقية. الخطوة الجاية بتعتمد على اللي عايز تعمله."},
  {"h": "المسارات"},
  {"list": ["ويب: Flask أو FastAPI لبناء API ومواقع.", "بيانات: pandas للتحليل، matplotlib للرسم.", "أتمتة: سكربتات للملفات والويب والجدولة.", "ذكاء اصطناعي: مكتبات التعلّم الآلي بعد أساس رياضي قوي."]},
  {"h": "عادات بتحافظ على المستوى"},
  {"list": ["اكتب اختبار لأي منطق مهم.", "اقرا traceback كامل قبل التعديل.", "استخدم بيئة افتراضية لكل مشروع.", "ارفع شغلك على GitHub من أول يوم.", "اقرا كود مكتبات مفتوحة المصدر."]},
  {"h": "مشروع تخرّج صغير"},
  {"code": "def main():\n    # سكربت بيجيب بيانات، يحللها، ويطلع تقرير\n    data = fetch(URL)\n    if not data:\n        print(\"مفيش بيانات\")\n        return 1\n\n    stats = summarize(data)\n    print_report(stats)\n    return 0", "file": "main.py"},
  {"p": "المشروع ده بيجمع كل حاجة: شبكة، بيانات، إحصائيات، عرض، ومعالجة أخطاء. لو قدرت تعمله من غير مساعدة، انت جاهز للمرحلة اللي بعدها."},
  {"h": "إزاي تعرف إنك جاهز"},
  {"p": "لما تقدر تاخد فكرة في سطر، وتقسّمها لدوال، وتكتبها، وتختبر المنطق، وتعالج الأخطاء، وتنشرها في مكان حد تاني يستخدمه."},
  {"tip": "خلي هدفك مشروع واحد كامل بدل عشرة مبدوءين. المشروع الكامل بيعلّمك التكامل، وهو ده اللي بيبان في الشغل."},
  {"warn": "متقفش عند مشاهدة الدروس. كل درس هنا أساس، والمشاريع هي اللي بتخلي الأساس يثبت."}
 ],
 "quiz": [
  {"q": "إيه أفضل خطوة بعد أساسيات Python؟", "o": ["مشروع كامل صغير", "قراءة كل الكتب", "تعلم لغة تانية فوراً", "مشاهدة فيديوهات بس"], "a": 0, "why": "المشروع الكامل بيربط المهارات."},
  {"q": "إيه عادة مهمة للكود؟", "o": ["اختبار المنطق المهم", "تجاهل الأخطاء", "العمل من غير نسخ احتياطية", "كتابة كل حاجة في ملف واحد"], "a": 0, "why": "الاختبارات بتحمي من الرجوع للخلف."},
  {"q": "إيه علامة الجاهزية؟", "o": ["بناء تطبيق كامل بحالاته وأخطائه", "حفظ الأوامر", "إنهاء الدروس", "معرفة كل المكتبات"], "a": 0, "why": "القدرة على البناء المستقل هي المعيار."}
 ]
}
]

EX = {
 41: {
  'brief': 'استخدم zip لدمج قايمتين (اسم، عدد) وطباعة الأزواج، واستخدم all وany على قايمة نتايج، واطبع مجموع بقيم مفتاحية باستخدام sum مع generator.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    names = ["HTML", "CSS"]\n    counts = [50, 50]\n\n    for name, count in zip(names, counts):\n        print(name, count)\n\n    scores = [80, 95, 70]\n    print(all(s >= 60 for s in scores))\n    print(any(s >= 90 for s in scores))\n\n    print(sum(count for count in counts))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه zip في حلقة', 'js': "return /for name, count in zip\\(names, counts\\):/.test(code);"},
    {'t': 'فيه all وany', 'js': "return /all\\(/.test(code)&&/any\\(/.test(code);"},
    {'t': 'فيه sum على generator', 'js': "return /sum\\([a-z]+ for [a-z]+ in/.test(code);"},
  ]},
 42: {
  'brief': 'اكتب دالة generator اسمها lesson_numbers بتستخدم yield لترجع أرقام من ١ لحد العدد، والف عليها واطبع الأرقام، وبعدها اطبع مجموعها بـsum على تعبير generator.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    def lesson_numbers(count):\n        for i in range(1, count + 1):\n            yield i\n\n    for n in lesson_numbers(3):\n        print(n)\n\n    print(sum(n for n in lesson_numbers(4)))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه yield جوه الدالة', 'js': "return /def lesson_numbers\\(count\\):/.test(code)&&/yield i/.test(code);"},
    {'t': 'فيه حلقة على الناتج', 'js': "return /for n in lesson_numbers\\(3\\):/.test(code);"},
    {'t': 'فيه تعبير generator مع sum', 'js': "return /sum\\(n for n in lesson_numbers/.test(code);"},
  ]},
 43: {
  'brief': 'اكتب decorator اسمه log_calls بيغلف الدالة ويطبع اسمها قبل التنفيذ ويستخدم @wraps، وطبّقه على دالة add واطبع ناتجها.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    from functools import wraps\n\n    def log_calls(func):\n        @wraps(func)\n        def wrapper(*args, **kwargs):\n            print(f"بنشغّل {func.__name__}")\n            return func(*args, **kwargs)\n        return wrapper\n\n    @log_calls\n    def add(a, b):\n        return a + b\n\n    print(add(2, 3))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه decorator بيرجع wrapper', 'js': "return /def log_calls\\(func\\):/.test(code)&&/return wrapper/.test(code);"},
    {'t': 'فيه @wraps', 'js': "return /@wraps\\(func\\)/.test(code);"},
    {'t': 'التطبيق بـ@ والنداء', 'js': "return /@log_calls/.test(code)&&/print\\(add\\(2, 3\\)\\)/.test(code);"},
  ]},
 44: {
  'brief': 'اعمل فئة Countdown فيها __iter__ بـyield بتنزل من العدد للواحد، والف عليها واطبع، واستخدم next مع iter على قايمة مرة واحدة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    class Countdown:\n        def __init__(self, start):\n            self.start = start\n\n        def __iter__(self):\n            n = self.start\n            while n > 0:\n                yield n\n                n -= 1\n\n    for n in Countdown(3):\n        print(n)\n\n    it = iter([1, 2])\n    print(next(it))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه __iter__ بـyield', 'js': "return /def __iter__\\(self\\):/.test(code)&&/yield n/.test(code);"},
    {'t': 'فيه حلقة على الفئة', 'js': "return /for n in Countdown\\(3\\):/.test(code);"},
    {'t': 'فيه iter وnext', 'js': "return /iter\\(\\[/.test(code)&&/next\\(it\\)/.test(code);"},
  ]},
 45: {
  'brief': 'اعمل context manager بدالة باستخدام @contextmanager بيفتح ملف ويقفلها في finally، واستخدمه مع with واطبع المحتوى.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    from contextlib import contextmanager\n\n    @contextmanager\n    def open_read(path):\n        f = open(path, encoding="utf-8")\n        try:\n            yield f\n        finally:\n            f.close()\n\n    with open_read("notes.txt") as f:\n        print(f.read())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه @contextmanager', 'js': "return /@contextmanager/.test(code);"},
    {'t': 'فيه yield جوه الدالة', 'js': "return /yield f/.test(code);"},
    {'t': 'فيه finally للإغلاق', 'js': "return /finally:[\\s\\S]{0,40}f\\.close\\(\\)/.test(code);"},
  ]},
 46: {
  'brief': 'اكتب دالة group_for بترجع اسم المجموعة حسب الامتداد من قاموس GROUPS، ودالة organize بتمشي على ملفات مجلد وتعمل مجلد الهدف بـmkdir وتنقل بـrename، مع وضع dry_run.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    from pathlib import Path\n\n    GROUPS = {\n        "images": {".jpg", ".png"},\n        "code": {".py", ".js"},\n    }\n\n    def group_for(suffix):\n        for name, suffixes in GROUPS.items():\n            if suffix.lower() in suffixes:\n                return name\n        return "other"\n\n    def organize(folder, dry_run=False):\n        for path in Path(folder).iterdir():\n            if not path.is_file():\n                continue\n            target = Path(folder) / group_for(path.suffix)\n            if dry_run:\n                print(path.name, "→", target.name)\n                continue\n            target.mkdir(exist_ok=True)\n            path.rename(target / path.name)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قاموس امتدادات ودالة group_for', 'js': "return /GROUPS = \\{/.test(code)&&/def group_for\\(suffix\\):/.test(code);"},
    {'t': 'فيه mkdir وrename', 'js': "return /mkdir\\(exist_ok=True\\)/.test(code)&&/\\.rename\\(/.test(code);"},
    {'t': 'فيه وضع dry_run', 'js': "return /dry_run/.test(code);"},
  ]},
 47: {
  'brief': 'اكتب دالة summarize بتاخد قايمة صفوف فيها score وبترجع عدد ومتوسط وأفضل عنوان وعدد الناجحين، وتعالج القايمة الفاضية، وتطبع تقرير.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    def summarize(rows):\n        if not rows:\n            return {"count": 0, "average": 0, "best": "—", "passed": 0}\n\n        scores = [r["score"] for r in rows]\n        return {\n            "count": len(scores),\n            "average": round(sum(scores) / len(scores), 1),\n            "best": max(rows, key=lambda r: r["score"])["title"],\n            "passed": sum(1 for s in scores if s >= 70),\n        }\n\n    stats = summarize([{"title": "الدوال", "score": 90}, {"title": "الشروط", "score": 60}])\n    print(stats["average"], stats["passed"])\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه معالجة القايمة الفاضية', 'js': "return /if not rows:/.test(code);"},
    {'t': 'بيحسب المتوسط بـround', 'js': "return /round\\(sum\\(scores\\) \\/ len\\(scores\\), 1\\)/.test(code);"},
    {'t': 'بيستخدم max بمفتاح وsum بشرط', 'js': "return /max\\(rows, key=lambda r: r\\[\"score\"\\]\\)/.test(code)&&/sum\\(1 for s in scores if s >= 70\\)/.test(code);"},
  ]},
 48: {
  'brief': 'اكتب دالة save بتخزن قاموس فيه fetched_at وdata في ملف JSON بـensure_ascii=False، ودالة load بترجع None لو الملف مش موجود، وطبّق الكاش.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import json\n    from datetime import datetime, timezone\n    from pathlib import Path\n\n    def save(data, path="cache.json"):\n        payload = {\n            "fetched_at": datetime.now(timezone.utc).isoformat(),\n            "data": data,\n        }\n        Path(path).write_text(\n            json.dumps(payload, ensure_ascii=False, indent=2),\n            encoding="utf-8",\n        )\n\n    def load(path="cache.json"):\n        p = Path(path)\n        if not p.exists():\n            return None\n        return json.loads(p.read_text(encoding="utf-8"))\n\n    save({"course": "Python"})\n    cached = load()\n    print(cached["data"]["course"] if cached else "مفيش كاش")\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه وقت جلب بـUTC', 'js': "return /datetime\\.now\\(timezone\\.utc\\)/.test(code);"},
    {'t': 'فيه حفظ JSON بترميز', 'js': "return /ensure_ascii=False/.test(code)&&/encoding=\"utf-8\"/.test(code);"},
    {'t': 'load بترجع None لو مش موجود', 'js': "return /if not p\\.exists\\(\\):[\\s\\S]{0,40}return None/.test(code);"},
  ]},
 49: {
  'brief': 'اعمل دالة average بترجع ٠ للقايمة الفاضية ودالة passed بعدّ الناجحين، واكتب كلاس اختبار unittest فيهم اختبار للحالة العادية والفاضية وعدد الناجحين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import unittest\n\n    def average(numbers):\n        if not numbers:\n            return 0\n        return sum(numbers) / len(numbers)\n\n    def passed(scores, minimum=70):\n        return sum(1 for s in scores if s >= minimum)\n\n    class TestStats(unittest.TestCase):\n        def test_average_normal(self):\n            self.assertEqual(average([10, 20]), 15)\n\n        def test_average_empty(self):\n            self.assertEqual(average([]), 0)\n\n        def test_passed_counts(self):\n            self.assertEqual(passed([90, 60, 75]), 2)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'average بتعالج الفاضي', 'js': "return /def average\\(numbers\\):[\\s\\S]{0,60}if not numbers:/.test(code);"},
    {'t': 'فيه كلاس اختبار', 'js': "return /class TestStats\\(unittest\\.TestCase\\)/.test(code);"},
    {'t': 'فيه ٣ اختبارات على الأقل', 'js': "return (code.match(/def test_/g)||[]).length>=3;"},
  ]},
 50: {
  'brief': 'اكتب main() بيجيب بيانات، ولو مفيش بيانات يطبع رسالة ويرجع ١، وإلا يحسب إحصائيات ويطبعها ويرجع ٠، مع حارس __main__ وsys.exit.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import sys\n\n    def fetch():\n        return [{"title": "الدوال", "score": 90}]\n\n    def summarize(data):\n        scores = [d["score"] for d in data]\n        return {"count": len(scores), "average": sum(scores) / len(scores)}\n\n    def main():\n        data = fetch()\n        if not data:\n            print("مفيش بيانات")\n            return 1\n\n        stats = summarize(data)\n        print(stats)\n        return 0\n\n    if __name__ == "__main__":\n        sys.exit(main())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه main بترجع ١ لو مفيش بيانات', 'js': "return /if not data:[\\s\\S]{0,60}return 1/.test(code);"},
    {'t': 'فيه sys.exit(main()) تحت الحارس', 'js': "return /if __name__ == \"__main__\":/.test(code)&&/sys\\.exit\\(main\\(\\)\\)/.test(code);"},
    {'t': 'فيه دالة summarize', 'js': "return /def summarize\\(data\\):/.test(code);"},
  ]},
}
