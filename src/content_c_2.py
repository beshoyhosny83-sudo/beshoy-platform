# -*- coding: utf-8 -*-
# كورس C — الدروس 11 إلى 20

LESSONS = [
{
 "id": 11, "phase": "الدوال والمؤشرات", "min": 13, "video": "",
 "title": "الدوال: تقسيم البرنامج",
 "blocks": [
  {"p": "الدالة في C بتعلن قبل الاستخدام: نوع الإرجاع، الاسم، وأنواع المعاملات. والمترجم بيفحص الأنواع، فالأخطاء بتظهر بدري."},
  {"h": "التعريف"},
  {"code": "#include <stdio.h>\n\nint add(int a, int b) {\n    return a + b;\n}\n\nint main(void) {\n    printf(\"%d\\n\", add(2, 3));\n    return 0;\n}", "file": "add.c"},
  {"h": "دالة بدون إرجاع"},
  {"code": "#include <stdio.h>\n\nvoid print_line(int count) {\n    for (int i = 0; i < count; i++) {\n        printf(\"-\");\n    }\n    printf(\"\\n\");\n}\n\nint main(void) {\n    print_line(5);\n    return 0;\n}", "file": "void.c"},
  {"p": "`void` معناها مفيش قيمة راجعة. الدالة اللي بتطبع أو بتعدّل حاجة بتستخدم `void`، واللي بتحسب قيمة بترجع نوعها."},
  {"h": "الإعلان المسبق"},
  {"code": "#include <stdio.h>\n\nint add(int a, int b);   /* إعلان */\n\nint main(void) {\n    printf(\"%d\\n\", add(1, 2));\n    return 0;\n}\n\nint add(int a, int b) {  /* تعريف */\n    return a + b;\n}", "file": "proto.c"},
  {"p": "لو الدالة معرّفة بعد `main`، لازم إعلانها قبلها. الإعلان بيقول للمترجم شكل الدالة، والتعريف بيحط الجسم."},
  {"h": "التمرير بالقيمة"},
  {"code": "#include <stdio.h>\n\nvoid bump(int x) {\n    x = x + 1;\n}\n\nint main(void) {\n    int value = 5;\n    bump(value);\n    printf(\"%d\\n\", value);   /* 5 */\n    return 0;\n}", "file": "byvalue.c"},
  {"p": "C بتمرر نسخة من القيمة. تعديل النسخة جوه الدالة ما بيأثرش على الأصل. عشان تعدّل الأصل، لازم تمرر عنوانه (مؤشر)."},
  {"tip": "خلي الدوال صغيرة وباسم واضح. الدالة اللي بترجع قيمة بتحسب، واللي بترجع `void` بتنفذ تأثير."},
  {"warn": "الدالة اللي نوع إرجاعها `int` وبتنسى `return` بترجع قيمة غير معرّفة. استخدم `-Wall` عشان المترجم ينبّهك."}
 ],
 "quiz": [
  {"q": "إيه معنى void في تعريف دالة؟", "o": ["مفيش قيمة راجعة", "بترجع صفر", "بتاخد أي نوع", "دالة عامة"], "a": 0, "why": "void معناها بدون إرجاع."},
  {"q": "إيه فايدة الإعلان المسبق؟", "o": ["بيعرف المترجم شكل الدالة قبل استخدامها", "بيسرّع التنفيذ", "بينسخ الدالة", "بيحجز ذاكرة"], "a": 0, "why": "المترجم محتاج يعرف التوقيع."},
  {"q": "إيه اللي بيحصل للقيمة الممررة للدالة؟", "o": ["بتتمرر نسخة منها", "بتتمرر بالعنوان دايماً", "بتتحول لنص", "بتتحفظ عالمياً"], "a": 0, "why": "التمرير بالقيمة بينسخ."}
 ]
},
{
 "id": 12, "phase": "الدوال والمؤشرات", "min": 13, "video": "",
 "title": "العناوين و& و*",
 "blocks": [
  {"p": "كل متغير ليه عنوان في الذاكرة. `&` بتجيب العنوان، و`*` بتقرا القيمة الموجودة في العنوان. ده أساس المؤشرات."},
  {"h": "العنوان"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int value = 42;\n    int *ptr = &value;\n\n    printf(\"القيمة: %d\\n\", value);\n    printf(\"العنوان: %p\\n\", (void *)ptr);\n    printf(\"من خلال المؤشر: %d\\n\", *ptr);\n\n    return 0;\n}", "file": "pointer.c"},
  {"h": "التعديل من خلال المؤشر"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int value = 42;\n    int *ptr = &value;\n\n    *ptr = 99;\n    printf(\"%d\\n\", value);   /* 99 */\n    return 0;\n}", "file": "write_ptr.c"},
  {"h": "التعديل في دالة"},
  {"code": "#include <stdio.h>\n\nvoid bump(int *x) {\n    *x = *x + 1;\n}\n\nint main(void) {\n    int value = 5;\n    bump(&value);\n    printf(\"%d\\n\", value);   /* 6 */\n    return 0;\n}", "file": "byref.c"},
  {"p": "لما تحتاج دالة تعدّل متغير من المتصل، مرر عنوانه. ده النمط الأساسي في C بدل الإرجاع المتعدد."},
  {"h": "مؤشر فاضي"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int *ptr = NULL;\n\n    if (ptr != NULL) {\n        printf(\"%d\\n\", *ptr);\n    } else {\n        printf(\"المؤشر فاضي\\n\");\n    }\n\n    return 0;\n}", "file": "null.c"},
  {"p": "المؤشر غير المهيأ أو الفاضي لو اتعمله dereference بيكسر البرنامج. افحص `NULL` قبل القراءة من أي مؤشر ممكن يكون فاضي."},
  {"tip": "اقرا `int *ptr = &value;` كده: ptr مؤشر على int، ومحتواه عنوان value. الاسم بيمشي مع النوع مش مع النجمة."},
  {"warn": "متحاولش تقرا من مؤشر غير مهيأ. `int *p; *p = 5;` بيكتب في مكان عشوائي في الذاكرة، وممكن يوقّع البرنامج أو يخرّب بيانات."}
 ],
 "quiz": [
  {"q": "إيه اللي بتجيبه &؟", "o": ["عنوان المتغير", "قيمته", "نوعه", "حجمه"], "a": 0, "why": "& بتاخد العنوان في الذاكرة."},
  {"q": "إيه اللي بتعمله * على مؤشر؟", "o": ["بتقرا القيمة في العنوان", "بتجيب العنوان", "بتحذف المؤشر", "بتنسخ"], "a": 0, "why": "dereference بيوصل للقيمة."},
  {"q": "إزاي دالة تعدّل متغير المتصل؟", "o": ["بتمرير عنوانه", "بتمرير قيمته", "بمتغير عام", "مش ممكن"], "a": 0, "why": "التمرير بالعنوان بيسمح بالتعديل."}
 ]
},
{
 "id": 13, "phase": "الدوال والمؤشرات", "min": 13, "video": "",
 "title": "المؤشرات والمصفوفات",
 "blocks": [
  {"p": "اسم المصفوفة في C بيتحول لعنوان أول عنصر. يعني `scores` و`&scores[0]` نفس العنوان، والوصول بالفهرس هو حساب على المؤشر."},
  {"h": "العنوان"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n    int *ptr = scores;   /* نفس &scores[0] */\n\n    printf(\"%d\\n\", *ptr);\n    printf(\"%d\\n\", *(ptr + 1));\n    printf(\"%d\\n\", scores[2]);\n\n    return 0;\n}", "file": "array_ptr.c"},
  {"h": "حساب المؤشر"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n\n    for (int i = 0; i < 3; i++) {\n        printf(\"%d\\n\", *(scores + i));\n    }\n\n    return 0;\n}", "file": "walk.c"},
  {"p": "`scores + i` بتحرك المؤشر بعدد عناصر مش بايتات. المترجم بيضرب في حجم النوع، فالحركة صح مهما كان حجم `int`."},
  {"h": "دالة على مصفوفة"},
  {"code": "#include <stdio.h>\n\nint sum(int *values, int count) {\n    int total = 0;\n    for (int i = 0; i < count; i++) {\n        total += values[i];\n    }\n    return total;\n}\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n    printf(\"%d\\n\", sum(scores, 3));\n    return 0;\n}", "file": "sum_array.c"},
  {"p": "المصفوفة بتتمرر كعنوان، فالدالة ما بتعرفش حجمها. لازم تمرر العدد كمعامل منفصل. ده سبب وجود `count` في كل دالة بتشتغل على مصفوفة."},
  {"h": "الحدود"},
  {"p": "المؤشر مش عارف حدود المصفوفة. `*(scores + 5)` في مصفوفة ٣ عناصر بيقرا ذاكرة مش بتاعته، ومفيش أي تحذير."},
  {"tip": "استخدم الفهرس `values[i]` في الكود العادي لأنه أوضح. استخدم حساب المؤشر لما تحتاج تمر بخطوة أو تتحرك داخل نص."},
  {"warn": "`sizeof(array)` جوه دالة بترجع حجم المؤشر مش المصفوفة. احسب العدد في مكان التعريف ومرره كمعامل."}
 ],
 "quiz": [
  {"q": "إيه اللي بيمثله اسم المصفوفة؟", "o": ["عنوان أول عنصر", "حجم المصفوفة", "قيمة أول عنصر", "عدد العناصر"], "a": 0, "why": "اسم المصفوفة بيتحول لعنوان."},
  {"q": "إيه معنى ptr + 1 لمؤشر int؟", "o": ["العنصر التالي", "بايت واحد بعد", "قيمة أكبر بواحد", "عنوان عشوائي"], "a": 0, "why": "حساب المؤشر بيتحرك بعدد عناصر."},
  {"q": "ليه نمرر العدد مع المصفوفة للدالة؟", "o": ["لأن الدالة مش عارفة الحجم", "لأن المصفوفة بتنسخ", "لتحسين الأداء", "لأن المؤشر فاضي"], "a": 0, "why": "المصفوفة بتتمرر كعنوان بدون حجم."}
 ]
},
{
 "id": 14, "phase": "الدوال والمؤشرات", "min": 13, "video": "",
 "title": "النصوص كمؤشرات",
 "blocks": [
  {"p": "النص في C مؤشر على أول حرف، بينتهي بـ`\\0`. الفرق بين `char name[]` و`const char *name` مهم جداً."},
  {"h": "مصفوفة حروف"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    char name[] = \"Beshoy\";\n    name[0] = 'b';\n    printf(\"%s\\n\", name);\n    return 0;\n}", "file": "mutable.c"},
  {"p": "`char name[]` بتحجز مصفوفة وتنسخ فيها النص، فتقدر تعدّل الحروف."},
  {"h": "مؤشر على نص ثابت"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    const char *name = \"Beshoy\";\n    printf(\"%s\\n\", name);\n    /* name[0] = 'b';  ← سلوك غير معرّف */\n    return 0;\n}", "file": "literal.c"},
  {"p": "النص الحرفي بيتخزن في ذاكرة للقراءة فقط. تعديله بيكسر البرنامج. عشان كده بنكتب `const char *` عشان المترجم يمنع التعديل."},
  {"h": "المرور على النص"},
  {"code": "#include <stdio.h>\n\nint count_letters(const char *text) {\n    int count = 0;\n    while (text[count] != '\\0') {\n        count++;\n    }\n    return count;\n}\n\nint main(void) {\n    printf(\"%d\\n\", count_letters(\"Beshoy\"));\n    return 0;\n}", "file": "count.c"},
  {"h": "نسخ النص"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    char buffer[16];\n    const char *source = \"Beshoy\";\n\n    strncpy(buffer, source, sizeof(buffer) - 1);\n    buffer[sizeof(buffer) - 1] = '\\0';\n\n    printf(\"%s\\n\", buffer);\n    return 0;\n}", "file": "copy.c"},
  {"p": "`strncpy` بتنسخ لحد الحجم، لكنها مش بتضمن إن النص منتهي بـ`\\0` لو المصدر أطول. لازم تحط الحرف الأخير بنفسك."},
  {"tip": "استخدم `const char *` لأي نص مش هتعدّله. ده بيوضح النية ويمنع أخطاء التعديل بالغلط."},
  {"warn": "مقارنة `char *` بـ`==` بتقارن العناوين. `strcmp` هي اللي بتقارن المحتوى."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين char name[] وconst char *name؟", "o": ["الأولى قابلة للتعديل والتانية على نص ثابت", "مفيش فرق", "التانية أسرع", "الأولى للقراءة بس"], "a": 0, "why": "المصفوفة بتنسخ، والمؤشر بيشاور على ثابت."},
  {"q": "إيه اللي بيوقف المرور على نص؟", "o": ["الحرف \\0", "طول النص", "المسافة", "آخر فهرس"], "a": 0, "why": "نهاية النص هي حرف الصفر."},
  {"q": "إيه اللي لازم تعمله بعد strncpy؟", "o": ["تضمن إنتهاء النص بـ\\0", "تحذف المصدر", "تعمل free", "تطبع"], "a": 0, "why": "strncpy مش بتضمن النهاية."}
 ]
},
{
 "id": 15, "phase": "الدوال والمؤشرات", "min": 13, "video": "",
 "title": "مؤشرات لدوال ومصفوفات مؤشرات",
 "blocks": [
  {"p": "في C تقدر تخزن دالة في مؤشر وتناديها من خلاله. ده أساس جداول الأوامر والمكتبات اللي بتاخد دالة كمعامل."},
  {"h": "مؤشر دالة"},
  {"code": "#include <stdio.h>\n\nint add(int a, int b) { return a + b; }\nint mul(int a, int b) { return a * b; }\n\nint main(void) {\n    int (*op)(int, int) = add;\n\n    printf(\"%d\\n\", op(2, 3));\n    op = mul;\n    printf(\"%d\\n\", op(2, 3));\n\n    return 0;\n}", "file": "fnptr.c"},
  {"h": "دالة كمعامل"},
  {"code": "#include <stdio.h>\n\nint apply(int (*fn)(int, int), int a, int b) {\n    return fn(a, b);\n}\n\nint add(int a, int b) { return a + b; }\n\nint main(void) {\n    printf(\"%d\\n\", apply(add, 4, 5));\n    return 0;\n}", "file": "callback.c"},
  {"h": "مصفوفة نصوص"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    const char *names[3] = {\"HTML\", \"CSS\", \"JS\"};\n\n    for (int i = 0; i < 3; i++) {\n        printf(\"%s\\n\", names[i]);\n    }\n\n    return 0;\n}", "file": "str_array.c"},
  {"p": "`const char *names[3]` مصفوفة من ٣ مؤشرات، كل واحد بيشاور على نص. دي الطريقة المعتادة لتخزين قايمة نصوص في C."},
  {"h": "جدول أوامر"},
  {"code": "#include <stdio.h>\n\nvoid start(void) { printf(\"بدأ\\n\"); }\nvoid stop(void) { printf(\"وقف\\n\"); }\n\nint main(void) {\n    void (*commands[2])(void) = {start, stop};\n\n    commands[0]();\n    commands[1]();\n\n    return 0;\n}", "file": "commands.c"},
  {"tip": "مؤشر الدالة بيسمح بسلوك متغير من غير شروط كتير. جدول دوال أوضح من سلسلة `if` طويلة."},
  {"warn": "الأنواع لازم تطابق بالظبط. مؤشر لدالة بترجع `int` مش هينفع مع دالة بترجع `void`، والمترجم هينبّهك بـ`-Wall`."}
 ],
 "quiz": [
  {"q": "إزاي تنادي دالة من مؤشر؟", "o": ["op(2, 3) زي الدالة العادية", "op* (2,3)", "call op", "op->run()"], "a": 0, "why": "المؤشر بيتنادى زي الدالة."},
  {"q": "إيه فايدة جدول دوال؟", "o": ["اختيار السلوك من غير شروط كتير", "تسريع التنفيذ", "تقليل الذاكرة", "منع الأخطاء"], "a": 0, "why": "بتختار الدالة بالفهرس."},
  {"q": "إيه نوع const char *names[3]؟", "o": ["مصفوفة مؤشرات على نصوص", "مصفوفة حروف", "مؤشر على مصفوفة", "نص واحد"], "a": 0, "why": "كل عنصر مؤشر على نص."}
 ]
},
{
 "id": 16, "phase": "البنى", "min": 13, "video": "",
 "title": "struct: نوع بيجمع حقول",
 "blocks": [
  {"p": "`struct` بتعرّف نوع جديد فيه حقول من أنواع مختلفة. دي أقرب حاجة في C لسجل بيانات: طالب، درس، نقطة."},
  {"h": "التعريف"},
  {"code": "#include <stdio.h>\n\nstruct Lesson {\n    char title[32];\n    int minutes;\n    int done;\n};\n\nint main(void) {\n    struct Lesson lesson = {\"الدوال\", 14, 0};\n\n    printf(\"%s (%d دقيقة)\\n\", lesson.title, lesson.minutes);\n    lesson.done = 1;\n    printf(\"خلص: %d\\n\", lesson.done);\n\n    return 0;\n}", "file": "struct.c"},
  {"h": "نسخ البنية"},
  {"code": "#include <stdio.h>\n\nstruct Point { int x; int y; };\n\nint main(void) {\n    struct Point a = {1, 2};\n    struct Point b = a;   /* نسخة كاملة */\n\n    b.x = 10;\n    printf(\"%d %d\\n\", a.x, b.x);\n\n    return 0;\n}", "file": "copy_struct.c"},
  {"p": "إسناد بنية لبنية بينسخ كل الحقول. عكس المصفوفة اللي بتتحول لمؤشر. ده فرق مهم بين الاتنين."},
  {"h": "تمرير للدوال"},
  {"code": "#include <stdio.h>\n\nstruct Lesson { char title[32]; int minutes; };\n\nint total(struct Lesson a, struct Lesson b) {\n    return a.minutes + b.minutes;\n}\n\nint main(void) {\n    struct Lesson x = {\"الدوال\", 14};\n    struct Lesson y = {\"الشروط\", 9};\n    printf(\"%d\\n\", total(x, y));\n    return 0;\n}", "file": "struct_fn.c"},
  {"h": "مؤشر على بنية"},
  {"code": "#include <stdio.h>\n\nstruct Lesson { char title[32]; int minutes; };\n\nvoid extend(struct Lesson *l, int extra) {\n    l->minutes += extra;\n}\n\nint main(void) {\n    struct Lesson lesson = {\"الدوال\", 14};\n    extend(&lesson, 3);\n    printf(\"%d\\n\", lesson.minutes);\n    return 0;\n}", "file": "struct_ptr.c"},
  {"p": "`l->minutes` اختصار لـ`(*l).minutes`. لما تمرر بنية كبيرة، المؤشر أسرع من النسخ، وبيسمح بالتعديل."},
  {"tip": "مرر البنية بـمؤشر لو كبيرة أو لو الدالة هتعدّلها، وبالقيمة لو صغيرة والدالة بتقرا بس."},
  {"warn": "البنية اللي فيها مصفوفة حروف مش بتقبل الإسناد المباشر لنص بعد التعريف. استخدم `strcpy` أو `snprintf`."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين نسخ بنية ونسخ مصفوفة؟", "o": ["البنية بتنسخ كل الحقول والمصفوفة بتتحول لمؤشر", "مفيش فرق", "المصفوفة أسرع", "البنية بتشارك"], "a": 0, "why": "الإسناد في البنية بينسخ المحتوى."},
  {"q": "إيه معنى l->minutes؟", "o": ["(*l).minutes", "l.minutes", "l[minutes]", "*l.minutes"], "a": 0, "why": "اختصار للوصول عبر مؤشر."},
  {"q": "إمتى نمرر مؤشر للبنية؟", "o": ["لو كبيرة أو هتتعدل", "دايماً", "لو صغيرة بس", "مش بنمررها"], "a": 0, "why": "المؤشر بيوفر النسخ ويسمح بالتعديل."}
 ]
},
{
 "id": 17, "phase": "البنى", "min": 12, "video": "",
 "title": "typedef وتهيئة البنى",
 "blocks": [
  {"p": "`typedef` بتديك اسم قصير للنوع، فالبنية تبقى `Lesson` بدل `struct Lesson` في كل مكان."},
  {"h": "typedef"},
  {"code": "#include <stdio.h>\n\ntypedef struct {\n    char title[32];\n    int minutes;\n} Lesson;\n\nint main(void) {\n    Lesson lesson = {\"الدوال\", 14};\n    printf(\"%s %d\\n\", lesson.title, lesson.minutes);\n    return 0;\n}", "file": "typedef.c"},
  {"h": "التهيئة بأسماء الحقول"},
  {"code": "#include <stdio.h>\n\ntypedef struct {\n    char title[32];\n    int minutes;\n    int done;\n} Lesson;\n\nint main(void) {\n    Lesson lesson = {.title = \"الدوال\", .minutes = 14};\n\n    printf(\"%s %d %d\\n\", lesson.title, lesson.minutes, lesson.done);\n    return 0;\n}", "file": "designated.c"},
  {"p": "التهيئة بأسماء الحقول بتوضح المقصود، وبتملأ الباقي بأصفار تلقائياً. لو ترتيب الحقول اتغير في التعريف، الكود بيفضل صح."},
  {"h": "مصفوفة بنى"},
  {"code": "#include <stdio.h>\n\ntypedef struct {\n    char title[32];\n    int minutes;\n} Lesson;\n\nint main(void) {\n    Lesson lessons[2] = {\n        {\"الدوال\", 14},\n        {\"الشروط\", 9},\n    };\n\n    for (int i = 0; i < 2; i++) {\n        printf(\"%s: %d\\n\", lessons[i].title, lessons[i].minutes);\n    }\n\n    return 0;\n}", "file": "struct_array.c"},
  {"h": "بنية جوه بنية"},
  {"code": "#include <stdio.h>\n\ntypedef struct { int x; int y; } Point;\n\ntypedef struct {\n    Point start;\n    Point end;\n} Line;\n\nint main(void) {\n    Line line = {{0, 0}, {3, 4}};\n    printf(\"%d %d\\n\", line.end.x, line.end.y);\n    return 0;\n}", "file": "nested_struct.c"},
  {"tip": "استخدم `typedef struct { ... } Name;` في الكود الجديد. أقصر وأوضح، وبيخلي أسماء الأنواع زي باقي الأنواع."},
  {"warn": "`typedef` مش بيعمل نوع جديد فعلياً، هو اسم بديل. المترجم لسه بيفحص الأنواع زي ما هي."}
 ],
 "quiz": [
  {"q": "إيه فايدة typedef؟", "o": ["اسم قصير للنوع", "نسخ البنية", "حجز ذاكرة", "تحويل النوع"], "a": 0, "why": "بيدي اسم بديل للنوع."},
  {"q": "إيه فايدة التهيئة بأسماء الحقول؟", "o": ["توضيح المقصود وملء الباقي بأصفار", "أسرع", "بتنسخ", "بتتحقق من النوع"], "a": 0, "why": "بتقلل الأخطاء عند تغيير الترتيب."},
  {"q": "إزاي توصل لحقل جوه بنية جوه بنية؟", "o": ["line.end.x", "line->end", "line[end][x]", "line.end->x"], "a": 0, "why": "نقطة لكل مستوى."}
 ]
},
{
 "id": 18, "phase": "البنى", "min": 12, "video": "",
 "title": "enum وunion",
 "blocks": [
  {"p": "`enum` بتعرّف مجموعة قيم مسماة لخيار واحد، و`union` بتخلي أكتر من نوع يشاركوا نفس المكان في الذاكرة."},
  {"h": "enum"},
  {"code": "#include <stdio.h>\n\ntypedef enum { PENDING, ACTIVE, DONE } Status;\n\nint main(void) {\n    Status s = ACTIVE;\n\n    if (s == ACTIVE) {\n        printf(\"شغال\\n\");\n    }\n\n    printf(\"%d\\n\", DONE);   /* 2 */\n    return 0;\n}", "file": "enum.c"},
  {"p": "قيم الـenum أعداد صحيحة تبدأ من صفر. الأسماء بتخلي الكود مقروء، والمترجم بيمنع خلطها بأرقام عادية في التحذيرات."},
  {"h": "قيم صريحة"},
  {"code": "#include <stdio.h>\n\ntypedef enum { OK = 200, NOT_FOUND = 404, ERROR = 500 } HttpCode;\n\nint main(void) {\n    HttpCode code = NOT_FOUND;\n    printf(\"%d\\n\", code);\n    return 0;\n}", "file": "enum_values.c"},
  {"h": "switch على enum"},
  {"code": "#include <stdio.h>\n\ntypedef enum { PENDING, ACTIVE, DONE } Status;\n\nconst char *label(Status s) {\n    switch (s) {\n        case PENDING: return \"منتظر\";\n        case ACTIVE:  return \"شغال\";\n        case DONE:    return \"خلص\";\n    }\n    return \"غير معروف\";\n}\n\nint main(void) {\n    printf(\"%s\\n\", label(DONE));\n    return 0;\n}", "file": "enum_switch.c"},
  {"h": "union"},
  {"code": "#include <stdio.h>\n\ntypedef union {\n    int as_int;\n    float as_float;\n} Number;\n\nint main(void) {\n    Number n;\n    n.as_int = 42;\n    printf(\"%d\\n\", n.as_int);\n    return 0;\n}", "file": "union.c"},
  {"p": "`union` بتاخد أكبر حجم بين أعضائها، وكل الأعضاء بيشاركوا نفس المكان. مفيدة في توفير الذاكرة أو تفسير نفس البايتات بأكتر من نوع، لكن لازم تعرف أي عضو فعّال."},
  {"tip": "استخدم `enum` لأي حالة ليها مجموعة قيم محددة: حالة طلب، نوع مستخدم، حالة درس. أوضح بكتير من أرقام سحرية."},
  {"warn": "قراءة عضو في `union` غير اللي كتبته بيعطي نتيجة غير معرّفة عملياً. لازم تتبع أي عضو اتكتب."}
 ],
 "quiz": [
  {"q": "إيه أول قيمة في enum افتراضياً؟", "o": ["0", "1", "-1", "حسب الترتيب"], "a": 0, "why": "القيم بتبدأ من صفر."},
  {"q": "إيه الفرق بين struct وunion؟", "o": ["struct كل حقل ليه مكان وunion بيشاركوا نفس المكان", "مفيش فرق", "union أسرع", "struct للأنواع البسيطة"], "a": 0, "why": "الـunion بيشارك الذاكرة."},
  {"q": "إمتى نستخدم enum؟", "o": ["لحالة ليها قيم محددة", "لتخزين نص", "لحساب رياضي", "للملفات"], "a": 0, "why": "بيسمي القيم ويوضح المعنى."}
 ]
},
{
 "id": 19, "phase": "البنى", "min": 13, "video": "",
 "title": "قراءة وكتابة الملفات",
 "blocks": [
  {"p": "التعامل مع الملفات في C بـ`FILE *`: تفتح، تقرا أو تكتب، وتقفل. نسيان الإغلاق بيضيع بيانات في المخزن المؤقت."},
  {"h": "الكتابة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    FILE *f = fopen(\"out.txt\", \"w\");\n    if (f == NULL) {\n        printf(\"مش قادر أفتح الملف\\n\");\n        return 1;\n    }\n\n    fprintf(f, \"السطر الأول\\n\");\n    fclose(f);\n    return 0;\n}", "file": "write.c"},
  {"h": "القراءة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    char line[128];\n    FILE *f = fopen(\"out.txt\", \"r\");\n\n    if (f == NULL) {\n        printf(\"الملف مش موجود\\n\");\n        return 1;\n    }\n\n    while (fgets(line, sizeof(line), f) != NULL) {\n        printf(\"%s\", line);\n    }\n\n    fclose(f);\n    return 0;\n}", "file": "read.c"},
  {"p": "`fgets` بتقرا سطر بحد أقصى للحجم. أأمن من `gets` اللي مش بتعرف الحد. وبترجع `NULL` عند نهاية الملف."},
  {"h": "الإضافة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    FILE *f = fopen(\"out.txt\", \"a\");\n    if (f == NULL) {\n        return 1;\n    }\n\n    fprintf(f, \"سطر جديد\\n\");\n    fclose(f);\n    return 0;\n}", "file": "append.c"},
  {"h": "الفحص"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    FILE *f = fopen(\"out.txt\", \"r\");\n    if (f == NULL) {\n        perror(\"fopen\");\n        return 1;\n    }\n\n    fclose(f);\n    return 0;\n}", "file": "perror.c"},
  {"p": "`perror` بتطبع رسالة النظام مع سبب فشل الفتح. أفضل من رسالة عامة، لأنها بتقول لو المشكلة صلاحيات أو ملف مش موجود."},
  {"tip": "دايماً افحص `fopen` ورجّع خطأ لو فشل. الملف ممكن يكون مقفول أو محتاج صلاحيات، والبرنامج لازم يتعامل مع الحالة دي."},
  {"warn": "من غير `fclose` البيانات ممكن متتكتبش على القرص، والملف بيفضل مقفول لحد نهاية البرنامج. الإغلاق جزء من العملية مش زيادة."}
 ],
 "quiz": [
  {"q": "إيه نوع مؤشر الملف؟", "o": ["FILE *", "int *", "char *", "void *"], "a": 0, "why": "FILE * هو نوع مؤشر الملف."},
  {"q": "إيه اللي بترجعه fgets عند نهاية الملف؟", "o": ["NULL", "0", "نص فاضي", "EOF"], "a": 0, "why": "NULL بيعني مفيش قراءة."},
  {"q": "إيه فايدة fclose؟", "o": ["بتكتب البيانات المخزنة وتقفل الملف", "بتحذف الملف", "بتعيد القراءة", "بتنسخه"], "a": 0, "why": "الإغلاق بيفرّغ المخزن المؤقت."}
 ]
},
{
 "id": 20, "phase": "البنى", "min": 14, "video": "",
 "title": "مشروع صغير: سجل دروس بسيط",
 "blocks": [
  {"p": "المشروع ده بيجمع البنى والمصفوفات والدوال: نخزن دروس، نضيف، نطبع، ونحسب الإجمالي."},
  {"h": "الأنواع"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\n#define MAX_LESSONS 10\n\ntypedef struct {\n    char title[32];\n    int minutes;\n    int done;\n} Lesson;", "file": "course.h"},
  {"h": "الإضافة"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\n#define MAX_LESSONS 10\n\ntypedef struct {\n    char title[32];\n    int minutes;\n    int done;\n} Lesson;\n\nint add_lesson(Lesson *list, int *count, const char *title, int minutes) {\n    if (*count >= MAX_LESSONS) {\n        return 0;\n    }\n\n    snprintf(list[*count].title, sizeof(list[*count].title), \"%s\", title);\n    list[*count].minutes = minutes;\n    list[*count].done = 0;\n    (*count)++;\n    return 1;\n}", "file": "course.c"},
  {"h": "العرض"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\n#define MAX_LESSONS 10\n\ntypedef struct {\n    char title[32];\n    int minutes;\n    int done;\n} Lesson;\n\nvoid print_all(const Lesson *list, int count) {\n    for (int i = 0; i < count; i++) {\n        printf(\"%d. %s — %d دقيقة %s\\n\",\n               i + 1,\n               list[i].title,\n               list[i].minutes,\n               list[i].done ? \"✓\" : \"\");\n    }\n}", "file": "course.c"},
  {"h": "الإجمالي"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\n#define MAX_LESSONS 10\n\ntypedef struct {\n    char title[32];\n    int minutes;\n    int done;\n} Lesson;\n\nint total_minutes(const Lesson *list, int count) {\n    int total = 0;\n    for (int i = 0; i < count; i++) {\n        total += list[i].minutes;\n    }\n    return total;\n}", "file": "course.c"},
  {"h": "الاستخدام"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\n#define MAX_LESSONS 10\n\ntypedef struct {\n    char title[32];\n    int minutes;\n    int done;\n} Lesson;\n\nint add_lesson(Lesson *list, int *count, const char *title, int minutes);\nint total_minutes(const Lesson *list, int count);\nvoid print_all(const Lesson *list, int count);\n\nint main(void) {\n    Lesson list[MAX_LESSONS];\n    int count = 0;\n\n    add_lesson(list, &count, \"المتغيرات\", 12);\n    add_lesson(list, &count, \"الشروط\", 13);\n\n    list[0].done = 1;\n\n    print_all(list, count);\n    printf(\"الإجمالي: %d دقيقة\\n\", total_minutes(list, count));\n\n    return 0;\n}", "file": "main.c"},
  {"p": "الدوال بتاخد مؤشر على المصفوفة ومؤشر على العدد. كده الإضافة بتعدّل الاثنين، والعدد بيفضل صح مع أي عملية."},
  {"tip": "خلي الحد الأقصى ثابت باسم `#define` في مكان واحد. أي زيادة في العدد بتتعدل في سطر واحد."},
  {"warn": "من غير فحص `*count >= MAX_LESSONS`، الإضافة بيكتب بره المصفوفة وبيخرّب ذاكرة تانية بدون أي رسالة."}
 ],
 "quiz": [
  {"q": "ليه بنمرر مؤشر على العدد؟", "o": ["عشان الدالة تعدّله", "لأنه أسرع", "لأنه ثابت", "لأن المصفوفة مش بتتمرر"], "a": 0, "why": "التعديل محتاج عنوان."},
  {"q": "إيه فايدة #define للحد الأقصى؟", "o": ["قيمة في مكان واحد", "بتسرّع التنفيذ", "بتقلل الذاكرة", "بتنسخ المصفوفة"], "a": 0, "why": "سهولة التعديل والاتساق."},
  {"q": "إيه اللي يحصل لو تجاوزنا الحد؟", "o": ["كتابة خارج المصفوفة", "خطأ في الترجمة", "بيقفل البرنامج", "بيتمسح العنصر"], "a": 0, "why": "C مش بتفحص الحدود."}
 ]
}
]

EX = {
 11: {
  'brief': 'اكتب دالة add بترجع مجموع عددين، ودالة print_line بترجع void وبتطبع شرطات، واستخدم الاتنين في main.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int add(int a, int b) {\n        return a + b;\n    }\n\n    void print_line(int count) {\n        for (int i = 0; i < count; i++) {\n            printf("-");\n        }\n        printf("\\n");\n    }\n\n    int main(void) {\n        print_line(5);\n        printf("%d\\n", add(2, 3));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة بترجع int', 'js': "return /int add\\(int a, int b\\)/.test(code)&&/return a \\+ b;/.test(code);"},
    {'t': 'فيه دالة void', 'js': "return /void print_line\\(int count\\)/.test(code);"},
    {'t': 'النداء من main', 'js': "return /print_line\\(5\\)/.test(code)&&/add\\(2, 3\\)/.test(code);"},
  ]},
 12: {
  'brief': 'اعمل متغير ومؤشر عليه، اطبع القيمة والعنوان، عدّل القيمة من خلال المؤشر، واستخدم مؤشر NULL مع فحص قبل القراءة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int value = 42;\n        int *ptr = &value;\n\n        printf("%d\\n", *ptr);\n        printf("%p\\n", (void *)ptr);\n\n        *ptr = 99;\n        printf("%d\\n", value);\n\n        int *empty = NULL;\n        if (empty != NULL) {\n            printf("%d\\n", *empty);\n        } else {\n            printf("المؤشر فاضي\\n");\n        }\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مؤشر على متغير', 'js': "return /int \\*ptr = &value;/.test(code);"},
    {'t': 'فيه تعديل من خلال المؤشر', 'js': "return /\\*ptr = 99;/.test(code);"},
    {'t': 'فيه NULL مع فحص', 'js': "return /int \\*empty = NULL;/.test(code)&&/empty != NULL/.test(code);"},
  ]},
 13: {
  'brief': 'اعمل مصفوفة ومؤشر على أول عنصر، اطبع العنصر الأول والتاني بحساب المؤشر، واكتب دالة sum بتاخد مؤشر وعدد وبترجع المجموع.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int sum(int *values, int count) {\n        int total = 0;\n        for (int i = 0; i < count; i++) {\n            total += values[i];\n        }\n        return total;\n    }\n\n    int main(void) {\n        int scores[3] = {70, 95, 80};\n        int *ptr = scores;\n\n        printf("%d\\n", *ptr);\n        printf("%d\\n", *(ptr + 1));\n        printf("%d\\n", sum(scores, 3));\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مؤشر على المصفوفة', 'js': "return /int \\*ptr = scores;/.test(code);"},
    {'t': 'فيه حساب مؤشر', 'js': "return /\\*\\(ptr \\+ 1\\)/.test(code);"},
    {'t': 'فيه دالة باخد مؤشر وعدد', 'js': "return /int sum\\(int \\*values, int count\\)/.test(code);"},
  ]},
 14: {
  'brief': 'اكتب دالة count_letters بتاخد const char * وبترجع عدد الحروف قبل \\0، واستخدمها على نص، واعمل مصفوفة حروف قابلة للتعديل وعدّل أول حرف.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int count_letters(const char *text) {\n        int count = 0;\n        while (text[count] != \'\\0\') {\n            count++;\n        }\n        return count;\n    }\n\n    int main(void) {\n        char name[] = "Beshoy";\n        name[0] = \'b\';\n\n        printf("%d\\n", count_letters("Beshoy"));\n        printf("%s\\n", name);\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة على const char *', 'js': "return /int count_letters\\(const char \\*text\\)/.test(code);"},
    {'t': 'بتوقف عند \\0', 'js': "return /text\\[count\\] != /.test(code)&&/\\\\0/.test(code);"},
    {'t': 'فيه مصفوفة قابلة للتعديل', 'js': "return /char name\\[\\] = \"Beshoy\";/.test(code)&&/name\\[0\\] =/.test(code);"},
  ]},
 15: {
  'brief': 'اعمل مؤشر دالة بيعمل جمع، وغيّره لدالة ضرب، واعمل مصفوفة من ٣ نصوص واطبعها في حلقة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int add(int a, int b) { return a + b; }\n    int mul(int a, int b) { return a * b; }\n\n    int main(void) {\n        int (*op)(int, int) = add;\n        printf("%d\\n", op(2, 3));\n\n        op = mul;\n        printf("%d\\n", op(2, 3));\n\n        const char *names[3] = {"HTML", "CSS", "JS"};\n        for (int i = 0; i < 3; i++) {\n            printf("%s\\n", names[i]);\n        }\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مؤشر دالة', 'js': "return /int \\(\\*op\\)\\(int, int\\) = add;/.test(code);"},
    {'t': 'بيغيّر المؤشر لدالة تانية', 'js': "return /op = mul;/.test(code);"},
    {'t': 'فيه مصفوفة نصوص وحلقة', 'js': "return /const char \\*names\\[3\\]/.test(code)&&/names\\[i\\]/.test(code);"},
  ]},
 16: {
  'brief': 'اعمل struct Lesson فيها title وminutes وdone، واعمل كائن واطبع حقوله، وعدّل done، واكتب دالة بتمرر مؤشر للبنية وتزيد minutes.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    struct Lesson {\n        char title[32];\n        int minutes;\n        int done;\n    };\n\n    void extend(struct Lesson *l, int extra) {\n        l->minutes += extra;\n    }\n\n    int main(void) {\n        struct Lesson lesson = {"الدوال", 14, 0};\n\n        extend(&lesson, 3);\n        lesson.done = 1;\n\n        printf("%s %d %d\\n", lesson.title, lesson.minutes, lesson.done);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه تعريف struct بثلاث حقول', 'js': "return /struct Lesson \\{/.test(code)&&/int minutes;/.test(code)&&/int done;/.test(code);"},
    {'t': 'فيه دالة بتاخد مؤشر بنية', 'js': "return /void extend\\(struct Lesson \\*l, int extra\\)/.test(code);"},
    {'t': 'بتعدّل عبر ->', 'js': "return /l->minutes/.test(code);"},
  ]},
 17: {
  'brief': 'استخدم typedef struct مع تهيئة بأسماء الحقول، واعمل مصفوفة من بنيتين والف عليها واطبع، وحط بنية جوه بنية (Point جوه Line).',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    typedef struct {\n        char title[32];\n        int minutes;\n    } Lesson;\n\n    typedef struct { int x; int y; } Point;\n    typedef struct { Point start; Point end; } Line;\n\n    int main(void) {\n        Lesson lessons[2] = {\n            {.title = "الدوال", .minutes = 14},\n            {.title = "الشروط", .minutes = 9},\n        };\n\n        for (int i = 0; i < 2; i++) {\n            printf("%s: %d\\n", lessons[i].title, lessons[i].minutes);\n        }\n\n        Line line = {{0, 0}, {3, 4}};\n        printf("%d %d\\n", line.end.x, line.end.y);\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه typedef struct', 'js': "return /typedef struct \\{/.test(code)&&/\\} Lesson;/.test(code);"},
    {'t': 'فيه تهيئة بأسماء الحقول', 'js': "return /\\.title = /.test(code)&&/\\.minutes = /.test(code);"},
    {'t': 'فيه بنية جوه بنية', 'js': "return /Point start;/.test(code)&&/line\\.end\\.x/.test(code);"},
  ]},
 18: {
  'brief': 'اعمل enum للحالات وقيم صريحة، واستخدم switch عليه في دالة بترجع نص، واعمل union فيه int وfloat واستخدم العضو int.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    typedef enum { PENDING, ACTIVE, DONE } Status;\n\n    const char *label(Status s) {\n        switch (s) {\n            case PENDING: return "منتظر";\n            case ACTIVE:  return "شغال";\n            case DONE:    return "خلص";\n        }\n        return "غير معروف";\n    }\n\n    typedef union { int as_int; float as_float; } Number;\n\n    int main(void) {\n        printf("%s\\n", label(ACTIVE));\n\n        Number n;\n        n.as_int = 42;\n        printf("%d\\n", n.as_int);\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه enum بثلاث حالات', 'js': "return /typedef enum \\{ PENDING, ACTIVE, DONE \\} Status;/.test(code);"},
    {'t': 'فيه switch على الحالات', 'js': "return /switch \\(s\\)/.test(code)&&/case DONE:/.test(code);"},
    {'t': 'فيه union بعضوين', 'js': "return /typedef union \\{/.test(code)&&/as_float/.test(code);"},
  ]},
 19: {
  'brief': 'اكتب برنامج بيفتح ملف للكتابة ويفحص fopen، ويكتب سطر بـfprintf ويقفل، وبعدها يفتحه للقراءة ويقرا بـfgets في حلقة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        FILE *f = fopen("out.txt", "w");\n        if (f == NULL) {\n            perror("fopen");\n            return 1;\n        }\n\n        fprintf(f, "السطر الأول\\n");\n        fclose(f);\n\n        f = fopen("out.txt", "r");\n        if (f == NULL) {\n            return 1;\n        }\n\n        char line[128];\n        while (fgets(line, sizeof(line), f) != NULL) {\n            printf("%s", line);\n        }\n\n        fclose(f);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه fopen بفحص NULL', 'js': "return /fopen\\(\"out\\.txt\", \"w\"\\)/.test(code)&&/f == NULL/.test(code);"},
    {'t': 'فيه fprintf وfclose', 'js': "return /fprintf\\(f,/.test(code)&&/fclose\\(f\\)/.test(code);"},
    {'t': 'فيه قراءة بـfgets', 'js': "return /fgets\\(line, sizeof\\(line\\), f\\) != NULL/.test(code);"},
  ]},
 20: {
  'brief': 'اعمل MAX_LESSONS كـdefine، وبنية Lesson، ودالة add_lesson بتاخد مؤشر للمصفوفة ومؤشر للعدد وتفحص الحد، ودالة total_minutes بترجع المجموع.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <string.h>\n\n    #define MAX_LESSONS 10\n\n    typedef struct {\n        char title[32];\n        int minutes;\n        int done;\n    } Lesson;\n\n    int add_lesson(Lesson *list, int *count, const char *title, int minutes) {\n        if (*count >= MAX_LESSONS) {\n            return 0;\n        }\n\n        snprintf(list[*count].title, sizeof(list[*count].title), "%s", title);\n        list[*count].minutes = minutes;\n        list[*count].done = 0;\n        (*count)++;\n        return 1;\n    }\n\n    int total_minutes(const Lesson *list, int count) {\n        int total = 0;\n        for (int i = 0; i < count; i++) {\n            total += list[i].minutes;\n        }\n        return total;\n    }\n\n    int main(void) {\n        Lesson list[MAX_LESSONS];\n        int count = 0;\n\n        add_lesson(list, &count, "المتغيرات", 12);\n        add_lesson(list, &count, "الشروط", 13);\n\n        printf("%d %d\\n", count, total_minutes(list, count));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه define للحد', 'js': "return /#define MAX_LESSONS 10/.test(code);"},
    {'t': 'الإضافة بتفحص الحد', 'js': "return /if \\(\\*count >= MAX_LESSONS\\)/.test(code);"},
    {'t': 'فيه snprintf وزيادة العدد', 'js': "return /snprintf\\(list\\[\\*count\\]\\.title/.test(code)&&/\\(\\*count\\)\\+\\+/.test(code);"},
  ]},
}
