# -*- coding: utf-8 -*-
# كورس C++ — الدروس 1 إلى 10

LESSONS = [
{
 "id": 1, "phase": "البداية", "min": 12, "video": "",
 "title": "C++ إيه وإيه الفرق عن C",
 "blocks": [
  {"p": "C++ هي C مع إضافات: فئات، قوالب، مكتبة قياسية واسعة، وإدارة ذاكرة أأمن. نفس السرعة تقريباً، وتعبير أقوى."},
  {"h": "أول برنامج"},
  {"code": "#include <iostream>\n\nint main() {\n    std::cout << \"أهلاً بيك في C++\" << std::endl;\n    return 0;\n}", "file": "hello.cpp"},
  {"p": "`std::cout` هي مخرج النص، و`<<` بتحط القيمة في المخرج. `std::endl` بتنزل سطر وتفرّغ المخزن."},
  {"h": "الترجمة"},
  {"list": ["`g++ hello.cpp -o hello` بتترجم.", "`./hello` بتشغّل.", "نفس أدوات C تقريباً: `-Wall -Wextra -std=c++17`."]},
  {"h": "الإضافات الأساسية"},
  {"list": ["فئات ووراثة أسهل من struct اليدوية.", "`std::string` نص بيكبر لوحده.", "`std::vector` مصفوفة ديناميكية جاهزة.", "قوالب بتكتب كود لأي نوع.", "مؤشرات ذكية بتحرر الذاكرة تلقائياً."]},
  {"h": "مثال سريع"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string name = \"بشوي\";\n    int lessons = 40;\n\n    std::cout << name << \" عنده \" << lessons << \" درس\" << std::endl;\n    return 0;\n}", "file": "intro.cpp"},
  {"tip": "لو جاي من C، ابدأ بالفرق العملي: النصوص والفيكتور والمؤشرات الذكية. دي اللي بتوفر أكبر وقت."},
  {"warn": "C++ فيها تفاصيل كتير اختيارية. متحاولش تتعلم كل حاجة مرة واحدة؛ ابدأ بالجزء اللي بيحل مشكلة عندك فعلاً."}
 ],
 "quiz": [
  {"q": "إيه std::cout؟", "o": ["مخرج النص القياسي", "مكتبة رياضيات", "نوع بيانات", "ملف رأس"], "a": 0, "why": "بتمثل المخرج في iostream."},
  {"q": "إيه الفرق الأساسي عن C؟", "o": ["فئات وقوالب ومكتبة قياسية أوسع", "أبطأ", "مفيش مؤشرات", "بتشتغل في المتصفح بس"], "a": 0, "why": "الإضافات بتوسّع التعبير مع نفس السرعة."},
  {"q": "إيه الأمر اللي بيترجم ملف C++؟", "o": ["g++ file.cpp -o file", "gcc file.cpp", "c++ run", "cpp file"], "a": 0, "why": "g++ هو مترجم C++."}
 ]
},
{
 "id": 2, "phase": "البداية", "min": 13, "video": "",
 "title": "الإدخال والإخراج بـiostream",
 "blocks": [
  {"p": "C++ بتستخدم تدفقات: `cin` للإدخال و`cout` للإخراج. الأنواع بتتحدد تلقائياً، فمش محتاج تنسيقات زي printf."},
  {"h": "الإخراج"},
  {"code": "#include <iostream>\n\nint main() {\n    int lessons = 40;\n    double price = 19.5;\n\n    std::cout << \"الدروس: \" << lessons << \"\\n\";\n    std::cout << \"السعر: \" << price << \"\\n\";\n    return 0;\n}", "file": "cout.cpp"},
  {"h": "الإدخال"},
  {"code": "#include <iostream>\n\nint main() {\n    int age = 0;\n\n    std::cout << \"اكتب عمرك: \";\n    if (std::cin >> age) {\n        std::cout << \"عمرك \" << age << \"\\n\";\n    } else {\n        std::cout << \"مدخل غير صالح\\n\";\n    }\n\n    return 0;\n}", "file": "cin.cpp"},
  {"p": "`std::cin >> age` بترجع الحالة، ولو المدخل مش رقم بتفشل. الفحص ضروري زي `scanf` في C، لكن من غير تنسيقات."},
  {"h": "التنسيق"},
  {"code": "#include <iostream>\n#include <iomanip>\n\nint main() {\n    double value = 1234.5678;\n\n    std::cout << std::fixed << std::setprecision(2) << value << \"\\n\";\n    std::cout << std::setw(10) << \"HTML\" << \"|\\n\";\n    return 0;\n}", "file": "format.cpp"},
  {"h": "قراءة سطر كامل"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string name;\n\n    std::cout << \"اسمك: \";\n    std::getline(std::cin, name);\n\n    std::cout << \"أهلاً \" << name << \"\\n\";\n    return 0;\n}", "file": "getline.cpp"},
  {"p": "`>>` بتقرا كلمة لحد أول مسافة، و`getline` بتقرا السطر كامل. الخلط بينهم بيسيب سطر جديد في المدخل ويلخبط القراءة اللي بعدها."},
  {"tip": "استخدم `std::getline` لأي نص فيه مسافات، و`>>` للأرقام والكلمات المفردة."},
  {"warn": "`std::endl` بتنزل سطر وتفرّغ المخزن، وده أبطأ من `\"\\n\"` في الحلقات الكبيرة. استخدم `\"\\n\"` في التكرار."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين >> وgetline؟", "o": [">> بتقرا كلمة وgetline بتقرا السطر", "العكس", "مفيش فرق", "getline للأرقام"], "a": 0, "why": ">> بتوقف عند أول مسافة."},
  {"q": "إيه فايدة std::setprecision؟", "o": ["تحديد عدد الخانات العشرية", "تحويل النوع", "ترتيب النص", "قراءة المدخل"], "a": 0, "why": "بتضبط دقة الأرقام العشرية."},
  {"q": "إمتى نستخدم \"\\n\" بدل std::endl؟", "o": ["في الحلقات الكبيرة للأداء", "دايماً", "في الملفات", "مش بنستخدمه"], "a": 0, "why": "endl بتفرّغ المخزن في كل مرة."}
 ]
},
{
 "id": 3, "phase": "البداية", "min": 13, "video": "",
 "title": "المتغيرات وauto والأنواع",
 "blocks": [
  {"p": "C++ نفس أنواع C الأساسية، مع إضافات: `bool`، `auto`، و`std::string`. والتهيئة بأقواس معيبة أأمن."},
  {"h": "الأنواع"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    int count = 3;\n    double price = 12.5;\n    bool done = false;\n    char grade = 'A';\n    std::string title = \"الدوال\";\n\n    std::cout << count << \" \" << price << \" \" << done << \" \" << grade << \" \" << title << \"\\n\";\n    return 0;\n}", "file": "types.cpp"},
  {"h": "auto"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    auto total = 0;              // int\n    auto price = 19.5;           // double\n    auto name = std::string(\"بشوي\");\n\n    std::vector<int> scores{70, 95};\n    auto count = scores.size();  // size_t\n\n    std::cout << total << price << name << count << \"\\n\";\n    return 0;\n}", "file": "auto.cpp"},
  {"p": "`auto` بتستنتج النوع من القيمة. مفيدة في الأسماء الطويلة، لكن في الواجهات العامة الأفضل تكتب النوع صريح عشان القارئ يعرفه."},
  {"h": "التهيئة"},
  {"code": "#include <iostream>\n\nint main() {\n    int a = 5;\n    int b(6);\n    int c{7};\n    int d{};      // صفر\n\n    std::cout << a + b + c + d << \"\\n\";\n    return 0;\n}", "file": "init.cpp"},
  {"p": "التهيئة بأقواس `{}` بتمنع التحويلات اللي بتفقد بيانات. `int x{2.9}` خطأ في الترجمة، بينما `int x = 2.9` بيقص القيمة بهدوء."},
  {"h": "الأنواع بأحجام ثابتة"},
  {"code": "#include <iostream>\n#include <cstdint>\n\nint main() {\n    std::int32_t a = 1000;\n    std::uint64_t b = 1000000;\n\n    std::cout << a << \" \" << b << \"\\n\";\n    return 0;\n}", "file": "stdint.cpp"},
  {"tip": "استخدم `{}` في التهيئة دايماً. بتلقط التحويلات الخطرة وقت الترجمة بدل ما تكتشفها بعدين."},
  {"warn": "`auto` مع الأعداد بيستنتج `int`، وده ممكن يتجاوز في الحسابات الكبيرة. لو محتاج حجم أكبر، اكتب النوع صريح."}
 ],
 "quiz": [
  {"q": "إيه فايدة auto؟", "o": ["استنتاج النوع من القيمة", "تحويل النوع", "حذف المتغير", "تسريع التنفيذ"], "a": 0, "why": "المترجم بيستنتج النوع."},
  {"q": "إيه فايدة التهيئة بـ{}؟", "o": ["بتمنع التحويلات اللي بتفقد بيانات", "أسرع", "بتخزن أكثر", "بتلغي الأنواع"], "a": 0, "why": "المترجم بيرفض التحويل الضيق."},
  {"q": "إيه نوع bool؟", "o": ["true أو false", "رقم عشري", "نص", "حرف"], "a": 0, "why": "نوع منطقي بقيمتين."}
 ]
},
{
 "id": 4, "phase": "البداية", "min": 13, "video": "",
 "title": "المراجع (references) وconst",
 "blocks": [
  {"p": "المرجع اسم تاني لمتغير موجود. مش مؤشر ومش نسخة، ومينفعش يتغير بعد الربط. ده أساس التمرير الفعّال في C++."},
  {"h": "الشكل"},
  {"code": "#include <iostream>\n\nint main() {\n    int value = 10;\n    int& ref = value;\n\n    ref = 20;\n    std::cout << value << \"\\n\";   // 20\n\n    return 0;\n}", "file": "ref.cpp"},
  {"h": "في الدوال"},
  {"code": "#include <iostream>\n\nvoid bump(int& x) {\n    x = x + 1;\n}\n\nint main() {\n    int value = 5;\n    bump(value);\n    std::cout << value << \"\\n\";   // 6\n    return 0;\n}", "file": "ref_param.cpp"},
  {"p": "المرجع في المعامل بيمنع النسخ ويسمح بالتعديل. من غير `&`، الدالة بتشتغل على نسخة زي C."},
  {"h": "const reference"},
  {"code": "#include <iostream>\n#include <string>\n\nvoid print_title(const std::string& title) {\n    std::cout << title << \"\\n\";\n}\n\nint main() {\n    print_title(\"الدوال\");\n    return 0;\n}", "file": "const_ref.cpp"},
  {"p": "`const std::string&` بتمنع النسخ (أسرع) وتمنع التعديل (أأمن). دي الطريقة المفضلة لتمرير النصوص والكائنات الكبيرة."},
  {"h": "المرجع مقابل المؤشر"},
  {"list": ["المرجع لازم يتربط وقت التعريف ومش بيتغير.", "المرجع مش ممكن يكون null.", "المؤشر ممكن يكون null وممكن يتغير.", "المرجع أنضف في الواجهات، والمؤشر لما تحتاج إعادة ربط."]},
  {"tip": "خلي معاملات الكائنات الكبيرة `const&`، ومعاملات الأنواع الصغيرة (int, double) بالقيمة. ده أبسط وأسرع نمط."},
  {"warn": "مترجعش مرجع لمتغير محلي من دالة. المتغير بيموت بنهاية الدالة، والمرجع بيفضل مشاور على ذاكرة ميتة."}
 ],
 "quiz": [
  {"q": "إيه المرجع؟", "o": ["اسم تاني لمتغير موجود", "نسخة من المتغير", "مؤشر للدالة", "نوع جديد"], "a": 0, "why": "المرجع بيربط بمتغير موجود."},
  {"q": "إيه فايدة const& في المعاملات؟", "o": ["تمنع النسخ وتمنع التعديل", "أسرع بس", "بتسمح بالتعديل", "بتحول النوع"], "a": 0, "why": "بتمرر بدون نسخ وبدون تعديل."},
  {"q": "إيه خطر إرجاع مرجع لمتغير محلي؟", "o": ["مرجع لذاكرة ميتة", "خطأ في الترجمة", "بطء", "تسريب"], "a": 0, "why": "المتغير بيتمسح بنهاية الدالة."}
 ]
},
{
 "id": 5, "phase": "البداية", "min": 13, "video": "",
 "title": "std::string: نص بيكبر لوحده",
 "blocks": [
  {"p": "`std::string` بتحل مشاكل النصوص في C: بتحجز لوحدها، بتعرف طولها، وبتتجمع بـ`+` من غير مؤشرات."},
  {"h": "الأساسيات"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string first = \"Beshoy\";\n    std::string last = \"Hosny\";\n\n    std::string full = first + \" \" + last;\n\n    std::cout << full << \"\\n\";\n    std::cout << full.size() << \"\\n\";\n    std::cout << full[0] << \"\\n\";\n\n    return 0;\n}", "file": "string.cpp"},
  {"h": "البحث والتعديل"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string text = \"html,css,js\";\n\n    auto pos = text.find(\"css\");\n    if (pos != std::string::npos) {\n        std::cout << \"موجود في \" << pos << \"\\n\";\n    }\n\n    text += \",python\";\n    std::cout << text << \"\\n\";\n\n    return 0;\n}", "file": "find.cpp"},
  {"p": "`find` بترجع الموقع أو `std::string::npos` لو مش موجود. المقارنة مع `npos` ضرورية، لأن القيمة رقم كبير مش `-1`."},
  {"h": "التقطيع"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string text = \"beshoy platform\";\n\n    std::cout << text.substr(0, 6) << \"\\n\";\n    std::cout << text.substr(7) << \"\\n\";\n\n    return 0;\n}", "file": "substr.cpp"},
  {"h": "المقارنة"},
  {"code": "#include <iostream>\n#include <string>\n\nint main() {\n    std::string a = \"html\";\n    std::string b = \"html\";\n\n    if (a == b) {\n        std::cout << \"متساويين\\n\";\n    }\n\n    return 0;\n}", "file": "compare.cpp"},
  {"p": "`==` على `std::string` بتقارن المحتوى، مش العنوان. ده الفرق الكبير عن `char*` في C."},
  {"tip": "استخدم `std::string` بدل مصفوفات الحروف في كل الكود الجديد. بتوفر إدارة الحجم وتحرر الذاكرة."},
  {"warn": "`text[i]` مش بيتفحص الحدود. للوصول الآمن استخدم `text.at(i)` اللي بترمي استثناء لو الفهرس غلط."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه find لو مش موجود؟", "o": ["npos", "nullptr", "0", "-1"], "a": 0, "why": "npos بتمثل «مش موجود»."},
  {"q": "إيه فايدة substr؟", "o": ["استخراج جزء من النص", "البحث", "المقارنة", "الحذف"], "a": 0, "why": "بتاخد بداية وطول."},
  {"q": "== على std::string بتقارن إيه؟", "o": ["المحتوى", "العنوان", "الطول بس", "النوع"], "a": 0, "why": "المشغل معرّف للمقارنة بالمحتوى."}
 ]
},
{
 "id": 6, "phase": "الدوال", "min": 13, "video": "",
 "title": "الدوال والقيم الافتراضية",
 "blocks": [
  {"p": "الدوال في C++ نفس C مع إضافات: قيم افتراضية، تحميل زائد، وتمرير بالمرجع."},
  {"h": "الأساسيات"},
  {"code": "#include <iostream>\n\nint add(int a, int b) {\n    return a + b;\n}\n\nint main() {\n    std::cout << add(2, 3) << \"\\n\";\n    return 0;\n}", "file": "add.cpp"},
  {"h": "قيم افتراضية"},
  {"code": "#include <iostream>\n#include <string>\n\nvoid greet(const std::string& name, const std::string& greeting = \"أهلاً\") {\n    std::cout << greeting << \" \" << name << \"\\n\";\n}\n\nint main() {\n    greet(\"بشوي\");\n    greet(\"بشوي\", \"صباح الخير\");\n    return 0;\n}", "file": "default.cpp"},
  {"p": "القيم الافتراضية بتتكتب في التصريح مرة واحدة. لو كتبتها في التصريح والتعريف مع بعض، المترجم هيرفض."},
  {"h": "تحميل زائد"},
  {"code": "#include <iostream>\n\nint area(int side) {\n    return side * side;\n}\n\nint area(int width, int height) {\n    return width * height;\n}\n\nint main() {\n    std::cout << area(3) << \" \" << area(3, 4) << \"\\n\";\n    return 0;\n}", "file": "overload.cpp"},
  {"p": "نفس الاسم بمعاملات مختلفة = دوال مختلفة. المترجم بيختار حسب الأنواع والعدد، وده بيخلي الواجهة أنضف من أسماء زي `area_square`."},
  {"h": "قوالب الدوال"},
  {"code": "#include <iostream>\n\ntemplate <typename T>\nT max_of(T a, T b) {\n    return (a > b) ? a : b;\n}\n\nint main() {\n    std::cout << max_of(3, 7) << \" \" << max_of(2.5, 1.5) << \"\\n\";\n    return 0;\n}", "file": "template.cpp"},
  {"p": "القوالب بتكتب الدالة مرة واحدة وتشتغل مع أي نوع. المترجم بيولّد النسخة المناسبة لكل نوع مستخدم."},
  {"tip": "استخدم القوالب لما المنطق نفسه لكل الأنواع. لو السلوك بيختلف حسب النوع، الحمل الزائد أوضح."},
  {"warn": "التحميل الزائد مع تحويلات ضمنية ممكن يختار نسخة مش متوقعة. خلي الأنواع واضحة، وخصوصاً في الأعداد الصحيحة والعشرية."}
 ],
 "quiz": [
  {"q": "إيه التحميل الزائد؟", "o": ["نفس الاسم بمعاملات مختلفة", "دالة بترجع قيمتين", "دالة عامة", "دالة مجهولة"], "a": 0, "why": "المترجم بيختار حسب التوقيع."},
  {"q": "إيه فايدة القوالب؟", "o": ["دالة واحدة لأنواع كتير", "تسريع التنفيذ", "تقليل الذاكرة", "حذف الأنواع"], "a": 0, "why": "الكود بيتولّد لكل نوع."},
  {"q": "فين بتتكتب القيمة الافتراضية؟", "o": ["في التصريح مرة واحدة", "في التعريف كمان", "في النداء", "في الرأس"], "a": 0, "why": "التكرار بيسبب خطأ."}
 ]
},
{
 "id": 7, "phase": "الدوال", "min": 13, "video": "",
 "title": "النطاق والعمر والمتغيرات الثابتة",
 "blocks": [
  {"p": "C++ فيها نطاقات زي C مع تفاصيل مهمة: متغيرات الكتل، والعمر، والثوابت المعروفة وقت الترجمة."},
  {"h": "النطاق"},
  {"code": "#include <iostream>\n\nint main() {\n    int total = 0;\n\n    {\n        int inner = 5;\n        total += inner;\n    }\n\n    // inner مش موجود هنا\n    std::cout << total << \"\\n\";\n    return 0;\n}", "file": "scope.cpp"},
  {"h": "static"},
  {"code": "#include <iostream>\n\nint next_id() {\n    static int counter = 0;\n    return ++counter;\n}\n\nint main() {\n    std::cout << next_id() << next_id() << \"\\n\";\n    return 0;\n}", "file": "static.cpp"},
  {"h": "const وconstexpr"},
  {"code": "#include <iostream>\n\nconstexpr int max_lessons() {\n    return 40;\n}\n\nint main() {\n    const int limit = 10;\n    constexpr int total = max_lessons() * 2;\n\n    std::cout << limit << \" \" << total << \"\\n\";\n    return 0;\n}", "file": "constexpr.cpp"},
  {"p": "`constexpr` معناها القيمة معروفة وقت الترجمة. بتسمح بتحسينات وبتستخدم في أحجام المصفوفات والقوالب."},
  {"h": "الأنماط القياسية"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 95, 80};\n\n    for (int score : scores) {\n        std::cout << score << \" \";\n    }\n    std::cout << \"\\n\";\n\n    for (int& score : scores) {\n        score += 5;\n    }\n\n    std::cout << scores[0] << \"\\n\";\n    return 0;\n}", "file": "range_for.cpp"},
  {"p": "`for (int score : scores)` بيمر على العناصر بدون فهرس. وبالمرجع `int&` تقدر تعدّل العناصر نفسها."},
  {"tip": "استخدم `constexpr` للثوابت الحقيقية، و`const` للقيم اللي بتتحدد وقت التشغيل ومش هتتغير بعدها."},
  {"warn": "`for (auto x : v)` بينسخ كل عنصر. لو الكائنات كبيرة استخدم `const auto&`، ولو هتعدّل استخدم `auto&`."}
 ],
 "quiz": [
  {"q": "إيه معنى constexpr؟", "o": ["القيمة معروفة وقت الترجمة", "قيمة ثابتة وقت التشغيل", "متغير عام", "نوع جديد"], "a": 0, "why": "بتتحسب قبل التشغيل."},
  {"q": "إيه فايدة static في دالة؟", "o": ["القيمة تفضل بين النداءات", "بتسرّع", "بتخزن في الملف", "بتمنع التعديل"], "a": 0, "why": "عمر المتغير طول البرنامج."},
  {"q": "إيه الفرق بين for (auto x : v) وfor (auto& x : v)؟", "o": ["الأولى تنسخ والتانية تشاور على العنصر", "مفيش فرق", "التانية أسرع دايماً", "الأولى للتعديل"], "a": 0, "why": "المرجع بيسمح بالتعديل ويمنع النسخ."}
 ]
},
{
 "id": 8, "phase": "الدوال", "min": 13, "video": "",
 "title": "std::vector: مصفوفة ديناميكية",
 "blocks": [
  {"p": "`std::vector` بديل المصفوفة اللي بيكبر ويصغر لوحده، وبيمنعك من إدارة malloc وfree."},
  {"h": "الأساسيات"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 95, 80};\n\n    scores.push_back(60);\n\n    std::cout << scores.size() << \"\\n\";\n    std::cout << scores[0] << \" \" << scores.back() << \"\\n\";\n\n    return 0;\n}", "file": "vector.cpp"},
  {"h": "المرور والحذف"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> values{1, 2, 3, 4};\n\n    values.pop_back();          // شيل الأخير\n    values.erase(values.begin()); // شيل الأول\n\n    int total = 0;\n    for (int v : values) {\n        total += v;\n    }\n\n    std::cout << total << \"\\n\";\n    return 0;\n}", "file": "edit_vector.cpp"},
  {"p": "`erase` بتشيل عنصر بمكان محدد، وبتكلف وقت لأن العناصر بتتحرك. الحذف من الآخر بـ`pop_back` أرخص."},
  {"h": "السعة"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> values;\n    values.reserve(10);\n\n    for (int i = 0; i < 5; i++) {\n        values.push_back(i);\n    }\n\n    std::cout << values.size() << \" \" << values.capacity() << \"\\n\";\n    return 0;\n}", "file": "reserve.cpp"},
  {"p": "`size` عدد العناصر، و`capacity` المساحة المحجوزة. `reserve` بتحجز مقدماً فتمنع إعادة الحجز المتكرر."},
  {"h": "تمرير للدوال"},
  {"code": "#include <iostream>\n#include <vector>\n\nint total(const std::vector<int>& values) {\n    int sum = 0;\n    for (int v : values) {\n        sum += v;\n    }\n    return sum;\n}\n\nint main() {\n    std::cout << total({1, 2, 3}) << \"\\n\";\n    return 0;\n}", "file": "vector_param.cpp"},
  {"tip": "استخدم `reserve` لو عارف الحجم التقريبي. بتوفر إعادة حجز ونسخ للعناصر."},
  {"warn": "أي عملية بتغيّر حجم الفيكتور ممكن تلغي المؤشرات والمراجع للعناصر. متحفظش `&v[0]` وتضيف بعدها."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين size وcapacity؟", "o": ["size عدد العناصر وcapacity المساحة المحجوزة", "العكس", "مفيش فرق", "capacity للذاكرة الحرة"], "a": 0, "why": "السعة ممكن تكون أكبر من العدد."},
  {"q": "إيه فايدة reserve؟", "o": ["حجز مساحة مسبقاً", "حذف العناصر", "ترتيب", "نسخ"], "a": 0, "why": "بتمنع إعادة الحجز المتكرر."},
  {"q": "إيه اللي بيحصل للمراجع عند نمو الفيكتور؟", "o": ["بتبقى غير صالحة", "بتفضل صح", "بتتحول لمؤشر", "بتتمسح"], "a": 0, "why": "إعادة الحجز بتنقل العناصر لمكان جديد."}
 ]
},
{
 "id": 9, "phase": "الدوال", "min": 13, "video": "",
 "title": "std::map وset",
 "blocks": [
  {"p": "`std::map` قاموس مرتب بالمفاتيح، و`std::set` مجموعة قيم فريدة مرتبة. الاتنين بيدوروا بسرعة (O(log n))."},
  {"h": "map"},
  {"code": "#include <iostream>\n#include <map>\n#include <string>\n\nint main() {\n    std::map<std::string, int> lessons;\n\n    lessons[\"js\"] = 60;\n    lessons[\"css\"] = 50;\n\n    for (const auto& [name, count] : lessons) {\n        std::cout << name << \": \" << count << \"\\n\";\n    }\n\n    return 0;\n}", "file": "map.cpp"},
  {"p": "`lessons[\"js\"]` بتضيف المفتاح لو مش موجود. للبحث بدون إضافة استخدم `find` أو `contains`."},
  {"h": "البحث"},
  {"code": "#include <iostream>\n#include <map>\n#include <string>\n\nint main() {\n    std::map<std::string, int> lessons{{ \"js\", 60 }};\n\n    auto it = lessons.find(\"css\");\n    if (it != lessons.end()) {\n        std::cout << it->second << \"\\n\";\n    } else {\n        std::cout << \"مش موجود\\n\";\n    }\n\n    return 0;\n}", "file": "map_find.cpp"},
  {"h": "set"},
  {"code": "#include <iostream>\n#include <set>\n\nint main() {\n    std::set<std::string> tags{\"html\", \"css\", \"html\"};\n\n    tags.insert(\"js\");\n\n    std::cout << tags.size() << \"\\n\";   // 3\n    for (const auto& tag : tags) {\n        std::cout << tag << \" \";\n    }\n    std::cout << \"\\n\";\n\n    return 0;\n}", "file": "set.cpp"},
  {"h": "unordered_map"},
  {"code": "#include <iostream>\n#include <unordered_map>\n#include <string>\n\nint main() {\n    std::unordered_map<std::string, int> counts;\n\n    counts[\"css\"] += 1;\n    counts[\"css\"] += 1;\n\n    std::cout << counts[\"css\"] << \"\\n\";\n    return 0;\n}", "file": "unordered.cpp"},
  {"p": "`unordered_map` مش بترتب المفاتيح، لكن البحث فيها أسرع في المتوسط. لو مش محتاج ترتيب، استخدمها."},
  {"tip": "لو محتاج ترتيب المفاتيح، `map`. لو محتاج سرعة ومش محتاج ترتيب، `unordered_map`."},
  {"warn": "`map[key]` بتضيف عنصر افتراضي لو المفتاح مش موجود. في دالة `const` مينفعش تستخدمها، استخدم `find` أو `at`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين map وunordered_map؟", "o": ["map مرتبة وunordered_map أسرع بدون ترتيب", "العكس", "مفيش فرق", "unordered_map للأرقام"], "a": 0, "why": "الترتيب بيكلف وقت."},
  {"q": "إيه اللي بتعمله map[key] لو المفتاح مش موجود؟", "o": ["بتضيفه بقيمة افتراضية", "بترمي استثناء", "بترجع null", "مفيش حاجة"], "a": 0, "why": "operator[] بيضيف عنصر جديد."},
  {"q": "إيه فايدة set؟", "o": ["قيم فريدة مرتبة", "قيم مكررة", "أزواج مفتاح وقيمة", "مصفوفة ثابتة"], "a": 0, "why": "بتمنع التكرار وترتب."}
 ]
},
{
 "id": 10, "phase": "الدوال", "min": 13, "video": "",
 "title": "std::algorithm: ترتيب وبحث جاهز",
 "blocks": [
  {"p": "مكتبة `<algorithm>` فيها ترتيب وبحث وعدّ جاهزين. بدل ما تكتب حلقة، بتنادي دالة مجرّبة."},
  {"h": "الترتيب"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{80, 95, 70};\n\n    std::sort(scores.begin(), scores.end());\n    for (int s : scores) std::cout << s << \" \";\n    std::cout << \"\\n\";\n\n    std::sort(scores.begin(), scores.end(), std::greater<int>());\n    for (int s : scores) std::cout << s << \" \";\n    std::cout << \"\\n\";\n\n    return 0;\n}", "file": "sort.cpp"},
  {"h": "البحث"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> values{10, 20, 30};\n\n    auto it = std::find(values.begin(), values.end(), 20);\n    if (it != values.end()) {\n        std::cout << \"الموقع: \" << (it - values.begin()) << \"\\n\";\n    }\n\n    bool has30 = std::any_of(values.begin(), values.end(), [](int v) { return v == 30; });\n    std::cout << has30 << \"\\n\";\n\n    return 0;\n}", "file": "find.cpp"},
  {"h": "العدّ والمجموع"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <numeric>\n#include <vector>\n\nint main() {\n    std::vector<int> values{10, 20, 30};\n\n    int total = std::accumulate(values.begin(), values.end(), 0);\n    auto count = std::count_if(values.begin(), values.end(), [](int v) { return v >= 20; });\n\n    std::cout << total << \" \" << count << \"\\n\";\n    return 0;\n}", "file": "accumulate.cpp"},
  {"h": "الترتيب بمفتاح"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nstruct Lesson { std::string title; int minutes; };\n\nint main() {\n    std::vector<Lesson> lessons{{ \"الدوال\", 14 }, { \"الشروط\", 9 }};\n\n    std::sort(lessons.begin(), lessons.end(), [](const Lesson& a, const Lesson& b) {\n        return a.minutes < b.minutes;\n    });\n\n    std::cout << lessons.front().title << \"\\n\";\n    return 0;\n}", "file": "sort_key.cpp"},
  {"tip": "قبل ما تكتب حلقة لترتيب أو بحث، شوف `<algorithm>`. الكود الجاهز أسرع وأقل عرضة للأخطاء."},
  {"warn": "`std::find` على فيكتور غير مرتب بتدور خطياً. لو البيانات مرتبة، استخدم `std::binary_search` أو `lower_bound`."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله std::sort؟", "o": ["بيرتب المدى تصاعدياً افتراضياً", "بيبحث", "بيعد", "بيحذف"], "a": 0, "why": "الترتيب الافتراضي تصاعدي."},
  {"q": "إيه اللي بترجعه std::find لو مش موجود؟", "o": ["end()", "nullptr", "0", "npos"], "a": 0, "why": "نهاية المدى معناها مش موجود."},
  {"q": "إيه فايدة std::accumulate؟", "o": ["جمع قيم المدى", "ترتيب", "بحث", "حذف"], "a": 0, "why": "بتحسب مجموع أو دمج بقيمة ابتدائية."}
 ]
}
]

EX = {
 1: {
  'brief': 'اكتب برنامج C++ كامل فيه include لـiostream، وmain بتطبع سطر ترحيب بـstd::cout وstd::endl، وبترجع ٠.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n\n    int main() {\n        std::cout << "أهلاً بيك في C++" << std::endl;\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه include لـiostream', 'js': "return /#include <iostream>/.test(code);"},
    {'t': 'فيه std::cout وstd::endl', 'js': "return /std::cout/.test(code)&&/std::endl/.test(code);"},
    {'t': 'main بترجع ٠', 'js': "return /int main\\(\\)/.test(code)&&/return 0;/.test(code);"},
  ]},
 2: {
  'brief': 'اكتب برنامج بيطبع رسالة، ويقرا رقم بـstd::cin مع فحص النتيجة، ويقرا اسم كامل بـstd::getline بعد تجاهل سطر، ويطبع الاتنين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    int main() {\n        int age = 0;\n        std::string name;\n\n        std::cout << "عمرك: ";\n        if (!(std::cin >> age)) {\n            std::cout << "مدخل غير صالح\\n";\n            return 1;\n        }\n\n        std::cin.ignore();\n        std::cout << "اسمك: ";\n        std::getline(std::cin, name);\n\n        std::cout << name << " عمره " << age << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه std::cin بفحص', 'js': "return /std::cin >> age/.test(code)&&/if \\(!?\\(?std::cin/.test(code);"},
    {'t': 'فيه getline', 'js': "return /std::getline\\(std::cin, name\\)/.test(code);"},
    {'t': 'فيه ignore قبل getline', 'js': "return /std::cin\\.ignore\\(\\)/.test(code);"},
  ]},
 3: {
  'brief': 'اعمل متغيرات بـint وdouble وbool وstd::string، واستخدم auto مرتين، وابدأ متغير بالتهيئة بأقواس {} واطبع الكل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    int main() {\n        int count = 3;\n        double price = 12.5;\n        bool done = false;\n        std::string title = "الدوال";\n\n        auto total = 0;\n        auto ratio = 0.75;\n        int empty{};\n\n        std::cout << count << price << done << title << total << ratio << empty << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه الأنواع الأساسية', 'js': "return /int count/.test(code)&&/double price/.test(code)&&/bool done/.test(code);"},
    {'t': 'فيه std::string', 'js': "return /std::string title/.test(code);"},
    {'t': 'فيه auto وتهيئة {}', 'js': "return (code.match(/auto /g)||[]).length>=2&&/\\{\\}/.test(code);"},
  ]},
 4: {
  'brief': 'اعمل مرجع لمتغير وعدّل من خلاله، ودالة bump بتاخد int& وتزيد، ودالة print_title بتاخد const std::string& وبتطبع.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    void bump(int& x) {\n        x = x + 1;\n    }\n\n    void print_title(const std::string& title) {\n        std::cout << title << "\\n";\n    }\n\n    int main() {\n        int value = 10;\n        int& ref = value;\n\n        ref = 20;\n        bump(value);\n\n        print_title("الدوال");\n        std::cout << value << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مرجع لمتغير', 'js': "return /int& ref = value;/.test(code);"},
    {'t': 'دالة بتاخد int&', 'js': "return /void bump\\(int& x\\)/.test(code);"},
    {'t': 'دالة بتاخد const std::string&', 'js': "return /void print_title\\(const std::string& title\\)/.test(code);"},
  ]},
 5: {
  'brief': 'استخدم std::string: اجمع نصين بـ+، اطبع size، ابحث بـfind مع مقارنة npos، وخذ جزء بـsubstr.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    int main() {\n        std::string first = "Beshoy";\n        std::string last = "Hosny";\n        std::string full = first + " " + last;\n\n        std::cout << full.size() << "\\n";\n\n        if (full.find("Hosny") != std::string::npos) {\n            std::cout << "موجود\\n";\n        }\n\n        std::cout << full.substr(0, 6) << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه جمع نصوص', 'js': "return /first \\+ \" \" \\+ last/.test(code);"},
    {'t': 'فيه find مع npos', 'js': "return /\\.find\\(/.test(code)&&/std::string::npos/.test(code);"},
    {'t': 'فيه size وsubstr', 'js': "return /\\.size\\(\\)/.test(code)&&/\\.substr\\(/.test(code);"},
  ]},
 6: {
  'brief': 'اكتب دالة greet بقيمة افتراضية للنص، ودالتين area بنفس الاسم (معامل واثنين)، وقالب دالة max_of بـtemplate.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    void greet(const std::string& name, const std::string& greeting = "أهلاً") {\n        std::cout << greeting << " " << name << "\\n";\n    }\n\n    int area(int side) {\n        return side * side;\n    }\n\n    int area(int width, int height) {\n        return width * height;\n    }\n\n    template <typename T>\n    T max_of(T a, T b) {\n        return (a > b) ? a : b;\n    }\n\n    int main() {\n        greet("بشوي");\n        std::cout << area(3) << area(3, 4) << max_of(2.5, 1.5) << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قيمة افتراضية', 'js': "return /greeting = \"أهلاً\"/.test(code);"},
    {'t': 'فيه تحميل زائد لـarea', 'js': "return /int area\\(int side\\)/.test(code)&&/int area\\(int width, int height\\)/.test(code);"},
    {'t': 'فيه قالب دالة', 'js': "return /template <typename T>/.test(code);"},
  ]},
 7: {
  'brief': 'استخدم static بعداد في دالة، وconstexpr لدالة بترجع ثابت، ومر على std::vector بمرجع للتعديل وبقيمة للطباعة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <vector>\n\n    int next_id() {\n        static int counter = 0;\n        return ++counter;\n    }\n\n    constexpr int max_lessons() {\n        return 40;\n    }\n\n    int main() {\n        std::vector<int> scores{70, 95, 80};\n\n        for (int& score : scores) {\n            score += 5;\n        }\n\n        for (int score : scores) {\n            std::cout << score << " ";\n        }\n\n        std::cout << next_id() << max_lessons() << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه static بعداد', 'js': "return /static int counter = 0;/.test(code);"},
    {'t': 'فيه constexpr', 'js': "return /constexpr int max_lessons\\(\\)/.test(code);"},
    {'t': 'فيه مرور بالمرجع وبالقيمة', 'js': "return /for \\(int& score : scores\\)/.test(code)&&/for \\(int score : scores\\)/.test(code);"},
  ]},
 8: {
  'brief': 'استخدم std::vector: أضف عناصر بـpush_back، اطبع size وback، احذف بـpop_back، ومر على العناصر واجمعها، ومرر الفيكتور لدالة بـconst&.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <vector>\n\n    int total(const std::vector<int>& values) {\n        int sum = 0;\n        for (int v : values) {\n            sum += v;\n        }\n        return sum;\n    }\n\n    int main() {\n        std::vector<int> scores{70, 95};\n\n        scores.push_back(80);\n        std::cout << scores.size() << " " << scores.back() << "\\n";\n\n        scores.pop_back();\n        std::cout << total(scores) << "\\n";\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه push_back وpop_back', 'js': "return /push_back/.test(code)&&/pop_back/.test(code);"},
    {'t': 'فيه size وback', 'js': "return /\\.size\\(\\)/.test(code)&&/\\.back\\(\\)/.test(code);"},
    {'t': 'فيه دالة بـconst&', 'js': "return /int total\\(const std::vector<int>& values\\)/.test(code);"},
  ]},
 9: {
  'brief': 'استخدم std::map لمفاتيح نصية: أضف عنصرين، ابحث بـfind مع فحص end، والف على العناصر بـstructured binding، واستخدم std::set لقيم فريدة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <map>\n    #include <set>\n    #include <string>\n\n    int main() {\n        std::map<std::string, int> lessons;\n        lessons["js"] = 60;\n        lessons["css"] = 50;\n\n        auto it = lessons.find("css");\n        if (it != lessons.end()) {\n            std::cout << it->second << "\\n";\n        }\n\n        for (const auto& [name, count] : lessons) {\n            std::cout << name << ":" << count << "\\n";\n        }\n\n        std::set<std::string> tags{"html", "css", "html"};\n        std::cout << tags.size() << "\\n";\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه std::map بمفاتيح نصية', 'js': "return /std::map<std::string, int>/.test(code);"},
    {'t': 'فيه find مع فحص end', 'js': "return /\\.find\\(\"css\"\\)/.test(code)&&/!= lessons\\.end\\(\\)/.test(code);"},
    {'t': 'فيه structured binding وset', 'js': "return /const auto& \\[name, count\\]/.test(code)&&/std::set<std::string>/.test(code);"},
  ]},
 10: {
  'brief': 'استخدم std::sort تصاعدي وتنازلي بـgreater، وstd::find مع فحص end، وstd::accumulate للمجموع، وstd::count_if بعدّاد بـlambda.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <algorithm>\n    #include <iostream>\n    #include <numeric>\n    #include <vector>\n\n    int main() {\n        std::vector<int> values{80, 95, 70};\n\n        std::sort(values.begin(), values.end());\n        std::sort(values.begin(), values.end(), std::greater<int>());\n\n        auto it = std::find(values.begin(), values.end(), 95);\n        if (it != values.end()) {\n            std::cout << (it - values.begin()) << "\\n";\n        }\n\n        int total = std::accumulate(values.begin(), values.end(), 0);\n        auto big = std::count_if(values.begin(), values.end(), [](int v) { return v >= 90; });\n\n        std::cout << total << " " << big << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه ترتيب تصاعدي وتنازلي', 'js': "return /std::sort\\(values\\.begin\\(\\), values\\.end\\(\\)\\)/.test(code)&&/std::greater<int>\\(\\)/.test(code);"},
    {'t': 'فيه find مع end', 'js': "return /std::find\\(values\\.begin\\(\\), values\\.end\\(\\), 95\\)/.test(code)&&/!= values\\.end\\(\\)/.test(code);"},
    {'t': 'فيه accumulate وcount_if', 'js': "return /std::accumulate\\(/.test(code)&&/std::count_if\\(/.test(code);"},
  ]},
}
