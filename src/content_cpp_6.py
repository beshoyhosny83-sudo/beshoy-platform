# -*- coding: utf-8 -*-
# كورس C++ — الدروس 36 إلى 40

LESSONS = [
{
 "id": 36, "phase": "الاحتراف", "min": 14, "video": "",
 "title": "const صح: نية واضحة وكود أأمن",
 "blocks": [
  {"p": "`const` بتقول للمترجم وللقارئ إن القيمة دي مش هتتغير. استخدامها صح بيمنع أخطاء وبيفتح تحسينات للمترجم."},
  {"h": "const مع المتغيرات والمراجع"},
  {"code": "#include <iostream>\n#include <string>\n\nvoid print(const std::string& text) {\n    std::cout << text << \" طول \" << text.size() << \"\\n\";\n}\n\nint main() {\n    const int limit = 40;\n    std::string name = \"C++\";\n\n    print(name);\n    std::cout << limit << \"\\n\";\n    return 0;\n}", "file": "const1.cpp"},
  {"p": "`const std::string&` معناها: مفيش نسخ (أسرع) ومفيش تعديل (أأمن). دي التوقيع اللي هتستخدمه كتير للمدخلات النصية."},
  {"h": "const في الفئات"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Counter {\npublic:\n    void add(int value) { total_ += value; }\n    int total() const { return total_; }\n\nprivate:\n    int total_ = 0;\n};\n\nint main() {\n    Counter counter;\n    counter.add(5);\n\n    const Counter& ref = counter;\n    std::cout << ref.total() << \"\\n\";\n    return 0;\n}", "file": "const2.cpp"},
  {"p": "الدالة اللي مش بتغيّر الكائن لازم تتعلّم `const` بعد اسمها. بدونها مش هتقدر تناديها على كائن `const` ولا على مرجع `const&`."},
  {"h": "قواعد عملية"},
  {"list": ["المدخلات الكبيرة: `const T&`.", "المدخلات الصغيرة (int وdouble): بالقيمة.", "الدوال اللي مش بتعدّل: `const`.", "المتغيرات اللي مش هتتغير: `const`.", "`constexpr` للقيم المعروفة وقت الترجمة."]},
  {"tip": "ابدأ بـconst في كل حاجة ممكنة. الأسهل إنك تشيلها بعدين لو احتجت، وأصعب إنك تضيفها في مشروع كبير."},
  {"warn": "`const` على مؤشر مش زي `const` على القيمة المشار إليها. `const int* p` مش هتغيّر القيمة، و`int* const p` مش هتغيّر المؤشر نفسه."}
 ],
 "quiz": [
  {"q": "إيه فايدة const T& في وسائط الدوال؟", "o": ["بدون نسخ وبدون تعديل", "بتنسخ القيمة", "بتسرع الطباعة", "بتمنع النداء"], "a": 0, "why": "مرجع ثابت = كفاءة وأمان."},
  {"q": "ليه الدالة اللي مش بتعدّل الكائن تتعلّم const؟", "o": ["عشان تنفع تُنادى على كائنات const", "عشان تكون أسرع", "عشان ترجع قيمة", "مش مهمة"], "a": 0, "why": "بدون const مش هتشتغل على const&."},
  {"q": "إيه معنى const int* p؟", "o": ["القيمة المشار إليها ثابتة", "المؤشر نفسه ثابت", "الاتنين ثابتين", "مفيش ثابت"], "a": 0, "why": "const بتحكم على القيمة لا المؤشر."}
 ]
},
{
 "id": 37, "phase": "الاحتراف", "min": 14, "video": "",
 "title": "الأداء: نسخ أقل وmove أنضف",
 "blocks": [
  {"p": "أغلب بطء برامج C++ المكتوبة بسرعة مش من الخوارزمية، بل من نسخ زيادة. تقليل النسخ هو أول تحسين حقيقي."},
  {"h": "النسخ الخفي"},
  {"code": "#include <iostream>\n#include <string>\n#include <vector>\n\nint main() {\n    std::vector<std::string> lessons;\n    std::string title = \"المتغيرات\";\n\n    lessons.push_back(title);            // نسخة\n    lessons.push_back(std::move(title)); // نقل: مفيش نسخ\n\n    std::cout << lessons.size() << \" عنصر\\n\";\n    std::cout << (title.empty() ? \"فاضي\" : \"فيه\") << \"\\n\";\n    return 0;\n}", "file": "move.cpp"},
  {"p": "`std::move` مبتحركش حاجة بنفسها؛ هي بتحوّل القيمة لمرجع rvalue عشان الـmove constructor تتنادى. بعد النقل الكائن بيبقى في حالة صالحة لكن مش معروف محتواه."},
  {"h": "تمرير بالمرجع مش بالنسخة"},
  {"code": "#include <iostream>\n#include <string>\n#include <vector>\n\nlong total_size(const std::vector<std::string>& items) {\n    long total = 0;\n    for (const auto& item : items) {\n        total += static_cast<long>(item.size());\n    }\n    return total;\n}\n\nint main() {\n    std::vector<std::string> items{\"HTML\", \"CSS\", \"JS\"};\n    std::cout << total_size(items) << \"\\n\";\n    return 0;\n}", "file": "ref.cpp"},
  {"p": "تمرير `vector` بالنسخة بينسخ كل عنصر. بالمرجع `const&` التكلفة صفر، والحلقة بـ`const auto&` بتوفر نسخ كل عنصر كمان."},
  {"h": "احتياطات حقيقية"},
  {"list": ["`reserve` قبل إضافة عدد معروف لـ`vector` بيمنع إعادة التوزيع.", "`emplace_back` بتبني العنصر في مكانه بدل بناء ونسخ.", "الإرجاع بالقيمة مش مشكلة: المترجم بيعمل RVO ويشيل النسخة.", "`std::string_view` للقراءة بدون نسخ (C++17)."]},
  {"h": "متضيّعش وقت في التخمين"},
  {"p": "قِس الأول. `perf` أو عدّاد بسيط بيقولك الجزء البطيء فعلاً. أغلب التخمين بيتطلع غلط، والتحسين في المكان الغلط بيزوّد التعقيد من غير فايدة."},
  {"tip": "قاعدة سهلة: كل معامل كبير خُده `const&`، وكل معامل هتخزنه خُده بالقيمة وحرّكه لـ`std::move` جوه."},
  {"warn": "متستخدمش `std::move` على متغير وبعدها تقرا منه. النقل مش حذف، لكن المحتوى مش مضمون، والقراءة بعده غالباً خطأ منطقي."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله std::move؟", "o": ["بتحوّل القيمة لمرجع rvalue لتنشيط النقل", "بتحذف القيمة", "بتنسخ القيمة", "بتغيّر النوع"], "a": 0, "why": "هي تحويل نوع لا حركة فعلية."},
  {"q": "إيه أفضل طريقة لتمرير vector كبير للقراءة؟", "o": ["const std::vector<T>&", "بالقيمة", "بمؤشر خام", "بنسخة const"], "a": 0, "why": "مرجع ثابت بدون نسخ."},
  {"q": "إيه فايدة reserve؟", "o": ["منع إعادة توزيع الذاكرة المتكررة", "حذف العناصر", "ترتيب العناصر", "تحويل النوع"], "a": 0, "why": "بتحجز سعة مسبقاً."}
 ]
},
{
 "id": 38, "phase": "الاحتراف", "min": 13, "video": "",
 "title": "namespaces: منع تصادم الأسماء",
 "blocks": [
  {"p": "الـnamespace حاوية أسماء بتفصل كودك عن المكتبات وعن أجزاء مشروعك. كل حاجة في المكتبة القياسية جوه `std`."},
  {"h": "تعريف واستخدام"},
  {"code": "#include <iostream>\n\nnamespace platform {\n    int lesson_count = 40;\n\n    void greet() {\n        std::cout << \"أهلاً من المنصة\\n\";\n    }\n}\n\nnamespace exams {\n    int lesson_count = 25;\n}\n\nint main() {\n    platform::greet();\n    std::cout << platform::lesson_count << \" \" << exams::lesson_count << \"\\n\";\n    return 0;\n}", "file": "ns.cpp"},
  {"p": "نفس الاسم `lesson_count` موجود في نطاقين مختلفين بدون تصادم. الوصول بالكامل: `namespace::name`."},
  {"h": "using بحذر"},
  {"code": "#include <iostream>\n#include <string>\n\nnamespace app {\n    std::string version = \"1.0\";\n}\n\nint main() {\n    using app::version;\n    using std::cout;\n\n    cout << version << \"\\n\";\n    return 0;\n}", "file": "using.cpp"},
  {"p": "`using app::version` بتجيب اسم واحد. `using namespace std;` بتجيب كل الأسماء وبتفتح باب التصادم، فالأفضل في الهيدرات تتجنبها تماماً."},
  {"h": "نطاقات متداخلة"},
  {"list": ["`namespace a::b::c` شكل مختصر (C++17).", "الـnamespace المجهول بيدي ربط داخلي (زي static).", "الـalias: `namespace bh = platform::courses;`.", "في الهيدرات استخدم أسماء كاملة `std::string` مش `string`."]},
  {"h": "قاعدة الفريق"},
  {"p": "في ملفات `.cpp` ممكن `using namespace std;` في نطاق ضيق، لكن في الهيدرات لأ. السبب: أي ملف بيضمّن الهيدر بيورث الفتح ده بدون ما يدري."},
  {"tip": "اختار اسم namespace واضح لمشروعك زي `bh` أو اسم المنصة، واستخدمه في كل الملفات. ده بيمنع تصادم مع أي مكتبة مستقبلية."},
  {"warn": "`using namespace std;` مع دالة اسمها `count` أو `distance` بيعمل لبس مع `std::count`. أسماء قصيرة شائعة هي أكتر اللي بتتصادم."}
 ],
 "quiz": [
  {"q": "إيه وظيفة namespace؟", "o": ["تجميع الأسماء لمنع التصادم", "تسريع الكود", "تحويل الأنواع", "إدارة الذاكرة"], "a": 0, "why": "بتحط الأسماء في نطاق منفصل."},
  {"q": "ليه نتجنب using namespace std في الهيدرات؟", "o": ["بتفتح كل الأسماء لكل ملف يضمّن الهيدر", "بتسبب خطأ ترجمة دايماً", "بطيئة", "مش مدعومة"], "a": 0, "why": "التأثير بيمتد لكل ملف شامل."},
  {"q": "إزاي تعمل اختصار لاسم namespace طويل؟", "o": ["namespace alias: namespace bh = ...;", "بـusing namespace", "بـtypedef", "بـ#define"], "a": 0, "why": "الـalias بيدي اسم أقصر لنفس النطاق."}
 ]
},
{
 "id": 39, "phase": "الاحتراف", "min": 15, "video": "",
 "title": "التصحيح: assert وsanitizers وCMake",
 "blocks": [
  {"p": "أدوات التصحيح بتكشف أخطاء مش بتظهر في الترجمة: قراءة ذاكرة بعد تحريرها، فهرس بره المدى، وسلوك غير معرّف. استخدمها من أول يوم."},
  {"h": "assert: عقد في الكود"},
  {"code": "#include <cassert>\n#include <iostream>\n\nint average(int total, int count) {\n    assert(count > 0);\n    return total / count;\n}\n\nint main() {\n    std::cout << average(100, 4) << \"\\n\";\n    return 0;\n}", "file": "assert.cpp"},
  {"p": "`assert` بتوقف البرنامج لو الشرط غلط، وبتتشال تلقائياً في بناء الإصدار لما تعرّف `NDEBUG`. استخدمها لفرضيات المبرمج، مش لفحص مدخل المستخدم."},
  {"h": "sanitizers"},
  {"code": "g++ -std=c++17 -g -fsanitize=address,undefined main.cpp -o app\n./app", "file": "build.sh"},
  {"list": ["`-g` بتضيف معلومات التصحيح للأسماء وأرقام السطور.", "`-fsanitize=address` بتكشف تسريب الذاكرة والقراءة بعد التحرير.", "`-fsanitize=undefined` بتكشف السلوك غير المعرّف زي القسمة على صفر.", "`-Wall -Wextra` بتظهر تحذيرات مهمة كتير بتتجاهلها عادة.", "التكلفة في السرعة مقبولة في التطوير، وشيلها في الإصدار."]},
  {"h": "CMake"},
  {"code": "cmake_minimum_required(VERSION 3.16)\nproject(bh_cpp CXX)\n\nset(CMAKE_CXX_STANDARD 17)\nset(CMAKE_CXX_STANDARD_REQUIRED ON)\n\nadd_executable(app main.cpp course.cpp)\ntarget_compile_options(app PRIVATE -Wall -Wextra)", "file": "CMakeLists.txt"},
  {"p": "بـCMake البناء بيبقى متكرر على أي جهاز: `cmake -S . -B build` ثم `cmake --build build`. المشروع بيكبر من غير ما تكتب أوامر طويلة كل مرة."},
  {"h": "ترتيب عملي للتصحيح"},
  {"list": ["شغّل بـ`-Wall -Wextra` وصلّح التحذيرات.", "شغّل بـsanitizers على السيناريو اللي بيفشل.", "استخدم `assert` لتضييق المكان.", "لو لسه مش واضح، شغّل `gdb ./app` و`run` و`bt` بعد الانهيار."]},
  {"tip": "أضف هدف `build` في CMake بيشغّل sanitizers للتطوير، وهدف `release` بدونها. متخلطش الاتنين في هدف واحد."},
  {"warn": "سلوك غير معرّف مش معناه «بيشتغل عادي». ممكن يشتغل على جهازك وينهار على جهاز تاني أو بعد تحديث المترجم. الـsanitizer بيكشفه."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله fsanitize=address؟", "o": ["بتكشف أخطاء وتسريب الذاكرة", "بتسرع البرنامج", "بتشيل التحذيرات", "بترتب الملفات"], "a": 0, "why": "أداة فحص ذاكرة وقت التشغيل."},
  {"q": "إمتى assert بتتشال؟", "o": ["لما NDEBUG يتعرّف في بناء الإصدار", "دايماً", "أبداً", "لما تعرّف -g"], "a": 0, "why": "بناء الإصدار بيشيلها."},
  {"q": "إيه أول أمر في CMake يحدد الملفات التنفيذية؟", "o": ["add_executable", "add_library", "project", "target_link"], "a": 0, "why": "add_executable بتعرّف البرنامج وملفاته."}
 ]
},
{
 "id": 40, "phase": "المشروع النهائي", "min": 18, "video": "",
 "title": "مشروع نهائي: سجل درجات كامل",
 "blocks": [
  {"p": "المشروع الأخير بيجمع الكورس كله: فئات، `vector`، `map`، قوالب، لامبدا، خوارزميات، ملفات، استثناءات، و`const` صح."},
  {"h": "المطلوب"},
  {"list": ["`Student` فيها اسم وقائمة درجات ومتوسط.", "`GradeBook` بتضيف طالب، وبتلاقي طالب بالاسم، وبتطبع الترتيب تنازلياً بالمتوسط.", "حفظ وقراءة من ملف نصي بصيغة `الاسم درجة درجة ...`.", "استثناء لو الطالب مش موجود أو الملف مش مقروء."]},
  {"h": "الفئات"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <numeric>\n#include <stdexcept>\n#include <string>\n#include <utility>\n#include <vector>\n\nclass Student {\npublic:\n    explicit Student(std::string name) : name_(std::move(name)) {}\n\n    void add_grade(double grade) { grades_.push_back(grade); }\n\n    double average() const {\n        if (grades_.empty()) {\n            return 0.0;\n        }\n        return std::accumulate(grades_.begin(), grades_.end(), 0.0) /\n               static_cast<double>(grades_.size());\n    }\n\n    const std::string& name() const { return name_; }\n    const std::vector<double>& grades() const { return grades_; }\n\nprivate:\n    std::string name_;\n    std::vector<double> grades_;\n};\n\nclass GradeBook {\npublic:\n    void add(Student student) { students_.push_back(std::move(student)); }\n\n    const Student& find(const std::string& name) const {\n        auto it = std::find_if(students_.begin(), students_.end(),\n                               [&name](const Student& s) { return s.name() == name; });\n        if (it == students_.end()) {\n            throw std::out_of_range(\"الطالب مش موجود\");\n        }\n        return *it;\n    }\n\n    void print_ranking() const {\n        std::vector<const Student*> sorted;\n        for (const auto& s : students_) {\n            sorted.push_back(&s);\n        }\n\n        std::sort(sorted.begin(), sorted.end(), [](const Student* a, const Student* b) {\n            return a->average() > b->average();\n        });\n\n        for (const auto* s : sorted) {\n            std::cout << s->name() << \": \" << s->average() << \"\\n\";\n        }\n    }\n\n    std::size_t size() const { return students_.size(); }\n\nprivate:\n    std::vector<Student> students_;\n};", "file": "gradebook.cpp"},
  {"h": "الحفظ والقراءة"},
  {"code": "#include <fstream>\n#include <sstream>\n#include <stdexcept>\n#include <string>\n\nvoid save(const GradeBook& book, const std::string& path);\n\nstd::string line_of(const Student& s) {\n    std::ostringstream out;\n    out << s.name();\n    for (double g : s.grades()) {\n        out << ' ' << g;\n    }\n    return out.str();\n}\n\nvoid save_all(const std::vector<Student>& students, const std::string& path) {\n    std::ofstream out(path);\n    if (!out) {\n        throw std::runtime_error(\"مش قادر أكتب الملف\");\n    }\n    for (const auto& s : students) {\n        out << line_of(s) << \"\\n\";\n    }\n}", "file": "storage.cpp"},
  {"p": "الحفظ بصيغة نصية بسيطة بيفيد في القراءة والتصحيح. لو البيانات معقدة استخدم JSON، لكن النص كافي هنا."},
  {"h": "الـmain"},
  {"code": "#include <iostream>\n\nint main() {\n    GradeBook book;\n\n    Student a(\"بشوي\");\n    a.add_grade(90);\n    a.add_grade(95);\n\n    Student b(\"سارة\");\n    b.add_grade(80);\n    b.add_grade(88);\n\n    book.add(a);\n    book.add(std::move(b));\n\n    book.print_ranking();\n\n    try {\n        book.find(\"مش موجود\");\n    } catch (const std::out_of_range& e) {\n        std::cout << \"خطأ: \" << e.what() << \"\\n\";\n    }\n\n    return 0;\n}", "file": "main.cpp", "frag": True},
  {"h": "إزاي تختبره"},
  {"list": ["أضف طالبين وشوف الترتيب تنازلي بالمتوسط.", "جرّب طالب من غير درجات: متوسطه صفر بدون انهيار.", "جرّب بحث عن اسم مش موجود: استثناء برسالة واضحة.", "احفظ الملف، اقراه، وقارن البيانات."]},
  {"h": "اللي اتعلمته في الكورس"},
  {"list": ["أساسيات اللغة والأنواع والمراجع.", "الفئات والوراثة وتعدد الأشكال.", "القوالب والمكتبة القياسية والخوارزميات.", "إدارة الذاكرة بـRAII والمؤشرات الذكية.", "الملفات والأخطاء والأدوات."]},
  {"tip": "خد المشروع ده كأساس: ضيف حفظ تلقائي، أو ترتيب حسب المادة، أو واجهة نصية بسيطة. كل إضافة بتثبت اللي اتعلمته."},
  {"warn": "لو التصميم بقى معقد، اسأل: مين بيملك البيانات؟ الإجابة بتحدد كل حاجة: النسخ والنقل والمراجع وأدوات التخزين."}
 ],
 "quiz": [
  {"q": "ليه بنخزن const Student* في الترتيب بدل نسخ الطلاب؟", "o": ["لتجنب نسخ الكائنات وتعديل الأصل", "لأن vector مش بتقبل كائنات", "لأن المؤشرات أسرع دايماً", "لأنها إجبارية"], "a": 0, "why": "بنرتب مراجع لكائنات موجودة."},
  {"q": "إيه اللي بيحصل لو طالب من غير درجات؟", "o": ["متوسطه صفر بدون قسمة على صفر", "البرنامج ينهار", "استثناء", "بينحذف"], "a": 0, "why": "الفحص بيمنع القسمة على صفر."},
  {"q": "إمتى نرمي out_of_range في المشروع؟", "o": ["لما البحث عن طالب مش موجود", "لما الملف يتفتح", "لما نضيف طالب", "لما نطبع"], "a": 0, "why": "الاسم المطلوب غير موجود."}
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
  'اكتب دالة print_names بتاخد const vector<string>& وتطبع الأسماء، ودالة total بتاخد const Course& وتنادي طريقة const، واستخدمهم في main.',
  '''#include <iostream>
#include <string>
#include <vector>

class Course {
public:
    Course(std::string name, int lessons) : name_(std::move(name)), lessons_(lessons) {}

    const std::string& name() const { return name_; }
    int lessons() const { return lessons_; }

private:
    std::string name_;
    int lessons_;
};

void print_names(const std::vector<std::string>& names) {
    for (const auto& name : names) {
        std::cout << name << "\\n";
    }
}

int total(const Course& course) {
    return course.lessons();
}

int main() {
    std::vector<std::string> names{"HTML", "CSS"};
    Course c("C++", 40);

    print_names(names);
    std::cout << total(c) << "\\n";
    return 0;
}''',
  [{'t': 'دالة بتاخد const vector<string>&', 'js': "return /void print_names\\(const std::vector<std::string>& names\\)/.test(code);"},
   {'t': 'طريقة const في الفئة', 'js': "return /int lessons\\(\\) const/.test(code);"},
   {'t': 'دالة بتاخد const Course&', 'js': "return /int total\\(const Course& course\\)/.test(code);"}]),
 37: _ex(
  'عندك vector<string>؛ استخدم reserve قبل الإضافة، وأضف عنصر بـstd::move من متغير محلي، واطبع الحجم ومحتوى المتغير بعد النقل.',
  '''#include <iostream>
#include <string>
#include <utility>
#include <vector>

int main() {
    std::vector<std::string> items;
    items.reserve(3);

    std::string title = "المتغيرات";
    items.push_back(title);
    items.push_back(std::move(title));

    std::cout << items.size() << " عنصر\\n";
    std::cout << (title.empty() ? "فاضي" : "فيه") << "\\n";
    return 0;
}''',
  [{'t': 'فيه reserve', 'js': "return /items\\.reserve\\(3\\)/.test(code);"},
   {'t': 'فيه std::move عند الإضافة', 'js': "return /items\\.push_back\\(std::move\\(title\\)\\)/.test(code);"},
   {'t': 'فيه فحص بعد النقل', 'js': "return /title\\.empty\\(\\)/.test(code);"}]),
 38: _ex(
  'اعمل namespace اسمه platform فيه lesson_count وprint، وnamespace تاني اسمه exams فيه lesson_count، واستخدم alias، واطبع القيمتين.',
  '''#include <iostream>

namespace platform {
    int lesson_count = 40;

    void print() {
        std::cout << "المنصة\\n";
    }
}

namespace exams {
    int lesson_count = 25;
}

namespace bh = platform;

int main() {
    platform::print();
    std::cout << platform::lesson_count << " " << exams::lesson_count << "\\n";
    std::cout << bh::lesson_count << "\\n";
    return 0;
}''',
  [{'t': 'فيه namespace platform', 'js': "return /namespace platform \\{/.test(code);"},
   {'t': 'اسم lesson_count في نطاقين', 'js': "return /namespace exams \\{/.test(code)&&/exams::lesson_count/.test(code);"},
   {'t': 'فيه namespace alias', 'js': "return /namespace bh = platform;/.test(code);"}]),
 39: _ex(
  'اكتب برنامج فيه دالة بتتحقق من الشرط بـassert إن المقام مش صفر، واستخدمها، واكتب تعليق فيه أمر الترجمة مع sanitizers و-Wall.',
  '''#include <cassert>
#include <iostream>

int ratio(int total, int count) {
    assert(count > 0);
    return total / count;
}

// الترجمة: g++ -std=c++17 -g -Wall -Wextra -fsanitize=address,undefined main.cpp -o app

int main() {
    std::cout << ratio(100, 4) << "\\n";
    return 0;
}''',
  [{'t': 'فيه cassert وassert', 'js': "return /#include <cassert>/.test(code)&&/assert\\(count > 0\\)/.test(code);"},
   {'t': 'فيه أمر الترجمة بالـsanitizers', 'js': "return /-fsanitize=address,undefined/.test(code);"},
   {'t': 'فيه تحذيرات مفعّلة', 'js': "return /-Wall -Wextra/.test(code);"}]),
 40: _ex(
  'اكتب سجل درجات: فئة Student فيها اسم وvector<double> ومتوسط، وفئة GradeBook بتضيف طالب وبتلاقيه بالاسم بترمي out_of_range لو مش موجود، وmain يطبع متوسط طالب.',
  '''#include <algorithm>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

class Student {
public:
    explicit Student(std::string name) : name_(std::move(name)) {}

    void add_grade(double grade) { grades_.push_back(grade); }

    double average() const {
        if (grades_.empty()) {
            return 0.0;
        }
        return std::accumulate(grades_.begin(), grades_.end(), 0.0) /
               static_cast<double>(grades_.size());
    }

    const std::string& name() const { return name_; }

private:
    std::string name_;
    std::vector<double> grades_;
};

class GradeBook {
public:
    void add(Student student) { students_.push_back(std::move(student)); }

    const Student& find(const std::string& name) const {
        auto it = std::find_if(students_.begin(), students_.end(),
                               [&name](const Student& s) { return s.name() == name; });
        if (it == students_.end()) {
            throw std::out_of_range("الطالب مش موجود");
        }
        return *it;
    }

    std::size_t size() const { return students_.size(); }

private:
    std::vector<Student> students_;
};

int main() {
    GradeBook book;

    Student a("بشوي");
    a.add_grade(90);
    a.add_grade(95);
    book.add(a);

    try {
        std::cout << book.find("بشوي").average() << "\\n";
        book.find("مش موجود");
    } catch (const std::out_of_range& e) {
        std::cout << "خطأ: " << e.what() << "\\n";
    }

    std::cout << book.size() << "\\n";
    return 0;
}''',
  [{'t': 'فئة Student بمتوسط', 'js': "return /class Student/.test(code)&&/double average\\(\\) const/.test(code);"},
   {'t': 'GradeBook فيها find بترمي out_of_range', 'js': "return /const Student& find\\(const std::string& name\\) const/.test(code)&&/throw std::out_of_range/.test(code);"},
   {'t': 'الترتيب/البحث بـfind_if ولامبدا', 'js': "return /std::find_if\\(students_\\.begin\\(\\), students_\\.end\\(\\)/.test(code);"}]),
}
