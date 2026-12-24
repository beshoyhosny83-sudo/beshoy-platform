# -*- coding: utf-8 -*-
# كورس C# — الدروس 36 إلى 40

LESSONS = [
{
 "id": 36, "phase": "الاحتراف والمشروع", "min": 15, "video": "",
 "title": "Dependency Injection: كود قابل للتبديل",
 "blocks": [
  {"p": "Dependency Injection معناه إن الفئة تستقبل اللي محتاجاه من بره بدل ما تنشئه بنفسها. النتيجة: كود أسهل في الاختبار والتبديل."},
  {"h": "من غير حقن"},
  {"code": "using System;\n\nclass GradeService\n{\n    public void Add(int grade)\n    {\n        Console.WriteLine($\"اتضافت درجة {grade}\");\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        GradeService service = new GradeService();\n        service.Add(90);\n    }\n}", "file": "NoDi.cs"},
  {"p": "هنا `GradeService` بتكتب على الكونسول بنفسها. لو عايز تسجل في ملف أو تختبر بدون طباعة، مفيش طريقة غير تعديل الفئة."},
  {"h": "بالحقن"},
  {"code": "using System;\nusing System.Collections.Generic;\n\ninterface ILogger\n{\n    void Log(string message);\n}\n\nclass ConsoleLogger : ILogger\n{\n    public void Log(string message)\n    {\n        Console.WriteLine(message);\n    }\n}\n\nclass GradeService\n{\n    private readonly ILogger _logger;\n    private readonly List<int> _grades = new List<int>();\n\n    public GradeService(ILogger logger)\n    {\n        _logger = logger;\n    }\n\n    public void Add(int grade)\n    {\n        _grades.Add(grade);\n        _logger.Log($\"اتضافت درجة {grade}\");\n    }\n\n    public int Count => _grades.Count;\n}\n\nclass Program\n{\n    static void Main()\n    {\n        ILogger logger = new ConsoleLogger();\n        GradeService service = new GradeService(logger);\n\n        service.Add(90);\n        Console.WriteLine(service.Count);\n    }\n}", "file": "WithDi.cs"},
  {"p": "الفئة بقت تعتمد على `ILogger` مش على التنفيذ. تقدر تبعت نسخة بتكتب في ملف أو نسخة صامتة في الاختبار، بدون تغيير `GradeService`."},
  {"h": "أنواع الحقن"},
  {"list": ["Constructor injection: الأشهر والأفضل، الاعتماديات واضحة ومطلوبة.", "Method injection: تمرير اعتمادية لدالة واحدة.", "Property injection: نادر، بيخلي الاعتمادية اختيارية.", "في .NET فيه حاوية جاهزة: `Microsoft.Extensions.DependencyInjection`."]},
  {"h": "قواعد عملية"},
  {"list": ["حقن الإنترفيسات، مش الفئات الملموسة.", "الفئة اللي بتستقبل اعتمادية مالهاش دعوة تنشئها.", "الـcomposition root (مكان واحد في `Main`) هو اللي بيركّب كل حاجة.", "لو الفئة محتاجة ٦ اعتماديات، ده إشارة إنها بتعمل كتير."]},
  {"tip": "الحقن مش مكتبة، هو أسلوب. تقدر تطبقه بـ`new` في `Main` من غير أي حزمة، زي المثال فوق."},
  {"warn": "الحقن الزيادة بيولّد طبقات شكلية. لو الاعتمادية مستخدمة في مكان واحد ومش هتتبدل، مفيش داعي لإنترفيس ليها."}
 ],
 "quiz": [
  {"q": "إيه فكرة Dependency Injection؟", "o": ["الفئة تستقبل اعتمادياتها من بره", "الفئة تنشئ كل حاجة بنفسها", "حذف الإنترفيسات", "تسريع التشغيل"], "a": 0, "why": "بيفصل الاستخدام عن الإنشاء."},
  {"q": "إيه أفضل نوع حقن في الغالب؟", "o": ["constructor injection", "property injection", "method injection", "بدون حقن"], "a": 0, "why": "بيوضح الاعتماديات وبيضمن وجودها."},
  {"q": "إيه فايدة الحقن في الاختبار؟", "o": ["تبديل التنفيذ الحقيقي بنسخة وهمية", "تسريع الترجمة", "منع الاستثناءات", "تقليل الملفات"], "a": 0, "why": "الاعتماد على إنترفيس يسمح بالتبديل."}
 ]
},
{
 "id": 37, "phase": "الاحتراف والمشروع", "min": 14, "video": "",
 "title": "الإعدادات: ملف ومتغيرات بيئة",
 "blocks": [
  {"p": "الإعدادات هي القيم اللي بتتغير بين بيئة وأخرى: اسم الموقع، رابط الـAPI، أقصى عدد دروس. متحطهاش في الكود مباشرة."},
  {"h": "فئة إعدادات"},
  {"code": "using System;\nusing System.IO;\nusing System.Text.Json;\n\nclass Settings\n{\n    public string SiteName { get; set; } = \"المنصة\";\n    public int MaxLessons { get; set; } = 40;\n}\n\nclass Program\n{\n    static void Main()\n    {\n        string path = \"settings.json\";\n\n        if (!File.Exists(path))\n        {\n            File.WriteAllText(path, JsonSerializer.Serialize(new Settings()));\n        }\n\n        Settings? settings = JsonSerializer.Deserialize<Settings>(File.ReadAllText(path));\n\n        Console.WriteLine($\"{settings?.SiteName} {settings?.MaxLessons}\");\n    }\n}", "file": "Settings.cs"},
  {"p": "القيم الافتراضية في الفئة بتضمن إن البرنامج يشتغل حتى لو الملف ناقص. الملف بيعدّل القيم بس."},
  {"h": "متغيرات البيئة"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string? siteName = Environment.GetEnvironmentVariable(\"BH_SITE_NAME\");\n        string? port = Environment.GetEnvironmentVariable(\"BH_PORT\");\n\n        if (!string.IsNullOrWhiteSpace(siteName))\n        {\n            Console.WriteLine($\"الاسم: {siteName}\");\n        }\n\n        if (int.TryParse(port, out int portNumber))\n        {\n            Console.WriteLine($\"المنفذ: {portNumber}\");\n        }\n    }\n}", "file": "Env.cs"},
  {"p": "متغيرات البيئة مناسبة للأسرار والتفاصيل الخاصة بالسيرفر، لأنها مش بتتحفظ في الكود ولا في الريبو."},
  {"h": "ترتيب الأولويات"},
  {"list": ["قيمة افتراضية في الكود.", "ملف إعدادات (settings.json).", "متغير بيئة بيغلب الملف.", "معاملات سطر الأوامر تغلب الكل.", "الأسرار في متغيرات البيئة أو خدمة أسرار، مش في الريبو أبداً."]},
  {"h": "التحقق"},
  {"code": "using System;\n\nclass Settings\n{\n    public int MaxLessons { get; set; } = 40;\n\n    public void Validate()\n    {\n        if (MaxLessons <= 0)\n        {\n            throw new InvalidOperationException(\"MaxLessons لازم يكون أكبر من صفر\");\n        }\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Settings settings = new Settings { MaxLessons = 50 };\n        settings.Validate();\n\n        Console.WriteLine(settings.MaxLessons);\n    }\n}", "file": "Validate.cs"},
  {"tip": "افحص الإعدادات مرة واحدة عند بداية التشغيل، وافشل برسالة واضحة. أحسن من فشل غامض بعد ساعة تشغيل."},
  {"warn": "متحطش كلمات سر أو مفاتيح API في `settings.json` جوه الريبو. استخدم متغيرات بيئة أو ملف مستثنى في `.gitignore`."}
 ],
 "quiz": [
  {"q": "ليه نحط الإعدادات خارج الكود؟", "o": ["لتغييرها بين البيئات بدون تعديل الكود", "لتسريع البرنامج", "لتقليل الملفات", "لأنها إجبارية"], "a": 0, "why": "مرونة بين التطوير والإنتاج."},
  {"q": "فين الأسرار الصح؟", "o": ["متغيرات بيئة أو خدمة أسرار", "في الكود", "في الريبو", "في تعليقات"], "a": 0, "why": "متبقاش في الكود أو الريبو."},
  {"q": "إمتى نتحقق من الإعدادات؟", "o": ["عند بداية التشغيل", "عند كل استخدام", "في النهاية", "مش مهم"], "a": 0, "why": "الفشل المبكر أوضح."}
 ]
},
{
 "id": 38, "phase": "الاحتراف والمشروع", "min": 14, "video": "",
 "title": "التسجيل (logging) بمستويات",
 "blocks": [
  {"p": "التسجيل هو سجل الأحداث في البرنامج. بيفرق بين رسالة عادية وتحذير وخطأ، عشان تعرف تشوف المشكلة وقت الحاجة."},
  {"h": "مستويات"},
  {"code": "using System;\n\nenum LogLevel\n{\n    Info,\n    Warning,\n    Error\n}\n\nclass Logger\n{\n    private readonly LogLevel _minimum;\n\n    public Logger(LogLevel minimum)\n    {\n        _minimum = minimum;\n    }\n\n    public void Log(LogLevel level, string message)\n    {\n        if (level < _minimum)\n        {\n            return;\n        }\n\n        Console.WriteLine($\"[{DateTime.Now:HH:mm:ss}] {level}: {message}\");\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        Logger logger = new Logger(LogLevel.Warning);\n\n        logger.Log(LogLevel.Info, \"رسالة تفصيلية\");\n        logger.Log(LogLevel.Error, \"فشل الطلب\");\n    }\n}", "file": "Logger.cs"},
  {"p": "الحد الأدنى بيحدد اللي يظهر: في التطوير `Info`، وفي الإنتاج `Warning` غالباً. نفس الكود بيشتغل في الحالتين بإعداد مختلف."},
  {"h": "التسجيل للاختبار"},
  {"code": "using System;\nusing System.Collections.Generic;\n\ninterface ILogger\n{\n    void Log(string message);\n}\n\nclass MemoryLogger : ILogger\n{\n    public List<string> Messages { get; } = new List<string>();\n\n    public void Log(string message)\n    {\n        Messages.Add(message);\n    }\n}\n\nclass Program\n{\n    static void Main()\n    {\n        MemoryLogger logger = new MemoryLogger();\n        logger.Log(\"خطوة أولى\");\n\n        Console.WriteLine(logger.Messages.Count);\n    }\n}", "file": "MemoryLogger.cs"},
  {"h": "قواعد التسجيل"},
  {"list": ["سجّل ما حدث ومتى، مش انطباعات.", "متحطش كلمات سر أو بيانات شخصية في السجل.", "استخدم مستوى مناسب: خطأ حقيقي `Error`، احتمال مشكلة `Warning`.", "سجّل الاستثناء كامل مع مكانه.", "في الإنتاج استخدم مكتبة زي `Microsoft.Extensions.Logging` أو Serilog.", "كل تسجيل زيادة بيكلف مساحة ووقت؛ سجّل اللي هيفيد فعلاً."]},
  {"h": "مع الاستثناءات"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        try\n        {\n            throw new InvalidOperationException(\"فشل الاتصال\");\n        }\n        catch (InvalidOperationException ex)\n        {\n            Console.WriteLine($\"Error: {ex.Message}\");\n            Console.WriteLine(ex.GetType().Name);\n        }\n    }\n}", "file": "LogException.cs"},
  {"tip": "سجّل عند الحدود: بداية الطلب، نجاحه، فشله. مش كل سطر في الكود."},
  {"warn": "السجلات اللي فيها بيانات المستخدمين مسؤولية قانونية. أخفي الأرقام الحساسة والتوكنات قبل الكتابة."}
 ],
 "quiz": [
  {"q": "إيه فايدة مستويات التسجيل؟", "o": ["التحكم في تفاصيل السجل حسب البيئة", "تسريع الكود", "منع الأخطاء", "تحويل النوع"], "a": 0, "why": "تفاصيل مختلفة لكل بيئة."},
  {"q": "إيه مستوى الخطأ الحقيقي؟", "o": ["Error", "Info", "Warning", "Debug"], "a": 0, "why": "أعلى خطورة."},
  {"q": "إيه اللي مينفعش يتكتب في السجل؟", "o": ["كلمات السر والبيانات الحساسة", "اسم العملية", "وقت الحدث", "نوع الاستثناء"], "a": 0, "why": "حماية خصوصية المستخدم."}
 ]
},
{
 "id": 39, "phase": "الاحتراف والمشروع", "min": 17, "video": "",
 "title": "مشروع 1: مدير درجات بحفظ JSON",
 "blocks": [
  {"p": "هنجمع الفئات وLINQ وJSON والملفات في برنامج واحد: سجل درجات بيحفظ نفسه في ملف ويرجع يقرا منه."},
  {"h": "التصميم"},
  {"list": ["`Student`: اسم وقائمة درجات ومتوسط.", "`GradeBook`: إضافة، بحث، ترتيب، حفظ وقراءة.", "الملف `grades.json` هو التخزين.", "الاستثناءات لطالب مش موجود أو ملف تالف."]},
  {"h": "الفئات"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\n\nclass Student\n{\n    public string Name { get; set; } = \"\";\n    public List<int> Grades { get; set; } = new List<int>();\n\n    public double Average()\n    {\n        return Grades.Count == 0 ? 0 : Grades.Average();\n    }\n}\n\nclass GradeBook\n{\n    public List<Student> Students { get; set; } = new List<Student>();\n\n    public void Add(string name, int grade)\n    {\n        Student? student = Students.FirstOrDefault(s => s.Name == name);\n\n        if (student is null)\n        {\n            student = new Student { Name = name };\n            Students.Add(student);\n        }\n\n        student.Grades.Add(grade);\n    }\n\n    public Student Find(string name)\n    {\n        Student? student = Students.FirstOrDefault(s => s.Name == name);\n\n        if (student is null)\n        {\n            throw new KeyNotFoundException($\"الطالب {name} مش موجود\");\n        }\n\n        return student;\n    }\n\n    public IEnumerable<string> Ranking()\n    {\n        return Students.OrderByDescending(s => s.Average())\n                       .Select(s => $\"{s.Name}: {s.Average():F1}\");\n    }\n}", "file": "GradeBook.cs"},
  {"p": "`IEnumerable<string>` بتأجل التنفيذ: الترتيب بيتحسب وقت المرور. لو محتاج نتيجة ثابتة استخدم `ToList()`."},
  {"h": "الحفظ والقراءة"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.IO;\nusing System.Text.Json;\n\nclass Storage\n{\n    private readonly string _path;\n\n    public Storage(string path)\n    {\n        _path = path;\n    }\n\n    public void Save(GradeBook book)\n    {\n        string json = JsonSerializer.Serialize(book, new JsonSerializerOptions { WriteIndented = true });\n        File.WriteAllText(_path, json);\n    }\n\n    public GradeBook Load()\n    {\n        if (!File.Exists(_path))\n        {\n            return new GradeBook();\n        }\n\n        string json = File.ReadAllText(_path);\n        GradeBook? book = JsonSerializer.Deserialize<GradeBook>(json);\n\n        return book ?? new GradeBook();\n    }\n}", "file": "Storage.cs", "frag": True},
  {"h": "الـMain"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        GradeBook book = new GradeBook();\n\n        book.Add(\"بشوي\", 90);\n        book.Add(\"بشوي\", 95);\n        book.Add(\"سارة\", 80);\n\n        foreach (string line in book.Ranking())\n        {\n            Console.WriteLine(line);\n        }\n\n        try\n        {\n            book.Find(\"مش موجود\");\n        }\n        catch (KeyNotFoundException ex)\n        {\n            Console.WriteLine($\"خطأ: {ex.Message}\");\n        }\n    }\n}", "file": "Main.cs", "frag": True},
  {"h": "إزاي تختبره"},
  {"list": ["ضيف درجتين لطالب واحد وشوف المتوسط.", "ضيف طالبين وشوف الترتيب تنازلي.", "احفظ واقرا وشوف البيانات رجعت زي ما هي.", "جرّب ملف تالف وشوف السلوك (استثناء واضح أو تجاهل).", "جرّب بحث عن اسم مش موجود."]},
  {"tip": "افصل التخزين (`Storage`) عن المنطق (`GradeBook`). كده تقدر تبدّل JSON بقاعدة بيانات بعدين بدون لمس المنطق."},
  {"warn": "`JsonSerializer.Deserialize` ممكن ترجع `null` أو ترمي `JsonException` على ملف تالف. تعامل مع الحالتين بدل ما تفترض إن الملف سليم."}
 ],
 "quiz": [
  {"q": "ليه نفصل Storage عن GradeBook؟", "o": ["لتبديل طريقة التخزين بدون تغيير المنطق", "لتسريع الترتيب", "لتقليل الملفات", "لأنه إجباري"], "a": 0, "why": "فصل المسؤوليات."},
  {"q": "إيه نوع Ranking المرتجع؟", "o": ["IEnumerable<string> بتنفيذ مؤجل", "List ثابت", "مصفوفة", "نص واحد"], "a": 0, "why": "التنفيذ وقت المرور."},
  {"q": "إيه اللي بيحصل لو ملف JSON تالف؟", "o": ["JsonException محتاجة معالجة", "بترجع كائن فاضي دايماً", "بيتحذف تلقائياً", "بيصلح نفسه"], "a": 0, "why": "لازم try/catch."}
 ]
},
{
 "id": 40, "phase": "الاحتراف والمشروع", "min": 18, "video": "",
 "title": "المشروع النهائي: تطبيق كامل بـasync وJSON",
 "blocks": [
  {"p": "المشروع الأخير بيجمع كل الكورس: فئات، إنترفيسز، حقن، إعدادات، تسجيل، async، HTTP، JSON، ومعالجة أخطاء."},
  {"h": "المطلوب"},
  {"list": ["`ISettingsSource` بيرجع رابط الـAPI.", "`ILogger` للتسجيل.", "`LessonClient` بيجيب JSON من الشبكة ويحوله لكائنات.", "`Report` بيطبع ملخص بترتيب الدروس.", "الأخطاء بتتسجل وبتترمي بشكل واضح."]},
  {"h": "الإنترفيسز والتنفيذ"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\nusing System.Net.Http;\nusing System.Text.Json;\nusing System.Threading.Tasks;\n\ninterface ILogger\n{\n    void Log(string message);\n}\n\nclass ConsoleLogger : ILogger\n{\n    public void Log(string message)\n    {\n        Console.WriteLine($\"[{DateTime.Now:HH:mm:ss}] {message}\");\n    }\n}\n\nrecord Lesson(string Title, int Minutes);\n\nclass LessonClient\n{\n    private readonly HttpClient _client;\n    private readonly ILogger _logger;\n    private readonly string _url;\n\n    public LessonClient(HttpClient client, ILogger logger, string url)\n    {\n        _client = client;\n        _logger = logger;\n        _url = url;\n    }\n\n    public async Task<List<Lesson>> LoadAsync()\n    {\n        _logger.Log($\"طلب {_url}\");\n\n        try\n        {\n            string json = await _client.GetStringAsync(_url);\n            List<Lesson>? lessons = JsonSerializer.Deserialize<List<Lesson>>(json);\n\n            return lessons ?? new List<Lesson>();\n        }\n        catch (HttpRequestException ex)\n        {\n            _logger.Log($\"فشل الطلب: {ex.Message}\");\n            throw;\n        }\n    }\n}", "file": "Client.cs"},
  {"p": "الفئة بتستقبل `HttpClient` و`ILogger` من بره، فتقدر تختبرها بنسخة وهمية. `throw;` بتحفظ التتبع الأصلي بعد التسجيل."},
  {"h": "التقرير والـMain"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Linq;\nusing System.Threading.Tasks;\n\nclass Report\n{\n    public void Print(List<Lesson> lessons)\n    {\n        int total = lessons.Sum(l => l.Minutes);\n\n        foreach (Lesson lesson in lessons.OrderBy(l => l.Minutes))\n        {\n            Console.WriteLine($\"{lesson.Title}: {lesson.Minutes} دقيقة\");\n        }\n\n        Console.WriteLine($\"الإجمالي {total} دقيقة في {lessons.Count} درس\");\n    }\n}\n\nclass Program\n{\n    static async Task Main()\n    {\n        ILogger logger = new ConsoleLogger();\n\n        using var client = new HttpClient();\n        client.Timeout = TimeSpan.FromSeconds(10);\n\n        LessonClient lessonClient = new LessonClient(client, logger, \"https://example.com/lessons.json\");\n\n        try\n        {\n            List<Lesson> lessons = await lessonClient.LoadAsync();\n            new Report().Print(lessons);\n        }\n        catch (Exception ex)\n        {\n            logger.Log($\"فشل التقرير: {ex.GetType().Name}\");\n        }\n    }\n}", "file": "Program.cs", "frag": True},
  {"h": "التحسينات اللي بعدها"},
  {"list": ["قراءة الرابط من الإعدادات أو متغير بيئة.", "إعادة المحاولة عند فشل الشبكة.", "حفظ التقرير في ملف JSON.", "اختبارات بـxUnit للـ`Report` بمجموعة ثابتة.", "حاوية DI بدل التركيب اليدوي في `Main`."]},
  {"h": "اللي اتعلمته في الكورس"},
  {"list": ["الأنواع والتحويلات والنصوص.", "الشروط والحلقات والمجموعات.", "الدوال والفئات والوراثة والإنترفيسز.", "LINQ والملفات وJSON.", "async/await وHTTP وإلغاء العمل.", "الأنماط والحقن والإعدادات والتسجيل والاختبار."]},
  {"tip": "خد المشروع ده كأساس: ضيف إعدادات، اختبارات، وحفظ تقارير. كل إضافة بتثبت جزء من اللي اتعلمته."},
  {"warn": "متخلطش التسجيل بمنطق العمل: لو التسجيل بقى جزء من الشروط، الكود هيبقى صعب اختباره. سجّل ورجّع/ارمي، ومتعملش قرارات في السجل."}
 ],
 "quiz": [
  {"q": "إيه فايدة حقن HttpClient في الفئة؟", "o": ["السماح بالاختبار وتبديل السلوك", "تسريع الشبكة", "منع الاستثناءات", "تقليل الذاكرة"], "a": 0, "why": "اعتمادية قابلة للاستبدال."},
  {"q": "إيه اللي بتعمله throw; بعد التسجيل؟", "o": ["بترمي الاستثناء من غير ما تمسح التتبع", "بتخفي الخطأ", "بترجع قيمة", "بتوقف البرنامج"], "a": 0, "why": "تحفظ مكان الخطأ الأصلي."},
  {"q": "إيه أفضل مكان لرابط الـAPI؟", "o": ["الإعدادات أو متغير بيئة", "داخل الكود مباشرة", "في تعليق", "في اسم الفئة"], "a": 0, "why": "يتغير بين البيئات."}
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
 36: _ex(
  'اعمل ILogger وفئة ConsoleLogger، وفئة GradeService بتستقبل ILogger في الconstructor وبتستخدمه في Add، وركّبهم في Main.',
  '''using System;
using System.Collections.Generic;

interface ILogger
{
    void Log(string message);
}

class ConsoleLogger : ILogger
{
    public void Log(string message)
    {
        Console.WriteLine(message);
    }
}

class GradeService
{
    private readonly ILogger _logger;
    private readonly List<int> _grades = new List<int>();

    public GradeService(ILogger logger)
    {
        _logger = logger;
    }

    public void Add(int grade)
    {
        _grades.Add(grade);
        _logger.Log($"اتضافت درجة {grade}");
    }

    public int Count => _grades.Count;
}

class Program
{
    static void Main()
    {
        GradeService service = new GradeService(new ConsoleLogger());
        service.Add(90);
        Console.WriteLine(service.Count);
    }
}''',
  [{'t': 'فيه ILogger', 'js': "return /interface ILogger/.test(code);"},
   {'t': 'فيه حقن في الconstructor', 'js': "return /public GradeService\\(ILogger logger\\)/.test(code)&&/_logger = logger;/.test(code);"},
   {'t': 'الفئة بتستخدم الـlogger', 'js': "return /_logger\\.Log\\(/.test(code);"}]),
 37: _ex(
  'اعمل فئة Settings بقيم افتراضية، واقرا متغير بيئة بـEnvironment.GetEnvironmentVariable وغيّر القيمة لو موجود، واطبع الإعدادات مع فحص null.',
  '''using System;

class Settings
{
    public string SiteName { get; set; } = "المنصة";
    public int MaxLessons { get; set; } = 40;
}

class Program
{
    static void Main()
    {
        Settings settings = new Settings();

        string? siteName = Environment.GetEnvironmentVariable("BH_SITE_NAME");

        if (!string.IsNullOrWhiteSpace(siteName))
        {
            settings.SiteName = siteName;
        }

        Console.WriteLine($"{settings.SiteName} {settings.MaxLessons}");
    }
}''',
  [{'t': 'فيه Settings بقيم افتراضية', 'js': "return /public string SiteName \\{ get; set; \\} = \\\"المنصة\\\";/.test(code);"},
   {'t': 'فيه قراءة متغير بيئة', 'js': "return /Environment\\.GetEnvironmentVariable\\(\\\"BH_SITE_NAME\\\"\\)/.test(code);"},
   {'t': 'فيه فحص null قبل التعديل', 'js': "return /!string\\.IsNullOrWhiteSpace\\(siteName\\)/.test(code);"}]),
 38: _ex(
  'اعمل enum LogLevel بثلاث مستويات، وفئة Logger بحد أدنى بيتجاهل الأقل منه، وسجّل رسالة Info ورسالة Error مع طابع زمني.',
  '''using System;

enum LogLevel
{
    Info,
    Warning,
    Error
}

class Logger
{
    private readonly LogLevel _minimum;

    public Logger(LogLevel minimum)
    {
        _minimum = minimum;
    }

    public void Log(LogLevel level, string message)
    {
        if (level < _minimum)
        {
            return;
        }

        Console.WriteLine($"[{DateTime.Now:HH:mm:ss}] {level}: {message}");
    }
}

class Program
{
    static void Main()
    {
        Logger logger = new Logger(LogLevel.Warning);

        logger.Log(LogLevel.Info, "رسالة تفصيلية");
        logger.Log(LogLevel.Error, "فشل الطلب");
    }
}''',
  [{'t': 'فيه enum LogLevel', 'js': "return /enum LogLevel/.test(code);"},
   {'t': 'فيه حد أدنى بيتجاهل الأقل', 'js': "return /if \\(level < _minimum\\)/.test(code);"},
   {'t': 'السجل فيه طابع زمني', 'js': "return /\\[\\{DateTime\\.Now:HH:mm:ss\\}\\]/.test(code);"}]),
 39: _ex(
  'اعمل Student (اسم ودرجات ومتوسط) وGradeBook (إضافة وبحث بيرمي KeyNotFoundException وترتيب تنازلي بـLINQ)، وMain يضيف طالبين ويطبع الترتيب ويجرب البحث عن اسم مش موجود.',
  '''using System;
using System.Collections.Generic;
using System.Linq;

class Student
{
    public string Name { get; set; } = "";
    public List<int> Grades { get; set; } = new List<int>();

    public double Average()
    {
        return Grades.Count == 0 ? 0 : Grades.Average();
    }
}

class GradeBook
{
    public List<Student> Students { get; set; } = new List<Student>();

    public void Add(string name, int grade)
    {
        Student? student = Students.FirstOrDefault(s => s.Name == name);

        if (student is null)
        {
            student = new Student { Name = name };
            Students.Add(student);
        }

        student.Grades.Add(grade);
    }

    public Student Find(string name)
    {
        Student? student = Students.FirstOrDefault(s => s.Name == name);

        if (student is null)
        {
            throw new KeyNotFoundException($"الطالب {name} مش موجود");
        }

        return student;
    }

    public IEnumerable<string> Ranking()
    {
        return Students.OrderByDescending(s => s.Average())
                       .Select(s => $"{s.Name}: {s.Average():F1}");
    }
}

class Program
{
    static void Main()
    {
        GradeBook book = new GradeBook();

        book.Add("بشوي", 90);
        book.Add("سارة", 80);

        foreach (string line in book.Ranking())
        {
            Console.WriteLine(line);
        }

        try
        {
            book.Find("مش موجود");
        }
        catch (KeyNotFoundException ex)
        {
            Console.WriteLine(ex.Message);
        }
    }
}''',
  [{'t': 'فيه Student بمتوسط', 'js': "return /class Student/.test(code)&&/public double Average\\(\\)/.test(code);"},
   {'t': 'فيه Find بترمي KeyNotFoundException', 'js': "return /public Student Find\\(string name\\)/.test(code)&&/throw new KeyNotFoundException/.test(code);"},
   {'t': 'الترتيب بـOrderByDescending', 'js': "return /Students\\.OrderByDescending\\(s => s\\.Average\\(\\)\\)/.test(code);"}]),
 40: _ex(
  'اكتب تطبيق نهائي: ILogger وConsoleLogger، وrecord Lesson، وفئة LessonClient بتستقبل HttpClient وILogger وبتجيب JSON بـGetStringAsync وتفكها، وMain async بيطبع مجموع الدقائق مع try/catch.',
  '''using System;
using System.Collections.Generic;
using System.Linq;
using System.Net.Http;
using System.Text.Json;
using System.Threading.Tasks;

interface ILogger
{
    void Log(string message);
}

class ConsoleLogger : ILogger
{
    public void Log(string message)
    {
        Console.WriteLine(message);
    }
}

record Lesson(string Title, int Minutes);

class LessonClient
{
    private readonly HttpClient _client;
    private readonly ILogger _logger;
    private readonly string _url;

    public LessonClient(HttpClient client, ILogger logger, string url)
    {
        _client = client;
        _logger = logger;
        _url = url;
    }

    public async Task<List<Lesson>> LoadAsync()
    {
        _logger.Log($"طلب {_url}");

        string json = await _client.GetStringAsync(_url);
        List<Lesson>? lessons = JsonSerializer.Deserialize<List<Lesson>>(json);

        return lessons ?? new List<Lesson>();
    }
}

class Program
{
    static async Task Main()
    {
        ILogger logger = new ConsoleLogger();
        using var client = new HttpClient();
        client.Timeout = TimeSpan.FromSeconds(10);

        LessonClient lessonClient = new LessonClient(client, logger, "https://example.com/lessons.json");

        try
        {
            List<Lesson> lessons = await lessonClient.LoadAsync();
            Console.WriteLine(lessons.Sum(l => l.Minutes));
        }
        catch (HttpRequestException ex)
        {
            logger.Log($"فشل الطلب: {ex.Message}");
        }
    }
}''',
  [{'t': 'فيه ILogger وحقن HttpClient', 'js': "return /interface ILogger/.test(code)&&/public LessonClient\\(HttpClient client, ILogger logger, string url\\)/.test(code);"},
   {'t': 'فيه async Task<List<Lesson>>', 'js': "return /public async Task<List<Lesson>> LoadAsync\\(\\)/.test(code);"},
   {'t': 'فيه GetStringAsync وDeserialize', 'js': "return /GetStringAsync\\(_url\\)/.test(code)&&/JsonSerializer\\.Deserialize<List<Lesson>>/.test(code);"}]),
}
