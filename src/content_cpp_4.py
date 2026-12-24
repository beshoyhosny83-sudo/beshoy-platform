# -*- coding: utf-8 -*-
# كورس C++ — الدروس 26 إلى 30

LESSONS = [
{
 "id": 26, "phase": "اللامبدا والذاكرة", "min": 14, "video": "",
 "title": "اللامبدا (lambda): دوال صغيرة في مكانها",
 "blocks": [
  {"p": "اللامبدا دالة بتكتبها جوه السطر نفسه، من غير اسم. مفيدة لما تحتاج دالة صغيرة مرة واحدة، زي شرط ترتيب أو فلتر."},
  {"h": "الشكل"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> v{3, 8, 1};\n\n    auto add = [](int a, int b) { return a + b; };\n    std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });\n\n    std::cout << add(2, 3) << \" \" << v.front() << \"\\n\";\n    return 0;\n}", "file": "lambda1.cpp"},
  {"p": "`[]` قائمة الالتقاط، بعدها الوسائط، بعدها الجسم. اللامبدا اللي مش بتلتقط حاجة بتتحول لمؤشر دالة عادي."},
  {"h": "الالتقاط"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> v{3, 8, 1};\n    int bonus = 10;\n    int sum = 0;\n\n    auto with_bonus = [bonus](int x) { return x + bonus; };\n    std::for_each(v.begin(), v.end(), [&sum](int x) { sum += x; });\n\n    std::cout << with_bonus(5) << \" \" << sum << \"\\n\";\n    return 0;\n}", "file": "lambda2.cpp"},
  {"list": ["`[bonus]` بتاخد نسخة: تعديلها جوه اللامبدا مش بيأثر بره.", "`[&sum]` بتاخد مرجع: التعديل بيمشي على المتغير الأصلي.", "`[=]` تلتقط كل حاجة مستخدمة بالنسخ، `[&]` بالمرجع.", "`[this]` تلتقط الكائن الحالي جوه طريقة في فئة."]},
  {"h": "استخدامات شائعة"},
  {"list": ["شرط ترتيب مخصص في `sort`.", "فلتر في `find_if` و`count_if`.", "معالجة عنصر في `for_each`.", "مقارنة في `std::set` أو `std::priority_queue`."]},
  {"tip": "لو اللامبدا بقت طويلة أو مستخدمة في مكانين، حوّلها دالة عادية باسم واضح. الاسم بيشرح النية."},
  {"warn": "الالتقاط بالمرجع `[&]` في لامبدا بتعيش بعد نهاية الدالة = مرجع لداخل ميت. لو اللامبدا هتتخزن أو تتنقل، التقط بالنسخ أو استخدم `[=]`."}
 ],
 "quiz": [
  {"q": "إيه وظيفة [] في اللامبدا؟", "o": ["قائمة الالتقاط من النطاق المحيط", "الوسائط", "نوع الإرجاع", "جسم الدالة"], "a": 0, "why": "بتحدد المتغيرات اللي اللامبدا تشوفها."},
  {"q": "إيه الفرق بين [x] و[&x]؟", "o": ["نسخة مقابل مرجع", "مرجع مقابل نسخة", "مفيش فرق", "الاتنين مرجع"], "a": 0, "why": "الأولى بتنسخ والثانية بتشير للأصل."},
  {"q": "إمتى نحول اللامبدا لدالة عادية؟", "o": ["لما تبقى طويلة أو مستخدمة في أكتر من مكان", "لما تكون قصيرة", "لما تستخدم int", "عمرها ما تتحول"], "a": 0, "why": "الاسم بيوضح النية وبيقلل التكرار."}
 ]
},
{
 "id": 27, "phase": "اللامبدا والذاكرة", "min": 15, "video": "",
 "title": "المؤشرات الذكية: unique_ptr وshared_ptr",
 "blocks": [
  {"p": "في C++ الحديث بنادراً بنكتب `new` و`delete` بإيدينا. المؤشرات الذكية بتحرر الذاكرة تلقائياً لما الكائن يخرج من النطاق."},
  {"h": "unique_ptr: ملكية واحدة"},
  {"code": "#include <iostream>\n#include <memory>\n#include <string>\n#include <utility>\n\nclass Lesson {\npublic:\n    explicit Lesson(std::string title) : title_(std::move(title)) {}\n    ~Lesson() { std::cout << \"تحرير \" << title_ << \"\\n\"; }\n\n    const std::string& title() const { return title_; }\n\nprivate:\n    std::string title_;\n};\n\nint main() {\n    std::unique_ptr<Lesson> one = std::make_unique<Lesson>(\"HTML\");\n    std::cout << one->title() << \"\\n\";\n\n    std::unique_ptr<Lesson> moved = std::move(one);\n    std::cout << (one ? \"فيه\" : \"فاضي\") << \"\\n\";\n    return 0;\n}", "file": "unique.cpp"},
  {"p": "`unique_ptr` مش بيتنسخ، بيتنقل بس. ده بيخلي الملكية واضحة: كائن واحد بس مسؤول عن الحذف. `std::move` بتنقل الملكية وتخلي الأصل فاضي."},
  {"h": "shared_ptr: ملكية مشتركة"},
  {"code": "#include <iostream>\n#include <memory>\n\nint main() {\n    std::shared_ptr<int> a = std::make_shared<int>(42);\n    std::shared_ptr<int> b = a;\n\n    std::cout << a.use_count() << \" ملاك\\n\";\n    b.reset();\n    std::cout << a.use_count() << \" ملاك\\n\";\n    return 0;\n}", "file": "shared.cpp"},
  {"p": "`shared_ptr` بيعدّ الملاك، وبيمسح الكائن لما العدد يوصل صفر. `weak_ptr` بيمسك مرجع من غير ما يزوّد العدد، وبيمنع الدوران (cycles)."},
  {"h": "قواعد الاختيار"},
  {"list": ["محتاج مالك واحد؟ `unique_ptr`.", "محتاج مشاركة ملكية حقيقية؟ `shared_ptr`.", "محتاج تشير لكائن مش مالكه؟ مؤشر عادي أو مرجع.", "محتاج تكسر دوران بين shared_ptr؟ `weak_ptr`.", "محتاج مصفوفة ديناميكية؟ `std::vector` مش `new[]`."]},
  {"tip": "استخدم `std::make_unique` و`std::make_shared` مش `new`. أأمن لو الاستثناء حصل في النص."},
  {"warn": "`shared_ptr` لكل حاجة تكلفة: عدّ ذري (atomic) وتخصيص زيادة. لو الملكية واحدة، `unique_ptr` أخف وأوضح."}
 ],
 "quiz": [
  {"q": "إيه الفرق الأساسي بين unique_ptr وshared_ptr؟", "o": ["unique ملكية واحدة ومش بيتنسخ، وshared ملكية مشتركة بعدّ", "unique أبطأ", "shared مش بيحرر الذاكرة", "مفيش فرق"], "a": 0, "why": "unique بيتنقل بس، وshared بيتنسخ بعدّ."},
  {"q": "إيه اللي بيحصل بعد std::move على unique_ptr؟", "o": ["الأصل يبقى فاضي والملكية تروح للجديد", "الاتنين بيملكوا", "الكائن يتحذف", "خطأ ترجمة"], "a": 0, "why": "النقل بيحوّل الملكية."},
  {"q": "إيه فايدة weak_ptr؟", "o": ["مرجع من غير زيادة العدّ لمنع الدوران", "تحرير أسرع", "نسخ الكائن", "تحويل النوع"], "a": 0, "why": "بيمنع تسريب الذاكرة بسبب الدورات."}
 ]
},
{
 "id": 28, "phase": "اللامبدا والذاكرة", "min": 14, "video": "",
 "title": "RAII: الموارد بتتحرر لوحدها",
 "blocks": [
  {"p": "RAII قاعدة: أي مورد (ذاكرة، ملف، قفل، اتصال) بيتحجز في الـconstructor وبيتحرر في الـdestructor. كده حتى لو حصل استثناء، التنظيف بيحصل."},
  {"h": "حارس ملف"},
  {"code": "#include <cstdio>\n#include <iostream>\n\nclass FileGuard {\npublic:\n    explicit FileGuard(const char* path) : file_(std::fopen(path, \"w\")) {}\n\n    ~FileGuard() {\n        if (file_ != nullptr) {\n            std::fclose(file_);\n        }\n    }\n\n    FileGuard(const FileGuard&) = delete;\n    FileGuard& operator=(const FileGuard&) = delete;\n\n    std::FILE* get() const { return file_; }\n\nprivate:\n    std::FILE* file_;\n};\n\nint main() {\n    FileGuard out(\"out.txt\");\n    if (out.get() != nullptr) {\n        std::fputs(\"hello\", out.get());\n    }\n    std::cout << \"خلصنا\\n\";\n    return 0;\n}", "file": "raii.cpp"},
  {"p": "مهما خرجنا من الدالة (return أو استثناء)، الـdestructor بيتنادى والملف بيتقفل. مفيش `fclose` منسي."},
  {"h": "قاعدة الصفر"},
  {"p": "لو فئتك بتستخدم أعضاء بيديروا نفسهم (`std::string` و`std::vector` و`unique_ptr`)، متكتبش destructor ولا copy ولا move. المترجم بيعملهم صح. دي «قاعدة الصفر»."},
  {"h": "قاعدة الخمسة"},
  {"list": ["لو كتبت واحد من دول، فكّر في الخمسة كلهم.", "الـdestructor.", "copy constructor.", "copy assignment.", "move constructor.", "move assignment.", "مثال محتاجها: فئة بتملك مؤشر خام."]},
  {"code": "#include <iostream>\n#include <string>\n#include <vector>\n\nclass Course {\npublic:\n    void add(const std::string& lesson) { lessons_.push_back(lesson); }\n    std::size_t count() const { return lessons_.size(); }\n\nprivate:\n    std::vector<std::string> lessons_;\n};\n\nint main() {\n    Course course;\n    course.add(\"المتغيرات\");\n    course.add(\"الدوال\");\n\n    Course copy = course;\n    std::cout << copy.count() << \"\\n\";\n    return 0;\n}", "file": "zero.cpp"},
  {"p": "الفئة دي مش كتبنا فيها destructor ولا copy، والنسخ شغال صح، لأن `vector` بيدير ذاكرته. ده الهدف."},
  {"tip": "لو لقيت نفسك بتكتب `delete` في destructor، اسأل نفسك: ينفع أستبدل المؤشر الخام بـ`unique_ptr` وأشيل الكود كله؟"},
  {"warn": "النسخ السطحي (shallow copy) لمؤشر خام معناها مؤشرين على نفس الذاكرة → حذف مرتين → انهيار. لو لازم مؤشر خام، امنع النسخ أو اكتب نسخ عميق."}
 ],
 "quiz": [
  {"q": "إيه فكرة RAII؟", "o": ["حجز المورد في الـconstructor وتحريره في الـdestructor", "تحرير الذاكرة يدوياً", "منع الاستثناءات", "استخدام مؤشرات خام"], "a": 0, "why": "التنظيف مضمون مع عمر الكائن."},
  {"q": "إيه «قاعدة الصفر»؟", "o": ["لو الأعضاء بيديروا نفسهم متكتبش destructor/copy/move", "استخدم صفر مؤشرات", "ممنوع new", "كل فئة لازم destructor"], "a": 0, "why": "المترجم بيعمل النسخ والتحرير صح."},
  {"q": "ليه النسخ السطحي لمؤشر خام خطر؟", "o": ["مؤشرين بيحذفوا نفس الذاكرة", "بيبطأ البرنامج", "بيغيّر النوع", "مش خطر"], "a": 0, "why": "حذف مزدوج = سلوك غير معرّف."}
 ]
},
{
 "id": 29, "phase": "الأخطاء والملفات", "min": 14, "video": "",
 "title": "الاستثناءات: try وcatch وthrow",
 "blocks": [
  {"p": "الاستثناء طريقة لنقل الخطأ لأعلى بدون ما كل دالة ترجع كود خطأ. لما حاجة مستحيلة تحصل، بترمي استثناء، واللي فوق بيقرر يتعامل إزاي."},
  {"h": "الرمي والالتقاط"},
  {"code": "#include <iostream>\n#include <stdexcept>\n#include <string>\n\nint parse_score(const std::string& text) {\n    try {\n        return std::stoi(text);\n    } catch (const std::invalid_argument&) {\n        throw std::runtime_error(\"المدخل مش رقم\");\n    }\n}\n\nint main() {\n    try {\n        std::cout << parse_score(\"95\") << \"\\n\";\n        std::cout << parse_score(\"abc\") << \"\\n\";\n    } catch (const std::exception& e) {\n        std::cout << \"خطأ: \" << e.what() << \"\\n\";\n    }\n    return 0;\n}", "file": "throw.cpp"},
  {"p": "بنلتقط بالمرجع `const std::exception&` عشان نمسك أي نوع مشتق. `what()` بترجع وصف الخطأ."},
  {"h": "أنواع الاستثناءات القياسية"},
  {"list": ["`std::invalid_argument` مدخل غلط.", "`std::out_of_range` فهرس أو تحويل بره المدى.", "`std::runtime_error` خطأ وقت التشغيل.", "`std::logic_error` خطأ في منطق البرنامج.", "`std::bad_alloc` الذاكرة خلصت."]},
  {"h": "الاستثناء في فئة"},
  {"code": "#include <iostream>\n#include <stdexcept>\n\nclass Age {\npublic:\n    explicit Age(int value) : value_(value) {\n        if (value < 0 || value > 120) {\n            throw std::out_of_range(\"عمر غير منطقي\");\n        }\n    }\n\n    int value() const { return value_; }\n\nprivate:\n    int value_;\n};\n\nint main() {\n    try {\n        Age a(30);\n        std::cout << a.value() << \"\\n\";\n        Age b(-5);\n    } catch (const std::out_of_range& e) {\n        std::cout << \"مرفوض: \" << e.what() << \"\\n\";\n    }\n    return 0;\n}", "file": "classthrow.cpp"},
  {"p": "الفحص في الـconstructor بيمنع إنشاء كائن غير صالح من الأساس. ده أأمن من فحص بعد الإنشاء."},
  {"h": "noexcept والترتيب"},
  {"list": ["`noexcept` بتوعد إن الدالة مش هترمي؛ المترجم بيحسّن، ولو رمت هيتنادى `std::terminate`.", "`catch` بيتمشي بالترتيب من الأخص للأعم.", "`catch (...)` بتمسك أي حاجة، وحطها آخر واحدة.", "الـdestructor ميطلعش استثناء أبداً."]},
  {"tip": "مترميش استثناء لحالة متوقعة زي «المستخدم كتب حاجة غلط». للسيناريو المتوقع استخدم قيمة إرجاع واضحة، والاستثناء للحالات الاستثنائية."},
  {"warn": "الاستثناء مش بديل عن التحقق من المدخل في الواجهة. الاتنين مع بعض: تحقق واضح للمستخدم، واستثناء كخط دفاع أخير."}
 ],
 "quiz": [
  {"q": "إزاي نلتقط استثناء بشكل صحيح؟", "o": ["بالمرجع const std::exception&", "بالقيمة std::exception", "بمؤشر", "بـcatch فقط"], "a": 0, "why": "المرجع بيتجنب التقطيع (slicing)."},
  {"q": "إيه معنى noexcept؟", "o": ["الدالة مش هترمي استثناء", "الدالة سريعة", "الدالة const", "الدالة بترمي دايماً"], "a": 0, "why": "وعد للمترجم؛ لو اتحقق خطأ البرنامج بيتوقف."},
  {"q": "فين الأفضل نتحقق من صحة القيمة؟", "o": ["في الـconstructor قبل إنشاء كائن غير صالح", "بعد الإنشاء", "في main بس", "مش مهم"], "a": 0, "why": "كده الكائن الغلط ميتعملش أصلاً."}
 ]
},
{
 "id": 30, "phase": "الأخطاء والملفات", "min": 16, "video": "",
 "title": "مشروع صغير: مدير مهام بالقوالب والمكتبة",
 "blocks": [
  {"p": "هنجمع اللي اتعلمناه: فئة، `vector`، `unique_ptr`، لامبدا، خوارزمية، واستثناء، في برنامج واحد لإدارة مهام بسيط."},
  {"h": "التصميم"},
  {"list": ["`Task` فيها عنوان ومنجز ولا لأ.", "`TaskList` بتملك المهام وتضيف وتنجز وتطبع.", "الإنجاز بيتحقق من الفهرس ويرمي `std::out_of_range` لو غلط.", "الطباعة بتستخدم `count_if` لحساب المتبقي."]},
  {"h": "الكود"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <memory>\n#include <stdexcept>\n#include <string>\n#include <utility>\n#include <vector>\n\nclass Task {\npublic:\n    explicit Task(std::string title) : title_(std::move(title)) {}\n\n    const std::string& title() const { return title_; }\n    bool done() const { return done_; }\n    void finish() { done_ = true; }\n\nprivate:\n    std::string title_;\n    bool done_ = false;\n};\n\nclass TaskList {\npublic:\n    void add(const std::string& title) {\n        tasks_.push_back(std::make_unique<Task>(title));\n    }\n\n    void finish(std::size_t index) {\n        if (index >= tasks_.size()) {\n            throw std::out_of_range(\"رقم مهمة غير موجود\");\n        }\n        tasks_[index]->finish();\n    }\n\n    std::size_t remaining() const {\n        return std::count_if(tasks_.begin(), tasks_.end(),\n                             [](const std::unique_ptr<Task>& t) { return !t->done(); });\n    }\n\n    void print() const {\n        for (const auto& task : tasks_) {\n            std::cout << (task->done() ? \"[x] \" : \"[ ] \") << task->title() << \"\\n\";\n        }\n    }\n\nprivate:\n    std::vector<std::unique_ptr<Task>> tasks_;\n};\n\nint main() {\n    TaskList list;\n    list.add(\"مذاكرة الدوال\");\n    list.add(\"حل تمرين اللامبدا\");\n\n    try {\n        list.finish(0);\n        list.finish(9);\n    } catch (const std::out_of_range& e) {\n        std::cout << \"خطأ: \" << e.what() << \"\\n\";\n    }\n\n    list.print();\n    std::cout << \"متبقي \" << list.remaining() << \"\\n\";\n    return 0;\n}", "file": "tasks.cpp"},
  {"p": "`vector<unique_ptr<Task>>` بيدي ملكية واضحة وبدون تسريب. `count_if` بلامبدا بتعدّ المتبقي بدون حلقة مكتوبة."},
  {"h": "إزاي تختبره"},
  {"list": ["أضف مهمتين، أنهِ واحدة، شوف الطباعة والمتبقي.", "جرّب إنجاز رقم مش موجود وشوف رسالة الخطأ.", "أضف مهمة بعد الإنجاز وشوف العدّ بيكمل صح."]},
  {"h": "الخطوة اللي بعدها"},
  {"list": ["تخزين المهام في ملف وقراءتها عند التشغيل.", "ترتيب المهام حسب الحالة بـ`sort`.", "بحث بالعنوان بـ`find_if`."]},
  {"tip": "أي مشروع صغير زي ده بيبقى أقوى لما تفصل الفئة عن الـmain. تقدر تختبر المنطق من غير واجهة."},
  {"warn": "متخليش `TaskList` تطبع رسائل أخطاء بنفسها. ترمي استثناء واللي فوق يقرر. الطباعة سياسة، والمنطق مش سياسة."}
 ],
 "quiz": [
  {"q": "ليه استخدمنا vector<unique_ptr<Task>>؟", "o": ["ملكية واضحة بدون تسريب ذاكرة", "أسرع من vector<Task>", "لأن vector مش بتقبل كائنات", "لتقليل عدد الملفات"], "a": 0, "why": "unique_ptr بيدير التحرير تلقائياً."},
  {"q": "إيه اللي بيعمله count_if هنا؟", "o": ["بيعدّ المهام اللي لسه مش منجزة", "بيحذف المهام", "بيرتب المهام", "بيطبع المهام"], "a": 0, "why": "الشرط في اللامبدا !t->done()."},
  {"q": "ليه finish بترمي out_of_range؟", "o": ["لأن الفهرس غير صالح والمنطق لازم يوقف", "لأنها بطيئة", "لأن vector مش بيفحص", "لأنها const"], "a": 0, "why": "خطأ مبرمج لازم يظهر مش يتخفي."}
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
  'عندك vector<int>؛ استخدم sort بلامبدا لترتيب تنازلي، وfind_if بلامبدا لأول رقم أقل من ١٠، واطبع الناتج مع فحص end().',
  '''#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> v{4, 15, 2, 30};

    std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });

    auto it = std::find_if(v.begin(), v.end(), [](int x) { return x < 10; });
    if (it != v.end()) {
        std::cout << *it << "\\n";
    }

    std::cout << v.front() << "\\n";
    return 0;
}''',
  [{'t': 'ترتيب بلامبدا تنازلي', 'js': "return /std::sort\\(v\\.begin\\(\\), v\\.end\\(\\), \\[\\]\\(int a, int b\\) \\{ return a > b; \\}\\)/.test(code);"},
   {'t': 'find_if بلامبدا', 'js': "return /std::find_if\\(v\\.begin\\(\\), v\\.end\\(\\), \\[\\]\\(int x\\) \\{ return x < 10; \\}\\)/.test(code);"},
   {'t': 'فيه فحص it != v.end()', 'js': "return /it != v\\.end\\(\\)/.test(code);"}]),
 27: _ex(
  'اعمل فئة Course واملكها بـunique_ptr، انقل الملكية لـunique_ptr تاني بـstd::move، وتأكد إن الأول بقى فاضي، وبعدها استخدم shared_ptr واطبع use_count.',
  '''#include <iostream>
#include <memory>
#include <string>
#include <utility>

class Course {
public:
    explicit Course(std::string title) : title_(std::move(title)) {}
    const std::string& title() const { return title_; }

private:
    std::string title_;
};

int main() {
    std::unique_ptr<Course> first = std::make_unique<Course>("C++");
    std::unique_ptr<Course> second = std::move(first);

    std::cout << (first ? "فيه" : "فاضي") << "\\n";
    std::cout << second->title() << "\\n";

    std::shared_ptr<Course> a = std::make_shared<Course>("CSS");
    std::shared_ptr<Course> b = a;
    std::cout << a.use_count() << "\\n";
    return 0;
}''',
  [{'t': 'فيه unique_ptr بـmake_unique', 'js': "return /std::unique_ptr<Course> first = std::make_unique<Course>/.test(code);"},
   {'t': 'نقل الملكية بـstd::move', 'js': "return /std::move\\(first\\)/.test(code);"},
   {'t': 'فيه shared_ptr وuse_count', 'js': "return /std::shared_ptr<Course>/.test(code)&&/use_count\\(\\)/.test(code);"}]),
 28: _ex(
  'اعمل فئة Buffer بتملك مصفوفة بـunique_ptr<int[]> وحجمها، امنع النسخ، واكتب طريقة at بترمي out_of_range لو الفهرس غلط، واستخدمها في main.',
  '''#include <iostream>
#include <memory>
#include <stdexcept>

class Buffer {
public:
    explicit Buffer(std::size_t size) : size_(size), data_(std::make_unique<int[]>(size)) {}

    Buffer(const Buffer&) = delete;
    Buffer& operator=(const Buffer&) = delete;

    int& at(std::size_t index) {
        if (index >= size_) {
            throw std::out_of_range("فهرس بره المدى");
        }
        return data_[index];
    }

    std::size_t size() const { return size_; }

private:
    std::size_t size_;
    std::unique_ptr<int[]> data_;
};

int main() {
    Buffer buffer(3);
    buffer.at(0) = 7;
    std::cout << buffer.at(0) << " " << buffer.size() << "\\n";

    try {
        buffer.at(5);
    } catch (const std::out_of_range& e) {
        std::cout << e.what() << "\\n";
    }
    return 0;
}''',
  [{'t': 'ملكية بـunique_ptr<int[]>', 'js': "return /std::unique_ptr<int\\[\\]> data_/.test(code);"},
   {'t': 'النسخ ممنوع', 'js': "return /Buffer\\(const Buffer&\\) = delete/.test(code);"},
   {'t': 'at بترمي out_of_range', 'js': "return /throw std::out_of_range/.test(code)&&/int& at\\(std::size_t index\\)/.test(code);"}]),
 29: _ex(
  'اكتب دالة divide بترمي std::invalid_argument لو المقام صفر، واستدعها في try/catch، واطبع الناتج الصحيح ورسالة الخطأ للحالة الغلط.',
  '''#include <iostream>
#include <stdexcept>

double divide(double a, double b) {
    if (b == 0) {
        throw std::invalid_argument("القسمة على صفر ممنوعة");
    }
    return a / b;
}

int main() {
    try {
        std::cout << divide(10, 4) << "\\n";
        std::cout << divide(1, 0) << "\\n";
    } catch (const std::exception& e) {
        std::cout << "خطأ: " << e.what() << "\\n";
    }
    return 0;
}''',
  [{'t': 'دالة divide', 'js': "return /double divide\\(double a, double b\\)/.test(code);"},
   {'t': 'ترمي invalid_argument عند الصفر', 'js': "return /if \\(b == 0\\)/.test(code)&&/throw std::invalid_argument/.test(code);"},
   {'t': 'التقاط بالمرجع مع what()', 'js': "return /catch \\(const std::exception& e\\)/.test(code)&&/e\\.what\\(\\)/.test(code);"}]),
 30: _ex(
  'اعمل فئة GradeBook فيها vector<double>، ودالة add، ودالة average بترمي std::runtime_error لو مفيش درجات، واستخدمها في main مع try/catch.',
  '''#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

class GradeBook {
public:
    void add(double grade) { grades_.push_back(grade); }

    double average() const {
        if (grades_.empty()) {
            throw std::runtime_error("مفيش درجات");
        }
        return std::accumulate(grades_.begin(), grades_.end(), 0.0) / static_cast<double>(grades_.size());
    }

    std::size_t count() const { return grades_.size(); }

private:
    std::vector<double> grades_;
};

int main() {
    GradeBook book;
    book.add(80);
    book.add(90);

    try {
        std::cout << book.average() << "\\n";
        GradeBook empty;
        std::cout << empty.average() << "\\n";
    } catch (const std::runtime_error& e) {
        std::cout << e.what() << "\\n";
    }
    return 0;
}''',
  [{'t': 'فئة GradeBook بـvector<double>', 'js': "return /class GradeBook/.test(code)&&/std::vector<double> grades_/.test(code);"},
   {'t': 'average بترمي runtime_error لو فاضية', 'js': "return /if \\(grades_\\.empty\\(\\)\\)/.test(code)&&/throw std::runtime_error/.test(code);"},
   {'t': 'المتوسط بـaccumulate', 'js': "return /std::accumulate\\(grades_\\.begin\\(\\), grades_\\.end\\(\\), 0\\.0\\)/.test(code);"}]),
}
