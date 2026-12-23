# -*- coding: utf-8 -*-
# كورس C — الدروس 26 إلى 30

LESSONS = [
{
 "id": 26, "phase": "الأدوات", "min": 13, "video": "",
 "title": "sizeof وحدود الأنواع",
 "blocks": [
  {"p": "كل نوع في C ليه حجم ومدى. معرفة الحدود بتمنع أخطاء التجاوز اللي بتحصل بهدوء."},
  {"h": "الأحجام"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    printf(\"char: %zu\\n\", sizeof(char));\n    printf(\"int: %zu\\n\", sizeof(int));\n    printf(\"long: %zu\\n\", sizeof(long));\n    printf(\"double: %zu\\n\", sizeof(double));\n    printf(\"pointer: %zu\\n\", sizeof(void *));\n    return 0;\n}", "file": "sizes.c"},
  {"p": "الأحجام بتختلف بين الأنظمة. `int` ممكن ٢ أو ٤ بايت، والمؤشر ٤ أو ٨. متكتبش أرقام ثابتة في الكود، استخدم `sizeof`."},
  {"h": "الحدود"},
  {"code": "#include <stdio.h>\n#include <limits.h>\n\nint main(void) {\n    printf(\"INT_MAX: %d\\n\", INT_MAX);\n    printf(\"INT_MIN: %d\\n\", INT_MIN);\n    printf(\"CHAR_MAX: %d\\n\", CHAR_MAX);\n    printf(\"UINT_MAX: %u\\n\", UINT_MAX);\n    return 0;\n}", "file": "limits.c"},
  {"h": "التجاوز"},
  {"code": "#include <stdio.h>\n#include <limits.h>\n\nint main(void) {\n    int big = INT_MAX;\n    big = big + 1;   /* تجاوز: سلوك غير معرّف */\n    printf(\"%d\\n\", big);\n    return 0;\n}", "file": "overflow.c"},
  {"p": "تجاوز العدد الصحيح الموقّع سلوك غير معرّف في C. المترجم ممكن يعمل تحسينات على أساس إنه مستحيل، والنتيجة تبقى غريبة. افحص الحدود قبل العمليات."},
  {"h": "أنواع بأحجام محددة"},
  {"code": "#include <stdio.h>\n#include <stdint.h>\n\nint main(void) {\n    int32_t a = 1000;\n    uint64_t b = 1000000u;\n\n    printf(\"%d %llu\\n\", a, (unsigned long long)b);\n    return 0;\n}", "file": "stdint.c"},
  {"p": "`stdint.h` بتوفر أنواع بحجم ثابت (`int32_t`، `uint64_t`). استخدمها في الملفات الثنائية والبروتوكولات اللي محتاجة حجم مضمون."},
  {"tip": "استخدم `%zu` مع `sizeof` و`size_t`. استخدام `%d` معها بيطبع قيم غريبة على أنظمة ٦٤ بت."},
  {"warn": "المقارنة بين موقّع وغير موقّع بتتحول لقاعدة غير متوقعة: `-1 < 1u` بترجع غلط. خد بالك في الحلقات اللي بتقارن بـ`sizeof`."}
 ],
 "quiz": [
  {"q": "إيه فايدة sizeof؟", "o": ["بترجع حجم النوع بالبايت", "بترجع القيمة", "بتحجز ذاكرة", "بتحرر"], "a": 0, "why": "الحجم بيتحدد من النوع."},
  {"q": "إيه اللي يحصل عند تجاوز INT_MAX؟", "o": ["سلوك غير معرّف", "بيرجع صفر", "خطأ في الترجمة", "بيتحول لـdouble"], "a": 0, "why": "التجاوز الموقّع غير معرّف."},
  {"q": "إيه فايدة stdint.h؟", "o": ["أنواع بأحجام ثابتة", "طباعة أسرع", "ذاكرة أقل", "حماية من الأخطاء"], "a": 0, "why": "بتضمن الحجم على كل الأنظمة."}
 ]
},
{
 "id": 27, "phase": "الأدوات", "min": 13, "video": "",
 "title": "المعالج الأولي و#define",
 "blocks": [
  {"p": "المعالج الأولي بيشتغل قبل المترجم: بيدمج الملفات، ويستبدل الماكروز، ويشيل الكود الشرطي."},
  {"h": "define"},
  {"code": "#include <stdio.h>\n\n#define MAX_LESSONS 50\n#define SQUARE(x) ((x) * (x))\n\nint main(void) {\n    printf(\"%d\\n\", MAX_LESSONS);\n    printf(\"%d\\n\", SQUARE(4));\n    return 0;\n}", "file": "define.c"},
  {"p": "الأقواس في الماكرو ضرورية: `#define SQUARE(x) x * x` مع `SQUARE(1 + 2)` بيطلع `1 + 2 * 1 + 2` = 5 بدل 9."},
  {"h": "include"},
  {"code": "#include <stdio.h>\n#include \"config.h\"\n\nint main(void) {\n    printf(\"%s\\n\", APP_NAME);\n    return 0;\n}", "file": "main.c"},
  {"p": "`<...>` لملفات النظام، و`\"...\"` لملفات مشروعك. الفرق في ترتيب البحث عن الملف."},
  {"h": "الكود الشرطي"},
  {"code": "#include <stdio.h>\n\n#define DEBUG 1\n\nint main(void) {\n#if DEBUG\n    printf(\"وضع التطوير\\n\");\n#else\n    printf(\"وضع الإنتاج\\n\");\n#endif\n    return 0;\n}", "file": "conditional.c"},
  {"h": "الحماية في ملفات الرأس"},
  {"code": "#ifndef COURSE_H\n#define COURSE_H\n\n#define APP_NAME \"Beshoy Platform\"\n\n#endif", "file": "course.h"},
  {"p": "الحماية دي بتمنع تضمين نفس الملف مرتين، وده بيسبب أخطاء تعريف مكرر في المشاريع الكبيرة. كل ملف رأس لازم يبقى فيه الحماية."},
  {"tip": "استخدم `#define` للثوابت والقيم البسيطة. لو محتاج دالة آمنة الأنواع، اكتب `static inline` بدل ماكرو."},
  {"warn": "الماكرو بيعمل استبدال نصي أعمى. `#define SQUARE(x) ((x)*(x))` مع `SQUARE(i++)` بيزود `i` مرتين. الدوال بتتفادى ده."}
 ],
 "quiz": [
  {"q": "إمتى بيشتغل المعالج الأولي؟", "o": ["قبل المترجم", "بعد الترجمة", "وقت التشغيل", "وقت الربط"], "a": 0, "why": "بيمهد الكود للمترجم."},
  {"q": "ليه بنحط أقواس في الماكرو؟", "o": ["لتجنب أخطاء الأولوية", "للسرعة", "لأن المترجم بيطلب", "للتنسيق"], "a": 0, "why": "الاستبدال النصي بيغير أولوية العمليات."},
  {"q": "إيه فايدة ifndef في ملف الرأس؟", "o": ["بتمنع التضمين المكرر", "بتسرّع الترجمة", "بتخفي الملف", "بتنسخه"], "a": 0, "why": "حماية من التعريف المكرر."}
 ]
},
{
 "id": 28, "phase": "الأدوات", "min": 13, "video": "",
 "title": "تقسيم المشروع لملفات",
 "blocks": [
  {"p": "المشروع الحقيقي بيتقسم لملفات: رأس للتصريحات، وملف تنفيذ لكل جزء. المترجم بيجمعهم في مرحلة الربط."},
  {"h": "ملف الرأس"},
  {"code": "#ifndef LESSON_H\n#define LESSON_H\n\ntypedef struct {\n    char title[32];\n    int minutes;\n} Lesson;\n\nint total_minutes(const Lesson *list, int count);\n\n#endif", "file": "lesson.h"},
  {"h": "ملف التنفيذ"},
  {"code": "#include \"lesson.h\"\n\nint total_minutes(const Lesson *list, int count) {\n    int total = 0;\n    for (int i = 0; i < count; i++) {\n        total += list[i].minutes;\n    }\n    return total;\n}", "file": "lesson.c"},
  {"h": "الاستخدام"},
  {"code": "#include <stdio.h>\n#include \"lesson.h\"\n\nint main(void) {\n    Lesson list[2] = {{\"الدوال\", 14}, {\"الشروط\", 9}};\n    printf(\"%d\\n\", total_minutes(list, 2));\n    return 0;\n}", "file": "main.c"},
  {"h": "الترجمة"},
  {"list": ["`gcc main.c lesson.c -o app` بيترجم كل الملفات ويربطهم.", "`gcc -c lesson.c` بيعمل ملف كائن `.o`.", "`gcc main.o lesson.o -o app` بيربط الملفات الجاهزة."]},
  {"p": "الرأس فيه التصريحات بس (بدون جسم)، والتنفيذ في ملف `.c`. أي ملف محتاج الدالة بيضم الرأس، والربط بيجيب التنفيذ."},
  {"h": "أخطاء شائعة"},
  {"list": ["`undefined reference`: عرّفت الدالة في الرأس من غير تنفيذ.", "`multiple definition`: عرّفت متغير عام في رأس بدون `extern`.", "نسيان `#include` للرأس: المترجم مش عارف النوع."]},
  {"tip": "خلي كل رأس فيه تصريحات بس. لو حطيت تعريف دالة كامل في الرأس، هيتكرر في كل ملف بيضمه."},
  {"warn": "المتغير العام في الرأس بيتعمل نسخة في كل ملف. استخدم `extern` في الرأس والتعريف في ملف `.c` واحد."}
 ],
 "quiz": [
  {"q": "إيه اللي بيتحط في ملف الرأس؟", "o": ["التصريحات والأنواع", "كل التنفيذ", "ملفات الكائن", "الأوامر"], "a": 0, "why": "الرأس للتصريحات، والتنفيذ في .c."},
  {"q": "إيه معنى undefined reference؟", "o": ["الدالة متصرحة بدون تنفيذ", "خطأ في النوع", "ملف ناقص", "ذاكرة"], "a": 0, "why": "الربط مالقيش التنفيذ."},
  {"q": "إيه اللي بيعمله gcc -c؟", "o": ["بيعمل ملف كائن", "بيربط", "بيشغّل", "بيحذف"], "a": 0, "why": "بيترجم بدون ربط."}
 ]
},
{
 "id": 29, "phase": "الأدوات", "min": 13, "video": "",
 "title": "خيارات gcc اللي بتوفر وقت",
 "blocks": [
  {"p": "gcc ليها خيارات بتحوّل الأخطاء الصامتة لتحذيرات واضحة، وبتخلي التصحيح أسرع بكتير."},
  {"h": "التحذيرات"},
  {"list": ["`-Wall` تشغيل التحذيرات الشائعة.", "`-Wextra` تحذيرات إضافية.", "`-Werror` تحويل التحذيرات لأخطاء توقف الترجمة.", "`-pedantic` التزام أدق بالمعيار."]},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int value;\n    printf(\"%d\\n\", value);   /* -Wall هينبّه: استخدام قيمة غير مهيأة */\n    return 0;\n}", "file": "warn.c"},
  {"h": "التصحيح والأداء"},
  {"list": ["`-g` إضافة معلومات التصحيح لـgdb.", "`-O0` بدون تحسين (الأفضل للتصحيح).", "`-O2` تحسين للإنتاج.", "`-std=c17` تحديد نسخة المعيار.", "`-fsanitize=address` كشف أخطاء الذاكرة."]},
  {"h": "مثال أمر كامل"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    const char *name = \"Beshoy\";\n    printf(\"%s\\n\", name);\n    return 0;\n}", "file": "hello.c"},
  {"p": "أمر التطوير: `gcc -Wall -Wextra -g -std=c17 hello.c -o hello`. وأمر الإنتاج: نفس الأمر بـ`-O2` بدون `-g`."},
  {"h": "قراءة التحذير"},
  {"p": "التحذير بيقول الملف والسطر ونوع المشكلة. `unused variable` مش خطير، لكن `implicit declaration` و`format` بيكشفوا أخطاء حقيقية بتوقّع البرنامج."},
  {"tip": "اشتغل بـ`-Wall -Wextra` من أول سطر. أغلب أخطاء C بتبان في التحذيرات قبل ما تحصل."},
  {"warn": "التحسين بـ`-O2` بيغيّر توقيت وسلوك الكود اللي فيه سلوك غير معرّف. لو البرنامج بيشتغل في التطوير وبيكسر في الإنتاج، دوّر على سلوك غير معرّف."}
 ],
 "quiz": [
  {"q": "إيه فايدة -Wall؟", "o": ["بتشغّل تحذيرات شائعة", "بتسرّع التنفيذ", "بتصغّر الملف", "بتحذف الكود"], "a": 0, "why": "بتكشف مشاكل قبل التشغيل."},
  {"q": "إيه فايدة -g؟", "o": ["معلومات تصحيح لـgdb", "تحسين الأداء", "تحذيرات", "تشفير"], "a": 0, "why": "بتضيف رموز التصحيح."},
  {"q": "إيه اللي بيعمله -fsanitize=address؟", "o": ["بيكشف أخطاء الذاكرة", "بيحسّن الأداء", "بيقلل الحجم", "بيحذف التحذيرات"], "a": 0, "why": "أداة كشف أخطاء وقت التشغيل."}
 ]
},
{
 "id": 30, "phase": "الأدوات", "min": 13, "video": "",
 "title": "make: بناء المشروع بأمر واحد",
 "blocks": [
  {"p": "لما المشروع يبقى كذا ملف، كتابة أمر gcc طويل كل مرة بتبقى مزعجة. `make` بتشغّل الخطوات الناقصة بس."},
  {"h": "Makefile"},
  {"code": "CC = gcc\nCFLAGS = -Wall -Wextra -std=c17 -g\n\napp: main.o lesson.o\n\t$(CC) $(CFLAGS) main.o lesson.o -o app\n\nmain.o: main.c lesson.h\n\t$(CC) $(CFLAGS) -c main.c\n\nlesson.o: lesson.c lesson.h\n\t$(CC) $(CFLAGS) -c lesson.c\n\nclean:\n\trm -f *.o app", "file": "Makefile"},
  {"p": "المسافة قبل أوامر التنفيذ لازم تكون Tab مش مسافات. ده أشهر خطأ في الـMakefile."},
  {"h": "الاستخدام"},
  {"list": ["`make` بيبني الهدف الأول.", "`make clean` بيمسح الملفات الناتجة.", "`make app` بيبني هدف محدد.", "`make -j4` بيبني بالتوازي."]},
  {"h": "إزاي بتعرف إيه اللي محتاج بناء"},
  {"p": "`make` بتقارن وقت تعديل الملفات: لو `.c` أحدث من `.o`، بتعيد الترجمة. من غير ده، كل بناء بيعيد ترجمة كل حاجة."},
  {"h": "أهداف مساعدة"},
  {"code": "CC = gcc\nCFLAGS = -Wall -Wextra -std=c17\n\napp: main.c\n\t$(CC) $(CFLAGS) main.c -o app\n\nrun: app\n\t./app\n\nclean:\n\trm -f app\n\n.PHONY: run clean", "file": "Makefile"},
  {"p": "`.PHONY` بتقول لـmake إن الأهداف دي مش ملفات، فتنفذها دايماً. من غيرها، لو فيه ملف اسمه `clean`، الأمر مش هيتنفذ."},
  {"tip": "ابدأ بـMakefile بسيط، وزوده لما المشروع يكبر. حتى ٥ أسطر بيوفروا كتابة أمر طويل كل مرة."},
  {"warn": "متستخدمش مسافات في أول سطر الأوامر في Makefile. لازم Tab، وإلا make هترمي `missing separator`."}
 ],
 "quiz": [
  {"q": "إيه وظيفة make؟", "o": ["بتبني الأجزاء الناقصة بس", "بتشغّل البرنامج", "بتصحح الكود", "بتثبت المكتبات"], "a": 0, "why": "بتعتمد على وقت تعديل الملفات."},
  {"q": "إيه اللي لازم يبدأ بيه سطر الأوامر في Makefile؟", "o": ["Tab", "مسافتين", "شرطة", "أي حاجة"], "a": 0, "why": "المسافات بتعمل missing separator."},
  {"q": "إيه فايدة .PHONY؟", "o": ["بتنفذ الهدف دايماً مش كملف", "بتسرّع البناء", "بتخفي الأخطاء", "بتنسخ الملفات"], "a": 0, "why": "بتمنع التعارض مع ملف بنفس الاسم."}
 ]
}
]

EX = {
 26: {
  'brief': 'اطبع حجم int وdouble ومؤشر بـsizeof، واطبع INT_MAX وINT_MIN من limits.h، وبيّن في تعليق إن تجاوز INT_MAX سلوك غير معرّف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <limits.h>\n\n    int main(void) {\n        printf("int: %zu\\n", sizeof(int));\n        printf("double: %zu\\n", sizeof(double));\n        printf("pointer: %zu\\n", sizeof(void *));\n\n        printf("INT_MAX: %d\\n", INT_MAX);\n        printf("INT_MIN: %d\\n", INT_MIN);\n\n        /* تجاوز INT_MAX سلوك غير معرّف */\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه sizeof للتلاتة', 'js': "return /sizeof\\(int\\)/.test(code)&&/sizeof\\(double\\)/.test(code)&&/sizeof\\(void \\*\\)/.test(code);"},
    {'t': 'فيه limits.h وحدود', 'js': "return /#include <limits\\.h>/.test(code)&&/INT_MAX/.test(code)&&/INT_MIN/.test(code);"},
    {'t': 'فيه تعليق عن التجاوز', 'js': "return /سلوك غير معرّف/.test(code);"},
  ]},
 27: {
  'brief': 'استخدم #define لثابت وماكرو بتربيع بأقواس، واستخدم #if DEBUG لطباعة سطر، وحط حماية #ifndef في ملف رأس.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    #define MAX_LESSONS 50\n    #define SQUARE(x) ((x) * (x))\n    #define DEBUG 1\n\n    #ifndef COURSE_H\n    #define COURSE_H\n    #define APP_NAME "Beshoy Platform"\n    #endif\n\n    int main(void) {\n        printf("%d %d %s\\n", MAX_LESSONS, SQUARE(4), APP_NAME);\n\n    #if DEBUG\n        printf("وضع التطوير\\n");\n    #else\n        printf("وضع الإنتاج\\n");\n    #endif\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه ماكرو بأقواس', 'js': "return /#define SQUARE\\(x\\) \\(\\(x\\) \\* \\(x\\)\\)/.test(code);"},
    {'t': 'فيه #if DEBUG', 'js': "return /#if DEBUG/.test(code)&&/#endif/.test(code);"},
    {'t': 'فيه حماية #ifndef', 'js': "return /#ifndef COURSE_H/.test(code)&&/#define COURSE_H/.test(code);"},
  ]},
 28: {
  'brief': 'اعمل ملف رأس بحماية فيها typedef struct و تصريح دالة، وملف تنفيذ بيضم الرأس وبيعرف الدالة، وملف main بيضم الرأس ويستخدم الدالة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* lesson.h */\n    #ifndef LESSON_H\n    #define LESSON_H\n\n    typedef struct {\n        char title[32];\n        int minutes;\n    } Lesson;\n\n    int total_minutes(const Lesson *list, int count);\n\n    #endif\n\n    /* lesson.c */\n    #include "lesson.h"\n\n    int total_minutes(const Lesson *list, int count) {\n        int total = 0;\n        for (int i = 0; i < count; i++) {\n            total += list[i].minutes;\n        }\n        return total;\n    }\n\n    /* main.c */\n    #include <stdio.h>\n    #include "lesson.h"\n\n    int main(void) {\n        Lesson list[2] = {{"الدوال", 14}, {"الشروط", 9}};\n        printf("%d\\n", total_minutes(list, 2));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه رأس بحماية وتصريح', 'js': "return /#ifndef LESSON_H/.test(code)&&/int total_minutes\\(const Lesson \\*list, int count\\);/.test(code);"},
    {'t': 'فيه ملف تنفيذ بيضم الرأس', 'js': "return /#include \"lesson\\.h\"/.test(code)&&/for \\(int i = 0; i < count; i\\+\\+\\)/.test(code);"},
    {'t': 'فيه main بيستخدم الدالة', 'js': "return /total_minutes\\(list, 2\\)/.test(code);"},
  ]},
 29: {
  'brief': 'اكتب برنامج صغير سليم، وعلّق فوقه بأمر gcc الكامل بـ-Wall -Wextra -g -std=c17، وعلّق بأمر الإنتاج بـ-O2، وأضف تعليق عن -fsanitize=address.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* التطوير: gcc -Wall -Wextra -g -std=c17 app.c -o app */\n    /* الإنتاج: gcc -Wall -Wextra -O2 -std=c17 app.c -o app */\n    /* أخطاء الذاكرة: gcc -fsanitize=address -g app.c -o app */\n\n    #include <stdio.h>\n\n    int main(void) {\n        const char *name = "Beshoy";\n        printf("%s\\n", name);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه أمر بالتحذيرات', 'js': "return /-Wall -Wextra/.test(code);"},
    {'t': 'فيه -g و-std=c17', 'js': "return /-g/.test(code)&&/-std=c17/.test(code);"},
    {'t': 'فيه -fsanitize=address', 'js': "return /-fsanitize=address/.test(code);"},
  ]},
 30: {
  'brief': 'اكتب Makefile فيه متغيرات CC وCFLAGS، وهدف app بيربط ملفين، وقواعد .o للملفين، وهدف clean، و.PHONY.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    CC = gcc\n    CFLAGS = -Wall -Wextra -std=c17 -g\n\n    app: main.o lesson.o\n    \t$(CC) $(CFLAGS) main.o lesson.o -o app\n\n    main.o: main.c lesson.h\n    \t$(CC) $(CFLAGS) -c main.c\n\n    lesson.o: lesson.c lesson.h\n    \t$(CC) $(CFLAGS) -c lesson.c\n\n    clean:\n    \trm -f *.o app\n\n    .PHONY: clean\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه CC وCFLAGS', 'js': "return /CC = gcc/.test(code)&&/CFLAGS = -Wall/.test(code);"},
    {'t': 'فيه هدف app وقواعد .o', 'js': "return /app: main\\.o lesson\\.o/.test(code)&&/main\\.o: main\\.c/.test(code);"},
    {'t': 'فيه clean و.PHONY', 'js': "return /clean:/.test(code)&&/\\.PHONY: clean/.test(code);"},
  ]},
}
