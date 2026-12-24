# -*- coding: utf-8 -*-
# كورس C# — الدروس 21 إلى 25

LESSONS = [
{
 "id": 21, "phase": "الملفات والبيانات", "min": 14, "video": "",
 "title": "الملفات: قراءة وكتابة بـFile",
 "blocks": [
  {"p": "`System.IO` فيها أدوات جاهزة للملفات: `File` للعمليات السريعة، و`StreamReader`/`StreamWriter` للملفات الكبيرة سطر بسطر."},
  {"h": "العمليات السريعة"},
  {"code": "using System;\nusing System.IO;\n\nclass Program\n{\n    static void Main()\n    {\n        string path = \"notes.txt\";\n\n        File.WriteAllText(path, \"HTML 50\\nCSS 50\\n\");\n\n        foreach (string line in File.ReadAllLines(path))\n        {\n            Console.WriteLine(line);\n        }\n\n        File.AppendAllText(path, \"JS 60\\n\");\n        Console.WriteLine(File.Exists(path));\n    }\n}", "file": "Files.cs"},
  {"list": ["`WriteAllText` بتكتب وتستبدل المحتوى.", "`AppendAllText` بتضيف في الآخر.", "`ReadAllText` بتقرا كله كنص واحد.", "`ReadAllLines` بترجع مصفوفة أسطر.", "`Exists` بتفحص وجود الملف."]},
  {"h": "القراءة سطر بسطر"},
  {"code": "using System;\nusing System.IO;\n\nclass Program\n{\n    static void Main()\n    {\n        string path = \"notes.txt\";\n\n        if (!File.Exists(path))\n        {\n            Console.WriteLine(\"الملف مش موجود\");\n            return;\n        }\n\n        using StreamReader reader = new StreamReader(path);\n        string? line;\n        int count = 0;\n\n        while ((line = reader.ReadLine()) is not null)\n        {\n            count++;\n            Console.WriteLine($\"{count}: {line}\");\n        }\n    }\n}", "file": "ReadLines.cs"},
  {"p": "`StreamReader` مع `using` بيقفل الملف تلقائياً في الآخر. مفيد للملفات الكبيرة لأنك مش بتحملها كلها في الذاكرة."},
  {"h": "الكتابة بالتدفق"},
  {"code": "using System;\nusing System.IO;\n\nclass Program\n{\n    static void Main()\n    {\n        using StreamWriter writer = new StreamWriter(\"log.txt\", append: true);\n\n        writer.WriteLine(\"تشغيل جديد\");\n        writer.WriteLine($\"الوقت: {DateTime.Now:HH:mm}\");\n    }\n}", "file": "WriteLines.cs"},
  {"h": "المسارات"},
  {"list": ["`Path.Combine(\"data\", \"notes.txt\")` بيبني مسار صح على أي نظام.", "`Path.GetExtension` و`GetFileName` للتعامل مع المسار.", "`Directory.CreateDirectory` بتنشئ مجلد.", "`Directory.GetFiles` بترجع ملفات مجلد بفلتر."]},
  {"tip": "دائماً استخدم `Path.Combine` بدل جمع النصوص بـ`\"\\\\\"` أو `\"/\"`. كده الكود بيشتغل على ويندوز ولينكس."},
  {"warn": "القراءة والكتابة على الملفات ممكن تفشل (صلاحيات، ملف مقفول). غلّف العمليات الحرجة بـ`try/catch` على `IOException`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين WriteAllText وAppendAllText؟", "o": ["الأولى بتستبدل المحتوى والتانية بتضيف", "مفيش فرق", "التانية أسرع", "الأولى للملفات الكبيرة"], "a": 0, "why": "الاستبدال مقابل الإضافة."},
  {"q": "ليه نستخدم StreamReader؟", "o": ["لقراءة الملفات الكبيرة سطر بسطر", "لأنه أسهل", "لكتابة الملفات", "لتحويل النوع"], "a": 0, "why": "بيوفر الذاكرة."},
  {"q": "إيه أفضل طريقة تبني مسار؟", "o": ["Path.Combine", "جمع نص بشرطة مائلة", "string.Format", "Replace"], "a": 0, "why": "بيتعامل مع اختلاف الأنظمة."}
 ]
},
{
 "id": 22, "phase": "الملفات والبيانات", "min": 14, "video": "",
 "title": "JSON بـSystem.Text.Json",
 "blocks": [
  {"p": "JSON صيغة تبادل بيانات في الويب. .NET فيها `System.Text.Json` جاهزة: بتحول كائناتك لنص JSON والعكس بدون حزم خارجية."},
  {"h": "تحويل كائن لنص"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Text.Json;\n\nrecord Lesson(string Title, int Minutes);\n\nclass Program\n{\n    static void Main()\n    {\n        List<Lesson> lessons = new List<Lesson>\n        {\n            new Lesson(\"الدوال\", 12),\n            new Lesson(\"الحلقات\", 13)\n        };\n\n        string json = JsonSerializer.Serialize(lessons);\n        Console.WriteLine(json);\n    }\n}", "file": "Serialize.cs"},
  {"p": "`Serialize` بتحول الكائن أو القائمة لنص JSON. أسماء الخصائص بتتحول زي ما هي (PascalCase) إلا لو ظبطت الخيارات."},
  {"h": "من نص لكائن"},
  {"code": "using System;\nusing System.Collections.Generic;\nusing System.Text.Json;\n\nrecord Lesson(string Title, int Minutes);\n\nclass Program\n{\n    static void Main()\n    {\n        string json = \"[{\\\"Title\\\":\\\"الدوال\\\",\\\"Minutes\\\":12}]\";\n\n        List<Lesson>? lessons = JsonSerializer.Deserialize<List<Lesson>>(json);\n\n        if (lessons is not null)\n        {\n            foreach (Lesson lesson in lessons)\n            {\n                Console.WriteLine($\"{lesson.Title} {lesson.Minutes}\");\n            }\n        }\n    }\n}", "file": "Deserialize.cs"},
  {"p": "`Deserialize` بترجع النوع المطلوب أو `null` لو النص فاضي. النص الغلط بيرمي `JsonException`، فغلّفه بـ`try/catch` لما يكون من مصدر خارجي."},
  {"h": "خيارات مفيدة"},
  {"code": "using System;\nusing System.Text.Json;\n\nclass Program\n{\n    static void Main()\n    {\n        var options = new JsonSerializerOptions\n        {\n            WriteIndented = true,\n            PropertyNamingPolicy = JsonNamingPolicy.CamelCase\n        };\n\n        string json = JsonSerializer.Serialize(new { Name = \"HTML\", Lessons = 50 }, options);\n        Console.WriteLine(json);\n    }\n}", "file": "Options.cs"},
  {"list": ["`WriteIndented` بيطلع JSON مقروء بمسافات.", "`PropertyNamingPolicy = CamelCase` بيطابق أسماء الويب.", "`PropertyNameCaseInsensitive = true` بيتقبل أي حالة أحرف.", "`JsonIgnore` على خاصية بيمنعها من التحويل."]},
  {"tip": "خلي شكل الـJSON متطابق مع الواجهة اللي بتستهلكه. `CamelCase` هو الشائع في JavaScript."},
  {"warn": "الـ`Deserialize` مش آمن على مدخل ضخم أو غريب. حدد أقصى حجم، واستخدم `try/catch` على `JsonException`، ومتثقش في أسماء الأنواع من مصدر خارجي."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله JsonSerializer.Serialize؟", "o": ["بتحول كائن لنص JSON", "بتحول نص لكائن", "بتقرا ملف", "بترتب قائمة"], "a": 0, "why": "الكائن ← نص."},
  {"q": "إيه اللي بترجعه Deserialize لو النص فاضي؟", "o": ["null", "كائن فاضي", "استثناء دايماً", "صفر"], "a": 0, "why": "بترجع null للحالة الفارغة."},
  {"q": "إيه فايدة PropertyNamingPolicy = CamelCase؟", "o": ["أسماء الخصائص تطلع بحالة الويب المتعارف عليها", "بتسرع التحويل", "بتمنع null", "بترتب الحقول"], "a": 0, "why": "تطابق أسماء الواجهة."}
 ]
},
{
 "id": 23, "phase": "غير المتزامن", "min": 15, "video": "",
 "title": "async وawait: كود غير معطّل",
 "blocks": [
  {"p": "العمليات زي الشبكة والملفات بتاخد وقت. `async/await` بتخلي البرنامج يشتغل على حاجة تانية أثناء الانتظار بدل ما يوقف الخيط كله."},
  {"h": "دالة async"},
  {"code": "using System;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task<int> LoadCountAsync()\n    {\n        await Task.Delay(100);\n        return 3;\n    }\n\n    static async Task Main()\n    {\n        int count = await LoadCountAsync();\n        Console.WriteLine(count);\n    }\n}", "file": "Async.cs"},
  {"p": "الدالة اللي فيها `await` لازم تكون `async` ونوع إرجاعها `Task` أو `Task<T>`. `await` بتوقف الدالة دي بس، مش البرنامج كله."},
  {"h": "المكسب الحقيقي"},
  {"code": "using System;\nusing System.Diagnostics;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task WorkAsync(string name, int ms)\n    {\n        await Task.Delay(ms);\n        Console.WriteLine($\"خلص {name}\");\n    }\n\n    static async Task Main()\n    {\n        var watch = Stopwatch.StartNew();\n\n        Task a = WorkAsync(\"أ\", 300);\n        Task b = WorkAsync(\"ب\", 300);\n\n        await Task.WhenAll(a, b);\n        Console.WriteLine($\"{watch.ElapsedMilliseconds} مللي\");\n    }\n}", "file": "Parallel.cs"},
  {"p": "الاتنين بيشتغلوا مع بعض، فالوقت الكلي قريب من ٣٠٠ مللي مش ٦٠٠. `Task.WhenAll` بتنتظرهم كلهم وترجع لما يخلصوا."},
  {"h": "قواعد مهمة"},
  {"list": ["متعملش `.Result` أو `.Wait()` على مهمة async — ده بيقفل الخيط وممكن يعمل deadlock.", "`async void` للحدث (event handler) بس، وغير كده `async Task`.", "استخدم `ConfigureAwait(false)` في المكتبات لو مش محتاج نفس الـcontext.", "الدالة اللي مش بتحتاج await متعملهاش async.", "`Task.Delay` مش زي `Thread.Sleep`: الأولانية مش بتقفل الخيط."]},
  {"h": "التعامل مع الأخطاء"},
  {"code": "using System;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task FailAsync()\n    {\n        await Task.Delay(10);\n        throw new InvalidOperationException(\"فشل الطلب\");\n    }\n\n    static async Task Main()\n    {\n        try\n        {\n            await FailAsync();\n        }\n        catch (InvalidOperationException ex)\n        {\n            Console.WriteLine(ex.Message);\n        }\n    }\n}", "file": "AsyncErrors.cs"},
  {"tip": "فكر في `await` كأنها «سيبه يكمل وارجع لي بعدين». الكود بعدها بيتنفذ لما المهمة تخلص، والخيط بيتحرر في النص."},
  {"warn": "`async void` بيخفي الاستثناءات: مش هتقدر تنتظرها ولا تلتقط خطأها بسهولة. استخدمها للـevent handlers بس."}
 ],
 "quiz": [
  {"q": "إيه نوع إرجاع دالة async بترجع قيمة؟", "o": ["Task<T>", "void دايماً", "T", "Task بلا نوع"], "a": 0, "why": "القيمة بتتحط جوه Task."},
  {"q": "إيه فايدة await؟", "o": ["بتنتظر المهمة بدون قفل الخيط", "بتقفل الخيط", "بتشغّل مهمة جديدة", "بتلغي المهمة"], "a": 0, "why": "بتحرر الخيط أثناء الانتظار."},
  {"q": "ليه نتجنب .Result؟", "o": ["بيقفل الخيط وممكن يعمل deadlock", "أبطأ شوية بس", "مش موجود", "بيرمي دايماً"], "a": 0, "why": "الانتظار المتزامن خطر في تطبيقات حقيقية."}
 ]
},
{
 "id": 24, "phase": "غير المتزامن", "min": 14, "video": "",
 "title": "Task وWhenAll وإلغاء العمل",
 "blocks": [
  {"p": "`Task` تمثل عمل جاري. تقدر تشغّل أكتر من مهمة مع بعض، تستنى واحدة أو كلهم، وتلغي عمل طويل بـ`CancellationToken`."},
  {"h": "WhenAll وWhenAny"},
  {"code": "using System;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task<int> DoubleAsync(int value)\n    {\n        await Task.Delay(50);\n        return value * 2;\n    }\n\n    static async Task Main()\n    {\n        Task<int> first = DoubleAsync(1);\n        Task<int> second = DoubleAsync(2);\n\n        int[] all = await Task.WhenAll(first, second);\n        Console.WriteLine(string.Join(\",\", all));\n\n        Task<int> done = await Task.WhenAny(first, second);\n        Console.WriteLine(await done);\n    }\n}", "file": "WhenAll.cs"},
  {"p": "`WhenAll` بتستنى الكل وبترجع مصفوفة نتايج. `WhenAny` بترجع أول مهمة خلصت، مفيدة لما تعمل أكتر من مصدر وتاخد الأسرع."},
  {"h": "الإلغاء"},
  {"code": "using System;\nusing System.Threading;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task WorkAsync(CancellationToken token)\n    {\n        for (int i = 0; i < 10; i++)\n        {\n            token.ThrowIfCancellationRequested();\n            await Task.Delay(50, token);\n        }\n    }\n\n    static async Task Main()\n    {\n        using var source = new CancellationTokenSource(200);\n\n        try\n        {\n            await WorkAsync(source.Token);\n        }\n        catch (OperationCanceledException)\n        {\n            Console.WriteLine(\"اتلغى\");\n        }\n    }\n}", "file": "Cancel.cs"},
  {"p": "`CancellationTokenSource` بيولّد توكن ويلغيه بعد وقت أو بنداء `Cancel()`. الدالة بتفحص التوكن وتوقف بأدب."},
  {"h": "حالات المهمة"},
  {"list": ["`Status` بتقول حالة المهمة (Running, RanToCompletion, Faulted, Canceled).", "`IsCompleted` بتفحص لو خلصت.", "`IsFaulted` بتفحص لو حصل خطأ.", "`Exception` بتحتوي الخطأ بعد `Wait` أو `await`.", "`Task.Run` بتشغّل كود متزامن على خيط من الـthread pool."]},
  {"h": "Task.Run"},
  {"code": "using System;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task Main()\n    {\n        int result = await Task.Run(() =>\n        {\n            int total = 0;\n            for (int i = 1; i <= 100; i++)\n            {\n                total += i;\n            }\n            return total;\n        });\n\n        Console.WriteLine(result);\n    }\n}", "file": "TaskRun.cs"},
  {"tip": "`Task.Run` للحسابات الثقيلة على المعالج. للشبكة والملفات استخدم الـAPI غير المتزامن الجاهز مباشرة بدون `Task.Run`."},
  {"warn": "متستخدمش `async` مع عمليات بتقفل الخيط (زي `Thread.Sleep`) وتفتكر إنك كسبت شيء. لازم العملية نفسها تكون غير محجوبة."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين WhenAll وWhenAny؟", "o": ["الأولى تستنى الكل والتانية أول واحدة تخلص", "مفيش فرق", "التانية تستنى الكل", "الأولى تلغي المهام"], "a": 0, "why": "كل واحدة بترجع حسب الهدف."},
  {"q": "إيه فايدة CancellationToken؟", "o": ["إلغاء عمل غير متزامن بأمان", "تسريع العمل", "تحويل النوع", "إعادة المحاولة"], "a": 0, "why": "بيمرر طلب إلغاء."},
  {"q": "إمتى نستخدم Task.Run؟", "o": ["لحساب ثقيل على المعالج", "لأي دالة async", "لقراءة ملف صغير", "للشبكة دايماً"], "a": 0, "why": "لنقل العمل لخيط آخر."}
 ]
},
{
 "id": 25, "phase": "غير المتزامن", "min": 15, "video": "",
 "title": "HttpClient: كلام مع API",
 "blocks": [
  {"p": "`HttpClient` بتطلب من سيرفر وتقرا الرد. في C# كل الطلبات غير متزامنة، فمش بتقفل البرنامج وانت مستني."},
  {"h": "طلب GET"},
  {"code": "using System;\nusing System.Net.Http;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task Main()\n    {\n        using HttpClient client = new HttpClient();\n\n        string body = await client.GetStringAsync(\"https://example.com\");\n        Console.WriteLine(body.Length);\n    }\n}", "file": "HttpGet.cs"},
  {"p": "`GetStringAsync` بترجع النص. لو محتاج حالة الرد والهيدرز، استخدم `GetAsync` واقرا `StatusCode` و`Content`."},
  {"h": "قراءة الرد بالتفصيل"},
  {"code": "using System;\nusing System.Net.Http;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task Main()\n    {\n        using HttpClient client = new HttpClient();\n        using HttpResponseMessage response = await client.GetAsync(\"https://example.com\");\n\n        Console.WriteLine((int)response.StatusCode);\n\n        if (response.IsSuccessStatusCode)\n        {\n            string body = await response.Content.ReadAsStringAsync();\n            Console.WriteLine(body.Length);\n        }\n    }\n}", "file": "HttpStatus.cs"},
  {"h": "إرسال JSON"},
  {"code": "using System;\nusing System.Net.Http;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Tasks;\n\nclass Program\n{\n    static async Task Main()\n    {\n        using HttpClient client = new HttpClient();\n\n        string json = JsonSerializer.Serialize(new { Name = \"بشوي\" });\n        using StringContent content = new StringContent(json, Encoding.UTF8, \"application/json\");\n\n        using HttpResponseMessage response = await client.PostAsync(\"https://httpbin.org/post\", content);\n        Console.WriteLine((int)response.StatusCode);\n    }\n}", "file": "HttpPost.cs"},
  {"p": "`StringContent` بتحط النص مع نوع المحتوى. النوع `application/json` مهم عشان السيرفر يفهم إنه JSON."},
  {"h": "قواعد الاستخدام"},
  {"list": ["`HttpClient` بيتعمل مرة واحدة ويعيش طول عمر التطبيق (أو يُدار بمصنع).", "متعملش `new HttpClient()` في كل طلب؛ ده بيستهلك sockets.", "حدد `Timeout` عشان الطلب ما يعلّقش.", "افحص `StatusCode` مش بس النص.", "استخدم `CancellationToken` لإلغاء الطلبات الطويلة."]},
  {"tip": "في التطبيقات الحقيقية استخدم `IHttpClientFactory` (مع Dependency Injection) لإدارة الاتصالات وإعادة المحاولة."},
  {"warn": "الطلبات الخارجية ممكن ترجع ٤٠٤ أو ٥٠٠ أو HTML مش JSON. افحص الحالة وتعامل مع الاستثناء `HttpRequestException`."}
 ],
 "quiz": [
  {"q": "إيه أفضل طريقة لقراءة رد HTTP كامل؟", "o": ["GetAsync مع فحص StatusCode", "GetStringAsync دايماً", "HttpClient بدون await", "ReadLine"], "a": 0, "why": "بيدي الحالة والمحتوى."},
  {"q": "ليه نعمل HttpClient مرة واحدة؟", "o": ["لتجنب استهلاك sockets", "لأنه أسهل", "لأنه أسرع في الترجمة", "لأنه إجباري"], "a": 0, "why": "إعادة الإنشاء بتستهلك موارد."},
  {"q": "إيه نوع محتوى JSON الصح؟", "o": ["application/json", "text/plain", "application/xml", "text/html"], "a": 0, "why": "بيقوله إن الجسم JSON."}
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
 21: _ex(
  'اكتب ملف نصي فيه سطرين بـFile.WriteAllText، اقراه بـFile.ReadAllLines واطبع كل سطر مع رقمه، بعدها ضيف سطر بـAppendAllText.',
  '''using System;
using System.IO;

class Program
{
    static void Main()
    {
        string path = Path.Combine("data", "notes.txt");
        Directory.CreateDirectory("data");

        File.WriteAllText(path, "HTML 50\\nCSS 50\\n");

        int number = 0;
        foreach (string line in File.ReadAllLines(path))
        {
            number++;
            Console.WriteLine($"{number}: {line}");
        }

        File.AppendAllText(path, "JS 60\\n");
        Console.WriteLine(File.Exists(path));
    }
}''',
  [{'t': 'فيه WriteAllText', 'js': "return /File\\.WriteAllText\\(path/.test(code);"},
   {'t': 'فيه ReadAllLines مع foreach', 'js': "return /File\\.ReadAllLines\\(path\\)/.test(code)&&/foreach \\(string line in/.test(code);"},
   {'t': 'فيه AppendAllText', 'js': "return /File\\.AppendAllText\\(path/.test(code);"}]),
 22: _ex(
  'اعمل record Lesson، حوّل قائمة دروس لنص JSON بـJsonSerializer.Serialize، ثم حوّل النص تاني لقائمة بـDeserialize واطبع العناصر مع فحص null.',
  '''using System;
using System.Collections.Generic;
using System.Text.Json;

record Lesson(string Title, int Minutes);

class Program
{
    static void Main()
    {
        List<Lesson> lessons = new List<Lesson> { new Lesson("الدوال", 12) };

        string json = JsonSerializer.Serialize(lessons);
        Console.WriteLine(json);

        List<Lesson>? back = JsonSerializer.Deserialize<List<Lesson>>(json);

        if (back is not null)
        {
            foreach (Lesson lesson in back)
            {
                Console.WriteLine($"{lesson.Title} {lesson.Minutes}");
            }
        }
    }
}''',
  [{'t': 'فيه Serialize', 'js': "return /JsonSerializer\\.Serialize\\(lessons\\)/.test(code);"},
   {'t': 'فيه Deserialize مع فحص null', 'js': "return /JsonSerializer\\.Deserialize<List<Lesson>>\\(json\\)/.test(code)&&/back is not null/.test(code);"},
   {'t': 'فيه using System.Text.Json', 'js': "return /using System\\.Text\\.Json;/.test(code);"}]),
 23: _ex(
  'اكتب دالة async بترجع Task<int> وتنتظر Task.Delay قبل ما ترجع قيمة، واستدعها من Main بـawait واطبع الناتج.',
  '''using System;
using System.Threading.Tasks;

class Program
{
    static async Task<int> LoadCountAsync()
    {
        await Task.Delay(100);
        return 3;
    }

    static async Task Main()
    {
        int count = await LoadCountAsync();
        Console.WriteLine(count);
    }
}''',
  [{'t': 'فيه دالة async Task<int>', 'js': "return /static async Task<int> LoadCountAsync\\(\\)/.test(code);"},
   {'t': 'فيه await Task.Delay', 'js': "return /await Task\\.Delay\\(100\\)/.test(code);"},
   {'t': 'النداء بـawait في Main', 'js': "return /static async Task Main\\(\\)/.test(code)&&/await LoadCountAsync\\(\\)/.test(code);"}]),
 24: _ex(
  'شغّل مهمتين async مع بعض، استنى الاتنين بـTask.WhenAll واطبع النتايج، وبعدها جرّب إلغاء عمل بـCancellationTokenSource مع catch على OperationCanceledException.',
  '''using System;
using System.Threading;
using System.Threading.Tasks;

class Program
{
    static async Task<int> DoubleAsync(int value)
    {
        await Task.Delay(50);
        return value * 2;
    }

    static async Task Main()
    {
        Task<int> first = DoubleAsync(1);
        Task<int> second = DoubleAsync(2);

        int[] all = await Task.WhenAll(first, second);
        Console.WriteLine(string.Join(",", all));

        using var source = new CancellationTokenSource(50);

        try
        {
            await Task.Delay(500, source.Token);
        }
        catch (OperationCanceledException)
        {
            Console.WriteLine("اتلغى");
        }
    }
}''',
  [{'t': 'فيه Task.WhenAll', 'js': "return /await Task\\.WhenAll\\(first, second\\)/.test(code);"},
   {'t': 'فيه CancellationTokenSource', 'js': "return /new CancellationTokenSource\\(50\\)/.test(code);"},
   {'t': 'فيه catch على OperationCanceledException', 'js': "return /catch \\(OperationCanceledException\\)/.test(code);"}]),
 25: _ex(
  'استخدم HttpClient في دالة async Main: طلب GET مع فحص IsSuccessStatusCode، وطباعة طول النص، وتحديد Timeout للعميل.',
  '''using System;
using System.Net.Http;
using System.Threading.Tasks;

class Program
{
    static async Task Main()
    {
        using HttpClient client = new HttpClient();
        client.Timeout = TimeSpan.FromSeconds(10);

        using HttpResponseMessage response = await client.GetAsync("https://example.com");

        if (response.IsSuccessStatusCode)
        {
            string body = await response.Content.ReadAsStringAsync();
            Console.WriteLine(body.Length);
        }
    }
}''',
  [{'t': 'فيه HttpClient مع Timeout', 'js': "return /new HttpClient\\(\\)/.test(code)&&/client\\.Timeout/.test(code);"},
   {'t': 'فيه GetAsync مع فحص الحالة', 'js': "return /await client\\.GetAsync\\(/.test(code)&&/IsSuccessStatusCode/.test(code);"},
   {'t': 'فيه قراءة المحتوى', 'js': "return /ReadAsStringAsync\\(\\)/.test(code);"}]),
}
