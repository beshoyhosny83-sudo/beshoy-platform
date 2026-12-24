# -*- coding: utf-8 -*-
# كورس C++ — الدروس 31 إلى 35

LESSONS = [
{
 "id": 31, "phase": "الأخطاء والملفات", "min": 14, "video": "",
 "title": "الملفات: القراءة والكتابة بـfstream",
 "blocks": [
  {"p": "`<fstream>` فيها `ofstream` للكتابة و`ifstream` للقراءة و`fstream` للاتنين. نفس أسلوب `cout` و`cin`، فالتعلم قليل."},
  {"h": "الكتابة"},
  {"code": "#include <fstream>\n#include <iostream>\n\nint main() {\n    std::ofstream out(\"notes.txt\");\n    if (!out) {\n        std::cout << \"مش قادر أفتح الملف\\n\";\n        return 1;\n    }\n\n    out << \"HTML: 50 درس\\n\";\n    out << \"CSS: 50 درس\\n\";\n    out.close();\n\n    std::cout << \"تمت الكتابة\\n\";\n    return 0;\n}", "file": "write.cpp"},
  {"p": "`ofstream` بيمسح الملف ويكتب من الأول افتراضياً. عشان تضيف في الآخر استخدم `std::ios::app`."},
  {"h": "القراءة سطر سطر"},
  {"code": "#include <fstream>\n#include <iostream>\n#include <string>\n\nint main() {\n    std::ifstream in(\"notes.txt\");\n    if (!in) {\n        std::cout << \"الملف مش موجود\\n\";\n        return 1;\n    }\n\n    std::string line;\n    int count = 0;\n    while (std::getline(in, line)) {\n        ++count;\n        std::cout << count << \": \" << line << \"\\n\";\n    }\n\n    return 0;\n}", "file": "read.cpp"},
  {"p": "`std::getline` بترجع التدفق نفسه، وفحصه في `while` بيوقف عند نهاية الملف. الطريقة دي بتقرا المسافات صح، مش كلمة كلمة."},
  {"h": "أوضاع الفتح"},
  {"list": ["`std::ios::app` إضافة في الآخر.", "`std::ios::binary` ملف ثنائي.", "`std::ios::trunc` مسح المحتوى (افتراضي في ofstream).", "`std::ios::in | std::ios::out` قراءة وكتابة مع بعض في fstream."]},
  {"h": "إضافة سطر"},
  {"code": "#include <fstream>\n#include <iostream>\n\nint main() {\n    {\n        std::ofstream out(\"log.txt\", std::ios::app);\n        if (!out) {\n            std::cout << \"فشل الفتح\\n\";\n            return 1;\n        }\n        out << \"تشغيل جديد\\n\";\n    }\n\n    std::ifstream in(\"log.txt\");\n    std::string line;\n    int lines = 0;\n    while (std::getline(in, line)) {\n        ++lines;\n    }\n\n    std::cout << lines << \" سطر\\n\";\n    return 0;\n}", "file": "append.cpp"},
  {"tip": "دائماً افحص الملف بعد الفتح (`if (!in)`). لو الفتح فشل، أي قراءة بعدها هترجع فاضي من غير رسالة."},
  {"warn": "الملف بيتقفل تلقائياً لما كائن التدفق يخرج من النطاق. لو محتاج تقفل بدري، نادي `close()` أو حط التدفق في بلوك `{ }`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين ofstream وifstream؟", "o": ["ofstream للكتابة وifstream للقراءة", "العكس", "مفيش فرق", "الاتنين للطباعة"], "a": 0, "why": "كل واحد متخصص في اتجاه."},
  {"q": "إزاي تضيف في آخر ملف موجود؟", "o": ["بفتح ofstream مع std::ios::app", "بفتح ofstream عادي", "بـifstream", "بتحذف الملف الأول"], "a": 0, "why": "app معناها إضافة في الآخر."},
  {"q": "ليه نستخدم getline في while؟", "o": ["لأنها بترجع التدفق وبتقف عند نهاية الملف", "لأنها أسرع من >>", "لأنها بتحول الأرقام", "لأنها بتقفل الملف"], "a": 0, "why": "الفحص في الشرط بيكتشف النهاية."}
 ]
},
{
 "id": 32, "phase": "الأخطاء والملفات", "min": 13, "video": "",
 "title": "stringstream: تقسيم وتحويل النص",
 "blocks": [
  {"p": "`std::stringstream` بيعامل النص كأنه ملف: تقرا منه وتكتب فيه بنفس أسلوب `cin` و`cout`. مثالي لتقسيم سطر وتكوين نص."},
  {"h": "تقسيم سطر"},
  {"code": "#include <iostream>\n#include <sstream>\n#include <string>\n\nint main() {\n    std::string line = \"HTML 50 CSS 50 JS 60\";\n    std::istringstream stream(line);\n\n    std::string name;\n    int lessons = 0;\n    int total = 0;\n\n    while (stream >> name >> lessons) {\n        total += lessons;\n        std::cout << name << \": \" << lessons << \"\\n\";\n    }\n\n    std::cout << \"المجموع \" << total << \"\\n\";\n    return 0;\n}", "file": "split.cpp"},
  {"p": "كل `>>` بتاخد الجزء اللي بعده لحد المسافة. لو النص مش متوازي (اسم بعدد)، الحلقة بتوقف."},
  {"h": "تكوين نص"},
  {"code": "#include <iostream>\n#include <sstream>\n#include <string>\n\nint main() {\n    std::ostringstream out;\n    out << \"الدرس \" << 32 << \" من \" << 40;\n\n    std::string text = out.str();\n    std::cout << text << \" | طول \" << text.size() << \"\\n\";\n    return 0;\n}", "file": "build.cpp"},
  {"p": "`ostringstream` بيبني نص من أجزاء بأنواع مختلفة، و`str()` بترجعه. أنضف من جمع نصوص بـ`+` مع `to_string`."},
  {"h": "تحويل آمن بين النص والرقم"},
  {"code": "#include <iostream>\n#include <sstream>\n#include <string>\n\nint main() {\n    std::string text = \"125\";\n    std::istringstream in(text);\n    int value = 0;\n\n    if (in >> value) {\n        std::cout << value * 2 << \"\\n\";\n    } else {\n        std::cout << \"مش رقم\\n\";\n    }\n\n    return 0;\n}", "file": "parse.cpp"},
  {"h": "بدائل مباشرة"},
  {"list": ["`std::stoi` و`std::stod` للتحويل السريع من نص لرقم.", "`std::to_string` للتحويل من رقم لنص.", "`stringstream` لما تحتاج تنسيق أو تقسيم متعدد.", "في C++17 فيه `std::from_chars` للأداء العالي بدون استثناءات."]},
  {"tip": "لو بتقسيم نص ليه فاصل زي الفاصلة، اقرا بـgetline من stringstream بـ`std::getline(stream, part, ',')`."},
  {"warn": "`std::stoi` بترمي استثناء لو النص مش رقم. `stringstream` بترجع فشل بهدوء. اختار حسب ما إذا كان المدخل موثوق أو من المستخدم."}
 ],
 "quiz": [
  {"q": "إيه فايدة stringstream؟", "o": ["معاملة النص كتدفق للقراءة والكتابة", "قراءة الملفات الثنائية", "تحويل النوع تلقائياً", "تسريع الطباعة"], "a": 0, "why": "بيدي نفس أدوات cin/cout على نص."},
  {"q": "إيه str()؟", "o": ["بترجع النص المكوّن في ostringstream", "بتحول لرقم", "بتقفل التدفق", "بتقسم النص"], "a": 0, "why": "بتستخرج المحتوى كنص."},
  {"q": "إيه الفرق بين stoi وstringstream في الخطأ؟", "o": ["stoi بترمي استثناء وstringstream بترجع فشل", "الاتنين بيمشوا بنفس الطريقة", "stringstream بترمي", "مفيش فرق"], "a": 0, "why": "طريقة الإبلاغ عن الفشل مختلفة."}
 ]
},
{
 "id": 33, "phase": "C++ الحديث", "min": 15, "video": "",
 "title": "optional وvariant: أنواع بتوصف الحقيقة",
 "blocks": [
  {"p": "`std::optional` بتمثل «قيمة أو مفيش»، و`std::variant` بتمثل «قيمة من مجموعة أنواع». الاتنين بيشيلوا الحاجة اللي بنعملها بـ`-1` أو `nullptr` كإشارة."},
  {"h": "optional"},
  {"code": "#include <iostream>\n#include <optional>\n#include <string>\n\nstd::optional<int> find_lesson(const std::string& name) {\n    if (name == \"HTML\") {\n        return 50;\n    }\n    return std::nullopt;\n}\n\nint main() {\n    if (auto n = find_lesson(\"HTML\")) {\n        std::cout << \"عدد الدروس \" << *n << \"\\n\";\n    }\n\n    if (!find_lesson(\"Ruby\")) {\n        std::cout << \"الكورس مش موجود\\n\";\n    }\n\n    return 0;\n}", "file": "optional.cpp"},
  {"p": "`has_value()` أو الفحص المباشر بيقولك فيه قيمة ولا لأ، و`value_or(0)` بيدي بديل افتراضي. `std::nullopt` معناها مفيش قيمة."},
  {"h": "variant"},
  {"code": "#include <iostream>\n#include <string>\n#include <variant>\n\nint main() {\n    std::variant<int, std::string> value = 42;\n    std::cout << std::get<int>(value) << \"\\n\";\n\n    value = std::string(\"درس\");\n    std::cout << std::get<std::string>(value) << \"\\n\";\n\n    if (std::holds_alternative<int>(value)) {\n        std::cout << \"رقم\\n\";\n    } else {\n        std::cout << \"نص\\n\";\n    }\n\n    return 0;\n}", "file": "variant.cpp"},
  {"p": "`std::get<T>` بتاخد القيمة لو النوع مطابق، وإلا بترمي `std::bad_variant_access`. `holds_alternative` بتفحص من غير رمي."},
  {"h": "إمتى تستخدم إيه"},
  {"list": ["نتيجة بحث ممكن تفشل؟ `optional`.", "قيمة ممكن تكون رقم أو نص؟ `variant`.", "خطأ ليه سبب ورسالة؟ استثناء أو `expected` (C++23).", "قيمة افتراضية زي 0 بتتلخبط مع قيمة حقيقية؟ `optional` بتفرّق."]},
  {"tip": "`optional` بيوضح النية في التوقيع: `std::optional<int> find(...)` معناها «ممكن مفيش» من غير ما تقرا التوثيق."},
  {"warn": "متعملش `*opt` قبل ما تتأكد إن فيه قيمة. Dereference على optional فاضي سلوك غير معرّف."}
 ],
 "quiz": [
  {"q": "إيه std::optional؟", "o": ["نوع بيحمل قيمة أو لا شيء", "مصفوفة اختيارية", "مؤشر ذكي", "قالب ترتيب"], "a": 0, "why": "بيمثل غياب القيمة بوضوح."},
  {"q": "إيه معنى std::nullopt؟", "o": ["مفيش قيمة", "القيمة صفر", "قيمة فارغة نصية", "خطأ"], "a": 0, "why": "بتمثل الحالة الفارغة."},
  {"q": "إمتى نستخدم variant؟", "o": ["لما القيمة تكون واحدة من عدة أنواع محددة", "لما نحتاج مصفوفة", "لما نحتاج مؤشر", "لما نحتاج قالب"], "a": 0, "why": "بديل آمن للاتحاد (union)."}
 ]
},
{
 "id": 34, "phase": "C++ الحديث", "min": 14, "video": "",
 "title": "constexpr: حساب وقت الترجمة",
 "blocks": [
  {"p": "`constexpr` بتقول للمترجم: القيمة دي ممكن تتحسب وقت الترجمة. النتيجة بتبقى ثابتة ومفيش أي تكلفة وقت التشغيل."},
  {"h": "قيم ثابتة"},
  {"code": "#include <iostream>\n\nconstexpr int kCourses = 7;\nconstexpr int kLessonsPerCourse = 40;\n\nint main() {\n    constexpr int total = kCourses * kLessonsPerCourse;\n    std::cout << total << \"\\n\";\n    return 0;\n}", "file": "constexpr1.cpp"},
  {"p": "`const` معناها «مش هتتغير»، و`constexpr` معناها «بتتحسب وقت الترجمة». أي `constexpr` هي `const`، والعكس مش صحيح."},
  {"h": "دوال constexpr"},
  {"code": "#include <iostream>\n\nconstexpr int square(int x) {\n    return x * x;\n}\n\nconstexpr int cube(int x) {\n    return x * square(x);\n}\n\nint main() {\n    constexpr int a = cube(3);\n    int runtime = 4;\n\n    std::cout << a << \" \" << square(runtime) << \"\\n\";\n    return 0;\n}", "file": "constexpr2.cpp"},
  {"p": "الدالة `constexpr` بتشتغل في الحالتين: وقت الترجمة لو المدخل ثابت، ووقت التشغيل لو المدخل متغير. نفس الكود، بدون نسختين."},
  {"h": "if constexpr"},
  {"code": "#include <iostream>\n#include <string>\n#include <type_traits>\n\ntemplate <typename T>\nstd::string describe(const T& value) {\n    if constexpr (std::is_integral_v<T>) {\n        return \"عدد صحيح\";\n    } else {\n        return \"نوع تاني\";\n    }\n}\n\nint main() {\n    std::cout << describe(5) << \"\\n\";\n    std::cout << describe(std::string(\"نص\")) << \"\\n\";\n    return 0;\n}", "file": "ifconstexpr.cpp"},
  {"p": "`if constexpr` بتختار الفرع وقت الترجمة، فالفرع اللي مش متطابق مبيترجمش أصلاً. دي أداة أساسية في القوالب."},
  {"h": "فوايد عملية"},
  {"list": ["أرقام سحرية بتتحول لثوابت مسمّاة.", "حسابات ثابتة بتتم مرة واحدة وقت البناء.", "فحص الأنواع في القوالب.", "`static_assert` مع `constexpr` بيمنع أخطاء وقت الترجمة."]},
  {"tip": "أي رقم مهم في الكود يستحق `constexpr` باسم واضح. الكود بيقرا أسرع والأخطاء بتقل."},
  {"warn": "`constexpr` مش «أسرع دايماً»: هي وعد إن الحساب ممكن يتم وقت الترجمة. لو المدخل متغير، بترجع لحساب عادي."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين const وconstexpr؟", "o": ["constexpr بتتحسب وقت الترجمة، const مش شرط", "الاتنين نفس الحاجة", "const أسرع", "constexpr للنصوص بس"], "a": 0, "why": "constexpr أقوى في التوقيت."},
  {"q": "إيه if constexpr؟", "o": ["اختيار فرع وقت الترجمة وإهمال الباقي", "شرط وقت التشغيل", "حلقة", "ماكرو"], "a": 0, "why": "الفرع غير المطابق لا يترجم."},
  {"q": "إيه فايدة static_assert مع constexpr؟", "o": ["منع أخطاء وقت الترجمة", "تسريع البرنامج", "تحويل النوع", "طباعة القيم"], "a": 0, "why": "بتوقف البناء لو الشرط غلط."}
 ]
},
{
 "id": 35, "phase": "الاحتراف", "min": 15, "video": "",
 "title": "الهيدرات والملفات: تقسيم مشروع كبير",
 "blocks": [
  {"p": "لما البرنامج يكبر، بتقسمه: هيدر `.hpp` فيه التعريفات، وملف `.cpp` فيه التنفيذ. ده اللي بيمنع تكرار الكود ويقلل وقت البناء."},
  {"h": "الهيدر"},
  {"code": "#ifndef COURSE_HPP\n#define COURSE_HPP\n\n#include <string>\n#include <vector>\n\nclass Course {\npublic:\n    void add(const std::string& lesson);\n    std::size_t count() const;\n\nprivate:\n    std::vector<std::string> lessons_;\n};\n\n#endif", "file": "course.hpp"},
  {"p": "`#ifndef` و`#define` و`#endif` بيمنعوا تضمين الهيدر أكتر من مرة. البديل الحديث `#pragma once` في أول سطر."},
  {"h": "ملف التنفيذ"},
  {"code": "#include \"course.hpp\"\n\nvoid Course::add(const std::string& lesson) {\n    lessons_.push_back(lesson);\n}\n\nstd::size_t Course::count() const {\n    return lessons_.size();\n}", "file": "course.cpp"},
  {"p": "في ملف التنفيذ بتكتب `Course::` قبل اسم الدالة عشان تقول إنها من الفئة دي. الهيدر بيتضمن بـ`\"` مش `<>` لأنه ملف مشروعك."},
  {"h": "الملف الرئيسي والبناء"},
  {"code": "#include \"course.hpp\"\n#include <iostream>\n\nint main() {\n    Course course;\n    course.add(\"المتغيرات\");\n    course.add(\"الدوال\");\n\n    std::cout << course.count() << \" درس\\n\";\n    return 0;\n}", "file": "main.cpp"},
  {"list": ["بناء على مرحلة واحدة: `g++ main.cpp course.cpp -o app`.", "بناء على مراحل: `g++ -c main.cpp` و`g++ -c course.cpp` ثم `g++ main.o course.o -o app`.", "التغيير في ملف واحد بيعيد بناء ملفه بس — أسرع في المشاريع الكبيرة.", "أدوات البناء (Make وCMake) بتنظم ده تلقائياً."]},
  {"h": "قواعد عملية"},
  {"list": ["الهيدر فيه التعريفات والـinline بس.", "الهيدر ميضمّنش هيدر تاني مش محتاجه.", "التعريفات المتكررة (دوال صغيرة) تتعلّم `inline`.", "المتغيرات العامة في الهيدر تتعلّم `inline` (C++17) أو تتعرّف في ملف واحد."]},
  {"tip": "لو مشروعك فيه أكتر من ٣ ملفات، استخدم CMake من الأول. بتوفر وقت وتخلي البناء متكرر على أي جهاز."},
  {"warn": "تعريف دالة في هيدر من غير `inline` معناها خطأ ربط (multiple definition) لما الهيدر يتضمن في أكتر من ملف."}
 ],
 "quiz": [
  {"q": "إيه وظيفة #ifndef COURSE_HPP؟", "o": ["منع تضمين الهيدر أكتر من مرة", "تعريف متغير", "تضمين مكتبة", "تعليق"], "a": 0, "why": "حارس التضمين التقليدي."},
  {"q": "إزاي نكتب دالة معرّفة في الهيدر في ملف .cpp؟", "o": ["بإضافة Course:: قبل اسم الدالة", "بكتابة الدالة مرتين", "بـinline", "بـstatic"], "a": 0, "why": "لازم تحدد الفئة المالكة."},
  {"q": "ليه تقسيم المشروع لملفات أسرع في البناء؟", "o": ["التغيير في ملف بيعيد بناء ملفه بس", "لأن الملفات أصغر", "لأن g++ أسرع معها", "مش أسرع"], "a": 0, "why": "البناء بيتم على مستوى الملف."}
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
  'اكتب برنامج بيكتب ٣ أسطر في ملف scores.txt، وبعدها يقرا الملف بـgetline ويطبع عدد الأسطر ومحتواها.',
  '''#include <fstream>
#include <iostream>
#include <string>

int main() {
    {
        std::ofstream out("scores.txt");
        if (!out) {
            std::cout << "فشل الفتح\\n";
            return 1;
        }
        out << "HTML 50\\n";
        out << "CSS 50\\n";
        out << "JS 60\\n";
    }

    std::ifstream in("scores.txt");
    std::string line;
    int lines = 0;

    while (std::getline(in, line)) {
        ++lines;
        std::cout << line << "\\n";
    }

    std::cout << lines << " سطر\\n";
    return 0;
}''',
  [{'t': 'فيه ofstream للكتابة', 'js': "return /std::ofstream out\\(\"scores\\.txt\"\\)/.test(code);"},
   {'t': 'قراءة بـgetline في while', 'js': "return /while \\(std::getline\\(in, line\\)\\)/.test(code);"},
   {'t': 'فيه فحص فتح الملف', 'js': "return /if \\(!out\\)/.test(code);"}]),
 32: _ex(
  'عندك نص فيه \"اسم عدد\" متكرر؛ استخدم istringstream لتجميع الأعداد وطباعة المجموع، وostringstream لتكوين جملة فيها المجموع.',
  '''#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::string data = "HTML 50 CSS 50 JS 60";
    std::istringstream in(data);

    std::string name;
    int lessons = 0;
    int total = 0;

    while (in >> name >> lessons) {
        total += lessons;
    }

    std::ostringstream out;
    out << "المجموع " << total << " درس";
    std::cout << out.str() << "\\n";
    return 0;
}''',
  [{'t': 'فيه istringstream', 'js': "return /std::istringstream in\\(data\\)/.test(code);"},
   {'t': 'حلقة قراءة زوج اسم وعدد', 'js': "return /while \\(in >> name >> lessons\\)/.test(code);"},
   {'t': 'فيه ostringstream وstr()', 'js': "return /std::ostringstream out/.test(code)&&/out\\.str\\(\\)/.test(code);"}]),
 33: _ex(
  'اكتب دالة بترجع std::optional<int> لعدد دروس كورس (HTML=50، CSS=50)، واستخدمها مع فحص القيمة وحالة الغياب، وطباعة value_or.',
  '''#include <iostream>
#include <optional>
#include <string>

std::optional<int> lessons_of(const std::string& name) {
    if (name == "HTML" || name == "CSS") {
        return 50;
    }
    return std::nullopt;
}

int main() {
    if (auto n = lessons_of("HTML")) {
        std::cout << *n << "\\n";
    }

    if (!lessons_of("Ruby")) {
        std::cout << "مش موجود\\n";
    }

    std::cout << lessons_of("Ruby").value_or(0) << "\\n";
    return 0;
}''',
  [{'t': 'الدالة بترجع optional<int>', 'js': "return /std::optional<int> lessons_of/.test(code);"},
   {'t': 'بترجع nullopt عند الغياب', 'js': "return /return std::nullopt/.test(code);"},
   {'t': 'فيه value_or', 'js': "return /value_or\\(0\\)/.test(code);"}]),
 34: _ex(
  'عرّف constexpr لدالة بتحسب سعر بعد الضريبة (السعر × 1.14)، استخدمها في حساب ثابت وقت الترجمة وفي حساب بمتغير، واطبع الاتنين.',
  '''#include <iostream>

constexpr double with_tax(double price) {
    return price * 1.14;
}

int main() {
    constexpr double fixed_price = with_tax(100.0);
    double runtime_price = 250.0;

    std::cout << fixed_price << "\\n";
    std::cout << with_tax(runtime_price) << "\\n";
    return 0;
}''',
  [{'t': 'دالة constexpr', 'js': "return /constexpr double with_tax\\(double price\\)/.test(code);"},
   {'t': 'الحساب بالضريبة', 'js': "return /price \\* 1\\.14/.test(code);"},
   {'t': 'استخدام ثابت وقت الترجمة', 'js': "return /constexpr double fixed_price = with_tax\\(100\\.0\\)/.test(code);"}]),
 35: _ex(
  'اكتب هيدر course.hpp فيه فئة Course بتعريف add وcount وحارس تضمين، وملف course.cpp فيه التنفيذ، وmain.cpp يستخدمها ويطبع العدد.',
  '''#ifndef COURSE_HPP
#define COURSE_HPP

#include <string>
#include <vector>

class Course {
public:
    void add(const std::string& lesson);
    std::size_t count() const;

private:
    std::vector<std::string> lessons_;
};

#endif

// course.cpp
#include "course.hpp"

void Course::add(const std::string& lesson) {
    lessons_.push_back(lesson);
}

std::size_t Course::count() const {
    return lessons_.size();
}

// main.cpp
#include "course.hpp"
#include <iostream>

int main() {
    Course course;
    course.add("المتغيرات");
    std::cout << course.count() << "\\n";
    return 0;
}''',
  [{'t': 'فيه حارس تضمين', 'js': "return /#ifndef COURSE_HPP/.test(code)&&/#define COURSE_HPP/.test(code)&&/#endif/.test(code);"},
   {'t': 'التنفيذ بستخدم Course::', 'js': "return /void Course::add\\(const std::string& lesson\\)/.test(code)&&/std::size_t Course::count\\(\\) const/.test(code);"},
   {'t': 'main بيستخدم الهيدر', 'js': "return /#include \"course\\.hpp\"/.test(code);"}]),
}
