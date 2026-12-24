# -*- coding: utf-8 -*-
# كورس C# — الدروس 26 إلى 30

LESSONS = [
{
 "id": 26, "phase": "المتقدم", "min": 14, "video": "",
 "title": "Generics: كود لكل الأنواع",
 "blocks": [
  {"p": "الـgeneric بيخليك تكتب فئة أو دالة مرة واحدة وتستخدمها مع أي نوع، والمترجم بيفحص الأنواع. نفس فكرة القوالب في C++."},
  {"h": "دالة عامة"},
  {"code": "using System;\n\nclass Program\n{\n    static T Max<T>(T a, T b) where T : IComparable<T>\n    {\n        return a.CompareTo(b) > 0 ? a : b;\n    }\n\n    static void Main()\n    {\n        Console.WriteLine(Max(3, 7));\n        Console.WriteLine(Max(\"abc\", \"abd\"));\n    }\n}", "file": "GenericMethod.cs"},
  {"p": "`where T : IComparable<T>` قيد بيضمن إن `T` فيه `CompareTo`. بدون القيد المترجم مش هيعرف يقارن."},
  {"h": "فئة عامة"},
  {"code": "using System;\n\nclass Box<T>\n{\n    public Box(T value)\n    {\n        Value = value;\n    }\n\n    public T Value { get; }\n\n    public override string ToString()\n    {\n        return $\"Box({Value})\";\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Box<int> number = new Box<int>(5);\n        Box<string> text = new Box<string>(\"C#\");\n\n        Console.WriteLine(number);\n        Console.WriteLine(text);\n    }\n}", "file": "GenericClass.cs"},
  {"h": "القواعد الشائعة"},
  {"list": ["`where T : class` نوع مرجعي.", "`where T : struct` نوع قيمي.", "`where T : new()` لازم يكون فيه constructor بدون معاملات.", "`where T : IComparable<T>` لازم ينفذ الإنترفيس.", "ممكن أكتر من قيد على نفس النوع."]},
  {"h": "مقارنة مع object"},
  {"code": "using System;\nusing System.Collections.Generic;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> numbers = new List<int> { 3, 1, 2 };\n        numbers.Sort();\n\n        List<string> names = new List<string> { \"CSS\", \"HTML\" };\n        names.Sort();\n\n        Console.WriteLine(string.Join(\",\", numbers));\n        Console.WriteLine(string.Join(\",\", names));\n    }\n}", "file": "ListGeneric.cs"},
  {"p": "`List<T>` نفسها generic: نفس الكود بيخدم `int` و`string` بأمان أنواع كامل، بدون تحويل لـ`object` وبدون تكلفة boxing."},
  {"tip": "استخدم generic كل ما تلاقي نفس المنطق بيتكرر على أكتر من نوع. وابدأ بأضيق قيد ممكن، مش `object`."},
  {"warn": "الـgeneric مش بيشتغل مع كل حاجة: لو محتاج تعمل `new T()` لازم قيد `new()`. ولو محتاج عملية معينة، لازم قيد يضمنها."}
 ],
 "quiz": [
  {"q": "إيه فايدة where T : IComparable<T>؟", "o": ["بيضمن إن النوع فيه CompareTo", "بيحوّل النوع لنص", "بيسرع الكود", "بيمنع الإنشاء"], "a": 0, "why": "قيد ضروري للمقارنة."},
  {"q": "إيه ميزة List<int> عن ArrayList؟", "o": ["أمان أنواع بدون تحويل وboxing", "أسرع في الترجمة", "بتقبل null بس", "أقل ذاكرة دايماً"], "a": 0, "why": "الـgeneric بيوفر الفحص والتكلفة."},
  {"q": "إيه معنى where T : new()؟", "o": ["لازم constructor بدون معاملات", "لازم نوع قيمي", "لازم إنترفيس", "لازم نوع مرجعي"], "a": 0, "why": "شرط لإنشاء نسخة."}
 ]
},
{
 "id": 27, "phase": "المتقدم", "min": 14, "video": "",
 "title": "Delegates والأحداث (events)",
 "blocks": [
  {"p": "الـdelegate نوع بيمثل إشارة لدالة. الـevent هو delegate محمي: الفئة بتنشر الحدث، وغيرها بيشترك فيه."},
  {"h": "delegate"},
  {"code": "using System;\n\ndelegate int Operation(int a, int b);\n\nclass Program\n{\n    static int Add(int a, int b)\n    {\n        return a + b;\n    }\n\n    static void Main()\n    {\n        Operation op = Add;\n\n        Console.WriteLine(op(2, 3));\n\n        op = (a, b) => a * b;\n        Console.WriteLine(op(2, 3));\n    }\n}", "file": "Delegate.cs"},
  {"p": "المتغير `op` بيشير لدالة، وتقدر تغيّره وقت التشغيل. ده أساس الـcallbacks والـevents."},
  {"h": "event"},
  {"code": "using System;\n\ndelegate void Notifier(string message);\n\nclass Publisher\n{\n    public event Notifier? OnPublish;\n\n    public void Publish(string message)\n    {\n        OnPublish?.Invoke(message);\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Publisher publisher = new Publisher();\n\n        publisher.OnPublish += message => Console.WriteLine($\"سجل: {message}\");\n        publisher.OnPublish += message => Console.WriteLine($\"إشعار: {message}\");\n\n        publisher.Publish(\"درس جديد\");\n    }\n}", "file": "Events.cs"},
  {"p": "`+=` بتشترك، و`-=` بتلغي الاشتراك. `?.Invoke` بتتأكد إن فيه مشتركين قبل النداء. الحدث مقفول: بره الفئة تقدر تشترك بس، مش تطلقه."},
  {"h": "EventHandler"},
  {"code": "using System;\n\nclass LessonFinishedEventArgs : EventArgs\n{\n    public LessonFinishedEventArgs(string title)\n    {\n        Title = title;\n    }\n\n    public string Title { get; }\n}\n\nclass Course\n{\n    public event EventHandler<LessonFinishedEventArgs>? LessonFinished;\n\n    public void Finish(string title)\n    {\n        LessonFinished?.Invoke(this, new LessonFinishedEventArgs(title));\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Course course = new Course();\n        course.LessonFinished += (sender, args) => Console.WriteLine($\"خلص: {args.Title}\");\n\n        course.Finish(\"المتغيرات\");\n    }\n}", "file": "EventArgs.cs"},
  {"p": "النمط الرسمي في .NET: `EventHandler<T>` مع `EventArgs`. الفئة المستقبلة بتاخد `sender` و`args`."},
  {"h": "قواعد"},
  {"list": ["الحدث مينفعش يتنادى من بره الفئة.", "الاشتراك بـ`+=` والإلغاء بـ`-=`.", "الاشتراك بدون إلغاء في كائنات طويلة العمر = تسريب ذاكرة.", "متستخدمش event لمجرد استدعاء دالة داخلية؛ استخدم معامل delegate أو واجهة."]},
  {"tip": "لو محتاج إشعار من طبقة داخلية لطبقة أعلى، الحدث أنضف من تمرير مراجع. لكن لو الاتجاه واحد ومحدد، دالة بسيطة تكفي."},
  {"warn": "الحدث اللي بيتسجل ومش بيتشال بيمسك مرجع للكائن المشترك، فبيمنع جمع القمامة. الغِ الاشتراك في نهاية العمر (`Dispose`)."}
 ],
 "quiz": [
  {"q": "إيه الـdelegate؟", "o": ["نوع بيمثل إشارة لدالة", "فئة مجردة", "إنترفيس", "حقل ثابت"], "a": 0, "why": "بيمرر الدوال كقيم."},
  {"q": "إيه فايدة event عن delegate عادي؟", "o": ["بيسمح بالاشتراك من بره ويمنع الإطلاق", "أسرع", "بيمنع null", "بيحول النوع"], "a": 0, "why": "بيحمي نقطة الإطلاق."},
  {"q": "إيه اللي بيلغي الاشتراك في حدث؟", "o": ["-=", "++", "--", "reset"], "a": 0, "why": "الإلغاء بيتم بالمعامل -="}
 ]
},
{
 "id": 28, "phase": "المتقدم", "min": 13, "video": "",
 "title": "Lambdas وFunc وAction",
 "blocks": [
  {"p": "الـlambda دالة قصيرة بدون اسم. في C# ليها أنواع جاهزة: `Func` لما فيه إرجاع، و`Action` لما مفيش إرجاع."},
  {"h": "الصيغة"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Func<int, int, int> add = (a, b) => a + b;\n        Action<string> log = message => Console.WriteLine(message);\n\n        Console.WriteLine(add(2, 3));\n        log(\"تم\");\n    }\n}", "file": "Lambdas.cs"},
  {"p": "`Func<...>` آخر نوع فيها هو نوع الإرجاع. `Action<...>` كل الأنواع مدخلات وترجع `void`."},
  {"h": "مع LINQ"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Program\n{\n    static void Main()\n    {\n        List<int> numbers = new List<int> { 1, 2, 3, 4, 5, 6 };\n\n        Predicate<int> isEven = value => value % 2 == 0;\n\n        List<int> evens = numbers.Where(n => isEven(n)).ToList();\n        int doubledTotal = numbers.Select(n => n * 2).Sum();\n\n        Console.WriteLine(string.Join(\",\", evens));\n        Console.WriteLine(doubledTotal);\n    }\n}", "file": "LambdaLinq.cs"},
  {"h": "الإغلاق (closure)"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int bonus = 10;\n        Func<int, int> withBonus = value => value + bonus;\n\n        bonus = 20;\n\n        Console.WriteLine(withBonus(5));\n    }\n}", "file": "Closure.cs"},
  {"p": "الـlambda بتلتقط المتغير من النطاق المحيط، وبتشوف قيمته وقت التنفيذ مش وقت التعريف. النتيجة هنا ٢٥ مش ١٥."},
  {"h": "أنواع مساعدة"},
  {"list": ["`Func<T>` دالة بترجع قيمة.", "`Action<T>` دالة بدون إرجاع.", "`Predicate<T>` دالة بترجع bool.", "`Comparison<T>` دالة مقارنة للترتيب.", "`Expression<Func<T>>` شجرة تعبير (تستخدمها مكتبات زي EF)."]},
  {"tip": "استخدم lambda قصيرة في مكانها. لو بقت أطول من سطرين أو مستخدمة في مكانين، حوّلها دالة باسم واضح."},
  {"warn": "الالتقاط في حلقة بياخد المتغير نفسه مش نسخته. لو بتسجل lambdas في حلقة، خد نسخة محلية لكل دورة."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين Func وAction؟", "o": ["Func بترجع قيمة وAction بدون إرجاع", "Action أسرع", "Func للأنواع النصية", "مفيش فرق"], "a": 0, "why": "الإرجاع هو الفرق."},
  {"q": "إيه اللي بتشوفه الـlambda من المتغيرات الخارجية؟", "o": ["قيمتها وقت التنفيذ", "قيمتها وقت التعريف", "لا شيء", "نسخة ثابتة من أول قيمة"], "a": 0, "why": "الالتقاط بالمرجع للمتغير."},
  {"q": "إيه نوع Predicate<T>؟", "o": ["دالة بترجع bool", "دالة بترجع T", "إجراء بدون إرجاع", "نوع بيانات"], "a": 0, "why": "للفحص المنطقي."}
 ]
},
{
 "id": 29, "phase": "المتقدم", "min": 14, "video": "",
 "title": "pattern matching: فحص ذكي للأنواع",
 "blocks": [
  {"p": "pattern matching بتخليك تفحص النوع والقيمة والشكل في تعبير واحد، بدل سلسلة `if` مع تحويلات."},
  {"h": "is مع متغير"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        object value = 42;\n\n        if (value is int number)\n        {\n            Console.WriteLine(number * 2);\n        }\n\n        if (value is not string)\n        {\n            Console.WriteLine(\"مش نص\");\n        }\n    }\n}", "file": "IsPattern.cs"},
  {"p": "`is int number` بيفحص النوع وبيسند المتغير في نفس الخطوة. `is not` بيلغي الفحص بوضوح."},
  {"h": "switch مع أنماط"},
  {"code": "using System;\n\nclass Program\n{\n    static string Describe(object value)\n    {\n        return value switch\n        {\n            int n when n > 0 => $\"عدد موجب {n}\",\n            int n => $\"عدد {n}\",\n            string s when s.Length > 0 => $\"نص بطول {s.Length}\",\n            null => \"مفيش قيمة\",\n            _ => \"نوع تاني\"\n        };\n    }\n\n    static void Main()\n    {\n        Console.WriteLine(Describe(5));\n        Console.WriteLine(Describe(-2));\n        Console.WriteLine(Describe(\"C#\"));\n    }\n}", "file": "SwitchPattern.cs"},
  {"p": "`when` بتضيف شرط على النمط. الترتيب مهم: الأخص الأول، و`_` آخر واحد."},
  {"h": "أنماط الخصائص"},
  {"code": "using System;\n\nclass Lesson\n{\n    public string Title { get; set; } = \"\";\n    public int Minutes { get; set; }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson lesson = new Lesson { Title = \"الدوال\", Minutes = 12 };\n\n        if (lesson is { Minutes: > 10, Title.Length: > 0 })\n        {\n            Console.WriteLine($\"درس طويل: {lesson.Title}\");\n        }\n    }\n}", "file": "PropertyPattern.cs"},
  {"list": ["نمط النوع: `is int n`.", "نمط القيمة: `is 42`.", "نمط الخصائص: `is { Minutes: > 10 }`.", "نمط القوائم: `is [1, 2, ..]` للمصفوفات.", "`when` لشرط إضافي على النمط."]},
  {"tip": "`switch` مع أنماط بيحول سلسلة if الطويلة لجدول واضح، والمترجم بيساعدك تلقط الحالات الناقصة."},
  {"warn": "ترتيب الأنماط مهم: نمط عام قبل نمط أخص بيخلي الأخص غير قابل للوصول، وده خطأ ترجمة في C#."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله is int number؟", "o": ["بيفحص النوع وبيسند المتغير", "بيحول النوع بس", "بيقارن القيمة", "بينشئ كائن"], "a": 0, "why": "فحص وإسناد في خطوة."},
  {"q": "إيه وظيفة when في النمط؟", "o": ["شرط إضافي على النمط", "حلقة", "تحويل نوع", "إلغاء"], "a": 0, "why": "بتضيف قيد على المطابقة."},
  {"q": "فين مكان النمط العام _؟", "o": ["آخر واحد", "أول واحد", "في النص", "مش مهم"], "a": 0, "why": "لو جه الأول يخفي اللي بعده."}
 ]
},
{
 "id": 30, "phase": "التطبيق", "min": 14, "video": "",
 "title": "IDisposable وusing: تنظيف مضمون",
 "blocks": [
  {"p": "الملفات والاتصالات والمقابض موارد لازم تتقفل. `IDisposable` + `using` بتضمن التنظيف حتى لو حصل استثناء."},
  {"h": "فئة بتنظف نفسها"},
  {"code": "using System;\nusing System.IO;\n\nclass TempFile : IDisposable\n{\n    private readonly string _path;\n\n    public TempFile(string path)\n    {\n        _path = path;\n        File.WriteAllText(_path, \"بيانات\");\n    }\n\n    public string Read()\n    {\n        return File.ReadAllText(_path);\n    }\n\n    public void Dispose()\n    {\n        if (File.Exists(_path))\n        {\n            File.Delete(_path);\n        }\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        using (TempFile file = new TempFile(\"temp.txt\"))\n        {\n            Console.WriteLine(file.Read());\n        }\n    }\n}", "file": "Disposable.cs"},
  {"p": "`using` بتنادي `Dispose()` في آخر البلوك مهما حصل. الفئة اللي بتملك مورد لازم تنفذ `IDisposable`."},
  {"h": "using declaration"},
  {"code": "using System;\nusing System.IO;\n\nclass Program\n{\n    static void Main()\n    {\n        using StreamWriter writer = new StreamWriter(\"out.txt\");\n        writer.WriteLine(\"سطر\");\n\n        Console.WriteLine(\"اتكتب\");\n    }\n}", "file": "UsingDecl.cs"},
  {"p": "`using` بدون بلوك بتنظف في آخر نطاق الدالة. أقصر وأوضح لما يكون المورد واحد."},
  {"h": "النمط الكامل"},
  {"code": "using System;\n\nclass Resource : IDisposable\n{\n    private bool _disposed;\n\n    public void Use()\n    {\n        if (_disposed)\n        {\n            throw new ObjectDisposedException(nameof(Resource));\n        }\n    }\n\n    public void Dispose()\n    {\n        if (_disposed)\n        {\n            return;\n        }\n\n        _disposed = true;\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        using Resource resource = new Resource();\n        resource.Use();\n\n        Console.WriteLine(\"خلص\");\n    }\n}", "file": "FullPattern.cs"},
  {"list": ["`Dispose` لازم تكون آمنة لو اتنادت أكتر من مرة.", "استخدم علم `_disposed` للحماية.", "الأنواع المُدارة بتتقفل جواها؛ الأنواع غير المُدارة تحتاج `SafeHandle`.", "متعتمدش على الـfinalizer؛ `using` أسرع وأوضح.", "لو الفئة فيها `Dispose`، استخدمها في `using` دايماً."]},
  {"tip": "أي فئة بتمسك مورد (ملف، اتصال، قفل) لازم تنفذ `IDisposable`. اللي بيستخدمها يكتبها في `using`."},
  {"warn": "استخدام كائن بعد `Dispose` سلوك غير صالح. ارمي `ObjectDisposedException` عشان تمسك الخطأ بدري زي المثال."}
 ],
 "quiz": [
  {"q": "إيه اللي بتضمنه using؟", "o": ["نداء Dispose حتى لو حصل استثناء", "سرعة الكود", "منع null", "تحويل النوع"], "a": 0, "why": "تنظيف مضمون."},
  {"q": "إيه اللي لازم تعمله Dispose؟", "o": ["تكون آمنة لو اتنادت أكتر من مرة", "ترمي دايماً", "تنشئ نسخة", "ترجع قيمة"], "a": 0, "why": "التنظيف لازم يكون idempotent."},
  {"q": "إيه نوع الخطأ لو استخدمت كائن بعد Dispose؟", "o": ["ObjectDisposedException", "NullReferenceException", "InvalidCastException", "مفيش خطأ"], "a": 0, "why": "النمط القياسي للكشف."}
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
 26: _ex(
  'اعمل فئة عامة Box<T> بخاصية Value وconstructor، ودالة عامة Max<T> بقيد IComparable<T>، واستخدمهم مع int ومع string.',
  '''using System;

class Box<T>
{
    public Box(T value)
    {
        Value = value;
    }

    public T Value { get; }
}

class Program
{
    static T Max<T>(T a, T b) where T : IComparable<T>
    {
        return a.CompareTo(b) > 0 ? a : b;
    }

    static void Main()
    {
        Box<int> number = new Box<int>(5);
        Box<string> text = new Box<string>("C#");

        Console.WriteLine($"{number.Value} {text.Value}");
        Console.WriteLine(Max(3, 7));
        Console.WriteLine(Max("abc", "abd"));
    }
}''',
  [{'t': 'فيه class Box<T>', 'js': "return /class Box<T>/.test(code);"},
   {'t': 'فيه قيد IComparable', 'js': "return /where T : IComparable<T>/.test(code);"},
   {'t': 'مستخدم مع int وstring', 'js': "return /Box<int>/.test(code)&&/Box<string>/.test(code);"}]),
 27: _ex(
  'اعمل delegate Notifier، وفئة Publisher فيها event OnPublish ودالة Publish، واشترك في الحدث بمشتركين اتنين واطلع رسالتين.',
  '''using System;

delegate void Notifier(string message);

class Publisher
{
    public event Notifier? OnPublish;

    public void Publish(string message)
    {
        OnPublish?.Invoke(message);
    }
}

class Program
{
    static void Main()
    {
        Publisher publisher = new Publisher();

        publisher.OnPublish += message => Console.WriteLine($"سجل: {message}");
        publisher.OnPublish += message => Console.WriteLine($"إشعار: {message}");

        publisher.Publish("درس جديد");
    }
}''',
  [{'t': 'فيه delegate Notifier', 'js': "return /delegate void Notifier\\(string message\\)/.test(code);"},
   {'t': 'فيه event وInvoke', 'js': "return /public event Notifier\\? OnPublish;/.test(code)&&/OnPublish\\?\\.Invoke\\(message\\)/.test(code);"},
   {'t': 'فيه اشتراك بـ+=', 'js': "return /publisher\\.OnPublish \\+=/.test(code);"}]),
 28: _ex(
  'استخدم Func لجمع رقمين، وAction للطباعة، وPredicate لفلترة أرقام زوجية من قائمة بـWhere، واطبع النتائج.',
  '''using System;
using System.Collections.Generic;
using System.Linq;

class Program
{
    static void Main()
    {
        Func<int, int, int> add = (a, b) => a + b;
        Action<string> log = message => Console.WriteLine(message);
        Predicate<int> isEven = value => value % 2 == 0;

        List<int> numbers = new List<int> { 1, 2, 3, 4 };
        List<int> evens = numbers.Where(n => isEven(n)).ToList();

        log($"المجموع {add(2, 3)}");
        Console.WriteLine(string.Join(",", evens));
    }
}''',
  [{'t': 'فيه Func وAction', 'js': "return /Func<int, int, int> add/.test(code)&&/Action<string> log/.test(code);"},
   {'t': 'فيه Predicate مع Where', 'js': "return /Predicate<int> isEven/.test(code)&&/numbers\\.Where\\(n => isEven\\(n\\)\\)/.test(code);"},
   {'t': 'فيه استخدام الإجراء', 'js': "return /log\\(\\$\\\"المجموع/.test(code);"}]),
 29: _ex(
  'اكتب دالة Describe بتاخد object وترجع وصف بـswitch تعبير: عدد موجب، عدد، نص، null، ونوع تاني، واستخدم when في حالة العدد الموجب.',
  '''using System;

class Program
{
    static string Describe(object value)
    {
        return value switch
        {
            int n when n > 0 => $"عدد موجب {n}",
            int n => $"عدد {n}",
            string s when s.Length > 0 => $"نص بطول {s.Length}",
            null => "مفيش قيمة",
            _ => "نوع تاني"
        };
    }

    static void Main()
    {
        Console.WriteLine(Describe(5));
        Console.WriteLine(Describe(-2));
        Console.WriteLine(Describe("C#"));
    }
}''',
  [{'t': 'فيه switch تعبير على object', 'js': "return /return value switch/.test(code);"},
   {'t': 'فيه when', 'js': "return /int n when n > 0/.test(code);"},
   {'t': 'فيه null و_', 'js': "return /null => \\\"مفيش قيمة\\\"/.test(code)&&/_ => \\\"نوع تاني\\\"/.test(code);"}]),
 30: _ex(
  'اعمل فئة بتنفذ IDisposable بتحرر مورد في Dispose وتحمي نفسها بعلم _disposed، واستخدمها في using بلوك، وفي using declaration.',
  '''using System;

class Resource : IDisposable
{
    private bool _disposed;

    public void Use()
    {
        if (_disposed)
        {
            throw new ObjectDisposedException(nameof(Resource));
        }
    }

    public void Dispose()
    {
        if (_disposed)
        {
            return;
        }

        _disposed = true;
    }
}

class Program
{
    static void Main()
    {
        using (Resource first = new Resource())
        {
            first.Use();
        }

        using Resource second = new Resource();
        second.Use();
    }
}''',
  [{'t': 'فيه IDisposable وDispose', 'js': "return /class Resource : IDisposable/.test(code)&&/public void Dispose\\(\\)/.test(code);"},
   {'t': 'فيه حماية _disposed', 'js': "return /private bool _disposed;/.test(code)&&/if \\(_disposed\\)/.test(code);"},
   {'t': 'فيه using بلوك وusing declaration', 'js': "return /using \\(Resource first/.test(code)&&/using Resource second/.test(code);"}]),
}
