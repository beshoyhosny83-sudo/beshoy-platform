# -*- coding: utf-8 -*-
# كورس C# — الدروس 16 إلى 20

LESSONS = [
{
 "id": 16, "phase": "الأنواع والأخطاء", "min": 14, "video": "",
 "title": "nullable: القيمة اللي ممكن تكون فاضية",
 "blocks": [
  {"p": "في C# الأنواع الرقمية مش بتقبل `null` افتراضياً. لما تحتاج «قيمة أو مفيش»، بتستخدم `int?` للنوع القيمي، و`string?` للنوع المرجعي."},
  {"h": "نوع قيمي قابل للـnull"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int? maybeCount = null;\n\n        Console.WriteLine(maybeCount.HasValue);\n\n        int count = maybeCount ?? 0;\n        Console.WriteLine(count);\n\n        maybeCount = 5;\n        Console.WriteLine(maybeCount.Value);\n    }\n}", "file": "Nullable.cs"},
  {"list": ["`HasValue` بتفحص وجود قيمة.", "`Value` بترجع القيمة وبترمي لو مفيش.", "`??` بتدي بديل لو القيمة null.", "`??=` بتسند بديل لو المتغير null."]},
  {"h": "null conditional"},
  {"code": "using System;\n\nclass Lesson\n{\n    public string Title { get; set; } = \"\";\n    public int Minutes { get; set; }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson? lesson = null;\n\n        Console.WriteLine(lesson?.Title ?? \"مفيش درس\");\n        Console.WriteLine(lesson?.Minutes ?? 0);\n    }\n}", "file": "NullConditional.cs"},
  {"p": "`?.` بتوقف السلسلة كلها وترجع `null` بدل ما ترمي `NullReferenceException`. استخدمها مع `??` عشان تدي قيمة افتراضية."},
  {"h": "نمط الفحص"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string? input = \"42\";\n\n        if (input is not null && int.TryParse(input, out int value))\n        {\n            Console.WriteLine(value * 2);\n        }\n    }\n}", "file": "PatternCheck.cs"},
  {"h": "قواعد عملية"},
  {"list": ["استخدم `int?` لما الغياب معنى حقيقي، مش كبديل عن قيمة افتراضية.", "`??` بديل سريع، لكن لو الغياب حالة مهمة افحص بـ`HasValue`.", "`?.` بتوفر فحص null طويل.", "متعملش `!` (null-forgiving) إلا لما تكون متأكد فعلاً.", "`string?` مع `Nullable` مفعّل بيساعد المترجم يلقط الأخطاء."]},
  {"tip": "أي دالة ممكن ترجع «مفيش»، خلي نوع إرجاعها `int?` أو `Lesson?`. ده بيوضح النية للمترجم وللقارئ."},
  {"warn": "`maybeCount.Value` على قيمة فاضية بيرمي `InvalidOperationException`. استخدم `??` أو افحص `HasValue` الأول."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله ?? في C#؟", "o": ["بتدي قيمة بديلة لو اليسار null", "بتقارن قيمتين", "بتحول النوع", "بترمي استثناء"], "a": 0, "why": "عامل الدمج مع null."},
  {"q": "إيه فايدة ?. ؟", "o": ["بتوقف السلسلة وترجع null بدل استثناء", "بتنشئ كائن", "بتحول النوع", "بتمنع null تماماً"], "a": 0, "why": "null conditional access."},
  {"q": "إيه نوع int? ؟", "o": ["Nullable<int> بيقبل null", "نص", "مصفوفة", "نوع مرجعي دايماً"], "a": 0, "why": "غلاف حول int بيسمح بالغياب."}
 ]
},
{
 "id": 17, "phase": "الأنواع والأخطاء", "min": 13, "video": "",
 "title": "enums: قيم محددة بأسماء",
 "blocks": [
  {"p": "الـenum بيحصر القيم الممكنة في أسماء واضحة بدل أرقام أو نصوص حرة. المترجم بيمنع أي قيمة بره المجموعة."},
  {"h": "تعريف واستخدام"},
  {"code": "using System;\n\nenum Level\n{\n    Beginner,\n    Intermediate,\n    Advanced\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Level level = Level.Intermediate;\n\n        Console.WriteLine(level);\n        Console.WriteLine((int)level);\n    }\n}", "file": "Enums.cs"},
  {"p": "القيم بتترقم تلقائياً من صفر. الطباعة بتطلع الاسم مش الرقم. التحويل لرقم بتحويل صريح `(int)`."},
  {"h": "قيم صريحة وFlags"},
  {"code": "using System;\n\n[Flags]\nenum Permissions\n{\n    None = 0,\n    Read = 1,\n    Write = 2,\n    Delete = 4\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Permissions allowed = Permissions.Read | Permissions.Write;\n\n        Console.WriteLine(allowed);\n        Console.WriteLine(allowed.HasFlag(Permissions.Write));\n        Console.WriteLine(allowed.HasFlag(Permissions.Delete));\n    }\n}", "file": "Flags.cs"},
  {"p": "`[Flags]` بتخلي الـenum مجموعة بتتجمع بـ`|`. القيم لازم تكون قوى ٢ (1، 2، 4، 8...) عشان كل بت يبقى مستقل."},
  {"h": "التحويل من نص"},
  {"code": "using System;\n\nenum Level\n{\n    Beginner,\n    Intermediate,\n    Advanced\n}\n\nclass Program\n{\n    static void Main()\n    {\n        if (Enum.TryParse<Level>(\"Advanced\", out Level parsed))\n        {\n            Console.WriteLine(parsed);\n        }\n\n        Console.WriteLine(Enum.GetNames(typeof(Level)).Length);\n    }\n}", "file": "ParseEnum.cs"},
  {"h": "إمتى تستخدم enum"},
  {"list": ["حالات محددة معروفة: `Status`, `Level`, `DayOfWeek`.", "بدل الأرقام السحرية في الكود.", "مع `switch` بتبقى كل الحالات واضحة.", "متستخدمهاش لبيانات بتتغير كتير من قاعدة بيانات؛ استخدم جدول أو ثوابت نصية."]},
  {"tip": "خلي أول قيمة في enum الحالات هي `None = 0` أو `Unknown = 0`. القيمة الافتراضية لأي enum هي صفر، وده بيمنع حالة غامضة."},
  {"warn": "`Enum.TryParse` بيقبل أرقام مش موجودة في الـenum (زي \"99\") ويرجعها كقيمة صالحة. لو المدخل من المستخدم، افحص بـ`Enum.IsDefined` كمان."}
 ],
 "quiz": [
  {"q": "إيه أول قيمة في enum افتراضياً؟", "o": ["0", "1", "-1", "حسب الاسم"], "a": 0, "why": "الترقيم يبدأ من صفر."},
  {"q": "إيه فايدة [Flags]؟", "o": ["بتسمح بجمع القيم بـ|", "بترتب القيم", "بتحول لنص", "بتمنع التكرار"], "a": 0, "why": "مجموعة بتات مستقلة."},
  {"q": "إزاي تحول نص لقيمة enum بأمان؟", "o": ["Enum.TryParse", "int.Parse", "(Level)text", "Convert.ToInt32"], "a": 0, "why": "بترجع bool بدون استثناء."}
 ]
},
{
 "id": 18, "phase": "الأنواع والأخطاء", "min": 14, "video": "",
 "title": "الاستثناءات: try وcatch وfinally",
 "blocks": [
  {"p": "الاستثناء بينقل الخطأ لأعلى بدون ما كل دالة ترجع كود خطأ. في C# بنرمي `Exception` أو نوع مشتق، ونلتقطه بـ`try/catch`."},
  {"h": "الرمي والالتقاط"},
  {"code": "using System;\n\nclass Program\n{\n    static int Divide(int a, int b)\n    {\n        if (b == 0)\n        {\n            throw new DivideByZeroException(\"مش ممكن القسمة على صفر\");\n        }\n\n        return a / b;\n    }\n\n    static void Main()\n    {\n        try\n        {\n            Console.WriteLine(Divide(10, 2));\n            Console.WriteLine(Divide(1, 0));\n        }\n        catch (DivideByZeroException ex)\n        {\n            Console.WriteLine($\"خطأ: {ex.Message}\");\n        }\n    }\n}", "file": "TryCatch.cs"},
  {"p": "الـ`catch` بيمسك النوع المذكور أو أي نوع مشتق منه. الترتيب من الأخص للأعم، و`catch (Exception)` آخر واحد."},
  {"h": "finally"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        try\n        {\n            Console.WriteLine(\"جوه try\");\n            throw new InvalidOperationException(\"حصلت مشكلة\");\n        }\n        catch (InvalidOperationException ex)\n        {\n            Console.WriteLine(ex.Message);\n        }\n        finally\n        {\n            Console.WriteLine(\"finally بتشتغل دايماً\");\n        }\n    }\n}", "file": "Finally.cs"},
  {"p": "`finally` بتشتغل سواء حصل استثناء أو لأ. مكان التنظيف (قفل ملف، اتصال). مع `using` مش هتحتاجها كتير."},
  {"h": "أنواع قياسية"},
  {"list": ["`ArgumentNullException` معامل null مش مسموح.", "`ArgumentOutOfRangeException` قيمة بره المدى.", "`InvalidOperationException` العملية مش صالحة في الحالة دي.", "`NotSupportedException` العملية مش مدعومة.", "`FormatException` نص بصيغة غلط.", "`KeyNotFoundException` مفتاح مش موجود."]},
  {"h": "قواعد الرمي"},
  {"list": ["ارمِ أخص نوع ممكن، مش `Exception` العام.", "اكتب رسالة تقول إيه حصل ومين السبب.", "متعملش `catch` فاضي يبلع الخطأ.", "لو بترمي تاني، استخدم `throw;` مش `throw ex;` عشان تحفظ التتبع.", "متعملش استثناء لحالة متوقعة زي «مفيش نتائج»؛ استخدم قيمة إرجاع."]},
  {"tip": "الاستثناءات للظروف الاستثنائية فعلاً. التحقق العادي من المدخل يبقى `if` وقيمة إرجاع واضحة."},
  {"warn": "`throw ex;` بيمسح مكان الخطأ الأصلي (stack trace). استخدم `throw;` لو عايز تعيد الرمي زي ما هو."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله finally؟", "o": ["بتنفذ دايماً سواء حصل استثناء أو لأ", "بتنفذ لو حصل استثناء بس", "بتلغي الاستثناء", "بترجع قيمة"], "a": 0, "why": "للتنظيف المضمون."},
  {"q": "إيه الفرق بين throw وthrow ex؟", "o": ["throw بتحفظ التتبع الأصلي", "مفيش فرق", "throw ex أسرع", "throw بتلغي الاستثناء"], "a": 0, "why": "throw ex بيمسح مكان الخطأ."},
  {"q": "إيه النوع المناسب لقيمة بره المدى؟", "o": ["ArgumentOutOfRangeException", "Exception", "FormatException", "NotSupportedException"], "a": 0, "why": "بيحدد نوع المشكلة بدقة."}
 ]
},
{
 "id": 19, "phase": "LINQ والبيانات", "min": 15, "video": "",
 "title": "LINQ: استعلام على أي مجموعة",
 "blocks": [
  {"p": "LINQ بتديك أسلوب واحد للفلترة والتحويل والترتيب على أي مجموعة: مصفوفة، `List`، قاعدة بيانات، أو XML. الأسماء واضحة والمترجم بيفحص الأنواع."},
  {"h": "فلترة وترتيب"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> scores = new List<int> { 70, 95, 40, 88 };\n\n        List<int> passed = scores.Where(s => s >= 50).OrderBy(s => s).ToList();\n\n        Console.WriteLine(string.Join(\",\", passed));\n        Console.WriteLine(passed.Count);\n    }\n}", "file": "Linq1.cs"},
  {"p": "`Where` بتفلتر، `OrderBy` بترتب، `ToList` بتنفذ وتحول لقائمة. من غير `ToList` الاستعلام مؤجل: بيتنفذ وقت المرور فقط."},
  {"h": "اختيار وتحويل"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        List<string> courses = new List<string> { \"HTML\", \"CSS\", \"JS\" };\n\n        var lengths = courses.Select(c => c.Length).ToList();\n        var upper = courses.Select(c => c.ToUpper()).ToList();\n\n        Console.WriteLine(string.Join(\",\", lengths));\n        Console.WriteLine(string.Join(\",\", upper));\n    }\n}", "file": "LinqSelect.cs"},
  {"h": "الوصول والفحص"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> scores = new List<int> { 70, 95, 40, 88 };\n\n        int first = scores.FirstOrDefault(s => s > 90);\n        bool anyFailed = scores.Any(s => s < 50);\n        bool allPassed = scores.All(s => s >= 40);\n        int count = scores.Count(s => s >= 70);\n\n        Console.WriteLine($\"{first} {anyFailed} {allPassed} {count}\");\n    }\n}", "file": "LinqAgg.cs"},
  {"p": "`First` بترمي لو مفيش نتيجة، و`FirstOrDefault` بترجع القيمة الافتراضية (صفر للأرقام، null للنصوص). للفحص استخدم `Any` و`All`."},
  {"h": "أهم الدوال"},
  {"list": ["`Where` فلترة.", "`Select` تحويل.", "`OrderBy` / `OrderByDescending` ترتيب.", "`FirstOrDefault` / `SingleOrDefault` اختيار واحد.", "`Any` / `All` فحص منطقي.", "`Count` / `Sum` / `Average` / `Min` / `Max` حسابات.", "`GroupBy` تجميع.", "`Distinct` إزالة التكرار.", "`Take` / `Skip` صفحة من النتائج."]},
  {"tip": "اقرا استعلام LINQ من فوق لتحت زي جملة: خد المجموعة، فلتر، رتب، حوّل، نفّذ. كل سطر خطوة واضحة."},
  {"warn": "`FirstOrDefault` على نوع قيمي بترجع صفر، وده ممكن يتلخبط مع قيمة حقيقية. لو الغياب مهم، استخدم `FirstOrDefault` على نوع nullable أو `Any` قبله."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله Where؟", "o": ["بتفلتر حسب شرط", "بترتب", "بتحول الشكل", "بتجمع"], "a": 0, "why": "شرط بيحدد العناصر."},
  {"q": "إيه الفرق بين First وFirstOrDefault؟", "o": ["الأولى بترمي لو مفيش نتيجة والتانية ترجع الافتراضي", "مفيش فرق", "التانية أسرع", "الأولى للأنواع النصية"], "a": 0, "why": "التعامل مع غياب النتيجة."},
  {"q": "إيه فايدة ToList؟", "o": ["بتنفذ الاستعلام وتحوله لقائمة", "بتفلتر", "بترتب", "بتجمع"], "a": 0, "why": "التنفيذ المؤجل بيتحول لقيمة."}
 ]
},
{
 "id": 20, "phase": "LINQ والبيانات", "min": 15, "video": "",
 "title": "LINQ متقدم: تجميع وربط",
 "blocks": [
  {"p": "LINQ بتغطي التجميع والربط والصفحات. ده بيخلي تقارير البيانات سطور قليلة واضحة بدل حلقات متشابكة."},
  {"h": "التجميع"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nrecord Lesson(string Course, int Minutes);\n\nclass Program\n{\n    static void Main()\n    {\n        List<Lesson> lessons = new List<Lesson>\n        {\n            new Lesson(\"HTML\", 50),\n            new Lesson(\"CSS\", 45),\n            new Lesson(\"HTML\", 20)\n        };\n\n        var totals = lessons.GroupBy(l => l.Course)\n                            .Select(g => new { Course = g.Key, Total = g.Sum(l => l.Minutes) });\n\n        foreach (var item in totals)\n        {\n            Console.WriteLine($\"{item.Course}: {item.Total}\");\n        }\n    }\n}", "file": "GroupBy.cs"},
  {"p": "`GroupBy` بترجع مجموعات، كل واحدة ليها `Key`. بعدها `Select` بتحسب لكل مجموعة: مجموع، متوسط، عدد."},
  {"h": "الربط"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nrecord Course(string Id, string Name);\nrecord Lesson(string CourseId, string Title);\n\nclass Program\n{\n    static void Main()\n    {\n        List<Course> courses = new List<Course>\n        {\n            new Course(\"html\", \"HTML\"),\n            new Course(\"css\", \"CSS\")\n        };\n\n        List<Lesson> lessons = new List<Lesson>\n        {\n            new Lesson(\"html\", \"العناصر\"),\n            new Lesson(\"css\", \"الألوان\")\n        };\n\n        var joined = courses.Join(lessons,\n                                  c => c.Id,\n                                  l => l.CourseId,\n                                  (c, l) => $\"{c.Name}: {l.Title}\");\n\n        foreach (string line in joined)\n        {\n            Console.WriteLine(line);\n        }\n    }\n}", "file": "Join.cs"},
  {"p": "`Join` بتربط مجموعتين بمفتاح مشترك، زي JOIN في SQL. المعاملات: المجموعة التانية، مفتاح الأولى، مفتاح التانية، وشكل الناتج."},
  {"h": "الصفحات والحسابات"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> scores = new List<int> { 70, 95, 40, 88, 60, 77 };\n\n        var page = scores.OrderByDescending(s => s).Skip(1).Take(2).ToList();\n\n        Console.WriteLine(string.Join(\",\", page));\n        Console.WriteLine($\"{scores.Average():F1} {scores.Max()} {scores.Min()}\");\n    }\n}", "file": "Paging.cs"},
  {"h": "صيغة الاستعلام"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> scores = new List<int> { 70, 95, 40, 88 };\n\n        var high = from s in scores\n                   where s >= 80\n                   orderby s descending\n                   select s;\n\n        Console.WriteLine(string.Join(\",\", high));\n    }\n}", "file": "QuerySyntax.cs"},
  {"p": "صيغة `from ... where ... select` مكافئة للميثودز لكن أقرب لـSQL. الاتنين نفس الشيء؛ اختار الأنسب لقراءة الفريق."},
  {"tip": "أي حلقة بتجمع أو تحسب، فكّر لو ينفع تكتبها `GroupBy` + `Select`. الكود بيبقى أقصر وأسهل في الاختبار."},
  {"warn": "`Average()` على مجموعة فاضية بترمي `InvalidOperationException`. افحص `Any()` قبلها لو المجموعة ممكن تكون فاضية."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه GroupBy؟", "o": ["مجموعات لكل مفتاح مع Key", "قائمة أرقام", "نص واحد", "bool"], "a": 0, "why": "كل مجموعة ليها Key."},
  {"q": "إيه وظيفة Join في LINQ؟", "o": ["ربط مجموعتين بمفتاح مشترك", "دمج نصوص", "ترتيب", "تجميع"], "a": 0, "why": "زي JOIN في SQL."},
  {"q": "إيه اللي بتعمله Skip(1).Take(2)؟", "o": ["تتخطى الأول وتاخد عنصرين", "تاخد أول عنصرين", "تحذف عنصرين", "ترتب عنصرين"], "a": 0, "why": "تخطي ثم أخذ صفحة."}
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
 16: _ex(
  'اعمل متغير int? بدون قيمة، اطبع HasValue، استخدم ?? لإعطاء بديل، واستخدم ?. على كائن null مع ?? لطباعة نص افتراضي.',
  '''using System;

class Lesson
{
    public string Title { get; set; } = "";
}

class Program
{
    static void Main()
    {
        int? maybeCount = null;
        Console.WriteLine(maybeCount.HasValue);

        int count = maybeCount ?? 0;
        Console.WriteLine(count);

        Lesson? lesson = null;
        Console.WriteLine(lesson?.Title ?? "مفيش درس");
    }
}''',
  [{'t': 'فيه int? بدون قيمة', 'js': "return /int\\? maybeCount = null;/.test(code);"},
   {'t': 'فيه HasValue', 'js': "return /maybeCount\\.HasValue/.test(code);"},
   {'t': 'فيه ?. مع ??', 'js': "return /lesson\\?\\.Title \\?\\?/.test(code);"}]),
 17: _ex(
  'اعمل enum Level بثلاث حالات، وenum Permissions مع [Flags] بأربع قيم، واطبع حالة، وجرّب HasFlag، وحوّل نص لـLevel بـTryParse.',
  '''using System;

enum Level
{
    Beginner,
    Intermediate,
    Advanced
}

[Flags]
enum Permissions
{
    None = 0,
    Read = 1,
    Write = 2,
    Delete = 4
}

class Program
{
    static void Main()
    {
        Level level = Level.Advanced;
        Console.WriteLine(level);

        Permissions allowed = Permissions.Read | Permissions.Write;
        Console.WriteLine(allowed.HasFlag(Permissions.Write));

        if (Enum.TryParse<Level>("Beginner", out Level parsed))
        {
            Console.WriteLine(parsed);
        }
    }
}''',
  [{'t': 'فيه enum Level', 'js': "return /enum Level/.test(code);"},
   {'t': 'فيه [Flags] وHasFlag', 'js': "return /\\[Flags\\]/.test(code)&&/HasFlag\\(Permissions\\.Write\\)/.test(code);"},
   {'t': 'فيه Enum.TryParse', 'js': "return /Enum\\.TryParse<Level>/.test(code);"}]),
 18: _ex(
  'اكتب دالة بترمي ArgumentOutOfRangeException لو القيمة سالبة، واستدعها في try/catch مع finally، واطبع رسالة الخطأ ورسالة التنظيف.',
  '''using System;

class Program
{
    static int Square(int value)
    {
        if (value < 0)
        {
            throw new ArgumentOutOfRangeException(nameof(value), "القيمة لازم تكون موجبة");
        }

        return value * value;
    }

    static void Main()
    {
        try
        {
            Console.WriteLine(Square(5));
            Console.WriteLine(Square(-1));
        }
        catch (ArgumentOutOfRangeException ex)
        {
            Console.WriteLine($"خطأ: {ex.Message}");
        }
        finally
        {
            Console.WriteLine("خلصنا");
        }
    }
}''',
  [{'t': 'فيه ArgumentOutOfRangeException', 'js': "return /throw new ArgumentOutOfRangeException/.test(code);"},
   {'t': 'فيه try/catch/finally', 'js': "return /try/.test(code)&&/catch \\(ArgumentOutOfRangeException ex\\)/.test(code)&&/finally/.test(code);"},
   {'t': 'فيه طباعة ex.Message', 'js': "return /ex\\.Message/.test(code);"}]),
 19: _ex(
  'عندك List<int>؛ استخدم Where وOrderBy لفلترة الناجحين وترتيبهم، وFirstOrDefault لأول درجة فوق ٩٠، وAny وCount لفحص وعدّ، واطبع النتائج.',
  '''using System;
using System.Collections.Generic;
using System.Linq;

class Program
{
    static void Main()
    {
        List<int> scores = new List<int> { 70, 95, 40, 88 };

        List<int> passed = scores.Where(s => s >= 50).OrderBy(s => s).ToList();
        Console.WriteLine(string.Join(",", passed));

        int first = scores.FirstOrDefault(s => s > 90);
        bool anyFailed = scores.Any(s => s < 50);
        int count = scores.Count(s => s >= 70);

        Console.WriteLine($"{first} {anyFailed} {count}");
    }
}''',
  [{'t': 'فيه Where وOrderBy', 'js': "return /scores\\.Where\\(s => s >= 50\\)\\.OrderBy\\(s => s\\)/.test(code);"},
   {'t': 'فيه FirstOrDefault', 'js': "return /FirstOrDefault\\(s => s > 90\\)/.test(code);"},
   {'t': 'فيه Any وCount', 'js': "return /scores\\.Any\\(s => s < 50\\)/.test(code)&&/scores\\.Count\\(s => s >= 70\\)/.test(code);"}]),
 20: _ex(
  'اعمل List من record Lesson (كورس ومدة)؛ استخدم GroupBy وSelect لحساب مجموع الدقائق لكل كورس، وSkip/Take لصفحة من الدرجات، واطبع النتائج.',
  '''using System;
using System.Collections.Generic;
using System.Linq;

record Lesson(string Course, int Minutes);

class Program
{
    static void Main()
    {
        List<Lesson> lessons = new List<Lesson>
        {
            new Lesson("HTML", 50),
            new Lesson("CSS", 45),
            new Lesson("HTML", 20)
        };

        var totals = lessons.GroupBy(l => l.Course)
                            .Select(g => new { Course = g.Key, Total = g.Sum(l => l.Minutes) });

        foreach (var item in totals)
        {
            Console.WriteLine($"{item.Course}: {item.Total}");
        }

        var page = lessons.Select(l => l.Minutes).OrderByDescending(m => m).Skip(1).Take(2).ToList();
        Console.WriteLine(string.Join(",", page));
    }
}''',
  [{'t': 'فيه GroupBy', 'js': "return /lessons\\.GroupBy\\(l => l\\.Course\\)/.test(code);"},
   {'t': 'فيه Sum جوه Select', 'js': "return /g\\.Sum\\(l => l\\.Minutes\\)/.test(code);"},
   {'t': 'فيه Skip وTake', 'js': "return /\\.Skip\\(1\\)\\.Take\\(2\\)/.test(code);"}]),
}
