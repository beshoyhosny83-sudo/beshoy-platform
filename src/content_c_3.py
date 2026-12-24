# -*- coding: utf-8 -*-
# كورس C — الدروس 21 إلى 25

LESSONS = [
{
 "id": 21, "phase": "الذاكرة", "min": 14, "video": "",
 "title": "malloc وfree: ذاكرة بتطلبها بنفسك",
 "blocks": [
  {"p": "المصفوفة الثابتة حجمها معروف وقت الترجمة. لو الحجم جاي من المستخدم، بتحجز ذاكرة وقت التشغيل بـ`malloc` وترجّعها بـ`free`."},
  {"h": "الحجز"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\nint main(void) {\n    int count = 5;\n    int *scores = malloc(count * sizeof(int));\n\n    if (scores == NULL) {\n        printf(\"الذاكرة مش متاحة\\n\");\n        return 1;\n    }\n\n    for (int i = 0; i < count; i++) {\n        scores[i] = i * 10;\n    }\n\n    for (int i = 0; i < count; i++) {\n        printf(\"%d \", scores[i]);\n    }\n    printf(\"\\n\");\n\n    free(scores);\n    return 0;\n}", "file": "malloc.c"},
  {"p": "`malloc` بترجع مؤشر على أول بايت، أو `NULL` لو الحجز فشل. الذاكرة اللي بترجعها مش مصفّرة، فمتحسبش إن فيها أصفار."},
  {"h": "الحساب الصح"},
  {"code": "#include <stdlib.h>\n\nint main(void) {\n    int count = 5;\n    int *values = malloc((size_t)count * sizeof(*values));\n\n    free(values);\n    return 0;\n}", "file": "size_calc.c"},
  {"p": "`sizeof(*values)` بيربط الحساب بنوع المؤشر نفسه. لو النوع اتغير بعدين، الحساب بيفضل صح من غير تعديل."},
  {"h": "التحرير"},
  {"code": "#include <stdlib.h>\n\nint main(void) {\n    int *data = malloc(10 * sizeof(int));\n    if (data == NULL) {\n        return 1;\n    }\n\n    free(data);\n    data = NULL;   /* منع الاستخدام بعد التحرير */\n\n    return 0;\n}", "file": "free.c"},
  {"p": "`free` بترجّع الذاكرة للنظام. وبعدها المؤشر بيفضل فيه نفس العنوان، فأي استخدام له سلوك غير معرّف. تصفيره بـ`NULL` بيمنع الغلطة دي."},
  {"h": "الفرق عن المصفوفة"},
  {"list": ["المصفوفة الثابتة على الـstack وبتموت مع الدالة.", "ذاكرة malloc على الـheap وبتفضل لحد free.", "الحجم في malloc بيتحدد وقت التشغيل.", "نسيان free = تسريب ذاكرة."]},
  {"tip": "كل malloc لازم يقابله free في نفس المستوى أو في دالة تنضيف واضحة. لو الحجز جوه دالة ومسؤولية التحرير برّا، وضّح ده في التعليق أو الاسم."},
  {"warn": "`malloc(0)` ممكن ترجع NULL أو مؤشر صالح حسب النظام. لو الحجم ممكن يكون صفر، عالجه كحالة خاصة قبل الحجز."}
 ],
 "quiz": [
  {"q": "إيه اللي بترجعه malloc لو فشل الحجز؟", "o": ["NULL", "0", "مؤشر فاضي", "خطأ"], "a": 0, "why": "الفشل بيتمثل في NULL."},
  {"q": "الذاكرة اللي بترجعها malloc مصفّرة؟", "o": ["لأ، محتواها غير معروف", "أيوه دايماً", "بس في لينكس", "لو الحجم صغير"], "a": 0, "why": "malloc مش بتصفّر؛ calloc هي اللي بتصفّر."},
  {"q": "إيه فايدة free؟", "o": ["بترجّع الذاكرة للنظام", "بتصفّر القيم", "بتحذف المؤشر", "بتنسخ الذاكرة"], "a": 0, "why": "التحرير بيمنع التسريب."}
 ]
},
{
 "id": 22, "phase": "الذاكرة", "min": 13, "video": "",
 "title": "calloc وrealloc: مصفوفة بتكبر",
 "blocks": [
  {"p": "`calloc` بتحجز وتصفّر، و`realloc` بتغيّر حجم بلوك محجوز مع الحفاظ على المحتوى القديم."},
  {"h": "calloc"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\nint main(void) {\n    int count = 4;\n    int *values = calloc(count, sizeof(int));\n\n    if (values == NULL) {\n        return 1;\n    }\n\n    for (int i = 0; i < count; i++) {\n        printf(\"%d \", values[i]);   /* كله أصفار */\n    }\n    printf(\"\\n\");\n\n    free(values);\n    return 0;\n}", "file": "calloc.c"},
  {"h": "realloc"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\nint main(void) {\n    int count = 2;\n    int *values = calloc(count, sizeof(int));\n\n    values[0] = 10;\n    values[1] = 20;\n\n    int *bigger = realloc(values, 4 * sizeof(int));\n    if (bigger == NULL) {\n        free(values);\n        return 1;\n    }\n    values = bigger;\n\n    values[2] = 30;\n    values[3] = 40;\n\n    printf(\"%d %d %d %d\\n\", values[0], values[1], values[2], values[3]);\n\n    free(values);\n    return 0;\n}", "file": "realloc.c"},
  {"p": "`realloc` ممكن ترجع نفس العنوان أو عنوان جديد. لو رجعت `NULL`، البلوك القديم لسه صالح، فمتضيّعش المؤشر القديم قبل ما تتأكد."},
  {"h": "النمو التدريجي"},
  {"code": "#include <stdlib.h>\n\nint main(void) {\n    int capacity = 2;\n    int used = 0;\n    int *items = malloc((size_t)capacity * sizeof(int));\n\n    for (int i = 0; i < 10; i++) {\n        if (used == capacity) {\n            capacity *= 2;\n            int *tmp = realloc(items, (size_t)capacity * sizeof(int));\n            if (tmp == NULL) {\n                free(items);\n                return 1;\n            }\n            items = tmp;\n        }\n        items[used++] = i;\n    }\n\n    free(items);\n    return 0;\n}", "file": "grow.c"},
  {"p": "مضاعفة السعة كل مرة بتخلي عدد عمليات realloc صغير، وده النمط اللي بتستخدمه المكتبات في القوايم الديناميكية."},
  {"h": "التصفير بعد النمو"},
  {"p": "الجزء الجديد من `realloc` مش مصفّر. لو محتاج أصفار، صفّره بنفسك بـ`memset` أو احجز بـ`calloc` وانسخ."},
  {"tip": "افصل بين الحجم المستخدم والسعة المحجوزة. كده تعرف امتى تكبّر، ومش بتحجز ذاكرة زيادة مع كل عنصر."},
  {"warn": "`realloc(ptr, 0)` سلوكها غير مضمون في المعايير القديمة. للحجم صفر، حرر الذاكرة بـ`free` بدل realloc."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله calloc زيادة عن malloc؟", "o": ["بتصفّر الذاكرة", "أسرع", "بتحرر تلقائياً", "بتكبر لوحدها"], "a": 0, "why": "calloc بتصفّر كل البايتات."},
  {"q": "لو realloc رجعت NULL إيه وضع الذاكرة القديمة؟", "o": ["لسه صالحة ولازم تتحرر", "اتحررت", "اتبهدلت", "كبرت"], "a": 0, "why": "الفشل ما بيأثرش على البلوك القديم."},
  {"q": "الجزء الجديد من realloc مصفّر؟", "o": ["لأ", "أيوه", "أحياناً", "لو الحجم زوجي"], "a": 0, "why": "المحتوى الجديد غير معروف."}
 ]
},
{
 "id": 23, "phase": "الذاكرة", "min": 13, "video": "",
 "title": "أخطاء الذاكرة اللي بتوقّع البرامج",
 "blocks": [
  {"p": "أغلب أعطال C مش في المنطق، هي في الذاكرة. معرفة الأخطاء الشائعة بيوفر ساعات تصحيح."},
  {"h": "التسريب"},
  {"code": "#include <stdlib.h>\n\nvoid leak(void) {\n    int *data = malloc(100 * sizeof(int));\n    data[0] = 1;   /* نسينا free */\n}\n\nint main(void) {\n    leak();\n    return 0;\n}", "file": "leak.c"},
  {"p": "التسريب مش بيوقّع البرنامج فوراً، لكن الذاكرة بتقل مع كل نداء لحد ما البرنامج يقع. البرامج الطويلة بتقع من التسريبات."},
  {"h": "استخدام بعد التحرير"},
  {"code": "#include <stdlib.h>\n#include <stdio.h>\n\nint main(void) {\n    int *data = malloc(sizeof(int));\n    *data = 5;\n\n    free(data);\n    /* printf(\"%d\", *data);  ← استخدام بعد التحرير */\n\n    data = NULL;\n    return 0;\n}", "file": "uaf.c"},
  {"h": "تحرير مرتين"},
  {"code": "#include <stdlib.h>\n\nint main(void) {\n    int *data = malloc(sizeof(int));\n\n    free(data);\n    data = NULL;   /* التصفير بيمنع التحرير مرتين */\n    free(data);    /* آمن: free(NULL) مش بتعمل حاجة */\n\n    return 0;\n}", "file": "double_free.c"},
  {"h": "الكتابة خارج الحدود"},
  {"code": "#include <stdlib.h>\n\nint main(void) {\n    int count = 4;\n    int *values = malloc((size_t)count * sizeof(int));\n\n    for (int i = 0; i < count; i++) {   /* < مش <= */\n        values[i] = i;\n    }\n\n    free(values);\n    return 0;\n}", "file": "bounds.c"},
  {"h": "أدوات بتلقط الأخطاء"},
  {"list": ["`gcc -fsanitize=address` بتكشف التسريب والكتابة خارج الحدود.", "`valgrind` بتديك تقرير كامل عن الذاكرة.", "`-Wall -Wextra` بتحذّر من مشاكل شائعة وقت الترجمة."]},
  {"tip": "جرّب برنامجك بالـAddressSanitizer من أول يوم. بتلاقي أخطاء الذاكرة في ثانية بدل ساعات تصحيح عشوائي."},
  {"warn": "السلوك غير المعرّف مش معناه إن البرنامج هيكسر. ممكن يشتغل صح على جهازك ويكسر عند المستخدم، وده أصعب نوع من الأخطاء."}
 ],
 "quiz": [
  {"q": "إيه اللي بيسببه نسيان free؟", "o": ["تسريب ذاكرة", "خطأ في الترجمة", "بطء القرص", "توقف فوري"], "a": 0, "why": "الذاكرة بتفضل محجوزة بدون استخدام."},
  {"q": "إزاي نمنع التحرير مرتين؟", "o": ["تصفير المؤشر بعد free", "عدم استخدام free", "استخدام calloc", "استخدام int"], "a": 0, "why": "free(NULL) آمنة."},
  {"q": "إيه فايدة AddressSanitizer؟", "o": ["بيكشف أخطاء الذاكرة وقت التشغيل", "بيسرّع البرنامج", "بيصغّر الملف", "بيحفظ البيانات"], "a": 0, "why": "بيكشف التسريب والكتابة خارج الحدود."}
 ]
},
{
 "id": 24, "phase": "الذاكرة", "min": 13, "video": "",
 "title": "const وstatic والنطاق",
 "blocks": [
  {"p": "`const` بتمنع التعديل، و`static` بتحدد عمر المتغير ونطاقه. الاتنين بيقللوا الأخطاء وبينقلوا النية للمترجم."},
  {"h": "const"},
  {"code": "#include <stdio.h>\n\nvoid print_name(const char *name) {\n    printf(\"%s\\n\", name);\n    /* name[0] = 'x';  ← المترجم بيمنع */\n}\n\nint main(void) {\n    const int max = 10;\n    print_name(\"Beshoy\");\n    printf(\"%d\\n\", max);\n    return 0;\n}", "file": "const.c"},
  {"h": "static جوه دالة"},
  {"code": "#include <stdio.h>\n\nint next_id(void) {\n    static int counter = 0;   /* بتفضل بين النداءات */\n    counter++;\n    return counter;\n}\n\nint main(void) {\n    printf(\"%d\\n\", next_id());\n    printf(\"%d\\n\", next_id());\n    return 0;\n}", "file": "static_local.c"},
  {"p": "المتغير `static` جوه دالة بيتعمل مرة واحدة ويفضل موجود طول البرنامج. مفيد للعدادات، لكنه بيخلي الدالة ليها حالة مخفية."},
  {"h": "static على مستوى الملف"},
  {"code": "#include <stdio.h>\n\nstatic int helper(int x) {\n    return x * 2;\n}\n\nint main(void) {\n    printf(\"%d\\n\", helper(4));\n    return 0;\n}", "file": "static_fn.c"},
  {"p": "`static` على دالة أو متغير عام معناه إنه خاص بالملف ده، ومش بيتشاف من ملفات تانية. ده بيقلل التعارض في المشاريع الكبيرة."},
  {"h": "النطاق"},
  {"list": ["متغير جوه دالة: من لحظة تعريفه لآخر الكتلة.", "متغير عام: من تعريفه لآخر الملف.", "`static` عام: الملف بس.", "`extern`: معرّف في ملف تاني."]},
  {"tip": "استخدم `const` في كل معامل مش هتعدّله، و`static` لأي دالة مساعدة داخلية. ده بيوثّق النية ويمنع أخطاء كتير."},
  {"warn": "`const` على مؤشر ممكن تعني حاجتين: `const char *p` (المحتوى ثابت) أو `char *const p` (المؤشر ثابت). الفرق في مكان النجمة."}
 ],
 "quiz": [
  {"q": "إيه اللي بيعمله static جوه دالة؟", "o": ["بيخلي القيمة تفضل بين النداءات", "بيخليها ثابتة", "بيحذفها", "بيشاركها مع الملفات"], "a": 0, "why": "عمر المتغير بيبقى طول البرنامج."},
  {"q": "إيه فايدة static على دالة؟", "o": ["بتخليها خاصة بالملف", "بتسرّعها", "بتخليها عامة", "بتنسخها"], "a": 0, "why": "مش بتتشاف من ملفات تانية."},
  {"q": "إيه معنى const char *p؟", "o": ["المحتوى اللي بيشاور عليه ثابت", "المؤشر ثابت", "الاتنين ثابتين", "مفيش ثبات"], "a": 0, "why": "const على النوع اللي المؤشر بيشاور عليه."}
 ]
},
{
 "id": 25, "phase": "الذاكرة", "min": 13, "video": "",
 "title": "البتات وعمليات bitwise",
 "blocks": [
  {"p": "العمليات على البتات بتستخدم في الأعلام (flags) والبروتوكولات والأداء. في C بتشتغل على مستوى البت مباشرة."},
  {"h": "العمليات"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    unsigned int a = 6;   /* 110 */\n    unsigned int b = 3;   /* 011 */\n\n    printf(\"AND: %u\\n\", a & b);    /* 2 */\n    printf(\"OR:  %u\\n\", a | b);    /* 7 */\n    printf(\"XOR: %u\\n\", a ^ b);    /* 5 */\n    printf(\"NOT: %u\\n\", ~a);\n\n    return 0;\n}", "file": "bitwise.c"},
  {"h": "الإزاحة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    unsigned int one = 1u;\n\n    printf(\"%u\\n\", one << 3);   /* 8 */\n    printf(\"%u\\n\", 16u >> 2);   /* 4 */\n\n    return 0;\n}", "file": "shift.c"},
  {"p": "`<<` بتحرك البتات لليسار (ضرب في ٢ لكل خطوة)، و`>>` لليمين (قسمة على ٢). الأقواس مهمة، لأن أولوية الإزاحة أقل من الجمع."},
  {"h": "الأعلام"},
  {"code": "#include <stdio.h>\n\n#define FLAG_DONE    1u\n#define FLAG_ACTIVE  2u\n#define FLAG_PINNED  4u\n\nint main(void) {\n    unsigned int flags = 0;\n\n    flags |= FLAG_DONE;     /* تفعيل */\n    flags |= FLAG_ACTIVE;\n\n    if (flags & FLAG_DONE) {\n        printf(\"خلص\\n\");\n    }\n\n    flags &= ~FLAG_DONE;    /* إلغاء */\n    printf(\"%u\\n\", flags);\n\n    return 0;\n}", "file": "flags.c"},
  {"p": "كل علم بياخد بت واحد بقيمة `1 << n`. التفعيل بـ`|=`، الإلغاء بـ`&= ~`، والفحص بـ`&`. ده النمط المستخدم في أعلام الملفات والصلاحيات."},
  {"h": "عدّ البتات"},
  {"code": "#include <stdio.h>\n\nint count_bits(unsigned int value) {\n    int count = 0;\n    while (value) {\n        count += (int)(value & 1u);\n        value >>= 1;\n    }\n    return count;\n}\n\nint main(void) {\n    printf(\"%d\\n\", count_bits(7));\n    return 0;\n}", "file": "popcount.c"},
  {"tip": "استخدم `unsigned` في العمليات البتية. الإزاحة على الأعداد السالبة سلوك غير معرّف، وده مصدر أخطاء غامضة."},
  {"warn": "`~a` على `int` بيقلب كل البتات بما فيها بت الإشارة. لو محتاج قناع، استخدم `unsigned` أو `~` على قيمة محددة العرض."}
 ],
 "quiz": [
  {"q": "إيه نتيجة 6 & 3؟", "o": ["2", "7", "5", "0"], "a": 0, "why": "AND بيحتفظ بالبتات المشتركة."},
  {"q": "إيه نتيجة 1 << 3؟", "o": ["8", "3", "6", "4"], "a": 0, "why": "إزاحة ٣ خطوات تعني الضرب في ٨."},
  {"q": "إزاي تلغي علم؟", "o": ["flags &= ~FLAG", "flags |= FLAG", "flags ^= 0", "flags = 0"], "a": 0, "why": "AND مع النفي بيمسح البت."}
 ]
}
]

EX = {
 21: {
  'brief': 'احجز مصفوفة أعداد بـmalloc بحجم محسوب بـsizeof، افحص NULL، املأها بقيم واطبعها، وحررها بـfree وصفّر المؤشر.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <stdlib.h>\n\n    int main(void) {\n        int count = 5;\n        int *scores = malloc((size_t)count * sizeof(*scores));\n\n        if (scores == NULL) {\n            return 1;\n        }\n\n        for (int i = 0; i < count; i++) {\n            scores[i] = i * 10;\n            printf("%d ", scores[i]);\n        }\n        printf("\\n");\n\n        free(scores);\n        scores = NULL;\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه malloc بحساب sizeof', 'js': "return /malloc\\(\\(size_t\\)count \\* sizeof/.test(code);"},
    {'t': 'بيفحص NULL', 'js': "return /scores == NULL/.test(code);"},
    {'t': 'بيفرر ويصفّر', 'js': "return /free\\(scores\\);/.test(code)&&/scores = NULL;/.test(code);"},
  ]},
 22: {
  'brief': 'احجز بـcalloc، املأ عنصرين، كبّر بـrealloc مع حفظ المؤشر القديم لو فشل، اكتب في العناصر الجديدة، وحرر.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <stdlib.h>\n\n    int main(void) {\n        int count = 2;\n        int *values = calloc((size_t)count, sizeof(*values));\n\n        if (values == NULL) {\n            return 1;\n        }\n\n        values[0] = 10;\n        values[1] = 20;\n\n        int *bigger = realloc(values, 4 * sizeof(*values));\n        if (bigger == NULL) {\n            free(values);\n            return 1;\n        }\n        values = bigger;\n\n        values[2] = 30;\n        values[3] = 40;\n\n        printf("%d\\n", values[3]);\n\n        free(values);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه calloc', 'js': "return /calloc\\(/.test(code);"},
    {'t': 'realloc بمؤشر مؤقت وفحص', 'js': "return /int \\*bigger = realloc\\(/.test(code)&&/if \\(bigger == NULL\\)/.test(code);"},
    {'t': 'بيحرر في كل المسارات', 'js': "return (code.match(/free\\(values\\)/g)||[]).length>=2;"},
  ]},
 23: {
  'brief': 'اكتب دالة تحرر الذاكرة وتصفّر المؤشر، وبيّن في تعليق إن ده بيمنع التحرير مرتين والاستخدام بعد التحرير، واستخدم <= في تعليق يوضح الغلطة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <stdlib.h>\n\n    void release(int **ptr) {\n        if (ptr != NULL && *ptr != NULL) {\n            free(*ptr);\n            *ptr = NULL;   /* يمنع التحرير مرتين والاستخدام بعد التحرير */\n        }\n    }\n\n    int main(void) {\n        int *data = malloc(4 * sizeof(*data));\n        if (data == NULL) {\n            return 1;\n        }\n\n        /* غلط: i <= 4 بيكتب خارج الحدود */\n        for (int i = 0; i < 4; i++) {\n            data[i] = i;\n        }\n\n        release(&data);\n        printf("%d\\n", data == NULL);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة تحرير بمؤشر مزدوج', 'js': "return /void release\\(int \\*\\*ptr\\)/.test(code);"},
    {'t': 'بتصفّر المؤشر بعد free', 'js': "return /free\\(\\*ptr\\);[\\s\\S]{0,40}\\*ptr = NULL;/.test(code);"},
    {'t': 'فيه تعليق عن الحدود', 'js': "return /< 4;/.test(code)&&/خارج الحدود/.test(code);"},
  ]},
 24: {
  'brief': 'اكتب دالة بمعامل const char *، ودالة بعداد static بيزيد في كل نداء، ودالة static داخلية، واستخدم const لمتغير.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    static int next_id(void) {\n        static int counter = 0;\n        counter++;\n        return counter;\n    }\n\n    static int helper(int x) {\n        return x * 2;\n    }\n\n    void print_name(const char *name) {\n        printf("%s\\n", name);\n    }\n\n    int main(void) {\n        const int max = 10;\n\n        print_name("Beshoy");\n        printf("%d\\n", next_id());\n        printf("%d\\n", next_id());\n        printf("%d %d\\n", helper(4), max);\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه معامل const char *', 'js': "return /void print_name\\(const char \\*name\\)/.test(code);"},
    {'t': 'فيه static محلي بعداد', 'js': "return /static int counter = 0;/.test(code);"},
    {'t': 'فيه static على دالة', 'js': "return /static int helper\\(/.test(code);"},
  ]},
 25: {
  'brief': 'استخدم عمليات bitwise: AND وOR وXOR، وإزاحة لليسار، وأعلام بـ|= و&= ~ مع فحص بـ&، ودالة بتعد بتات قيمة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    #define FLAG_DONE   1u\n    #define FLAG_ACTIVE 2u\n\n    int count_bits(unsigned int value) {\n        int count = 0;\n        while (value) {\n            count += (int)(value & 1u);\n            value >>= 1;\n        }\n        return count;\n    }\n\n    int main(void) {\n        unsigned int a = 6u, b = 3u;\n\n        printf("%u %u %u\\n", a & b, a | b, a ^ b);\n        printf("%u\\n", 1u << 3);\n\n        unsigned int flags = 0;\n        flags |= FLAG_DONE;\n        flags |= FLAG_ACTIVE;\n\n        if (flags & FLAG_DONE) {\n            printf("خلص\\n");\n        }\n\n        flags &= ~FLAG_DONE;\n        printf("%u %d\\n", flags, count_bits(7u));\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه AND وOR وXOR', 'js': "return /a & b/.test(code)&&/a \\| b/.test(code)&&/a \\^ b/.test(code);"},
    {'t': 'فيه إزاحة لليسار', 'js': "return /1u << 3/.test(code);"},
    {'t': 'فيه تفعيل وإلغاء وفحص علم', 'js': "return /flags \\|= FLAG_DONE/.test(code)&&/flags &= ~FLAG_DONE/.test(code)&&/flags & FLAG_DONE/.test(code);"},
  ]},
}
