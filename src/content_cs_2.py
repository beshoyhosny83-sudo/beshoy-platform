# -*- coding: utf-8 -*-
# كورس C# — الدروس 6 إلى 10

LESSONS = [
{
 "id": 6, "phase": "التحكم والبيانات", "min": 13, "video": "",
 "title": "الحلقات: for وwhile وforeach",
 "blocks": [
  {"p": "الحلقات بتكرر كود. C# فيها `for` لعدد معروف، و`while` لشرط، و`foreach` للمرور على مجموعة."},
  {"h": "for"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        for (int i = 1; i <= 3; i++)\n        {\n            Console.WriteLine($\"الدرس {i}\");\n        }\n    }\n}", "file": "For.cs"},
  {"p": "الـ`for` فيه تهيئة، شرط، وخطوة. المتغير `i` معرّف جوه الحلقة وبينتهي بعدها."},
  {"h": "while وdo"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int countdown = 3;\n\n        while (countdown > 0)\n        {\n            Console.WriteLine(countdown);\n            countdown--;\n        }\n\n        int tries = 0;\n        do\n        {\n            tries++;\n        }\n        while (tries < 2);\n\n        Console.WriteLine($\"المحاولات {tries}\");\n    }\n}", "file": "While.cs"},
  {"p": "`while` بتفحص قبل التنفيذ، و`do/while` بتنفذ مرة على الأقل قبل الفحص. لو الشرط غلط من الأول، `do` بتنفذ مرة و`while` لأ."},
  {"h": "foreach"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string[] courses = { \"HTML\", \"CSS\", \"JS\" };\n\n        foreach (string course in courses)\n        {\n            Console.WriteLine(course);\n        }\n    }\n}", "file": "Foreach.cs"},
  {"p": "`foreach` أأمن للمرور: مش بتقدر تغيّر حجم المجموعة أثناءه، ومفيش فهرس يدوي تنساه. استخدمها دايماً إلا لو محتاج الفهرس."},
  {"h": "break وcontinue"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        for (int i = 1; i <= 10; i++)\n        {\n            if (i == 3)\n            {\n                continue;\n            }\n\n            if (i == 6)\n            {\n                break;\n            }\n\n            Console.WriteLine(i);\n        }\n    }\n}", "file": "BreakContinue.cs"},
  {"tip": "لو محتاج الفهرس مع العنصر، استخدم `for` أو `for (int i = 0; i < list.Count; i++)`. `foreach` أنضف لما مش محتاج الفهرس."},
  {"warn": "حلقة `while` من غير تعديل للشرط = حلقة لا نهائية. أي `while` لازم يكون فيها حاجة بتقرّب الشرط من النهاية."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين while وdo/while؟", "o": ["do بتنفذ مرة قبل الفحص", "while أسرع", "do مش بتفحص خالص", "مفيش فرق"], "a": 0, "why": "do/while تنفذ على الأقل مرة."},
  {"q": "إيه فايدة foreach؟", "o": ["مرور آمن على كل عناصر المجموعة", "تكرار بعدد ثابت", "تعديل حجم المجموعة", "ترتيب المجموعة"], "a": 0, "why": "بتوفر فهرس يدوي وتمنع تغيير الحجم."},
  {"q": "إيه اللي بتعمله continue؟", "o": ["بتتخطى باقي الدورة وتكمل اللي بعدها", "بتوقف الحلقة", "بترجع قيمة", "بتخرج من الدالة"], "a": 0, "why": "بتنقل للدورة التالية."}
 ]
},
{
 "id": 7, "phase": "التحكم والبيانات", "min": 14, "video": "",
 "title": "المصفوفات وList<T>",
 "blocks": [
  {"p": "المصفوفة حجمها ثابت من لحظة الإنشاء. `List<T>` بتكبر وتصغر بحرية وهي الاختيار الافتراضي في C#."},
  {"h": "المصفوفة"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int[] scores = { 70, 95, 88 };\n        scores[0] = 75;\n\n        Console.WriteLine(scores.Length);\n        Console.WriteLine(scores[0]);\n        Console.WriteLine(scores[^1]);\n    }\n}", "file": "Arrays.cs"},
  {"p": "`scores[^1]` معناها آخر عنصر (index from end، من C# 8). الفهرس بيبدأ من صفر، وأي فهرس بره المدى بيرمي `IndexOutOfRangeException`."},
  {"h": "List"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        List<string> lessons = new List<string> { \"المتغيرات\" };\n\n        lessons.Add(\"الدوال\");\n        lessons.Add(\"الحلقات\");\n        lessons.Remove(\"المتغيرات\");\n\n        Console.WriteLine(lessons.Count);\n        Console.WriteLine(lessons[0]);\n        Console.WriteLine(lessons.Contains(\"الحلقات\"));\n    }\n}", "file": "Lists.cs"},
  {"p": "`Add` بتضيف في الآخر، `Remove` بتحذف أول مطابقة، `Contains` بتفحص الوجود، و`Count` عدد العناصر. الترتيب محفوظ والوصول بالفهرس سريع."},
  {"h": "المرور والتحويل"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> scores = new List<int> { 70, 95, 88 };\n\n        int total = 0;\n        foreach (int score in scores)\n        {\n            total += score;\n        }\n\n        int[] asArray = scores.ToArray();\n\n        Console.WriteLine($\"{total} {asArray.Length}\");\n    }\n}", "file": "ListLoop.cs"},
  {"h": "مصفوفة متعددة الأبعاد"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int[,] grid = new int[2, 3];\n        grid[0, 1] = 5;\n\n        Console.WriteLine(grid[0, 1]);\n        Console.WriteLine(grid.Length);\n    }\n}", "file": "Grid.cs"},
  {"list": ["`int[,]` مصفوفة مستطيلة: بُعدين ثابتين.", "`int[][]` مصفوفة جagged: كل صف مصفوفة لوحده.", "`grid.Length` العدد الكلي للعناصر.", "`grid.GetLength(0)` عدد الصفوف."]},
  {"tip": "لو الحجم مش معروف مقدماً، ابدأ بـ`List<T>`. حوّل لمصفوفة بـ`ToArray()` بس لو محتاج حجم ثابت فعلاً."},
  {"warn": "`List<T>` مش thread-safe. لو أكتر من خيط بيضيف في نفس الوقت، استخدم قفل أو `ConcurrentBag`/`ConcurrentDictionary`."}
 ],
 "quiz": [
  {"q": "إيه الفرق الأساسي بين المصفوفة وList؟", "o": ["المصفوفة حجمها ثابت وList بتكبر", "List أبطأ دايماً", "المصفوفة مش بتقبل أرقام", "مفيش فرق"], "a": 0, "why": "List ديناميكية، المصفوفة ثابتة."},
  {"q": "إيه معنى scores[^1]؟", "o": ["آخر عنصر", "أول عنصر", "خطأ ترجمة", "عنصر بره المدى"], "a": 0, "why": "العدّ من الآخر."},
  {"q": "إيه اللي بتعمله List.Remove؟", "o": ["بتحذف أول عنصر مطابق", "بتحذف الكل", "بترجع العنصر", "بترتب القائمة"], "a": 0, "why": "بتحذف أول مطابقة وترجع bool."}
 ]
},
{
 "id": 8, "phase": "التحكم والبيانات", "min": 14, "video": "",
 "title": "Dictionary وHashSet",
 "blocks": [
  {"p": "`Dictionary<TKey, TValue>` بتخزن مفتاح ← قيمة، و`HashSet<T>` بتخزن قيم فريدة. الاتنين بحثهم سريع جداً."},
  {"h": "Dictionary"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        Dictionary<string, int> minutes = new Dictionary<string, int>\n        {\n            [\"HTML\"] = 50,\n            [\"CSS\"] = 45\n        };\n\n        minutes[\"JS\"] = 60;\n\n        if (minutes.TryGetValue(\"CSS\", out int css))\n        {\n            Console.WriteLine($\"CSS {css} دقيقة\");\n        }\n\n        Console.WriteLine(minutes.Count);\n    }\n}", "file": "Dict.cs"},
  {"p": "`TryGetValue` بترجع false لو المفتاح مش موجود من غير استثناء. الوصول بـ`minutes[\"مش موجود\"]` بيرمي `KeyNotFoundException`."},
  {"h": "المرور على Dictionary"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        Dictionary<string, int> minutes = new Dictionary<string, int>\n        {\n            [\"HTML\"] = 50,\n            [\"CSS\"] = 45\n        };\n\n        int total = 0;\n        foreach (KeyValuePair<string, int> item in minutes)\n        {\n            total += item.Value;\n            Console.WriteLine($\"{item.Key}: {item.Value}\");\n        }\n\n        Console.WriteLine(total);\n    }\n}", "file": "DictLoop.cs"},
  {"h": "HashSet"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        HashSet<string> tags = new HashSet<string> { \"مبتدئ\", \"مبتدئ\", \"متوسط\" };\n\n        tags.Add(\"مبتدئ\");\n\n        Console.WriteLine(tags.Count);\n        Console.WriteLine(tags.Contains(\"متوسط\"));\n    }\n}", "file": "HashSet.cs"},
  {"p": "`HashSet` بترفض التكرار بهدوء: `Add` بترجع false لو العنصر موجود. مثالية لفحص «هل ده موجود؟» أو إزالة التكرار."},
  {"h": "إمتى تستخدم إيه"},
  {"list": ["مفتاح ← قيمة؟ `Dictionary`.", "قيم فريدة وفحص وجود سريع؟ `HashSet`.", "ترتيب مهم مع فهرس؟ `List`.", "محتاج مفاتيح مرتبة؟ `SortedDictionary`.", "محتاج إضافة وحذف من الأول والآخر؟ `Queue`/`Stack`."]},
  {"tip": "أي وقت بتكتب `List` وبتدوّر فيها ببحث خطّي متكرر، فكّر في `HashSet` أو `Dictionary` — الفرق في الأداء بيبقى كبير."},
  {"warn": "لو المفتاح من نوع بتعرّفه بنفسك، لازم يبقى ليه `Equals` و`GetHashCode` متوافقين، وإلا البحث هيبقى غلط أو بطيء."}
 ],
 "quiz": [
  {"q": "إيه أفضل طريقة لقراءة قيمة من Dictionary بأمان؟", "o": ["TryGetValue", "minutes[key] دايماً", "ContainsKey بعدين []", "foreach"], "a": 0, "why": "بترجع bool بدون استثناء."},
  {"q": "إيه اللي بيحصل لو ضفت عنصر مكرر في HashSet؟", "o": ["بيترفض وAdd بترجع false", "بيتكرر", "استثناء", "بيتحذف القديم"], "a": 0, "why": "العناصر فريدة."},
  {"q": "إمتى Dictionary أنسب من List؟", "o": ["لما تحتاج بحث بالمفتاح بسرعة", "لما تحتاج ترتيب", "لما تحتاج فهرس رقمي", "لما تحتاج تكرار"], "a": 0, "why": "البحث بالمفتاح سريع بدون مرور."}
 ]
},
{
 "id": 9, "phase": "الدوال", "min": 14, "video": "",
 "title": "الدوال والمعاملات: ref وout وparams",
 "blocks": [
  {"p": "الدالة بتجمع كود ليها اسم ومدخلات ومخرج. C# فيها أشكال معاملات بتفرق في طريقة تمرير القيمة."},
  {"h": "دالة عادية"},
  {"code": "using System;\n\nclass Program\n{\n    static int Add(int a, int b)\n    {\n        return a + b;\n    }\n\n    static void Main()\n    {\n        Console.WriteLine(Add(2, 3));\n    }\n}", "file": "Add.cs"},
  {"p": "المعاملات العادية بتتمرر بالقيمة: الدالة بتاخد نسخة، وأي تعديل جواها مش بيأثر على المتغير بره."},
  {"h": "out وref"},
  {"code": "using System;\n\nclass Program\n{\n    static bool TryHalf(int value, out int result)\n    {\n        if (value % 2 != 0)\n        {\n            result = 0;\n            return false;\n        }\n\n        result = value / 2;\n        return true;\n    }\n\n    static void Increment(ref int value)\n    {\n        value++;\n    }\n\n    static void Main()\n    {\n        if (TryHalf(10, out int half))\n        {\n            Console.WriteLine(half);\n        }\n\n        int counter = 0;\n        Increment(ref counter);\n        Console.WriteLine(counter);\n    }\n}", "file": "OutRef.cs"},
  {"list": ["`out`: الدالة لازم تحط قيمة قبل الرجوع.", "`ref`: المتغير لازم يكون متعرّف قبل النداء.", "الاتنين بيعدّلوا المتغير الأصلي.", "`TryX` بتستخدم `out` عشان ترجع نجاح وقيمة مع بعض."]},
  {"h": "params"},
  {"code": "using System;\n\nclass Program\n{\n    static void PrintAll(params string[] items)\n    {\n        foreach (string item in items)\n        {\n            Console.WriteLine(item);\n        }\n    }\n\n    static void Main()\n    {\n        PrintAll(\"HTML\", \"CSS\", \"JS\");\n    }\n}", "file": "Params.cs"},
  {"p": "`params` بتخلي الدالة تقبل عدد متغير من الوسائط من نفس النوع. لازم تكون آخر معامل."},
  {"h": "إرجاع أكتر من قيمة"},
  {"code": "using System;\n\nclass Program\n{\n    static (int Min, int Max) Bounds(int a, int b)\n    {\n        if (a < b)\n        {\n            return (a, b);\n        }\n\n        return (b, a);\n    }\n\n    static void Main()\n    {\n        var result = Bounds(9, 4);\n        Console.WriteLine($\"{result.Min} {result.Max}\");\n    }\n}", "file": "Tuples.cs"},
  {"tip": "قبل ما تستخدم `out` أو `ref`، اسأل: ينفع أرجع tuple أو كائن صغير؟ ده أوضح في معظم الحالات."},
  {"warn": "`ref` و`out` بيخلوا تدفق البيانات أصعب في التتبع. استخدمهم لما تكون فعلاً محتاج تعديل المتغير الأصلي، زي `TryParse`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين ref وout؟", "o": ["out لازم تتحط قيمتها جوه الدالة، وref المتغير لازم يكون متعرّف", "مفيش فرق", "ref للقراءة بس", "out للأنواع النصية"], "a": 0, "why": "الاتنين بيمرروا بالمرجع بشرط مختلف."},
  {"q": "إيه فايدة params؟", "o": ["قبول عدد متغير من الوسائط", "تحويل النوع", "إرجاع قيمتين", "تمرير بالمرجع"], "a": 0, "why": "بتجمع الوسائط في مصفوفة."},
  {"q": "إزاي دالة ترجع قيمتين؟", "o": ["بترجع tuple", "بترجع مصفوفة نصية دايماً", "بترجع void", "بترمي استثناء"], "a": 0, "why": "tuple بسيط وواضح."}
 ]
},
{
 "id": 10, "phase": "الدوال", "min": 13, "video": "",
 "title": "overloading والقيم الافتراضية",
 "blocks": [
  {"p": "تقدر تعرّف نفس اسم الدالة بأشكال مختلفة، والمترجم بيختار الصح حسب عدد ونوع الوسائط. ده الـoverloading."},
  {"h": "overloading"},
  {"code": "using System;\n\nclass Program\n{\n    static double Area(double side)\n    {\n        return side * side;\n    }\n\n    static double Area(double width, double height)\n    {\n        return width * height;\n    }\n\n    static void Main()\n    {\n        Console.WriteLine(Area(3));\n        Console.WriteLine(Area(2, 5));\n    }\n}", "file": "Overload.cs"},
  {"p": "الاختيار بيحصل وقت الترجمة حسب التوقيع (الاسم + أنواع المعاملات). نوع الإرجاع لوحده مش كافي للتفريق."},
  {"h": "قيم افتراضية"},
  {"code": "using System;\n\nclass Program\n{\n    static string Greet(string name, string greeting = \"أهلاً\")\n    {\n        return $\"{greeting} {name}\";\n    }\n\n    static void Main()\n    {\n        Console.WriteLine(Greet(\"بشوي\"));\n        Console.WriteLine(Greet(\"سارة\", \"مرحباً\"));\n    }\n}", "file": "DefaultArgs.cs"},
  {"p": "القيم الافتراضية بتخلي النداء أقصر. القيم الافتراضية لازم تكون في آخر المعاملات، ولازم تكون ثابتة وقت الترجمة."},
  {"h": "وسائط مسمّاة"},
  {"code": "using System;\n\nclass Program\n{\n    static void Print(string title, bool upper = false, bool trim = false)\n    {\n        string text = trim ? title.Trim() : title;\n        Console.WriteLine(upper ? text.ToUpper() : text);\n    }\n\n    static void Main()\n    {\n        Print(\"  درس  \");\n        Print(title: \"  درس  \", trim: true);\n    }\n}", "file": "NamedArgs.cs"},
  {"list": ["الوسائط المسمّاة `name: value` بتوضح النية.", "بتسمح تتخطى معامل افتراضي وتحدد اللي بعده.", "ترتيب الوسائط المسمّاة مش مهم.", "الـoverloading والقيم الافتراضية ممكن يتجمعوا."]},
  {"tip": "لو الدالة بقت ليها ٤ نسخ overload، فكّر في كائن خيارات (options) بدل ما العدد يكتر."},
  {"warn": "متعملش overload بفرق نوع رقمي بسيط (`int` و`double`) وتنادي بقيمة غامضة؛ المترجم بيختار الأنسب لكن القارئ بيتلخبط. كن صريح."}
 ],
 "quiz": [
  {"q": "إيه أساس اختيار نسخة الـoverload؟", "o": ["عدد وأنواع المعاملات", "نوع الإرجاع", "اسم المتغير", "طول الكود"], "a": 0, "why": "التوقيع هو الفيصل."},
  {"q": "فين مكان القيم الافتراضية؟", "o": ["في آخر قائمة المعاملات", "في أي مكان", "في أول معامل", "مش مسموحة"], "a": 0, "why": "لازم يكونوا آخر المعاملات."},
  {"q": "إيه فايدة الوسائط المسمّاة؟", "o": ["توضيح النية وتخطي معاملات افتراضية", "تسريع النداء", "تحويل النوع", "تقليل عدد الدوال"], "a": 0, "why": "بتحدد المعامل باسمه."}
 ]
},
]

def _ex(brief, code, tests, starter_code=""):
    head = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
            '  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n'
            '  <script type="text/plain">\n')
    tail = '\n  </script>\n</body>\n</html>'
    return {'brief': brief, 'starter': head + starter_code + tail,
            'solution': head + code + tail, 'tests': tests}

EX = {
 6: _ex(
  'اكتب حلقة for بتطبع من ١ لـ٥، وحلقة foreach على مصفوفة أسماء كورسات، وحلقة while بتنقص عدّاد لحد صفر.',
  '''using System;

class Program
{
    static void Main()
    {
        for (int i = 1; i <= 5; i++)
        {
            Console.WriteLine(i);
        }

        string[] courses = { "HTML", "CSS" };
        foreach (string course in courses)
        {
            Console.WriteLine(course);
        }

        int left = 2;
        while (left > 0)
        {
            left--;
        }
    }
}''',
  [{'t': 'فيه for من ١ لـ٥', 'js': "return /for \\(int i = 1; i <= 5; i\\+\\+\\)/.test(code);"},
   {'t': 'فيه foreach على مصفوفة', 'js': "return /foreach \\(string course in courses\\)/.test(code);"},
   {'t': 'فيه while بتنقص العدّاد', 'js': "return /while \\(left > 0\\)/.test(code)&&/left--/.test(code);"}]),
 7: _ex(
  'اعمل List<string> للدروس، ضيف عنصرين، احذف واحد، اطبع العدد والعنصر الأول، وحوّل القائمة لمصفوفة واطبع طولها.',
  '''using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        List<string> lessons = new List<string> { "المتغيرات" };

        lessons.Add("الدوال");
        lessons.Add("الحلقات");
        lessons.Remove("المتغيرات");

        Console.WriteLine(lessons.Count);
        Console.WriteLine(lessons[0]);

        string[] array = lessons.ToArray();
        Console.WriteLine(array.Length);
    }
}''',
  [{'t': 'فيه List<string>', 'js': "return /List<string> lessons = new List<string>/.test(code);"},
   {'t': 'فيه Add وRemove', 'js': "return /lessons\\.Add\\(\"الدوال\"\\)/.test(code)&&/lessons\\.Remove\\(\"المتغيرات\"\\)/.test(code);"},
   {'t': 'فيه ToArray', 'js': "return /lessons\\.ToArray\\(\\)/.test(code);"}]),
 8: _ex(
  'اعمل Dictionary<string,int> لعدد دروس كورسات، ضيف ٣ مداخل، اقرا واحد بـTryGetValue مع الفحص، واعمل HashSet لإزالة تكرار وسوم مكررة واطبع العدد.',
  '''using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        Dictionary<string, int> minutes = new Dictionary<string, int>
        {
            ["HTML"] = 50,
            ["CSS"] = 45
        };

        minutes["JS"] = 60;

        if (minutes.TryGetValue("CSS", out int css))
        {
            Console.WriteLine(css);
        }

        HashSet<string> tags = new HashSet<string> { "مبتدئ", "مبتدئ", "متوسط" };
        Console.WriteLine(tags.Count);
    }
}''',
  [{'t': 'فيه Dictionary<string,int>', 'js': "return /Dictionary<string, int> minutes/.test(code);"},
   {'t': 'فيه TryGetValue مع out', 'js': "return /minutes\\.TryGetValue\\(\"CSS\", out int css\\)/.test(code);"},
   {'t': 'فيه HashSet بقيم مكررة', 'js': "return /HashSet<string> tags = new HashSet<string>/.test(code);"}]),
 9: _ex(
  'اكتب دالة TryDivide بترجع bool وبتحط الناتج في out، ودالة Increment بتاخد ref، ودالة Sum بتاخد params، واستخدمهم في Main.',
  '''using System;

class Program
{
    static bool TryDivide(int a, int b, out int result)
    {
        if (b == 0)
        {
            result = 0;
            return false;
        }

        result = a / b;
        return true;
    }

    static void Increment(ref int value)
    {
        value++;
    }

    static int Sum(params int[] numbers)
    {
        int total = 0;
        foreach (int number in numbers)
        {
            total += number;
        }
        return total;
    }

    static void Main()
    {
        if (TryDivide(10, 2, out int half))
        {
            Console.WriteLine(half);
        }

        int counter = 0;
        Increment(ref counter);
        Console.WriteLine(counter);
        Console.WriteLine(Sum(1, 2, 3));
    }
}''',
  [{'t': 'فيه TryDivide بـout', 'js': "return /static bool TryDivide\\(int a, int b, out int result\\)/.test(code);"},
   {'t': 'فيه Increment بـref', 'js': "return /static void Increment\\(ref int value\\)/.test(code);"},
   {'t': 'فيه Sum بـparams', 'js': "return /static int Sum\\(params int\\[\\] numbers\\)/.test(code);"}]),
 10: _ex(
  'اعمل نسختين من دالة Area (ضلع واحد، وضلعان)، ودالة Greet بقيمة افتراضية، واستخدم وسيط مسمّى في نداء واحد على الأقل.',
  '''using System;

class Program
{
    static double Area(double side)
    {
        return side * side;
    }

    static double Area(double width, double height)
    {
        return width * height;
    }

    static string Greet(string name, string greeting = "أهلاً")
    {
        return $"{greeting} {name}";
    }

    static void Main()
    {
        Console.WriteLine(Area(3));
        Console.WriteLine(Area(2, 5));
        Console.WriteLine(Greet("بشوي"));
        Console.WriteLine(Greet(name: "سارة", greeting: "مرحباً"));
    }
}''',
  [{'t': 'نسختين من Area', 'js': "return /static double Area\\(double side\\)/.test(code)&&/static double Area\\(double width, double height\\)/.test(code);"},
   {'t': 'قيمة افتراضية في Greet', 'js': "return /string greeting = \\\"أهلاً\\\"/.test(code);"},
   {'t': 'وسيط مسمّى', 'js': "return /Greet\\(name: \\\"سارة\\\"/.test(code);"}]),
}
