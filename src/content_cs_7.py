# -*- coding: utf-8 -*-
# كورس C# — الدروس 31 إلى 35

LESSONS = [
{
 "id": 31, "phase": "التطبيق", "min": 13, "video": "",
 "title": "DateTime وTimeSpan",
 "blocks": [
  {"p": "`DateTime` بتمثل لحظة زمنية، و`TimeSpan` بتمثل مدة. الاتنين فيهم عمليات جاهزة للحساب والتنسيق."},
  {"h": "إنشاء وحساب"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        DateTime start = new DateTime(2026, 12, 24, 9, 0, 0);\n        DateTime end = start.AddDays(2).AddHours(3);\n\n        TimeSpan gap = end - start;\n\n        Console.WriteLine(start.ToString(\"yyyy-MM-dd HH:mm\"));\n        Console.WriteLine(gap.TotalHours);\n    }\n}", "file": "Dates.cs"},
  {"p": "`DateTime` غير قابل للتغيير: `AddDays` بترجع كائن جديد. طرح تاريخين بيدي `TimeSpan`، و`TotalHours` مدة بالساعات."},
  {"h": "التنسيق والتحليل"},
  {"code": "using System;\nusing System.Globalization;\n\nclass Program\n{\n    static void Main()\n    {\n        DateTime now = new DateTime(2026, 12, 24, 14, 30, 0);\n\n        Console.WriteLine(now.ToString(\"dd/MM/yyyy\"));\n        Console.WriteLine(now.ToString(\"HH:mm\"));\n\n        if (DateTime.TryParseExact(\"2026-12-24\", \"yyyy-MM-dd\",\n                                  CultureInfo.InvariantCulture,\n                                  DateTimeStyles.None, out DateTime parsed))\n        {\n            Console.WriteLine(parsed.Year);\n        }\n    }\n}", "file": "FormatDate.cs"},
  {"p": "`TryParseExact` بتتأكد من الصيغة بدقة، ومفيش لبس بين 12/01 و01/12. استخدمها مع أي تاريخ جاي من ملف أو مستخدم."},
  {"h": "التوقيت العالمي"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        DateTime local = DateTime.Now;\n        DateTime utc = DateTime.UtcNow;\n\n        Console.WriteLine(utc.Kind);\n        Console.WriteLine(local.ToUniversalTime().Hour);\n        Console.WriteLine(DateTimeOffset.Now.Offset);\n    }\n}", "file": "Utc.cs"},
  {"list": ["`DateTime.Now` بالتوقيت المحلي.", "`DateTime.UtcNow` بالتوقيت العالمي.", "`DateTimeOffset` بيحفظ الفرق عن UTC — أفضل للتخزين.", "خزّن UTC في قاعدة البيانات، واعرض محلي للمستخدم.", "`TimeSpan` للفروق والمهل مش للتواريخ."]},
  {"tip": "خزّن الوقت UTC واعرضه محلي. لو خزّنت محلي، هتتلخبط مع أي مستخدم في توقيت تاني أو تغيير توقيت صيفي."},
  {"warn": "`DateTime.Now` بيتأثر بتوقيت الجهاز وتوقيت الصيف. في السيرفرات استخدم `UtcNow` أو `DateTimeOffset.UtcNow`."}
 ],
 "quiz": [
  {"q": "إيه نوع ناتج طرح تاريخين؟", "o": ["TimeSpan", "DateTime", "int", "string"], "a": 0, "why": "الفرق مدة زمنية."},
  {"q": "إيه الأفضل للتخزين؟", "o": ["UTC أو DateTimeOffset", "التوقيت المحلي", "نص عشوائي", "رقم عشوائي"], "a": 0, "why": "يتجنب مشاكل التوقيت."},
  {"q": "إيه فايدة TryParseExact؟", "o": ["تحليل تاريخ بصيغة محددة بأمان", "تنسيق التاريخ", "حساب الفرق", "تحويل للمحلي"], "a": 0, "why": "بتمنع لبس الصيغ."}
 ]
},
{
 "id": 32, "phase": "التطبيق", "min": 13, "video": "",
 "title": "StringBuilder: نصوص بتتبني بسرعة",
 "blocks": [
  {"p": "`string` غير قابل للتغيير: كل جمع بينشئ نص جديد. في الحلقات الطويلة ده بيكلف ذاكرة ووقت، و`StringBuilder` بتحل ده."},
  {"h": "البناء التدريجي"},
  {"code": "using System;\nusing System.Text;\n\nclass Program\n{\n    static void Main()\n    {\n        StringBuilder builder = new StringBuilder();\n\n        for (int i = 1; i <= 3; i++)\n        {\n            builder.Append(\"درس \").Append(i).AppendLine();\n        }\n\n        Console.WriteLine(builder.ToString());\n        Console.WriteLine(builder.Length);\n    }\n}", "file": "Builder.cs"},
  {"p": "`Append` بترجع نفس الـbuilder فتقدر تسلسل النداءات. `ToString()` بتحول للنص النهائي مرة واحدة."},
  {"h": "عمليات مفيدة"},
  {"code": "using System;\nusing System.Text;\n\nclass Program\n{\n    static void Main()\n    {\n        StringBuilder builder = new StringBuilder(\"HTML\");\n\n        builder.Append(\", CSS\");\n        builder.Insert(0, \"كورسات: \");\n        builder.Replace(\"CSS\", \"JS\");\n\n        Console.WriteLine(builder.ToString());\n        builder.Clear();\n        Console.WriteLine(builder.Length);\n    }\n}", "file": "BuilderOps.cs"},
  {"h": "إمتى تستخدم إيه"},
  {"list": ["نص ثابت أو جمع بسيط مرة واحدة؟ `string` و`+` كافيين.", "حلقة بتجمع نصوص كتير؟ `StringBuilder`.", "بناء تقرير أو HTML أو CSV؟ `StringBuilder`.", "تحتاج تنسيق معقد؟ `string.Format` أو interpolation ثم `Append`.", "`StringBuilder` مش thread-safe."]},
  {"h": "الأداء عملياً"},
  {"code": "using System;\nusing System.Diagnostics;\nusing System.Text;\n\nclass Program\n{\n    static void Main()\n    {\n        var watch = Stopwatch.StartNew();\n\n        StringBuilder builder = new StringBuilder();\n        for (int i = 0; i < 1000; i++)\n        {\n            builder.Append(i).Append(',');\n        }\n\n        watch.Stop();\n        Console.WriteLine($\"{builder.Length} حرف في {watch.ElapsedMilliseconds} مللي\");\n    }\n}", "file": "Bench.cs"},
  {"tip": "لو بتجمع نص جوه حلقة، ابدأ بـ`StringBuilder` من غير تفكير. الفرق بيبان من أول ألف تكرار."},
  {"warn": "`StringBuilder` مش سحر: لو محتاج نص نهائي بس، `ToString()` بتنسخ. استخدمها في الحلقات مش في كل مكان."}
 ],
 "quiz": [
  {"q": "ليه string بيتعامل بحذر في الحلقات؟", "o": ["كل تعديل بينشئ نص جديد", "لأنه بطيء في القراءة", "لأنه مش بيدعم العربية", "لأنه نوع قيمي"], "a": 0, "why": "عدم التغيير بيكلف نسخ."},
  {"q": "إيه اللي بترجعه Append؟", "o": ["نفس الـStringBuilder للتسلسل", "نص جديد", "void", "عدد"], "a": 0, "why": "تسلسل النداءات."},
  {"q": "إمتى StringBuilder مش ضرورية؟", "o": ["في جمع نص بسيط مرة واحدة", "في الحلقات الطويلة", "في بناء التقارير", "في CSV"], "a": 0, "why": "التكلفة مش مستحقة."}
 ]
},
{
 "id": 33, "phase": "التطبيق", "min": 13, "video": "",
 "title": "مجموعات متقدمة: Queue وStack وLinkedList",
 "blocks": [
  {"p": "`List` مش كافية لكل حالة. `Queue` للطابور (أول داخل أول خارج)، و`Stack` للمكدس (آخر داخل أول خارج)، و`LinkedList` للإدخال والحذف في النص."},
  {"h": "Queue"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        Queue<string> queue = new Queue<string>();\n\n        queue.Enqueue(\"HTML\");\n        queue.Enqueue(\"CSS\");\n\n        Console.WriteLine(queue.Peek());\n        Console.WriteLine(queue.Dequeue());\n        Console.WriteLine(queue.Count);\n    }\n}", "file": "Queue.cs"},
  {"p": "`Enqueue` بتضيف في الآخر، `Dequeue` بتشيل من الأول، و`Peek` بتشوف الأول بدون شيل."},
  {"h": "Stack"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        Stack<int> stack = new Stack<int>();\n\n        stack.Push(1);\n        stack.Push(2);\n\n        Console.WriteLine(stack.Peek());\n        Console.WriteLine(stack.Pop());\n        Console.WriteLine(stack.Count);\n    }\n}", "file": "Stack.cs"},
  {"p": "`Stack` زي زر الرجوع في المتصفح: آخر حاجة دخلت هي أول حاجة تخرج. `Pop` بتشيل وترجع."},
  {"h": "LinkedList"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        LinkedList<string> lessons = new LinkedList<string>();\n\n        lessons.AddLast(\"HTML\");\n        lessons.AddFirst(\"مقدمة\");\n        lessons.AddLast(\"CSS\");\n\n        Console.WriteLine(lessons.First?.Value);\n        Console.WriteLine(lessons.Last?.Value);\n        Console.WriteLine(lessons.Count);\n    }\n}", "file": "LinkedList.cs"},
  {"h": "مقارنة سريعة"},
  {"list": ["`List`: وصول بالفهرس سريع، إدخال في النص بطيء.", "`LinkedList`: إدخال وحذف سريع لو عندك العقدة، بدون فهرس.", "`Queue`: معالجة بالترتيب (طلبات، مهام).", "`Stack`: تراجع، تحليل تعبيرات، تنفيذ بترتيب معكوس.", "`Dictionary`/`HashSet`: بحث سريع بالمفتاح."]},
  {"tip": "اختار الحاوية حسب العملية الأكثر تكراراً في برنامجك، مش حسب الاسم المألوف."},
  {"warn": "`Dequeue` أو `Pop` على مجموعة فاضية بيرمي `InvalidOperationException`. افحص `Count` أو استخدم `TryDequeue`/`TryPop` (في `ConcurrentQueue` و`Stack.TryPop` حسب النوع)."}
 ],
 "quiz": [
  {"q": "إيه ترتيب Queue؟", "o": ["أول داخل أول خارج", "آخر داخل أول خارج", "عشوائي", "مرتب بالقيمة"], "a": 0, "why": "طابور عادل."},
  {"q": "إيه ترتيب Stack؟", "o": ["آخر داخل أول خارج", "أول داخل أول خارج", "بالأولوية", "بالفهرس"], "a": 0, "why": "المكدس آخر داخل أول خارج زي زر الرجوع."},
  {"q": "إمتى LinkedList أفضل من List؟", "o": ["عند إدخال وحذف متكرر في النص", "عند وصول بالفهرس", "عند ترتيب", "عند بحث بالمفتاح"], "a": 0, "why": "بدون إعادة توزيع."}
 ]
},
{
 "id": 34, "phase": "التطبيق", "min": 14, "video": "",
 "title": "Equals وGetHashCode: المساواة الصح",
 "blocks": [
  {"p": "المساواة في C# ليها معنيين: نفس المرجع، أو نفس القيمة. لو عايز الاتنين يتعاملوا كمتساويين، لازم تنفذ `Equals` و`GetHashCode` بشكل متوافق."},
  {"h": "المساواة الافتراضية"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string a = \"C#\";\n        string b = \"C#\";\n\n        Console.WriteLine(a == b);\n        Console.WriteLine(a.Equals(b));\n        Console.WriteLine(ReferenceEquals(a, b));\n    }\n}", "file": "StringsEqual.cs"},
  {"p": "`string` بتعيد تعريف المساواة فتقارن المحتوى. الفئات العادية بتقارن المرجع افتراضياً، وده مصدر مفاجآت."},
  {"h": "تنفيذ المساواة"},
  {"code": "using System;\n\nclass Point : IEquatable<Point>\n{\n    public Point(int x, int y)\n    {\n        X = x;\n        Y = y;\n    }\n\n    public int X { get; }\n    public int Y { get; }\n\n    public bool Equals(Point? other)\n    {\n        return other is not null && X == other.X && Y == other.Y;\n    }\n\n    public override bool Equals(object? obj)\n    {\n        return Equals(obj as Point);\n    }\n\n    public override int GetHashCode()\n    {\n        return HashCode.Combine(X, Y);\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Point a = new Point(1, 2);\n        Point b = new Point(1, 2);\n\n        Console.WriteLine(a.Equals(b));\n        Console.WriteLine(a.GetHashCode() == b.GetHashCode());\n    }\n}", "file": "Equality.cs"},
  {"p": "`IEquatable<T>` بتوفر مقارنة بدون boxing. `GetHashCode` لازم يعتمد على نفس الحقول اللي في `Equals`، وإلا البحث في `HashSet` و`Dictionary` هيبقى غلط."},
  {"h": "قواعد لازم تتبعها"},
  {"list": ["لو `Equals` بترجع true، لازم `GetHashCode` تكون متساوية.", "لو `Equals` بترجع false، الـhash ممكن يتساوى (تصادم) وده مسموح.", "الحقول المستخدمة في الاتنين لازم تكون ثابتة بعد الإنشاء.", "`record` بيعمل ده تلقائياً بالقيمة.", "استخدم `HashCode.Combine` لتفادي تكرار بسيط."]},
  {"h": "المشغلين"},
  {"code": "using System;\n\nrecord Lesson(string Title, int Minutes);\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson a = new Lesson(\"الدوال\", 12);\n        Lesson b = new Lesson(\"الدوال\", 12);\n\n        Console.WriteLine(a == b);\n        Console.WriteLine(a.Equals(b));\n        Console.WriteLine(a.GetHashCode() == b.GetHashCode());\n    }\n}", "file": "RecordEquality.cs"},
  {"tip": "لو الكائن مجرد بيانات، استخدم `record` وخد المساواة جاهزة. لو محتاج تتحكم فيها، نفّذ `IEquatable<T>` مع `GetHashCode`."},
  {"warn": "نسيان `GetHashCode` بعد تعديل `Equals` بيسبب سلوك غريب: عنصر موجود في `HashSet` مش بيتلاقى. الاتنين لازم يتغيروا مع بعض."}
 ],
 "quiz": [
  {"q": "إيه قاعدة Equals وGetHashCode؟", "o": ["لو Equals true لازم الـhash متساوي", "مفيش علاقة", "الـhash لازم يكون مختلف دايماً", "Equals مش مهمة"], "a": 0, "why": "لازم يكونوا متوافقين."},
  {"q": "إيه فايدة IEquatable<T>؟", "o": ["مقارنة مكتوبة النوع بدون boxing", "تسريع الترتيب", "تحويل النوع", "إدارة الذاكرة"], "a": 0, "why": "أداء ووضوح."},
  {"q": "إيه اللي بيعمله record للمساواة؟", "o": ["مقارنة بالقيمة تلقائياً", "مقارنة بالمرجع", "لا شيء", "يمنع المقارنة"], "a": 0, "why": "مساواة قيمة جاهزة."}
 ]
},
{
 "id": 35, "phase": "التطبيق", "min": 14, "video": "",
 "title": "الاختبارات: تأكيدات بسيطة قبل المكتبات",
 "blocks": [
  {"p": "الاختبار معناه كود بيتأكد إن كودك بيعمل الصح. قبل أي مكتبة، ابدأ بدوال تأكيد بسيطة توضح الفكرة."},
  {"h": "دالة تأكيد"},
  {"code": "using System;\n\nclass Program\n{\n    static int Add(int a, int b)\n    {\n        return a + b;\n    }\n\n    static void AssertEqual(int expected, int actual, string name)\n    {\n        if (expected != actual)\n        {\n            throw new Exception($\"فشل {name}: متوقع {expected} وطلع {actual}\");\n        }\n\n        Console.WriteLine($\"نجح {name}\");\n    }\n\n    static void Main()\n    {\n        AssertEqual(5, Add(2, 3), \"جمع موجب\");\n        AssertEqual(0, Add(-2, 2), \"جمع سالب\");\n    }\n}", "file": "Asserts.cs"},
  {"p": "الفكرة: اختبار بيفشل بصوت عالي لما النتيجة غلط. أي إطار اختبار بيعمل نفس الحاجة بشكل منظم."},
  {"h": "حالات حدّية"},
  {"code": "using System;\n\nclass Program\n{\n    static double Average(int[] values)\n    {\n        if (values.Length == 0)\n        {\n            throw new ArgumentException(\"المصفوفة فاضية\", nameof(values));\n        }\n\n        int total = 0;\n        foreach (int value in values)\n        {\n            total += value;\n        }\n\n        return (double)total / values.Length;\n    }\n\n    static void Main()\n    {\n        Console.WriteLine(Average(new[] { 10, 20 }));\n\n        try\n        {\n            Average(new int[0]);\n        }\n        catch (ArgumentException ex)\n        {\n            Console.WriteLine($\"متوقع: {ex.Message}\");\n        }\n    }\n}", "file": "EdgeCases.cs"},
  {"h": "إطارات الاختبار في .NET"},
  {"list": ["xUnit: الأشهر، `[Fact]` و`[Theory]`.", "NUnit: `[Test]` و`[TestCase]`.", "MSTest: من مايكروسوفت.", "كلهم بيتنصبوا من NuGet ويشتغلوا بـ`dotnet test`.", "قاعدة: اختبار واحد لسلوك واحد، واسم واضح.", "اختبر الحالة الطبيعية والحدّية والفشل المتوقع."]},
  {"h": "شكل الاختبار"},
  {"code": "using System;\n\nclass Calculator\n{\n    public int Divide(int a, int b)\n    {\n        if (b == 0)\n        {\n            throw new DivideByZeroException();\n        }\n\n        return a / b;\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Calculator calculator = new Calculator();\n\n        Console.WriteLine(calculator.Divide(10, 2));\n\n        try\n        {\n            calculator.Divide(1, 0);\n        }\n        catch (DivideByZeroException)\n        {\n            Console.WriteLine(\"رفض القسمة على صفر\");\n        }\n    }\n}", "file": "CalcTest.cs"},
  {"tip": "اكتب الاختبار قبل ما تصلح الخطأ. الاختبار اللي بيفشل بيوصف المشكلة، واللي بينجح بعدين بيحمي من رجوعها."},
  {"warn": "اختبار بيعتمد على الوقت أو الشبكة أو الملفات بيتفشل بشكل متقطع. اعزل المنطق في دوال نقية واختبرها، وجرّب الشبكة بشكل منفصل."}
 ],
 "quiz": [
  {"q": "إيه فايدة دالة تأكيد؟", "o": ["بتفشل بصوت عالي لما النتيجة غلط", "بتسرع الكود", "بتمنع الاستثناءات", "بتطبع النتائج"], "a": 0, "why": "الكشف المبكر عن الخطأ."},
  {"q": "إيه أشهر إطار اختبار في .NET؟", "o": ["xUnit", "React", "NUnitJS", "Jest"], "a": 0, "why": "xUnit شائع جداً في .NET."},
  {"q": "إيه الحالات اللي لازم تختبرها؟", "o": ["الطبيعية والحدّية والفشل المتوقع", "الطبيعية بس", "الفشل بس", "الحالات الكبيرة بس"], "a": 0, "why": "الحدود هي مكان الأخطاء."}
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
 31: _ex(
  'أنشئ تاريخ بداية، احسب تاريخ نهاية بإضافة يومين و٣ ساعات، اطبع الفرق بالساعات، ونسّق البداية بصيغة yyyy-MM-dd، وجرّب TryParseExact على نص تاريخ.',
  '''using System;
using System.Globalization;

class Program
{
    static void Main()
    {
        DateTime start = new DateTime(2026, 12, 24, 9, 0, 0);
        DateTime end = start.AddDays(2).AddHours(3);

        TimeSpan gap = end - start;
        Console.WriteLine(gap.TotalHours);
        Console.WriteLine(start.ToString("yyyy-MM-dd"));

        if (DateTime.TryParseExact("2026-12-24", "yyyy-MM-dd",
                                  CultureInfo.InvariantCulture,
                                  DateTimeStyles.None, out DateTime parsed))
        {
            Console.WriteLine(parsed.Year);
        }
    }
}''',
  [{'t': 'فيه AddDays وAddHours', 'js': "return /start\\.AddDays\\(2\\)\\.AddHours\\(3\\)/.test(code);"},
   {'t': 'فيه طرح تاريخين لـTimeSpan', 'js': "return /TimeSpan gap = end - start;/.test(code);"},
   {'t': 'فيه TryParseExact', 'js': "return /DateTime\\.TryParseExact\\(/.test(code);"}]),
 32: _ex(
  'استخدم StringBuilder لبناء ٣ أسطر في حلقة بـAppend وAppendLine، بعدها Insert في الأول وReplace، واطبع النص والطول.',
  '''using System;
using System.Text;

class Program
{
    static void Main()
    {
        StringBuilder builder = new StringBuilder();

        for (int i = 1; i <= 3; i++)
        {
            builder.Append("درس ").Append(i).AppendLine();
        }

        builder.Insert(0, "قائمة: ");
        builder.Replace("درس", "الدرس");

        Console.WriteLine(builder.ToString());
        Console.WriteLine(builder.Length);
    }
}''',
  [{'t': 'فيه StringBuilder وAppend', 'js': "return /StringBuilder builder = new StringBuilder\\(\\)/.test(code)&&/builder\\.Append\\(/.test(code);"},
   {'t': 'فيه Insert وReplace', 'js': "return /builder\\.Insert\\(0,/.test(code)&&/builder\\.Replace\\(/.test(code);"},
   {'t': 'فيه ToString وLength', 'js': "return /builder\\.ToString\\(\\)/.test(code)&&/builder\\.Length/.test(code);"}]),
 33: _ex(
  'استخدم Queue لطابور مهام (Enqueue وDequeue وPeek)، وStack لمكدس أرقام (Push وPop)، وLinkedList بإضافة في الأول والآخر، واطبع كل النتائج.',
  '''using System;
using System.Collections.Generic;

class Program
{
    static void Main()
    {
        Queue<string> queue = new Queue<string>();
        queue.Enqueue("HTML");
        queue.Enqueue("CSS");

        Console.WriteLine(queue.Peek());
        Console.WriteLine(queue.Dequeue());

        Stack<int> stack = new Stack<int>();
        stack.Push(1);
        stack.Push(2);
        Console.WriteLine(stack.Pop());

        LinkedList<string> list = new LinkedList<string>();
        list.AddFirst("مقدمة");
        list.AddLast("CSS");
        Console.WriteLine(list.First?.Value);
    }
}''',
  [{'t': 'فيه Queue مع Enqueue/Dequeue', 'js': "return /Queue<string> queue/.test(code)&&/queue\\.Enqueue\\(/.test(code)&&/queue\\.Dequeue\\(\\)/.test(code);"},
   {'t': 'فيه Stack مع Push/Pop', 'js': "return /Stack<int> stack/.test(code)&&/stack\\.Push\\(/.test(code)&&/stack\\.Pop\\(\\)/.test(code);"},
   {'t': 'فيه LinkedList بإضافة في الطرفين', 'js': "return /LinkedList<string> list/.test(code)&&/AddFirst/.test(code)&&/AddLast/.test(code);"}]),
 34: _ex(
  'اعمل فئة Point بتنفذ IEquatable<Point>، وعيد تعريف Equals(object) وGetHashCode بـHashCode.Combine، وأثبت إن نقطتين بنفس القيم متساويتين وبنفس الـhash.',
  '''using System;

class Point : IEquatable<Point>
{
    public Point(int x, int y)
    {
        X = x;
        Y = y;
    }

    public int X { get; }
    public int Y { get; }

    public bool Equals(Point? other)
    {
        return other is not null && X == other.X && Y == other.Y;
    }

    public override bool Equals(object? obj)
    {
        return Equals(obj as Point);
    }

    public override int GetHashCode()
    {
        return HashCode.Combine(X, Y);
    }
}

class Program
{
    static void Main()
    {
        Point a = new Point(1, 2);
        Point b = new Point(1, 2);

        Console.WriteLine(a.Equals(b));
        Console.WriteLine(a.GetHashCode() == b.GetHashCode());
    }
}''',
  [{'t': 'فيه IEquatable<Point>', 'js': "return /class Point : IEquatable<Point>/.test(code);"},
   {'t': 'فيه override لـEquals(object)', 'js': "return /public override bool Equals\\(object\\? obj\\)/.test(code);"},
   {'t': 'فيه GetHashCode بـHashCode.Combine', 'js': "return /HashCode\\.Combine\\(X, Y\\)/.test(code);"}]),
 35: _ex(
  'اكتب دالة Add ودالة AssertEqual بترمي استثناء عند الفشل، واكتب اختبارين: واحد ينجح وواحد للحالة الحدّية (مصفوفة فاضية) باستخدام try/catch.',
  '''using System;

class Program
{
    static int Add(int a, int b)
    {
        return a + b;
    }

    static void AssertEqual(int expected, int actual, string name)
    {
        if (expected != actual)
        {
            throw new Exception($"فشل {name}: متوقع {expected} وطلع {actual}");
        }

        Console.WriteLine($"نجح {name}");
    }

    static double Average(int[] values)
    {
        if (values.Length == 0)
        {
            throw new ArgumentException("المصفوفة فاضية", nameof(values));
        }

        int total = 0;
        foreach (int value in values)
        {
            total += value;
        }

        return (double)total / values.Length;
    }

    static void Main()
    {
        AssertEqual(5, Add(2, 3), "جمع موجب");

        try
        {
            Average(new int[0]);
        }
        catch (ArgumentException ex)
        {
            Console.WriteLine($"متوقع: {ex.Message}");
        }
    }
}''',
  [{'t': 'فيه AssertEqual', 'js': "return /static void AssertEqual\\(int expected, int actual, string name\\)/.test(code);"},
   {'t': 'بترمي عند الفشل', 'js': "return /throw new Exception\\(\\$\\\"فشل/.test(code);"},
   {'t': 'فيه اختبار حالة حدّية بـtry/catch', 'js': "return /Average\\(new int\\[0\\]\\)/.test(code)&&/catch \\(ArgumentException/.test(code);"}]),
}
