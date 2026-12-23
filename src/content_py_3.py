# -*- coding: utf-8 -*-
# كورس Python — الدروس 21 إلى 30

LESSONS = [
{
 "id": 21, "phase": "النصوص والملفات", "min": 13, "video": "",
 "title": "بناء تقارير نصية مرتبة",
 "blocks": [
  {"p": "البرنامج الحقيقي بيطبع تقارير: أعمدة متساوية، أرقام مصفوفة، ونصوص مقطوعة لو طويلة. الحاجات دي بتتعمل بتنسيق f-string."},
  {"h": "محاذاة"},
  {"code": "rows = [(\"HTML\", 50), (\"CSS\", 50), (\"JavaScript\", 60)]\n\nfor name, count in rows:\n    print(f\"{name:<12}{count:>4}\")", "file": "report.py"},
  {"p": "`<12` معناها اترك ١٢ خانة ومحاذاة لليسار، و`>4` محاذاة لليمين في ٤ خانات. الأرقام بتتصف تحت بعضها فالتقرير بيبقى مقروء."},
  {"h": "أرقام"},
  {"code": "value = 0.756\nprint(f\"{value:.1%}\")     # 75.6%\nprint(f\"{1234567:,}\")     # 1,234,567\nprint(f\"{42:05d}\")        # 00042", "file": "numbers.py"},
  {"h": "تقطيع النص الطويل"},
  {"code": "title = \"مقدمة في البرمجة بلغة بايثون\"\nshort = title[:15] + \"…\" if len(title) > 15 else title\nprint(short)", "file": "trim.py"},
  {"h": "أسطر متعددة"},
  {"code": "lines = [\n    f\"الإجمالي: {total}\",\n    f\"المكتمل: {done}\",\n]\nprint(\"\\n\".join(lines))", "file": "multi.py"},
  {"p": "`join` على قايمة أسطر أنضف من الطباعة المتكررة، وسهل تحويله لملف بعدين: نفس النص بيتكتب مرة واحدة."},
  {"h": "جداول نصية"},
  {"code": "def row(cells, widths):\n    return \" | \".join(f\"{c:<{w}}\" for c, w in zip(cells, widths))\n\nprint(row([\"الدرس\", \"الدقائق\"], [12, 8]))", "file": "table.py"},
  {"tip": "ابني التقرير كقايمة أسطر وبعدين اطبعها أو اكتبها في ملف. كده نفس الكود بيخدم الشاشة والملف."},
  {"warn": "المحاذاة بتفشل مع النصوص العربية المخلوطة بأرقام في بعض الطرفيات، لأن عرض الحرف العربي مش ثابت. لو التقرير مهم، اختبره في المكان اللي هيظهر فيه."}
 ],
 "quiz": [
  {"q": "إيه معنى <12 في f-string؟", "o": ["محاذاة لليسار في ١٢ خانة", "تقصير لـ١٢ حرف", "تكرار ١٢ مرة", "تحويل لرقم"], "a": 0, "why": "علامة أصغر من بتعمل محاذاة لليسار."},
  {"q": "إيه نتيجة {0.756:.1%}؟", "o": ["0.7%", "75.6%", "756%", "0.756%"], "a": 1, "why": "النسبة المئوية بتضرب في ١٠٠ وتضيف العلامة."},
  {"q": "ليه نستخدم join بدل طباعة متكررة؟", "o": ["أسرع في العرض", "بيبني النص مرة واحدة وقابل للكتابة في ملف", "بيحذف الأسطر", "بيلغي التنسيق"], "a": 1, "why": "النص بيتبني كوحدة قابلة لإعادة الاستخدام."}
 ]
},
{
 "id": 22, "phase": "النصوص والملفات", "min": 13, "video": "",
 "title": "قراءة الملفات",
 "blocks": [
  {"p": "قراءة ملف في Python بسيطة: تفتح، تقرا، تقفل. وأفضل طريقة بتقفل الملف تلقائياً حتى لو حصل خطأ."},
  {"h": "الطريقة الصح"},
  {"code": "with open(\"notes.txt\", encoding=\"utf-8\") as f:\n    content = f.read()\n\nprint(content)", "file": "read.py"},
  {"p": "`with` بتقفل الملف بعد ما الكتلة تخلص، حتى لو حصل استثناء. من غيرها لازم `f.close()` وإلا الملف يفضل مفتوح."},
  {"h": "سطر سطر"},
  {"code": "with open(\"notes.txt\", encoding=\"utf-8\") as f:\n    for line in f:\n        print(line.rstrip())", "file": "lines.py"},
  {"p": "كل سطر بييجي وفي آخره `\\n`. استخدم `rstrip()` عشان تشيله، وإلا الطباعة هتطلع بأسطر مضاعفة."},
  {"h": "كل الأسطر في قايمة"},
  {"code": "with open(\"notes.txt\", encoding=\"utf-8\") as f:\n    lines = [line.rstrip() for line in f]\n\nprint(len(lines))", "file": "readlines.py"},
  {"h": "الترميز"},
  {"p": "حدد `encoding=\"utf-8\"` دايماً. من غيرها Python بتستخدم ترميز النظام، والنص العربي ممكن يتقري غلط على ويندوز."},
  {"h": "ملف مش موجود"},
  {"code": "try:\n    with open(\"missing.txt\", encoding=\"utf-8\") as f:\n        data = f.read()\nexcept FileNotFoundError:\n    data = \"\"", "file": "missing.py"},
  {"p": "فتح ملف مش موجود بيرمي `FileNotFoundError`. غلّفه بـ`try/except` لو الملف اختياري، أو اتحقق بـ`Path.exists()` قبل الفتح."},
  {"tip": "خلي قراءة الملف في دالة بترجع قايمة أسطر أو نص. كده تقدر تختبر المنطق بمدخلات ثابتة من غير ملفات."},
  {"warn": "`f.read()` على ملف كبير بيحمّل كله في الذاكرة. للملفات الضخمة، الف على الأسطر أو اقرا بأحجام محددة."}
 ],
 "quiz": [
  {"q": "إيه فايدة with عند فتح ملف؟", "o": ["بتقفل الملف تلقائياً", "بتسرّع القراءة", "بتشفّر الملف", "بتنسخه"], "a": 0, "why": "الإغلاق مضمون حتى مع الأخطاء."},
  {"q": "ليه بنستخدم rstrip على الأسطر؟", "o": ["لتشيل سطر جديد في الآخر", "لتشيل المسافات الداخلية", "لتحويل النص", "للترتيب"], "a": 0, "why": "كل سطر فيه \\n في آخره."},
  {"q": "إيه اللي يحصل لو الملف مش موجود؟", "o": ["بيرجع نص فاضي", "FileNotFoundError", "None", "بيتعمل ملف جديد"], "a": 1, "why": "الفتح للقراءة بيرمي استثناء."}
 ]
},
{
 "id": 23, "phase": "النصوص والملفات", "min": 13, "video": "",
 "title": "كتابة الملفات وإضافتها",
 "blocks": [
  {"p": "الكتابة ليها أوضاع: `w` بيستبدل المحتوى، و`a` بيضيف في الآخر. اختيار الوضع الغلط بيمسح بيانات المستخدم."},
  {"h": "كتابة جديدة"},
  {"code": "with open(\"out.txt\", \"w\", encoding=\"utf-8\") as f:\n    f.write(\"السطر الأول\\n\")\n    f.write(\"السطر التاني\\n\")", "file": "write.py"},
  {"p": "`\"w\"` بتمسح الملف القديم لو موجود. لو عايز تحتفظ بالمحتوى وتضيف، استخدم `\"a\"`."},
  {"h": "إضافة"},
  {"code": "with open(\"out.txt\", \"a\", encoding=\"utf-8\") as f:\n    f.write(\"سطر جديد\\n\")", "file": "append.py"},
  {"h": "كتابة قايمة أسطر"},
  {"code": "lines = [\"سطر أول\", \"سطر تاني\"]\nwith open(\"out.txt\", \"w\", encoding=\"utf-8\") as f:\n    f.writelines(line + \"\\n\" for line in lines)", "file": "writelines.py"},
  {"p": "`writelines` مش بتضيف أسطر جديدة لوحدها. لازم تضيف `\\n` بنفسك، وإلا كل الأسطر هتلزق في سطر واحد."},
  {"h": "المسار"},
  {"code": "from pathlib import Path\n\nout = Path(\"data\") / \"notes.txt\"\nout.parent.mkdir(parents=True, exist_ok=True)\nout.write_text(\"نص\", encoding=\"utf-8\")", "file": "path_write.py"},
  {"p": "`Path` بتتعامل مع المسارات بشكل آمن على كل الأنظمة. `mkdir(parents=True, exist_ok=True)` بتعمل المجلدات الناقصة من غير ما ترمي خطأ لو موجودة."},
  {"tip": "لو محتاج تكتب ملف جديد كل مرة، `\"w\"` مناسب. لو بتسجل أحداث متتابعة، `\"a\"` أدق وأأمن."},
  {"warn": "الكتابة في ملف مهم بـ`\"w\"` من غير نسخة احتياطية خطر. اكتب في ملف مؤقت وبعدين استبدل، لو البيانات مهمة."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين w وa؟", "o": ["w بتمسح وتكتب، a تضيف", "العكس", "مفيش فرق", "a للقراءة"], "a": 0, "why": "w بتبدأ من ملف فاضي، a بتحافظ على المحتوى."},
  {"q": "إيه اللي لازم تضيفه مع writelines؟", "o": ["سطر جديد في آخر كل سطر", "فاصلة", "مسافة", "لا شيء"], "a": 0, "why": "writelines مش بتضيف \\n لوحدها."},
  {"q": "إيه فايدة mkdir(parents=True, exist_ok=True)؟", "o": ["بتعمل المجلدات الناقصة بدون خطأ لو موجودة", "بتحذف المجلد", "بتنسخ الملفات", "بتقرا الملف"], "a": 0, "why": "بتمنع FileExistsError وتعمل الأب الناقص."}
 ]
},
{
 "id": 24, "phase": "النصوص والملفات", "min": 14, "video": "",
 "title": "CSV وJSON: صيغ البيانات الشائعة",
 "blocks": [
  {"p": "CSV للجداول، وJSON للبيانات المتداخلة. Python فيها وحدات جاهزة للاتنين، فمش محتاج تكتب تحليل نصوص بنفسك."},
  {"h": "قراءة CSV"},
  {"code": "import csv\n\nwith open(\"lessons.csv\", encoding=\"utf-8\", newline=\"\") as f:\n    reader = csv.DictReader(f)\n    for row in reader:\n        print(row[\"title\"], row[\"minutes\"])", "file": "read_csv.py"},
  {"p": "`DictReader` بتخلي كل صف قاموس بمفاتيح من أسماء الأعمدة. `newline=\"\"` بتمنع مشاكل الأسطر على ويندوز."},
  {"h": "كتابة CSV"},
  {"code": "import csv\n\nrows = [{\"title\": \"المتغيرات\", \"minutes\": 12}]\n\nwith open(\"out.csv\", \"w\", encoding=\"utf-8\", newline=\"\") as f:\n    writer = csv.DictWriter(f, fieldnames=[\"title\", \"minutes\"])\n    writer.writeheader()\n    writer.writerows(rows)", "file": "write_csv.py"},
  {"h": "JSON"},
  {"code": "import json\n\ndata = {\"course\": \"Python\", \"lessons\": 50}\n\nwith open(\"data.json\", \"w\", encoding=\"utf-8\") as f:\n    json.dump(data, f, ensure_ascii=False, indent=2)\n\nwith open(\"data.json\", encoding=\"utf-8\") as f:\n    loaded = json.load(f)", "file": "json_file.py"},
  {"p": "`ensure_ascii=False` بيخلي العربي يتكتب زي ما هو بدل رموز `\\u`. و`indent=2` بيخلي الملف مقروء للإنسان."},
  {"h": "نص JSON"},
  {"code": "import json\n\ntext = json.dumps({\"a\": 1}, ensure_ascii=False)\nobj = json.loads(text)\nprint(obj[\"a\"])", "file": "json_str.py"},
  {"p": "`dumps` بيحوّل كائن لنص، و`loads` بتحوّل نص لكائن. الفرق عن `dump` و`load` إن دول بيتعاملوا مع ملفات."},
  {"tip": "JSON للبيانات المتداخلة والحقول المسمّاة، CSV للجداول اللي هتفتح في Excel. اختار حسب طريقة الاستخدام مش حسب الحجم."},
  {"warn": "`json.load` على ملف تالف بيرمي `JSONDecodeError`. غلّفه لو الملف جاي من مصدر خارجي، وتحقق من الحقول المطلوبة بعد التحميل."}
 ],
 "quiz": [
  {"q": "إيه فايدة DictReader؟", "o": ["بيقرا كل صف كقاموس بأسماء الأعمدة", "بيكتب CSV", "بيحوّل لـJSON", "بيحذف الأعمدة"], "a": 0, "why": "بيخلي الوصول للقيم بالاسم."},
  {"q": "إيه الفرق بين dump وdumps؟", "o": ["dump لملف وdumps لنص", "العكس", "مفيش فرق", "dumps للقراءة"], "a": 0, "why": "الحرف s معناه string."},
  {"q": "إيه فايدة ensure_ascii=False؟", "o": ["بيكتب العربي زي ما هو", "بيسرّع الملف", "بيصغّر الحجم", "بيشفّر الملف"], "a": 0, "why": "بيمنع تحويل الحروف لرموز escape."}
 ]
},
{
 "id": 25, "phase": "النصوص والملفات", "min": 13, "video": "",
 "title": "المسارات مع pathlib",
 "blocks": [
  {"p": "التعامل مع المسارات بجمع النصوص بيكسر على ويندوز. `pathlib` بتتعامل مع المسار ككائن، وبتشتغل على كل الأنظمة."},
  {"h": "الأساسيات"},
  {"code": "from pathlib import Path\n\nbase = Path(\"data\")\nfile = base / \"notes.txt\"\nprint(file.name)      # notes.txt\nprint(file.stem)      # notes\nprint(file.suffix)    # .txt\nprint(file.parent)    # data", "file": "paths.py"},
  {"h": "الفحص والإنشاء"},
  {"code": "p = Path(\"data/notes.txt\")\n\nif p.exists():\n    print(p.read_text(encoding=\"utf-8\"))\n\np.parent.mkdir(parents=True, exist_ok=True)", "file": "exists.py"},
  {"h": "المرور على مجلد"},
  {"code": "from pathlib import Path\n\nfor path in Path(\"data\").glob(\"*.txt\"):\n    print(path.name)", "file": "glob.py"},
  {"p": "`glob(\"*.txt\")` بترجع كل الملفات النصية في المجلد. و`rglob` بتدور في المجلدات الفرعية كمان."},
  {"h": "قراءة وكتابة سريعة"},
  {"code": "text = Path(\"notes.txt\").read_text(encoding=\"utf-8\")\nPath(\"out.txt\").write_text(\"نص\", encoding=\"utf-8\")", "file": "quick.py"},
  {"p": "`read_text` و`write_text` بيفتحوا ويقفلوا لوحدهم. مناسبن للملفات الصغيرة، وللملفات الكبيرة استخدم `open` وحلقة."},
  {"tip": "استخدم `Path` بدل `os.path` في الكود الجديد. أوضح، وبيشتغل على ويندوز ولينكس من غير تعديل."},
  {"warn": "`Path(\"data\") / \"/abs/path\"` بيرجع المسار المطلق وبيلغي الأول. خد بالك لو بتجمع مسارات جاية من إعدادات المستخدم."}
 ],
 "quiz": [
  {"q": "إيه فايدة pathlib؟", "o": ["بتتعامل مع المسارات بشكل آمن على كل الأنظمة", "بتقرا الملفات أسرع", "بتشفّر الملفات", "بتضغطها"], "a": 0, "why": "بتمنع مشاكل الفواصل بين الأنظمة."},
  {"q": "إيه .suffix؟", "o": ["امتداد الملف", "اسم المجلد", "حجم الملف", "مسار الأب"], "a": 0, "why": "بيرجع الامتداد زي .txt."},
  {"q": "إيه فايدة rglob؟", "o": ["بتدور في المجلدات الفرعية", "بتقرا الملف", "بتكتب الملف", "بتحذف الملف"], "a": 0, "why": "بحث متكرر في الشجرة."}
 ]
},
{
 "id": 26, "phase": "الأخطاء والاختبارات", "min": 13, "video": "",
 "title": "try/except: التعامل مع الأخطاء",
 "blocks": [
  {"p": "الخطأ المتوقع جزء من البرنامج، مش كارثة. الملف ممكن يكون ناقص، والإدخال ممكن يكون غلط. `try/except` بتخليك تتعامل مع الحالة بدل ما البرنامج يقع."},
  {"h": "الشكل"},
  {"code": "try:\n    number = int(input(\"اكتب رقم: \"))\n    print(10 / number)\nexcept ValueError:\n    print(\"ده مش رقم\")\nexcept ZeroDivisionError:\n    print(\"مش ممكن نقسم على صفر\")", "file": "try.py"},
  {"p": "كل `except` بتمسك نوع خطأ محدد. مسك أنواع مختلفة بيدي رسائل مختلفة للمستخدم، وده أهم من رسالة عامة."},
  {"h": "أخطاء متعددة"},
  {"code": "try:\n    value = int(text)\nexcept (ValueError, TypeError):\n    value = 0", "file": "multi_except.py"},
  {"h": "رسالة الخطأ"},
  {"code": "try:\n    open(\"missing.txt\")\nexcept FileNotFoundError as err:\n    print(\"المشكلة:\", err)", "file": "err_msg.py"},
  {"h": "أخطر غلطة"},
  {"code": "try:\n    do_something()\nexcept Exception:\n    pass    # بيمسك كل حاجة وبيسكت", "file": "bad.py"},
  {"p": "`except Exception: pass` بيخفي كل الأخطاء، حتى الأخطاء البرمجية الحقيقية. الكود بيفضل شغال بشكل غلط وانت مش عارف. امسك النوع اللي تتوقعه بس."},
  {"h": "ترتيب المسك"},
  {"p": "امسك النوع الأخص الأول. `except Exception` في الآخر لو محتاج شبكة أمان، ومش قبل الأنواع المحددة."},
  {"tip": "اسأل: إيه أسوأ حاجة ممكن تحصل لو الكود ده فشل؟ لو الجواب «البرنامج يقع»، امسك الخطأ. لو «حاجة غلط بتحصل بهدوء»، متكتمهوش."},
  {"warn": "الـ`try` الواسع بيغطي كود كتير، فمش هتعرف أي سطر سبب الخطأ. خلي كتلة الـtry صغيرة على العملية اللي ممكن تفشل بس."}
 ],
 "quiz": [
  {"q": "إيه اللي بتمسكه except ValueError؟", "o": ["خطأ تحويل القيمة", "خطأ ملف", "خطأ قسمة", "كل الأخطاء"], "a": 0, "why": "بيحصل عند تحويل نص غير صالح لرقم."},
  {"q": "ليه except Exception: pass خطر؟", "o": ["بيخفي الأخطاء الحقيقية", "بطيء", "بيوقف البرنامج", "بيحذف البيانات"], "a": 0, "why": "الكود بيكمل بسلوك غلط بدون أي إشارة."},
  {"q": "إزاي تمسك أكتر من نوع؟", "o": ["except (A, B):", "except A and B:", "except A, B:", "except A + B:"], "a": 0, "why": "tuple من الأنواع."}
 ]
},
{
 "id": 27, "phase": "الأخطاء والاختبارات", "min": 13, "video": "",
 "title": "أخطاء مخصصة وraise",
 "blocks": [
  {"p": "لما الكود بيكتشف مدخل غير صالح، بيرمي خطأ بنفسه بدل ما يكمل ببيانات غلط. الخطأ المخصص بيوضح نوع المشكلة."},
  {"h": "الرفع"},
  {"code": "def set_age(age):\n    if age < 0:\n        raise ValueError(\"العمر مش ممكن يكون سالب\")\n    return age", "file": "raise.py"},
  {"h": "خطأ مخصص"},
  {"code": "class LessonNotFound(Exception):\n    \"\"\"الدرس المطلوب مش موجود.\"\"\"\n\n\ndef get_lesson(lessons, lesson_id):\n    for lesson in lessons:\n        if lesson[\"id\"] == lesson_id:\n            return lesson\n    raise LessonNotFound(f\"مفيش درس برقم {lesson_id}\")", "file": "custom.py"},
  {"p": "الخطأ المخصص بيمرر رسالة للمستخدم، وبيسمح للمكان اللي بينادي إنه يمسك نوعه بالتحديد من غير ما يمسك أخطاء تانية."},
  {"h": "المسك"},
  {"code": "try:\n    lesson = get_lesson(lessons, 99)\nexcept LessonNotFound as err:\n    print(\"مش موجودة:\", err)", "file": "catch_custom.py"},
  {"h": "إعادة الرفع"},
  {"code": "try:\n    risky()\nexcept ValueError:\n    log_error()\n    raise      # بيعيد نفس الخطأ بعد التسجيل", "file": "reraise.py"},
  {"p": "`raise` لوحدها بتعيد نفس الخطأ. مفيدة لما تحتاج تسجل الخطأ وتسيبه يطلع لحد أعلى يتعامل معاه."},
  {"h": "متى ترمي"},
  {"list": ["المدخل مخالف لقاعدة واضحة.", "الحالة مستحيلة ومينفعش نكمل.", "المكان اللي بينادي لازم يقرر، مش الدالة."]},
  {"tip": "خلي رسالة الخطأ تقول إيه المشكلة وإيه المتوقع: «العمر لازم يكون بين ٠ و١٢٠» أوضح من «مدخل غير صالح»."},
  {"warn": "مترميش `Exception` العامة. النوع المحدد بيسمح بالتعامل الصح، والنوع العام بيجبر اللي بينادي يمسك كل حاجة."}
 ],
 "quiz": [
  {"q": "إيه وظيفة raise؟", "o": ["بترمي خطأ وتوقف التنفيذ", "بتطبع رسالة", "بتعيد الدالة", "بتسجل الخطأ"], "a": 0, "why": "بترفع استثناء للتعامل معاه."},
  {"q": "إيه فايدة خطأ مخصص؟", "o": ["بيسمح بمسك نوع محدد ورسالة واضحة", "أسرع", "بيخفي الخطأ", "بيلغي التحقق"], "a": 0, "why": "تمييز واضح لنوع المشكلة."},
  {"q": "إيه اللي بتعمله raise لوحدها؟", "o": ["بتعيد الخطأ الحالي", "بترمي Exception جديد", "بتوقف البرنامج", "بتتجاهل الخطأ"], "a": 0, "why": "إعادة رفع بعد المعالجة."}
 ]
},
{
 "id": 28, "phase": "الأخطاء والاختبارات", "min": 12, "video": "",
 "title": "finally وelse وإدارة الموارد",
 "blocks": [
  {"p": "`try` ليها أجزاء إضافية: `else` لما ينجح من غير خطأ، و`finally` اللي بيتنفذ دايماً. مهمين في إغلاق الموارد."},
  {"h": "الشكل الكامل"},
  {"code": "try:\n    data = load()\nexcept OSError as err:\n    print(\"فشل التحميل:\", err)\nelse:\n    print(\"تم التحميل:\", len(data))\nfinally:\n    print(\"انتهى التنفيذ\")", "file": "full_try.py"},
  {"p": "`else` بيتنفذ بس لو مفيش استثناء، و`finally` بيتنفذ في كل الحالات، حتى لو فيه `return` أو خطأ غير ممسوك."},
  {"h": "ليه finally"},
  {"code": "lock = acquire()\ntry:\n    work()\nfinally:\n    release(lock)", "file": "resource.py"},
  {"p": "لو الكود في النص رمى خطأ، التنظيف لازم يحصل برضه. `finally` بتضمن ده. وفي الملفات `with` بتعمل نفس الشغلة بشكل أقصر."},
  {"h": "with بدل finally"},
  {"code": "with open(\"data.txt\", encoding=\"utf-8\") as f:\n    content = f.read()\n# الملف اتقفل هنا مهما حصل", "file": "with.py"},
  {"p": "`with` هو النمط المفضل للموارد اللي ليها فتح وقفل. اكتب `finally` بس لما المورد مش بيدعم `with`."},
  {"h": "return جوه try"},
  {"code": "def run():\n    try:\n        return \"تم\"\n    finally:\n        print(\"التنظيف بيحصل قبل الرجوع\")", "file": "return_finally.py"},
  {"tip": "لو بتفتح ملف أو اتصال أو مؤقت، اسأل: مين اللي بيقفله لو حصل خطأ؟ الإجابة لازم تكون `with` أو `finally`."},
  {"warn": "`finally` اللي بيرمي خطأ بيلغي الخطأ الأصلي ويضيّع السبب الحقيقي. خلي التنظيف بسيط ومايفشلش."}
 ],
 "quiz": [
  {"q": "إمتى بيتنفذ else بعد try؟", "o": ["لما مفيش استثناء", "دايماً", "لما فيه خطأ", "لما فيه return"], "a": 0, "why": "بيتنفذ في حالة النجاح بس."},
  {"q": "إمتى بيتنفذ finally؟", "o": ["في كل الحالات", "لما فيه خطأ بس", "لما ينجح بس", "لو فيه return"], "a": 0, "why": "التنظيف لازم يحصل دايماً."},
  {"q": "إيه البديل الأقصر لـfinally مع الملفات؟", "o": ["with", "try/except", "assert", "del"], "a": 0, "why": "with بتقفل المورد تلقائياً."}
 ]
},
{
 "id": 29, "phase": "الأخطاء والاختبارات", "min": 14, "video": "",
 "title": "اختبار الدوال بـunittest",
 "blocks": [
  {"p": "الاختبار بيحمي الكود من الرجوع للخلف. Python فيها `unittest` جاهزة، فمش محتاج تثبيت أي حاجة عشان تبدأ."},
  {"h": "أول اختبار"},
  {"code": "import unittest\n\nfrom calculator import add\n\n\nclass TestAdd(unittest.TestCase):\n    def test_two_numbers(self):\n        self.assertEqual(add(2, 3), 5)\n\n    def test_negative(self):\n        self.assertEqual(add(-1, 1), 0)\n\n\nif __name__ == \"__main__\":\n    unittest.main()", "file": "test_calc.py"},
  {"h": "التشغيل"},
  {"p": "شغّل الملف بـ`python3 test_calc.py`، أو كل الاختبارات في المشروع بـ`python3 -m unittest discover`."},
  {"h": "أدوات التحقق"},
  {"code": "self.assertEqual(a, b)\nself.assertTrue(cond)\nself.assertIn(item, items)\nself.assertRaises(ValueError, int, \"نص\")", "file": "asserts.py"},
  {"h": "اختبار الأخطاء"},
  {"code": "class TestAge(unittest.TestCase):\n    def test_negative_raises(self):\n        with self.assertRaises(ValueError):\n            set_age(-1)", "file": "test_raise.py"},
  {"h": "قاعدة الاختبار الجيد"},
  {"list": ["اختبار واحد لكل سلوك.", "اسم الاختبار يوصف الحالة: `test_empty_list_returns_zero`.", "اختبار مستقل: مش بيعتمد على اختبار تاني.", "بيغطي الحالة العادية والحالة الطرفية."]},
  {"h": "الحالات الطرفية"},
  {"p": "القايمة الفاضية، الصفر، النص الفاضي، القيمة السالبة، والمدخل الكبير. الأخطاء الحقيقية بتتخبى في الحالات دي مش في الحالة العادية."},
  {"tip": "اكتب الاختبار الأول للحالة اللي خايف منها. لو الاختبار عدّى من أول مرة، اتأكد إنه فعلاً بيفحص حاجة."},
  {"warn": "الاختبار اللي بيعتمد على وقت أو ملفات أو شبكة بيبقى غير ثابت. اعزل المنطق في دوال نقية واختبرها، واختبر التأثيرات بشكل منفصل."}
 ],
 "quiz": [
  {"q": "إيه اللي بيستخدمه unittest للتحقق؟", "o": ["assertEqual وأخواتها", "print", "try/except", "raise"], "a": 0, "why": "دوال التحقق بتبلّغ عن الفشل بوضوح."},
  {"q": "إزاي تختبر إن دالة بترمي خطأ؟", "o": ["assertRaises", "assertEqual", "assertIn", "assertTrue"], "a": 0, "why": "assertRaises بتتأكد من نوع الخطأ."},
  {"q": "إيه الحالات المهمة في الاختبار؟", "o": ["العادية والطرفية", "العادية بس", "الطرفية بس", "الحجم الكبير بس"], "a": 0, "why": "الأخطاء بتظهر في الحالات الطرفية."}
 ]
},
{
 "id": 30, "phase": "الأخطاء والاختبارات", "min": 13, "video": "",
 "title": "التصحيح: قراءة الخطأ وطباعة الحالة",
 "blocks": [
  {"p": "التصحيح مهارة قراءة. رسالة الخطأ بتقول النوع والسطر، والباقي عليك تفهم إيه اللي حصل."},
  {"h": "قراءة traceback"},
  {"code": "# Traceback (most recent call last):\n#   File \"app.py\", line 7, in <module>\n#     print(load(5))\n#   File \"app.py\", line 3, in load\n#     return 10 / n\n# ZeroDivisionError: division by zero", "file": "traceback.py"},
  {"p": "اقرا من الآخر: آخر سطر بيقول نوع الخطأ، والسطر اللي قبله بيقول مكانه في كودك. الأسطر اللي فوق هي الطريق اللي وصل بيك للمكان ده."},
  {"h": "طباعة الحالة"},
  {"code": "def load(n):\n    print(\"n =\", n, \"النوع:\", type(n))\n    return 10 / n", "file": "debug_print.py"},
  {"h": "assert"},
  {"code": "def average(numbers):\n    assert numbers, \"القايمة فاضية\"\n    return sum(numbers) / len(numbers)", "file": "assert.py"},
  {"p": "`assert` بتوقف التنفيذ لو الشرط غلط. مناسبة للتحقق من افتراضات الكود في التطوير، مش للتحقق من مدخلات المستخدم."},
  {"h": "logging"},
  {"code": "import logging\n\nlogging.basicConfig(level=logging.INFO)\nlogging.info(\"بدأ التحميل\")\nlogging.warning(\"الملف ناقص، هنستخدم الافتراضي\")", "file": "logging.py"},
  {"p": "`print` للتجربة السريعة، و`logging` للكود الحقيقي: مستويات، وقت، وملف لو محتاج. وتسيب إعداداته في مكان واحد."},
  {"h": "خطوات التصحيح"},
  {"list": ["اقرا الخطأ كامل قبل ما تعدّل.", "اتأكد من نوع القيمة في المكان ده.", "قلل الكود لأصغر حالة بتعيد المشكلة.", "صلّح السبب مش الأعراض.", "اكتب اختبار يمنع رجوعها."]},
  {"tip": "لو الخطأ مش واضح، اطبع المدخلات قبل السطر اللي بيرمي. أغلب الأخطاء بتبان في شكل القيمة اللي وصلت."},
  {"warn": "متسيبش `print` للتجربة في الكود النهائي. لو محتاج تسجيل، استخدم `logging` بمستوى مناسب."}
 ],
 "quiz": [
  {"q": "فين نوع الخطأ في traceback؟", "o": ["في آخر سطر", "في أول سطر", "في المنتصف", "مش بيظهر"], "a": 0, "why": "آخر سطر بيحمل النوع والرسالة."},
  {"q": "إيه وظيفة assert؟", "o": ["بتوقف التنفيذ لو الشرط غلط", "بتطبع رسالة", "بتمسك الخطأ", "بتعيد الدالة"], "a": 0, "why": "تحقق من افتراضات الكود."},
  {"q": "ليه logging أفضل من print في الإنتاج؟", "o": ["مستويات ووقت وإعداد في مكان واحد", "أسرع", "بيطبع ألوان", "بيحفظ في الملف تلقائياً"], "a": 0, "why": "تسجيل منظم قابل للتحكم."}
 ]
}
]

EX = {
 21: {
  'brief': 'اطبع تقرير من قايمة أزواج (اسم، عدد) بمحاذاة: الاسم لليسار في ١٢ خانة والعدد لليمين في ٤، واطبع نسبة مئوية بخانة عشرية واحدة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    rows = [("HTML", 50), ("CSS", 50), ("JavaScript", 60)]\n\n    for name, count in rows:\n        print(f"{name:<12}{count:>4}")\n\n    value = 0.756\n    print(f"{value:.1%}")\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه محاذاة لليسار ١٢', 'js': "return /:<12\\}/.test(code);"},
    {'t': 'فيه محاذاة لليمين ٤', 'js': "return /:>4\\}/.test(code);"},
    {'t': 'فيه نسبة مئوية', 'js': "return /:\\.1%/.test(code);"},
  ]},
 22: {
  'brief': 'اقرا ملف نصي بـwith وencoding، والف على أسطره واطبع كل سطر بدون السطر الجديد، واستخدم try/except لملف مش موجود.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    try:\n        with open("notes.txt", encoding="utf-8") as f:\n            for line in f:\n                print(line.rstrip())\n    except FileNotFoundError:\n        print("الملف مش موجود")\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه with open بترميز', 'js': "return /with open\\([^)]*encoding=\"utf-8\"\\)/.test(code);"},
    {'t': 'فيه حلقة على الأسطر وrstrip', 'js': "return /for line in f:/.test(code)&&/rstrip\\(\\)/.test(code);"},
    {'t': 'فيه معالجة ملف مش موجود', 'js': "return /except FileNotFoundError/.test(code);"},
  ]},
 23: {
  'brief': 'اكتب سكربت بيكتب قايمة أسطر في ملف بترميز utf-8 باستخدام with، وبعدها يضيف سطر جديد بوضع الإضافة، ويقرا الملف ويطبعه.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    lines = ["سطر أول", "سطر تاني"]\n\n    with open("out.txt", "w", encoding="utf-8") as f:\n        for line in lines:\n            f.write(line + "\\n")\n\n    with open("out.txt", "a", encoding="utf-8") as f:\n        f.write("سطر جديد\\n")\n\n    with open("out.txt", encoding="utf-8") as f:\n        print(f.read())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه كتابة بوضع w', 'js': "return /open\\([^)]*\"w\"[^)]*encoding=\"utf-8\"\\)/.test(code);"},
    {'t': 'فيه إضافة بوضع a', 'js': "return /open\\([^)]*\"a\"[^)]*encoding=\"utf-8\"\\)/.test(code);"},
    {'t': 'بيضيف سطر جديد لكل سطر', 'js': "return /f\\.write\\(line \\+ \"\\\\n\"\\)/.test(code);"},
  ]},
 24: {
  'brief': 'اكتب بيانات قاموس لملف JSON بـensure_ascii=False وindent، واقراها تاني بـjson.load، واطبع قيمة من القاموس.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import json\n\n    data = {"course": "Python", "lessons": 50}\n\n    with open("data.json", "w", encoding="utf-8") as f:\n        json.dump(data, f, ensure_ascii=False, indent=2)\n\n    with open("data.json", encoding="utf-8") as f:\n        loaded = json.load(f)\n\n    print(loaded["lessons"])\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه json.dump بإعدادات الترميز', 'js': "return /json\\.dump\\([^)]*ensure_ascii=False/.test(code);"},
    {'t': 'فيه json.load', 'js': "return /json\\.load\\(f\\)/.test(code);"},
    {'t': 'بيطبع قيمة من القاموس', 'js': "return /loaded\\[\"lessons\"\\]/.test(code);"},
  ]},
 25: {
  'brief': 'استخدم pathlib: اعمل Path لمجلد وملف، اطبع name وsuffix، اعمل المجلدات بـmkdir(parents=True, exist_ok=True)، والف على ملفات .txt بـglob.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    from pathlib import Path\n\n    file = Path("data") / "notes.txt"\n    print(file.name)\n    print(file.suffix)\n\n    file.parent.mkdir(parents=True, exist_ok=True)\n\n    for path in Path("data").glob("*.txt"):\n        print(path.name)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه Path وجمع بسلاش', 'js': "return /Path\\(\"data\"\\) \\/ \"notes\\.txt\"/.test(code);"},
    {'t': 'بيطبع name وsuffix', 'js': "return /\\.name\\)/.test(code)&&/\\.suffix\\)/.test(code);"},
    {'t': 'فيه mkdir وglob', 'js': "return /mkdir\\(parents=True, exist_ok=True\\)/.test(code)&&/glob\\(\"\\*\\.txt\"\\)/.test(code);"},
  ]},
 26: {
  'brief': 'اكتب try/except بيمسك ValueError وZeroDivisionError في مسك منفصل، ويطبع رسالة لكل حالة، ويستخدم else للطباعة عند النجاح.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    text = "10"\n\n    try:\n        number = int(text)\n        result = 10 / number\n    except ValueError:\n        print("ده مش رقم")\n    except ZeroDivisionError:\n        print("مش ممكن نقسم على صفر")\n    else:\n        print(result)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مسك ValueError', 'js': "return /except ValueError:/.test(code);"},
    {'t': 'فيه مسك ZeroDivisionError', 'js': "return /except ZeroDivisionError:/.test(code);"},
    {'t': 'فيه else للنجاح', 'js': "return /else:\\s*\\n\\s*print/.test(code);"},
  ]},
 27: {
  'brief': 'اعمل خطأ مخصص LessonNotFound، ودالة get_lesson بترمي الخطأ ده لو الدرس مش موجود، واستخدم try/except لمسكه وطباعة الرسالة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    class LessonNotFound(Exception):\n        """الدرس المطلوب مش موجود."""\n\n    def get_lesson(lessons, lesson_id):\n        for lesson in lessons:\n            if lesson["id"] == lesson_id:\n                return lesson\n        raise LessonNotFound(f"مفيش درس برقم {lesson_id}")\n\n    try:\n        get_lesson([{"id": 1}], 99)\n    except LessonNotFound as err:\n        print(err)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه كلاس خطأ مخصص', 'js': "return /class LessonNotFound\\(Exception\\)/.test(code);"},
    {'t': 'الدالة بترمي الخطأ', 'js': "return /raise LessonNotFound\\(/.test(code);"},
    {'t': 'فيه مسك للخطأ', 'js': "return /except LessonNotFound as err:/.test(code);"},
  ]},
 28: {
  'brief': 'اكتب try/except/else/finally كامل: يحاول تحميل بيانات، يمسك OSError، يطبع في else عند النجاح، ويطبع تنظيف في finally.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    def load():\n        return [1, 2, 3]\n\n    try:\n        data = load()\n    except OSError as err:\n        print("فشل التحميل:", err)\n    else:\n        print("تم التحميل:", len(data))\n    finally:\n        print("انتهى التنفيذ")\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه except OSError', 'js': "return /except OSError/.test(code);"},
    {'t': 'فيه else بعد try', 'js': "return /else:/.test(code);"},
    {'t': 'فيه finally', 'js': "return /finally:/.test(code);"},
  ]},
 29: {
  'brief': 'اكتب اختبار unittest لدالة add: اختبار للجمع العادي واختبار للأرقام السالبة باستخدام assertEqual، وشغّل unittest.main.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import unittest\n\n    def add(a, b):\n        return a + b\n\n    class TestAdd(unittest.TestCase):\n        def test_two_numbers(self):\n            self.assertEqual(add(2, 3), 5)\n\n        def test_negative(self):\n            self.assertEqual(add(-1, 1), 0)\n\n    if __name__ == "__main__":\n        unittest.main()\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه كلاس بيورث TestCase', 'js': "return /class TestAdd\\(unittest\\.TestCase\\)/.test(code);"},
    {'t': 'فيه اختبارين على الأقل', 'js': "return (code.match(/def test_/g)||[]).length>=2;"},
    {'t': 'بيستخدم assertEqual', 'js': "return (code.match(/assertEqual\\(/g)||[]).length>=2;"},
  ]},
 30: {
  'brief': 'اكتب دالة average فيها assert إن القايمة مش فاضية، واستخدم logging.info قبل الحساب، واطبع الناتج.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import logging\n\n    logging.basicConfig(level=logging.INFO)\n\n    def average(numbers):\n        assert numbers, "القايمة فاضية"\n        logging.info("بنحسب المتوسط لـ %d عنصر", len(numbers))\n        return sum(numbers) / len(numbers)\n\n    print(average([10, 20, 30]))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه assert على القايمة', 'js': "return /assert numbers/.test(code);"},
    {'t': 'فيه logging.info', 'js': "return /logging\\.info\\(/.test(code);"},
    {'t': 'بيحسب المتوسط ويطبع', 'js': "return /sum\\(numbers\\) \\/ len\\(numbers\\)/.test(code);"},
  ]},
}
