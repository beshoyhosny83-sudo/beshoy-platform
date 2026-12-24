# -*- coding: utf-8 -*-
# كورس C# — الدروس 1 إلى 5

LESSONS = [
{
 "id": 1, "phase": "البداية", "min": 12, "video": "",
 "title": "C# إيه و.NET إيه",
 "blocks": [
  {"p": "C# لغة من مايكروسوفت بتشتغل على .NET: سريعة، آمنة في الأنواع، وبتستخدم في الويب والموبايل والألعاب (Unity) وبرامج سطح المكتب."},
  {"h": "أول برنامج"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        Console.WriteLine(\"أهلاً بيك في C#\");\n    }\n}", "file": "Program.cs"},
  {"p": "`using System;` بتجيب مكتبة الأساس (فيه `Console`). `Main` هي نقطة البداية، و`Console.WriteLine` بتطبع سطر."},
  {"h": "الترجمة والتشغيل"},
  {"code": "dotnet new console -o myapp\ncd myapp\ndotnet run", "file": "terminal.txt"},
  {"list": ["`dotnet new console` بينشئ مشروع كونسول.", "`dotnet run` بيترجم ويشغّل بأمر واحد.", "`dotnet build` بيترجم بس.", "الملفات بتنتهي بـ`.cs` والمشروع ملف `.csproj`."]},
  {"h": "مكونات .NET"},
  {"list": ["CLR: بيشغّل الكود ويدير الذاكرة تلقائياً (garbage collector).", "BCL: مكتبة قياسية كبيرة (نصوص، ملفات، شبكة، JSON).", "NuGet: مستودع الحزم.", "ASP.NET Core للويب، وMAUI/Unity للواجهات والألعاب."]},
  {"h": "ليه C#؟"},
  {"list": ["إدارة ذاكرة تلقائية بدون مؤشرات يدوية.", "أنواع قوية بتلقط أخطاء وقت الترجمة.", "LINQ بيخلي التعامل مع البيانات أوضح.", "`async/await` بتخلي الكود المتزامن مقروء.", "منصة واحدة تشتغل على ويندوز ولينكس وماك."]},
  {"tip": "ابدأ بمشروع كونسول صغير. C# بتتعلم بالكتابة مش بقراءة الفصول، وكل درس هنا فيه كود تشغّله."},
  {"warn": "متعتمدش على `Console.ReadLine` في اختبارات آلية؛ المدخل هيتعلق. خزّن القيم في متغيرات واختبر الدوال."}
 ],
 "quiz": [
  {"q": "إيه نقطة بداية برنامج C#؟", "o": ["الدالة Main", "الدالة Start", "أول سطر في الملف", "ملف csproj"], "a": 0, "why": "التنفيذ بيبدأ من Main."},
  {"q": "إيه علاقة C# بمنصة .NET؟", "o": ["منصة تشغيل ومكتبة C# بتشتغل عليها", "لغة برمجة تانية", "محرر نصوص", "قاعدة بيانات"], "a": 0, "why": "C# لغة و.NET المنصة اللي بتشغلها."},
  {"q": "إيه الأمر اللي بيشغّل المشروع؟", "o": ["dotnet run", "dotnet new", "dotnet build only", "csc run"], "a": 0, "why": "dotnet run بيترجم ويشغّل."}
 ]
},
{
 "id": 2, "phase": "البداية", "min": 13, "video": "",
 "title": "المتغيرات والأنواع وvar",
 "blocks": [
  {"p": "C# لغة ثابتة الأنواع: كل متغير ليه نوع معروف وقت الترجمة. النوع الغلط بيتلقط قبل التشغيل."},
  {"h": "الأنواع الأساسية"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int lessons = 40;\n        double price = 19.5;\n        bool done = false;\n        char grade = 'A';\n        string title = \"الدوال\";\n\n        Console.WriteLine(title);\n        Console.WriteLine(lessons);\n        Console.WriteLine(price);\n        Console.WriteLine(done);\n        Console.WriteLine(grade);\n    }\n}", "file": "Program.cs"},
  {"p": "`int` للأعداد الصحيحة، `double` للعشرية، `bool` لصح/غلط، `char` لحرف واحد، `string` للنص. النص دايماً بين علامتي تنصيص مزدوجة والحرف بعلامة فردية."},
  {"h": "var"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        var count = 7;\n        var ratio = 2.5;\n        var name = \"بشوي\";\n        var flag = true;\n\n        Console.WriteLine($\"{count} {ratio} {name} {flag}\");\n    }\n}", "file": "VarDemo.cs"},
  {"p": "`var` مش «بدون نوع»: المترجم بيستنتج النوع من القيمة، والنوع ثابت بعد كده. `var x = 5;` بعدها `x = \"نص\";` خطأ ترجمة."},
  {"h": "الثوابت"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        const int MaxLessons = 40;\n        const double TaxRate = 0.14;\n\n        double price = 100 * (1 + TaxRate);\n\n        Console.WriteLine($\"{MaxLessons} درس، السعر {price}\");\n    }\n}", "file": "Consts.cs"},
  {"h": "قواعد التسمية"},
  {"list": ["المتغيرات: camelCase زي `lessonCount`.", "الثوابت والخصائص: PascalCase زي `MaxLessons`.", "الأسماء توضح المعنى: `days` أحسن من `d`.", "استخدم `int` للعدّ، و`decimal` للفلوس.", "`var` لما النوع واضح من اليمين."]},
  {"tip": "استخدم `decimal` للأسعار والفلوس مش `double`، لأن `double` فيه أخطاء تقريب بتظهر في الحسابات المالية."},
  {"warn": "الأنواع في C# مش بتتحول لوحدها زي بعض اللغات. `int x = \"5\"` خطأ، ولازم تحويل صريح زي ما هنشوف في الدرس الجاي."}
 ],
 "quiz": [
  {"q": "إيه نوع var؟", "o": ["بيستنتج من القيمة ويثبت بعدها", "بيتغير في أي وقت", "نوع نصي دايماً", "مكافئ لـobject دايماً"], "a": 0, "why": "المترجم بيحدد النوع مرة واحدة."},
  {"q": "إيه النوع المناسب للفلوس؟", "o": ["decimal", "double", "float", "int"], "a": 0, "why": "decimal بيقلل أخطاء التقريب العشري."},
  {"q": "إيه فايدة const؟", "o": ["قيمة ثابتة مينفعش تتغير بعد التعريف", "متغير سريع", "متغير مش نوعه محدد", "متغير محلي فقط"], "a": 0, "why": "المترجم بيمنع أي تعديل بعد التعريف."}
 ]
},
{
 "id": 3, "phase": "البداية", "min": 13, "video": "",
 "title": "النصوص وstring interpolation",
 "blocks": [
  {"p": "`string` نوع مرجعي بيمثل نص ثابت. كل عمليات التعديل بترجع نص جديد، والأصل بيفضل زي ما هو."},
  {"h": "تكوين النصوص"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string first = \"بشوي\";\n        string last = \"حسني\";\n\n        string full = first + \" \" + last;\n        string greeting = $\"مرحباً {full}\";\n\n        Console.WriteLine(greeting);\n        Console.WriteLine($\"الاسم فيه {full.Length} حرف\");\n    }\n}", "file": "Strings.cs"},
  {"p": "`$\"...{variable}...\"` هي string interpolation: أنضف من الجمع بـ`+` وأسهل في القراءة. تقدر تحط تعبير جوه الأقواس زي `{full.Length}`."},
  {"h": "عمليات على النص"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string text = \"  C# لغة قوية  \";\n\n        Console.WriteLine(text.Trim());\n        Console.WriteLine(text.Trim().ToUpper());\n        Console.WriteLine(text.Contains(\"لغة\"));\n        Console.WriteLine(text.Replace(\"قوية\", \"سريعة\").Trim());\n        Console.WriteLine(string.Join(\" | \", new[] { \"HTML\", \"CSS\", \"JS\" }));\n    }\n}", "file": "StringOps.cs"},
  {"h": "التقسيم والفحص"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string line = \"HTML,50\";\n        string[] parts = line.Split(',');\n\n        Console.WriteLine(parts[0]);\n        Console.WriteLine(parts[1]);\n        Console.WriteLine(string.IsNullOrWhiteSpace(\"   \"));\n    }\n}", "file": "Split.cs"},
  {"p": "`Split` بترجع مصفوفة، و`IsNullOrWhiteSpace` بترجع true للنص الفاضي أو المسافات بس. استخدمها قبل أي فحص نصي."},
  {"h": "نصوص متعددة الأسطر"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string message = \"\"\"\n            السطر الأول\n            السطر التاني\n            \"\"\";\n\n        Console.WriteLine(message);\n    }\n}", "file": "RawStrings.cs"},
  {"tip": "لو بتجمع نص في حلقة طويلة، استخدم `StringBuilder` من `System.Text`. الجمع بـ`+` بينشئ نص جديد كل مرة."},
  {"warn": "مقارنة النصوص بحساسية الحالة بتفرق: `==` بيفرّق بين \"C#\" و\"c#\". لو مش مهم، استخدم `Equals(other, StringComparison.OrdinalIgnoreCase)`."}
 ],
 "quiz": [
  {"q": "إيه أفضل طريقة لتكوين نص من متغيرات؟", "o": ["$\"مرحباً {name}\"", "name + \"مرحباً\"", "Console.Print", "string.Set"], "a": 0, "why": "الـinterpolation أوضح وأقل خطأ."},
  {"q": "إيه اللي بترجعه Split؟", "o": ["مصفوفة من الأجزاء", "نص واحد", "رقم", "bool"], "a": 0, "why": "بتقسم النص لعدة أجزاء."},
  {"q": "ليه نستخدم StringBuilder في الحلقات؟", "o": ["لتجنب إنشاء نص جديد كل مرة", "لأنه أسهل في القراءة", "لأنه بيدعم العربية", "لأنه أسرع في القراءة"], "a": 0, "why": "الجمع بـ+ بينشئ كائنات كتير."}
 ]
},
{
 "id": 4, "phase": "البداية", "min": 13, "video": "",
 "title": "التحويلات: Parse وTryParse وConvert",
 "blocks": [
  {"p": "المدخلات بتيجي كنص دايماً (من المستخدم أو ملف). C# مش بتحول لوحدها، فمحتاج تحويل صريح مع فحص."},
  {"h": "التحويل المباشر"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int lessons = int.Parse(\"40\");\n        double price = double.Parse(\"19.5\");\n        bool ok = bool.Parse(\"true\");\n\n        Console.WriteLine($\"{lessons} {price} {ok}\");\n    }\n}", "file": "Parse.cs"},
  {"p": "`Parse` بترمي استثناء لو النص مش صالح. مناسبة لما تكون متأكد من المدخل (زي قيمة ثابتة في الكود)."},
  {"h": "التحويل الآمن"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string input = \"abc\";\n\n        if (int.TryParse(input, out int number))\n        {\n            Console.WriteLine($\"الرقم {number}\");\n        }\n        else\n        {\n            Console.WriteLine(\"المدخل مش رقم\");\n        }\n    }\n}", "file": "TryParse.cs"},
  {"p": "`TryParse` بترجع `bool` وبتحط النتيجة في `out`. مفيش استثناء، وده الشكل الصح لمدخل المستخدم."},
  {"h": "Convert والتحويل الصريح"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int fromString = Convert.ToInt32(\"12\");\n        double price = 19.9;\n        int whole = (int)price;\n        string text = 42.ToString();\n\n        Console.WriteLine($\"{fromString} {whole} {text}\");\n    }\n}", "file": "Convert.cs"},
  {"list": ["`Convert.ToInt32` بتشتغل مع نص و`null` (بترجع 0 لـnull).", "`(int)price` بتحذف الكسر مش بتقرّب.", "`Math.Round(price)` بتقرّب لأقرب صحيح.", "`42.ToString()` بتحول رقم لنص."]},
  {"h": "الثقافة (culture)"},
  {"p": "الفاصلة العشرية بتختلف بين الثقافات: 19.5 في الإنجليزية و19,5 في بعض اللغات. لو بتقرا ملف، حدد الثقافة صراحة: `double.Parse(text, CultureInfo.InvariantCulture)`."},
  {"tip": "قاعدة: مدخل مستخدم → `TryParse`. قيمة داخلية معروفة → `Parse`. تحويل بين أنواع رقمية → تحويل صريح."},
  {"warn": "`int.Parse(null)` بترمي استثناء، و`Convert.ToInt32(null)` بترجع 0. الفرق ده بيسيب أخطاء صامتة لو مش واخد بالك."}
 ],
 "quiz": [
  {"q": "إيه الأفضل لمدخل مستخدم؟", "o": ["int.TryParse", "int.Parse", "Convert.ToInt32", "(int)input"], "a": 0, "why": "بترجع bool بدون استثناء."},
  {"q": "إيه اللي بتعمله (int)19.9؟", "o": ["بترجع 19 (حذف الكسر)", "بترجع 20", "خطأ ترجمة", "بترمي استثناء"], "a": 0, "why": "التحويل الصريح بيقطع الكسر."},
  {"q": "ليه نحدد CultureInfo عند قراءة ملف؟", "o": ["لأن الفاصلة العشرية تختلف بين الثقافات", "لأنه أسرع", "لأنه إجباري", "لتحويل النص لعربي"], "a": 0, "why": "19.5 و19,5 مش نفس النص."}
 ]
},
{
 "id": 5, "phase": "البداية", "min": 13, "video": "",
 "title": "الشروط وswitch",
 "blocks": [
  {"p": "الشروط بتحدد مسار التنفيذ. C# فيها `if/else` التقليدية و`switch` العبارة و`switch` التعبير الحديث."},
  {"h": "if وelse"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int score = 85;\n\n        if (score >= 90)\n        {\n            Console.WriteLine(\"امتياز\");\n        }\n        else if (score >= 70)\n        {\n            Console.WriteLine(\"ناجح\");\n        }\n        else\n        {\n            Console.WriteLine(\"راسب\");\n        }\n    }\n}", "file": "If.cs"},
  {"p": "الشرط لازم يكون `bool` صريح. C# مش بتقبل رقم مكان الشرط زي C، وده بيمنع أخطاء كتير."},
  {"h": "switch تعبير"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int score = 85;\n\n        string grade = score switch\n        {\n            >= 90 => \"A\",\n            >= 70 => \"B\",\n            >= 50 => \"C\",\n            _ => \"F\"\n        };\n\n        Console.WriteLine(grade);\n    }\n}", "file": "SwitchExpr.cs"},
  {"p": "`switch` التعبير بيرجع قيمة، و`_` معناها «أي حالة تانية». أنضف من سلسلة if طويلة وبيضمن إن كل الحالات متغطية."},
  {"h": "switch على نص أو enum"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        string course = \"css\";\n\n        switch (course)\n        {\n            case \"html\":\n            case \"css\":\n                Console.WriteLine(\"أساس الواجهات\");\n                break;\n            case \"js\":\n                Console.WriteLine(\"تفاعل\");\n                break;\n            default:\n                Console.WriteLine(\"كورس تاني\");\n                break;\n        }\n    }\n}", "file": "SwitchCase.cs"},
  {"list": ["كل `case` لازم تنتهي بـ`break` أو `return` أو `goto`.", "الحالات المتعددة بتتجمع بـ`case` متكررة بدون كود بينها.", "`default` بتمسك أي حالة مش مذكورة.", "من C# 8 تقدر تستخدم `switch` تعبير في معظم الحالات."]},
  {"h": "العمليات المنطقية"},
  {"code": "using System;\n\nclass Program\n{\n    static void Main()\n    {\n        int age = 22;\n        bool hasId = true;\n\n        if (age >= 18 && hasId)\n        {\n            Console.WriteLine(\"مسموح\");\n        }\n\n        if (age < 18 || !hasId)\n        {\n            Console.WriteLine(\"مرفوض\");\n        }\n    }\n}", "file": "Logic.cs"},
  {"tip": "لو عندك أكتر من شرطين على نفس المتغير، `switch` تعبير بيبقى أوضح من if متسلسلة."},
  {"warn": "نسيان `break` في `switch` العبارة بيدي خطأ ترجمة في C# (مش سلوك صامت زي C)، وده مكسب أمان."}
 ],
 "quiz": [
  {"q": "إيه شكل switch التعبير؟", "o": ["بيرجع قيمة لكل حالة بـ=>", "بيكرر كود", "بيحتاج break دايماً", "للأرقام بس"], "a": 0, "why": "بترجع قيمة و`_` للحالة الافتراضية."},
  {"q": "إيه معنى _ في switch تعبير؟", "o": ["الحالة الافتراضية", "متغير مهمل فقط", "خطأ", "نهاية الدالة"], "a": 0, "why": "بتمسك أي قيمة مش مطابقة."},
  {"q": "هل C# بتقبل رقم مكان الشرط في if؟", "o": ["لأ، لازم bool صريح", "أي رقم غير صفر صحيح", "بتقبل النص", "بتقبل null"], "a": 0, "why": "C# صارمة في نوع الشرط."}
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
 1: _ex(
  'اكتب برنامج C# فيه class Program وstatic void Main بيطبع سطر ترحيب بـConsole.WriteLine، وفيه using System في الأول.',
  '''using System;

class Program
{
    static void Main()
    {
        Console.WriteLine("أهلاً بيك في C#");
    }
}''',
  [{'t': 'فيه using System', 'js': "return /using System;/.test(code);"},
   {'t': 'فيه static void Main', 'js': "return /static void Main\\(\\)/.test(code);"},
   {'t': 'بيطبع بـConsole.WriteLine', 'js': "return /Console\\.WriteLine\\(/.test(code);"}]),
 2: _ex(
  'عرّف متغيرات int وdouble وbool وstring، وعرّف ثابت const للحد الأقصى، واطبعهم كلهم في سطر واحد بـinterpolation.',
  '''using System;

class Program
{
    static void Main()
    {
        int lessons = 40;
        double price = 19.5;
        bool done = false;
        string title = "الدوال";
        const int MaxLessons = 40;

        Console.WriteLine($"{title} {lessons} {price} {done} {MaxLessons}");
    }
}''',
  [{'t': 'فيه int وdouble وbool وstring', 'js': "return /int lessons/.test(code)&&/double price/.test(code)&&/bool done/.test(code)&&/string title/.test(code);"},
   {'t': 'فيه const', 'js': "return /const int MaxLessons = 40;/.test(code);"},
   {'t': 'الطباعة بـinterpolation', 'js': "return /\\$\\\"\\{title\\}/.test(code);"}]),
 3: _ex(
  'خد نص فيه مسافات زايدة، اعمل Trim وToUpper واطبع الطول، وقسّم نص فيه فاصلة بـSplit واطبع الأجزاء.',
  '''using System;

class Program
{
    static void Main()
    {
        string text = "  C# لغة قوية  ";
        string clean = text.Trim();

        Console.WriteLine(clean.ToUpper());
        Console.WriteLine(clean.Length);

        string[] parts = "HTML,50".Split(',');
        Console.WriteLine(parts[0]);
        Console.WriteLine(parts[1]);
    }
}''',
  [{'t': 'فيه Trim وToUpper', 'js': "return /\\.Trim\\(\\)/.test(code)&&/\\.ToUpper\\(\\)/.test(code);"},
   {'t': 'فيه Split على الفاصلة', 'js': "return /\\.Split\\(','\\)/.test(code);"},
   {'t': 'بيطبع الطول Length', 'js': "return /clean\\.Length/.test(code);"}]),
 4: _ex(
  'خد نص من المستخدم كمتغير، حاول تحوله لرقم بـTryParse مع فحص النتيجة، ولو نجح اطبع الرقم مضروب في ٢، ولو فشل اطبع رسالة خطأ.',
  '''using System;

class Program
{
    static void Main()
    {
        string input = "21";

        if (int.TryParse(input, out int number))
        {
            Console.WriteLine(number * 2);
        }
        else
        {
            Console.WriteLine("المدخل مش رقم");
        }
    }
}''',
  [{'t': 'فيه TryParse مع out', 'js': "return /int\\.TryParse\\(input, out int number\\)/.test(code);"},
   {'t': 'فيه فحص النتيجة if/else', 'js': "return /if \\(int\\.TryParse/.test(code)&&/else/.test(code);"},
   {'t': 'الحساب في حالة النجاح', 'js': "return /number \\* 2/.test(code);"}]),
 5: _ex(
  'خد درجة في متغير، اطبع التقدير بـswitch تعبير (٩٠+ A، ٧٠+ B، ٥٠+ C، غير كده F)، وفي حالة أقل من صفر اطبع رسالة رفض بـif.',
  '''using System;

class Program
{
    static void Main()
    {
        int score = 85;

        if (score < 0)
        {
            Console.WriteLine("درجة غير صالحة");
            return;
        }

        string grade = score switch
        {
            >= 90 => "A",
            >= 70 => "B",
            >= 50 => "C",
            _ => "F"
        };

        Console.WriteLine(grade);
    }
}''',
  [{'t': 'فيه switch تعبير', 'js': "return /string grade = score switch/.test(code);"},
   {'t': 'فيه حالات >= 90 و>= 70', 'js': "return />= 90 => \\\"A\\\"/.test(code)&&/>= 70 => \\\"B\\\"/.test(code);"},
   {'t': 'فيه _ للحالة الافتراضية', 'js': "return /_ => \\\"F\\\"/.test(code);"}]),
}
