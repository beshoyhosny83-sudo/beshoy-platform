# -*- coding: utf-8 -*-
# كورس C# — الدروس 11 إلى 15

LESSONS = [
{
 "id": 11, "phase": "الكائنات", "min": 14, "video": "",
 "title": "الفئات والخصائص (properties)",
 "blocks": [
  {"p": "الفئة بتجمع بيانات (حقول) وسلوك (دوال) في نوع واحد. الخصائص (properties) هي الطريقة الرسمية في C# لعرض البيانات بشكل آمن."},
  {"h": "فئة بسيطة"},
  {"code": "using System;\n\nclass Lesson\n{\n    public string Title { get; set; } = \"\";\n    public int Minutes { get; set; }\n\n    public string Summary => $\"{Title} ({Minutes} دقيقة)\";\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson lesson = new Lesson { Title = \"المتغيرات\", Minutes = 12 };\n\n        Console.WriteLine(lesson.Summary);\n    }\n}", "file": "Lesson.cs"},
  {"p": "`{ get; set; }` خاصية تلقائية: المترجم بينشئ الحقل المخفي. `=>` خاصية محسوبة بترجع تعبير بدون تخزين."},
  {"h": "خصائص بتحكم"},
  {"code": "using System;\n\nclass Student\n{\n    private int _score;\n\n    public int Score\n    {\n        get { return _score; }\n        set\n        {\n            if (value < 0 || value > 100)\n            {\n                throw new ArgumentOutOfRangeException(nameof(value));\n            }\n\n            _score = value;\n        }\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Student student = new Student();\n        student.Score = 85;\n\n        Console.WriteLine(student.Score);\n    }\n}", "file": "Validated.cs"},
  {"p": "`value` هو القيمة الجاية من النداء. التحقق في الـ`set` بيمنع أي قيمة غلط تدخل الكائن من أي مكان."},
  {"h": "أنواع الوصول"},
  {"list": ["`get` بس: للقراءة فقط من بره.", "`set` بس: للكتابة فقط (نادر).", "`private set`: الكلاس بيعدّل، بره يقرا بس.", "`init`: بيتحط مرة واحدة وقت الإنشاء (C# 9).", "`required`: لازم يتحط وقت الإنشاء (C# 11)."]},
  {"code": "using System;\n\nclass Course\n{\n    public string Name { get; init; } = \"\";\n    public int Lessons { get; private set; }\n\n    public void AddLessons(int count)\n    {\n        Lessons += count;\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Course course = new Course { Name = \"C#\" };\n        course.AddLessons(5);\n\n        Console.WriteLine($\"{course.Name}: {course.Lessons}\");\n    }\n}", "file": "Access.cs"},
  {"h": "الحقول مقابل الخصائص"},
  {"list": ["الحقل `public` بيكشف التخزين الداخلي ومينفعش تتحكم فيه.", "الخاصية بتسمح بتحقق لاحق وتغيير التخزين بدون كسر الكود.", "القاعدة: خاصية `public`، وحقل `private`.", "الحقل بيستخدم `_camelCase` والخاصية `PascalCase`."]},
  {"tip": "ابدأ بالخصائص التلقائية `{ get; set; }`. أضف تحقق لما تحتاجه، مش من أول سطر، عشان متعقّدش الكود من غير سبب."},
  {"warn": "`public` على كل حاجة معناه إن أي كود بيقدر يخرّب حالة الكائن. اكشف أقل قدر ممكن."}
 ],
 "quiz": [
  {"q": "إيه فايدة الخاصية بدل الحقل العام؟", "o": ["بتسمح بالتحقق وتغيير التخزين بدون كسر الكود", "بتسرع البرنامج", "بتقلل عدد الملفات", "بتمنع الإنشاء"], "a": 0, "why": "التحكم في القراءة والكتابة."},
  {"q": "إيه معنى private set؟", "o": ["الكتابة من جوه الفئة بس", "القراءة من جوه بس", "ممنوعة تماماً", "متاحة من أي مكان"], "a": 0, "why": "بره الفئة قراءة فقط."},
  {"q": "إيه اللي بتمثله value في set؟", "o": ["القيمة الجاية من النداء", "قيمة افتراضية", "نتيجة الدالة", "اسم الحقل"], "a": 0, "why": "الكلمة المفتاحية للقيمة المسندة."}
 ]
},
{
 "id": 12, "phase": "الكائنات", "min": 14, "video": "",
 "title": "الـconstructor والـstatic",
 "blocks": [
  {"p": "الـconstructor دالة بتتنادى وقت إنشاء الكائن وبتهيّئه. `static` معناها إن العضو تابع للنوع نفسه مش لكائن معين."},
  {"h": "constructor"},
  {"code": "using System;\n\nclass Lesson\n{\n    public Lesson(string title, int minutes)\n    {\n        Title = title;\n        Minutes = minutes;\n    }\n\n    public string Title { get; }\n    public int Minutes { get; }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson lesson = new Lesson(\"الدوال\", 12);\n\n        Console.WriteLine($\"{lesson.Title} {lesson.Minutes}\");\n    }\n}", "file": "Ctor.cs"},
  {"p": "لو كتبت constructor بنفسك، المترجم مبيضيفش الافتراضي. لو محتاج الاتنين، اكتب `public Lesson() { }` بنفسك."},
  {"h": "أعضاء static"},
  {"code": "using System;\n\nclass Counter\n{\n    public static int Created { get; private set; }\n\n    public Counter()\n    {\n        Created++;\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Counter a = new Counter();\n        Counter b = new Counter();\n\n        Console.WriteLine(Counter.Created);\n    }\n}", "file": "Static.cs"},
  {"p": "`Created` مشترك بين كل الكائنات، وبيتقرا من النوع نفسه: `Counter.Created`. الأعضاء الـstatic مش بتشوف `this`."},
  {"h": "readonly وconst"},
  {"code": "using System;\n\nclass Config\n{\n    public const int MaxLessons = 40;\n    public readonly DateTime StartedAt;\n\n    public Config()\n    {\n        StartedAt = DateTime.Now;\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Config config = new Config();\n\n        Console.WriteLine($\"{Config.MaxLessons} {config.StartedAt.Year}\");\n    }\n}", "file": "Readonly.cs"},
  {"list": ["`const`: قيمة ثابتة وقت الترجمة، بتتحط في النوع نفسه.", "`readonly`: بتتحط في التعريف أو الـconstructor وبعدها ثابتة.", "`static readonly`: قيمة واحدة لكل البرنامج بتتحسب وقت التشغيل."]},
  {"h": "ترتيب التهيئة"},
  {"list": ["الحقول الـstatic بتتهيّأ أولاً.", "بعدها الـstatic constructor (مرة واحدة).", "بعدها حقول الكائن.", "بعدها constructor الكائن.", "متستخدمش كائن جوه constructor قبل ما يتهيّأ بالكامل."]},
  {"tip": "خلي الـconstructor ياخد كل البيانات المطلوبة كمعاملات. كده مستحيل ينشئ كائن ناقص."},
  {"warn": "الـstatic constructor بيشتغل مرة واحدة وبشكل غير متزامن مع أول استخدام، فمتخليش فيه شغل طويل أو معتمد على ترتيب معقد."}
 ],
 "quiz": [
  {"q": "إيه اللي بيميز العضو static؟", "o": ["تابع للنوع مش لكائن", "بيتحذف تلقائياً", "بيبقى const", "بيشتغل في thread واحد"], "a": 0, "why": "مشترك بين كل الكائنات."},
  {"q": "إيه الفرق بين const وreadonly؟", "o": ["const وقت الترجمة، وreadonly بتتحط وقت التشغيل", "مفيش فرق", "readonly أسرع", "const للفئات بس"], "a": 0, "why": "توقيت تحديد القيمة."},
  {"q": "لو كتبت constructor بمعاملات، إيه اللي بيحصل للافتراضي؟", "o": ["مش بيتضاف تلقائياً", "بيتضاف", "بيتحول لـstatic", "بيتجاهل"], "a": 0, "why": "لازم تكتبه بنفسك لو محتاجه."}
 ]
},
{
 "id": 13, "phase": "الكائنات", "min": 14, "video": "",
 "title": "الوراثة وvirtual وoverride",
 "blocks": [
  {"p": "الوراثة بتخلي فئة توسّع فئة تانية: بترث أعضائها وتضيف أو تعدّل سلوك. C# بتسمح بوراثة فئة واحدة بس."},
  {"h": "فئة مشتقة"},
  {"code": "using System;\n\nclass Lesson\n{\n    public Lesson(string title)\n    {\n        Title = title;\n    }\n\n    public string Title { get; }\n\n    public virtual string Kind()\n    {\n        return \"درس\";\n    }\n}\n\nclass VideoLesson : Lesson\n{\n    public VideoLesson(string title, int minutes) : base(title)\n    {\n        Minutes = minutes;\n    }\n\n    public int Minutes { get; }\n\n    public override string Kind()\n    {\n        return $\"فيديو ({Minutes} دقيقة)\";\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson a = new Lesson(\"المتغيرات\");\n        Lesson b = new VideoLesson(\"الدوال\", 9);\n\n        Console.WriteLine(a.Kind());\n        Console.WriteLine(b.Kind());\n    }\n}", "file": "Inherit.cs"},
  {"p": "`base(title)` بتنادي constructor الأب. `virtual` بتسمح بإعادة التعريف، و`override` في الابن بتنفذها. النداء بيتحدد حسب النوع الفعلي وقت التشغيل."},
  {"h": "base وnew"},
  {"code": "using System;\n\nclass Lesson\n{\n    public virtual string Kind()\n    {\n        return \"درس\";\n    }\n}\n\nclass VideoLesson : Lesson\n{\n    public override string Kind()\n    {\n        return $\"{base.Kind()} فيديو\";\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Console.WriteLine(new VideoLesson().Kind());\n    }\n}", "file": "Base.cs"},
  {"p": "`base.Kind()` بتنادي نسخة الأب. `new` بتخفي العضو بدل ما تعيد تعريفه، وهي غالباً غلط مقصود لأنها بتكسر تعدد الأشكال."},
  {"h": "قواعد مهمة"},
  {"list": ["الوراثة بتبقى `class Child : Parent`.", "`override` لازم يكون فيه `virtual` أو `abstract` في الأب.", "الـconstructor مش بيتورّث؛ بتستخدم `base(...)`.", "`sealed` بتمنع الوراثة من الفئة أو من الطريقة.", "`object` هي جذر كل الفئات في C#."]},
  {"h": "الاستخدام الصح"},
  {"p": "الوراثة مناسبة لما يكون فيه علاقة «هو نوع من» فعلاً. لو العلاقة «بيستخدم» أو «فيه»، استخدم التكوين (composition) بحقل جوه الفئة."},
  {"tip": "قبل ما تورّث، اسأل: هل الفئة الابنة نوع خاص من الأب فعلاً؟ لو الإجابة مش واضحة، التكوين أأمن."},
  {"warn": "الوراثة العميقة (٣ مستويات وأكتر) بتصعّب التتبع. فضّل التكوين والإنترفيسز على سلاسل وراثة طويلة."}
 ],
 "quiz": [
  {"q": "إيه اللي بيسمح بإعادة تعريف دالة في C#؟", "o": ["virtual في الأب وoverride في الابن", "static", "new بس", "sealed"], "a": 0, "why": "الاتنين لازم يكونوا موجودين."},
  {"q": "إيه وظيفة base()؟", "o": ["نداء constructor الأب", "إنشاء كائن جديد", "حذف الكائن", "تحويل النوع"], "a": 0, "why": "بتمرر التهيئة للأب."},
  {"q": "إيه اللي بتعمله sealed؟", "o": ["بتمنع الوراثة أو إعادة التعريف", "بتخلي الفئة static", "بتسرع الكود", "بتخفي العضو"], "a": 0, "why": "بتقفل التوسيع."}
 ]
},
{
 "id": 14, "phase": "الكائنات", "min": 15, "video": "",
 "title": "الفئات المجردة والإنترفيسز",
 "blocks": [
  {"p": "الفئة المجردة (`abstract`) مينفعش تنشئ منها كائن مباشرة، والإنترفيس عقد بيحدد أعضاء لازم أي فئة تنفذها."},
  {"h": "فئة مجردة"},
  {"code": "using System;\n\nabstract class Media\n{\n    protected Media(string title)\n    {\n        Title = title;\n    }\n\n    public string Title { get; }\n\n    public abstract string Describe();\n}\n\nclass Video : Media\n{\n    public Video(string title) : base(title)\n    {\n    }\n\n    public override string Describe()\n    {\n        return $\"فيديو: {Title}\";\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Media media = new Video(\"الشروط\");\n        Console.WriteLine(media.Describe());\n    }\n}", "file": "Abstract.cs"},
  {"p": "`abstract` على دالة معناها: كل فئة مشتقة لازم تنفذها. الفئة المجردة ممكن تحتوي كود جاهز كمان، مش بس تعريفات."},
  {"h": "إنترفيس"},
  {"code": "using System;\n\ninterface IPlayable\n{\n    string Play();\n}\n\ninterface INamed\n{\n    string Name { get; }\n}\n\nclass Player : IPlayable, INamed\n{\n    public Player(string name)\n    {\n        Name = name;\n    }\n\n    public string Name { get; }\n\n    public string Play()\n    {\n        return $\"{Name} بيشتغل\";\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        IPlayable player = new Player(\"الفيديو\");\n        Console.WriteLine(player.Play());\n    }\n}", "file": "Interface.cs"},
  {"p": "الفئة تقدر تنفذ أكتر من إنترفيس، وده بيحل مشكلة الوراثة الواحدة. الاسم التقليدي بيبدأ بـ`I`."},
  {"h": "إمتى تستخدم إيه"},
  {"list": ["فئة مجردة: فيه كود مشترك وحقول وحالة، والابن بيكمّل.", "إنترفيس: عقد سلوك بس، بدون حالة، وممكن أكتر من واحد.", "`abstract` في الأب بتمنع نسيان التنفيذ.", "في C# 8 الإنترفيس ممكن يكون فيه تنفيذ افتراضي، بس استخدمه بحرص."]},
  {"h": "الاعتماد على الإنترفيس"},
  {"code": "using System;\n\ninterface ILogger\n{\n    void Log(string message);\n}\n\nclass ConsoleLogger : ILogger\n{\n    public void Log(string message)\n    {\n        Console.WriteLine(message);\n    }\n}\n\nclass App\n{\n    private readonly ILogger _logger;\n\n    public App(ILogger logger)\n    {\n        _logger = logger;\n    }\n\n    public void Run()\n    {\n        _logger.Log(\"بدأ التشغيل\");\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        App app = new App(new ConsoleLogger());\n        app.Run();\n    }\n}", "file": "Depend.cs"},
  {"p": "الفئة `App` بتعتمد على `ILogger` مش على تنفيذ معين. ده بيسمح بتبديل التنفيذ (ملف، اختبار، سيرفر) بدون تغيير `App`."},
  {"tip": "الإنترفيسات بتخلي الكود قابل للاختبار: في الاختبار بتبدّل التنفيذ الحقيقي بنسخة وهمية بسيطة."},
  {"warn": "متعرّفش إنترفيس لكل فئة بشكل تلقائي. الإنترفيس اللي ليه تنفيذ واحد وبيمثل تفاصيل مش عقد حقيقي بيزود تعقيد بدون فايدة."}
 ],
 "quiz": [
  {"q": "إيه الفرق الأساسي بين فئة مجردة وإنترفيس؟", "o": ["المجردة ممكن تحمل حالة وكود، والإنترفيس عقد سلوك", "الإنترفيس أسرع", "المجردة بتنفذ أكتر من واحدة", "مفيش فرق"], "a": 0, "why": "الحالة والكود المشترك في المجردة."},
  {"q": "كام إنترفيس تقدر الفئة تنفذه؟", "o": ["أكتر من واحد", "واحد بس", "اتنين بالظبط", "ولا واحد"], "a": 0, "why": "الإنترفيسات متعددة."},
  {"q": "ليه نعتمد على ILogger بدل ConsoleLogger؟", "o": ["عشان نبدّل التنفيذ بدون تغيير الكود المستخدم", "لأنه أسرع", "لأنه أبسط", "لأنه إجباري"], "a": 0, "why": "الاعتماد على العقد يسهل التبديل والاختبار."}
 ]
},
{
 "id": 15, "phase": "الكائنات", "min": 14, "video": "",
 "title": "struct وrecord والفرق بينهم",
 "blocks": [
  {"p": "`class` نوع مرجعي على الـheap، و`struct` نوع قيمي بيتنسخ بقيمته. و`record` نوع بيقارن بالقيمة وبيوفر كود أقل."},
  {"h": "struct"},
  {"code": "using System;\n\nstruct Point\n{\n    public Point(int x, int y)\n    {\n        X = x;\n        Y = y;\n    }\n\n    public int X { get; }\n    public int Y { get; }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Point a = new Point(1, 2);\n        Point b = a;\n\n        b = new Point(3, 4);\n\n        Console.WriteLine($\"{a.X} {b.X}\");\n    }\n}", "file": "Structs.cs"},
  {"p": "`b = a` بتنسخ القيم. تعديل `b` مش بيأثر على `a` خالص. الفئة عكس كده: النسخ بيشير لنفس الكائن."},
  {"h": "record"},
  {"code": "using System;\n\nrecord Lesson(string Title, int Minutes);\n\nclass Program\n{\n    static void Main()\n    {\n        Lesson a = new Lesson(\"الدوال\", 12);\n        Lesson b = new Lesson(\"الدوال\", 12);\n        Lesson c = a with { Minutes = 15 };\n\n        Console.WriteLine(a == b);\n        Console.WriteLine(c);\n    }\n}", "file": "Records.cs"},
  {"p": "`record` بيقارن الحقول بالقيمة (`a == b` بترجع true)، و`with` بتعمل نسخة بتعديل واحد. مثالي لنماذج البيانات والرسائل."},
  {"h": "المقارنة"},
  {"list": ["`class`: مرجعي، المقارنة بالهوية، النسخ بالمؤشر.", "`struct`: قيمي، المقارنة محتاجة تنفيذ `Equals`، النسخ كامل.", "`record`: مرجعي غالباً، المقارنة بالقيمة، `with` للنسخ المعدّل.", "`record struct`: قيمي مع مقارنة بالقيمة."]},
  {"h": "إمتى تختار إيه"},
  {"list": ["كائن ليه هوية وسلوك وحالة متغيرة؟ `class`.", "قيمة صغيرة ثابتة زي نقطة أو لون؟ `struct`.", "بيانات للقراءة بمقارنة قيمة؟ `record`.", "متحطش `struct` كبير (أكتر من ~٢٤ بايت) لأنه بيتنسخ كتير."]},
  {"tip": "لو الكائن مجرد بيانات بتمر بين الطبقات، `record` بيوفر عليك كتابة Equals وToString ونسخ التعديل."},
  {"warn": "`struct` متغيّر (mutable) مصدر أخطاء: النسخ بيحصل من غير ما تحس، والتعديل بيضيع. خلي الـstruct غير متغيّر."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين class وstruct في النسخ؟", "o": ["struct بيتنسخ بالقيمة وclass بالإشارة", "العكس", "الاتنين بالقيمة", "الاتنين بالإشارة"], "a": 0, "why": "struct نوع قيمي."},
  {"q": "إيه اللي بتعمله with في record؟", "o": ["نسخة جديدة بتعديل بعض الحقول", "تعديل الأصل", "حذف الحقل", "مقارنة الحقول"], "a": 0, "why": "نسخ غير متغيّر مع تعديل."},
  {"q": "إمتى نستخدم struct؟", "o": ["لقيمة صغيرة ثابتة زي نقطة", "لكائن كبير بمتغيرات", "لبيانات كبيرة مشتركة", "لوراثة"], "a": 0, "why": "صغيرة وغير متغيرة."}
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
 11: _ex(
  'اعمل فئة Student فيها خاصية Name تلقائية، وخاصية Score بتحقق في set إن القيمة بين ٠ و١٠٠ وترمي ArgumentOutOfRangeException، وخاصية محسوبة Passed بترجع true لو Score >= 50.',
  '''using System;

class Student
{
    public string Name { get; set; } = "";

    private int _score;

    public int Score
    {
        get { return _score; }
        set
        {
            if (value < 0 || value > 100)
            {
                throw new ArgumentOutOfRangeException(nameof(value));
            }

            _score = value;
        }
    }

    public bool Passed => Score >= 50;
}

class Program
{
    static void Main()
    {
        Student student = new Student { Name = "بشوي", Score = 85 };
        Console.WriteLine($"{student.Name} {student.Passed}");
    }
}''',
  [{'t': 'فيه خاصية تلقائية Name', 'js': "return /public string Name \\{ get; set; \\}/.test(code);"},
   {'t': 'التحقق بيرمي ArgumentOutOfRangeException', 'js': "return /value < 0 \\|\\| value > 100/.test(code)&&/throw new ArgumentOutOfRangeException/.test(code);"},
   {'t': 'فيه خاصية محسوبة Passed', 'js': "return /public bool Passed => Score >= 50;/.test(code);"}]),
 12: _ex(
  'اعمل فئة Counter فيها عداد static للكائنات المنشأة وخاصية readonly Id، وconstructor بيزوّد العداد ويحط Id، واطبع عدد الكائنات.',
  '''using System;

class Counter
{
    public static int Created { get; private set; }

    private readonly int _id;

    public Counter()
    {
        Created++;
        _id = Created;
    }

    public int Id => _id;
}

class Program
{
    static void Main()
    {
        Counter a = new Counter();
        Counter b = new Counter();

        Console.WriteLine($"{a.Id} {b.Id} {Counter.Created}");
    }
}''',
  [{'t': 'فيه عداد static', 'js': "return /public static int Created \\{ get; private set; \\}/.test(code);"},
   {'t': 'فيه readonly Id', 'js': "return /private readonly int _id;/.test(code);"},
   {'t': 'الconstructor بيزوّد العداد', 'js': "return /Created\\+\\+/.test(code);"}]),
 13: _ex(
  'اعمل فئة Lesson فيها virtual Kind، وفئة VideoLesson بتورثها وتعمل override وتستخدم base، وMain ينشئ الاتنين ويطبع الناتج من متغير نوعه Lesson.',
  '''using System;

class Lesson
{
    public Lesson(string title)
    {
        Title = title;
    }

    public string Title { get; }

    public virtual string Kind()
    {
        return "درس";
    }
}

class VideoLesson : Lesson
{
    public VideoLesson(string title, int minutes) : base(title)
    {
        Minutes = minutes;
    }

    public int Minutes { get; }

    public override string Kind()
    {
        return $"{base.Kind()} فيديو ({Minutes} دقيقة)";
    }
}

class Program
{
    static void Main()
    {
        Lesson a = new Lesson("المتغيرات");
        Lesson b = new VideoLesson("الدوال", 9);

        Console.WriteLine(a.Kind());
        Console.WriteLine(b.Kind());
    }
}''',
  [{'t': 'فيه virtual Kind', 'js': "return /public virtual string Kind\\(\\)/.test(code);"},
   {'t': 'فيه وراثة وbase', 'js': "return /class VideoLesson : Lesson/.test(code)&&/base\\(title\\)/.test(code);"},
   {'t': 'فيه override وbase.Kind()', 'js': "return /public override string Kind\\(\\)/.test(code)&&/base\\.Kind\\(\\)/.test(code);"}]),
 14: _ex(
  'اعمل إنترفيس IPlayable فيه Play، وفئة مجردة Media فيها abstract Describe وخاصية Title، وفئة Video بتنفذ الاتنين، وMain يستخدم المتغيرات من نوع الإنترفيس والفئة المجردة.',
  '''using System;

interface IPlayable
{
    string Play();
}

abstract class Media
{
    protected Media(string title)
    {
        Title = title;
    }

    public string Title { get; }

    public abstract string Describe();
}

class Video : Media, IPlayable
{
    public Video(string title) : base(title)
    {
    }

    public override string Describe()
    {
        return $"فيديو: {Title}";
    }

    public string Play()
    {
        return "بيشتغل";
    }
}

class Program
{
    static void Main()
    {
        IPlayable player = new Video("الشروط");
        Media media = new Video("الشروط");

        Console.WriteLine(player.Play());
        Console.WriteLine(media.Describe());
    }
}''',
  [{'t': 'فيه إنترفيس IPlayable', 'js': "return /interface IPlayable/.test(code)&&/string Play\\(\\)/.test(code);"},
   {'t': 'فيه فئة مجردة بدالة abstract', 'js': "return /abstract class Media/.test(code)&&/public abstract string Describe\\(\\)/.test(code);"},
   {'t': 'الفئة بتنفذ الاتنين', 'js': "return /class Video : Media, IPlayable/.test(code);"}]),
 15: _ex(
  'اعمل struct Point بقيمتين للقراءة فقط X وY، وrecord Lesson بعنوان ومدة، وأثبت إن نسخ struct مستقل وإن record بيتقارن بالقيمة وwith بتنشئ نسخة معدّلة.',
  '''using System;

struct Point
{
    public Point(int x, int y)
    {
        X = x;
        Y = y;
    }

    public int X { get; }
    public int Y { get; }
}

record Lesson(string Title, int Minutes);

class Program
{
    static void Main()
    {
        Point a = new Point(1, 2);
        Point b = a;
        b = new Point(3, 4);

        Lesson first = new Lesson("الدوال", 12);
        Lesson second = new Lesson("الدوال", 12);
        Lesson longer = first with { Minutes = 15 };

        Console.WriteLine($"{a.X} {b.X}");
        Console.WriteLine(first == second);
        Console.WriteLine(longer);
    }
}''',
  [{'t': 'فيه struct Point', 'js': "return /struct Point/.test(code);"},
   {'t': 'فيه record Lesson', 'js': "return /record Lesson\\(string Title, int Minutes\\)/.test(code);"},
   {'t': 'فيه with للنسخة المعدلة', 'js': "return /first with \\{ Minutes = 15 \\}/.test(code);"}]),
}
