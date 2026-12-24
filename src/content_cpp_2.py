# -*- coding: utf-8 -*-
# كورس C++ — الدروس 11 إلى 20

LESSONS = [
{
 "id": 11, "phase": "الفئات", "min": 13, "video": "",
 "title": "class: بيانات وسلوك في نوع واحد",
 "blocks": [
  {"p": "الفئة بتجمع البيانات والعمليات اللي عليها. الفرق عن struct في C هو إن الفئة بتحمي بياناتها وبتحدد الواجهة المسموح بها."},
  {"h": "أول فئة"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Lesson {\npublic:\n    std::string title;\n    int minutes;\n\n    void print() const {\n        std::cout << title << \" (\" << minutes << \" دقيقة)\\n\";\n    }\n};\n\nint main() {\n    Lesson lesson{\"الدوال\", 14};\n    lesson.print();\n    return 0;\n}", "file": "class.cpp"},
  {"p": "`const` بعد اسم الطريقة معناها إنها مش بتعدّل الكائن. أي طريقة بتقرا بس لازم تكون `const`، وإلا مش هتشتغل على كائن ثابت."},
  {"h": "التغليف"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Lesson {\nprivate:\n    int minutes_ = 0;\n\npublic:\n    void set_minutes(int minutes) {\n        if (minutes < 0) {\n            return;\n        }\n        minutes_ = minutes;\n    }\n\n    int minutes() const { return minutes_; }\n};\n\nint main() {\n    Lesson lesson;\n    lesson.set_minutes(14);\n    std::cout << lesson.minutes() << \"\\n\";\n    return 0;\n}", "file": "encapsulation.cpp"},
  {"p": "الحقول `private` مش بتتشاف من برّه. أي تعديل بيمر من دالة بتتحقق من القيمة، وده بيمنع حالة غير صالحة في الكائن."},
  {"h": "الاصطلاحات"},
  {"list": ["اسم الفئة بحرف كبير: `Lesson`.", "الحقول الخاصة بينتهي اسمها بـ`_` أو بتبدأ بـ`m_`.", "الدوال اللي بتقرا بس تكون `const`.", "الواجهة العامة في الأول، والتفاصيل بعدها."]},
  {"h": "فئة مقابل struct"},
  {"code": "#include <iostream>\n\nstruct Point {\n    int x = 0;\n    int y = 0;\n};\n\nint main() {\n    Point p{3, 4};\n    std::cout << p.x << \",\" << p.y << \"\\n\";\n    return 0;\n}", "file": "struct.cpp"},
  {"p": "في C++ الفرق الوحيد إن `struct` أعضاؤها عامة افتراضياً، و`class` خاصة افتراضياً. استخدم `struct` لبيانات بسيطة بلا قواعد، و`class` لما فيه قواعد وسلوك."},
  {"tip": "ابدأ الحقول `private` دايماً. لو احتجت تفتحها، ده قرار واعي مش افتراضي."},
  {"warn": "متعرّفش دالة كاملة في ملف رأس من غير `inline`. لو الرأس اتحمّل في أكتر من ملف، الربط هيرمي تعريف مكرر."}
 ],
 "quiz": [
  {"q": "إيه فايدة private؟", "o": ["بتمنع التعديل المباشر من برّه الفئة", "بتسرّع الكود", "بتقلل الذاكرة", "بتخفي الفئة"], "a": 0, "why": "التغليف بيحمي الحالة."},
  {"q": "إيه معنى const بعد اسم الطريقة؟", "o": ["الطريقة مش بتعدّل الكائن", "بترجع ثابت", "بتاخد const", "ثابتة وقت الترجمة"], "a": 0, "why": "بتسمح بالنداء على كائنات ثابتة."},
  {"q": "إيه الفرق بين struct وclass في C++؟", "o": ["الوصول الافتراضي بس", "الوراثة", "الحجم", "لا شيء"], "a": 0, "why": "struct عام وclass خاص افتراضياً."}
 ]
},
{
 "id": 12, "phase": "الفئات", "min": 14, "video": "",
 "title": "الـconstructor والـdestructor",
 "blocks": [
  {"p": "الـconstructor بيشتغل عند الإنشاء وبيضمن إن الكائن يبدأ صالح. الـdestructor بيشتغل عند النهاية وبيحرر الموارد."},
  {"h": "constructor"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Lesson {\npublic:\n    Lesson(std::string title, int minutes)\n        : title_(std::move(title)), minutes_(minutes) {}\n\n    void print() const {\n        std::cout << title_ << \" (\" << minutes_ << \")\\n\";\n    }\n\nprivate:\n    std::string title_;\n    int minutes_;\n};\n\nint main() {\n    Lesson lesson(\"الدوال\", 14);\n    lesson.print();\n    return 0;\n}", "file": "ctor.cpp"},
  {"p": "قايمة التهيئة `: title_(...)` بتبني الحقول مباشرة، وده أسرع من التعيين في الجسم. وكمان ضرورية للحقول `const` والمراجع."},
  {"h": "destructor"},
  {"code": "#include <iostream>\n\nclass Timer {\npublic:\n    Timer() { std::cout << \"بدأ\\n\"; }\n    ~Timer() { std::cout << \"خلص\\n\"; }\n};\n\nint main() {\n    Timer timer;\n    std::cout << \"شغل\\n\";\n    return 0;\n}", "file": "dtor.cpp"},
  {"p": "الـdestructor بيتنادى تلقائياً عند خروج الكائن من النطاق. ده أساس تحرير الموارد في C++، ومش محتاج تنادي `free` بنفسك."},
  {"h": "منع النسخ"},
  {"code": "#include <iostream>\n\nclass Unique {\npublic:\n    Unique() = default;\n    Unique(const Unique&) = delete;\n    Unique& operator=(const Unique&) = delete;\n};\n\nint main() {\n    Unique a;\n    // Unique b = a;  ← خطأ: النسخ ممنوع\n    std::cout << \"تمام\\n\";\n    return 0;\n}", "file": "no_copy.cpp"},
  {"h": "أعضاء ثابتة"},
  {"code": "#include <iostream>\n\nclass Counter {\npublic:\n    static int created;\n    Counter() { created++; }\n};\n\nint Counter::created = 0;\n\nint main() {\n    Counter a;\n    Counter b;\n    std::cout << Counter::created << \"\\n\";\n    return 0;\n}", "file": "static_member.cpp"},
  {"tip": "خلي الـconstructor بيضمن كائن صالح دايماً، والـdestructor بسيط ومش بيرمي استثناءات. ده النمط اللي بيشتغل في كل المشاريع."},
  {"warn": "لو حجزت ذاكرة بـnew في الـconstructor، لازم تحررها في الـdestructor. من غير كده، كل كائن بيتعمل بيسرّب ذاكرة."}
 ],
 "quiz": [
  {"q": "إمتى بيتنادى الـdestructor؟", "o": ["عند خروج الكائن من النطاق", "عند الإنشاء", "عند النسخ", "يدوياً بس"], "a": 0, "why": "التنظيف تلقائي عند النهاية."},
  {"q": "إيه فايدة قايمة التهيئة؟", "o": ["بتبني الحقول مباشرة وأسرع", "بتنسخ الكائن", "بتحرر الذاكرة", "بتمنع الإنشاء"], "a": 0, "why": "البناء المباشر بيوفر التعيين."},
  {"q": "إيه معنى = delete على النسخ؟", "o": ["بتمنع نسخ الكائن", "بتحذف الكائن", "بتسرّع النسخ", "بتسمح بالنسخ"], "a": 0, "why": "المترجم بيرفض أي نسخ."}
 ]
},
{
 "id": 13, "phase": "الفئات", "min": 13, "video": "",
 "title": "this وconst والطرق الثابتة",
 "blocks": [
  {"p": "`this` مؤشر على الكائن الحالي. بيستخدم لما تحتاج ترجع الكائن نفسه أو تفصل بين اسم الحقل واسم المعامل."},
  {"h": "this"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Lesson {\npublic:\n    void set_title(const std::string& title) {\n        this->title_ = title;\n    }\n\n    const std::string& title() const {\n        return title_;\n    }\n\nprivate:\n    std::string title_;\n};\n\nint main() {\n    Lesson lesson;\n    lesson.set_title(\"الدوال\");\n    std::cout << lesson.title() << \"\\n\";\n    return 0;\n}", "file": "this.cpp"},
  {"h": "إرجاع الكائن نفسه"},
  {"code": "#include <iostream>\n\nclass Builder {\npublic:\n    Builder& add(int value) {\n        total_ += value;\n        return *this;\n    }\n\n    int total() const { return total_; }\n\nprivate:\n    int total_ = 0;\n};\n\nint main() {\n    Builder b;\n    int result = b.add(1).add(2).add(3).total();\n    std::cout << result << \"\\n\";\n    return 0;\n}", "file": "chain.cpp"},
  {"p": "إرجاع `*this` كمرجع بيسمح بسلسلة نداءات: `b.add(1).add(2)`. النمط ده شائع في بناء الكائنات والإعدادات."},
  {"h": "طرق ثابتة"},
  {"code": "#include <iostream>\n\nclass Math {\npublic:\n    static int square(int x) {\n        return x * x;\n    }\n};\n\nint main() {\n    std::cout << Math::square(4) << \"\\n\";\n    return 0;\n}", "file": "static_method.cpp"},
  {"p": "الطريقة الثابتة مش ليها `this`، فمش بتقدر توصل لحقول الكائن. بتتنادى من اسم الفئة، ومفيدة للدوال المساعدة المرتبطة بالفئة."},
  {"h": "const correctness"},
  {"code": "#include <iostream>\n\nclass Box {\npublic:\n    int value() const { return value_; }\n    void set(int v) { value_ = v; }\n\nprivate:\n    int value_ = 0;\n};\n\nint main() {\n    const Box box{};\n    std::cout << box.value() << \"\\n\";\n    // box.set(5);  ← خطأ: كائن ثابت\n    return 0;\n}", "file": "const_correct.cpp"},
  {"tip": "حط `const` على كل طريقة بتقرا بس. من غيرها، الكائنات الثابتة والمراجع `const&` مش هتشتغل مع فئتك."},
  {"warn": "الطريقة `const` مش بتقدر تعدّل الحقول العادية، إلا لو الحقل `mutable`. استخدم `mutable` بحذر شديد، لأنه بيكسر التوقّع."}
 ],
 "quiz": [
  {"q": "إيه اللي بيشاور عليه this جوه طريقة؟", "o": ["مؤشر على الكائن الحالي", "اسم الفئة", "متغير عام", "نوع"], "a": 0, "why": "بيشاور على الكائن اللي الطريقة شغالة عليه."},
  {"q": "إيه فايدة إرجاع *this؟", "o": ["سلسلة نداءات على نفس الكائن", "نسخ الكائن", "حذف الكائن", "تحويل النوع"], "a": 0, "why": "بترجع مرجع للكائن نفسه."},
  {"q": "الطريقة الثابتة تقدر توصل للحقول؟", "o": ["لأ، مفيش this", "أيوه دايماً", "لو الحقل عام", "لو الحقل ثابت"], "a": 0, "why": "الثابتة مش مربوطة بكائن."}
 ]
},
{
 "id": 14, "phase": "الفئات", "min": 14, "video": "",
 "title": "النسخ والنقل",
 "blocks": [
  {"p": "C++ بتنسخ الكائنات افتراضياً عضو بعضو. لما الكائن بيملك مورد (ذاكرة مثلاً)، النسخ الافتراضي بيسبب مشكلة: مورد واحد وملكين."},
  {"h": "المشكلة"},
  {"code": "#include <iostream>\n\nclass Buffer {\npublic:\n    explicit Buffer(int size) : data_(new int[size]), size_(size) {}\n    ~Buffer() { delete[] data_; }\n\nprivate:\n    int* data_;\n    int size_;\n};\n\nint main() {\n    Buffer a(10);\n    // Buffer b = a;  ← نسخ سطحي: تحرير مزدوج\n    return 0;\n}", "file": "shallow.cpp"},
  {"p": "النسخ الافتراضي بينسخ المؤشر، فالكائنين بيشاوروا على نفس الذاكرة، والـdestructor بيتنادى مرتين على نفس البلوك."},
  {"h": "النسخ العميق"},
  {"code": "#include <cstring>\n#include <utility>\n\nclass Buffer {\npublic:\n    explicit Buffer(int size) : data_(new int[size]), size_(size) {}\n\n    Buffer(const Buffer& other)\n        : data_(new int[other.size_]), size_(other.size_) {\n        std::memcpy(data_, other.data_, size_ * sizeof(int));\n    }\n\n    Buffer& operator=(const Buffer& other) {\n        if (this != &other) {\n            Buffer copy(other);\n            std::swap(data_, copy.data_);\n            std::swap(size_, copy.size_);\n        }\n        return *this;\n    }\n\n    ~Buffer() { delete[] data_; }\n\nprivate:\n    int* data_;\n    int size_;\n};", "file": "deep.cpp"},
  {"h": "النقل"},
  {"code": "#include <utility>\n#include <vector>\n\nclass Holder {\npublic:\n    explicit Holder(std::vector<int> data) : data_(std::move(data)) {}\n\nprivate:\n    std::vector<int> data_;\n};", "file": "move.cpp"},
  {"p": "`std::move` بتحوّل الكائن لمؤقت قابل للنقل، فبيتنقل بدل ما يتنسخ. ده بيوفر نسخ كبير لما بتمرر كائنات بتخلص."},
  {"h": "قاعدة الصفر"},
  {"p": "أفضل حل: متديرش موارد بنفسك. استخدم `std::vector` و`std::string` و`std::unique_ptr`، واترك النسخ والنقل للمترجم."},
  {"tip": "لو محتاج تكتب destructor، غالباً محتاج كمان constructor نسخ وmove assignment (قاعدة الخمسة). أو الأسلم: استخدم حاويات المكتبة القياسية."},
  {"warn": "النسخ السطحي لكائن بيملك مؤشر بيعمل تحرير مزدوج وانهيار. لو لاحظت انهيار عند نهاية البرنامج، أول شك يكون نسخ سطحي."}
 ],
 "quiz": [
  {"q": "إيه مشكلة النسخ السطحي؟", "o": ["مورد واحد بملكين فتحرير مزدوج", "بطء", "ذاكرة زيادة", "خطأ في الترجمة"], "a": 0, "why": "المؤشر بيتنسخ والمحتوى مش بيتنسخ."},
  {"q": "إيه فايدة std::move؟", "o": ["بينقل المحتوى بدل نسخه", "بيحذف الكائن", "بيوقف النقل", "بيحول النوع"], "a": 0, "why": "بيتجنب نسخ كبير."},
  {"q": "إيه قاعدة الصفر؟", "o": ["لا تدير الموارد بنفسك واستخدم الحاويات", "اكتب خمس دوال دايماً", "استخدم مؤشرات", "امنع النسخ"], "a": 0, "why": "المكتبة القياسية بتدير الموارد بأمان."}
 ]
},
{
 "id": 15, "phase": "الفئات", "min": 13, "video": "",
 "title": "التجميع: كائن جوه كائن",
 "blocks": [
  {"p": "بدل ما الفئة تورث كل حاجة، بتضم كائنات تانية كحقول. التجميع أوضح من الوراثة لما تكون العلاقة «فيه» مش «نوع من»."},
  {"h": "المثال"},
  {"code": "#include <iostream>\n#include <string>\n#include <vector>\n\nclass Lesson {\npublic:\n    Lesson(std::string title, int minutes) : title_(std::move(title)), minutes_(minutes) {}\n    int minutes() const { return minutes_; }\n    const std::string& title() const { return title_; }\n\nprivate:\n    std::string title_;\n    int minutes_;\n};\n\nclass Course {\npublic:\n    void add(Lesson lesson) {\n        lessons_.push_back(std::move(lesson));\n    }\n\n    int total_minutes() const {\n        int total = 0;\n        for (const auto& lesson : lessons_) {\n            total += lesson.minutes();\n        }\n        return total;\n    }\n\nprivate:\n    std::vector<Lesson> lessons_;\n};", "file": "composition.cpp"},
  {"p": "`Course` فيه `Lesson`، وده تجميع. الكورس بيستخدم الدروس من غير ما يبقى نوع منها، وده بيفصل المسؤوليات."},
  {"h": "الاستخدام"},
  {"code": "#include <iostream>\n\nint main() {\n    Course course;\n    course.add(Lesson(\"الدوال\", 14));\n    course.add(Lesson(\"الشروط\", 9));\n\n    std::cout << course.total_minutes() << \"\\n\";\n    return 0;\n}", "file": "use.cpp", "frag": True},
  {"h": "إمتى تجميع وإمتى وراثة"},
  {"list": ["«فيه»: تجميع (كورس فيه دروس).", "«نوع من»: وراثة (درس فيديو نوع من درس).", "لو مش متأكد، ابدأ بالتجميع.", "الوراثة بتعمل ارتباط قوي بين الفئتين."]},
  {"h": "الحقول كائنات"},
  {"p": "الحقول اللي نوعها فئة بتتبني بالـconstructor بتاعها. لو محتاج تمررلها قيم، لازم تعملها في قايمة التهيئة، مش في جسم الـconstructor."},
  {"tip": "خلي كل فئة صغيرة ومسؤولة عن حاجة واحدة، واجمعهم. التجميع بيخلي التعديل أسهل من شجرة وراثة."},
  {"warn": "لو الكائن الداخلي بيشاور على كائن خارجي بمؤشر أو مرجع، لازم تضمن إن الخارجي عايش أطول منه. وإلا هتبقى مرجع لذاكرة ميتة."}
 ],
 "quiz": [
  {"q": "إيه التجميع؟", "o": ["كائن كحقل جوه كائن تاني", "وراثة", "قوالب", "مؤشرات"], "a": 0, "why": "علاقة «فيه»."},
  {"q": "إمتى نختار التجميع؟", "o": ["لما العلاقة فيه مش نوع من", "دايماً", "لما نحتاج تعدد أشكال", "لما الفئة كبيرة"], "a": 0, "why": "التجميع بيربط بدون وراثة."},
  {"q": "فين بتبني الحقول اللي نوعها فئة؟", "o": ["في قايمة التهيئة", "في جسم الـconstructor", "بعد الإنشاء", "في الـdestructor"], "a": 0, "why": "البناء بيحصل قبل الجسم."}
 ]
},
{
 "id": 16, "phase": "الوراثة", "min": 14, "video": "",
 "title": "الوراثة: توسيع فئة موجودة",
 "blocks": [
  {"p": "الوراثة بتخلي فئة تاخد واجهة فئة تانية وتضيف أو تعدّل. استخدمها لما تكون العلاقة «نوع من» حقيقية."},
  {"h": "الشكل"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Lesson {\npublic:\n    Lesson(std::string title, int minutes) : title_(std::move(title)), minutes_(minutes) {}\n    virtual ~Lesson() = default;\n\n    virtual void print() const {\n        std::cout << title_ << \" (\" << minutes_ << \")\\n\";\n    }\n\nprotected:\n    std::string title_;\n    int minutes_;\n};\n\nclass VideoLesson : public Lesson {\npublic:\n    VideoLesson(std::string title, int minutes, std::string url)\n        : Lesson(std::move(title), minutes), url_(std::move(url)) {}\n\n    void print() const override {\n        Lesson::print();\n        std::cout << \"فيديو: \" << url_ << \"\\n\";\n    }\n\nprivate:\n    std::string url_;\n};", "file": "inherit.cpp"},
  {"p": "`protected` بتسمح للفئات الوارثة بالوصول للحقل، وتمنعه عن برّه. و`override` بتأكد إنك بتعيد تعريف دالة موجودة، والمترجم بينبّه لو مش موجودة."},
  {"h": "الاستخدام"},
  {"code": "#include <iostream>\n\nint main() {\n    VideoLesson video(\"الشروط\", 9, \"https://example.com/v/1\");\n    video.print();\n    return 0;\n}", "file": "use.cpp", "frag": True},
  {"h": "الأخطاء الشائعة"},
  {"list": ["نسيان `virtual` على الـdestructor في الفئة الأب.", "وراثة لمجرد إعادة استخدام كود.", "تعريف دالة بنفس الاسم بدون `override` فمش بتحصل إعادة تعريف.", "استخدام `protected` كأنه عام."]},
  {"h": "الوراثة العامة مقابل الخاصة"},
  {"p": "`public` هي الشائعة: العلاقة «نوع من» بتظهر للخارج. `private` و`protected` نادرة، وممكن تعني إن التجميع كان أنسب."},
  {"tip": "حط `virtual ~Lesson() = default;` في أي فئة هتتورث. من غيرها، حذف كائن مشتق من مؤشر للأب بيسرّب موارد الابن."},
  {"warn": "الوراثة المتعددة والتداخل العميق بيصعّبوا التتبع. لو شجرة الوراثة بقت أعمق من مستويين، فكر في التجميع."}
 ],
 "quiz": [
  {"q": "إيه فايدة virtual destructor؟", "o": ["بيضمن تحرير موارد الفئة المشتقة", "بيسرّع الحذف", "بيمنع الوراثة", "بيخفي الفئة"], "a": 0, "why": "الحذف عبر مؤشر الأب بينادي destructor الابن."},
  {"q": "إيه وظيفة override؟", "o": ["بتأكد إعادة تعريف دالة افتراضية", "بتنشئ دالة جديدة", "بتسرّع النداء", "بتمنع الوراثة"], "a": 0, "why": "المترجم بيتحقق من التوقيع."},
  {"q": "إيه الفرق بين protected وprivate؟", "o": ["protected متاح للفئات الوارثة", "مفيش فرق", "protected للخارج", "private للوارثة"], "a": 0, "why": "protected بيسمح للوارث."}
 ]
},
{
 "id": 17, "phase": "الوراثة", "min": 14, "video": "",
 "title": "تعدد الأشكال وvirtual",
 "blocks": [
  {"p": "تعدد الأشكال معناه: نفس النداء بيعمل السلوك المناسب حسب النوع الفعلي للكائن. ده اللي بيخلي الوراثة مفيدة فعلاً."},
  {"h": "المشكلة"},
  {"code": "#include <iostream>\n\nclass Shape {\npublic:\n    int area() const { return 0; }   // بدون virtual\n};\n\nclass Square : public Shape {\npublic:\n    int area() const { return 4; }\n};\n\nint main() {\n    Square square;\n    Shape& ref = square;\n    std::cout << ref.area() << \"\\n\";   // 0 وليس 4\n    return 0;\n}", "file": "no_virtual.cpp"},
  {"p": "من غير `virtual`، النداء بيتحدد من نوع المرجع وقت الترجمة. المرجع من نوع `Shape` فبينادي نسخة `Shape`."},
  {"h": "الحل"},
  {"code": "#include <iostream>\n#include <memory>\n#include <vector>\n\nclass Shape {\npublic:\n    virtual ~Shape() = default;\n    virtual int area() const = 0;   // دالة مجردة\n};\n\nclass Square : public Shape {\npublic:\n    explicit Square(int side) : side_(side) {}\n    int area() const override { return side_ * side_; }\n\nprivate:\n    int side_;\n};\n\nclass Rect : public Shape {\npublic:\n    Rect(int w, int h) : w_(w), h_(h) {}\n    int area() const override { return w_ * h_; }\n\nprivate:\n    int w_, h_;\n};", "file": "polymorphism.cpp"},
  {"h": "الاستخدام"},
  {"code": "#include <iostream>\n#include <memory>\n#include <vector>\n\nint main() {\n    std::vector<std::unique_ptr<Shape>> shapes;\n    shapes.push_back(std::make_unique<Square>(3));\n    shapes.push_back(std::make_unique<Rect>(2, 5));\n\n    int total = 0;\n    for (const auto& shape : shapes) {\n        total += shape->area();\n    }\n\n    std::cout << total << \"\\n\";\n    return 0;\n}", "file": "use.cpp", "frag": True},
  {"p": "المتجه بيحتوي مؤشرات على `Shape`، وكل عنصر بينفذ `area` بتاعته. القايمة تقدر تحتوي أي نوع مشتق، والكود اللي بيجمع مساحات مش محتاج يعرف الأنواع."},
  {"h": "الدالة المجردة"},
  {"p": "`= 0` معناها الدالة مجردة: الفئة مش بتتقدر تتعمل ككائن، ولازم كل وارث ينفذها. الفئة اللي فيها دالة مجردة اسمها فئة مجردة."},
  {"tip": "استخدم `std::unique_ptr<Base>` عشان تدير الكائنات المشتقة بأمان. `new` و`delete` اليدويين مش محتاجين."},
  {"warn": "تعدد الأشكال بيشتغل عبر المراجع والمؤشرات. لو مررت الكائن بالقيمة، بتفقد نوعه الفعلي (object slicing)."}
 ],
 "quiz": [
  {"q": "إيه فايدة virtual؟", "o": ["النداء بيتحدد من النوع الفعلي", "أسرع", "بيمنع الوراثة", "بينسخ الكائن"], "a": 0, "why": "القرار بيتأجل لوقت التشغيل."},
  {"q": "إيه معنى = 0 في دالة؟", "o": ["دالة مجردة لازم تتنفذ في الوارث", "دالة ثابتة", "دالة محذوفة", "دالة خاصة"], "a": 0, "why": "الفئة بتبقى مجردة."},
  {"q": "إيه اللي بيحصل لو مررت الكائن بالقيمة؟", "o": ["بيقتطع للفئة الأب", "بيشتغل عادي", "بيتمسح", "بيتحول لمؤشر"], "a": 0, "why": "Object slicing بيفقد جزء الابن."}
 ]
},
{
 "id": 18, "phase": "الوراثة", "min": 13, "video": "",
 "title": "الفئات المجردة والواجهات",
 "blocks": [
  {"p": "الفئة المجردة بتحدد عقد: إيه العمليات اللي أي تنفيذ لازم يوفرها. الكود بيشتغل على العقد مش على التنفيذ المحدد."},
  {"h": "الواجهة"},
  {"code": "#include <iostream>\n#include <string>\n\nclass Storage {\npublic:\n    virtual ~Storage() = default;\n    virtual void save(const std::string& key, const std::string& value) = 0;\n    virtual std::string load(const std::string& key) const = 0;\n};\n\nclass MemoryStorage : public Storage {\npublic:\n    void save(const std::string& key, const std::string& value) override {\n        data_[key] = value;\n    }\n\n    std::string load(const std::string& key) const override {\n        auto it = data_.find(key);\n        return it == data_.end() ? std::string{} : it->second;\n    }\n\nprivate:\n    std::map<std::string, std::string> data_;\n};", "file": "interface.cpp"},
  {"h": "الاستخدام"},
  {"code": "#include <iostream>\n\nvoid demo(Storage& storage) {\n    storage.save(\"course\", \"C++\");\n    std::cout << storage.load(\"course\") << \"\\n\";\n}", "file": "demo.cpp"},
  {"p": "الدالة `demo` مش عارفة التنفيذ هو ذاكرة أو ملف. ده معنى البرمجة على الواجهة: تقدر تبدّل التنفيذ من غير ما تلمس الكود اللي بيستخدمه."},
  {"h": "إمتى نستخدمها"},
  {"list": ["لما فيه أكتر من تنفيذ لنفس العمليات.", "لما تحتاج تبديل التنفيذ في الاختبار (نسخة وهمية).", "لما تحدد عقد بين أجزاء النظام.", "مش لكل فئة، لأن الواجهات الزيادة بتعقد الكود."]},
  {"h": "الاختبار بنسخة وهمية"},
  {"code": "#include <iostream>\n\nclass FakeStorage : public Storage {\npublic:\n    void save(const std::string&, const std::string&) override { saves_++; }\n    std::string load(const std::string&) const override { return \"قيمة\"; }\n    int saves_ = 0;\n};", "file": "fake.cpp"},
  {"tip": "خلي الواجهة صغيرة: العمليات اللي محتاجها المستخدم فعلاً. الواجهة الكبيرة بتجبر كل تنفيذ ينفذ عمليات مش مستخدمة."},
  {"warn": "الفئة المجردة اللي فيها virtual destructor ضرورية. من غيرها، حذف كائن عبر مؤشر الواجهة سلوك غير معرّف."}
 ],
 "quiz": [
  {"q": "إيه فايدة الفئة المجردة؟", "o": ["بتحدد عقد للتنفيذات", "بتسرّع الكود", "بتقلل الذاكرة", "بتمنع الوراثة"], "a": 0, "why": "بتفرض تنفيذ عمليات محددة."},
  {"q": "ليه نستخدم نسخة وهمية في الاختبار؟", "o": ["لعزل الكود عن التخزين الحقيقي", "لتسريع الترجمة", "لتقليل الملفات", "لأنها أسهل"], "a": 0, "why": "الاختبار بيتحكم في المدخلات."},
  {"q": "إيه صفة الواجهة الجيدة؟", "o": ["صغيرة على قد الحاجة", "كبيرة وشاملة", "بلا دوال", "في ملف واحد"], "a": 0, "why": "الواجهة الصغيرة أسهل في التنفيذ والاستخدام."}
 ]
},
{
 "id": 19, "phase": "الوراثة", "min": 13, "video": "",
 "title": "الفئات والأنواع: تحويلات آمنة",
 "blocks": [
  {"p": "التحويل بين الأنواع في C++ له قواعد. معرفة التحويل الصح بتمنع أخطاء صامتة، خصوصاً مع الوراثة."},
  {"h": "التحويل الضمني"},
  {"code": "#include <iostream>\n\nint main() {\n    int count = 3;\n    double ratio = count;      // آمن: توسيع\n    int back = static_cast<int>(ratio);   // صريح: تقليص\n\n    std::cout << ratio << \" \" << back << \"\\n\";\n    return 0;\n}", "file": "casts.cpp"},
  {"h": "التحويل في الوراثة"},
  {"code": "#include <iostream>\n#include <memory>\n\nclass Base {\npublic:\n    virtual ~Base() = default;\n    virtual void hello() const { std::cout << \"Base\\n\"; }\n};\n\nclass Derived : public Base {\npublic:\n    void hello() const override { std::cout << \"Derived\\n\"; }\n};\n\nint main() {\n    std::unique_ptr<Base> base = std::make_unique<Derived>();\n    base->hello();\n\n    auto* derived = dynamic_cast<Derived*>(base.get());\n    if (derived != nullptr) {\n        derived->hello();\n    }\n\n    return 0;\n}", "file": "dynamic_cast.cpp"},
  {"p": "`dynamic_cast` بترجع `nullptr` لو التحويل مش صحيح. بتحتاج الفئة الأب فيها دالة افتراضية على الأقل."},
  {"h": "التحويلات الخمسة"},
  {"list": ["`static_cast` لتحويلات معروفة وقت الترجمة.", "`dynamic_cast` لتحويل آمن في الوراثة.", "`const_cast` لإزالة const (استخدمه بحذر شديد).", "`reinterpret_cast` لإعادة تفسير البتات (نادر وخطر).", "تحويل C القديم `(T)x` بيلغي كل الفحوصات."]},
  {"h": "التحقق من النوع"},
  {"code": "#include <iostream>\n#include <typeinfo>\n\nint main() {\n    int value = 5;\n    std::cout << typeid(value).name() << \"\\n\";\n    return 0;\n}", "file": "typeid.cpp"},
  {"tip": "استخدم `static_cast` و`dynamic_cast` بدل تحويلات C. الكود بيوضح النية، والمترجم بيفحص."},
  {"warn": "`reinterpret_cast` و`const_cast` أدوات متخصصة. استخدامهم في كود عادي معناه إن التصميم محتاج مراجعة."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه dynamic_cast لو التحويل فشل؟", "o": ["nullptr", "استثناء", "صفر", "الكائن نفسه"], "a": 0, "why": "nullptr بيدل على فشل التحويل."},
  {"q": "إيه الفرق بين static_cast وdynamic_cast؟", "o": ["static وقت الترجمة وdynamic وقت التشغيل", "العكس", "مفيش فرق", "dynamic للأنواع البسيطة"], "a": 0, "why": "dynamic بيتحقق وقت التشغيل."},
  {"q": "ليه نستخدم التحويلات المسمّاة بدل (T)x؟", "o": ["بتوضح النية والمترجم بيفحص", "أسرع", "أقصر", "بتلغي التحويل"], "a": 0, "why": "التحويلات المسمّاة أأمن وأوضح."}
 ]
},
{
 "id": 20, "phase": "الوراثة", "min": 14, "video": "",
 "title": "مشروع صغير: نظام دروس بالفئات",
 "blocks": [
  {"p": "المشروع ده بيجمع الفئات والوراثة وتعدد الأشكال والحاويات: نظام صغير بيدير دروس مختلفة الأنواع."},
  {"h": "الفئات"},
  {"code": "#include <iostream>\n#include <memory>\n#include <string>\n#include <vector>\n\nclass Lesson {\npublic:\n    Lesson(std::string title, int minutes) : title_(std::move(title)), minutes_(minutes) {}\n    virtual ~Lesson() = default;\n\n    virtual std::string kind() const { return \"درس\"; }\n    int minutes() const { return minutes_; }\n    const std::string& title() const { return title_; }\n\nprotected:\n    std::string title_;\n    int minutes_;\n};", "file": "lesson.hpp"},
  {"h": "الأنواع"},
  {"code": "#include <string>\n\nclass VideoLesson : public Lesson {\npublic:\n    VideoLesson(std::string title, int minutes, std::string url)\n        : Lesson(std::move(title), minutes), url_(std::move(url)) {}\n\n    std::string kind() const override { return \"فيديو\"; }\n    const std::string& url() const { return url_; }\n\nprivate:\n    std::string url_;\n};", "file": "video.hpp"},
  {"h": "المدير"},
  {"code": "#include <memory>\n#include <vector>\n\nclass Course {\npublic:\n    void add(std::unique_ptr<Lesson> lesson) {\n        lessons_.push_back(std::move(lesson));\n    }\n\n    int total_minutes() const {\n        int total = 0;\n        for (const auto& lesson : lessons_) {\n            total += lesson->minutes();\n        }\n        return total;\n    }\n\n    void print() const {\n        for (const auto& lesson : lessons_) {\n            std::cout << lesson->kind() << \": \" << lesson->title()\n                      << \" (\" << lesson->minutes() << \" د)\\n\";\n        }\n    }\n\nprivate:\n    std::vector<std::unique_ptr<Lesson>> lessons_;\n};", "file": "course.hpp"},
  {"h": "الاستخدام"},
  {"code": "#include <iostream>\n\nint main() {\n    Course course;\n    course.add(std::make_unique<Lesson>(\"المتغيرات\", 12));\n    course.add(std::make_unique<VideoLesson>(\"الشروط\", 9, \"https://example.com/v/1\"));\n\n    course.print();\n    std::cout << \"الإجمالي: \" << course.total_minutes() << \" دقيقة\\n\";\n\n    return 0;\n}", "file": "main.cpp", "frag": True},
  {"p": "`std::unique_ptr<Lesson>` بيملك الكائن وبيحرره تلقائياً، والنداء على `kind()` بيتحدد من النوع الفعلي بفضل `virtual`."},
  {"tip": "خلي كل فئة في ملف رأس وملف تنفيذ لما تكبر. في المشروع الصغير، ملف واحد مفهوم، والتقسيم بييجي مع الحجم."},
  {"warn": "متستخدمش `std::vector<Lesson>` مباشرة مع الوراثة: الكائنات بتقتطع لنسخة الأب وتفقد بيانات الابن."}
 ],
 "quiz": [
  {"q": "ليه بنستخدم unique_ptr هنا؟", "o": ["ملكية واضحة وتحرير تلقائي", "أسرع", "أصغر", "لأن الفيكتور بيطلب"], "a": 0, "why": "المؤشر الذكي بيدير العمر."},
  {"q": "إيه اللي بيحدد kind() الصح؟", "o": ["virtual والنوع الفعلي", "نوع المرجع", "اسم المتغير", "الترتيب"], "a": 0, "why": "النداء بيتحدد وقت التشغيل."},
  {"q": "ليه vector<Lesson> خطر مع الوراثة؟", "o": ["بيقتطع بيانات الابن", "بطيء", "مش بيقبل", "بيحذف الكائن"], "a": 0, "why": "Object slicing."}
 ]
}
]

EX = {
 11: {
  'brief': 'اعمل class Lesson فيها حقول private لـtitle وminutes، ودوال set_minutes بتحقق من السالب، وminutes() const بترجع القيمة، وطريقة print const.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    class Lesson {\n    private:\n        std::string title_;\n        int minutes_ = 0;\n\n    public:\n        void set_title(const std::string& title) { title_ = title; }\n\n        void set_minutes(int minutes) {\n            if (minutes < 0) {\n                return;\n            }\n            minutes_ = minutes;\n        }\n\n        int minutes() const { return minutes_; }\n\n        void print() const {\n            std::cout << title_ << " (" << minutes_ << ")\\n";\n        }\n    };\n\n    int main() {\n        Lesson lesson;\n        lesson.set_title("الدوال");\n        lesson.set_minutes(14);\n        lesson.print();\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه class بحقول private', 'js': "return /class Lesson \\{/.test(code)&&/private:/.test(code);"},
    {'t': 'فيه تحقق من السالب', 'js': "return /if \\(minutes < 0\\)/.test(code);"},
    {'t': 'فيه طرق const', 'js': "return /int minutes\\(\\) const/.test(code)&&/void print\\(\\) const/.test(code);"},
  ]},
 12: {
  'brief': 'اعمل class Lesson بconstructor بقايمة تهيئة، وdestructor بيطبع رسالة، وmain بيعمل كائن في نطاق ويطبع قبله وبعده.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    class Lesson {\n    public:\n        Lesson(std::string title, int minutes)\n            : title_(std::move(title)), minutes_(minutes) {\n            std::cout << "اتعمل: " << title_ << "\\n";\n        }\n\n        ~Lesson() {\n            std::cout << "اتمسح: " << title_ << "\\n";\n        }\n\n    private:\n        std::string title_;\n        int minutes_;\n    };\n\n    int main() {\n        {\n            Lesson lesson("الدوال", 14);\n        }\n        std::cout << "بعد النطاق\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه constructor بقايمة تهيئة', 'js': "return /Lesson\\(std::string title, int minutes\\)\\s*\\n?\\s*: title_\\(std::move\\(title\\)\\)/.test(code);"},
    {'t': 'فيه destructor', 'js': "return /~Lesson\\(\\)/.test(code);"},
    {'t': 'فيه نطاق بيتقفل', 'js': "return /\\{\\s*\\n\\s*Lesson lesson/.test(code);"},
  ]},
 13: {
  'brief': 'اعمل class فيه طريقة add بترجع Builder& وبتجمع، وطريقة total() const، واستخدم this-> للفصل بين الحقل والمعامل، وطريقة static.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n\n    class Builder {\n    public:\n        Builder& add(int value) {\n            this->total_ += value;\n            return *this;\n        }\n\n        int total() const { return total_; }\n\n        static int square(int x) { return x * x; }\n\n    private:\n        int total_ = 0;\n    };\n\n    int main() {\n        Builder b;\n        std::cout << b.add(1).add(2).add(3).total() << "\\n";\n        std::cout << Builder::square(4) << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه إرجاع *this كمرجع', 'js': "return /Builder& add\\(int value\\)/.test(code)&&/return \\*this;/.test(code);"},
    {'t': 'فيه this-> للفصل', 'js': "return /this->total_/.test(code);"},
    {'t': 'فيه طريقة static', 'js': "return /static int square\\(int x\\)/.test(code);"},
  ]},
 14: {
  'brief': 'اكتب فئة بتملك مصفوفة ديناميكية: constructor بحجز، destructor بتحرير، وconstructor نسخ بيعمل نسخة عميقة بـnew وstd::memcpy.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <cstring>\n    #include <iostream>\n\n    class Buffer {\n    public:\n        explicit Buffer(int size) : data_(new int[size]), size_(size) {}\n\n        Buffer(const Buffer& other)\n            : data_(new int[other.size_]), size_(other.size_) {\n            std::memcpy(data_, other.data_, size_ * sizeof(int));\n        }\n\n        Buffer& operator=(const Buffer& other) {\n            if (this != &other) {\n                Buffer copy(other);\n                std::swap(data_, copy.data_);\n                std::swap(size_, copy.size_);\n            }\n            return *this;\n        }\n\n        ~Buffer() { delete[] data_; }\n\n        int size() const { return size_; }\n\n    private:\n        int* data_;\n        int size_;\n    };\n\n    int main() {\n        Buffer a(4);\n        Buffer b = a;\n        std::cout << b.size() << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه نسخ عميق بـnew وmemcpy', 'js': "return /Buffer\\(const Buffer& other\\)/.test(code)&&/std::memcpy\\(/.test(code);"},
    {'t': 'فيه operator= بفحص الذات', 'js': "return /operator=\\(const Buffer& other\\)/.test(code)&&/this != &other/.test(code);"},
    {'t': 'فيه destructor بـdelete[]', 'js': "return /delete\\[\\] data_;/.test(code);"},
  ]},
 15: {
  'brief': 'اعمل class Lesson، وclass Course فيه vector<Lesson> كحقل، ودالة add بتحط درس، ودالة total_minutes const بتحسب المجموع.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n    #include <vector>\n\n    class Lesson {\n    public:\n        Lesson(std::string title, int minutes) : title_(std::move(title)), minutes_(minutes) {}\n        int minutes() const { return minutes_; }\n\n    private:\n        std::string title_;\n        int minutes_;\n    };\n\n    class Course {\n    public:\n        void add(Lesson lesson) { lessons_.push_back(std::move(lesson)); }\n\n        int total_minutes() const {\n            int total = 0;\n            for (const auto& lesson : lessons_) {\n                total += lesson.minutes();\n            }\n            return total;\n        }\n\n    private:\n        std::vector<Lesson> lessons_;\n    };\n\n    int main() {\n        Course course;\n        course.add(Lesson("الدوال", 14));\n        std::cout << course.total_minutes() << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه vector<Lesson> كحقل', 'js': "return /std::vector<Lesson> lessons_;/.test(code);"},
    {'t': 'فيه add بـmove', 'js': "return /void add\\(Lesson lesson\\)/.test(code)&&/push_back\\(std::move\\(lesson\\)\\)/.test(code);"},
    {'t': 'فيه total_minutes const', 'js': "return /int total_minutes\\(\\) const/.test(code);"},
  ]},
 16: {
  'brief': 'اعمل class Lesson فيها virtual destructor وطريقة virtual print، وclass VideoLesson بيورث public ويستخدم override وبيضيف url، وmain بيعمل كائن ويطبع.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <string>\n\n    class Lesson {\n    public:\n        Lesson(std::string title, int minutes) : title_(std::move(title)), minutes_(minutes) {}\n        virtual ~Lesson() = default;\n\n        virtual void print() const { std::cout << title_ << "\\n"; }\n\n    protected:\n        std::string title_;\n        int minutes_;\n    };\n\n    class VideoLesson : public Lesson {\n    public:\n        VideoLesson(std::string title, int minutes, std::string url)\n            : Lesson(std::move(title), minutes), url_(std::move(url)) {}\n\n        void print() const override {\n            Lesson::print();\n            std::cout << url_ << "\\n";\n        }\n\n    private:\n        std::string url_;\n    };\n\n    int main() {\n        VideoLesson video("الشروط", 9, "https://example.com/v/1");\n        video.print();\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه virtual destructor', 'js': "return /virtual ~Lesson\\(\\) = default;/.test(code);"},
    {'t': 'فيه وراثة عامة', 'js': "return /class VideoLesson : public Lesson/.test(code);"},
    {'t': 'فيه override', 'js': "return /void print\\(\\) const override/.test(code);"},
  ]},
 17: {
  'brief': 'اعمل فئة Shape فيها دالة مجردة area وvirtual destructor، وSquare وRect بينفذوها، وmain بجمع مساحاتهم من vector<unique_ptr<Shape>>.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <memory>\n    #include <vector>\n\n    class Shape {\n    public:\n        virtual ~Shape() = default;\n        virtual int area() const = 0;\n    };\n\n    class Square : public Shape {\n    public:\n        explicit Square(int side) : side_(side) {}\n        int area() const override { return side_ * side_; }\n\n    private:\n        int side_;\n    };\n\n    class Rect : public Shape {\n    public:\n        Rect(int w, int h) : w_(w), h_(h) {}\n        int area() const override { return w_ * h_; }\n\n    private:\n        int w_, h_;\n    };\n\n    int main() {\n        std::vector<std::unique_ptr<Shape>> shapes;\n        shapes.push_back(std::make_unique<Square>(3));\n        shapes.push_back(std::make_unique<Rect>(2, 5));\n\n        int total = 0;\n        for (const auto& shape : shapes) {\n            total += shape->area();\n        }\n\n        std::cout << total << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة مجردة', 'js': "return /virtual int area\\(\\) const = 0;/.test(code);"},
    {'t': 'فيه فئتين بينفذوا', 'js': "return /class Square : public Shape/.test(code)&&/class Rect : public Shape/.test(code);"},
    {'t': 'فيه vector<unique_ptr<Shape>>', 'js': "return /std::vector<std::unique_ptr<Shape>>/.test(code)&&/shape->area\\(\\)/.test(code);"},
  ]},
 18: {
  'brief': 'اعمل واجهة Storage فيها save وload مجردتين وvirtual destructor، وتنفيذ MemoryStorage بيستخدم map، ودالة demo بتاخد Storage& وتستخدمه.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <map>\n    #include <string>\n\n    class Storage {\n    public:\n        virtual ~Storage() = default;\n        virtual void save(const std::string& key, const std::string& value) = 0;\n        virtual std::string load(const std::string& key) const = 0;\n    };\n\n    class MemoryStorage : public Storage {\n    public:\n        void save(const std::string& key, const std::string& value) override {\n            data_[key] = value;\n        }\n\n        std::string load(const std::string& key) const override {\n            auto it = data_.find(key);\n            return it == data_.end() ? std::string{} : it->second;\n        }\n\n    private:\n        std::map<std::string, std::string> data_;\n    };\n\n    void demo(Storage& storage) {\n        storage.save("course", "C++");\n        std::cout << storage.load("course") << "\\n";\n    }\n\n    int main() {\n        MemoryStorage storage;\n        demo(storage);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه واجهة بدالتين مجردتين', 'js': "return /virtual void save\\([^)]*\\) = 0;/.test(code)&&/virtual std::string load\\([^)]*\\) const = 0;/.test(code);"},
    {'t': 'فيه تنفيذ بـmap', 'js': "return /class MemoryStorage : public Storage/.test(code)&&/std::map<std::string, std::string>/.test(code);"},
    {'t': 'فيه دالة بتاخد الواجهة', 'js': "return /void demo\\(Storage& storage\\)/.test(code);"},
  ]},
 19: {
  'brief': 'استخدم static_cast للتحويل الصريح من double لـint، وdynamic_cast مع فحص nullptr، واشرح في تعليق ليه بنستخدم التحويلات المسمّاة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* التحويلات المسمّاة بتوضح النية، والمترجم بيفحص */\n    #include <iostream>\n    #include <memory>\n\n    class Base {\n    public:\n        virtual ~Base() = default;\n        virtual void hello() const { std::cout << "Base\\n"; }\n    };\n\n    class Derived : public Base {\n    public:\n        void hello() const override { std::cout << "Derived\\n"; }\n    };\n\n    int main() {\n        double ratio = 3.9;\n        int back = static_cast<int>(ratio);\n\n        std::unique_ptr<Base> base = std::make_unique<Derived>();\n        auto* derived = dynamic_cast<Derived*>(base.get());\n        if (derived != nullptr) {\n            derived->hello();\n        }\n\n        std::cout << back << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه static_cast', 'js': "return /static_cast<int>\\(ratio\\)/.test(code);"},
    {'t': 'فيه dynamic_cast بفحص nullptr', 'js': "return /dynamic_cast<Derived\\*>\\(base\\.get\\(\\)\\)/.test(code)&&/derived != nullptr/.test(code);"},
    {'t': 'فيه تعليق عن النية', 'js': "return /التحويلات المسمّاة/.test(code);"},
  ]},
 20: {
  'brief': 'اعمل Lesson فيها virtual kind، وVideoLesson بيورثها، وCourse فيه vector<unique_ptr<Lesson>> ودالة add وtotal_minutes وprint، وmain يضيف النوعين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <iostream>\n    #include <memory>\n    #include <string>\n    #include <vector>\n\n    class Lesson {\n    public:\n        Lesson(std::string title, int minutes) : title_(std::move(title)), minutes_(minutes) {}\n        virtual ~Lesson() = default;\n\n        virtual std::string kind() const { return "درس"; }\n        int minutes() const { return minutes_; }\n        const std::string& title() const { return title_; }\n\n    protected:\n        std::string title_;\n        int minutes_;\n    };\n\n    class VideoLesson : public Lesson {\n    public:\n        VideoLesson(std::string title, int minutes, std::string url)\n            : Lesson(std::move(title), minutes), url_(std::move(url)) {}\n\n        std::string kind() const override { return "فيديو"; }\n\n    private:\n        std::string url_;\n    };\n\n    class Course {\n    public:\n        void add(std::unique_ptr<Lesson> lesson) { lessons_.push_back(std::move(lesson)); }\n\n        int total_minutes() const {\n            int total = 0;\n            for (const auto& lesson : lessons_) {\n                total += lesson->minutes();\n            }\n            return total;\n        }\n\n        void print() const {\n            for (const auto& lesson : lessons_) {\n                std::cout << lesson->kind() << ": " << lesson->title() << "\\n";\n            }\n        }\n\n    private:\n        std::vector<std::unique_ptr<Lesson>> lessons_;\n    };\n\n    int main() {\n        Course course;\n        course.add(std::make_unique<Lesson>("المتغيرات", 12));\n        course.add(std::make_unique<VideoLesson>("الشروط", 9, "https://example.com/v/1"));\n\n        course.print();\n        std::cout << course.total_minutes() << "\\n";\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه virtual kind', 'js': "return /virtual std::string kind\\(\\) const/.test(code);"},
    {'t': 'فيه وراثة وoverride', 'js': "return /class VideoLesson : public Lesson/.test(code)&&/std::string kind\\(\\) const override/.test(code);"},
    {'t': 'فيه ملكية بـunique_ptr', 'js': "return /std::vector<std::unique_ptr<Lesson>>/.test(code)&&/make_unique<VideoLesson>/.test(code);"},
  ]},
}
