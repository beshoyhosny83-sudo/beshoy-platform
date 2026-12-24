# -*- coding: utf-8 -*-
# كورس C++ — الدروس 21 إلى 25

LESSONS = [
{
 "id": 21, "phase": "القوالب والمكتبة", "min": 14, "video": "",
 "title": "القوالب: دالة واحدة لكل الأنواع",
 "blocks": [
  {"p": "القوالب (templates) بتخليك تكتب دالة مرة واحدة والمترجم يولّد نسخة لكل نوع تستخدمه. مفيش تكرار كود ومفيش تحويل لنوع عام."},
  {"h": "دالة قالب بسيطة"},
  {"code": "#include <iostream>\n#include <string>\n\ntemplate <typename T>\nT bigger(T a, T b) {\n    return (a > b) ? a : b;\n}\n\nint main() {\n    std::cout << bigger(3, 7) << \"\\n\";\n    std::cout << bigger(2.5, 1.5) << \"\\n\";\n    std::cout << bigger(std::string(\"abc\"), std::string(\"abd\")) << \"\\n\";\n    return 0;\n}", "file": "template1.cpp"},
  {"p": "`template <typename T>` بتعرّف اسم نوع مؤقت. المترجم بيستنتج `T` من الوسائط اللي بتبعتها، فمش محتاج تكتبه بنفسك غالباً."},
  {"h": "أكتر من نوع"},
  {"code": "#include <iostream>\n#include <string>\n\ntemplate <typename A, typename B>\nvoid show(const A& a, const B& b) {\n    std::cout << a << \" - \" << b << \"\\n\";\n}\n\nint main() {\n    show(1, \"واحد\");\n    show(std::string(\"درس\"), 21);\n    show(3.5, 'A');\n    return 0;\n}", "file": "template2.cpp"},
  {"h": "استنتاج النوع"},
  {"list": ["`bigger(3, 7)` → `T = int`.", "`bigger(2.5, 1.5)` → `T = double`.", "لو بتبعت `bigger(3, 7.5)` المترجم بيرفض: نوعين مختلفين لنفس `T`؛ الحل `bigger<double>(3, 7.5)`.", "`typename` و`class` في القالب معناهم واحد هنا."]},
  {"tip": "اكتب القالب لما تلاقي نفس المنطق مكرر على أكتر من نوع. لو المنطق مختلف فعلاً، القالب هيبقى تعقيد مش توفير."},
  {"warn": "أخطاء القوالب بتطلع طويلة ومليانة تفاصيل. اقرأ أول سطرين وآخر سطر: فيهم النوع اللي فشل والسبب الحقيقي."}
 ],
 "quiz": [
  {"q": "إيه فايدة القالب (template)؟", "o": ["دالة أو فئة واحدة تشتغل مع أنواع مختلفة", "تحويل كل الأنواع لنص", "تسريع التشغيل دايماً", "منع الأخطاء وقت التشغيل"], "a": 0, "why": "المترجم يولّد نسخة مناسبة لكل نوع."},
  {"q": "إيه معنى template <typename T>؟", "o": ["تعريف نوع عام اسمه T", "تعريف متغير اسمه T", "استدعاء دالة", "تعليق على الكود"], "a": 0, "why": "T بديل لنوع بيتحدد عند الاستخدام."},
  {"q": "ليه bigger(3, 7.5) بتفشل؟", "o": ["لأن T واحد والنوعين مختلفين", "لأن الأرقام كبيرة", "لأن الدالة const", "لأنها تحتاج مرجع"], "a": 0, "why": "لازم تحديد النوع صراحة أو توحيد الأنواع."}
 ]
},
{
 "id": 22, "phase": "القوالب والمكتبة", "min": 14, "video": "",
 "title": "قوالب الفئات: Box لأي نوع",
 "blocks": [
  {"p": "زي ما للدوال قوالب، للفئات قوالب. بتكتب الفئة مرة وتستخدمها مع `int` و`std::string` وأي نوع تاني."},
  {"h": "فئة قالب"},
  {"code": "#include <iostream>\n#include <string>\n\ntemplate <typename T>\nclass Box {\npublic:\n    explicit Box(T value) : value_(value) {}\n\n    T get() const { return value_; }\n    void set(const T& value) { value_ = value; }\n\nprivate:\n    T value_;\n};\n\nint main() {\n    Box<int> count(5);\n    Box<std::string> name(\"C++\");\n\n    count.set(9);\n    std::cout << count.get() << \" \" << name.get() << \"\\n\";\n    return 0;\n}", "file": "box.cpp"},
  {"p": "لازم تحدد النوع بين قوسين زاوية: `Box<int>` و`Box<std::string>` نسختين مختلفتين تماماً من الفئة."},
  {"h": "قالب مع std::vector"},
  {"code": "#include <iostream>\n#include <string>\n#include <vector>\n\ntemplate <typename T>\nclass Stack {\npublic:\n    void push(const T& value) { items_.push_back(value); }\n\n    bool empty() const { return items_.empty(); }\n\n    T pop() {\n        T last = items_.back();\n        items_.pop_back();\n        return last;\n    }\n\n    std::size_t size() const { return items_.size(); }\n\nprivate:\n    std::vector<T> items_;\n};\n\nint main() {\n    Stack<std::string> history;\n    history.push(\"HTML\");\n    history.push(\"CSS\");\n\n    std::cout << history.size() << \"\\n\";\n    std::cout << history.pop() << \"\\n\";\n    return 0;\n}", "file": "stack.cpp"},
  {"h": "قيمة افتراضية للنوع"},
  {"code": "#include <iostream>\n\ntemplate <typename T = int>\nclass Counter {\npublic:\n    void add(T value) { total_ += value; }\n    T total() const { return total_; }\n\nprivate:\n    T total_{};\n};\n\nint main() {\n    Counter<> a;\n    Counter<double> b;\n\n    a.add(3);\n    b.add(1.5);\n\n    std::cout << a.total() << \" \" << b.total() << \"\\n\";\n    return 0;\n}", "file": "default.cpp"},
  {"p": "`Counter<>` بتستخدم النوع الافتراضي `int`. الافتراضي بيفيد لما النوع الشائع واضح."},
  {"tip": "قوالب الفئات بتظهر في المكتبة القياسية كلها: `std::vector<T>` و`std::map<K, V>` و`std::optional<T>` كلهم قوالب."},
  {"warn": "تعريف القالب وكل دواله لازم يكونوا في نفس الملف اللي بيستخدمه (أو في هيدر متضمَّن)، وإلا هيجيلك خطأ ربط (linker error)."}
 ],
 "quiz": [
  {"q": "إزاي تستخدم فئة قالب Box مع int؟", "o": ["Box<int> b(5);", "Box b(5);", "Box(int) b;", "new Box(int);"], "a": 0, "why": "النوع بيتحدد بين <>."},
  {"q": "إيه فايدة typename T = int في القالب؟", "o": ["نوع افتراضي لو مكتبتش النوع", "تحويل تلقائي لـint", "منع استخدام double", "تسريع الترجمة"], "a": 0, "why": "بيفيد في الاستخدام الشائع."},
  {"q": "فين لازم يكون تعريف دوال القالب؟", "o": ["في نفس ملف الاستخدام أو هيدر متضمَّن", "في ملف .cpp منفصل دايماً", "في main بس", "في ملف نصي"], "a": 0, "why": "المترجم محتاج التعريف وقت التوليد."}
 ]
},
{
 "id": 23, "phase": "القوالب والمكتبة", "min": 15, "video": "",
 "title": "الحاويات: vector وlist وmap وset",
 "blocks": [
  {"p": "المكتبة القياسية فيها حاويات جاهزة لكل شكل بيانات. اختيار الحاوية الصح بيوفر كود وأداء."},
  {"h": "vector: الافتراضي"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 95, 88};\n    scores.push_back(60);\n    scores[0] = 75;\n\n    int total = 0;\n    for (int s : scores) {\n        total += s;\n    }\n\n    std::cout << scores.size() << \" درس، مجموع \" << total << \"\\n\";\n    return 0;\n}", "file": "vector.cpp"},
  {"p": "`vector` بيحفظ الترتيب والوصول بالفهرس سريع، والإضافة في الآخر سريعة. ده الاختيار الافتراضي في ٩٠٪ من الحالات."},
  {"h": "map وset"},
  {"code": "#include <iostream>\n#include <map>\n#include <set>\n#include <string>\n\nint main() {\n    std::map<std::string, int> minutes;\n    minutes[\"HTML\"] = 50;\n    minutes[\"CSS\"] = 45;\n    minutes[\"HTML\"] = 55;\n\n    std::set<std::string> tags{\"مبتدئ\", \"مبتدئ\", \"متوسط\"};\n\n    std::cout << minutes.size() << \" كورس\\n\";\n    std::cout << tags.size() << \" وسم مميز\\n\";\n    return 0;\n}", "file": "mapset.cpp"},
  {"p": "`map` مفتاح ← قيمة ومرتب بالمفتاح. `set` قيم فريدة مرتبة. الاتنين بيرفضوا التكرار وبيبحثوا بسرعة `O(log n)`."},
  {"h": "list وunordered_map"},
  {"list": ["`std::list` قائمة مترابطة: إدخال وحذف في النص سريع، لكن مفيش وصول بالفهرس.", "`std::unordered_map` جدول تجزئة: بحث أسرع `O(1)` في المتوسط، لكن مش مرتب.", "`std::deque` إضافة في الأول والآخر بسرعة.", "`std::array` حجم ثابت على الستاك."]},
  {"h": "إزاي تختار"},
  {"list": ["محتاج ترتيب وفهرس؟ `vector`.", "محتاج مفتاح ← قيمة وترتيب؟ `map`.", "محتاج مفاتيح فريدة بدون ترتيب وأقصى سرعة؟ `unordered_map`.", "محتاج قيم فريدة؟ `set`.", "محتاج حذف كتير من النص؟ `list`."]},
  {"tip": "متبدأش بـlist لأنها «مترابطة». في الاستخدام العادي vector بيكسب بسبب الكاش، حتى مع بعض الإدخال في النص."},
  {"warn": "`map[key]` بتنشئ العنصر لو مش موجود. لو عايز تفحص من غير إنشاء، استخدم `find` أو `count`."}
 ],
 "quiz": [
  {"q": "إيه الحاوية الافتراضية للاستخدام العام؟", "o": ["vector", "list", "set", "map"], "a": 0, "why": "وصول سريع بالفهرس وأداء كاش جيد."},
  {"q": "إيه الفرق بين map وset؟", "o": ["map مفتاح وقيمة، وset قيم فريدة", "set أسرع دايماً", "map مش مرتب", "مفيش فرق"], "a": 0, "why": "الاتنين مرتبين لكن map بيخزن قيمة مع المفتاح."},
  {"q": "إيه خطر map[key]؟", "o": ["بتنشئ العنصر لو مش موجود", "بتحذف العنصر", "بترجع nullptr", "بترمي استثناء"], "a": 0, "why": "الوصول بينشئ قيمة افتراضية."}
 ]
},
{
 "id": 24, "phase": "القوالب والمكتبة", "min": 14, "video": "",
 "title": "المكرّرات (iterators) وrange-for",
 "blocks": [
  {"p": "المكرّر مؤشر عام بيمشي جوه أي حاوية. `range-for` بيخفيه عنك في الحالات البسيطة، لكن المكرّر الصريح لازم لما تحتاج موقع أو حذف."},
  {"h": "range-for"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 95, 88};\n\n    for (int s : scores) {\n        std::cout << s << \" \";\n    }\n    std::cout << \"\\n\";\n\n    for (int& s : scores) {\n        s += 5;\n    }\n\n    std::cout << scores[0] << \"\\n\";\n    return 0;\n}", "file": "rangefor.cpp"},
  {"p": "`int s` نسخة، و`int& s` مرجع بيتعدل في الأصل. لو مش هتعدل استخدم `const int&` وتوفر نسخ."},
  {"h": "مكرّر صريح"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 95, 88};\n\n    for (auto it = scores.begin(); it != scores.end(); ++it) {\n        std::cout << *it << \" \";\n    }\n    std::cout << \"\\n\";\n\n    auto found = scores.begin() + 1;\n    std::cout << \"التاني: \" << *found << \"\\n\";\n    return 0;\n}", "file": "iter.cpp"},
  {"p": "`begin` و`end` بيمثلوا نصف مفتوح `[first, last)`. الوصول للعنصر بـ`*it`، والتقدّم بـ`++it`."},
  {"h": "الحذف وقت المرور"},
  {"code": "#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 40, 95, 30};\n\n    for (auto it = scores.begin(); it != scores.end(); ) {\n        if (*it < 50) {\n            it = scores.erase(it);\n        } else {\n            ++it;\n        }\n    }\n\n    std::cout << scores.size() << \" ناجح\\n\";\n    return 0;\n}", "file": "erase.cpp"},
  {"p": "`erase` بترجع المكرّر اللي بعد المحذوف، فمتزودش `++` بعدها. في C++20 فيه `std::erase_if` بتعمل ده في سطر."},
  {"tip": "استخدم `auto` للمكرّرات عشان متكتبش `std::vector<int>::iterator` كل مرة."},
  {"warn": "أي تعديل بيغيّر حجم vector (زي push_back) ممكن يلغي المكرّرات القديمة. بعد التعديل ابدأ مكرّر جديد."}
 ],
 "quiz": [
  {"q": "إيه معنى [begin, end)؟", "o": ["نصف مفتوح: البداية داخلة والنهاية لأ", "الاتنين داخلين", "الاتنين بره", "البداية بس"], "a": 0, "why": "end بتشير لما بعد آخر عنصر."},
  {"q": "إيه اللي بترجعه erase؟", "o": ["مكرّر على العنصر اللي بعد المحذوف", "عدد العناصر", "bool", "نسخة من العنصر"], "a": 0, "why": "عشان تكمل المرور بأمان."},
  {"q": "إيه فايدة for (int& s : scores)؟", "o": ["بتعدل العناصر الأصلية", "بتنسخ العناصر", "بتمنع التعديل", "بتحذف العناصر"], "a": 0, "why": "المرجع بيمنع النسخ ويسمح بالتعديل."}
 ]
},
{
 "id": 25, "phase": "القوالب والمكتبة", "min": 15, "video": "",
 "title": "الخوارزميات: ترتيب وبحث وجمع",
 "blocks": [
  {"p": "`<algorithm>` و`<numeric>` فيهم خوارزميات جاهزة بتشتغل على أي حاوية بمكرّرات: ترتيب، بحث، عدّ، جمع، تحويل."},
  {"h": "ترتيب وبحث"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> v{5, 2, 9, 1};\n\n    std::sort(v.begin(), v.end());\n    std::cout << v.front() << \" \" << v.back() << \"\\n\";\n\n    std::sort(v.begin(), v.end(), std::greater<int>());\n    std::cout << v.front() << \"\\n\";\n\n    bool has9 = std::binary_search(v.begin(), v.end(), 9, std::greater<int>());\n    std::cout << std::boolalpha << has9 << \"\\n\";\n    return 0;\n}", "file": "sort.cpp"},
  {"p": "`binary_search` بتشتغل بس على نطاق مرتب، وبنفس قاعدة الترتيب. لو استخدمتها على نطاق مش مرتب النتيجة غلط من غير أي خطأ."},
  {"h": "جمع وعدّ"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <numeric>\n#include <vector>\n\nint main() {\n    std::vector<int> scores{70, 95, 88, 40};\n\n    int total = std::accumulate(scores.begin(), scores.end(), 0);\n    auto passed = std::count_if(scores.begin(), scores.end(), [](int s) { return s >= 50; });\n    auto top = std::max_element(scores.begin(), scores.end());\n\n    std::cout << total << \" \" << passed << \" \" << *top << \"\\n\";\n    return 0;\n}", "file": "numeric.cpp"},
  {"p": "`accumulate` بتبدأ من قيمة أولية (0 هنا). لو المجموع double ابدأ بـ`0.0` وإلا هيتقطع لكسر عشري."},
  {"h": "تحويل وبحث شرطي"},
  {"code": "#include <algorithm>\n#include <iostream>\n#include <vector>\n\nint main() {\n    std::vector<int> v{3, 8, 1, 12};\n\n    std::vector<int> doubled(v.size());\n    std::transform(v.begin(), v.end(), doubled.begin(), [](int x) { return x * 2; });\n\n    auto it = std::find_if(doubled.begin(), doubled.end(), [](int x) { return x > 10; });\n    if (it != doubled.end()) {\n        std::cout << \"أول قيمة أكبر من 10: \" << *it << \"\\n\";\n    }\n\n    std::cout << doubled.size() << \"\\n\";\n    return 0;\n}", "file": "transform.cpp"},
  {"h": "الخوارزميات اللي هتستخدمها كتير"},
  {"list": ["`sort` و`stable_sort` للترتيب.", "`find` و`find_if` للبحث.", "`count_if` للعدّ بشرط.", "`accumulate` للجمع.", "`max_element` و`min_element` للأطراف.", "`any_of` و`all_of` للفحص المنطقي.", "`reverse` لعكس الترتيب."]},
  {"tip": "قبل ما تكتب حلقة، دوّر في <algorithm>: غالباً فيه دالة جاهزة أوضح وأقل عرضة للخطأ."},
  {"warn": "الخوارزمية بترجع `end()` لما متلاقيش نتيجة. متعملش dereference قبل ما تتأكد إن النتيجة مش `end()`."}
 ],
 "quiz": [
  {"q": "إمتى binary_search تدّي نتيجة صح؟", "o": ["لما النطاق يكون مرتب بنفس قاعدة المقارنة", "أي وقت", "لما يكون vector فاضي", "لما تستخدم map"], "a": 0, "why": "البحث الثنائي بيعتمد على الترتيب."},
  {"q": "إيه اللي بترجعه find_if لما متلاقيش؟", "o": ["end()", "nullptr", "-1", "أول عنصر"], "a": 0, "why": "end() معناها مفيش نتيجة."},
  {"q": "ليه accumulate تبدأ بـ0.0 مع double؟", "o": ["عشان المجموع يبقى عشري مش مقطوع", "لأن 0 ممنوعة", "لتسريع الحساب", "لأن الدالة const"], "a": 0, "why": "النوع الأولي بيحدد نوع الناتج."}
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
  'اكتب دالة قالب اسمها max_of بترجع الأكبر من قيمتين من نفس النوع، واستخدمها مع int ومع double، واطبع الناتجين.',
  '''#include <iostream>

template <typename T>
T max_of(T a, T b) {
    return (a > b) ? a : b;
}

int main() {
    std::cout << max_of(4, 9) << "\\n";
    std::cout << max_of(2.5, 1.5) << "\\n";
    return 0;
}''',
  [{'t': 'فيه دالة قالب max_of', 'js': "return /template <typename T>\\s*\\nT max_of\\(T a, T b\\)/.test(code);"},
   {'t': 'بترجع الأكبر', 'js': "return /\\(a > b\\) \\? a : b/.test(code);"},
   {'t': 'مستخدمة مع int ومع double', 'js': "return /max_of\\(4, 9\\)/.test(code)&&/max_of\\(2\\.5, 1\\.5\\)/.test(code);"}]),
 22: _ex(
  'اعمل فئة قالب Pair بتخزن قيمتين من نوعين مختلفين، مع دالتين first وsecond وطريقة print، واستخدمها مع (string, int).',
  '''#include <iostream>
#include <string>

template <typename A, typename B>
class Pair {
public:
    Pair(A a, B b) : a_(a), b_(b) {}

    A first() const { return a_; }
    B second() const { return b_; }

    void print() const {
        std::cout << a_ << ": " << b_ << "\\n";
    }

private:
    A a_;
    B b_;
};

int main() {
    Pair<std::string, int> lesson("المتغيرات", 12);
    lesson.print();
    std::cout << lesson.second() << "\\n";
    return 0;
}''',
  [{'t': 'فيه قالب بمعاملين', 'js': "return /template <typename A, typename B>\\s*\\nclass Pair/.test(code);"},
   {'t': 'فيه first وsecond', 'js': "return /A first\\(\\) const/.test(code)&&/B second\\(\\) const/.test(code);"},
   {'t': 'مستخدم مع string وint', 'js': "return /Pair<std::string, int>/.test(code);"}]),
 23: _ex(
  'اعمل map<string,int> لدرجات كورسات، ضيف ٣ كورسات وحدّث واحد، ثم اطبع العدد والمجموع باستخدام حلقة على العناصر.',
  '''#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> scores;
    scores["HTML"] = 50;
    scores["CSS"] = 45;
    scores["JS"] = 60;
    scores["CSS"] = 48;

    int total = 0;
    for (const auto& item : scores) {
        total += item.second;
    }

    std::cout << scores.size() << " كورس، مجموع " << total << "\\n";
    return 0;
}''',
  [{'t': 'فيه map<string,int>', 'js': "return /std::map<std::string, int>/.test(code);"},
   {'t': 'فيه تحديث لقيمة موجودة', 'js': "return /scores\\[\"CSS\"\\] = 48/.test(code);"},
   {'t': 'المجموع محسوب بحلقة', 'js': "return /for \\(const auto& item : scores\\)/.test(code)&&/total \\+= item\\.second/.test(code);"}]),
 24: _ex(
  'عندك vector<int> فيه درجات؛ استخدم range-for بمرجع لتزويد كل درجة ٥، وبعدها مكرّر صريح لحذف الدرجات الأقل من ٥٠، واطبع الناتج.',
  '''#include <iostream>
#include <vector>

int main() {
    std::vector<int> scores{70, 45, 95, 48};

    for (int& s : scores) {
        s += 5;
    }

    for (auto it = scores.begin(); it != scores.end(); ) {
        if (*it < 50) {
            it = scores.erase(it);
        } else {
            ++it;
        }
    }

    for (int s : scores) {
        std::cout << s << " ";
    }
    std::cout << "\\n";
    return 0;
}''',
  [{'t': 'range-for بمرجع', 'js': "return /for \\(int& s : scores\\)/.test(code)&&/s \\+= 5/.test(code);"},
   {'t': 'حذف بمكرّر مع erase', 'js': "return /it = scores\\.erase\\(it\\)/.test(code);"},
   {'t': 'فيه ++it في الفرع التاني', 'js': "return /\\} else \\{\\s*\\+\\+it;/.test(code);"}]),
 25: _ex(
  'عندك vector<double> لأسعار؛ رتّبه تنازلياً بـsort، احسب المجموع بـaccumulate، واطبع أعلى سعر بـmax_element.',
  '''#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    std::vector<double> prices{19.5, 7.25, 30.0};

    std::sort(prices.begin(), prices.end(), std::greater<double>());

    double total = std::accumulate(prices.begin(), prices.end(), 0.0);
    auto top = std::max_element(prices.begin(), prices.end());

    std::cout << total << " " << *top << "\\n";
    return 0;
}''',
  [{'t': 'ترتيب تنازلي', 'js': "return /std::sort\\(prices\\.begin\\(\\), prices\\.end\\(\\), std::greater<double>\\(\\)\\)/.test(code);"},
   {'t': 'المجموع يبدأ بـ0.0', 'js': "return /std::accumulate\\(prices\\.begin\\(\\), prices\\.end\\(\\), 0\\.0\\)/.test(code);"},
   {'t': 'أعلى سعر بـmax_element', 'js': "return /std::max_element\\(prices\\.begin\\(\\), prices\\.end\\(\\)\\)/.test(code)&&/\\*top/.test(code);"}]),
}
