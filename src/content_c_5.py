# -*- coding: utf-8 -*-
# كورس C — الدروس 31 إلى 40

LESSONS = [
{
 "id": 31, "phase": "التصحيح", "min": 13, "video": "",
 "title": "gdb: تشغيل البرنامج خطوة بخطوة",
 "blocks": [
  {"p": "`gdb` بتوقف البرنامج عند نقطة، وتشوف قيم المتغيرات، وتمشي سطر بسطر. ده بيوفر وقت كبير في الأخطاء المنطقية."},
  {"h": "الترجمة بمعلومات التصحيح"},
  {"code": "#include <stdio.h>\n\nint total(int *values, int count) {\n    int sum = 0;\n    for (int i = 0; i < count; i++) {\n        sum += values[i];\n    }\n    return sum;\n}\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n    printf(\"%d\\n\", total(scores, 3));\n    return 0;\n}", "file": "app.c"},
  {"p": "ترجم بـ`gcc -g -Wall app.c -o app`، وبعدها شغّل `gdb ./app`."},
  {"h": "الأوامر الأساسية"},
  {"list": ["`break main` نقطة توقف عند دالة.", "`run` تشغيل.", "`next` السطر التالي بدون دخول الدوال.", "`step` دخول الدالة.", "`print sum` طباعة قيمة.", "`continue` متابعة للنقطة التالية.", "`quit` خروج."]},
  {"h": "مثال جلسة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int count = 3;\n    int total = 0;\n\n    for (int i = 0; i < count; i++) {\n        total += i;\n    }\n\n    printf(\"%d\\n\", total);\n    return 0;\n}", "file": "loop.c"},
  {"p": "نقاط التوقف داخل الحلقة بتخليك تشوف `i` و`total` في كل لفة. لما تشوف القيمة غلط، تعرف السطر اللي سبب المشكلة بالظبط."},
  {"h": "الانهيار"},
  {"p": "لو البرنامج كسر، `gdb` بيوقف عند مكان الانهيار وبيطبع `backtrace`. الأمر `bt` بيوريك سلسلة الدوال اللي وصلت للمكان ده، وده بيحدد السبب."},
  {"tip": "ابدأ بنقطة توقف عند `main`، ومشي بالـ`next` لحد ما تلاقي القيمة غلط. أغلب الأخطاء بتظهر في ١٠ خطوات."},
  {"warn": "من غير `-g`، gdb مش هيعرف أسماء المتغيرات والأسطر. ترجم بمعلومات التصحيح في التطوير دايماً."}
 ],
 "quiz": [
  {"q": "إيه فايدة -g؟", "o": ["معلومات التصحيح لـgdb", "تحسين الأداء", "تحذيرات", "ضغط"], "a": 0, "why": "بتمكن gdb من قراءة الأسماء والأسطر."},
  {"q": "إيه الأمر اللي بيعرض سلسلة الاستدعاء؟", "o": ["bt", "run", "next", "print"], "a": 0, "why": "backtrace بيوضح الطريق للانهيار."},
  {"q": "إيه الفرق بين next وstep؟", "o": ["step بيدخل الدوال وnext بيتخطاها", "مفيش فرق", "next أسرع", "step للخروج"], "a": 0, "why": "step بيدخل جسم الدالة."}
 ]
},
{
 "id": 32, "phase": "التصحيح", "min": 13, "video": "",
 "title": "valgrind وAddressSanitizer",
 "blocks": [
  {"p": "أدوات الذاكرة بتكشف التسريب والكتابة خارج الحدود والاستخدام بعد التحرير. أدوات بتوفر أيام تصحيح."},
  {"h": "AddressSanitizer"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\nint main(void) {\n    int count = 4;\n    int *values = malloc((size_t)count * sizeof(*values));\n    if (values == NULL) {\n        return 1;\n    }\n\n    for (int i = 0; i < count; i++) {\n        values[i] = i;\n    }\n\n    printf(\"%d\\n\", values[0]);\n    free(values);\n    return 0;\n}", "file": "ok.c"},
  {"p": "ترجم بـ`gcc -fsanitize=address -g ok.c -o ok` وشغّل. لو فيه كتابة خارج الحدود أو تسريب، الأداة هتطبع تقرير بالسطر بالظبط."},
  {"h": "valgrind"},
  {"p": "`valgrind --leak-check=full ./app` بيديك تقرير كامل: كل بلوك محجوز ولسه موجود، ومكان الحجز. بطيء لكنه دقيق."},
  {"h": "مثال فيه تسريب"},
  {"code": "#include <stdlib.h>\n\nint main(void) {\n    int *data = malloc(10 * sizeof(*data));\n    if (data == NULL) {\n        return 1;\n    }\n\n    data[0] = 5;\n    /* free(data);  ← التسريب هنا */\n    return 0;\n}", "file": "leak.c"},
  {"p": "التسريب مش بيظهر في التشغيل العادي. الأدوات هي اللي بتقوله: «١٠ بلوكات محجوزة، ١ مش محرر، الحجز في السطر كذا»."},
  {"h": "متى تشغّلها"},
  {"list": ["بعد أي كود بيستخدم malloc.", "قبل النشر مباشرة.", "لما البرنامج يقع بشكل غير متوقع.", "لما تلاقي نتايج غريبة بدون سبب واضح."]},
  {"tip": "خلي أدوات الذاكرة جزء من تجربتك العادية. أي كود جديد فيه ذاكرة ديناميكية، جرّبه بـAddressSanitizer قبل ما تكمل."},
  {"warn": "الأدوات بتبطّأ التنفيذ وبتحجز ذاكرة زيادة. متستخدمهاش في نسخة الإنتاج، استخدمها في التطوير والاختبار."}
 ],
 "quiz": [
  {"q": "إيه اللي بيكشفه valgrind؟", "o": ["تسريب الذاكرة وأخطاءها", "أخطاء التصميم", "بطء القرص", "أخطاء CSS"], "a": 0, "why": "بيتابع الحجز والتحرير."},
  {"q": "إيه فايدة -fsanitize=address؟", "o": ["كشف أخطاء الذاكرة وقت التشغيل", "تحسين الأداء", "تقليل الحجم", "حذف التحذيرات"], "a": 0, "why": "بيكشف الكتابة خارج الحدود والتسريب."},
  {"q": "إمتى نستخدم أدوات الذاكرة؟", "o": ["في التطوير والاختبار", "في الإنتاج", "في كل تشغيل", "مش بنستخدمها"], "a": 0, "why": "بتضيف بطء وذاكرة."}
 ]
},
{
 "id": 33, "phase": "التصحيح", "min": 13, "video": "",
 "title": "التصحيح المنهجي وassert",
 "blocks": [
  {"p": "التصحيح العشوائي بيضيع وقت. الطريقة المنهجية: صغّر الحالة، افحص الافتراضات، وأصلح السبب مش الأعراض."},
  {"h": "assert"},
  {"code": "#include <stdio.h>\n#include <assert.h>\n\nint average(int *values, int count) {\n    assert(values != NULL);\n    assert(count > 0);\n\n    int total = 0;\n    for (int i = 0; i < count; i++) {\n        total += values[i];\n    }\n    return total / count;\n}\n\nint main(void) {\n    int scores[2] = {80, 90};\n    printf(\"%d\\n\", average(scores, 2));\n    return 0;\n}", "file": "assert.c"},
  {"p": "`assert` بتوقف البرنامج لو الشرط غلط، وبتطبع الملف والسطر. للتحقق من افتراضات الكود في التطوير، مش لمدخلات المستخدم."},
  {"h": "خطوات التصحيح"},
  {"list": ["اقرا الخطأ كامل وحدد السطر.", "أعد إنتاج المشكلة بأصغر مدخلات.", "اطبع أو افحص القيم في المكان.", "اختبر الفرضية بتعديل واحد.", "أصلح السبب، واكتب اختبار يمنع الرجوع."]},
  {"h": "مثال: البحث عن خطأ حسابي"},
  {"code": "#include <stdio.h>\n\nint percent(int done, int total) {\n    if (total == 0) {\n        return 0;\n    }\n    return (done * 100) / total;\n}\n\nint main(void) {\n    printf(\"%d\\n\", percent(3, 4));\n    printf(\"%d\\n\", percent(0, 0));\n    return 0;\n}", "file": "percent.c"},
  {"p": "المشكلة الأصلية كانت قسمة على صفر. الحل مش «نمسك الخطأ»، هو معالجة الحالة صفر في المنطق نفسه."},
  {"h": "حالات لازم تجربها"},
  {"list": ["قايمة فاضية.", "قيمة صفر.", "أكبر قيمة ممكنة.", "مدخل غلط من المستخدم.", "ملف مش موجود."]},
  {"tip": "لو الخطأ ما اتكررش بعد التعديل، متقولش خلص. اكتب الحالة اللي كسرت في اختبار، عشان ترجع تتأكد."},
  {"warn": "`assert` بتتشال لو عرّفت `NDEBUG`. متعتمدش عليها للتحقق من مدخلات المستخدم، استخدم شروط وإرجاع خطأ."}
 ],
 "quiz": [
  {"q": "إيه وظيفة assert؟", "o": ["بتوقف البرنامج لو الشرط غلط", "بتطبع رسالة", "بتمسك الخطأ", "بتعيد الدالة"], "a": 0, "why": "تحقق من افتراضات الكود."},
  {"q": "إيه أول خطوة في التصحيح؟", "o": ["إعادة إنتاج المشكلة بأصغر حالة", "تغيير الكود كله", "إعادة التثبيت", "تجاهل الخطأ"], "a": 0, "why": "الحالة الصغيرة بتعزل السبب."},
  {"q": "assert مناسبة لمدخلات المستخدم؟", "o": ["لأ، استخدم شروط وإرجاع خطأ", "أيوه", "في بعض الحالات", "لو المدخل رقم"], "a": 0, "why": "assert بتتشال في الإنتاج."}
 ]
},
{
 "id": 34, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: حاسبة سطر أوامر",
 "blocks": [
  {"p": "المشروع ده بيجمع الإدخال والدوال والشروط والتحقق من المدخلات في برنامج صغير كامل."},
  {"h": "الدوال"},
  {"code": "#include <stdio.h>\n\nint add(int a, int b) { return a + b; }\nint sub(int a, int b) { return a - b; }\nint mul(int a, int b) { return a * b; }\n\nint divide(int a, int b, int *result) {\n    if (b == 0) {\n        return 0;   /* فشل */\n    }\n    *result = a / b;\n    return 1;       /* نجاح */\n}", "file": "calc.c"},
  {"p": "دالة القسمة بترجع حالة النجاح، وبتحط الناتج في مؤشر. كده القسمة على صفر بتتعامل معاها من غير ما البرنامج يكسر."},
  {"h": "الواجهة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int a = 0, b = 0;\n    char op = 0;\n\n    printf(\"اكتب العملية (مثال: 5 + 3): \");\n    if (scanf(\"%d %c %d\", &a, &op, &b) != 3) {\n        printf(\"مدخل غير صالح\\n\");\n        return 1;\n    }\n\n    printf(\"%d %c %d\\n\", a, op, b);\n    return 0;\n}", "file": "main.c"},
  {"h": "التوزيع على العمليات"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int a = 6, b = 3, result = 0;\n    char op = '*';\n\n    switch (op) {\n        case '+': result = a + b; break;\n        case '-': result = a - b; break;\n        case '*': result = a * b; break;\n        case '/':\n            if (b == 0) {\n                printf(\"مش ممكن نقسم على صفر\\n\");\n                return 1;\n            }\n            result = a / b;\n            break;\n        default:\n            printf(\"عملية غير معروفة\\n\");\n            return 1;\n    }\n\n    printf(\"%d\\n\", result);\n    return 0;\n}", "file": "calc.c"},
  {"h": "حلقة للتجارب المتكررة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int a = 0, b = 0;\n    char op = 0;\n\n    while (scanf(\"%d %c %d\", &a, &op, &b) == 3) {\n        if (op == 'q') {\n            break;\n        }\n        printf(\"قرأنا %d %c %d\\n\", a, op, b);\n    }\n\n    return 0;\n}", "file": "loop.c"},
  {"tip": "افصل الحساب عن الإدخال. دالة الحساب بتتختبر بأرقام ثابتة، وواجهة الإدخال بتتعامل مع النص."},
  {"warn": "القسمة الصحيحة بتشيل الكسر. لو محتاج نتيجة عشرية، استخدم `double` وحوّل قبل القسمة."}
 ],
 "quiz": [
  {"q": "ليه دالة القسمة بترجع حالة؟", "o": ["لأنها ممكن تفشل والقسمة على صفر", "لأنها أسرع", "لأن C بتطلب كده", "لتوفير الذاكرة"], "a": 0, "why": "الفشل جزء من النتيجة."},
  {"q": "إيه فايدة switch هنا؟", "o": ["توزيع العملية على حالة واحدة", "تكرار الحساب", "تخزين النتيجة", "قراءة الملف"], "a": 0, "why": "كل عملية حالة."},
  {"q": "إيه اللي بيخلي الحساب قابلاً للاختبار؟", "o": ["فصله عن الإدخال", "كتابته في main", "استخدام printf", "استخدام scanf"], "a": 0, "why": "الدالة المستقلة بتتختبر بأرقام ثابتة."}
 ]
},
{
 "id": 35, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: عد كلمات ملف",
 "blocks": [
  {"p": "برنامج بيقرا ملف ويعد الكلمات والأسطر. مشروع بيجمع الملفات والنصوص والحلقات والعد."},
  {"h": "القراءة والعد"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    FILE *f = fopen(\"notes.txt\", \"r\");\n    if (f == NULL) {\n        perror(\"fopen\");\n        return 1;\n    }\n\n    int lines = 0;\n    int words = 0;\n    int in_word = 0;\n    int ch = 0;\n\n    while ((ch = fgetc(f)) != EOF) {\n        if (ch == '\\n') {\n            lines++;\n        }\n        if (ch == ' ' || ch == '\\n' || ch == '\\t') {\n            in_word = 0;\n        } else if (!in_word) {\n            in_word = 1;\n            words++;\n        }\n    }\n\n    fclose(f);\n    printf(\"أسطر: %d، كلمات: %d\\n\", lines, words);\n    return 0;\n}", "file": "count.c"},
  {"p": "`fgetc` بتقرا حرف واحد وبترجع `EOF` في الآخر. متغير `in_word` بيمنع عد نفس الكلمة أكتر من مرة."},
  {"h": "عد الحروف"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    FILE *f = fopen(\"notes.txt\", \"r\");\n    if (f == NULL) {\n        return 1;\n    }\n\n    int chars = 0;\n    int ch = 0;\n    while ((ch = fgetc(f)) != EOF) {\n        chars++;\n    }\n\n    fclose(f);\n    printf(\"حروف: %d\\n\", chars);\n    return 0;\n}", "file": "chars.c"},
  {"h": "عدّاد كلمات كامل بدالة"},
  {"code": "#include <stdio.h>\n\nint count_words(FILE *f) {\n    int words = 0;\n    int in_word = 0;\n    int ch = 0;\n\n    while ((ch = fgetc(f)) != EOF) {\n        if (ch == ' ' || ch == '\\n' || ch == '\\t') {\n            in_word = 0;\n        } else if (!in_word) {\n            in_word = 1;\n            words++;\n        }\n    }\n\n    return words;\n}", "file": "words.c"},
  {"h": "المدخلات"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    const char *path = \"notes.txt\";\n    FILE *f = fopen(path, \"r\");\n\n    if (f == NULL) {\n        printf(\"مش قادر أفتح %s\\n\", path);\n        return 1;\n    }\n\n    fclose(f);\n    return 0;\n}", "file": "open.c"},
  {"tip": "اقرا الملف حرف حرف لو محتاج تتبع الحالة (جوه كلمة أو لأ). استخدم `fgets` لو الشغل على مستوى السطر."},
  {"warn": "`char` ممكن تكون موقّعة، فمقارنتها بـ`EOF` ممكن تفشل. استخدم `int` لمتغير الحرف مع `fgetc`."}
 ],
 "quiz": [
  {"q": "إيه نوع متغير الحرف مع fgetc؟", "o": ["int", "char", "unsigned char", "short"], "a": 0, "why": "لازم int عشان يقبل EOF."},
  {"q": "إيه وظيفة in_word؟", "o": ["منع عد نفس الكلمة مرتين", "عد الحروف", "فتح الملف", "إغلاق الملف"], "a": 0, "why": "بيتتبع بداية الكلمة."},
  {"q": "إيه اللي بترجعه fgetc في نهاية الملف؟", "o": ["EOF", "NULL", "0", "سطر فاضي"], "a": 0, "why": "EOF بيعني نهاية الملف."}
 ]
},
{
 "id": 36, "phase": "المشاريع", "min": 15, "video": "",
 "title": "مشروع: سجل طلاب بملف",
 "blocks": [
  {"p": "تخزين بنى في ملف نصي وقراءتها تاني. ده الأساس لأي نظام بيانات صغير."},
  {"h": "البنية"},
  {"code": "#include <stdio.h>\n\ntypedef struct {\n    char name[32];\n    int score;\n} Student;", "file": "student.h"},
  {"h": "الكتابة"},
  {"code": "#include <stdio.h>\n\ntypedef struct { char name[32]; int score; } Student;\n\nint main(void) {\n    Student list[2] = {{\"بشوي\", 90}, {\"أحمد\", 75}};\n\n    FILE *f = fopen(\"students.txt\", \"w\");\n    if (f == NULL) {\n        return 1;\n    }\n\n    for (int i = 0; i < 2; i++) {\n        fprintf(f, \"%s,%d\\n\", list[i].name, list[i].score);\n    }\n\n    fclose(f);\n    return 0;\n}", "file": "save.c"},
  {"h": "القراءة"},
  {"code": "#include <stdio.h>\n\ntypedef struct { char name[32]; int score; } Student;\n\nint main(void) {\n    Student list[10];\n    int count = 0;\n    char line[128];\n\n    FILE *f = fopen(\"students.txt\", \"r\");\n    if (f == NULL) {\n        return 1;\n    }\n\n    while (count < 10 && fgets(line, sizeof(line), f) != NULL) {\n        if (sscanf(line, \"%31[^,],%d\", list[count].name, &list[count].score) == 2) {\n            count++;\n        }\n    }\n\n    fclose(f);\n    printf(\"قرأنا %d طالب\\n\", count);\n    return 0;\n}", "file": "load.c"},
  {"p": "`%31[^,]` بتقرا لحد الفاصلة بحد أقصى ٣١ حرف. الفحص `== 2` بيتأكد إن السطر فيه الاسم والدرجة، وأي سطر تالف بيتخطى."},
  {"h": "المتوسط"},
  {"code": "#include <stdio.h>\n\ntypedef struct { char name[32]; int score; } Student;\n\ndouble average(const Student *list, int count) {\n    if (count == 0) {\n        return 0;\n    }\n\n    int total = 0;\n    for (int i = 0; i < count; i++) {\n        total += list[i].score;\n    }\n    return (double)total / count;\n}", "file": "stats.c"},
  {"tip": "خلي صيغة الملف بسيطة وواضحة (سطر لكل سجل، فاصلة بين الحقول). تقدر تفتحها في أي محرر وتتأكد منها بنفسك."},
  {"warn": "`%s` مع `scanf` بدون حد بيكتب بره المصفوفة. استخدم `%31[^,]` أو `%31s` دايماً مع مصفوفة ٣٢."}
 ],
 "quiz": [
  {"q": "إيه فايدة %31[^,]؟", "o": ["قراءة لحد الفاصلة بحد أقصى", "قراءة رقم", "قراءة سطر كامل", "طباعة"], "a": 0, "why": "بتمنع تجاوز حجم المصفوفة."},
  {"q": "ليه نفحص sscanf == 2؟", "o": ["للتأكد من قراءة الحقلين", "للسرعة", "لأنها بترجع نص", "لتحويل النوع"], "a": 0, "why": "بيتأكد إن السطر صالح."},
  {"q": "إيه صيغة الملف المقترحة؟", "o": ["سطر لكل سجل وحقول مفصولة بفاصلة", "ملف ثنائي", "سطر واحد طويل", "بدون فواصل"], "a": 0, "why": "بسيطة وقابلة للفحص."}
 ]
},
{
 "id": 37, "phase": "المشاريع", "min": 16, "video": "",
 "title": "مشروع: قائمة مرتبطة",
 "blocks": [
  {"p": "القائمة المرتبطة بتحجز عقدة لكل عنصر، وكل عقدة بتشاور على اللي بعدها. مفيدة لما الحجم مش معروف والزيادة والحذف متكررين."},
  {"h": "العقدة"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\ntypedef struct Node {\n    int value;\n    struct Node *next;\n} Node;", "file": "node.h"},
  {"h": "الإضافة في الأول"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\ntypedef struct Node { int value; struct Node *next; } Node;\n\nNode *push(Node *head, int value) {\n    Node *node = malloc(sizeof(*node));\n    if (node == NULL) {\n        return head;\n    }\n\n    node->value = value;\n    node->next = head;\n    return node;\n}", "file": "push.c"},
  {"h": "الطباعة"},
  {"code": "#include <stdio.h>\n\ntypedef struct Node { int value; struct Node *next; } Node;\n\nvoid print_list(const Node *head) {\n    for (const Node *cur = head; cur != NULL; cur = cur->next) {\n        printf(\"%d\\n\", cur->value);\n    }\n}", "file": "print.c"},
  {"h": "الحذف والتحرير"},
  {"code": "#include <stdlib.h>\n\ntypedef struct Node { int value; struct Node *next; } Node;\n\nvoid free_list(Node *head) {\n    while (head != NULL) {\n        Node *next = head->next;\n        free(head);\n        head = next;\n    }\n}", "file": "free_list.c"},
  {"p": "لازم تحفظ `next` قبل `free`، وإلا مش هتعرف تكمل. ده نمط ثابت في تحرير القوايم المرتبطة."},
  {"h": "البحث"},
  {"code": "#include <stdio.h>\n\ntypedef struct Node { int value; struct Node *next; } Node;\n\nNode *find(Node *head, int value) {\n    for (Node *cur = head; cur != NULL; cur = cur->next) {\n        if (cur->value == value) {\n            return cur;\n        }\n    }\n    return NULL;\n}", "file": "find.c"},
  {"tip": "ارسم القائمة على ورق قبل ما تكتب كود الحذف. أغلب الأخطاء في المؤشرات بتتحل بالرسم."},
  {"warn": "من غير `free_list`، كل عقدة بتفضل محجوزة بعد نهاية البرنامج. التسريب في القوايم المرتبطة أشهر من أي مكان تاني."}
 ],
 "quiz": [
  {"q": "إيه اللي بيشاور عليه next في آخر عقدة؟", "o": ["NULL", "أول عقدة", "العقدة السابقة", "نفسها"], "a": 0, "why": "NULL بتحدد نهاية القائمة."},
  {"q": "ليه بنحفظ next قبل free؟", "o": ["عشان نكمل بعد التحرير", "للسرعة", "لأن free بتمسحها", "لأنها مطلوبة"], "a": 0, "why": "بعد free مش تقدر تقرا العقدة."},
  {"q": "إمتى القائمة المرتبطة أنسب من المصفوفة؟", "o": ["لما الحجم مش معروف والإضافة والحذف متكررين", "لما الحجم ثابت", "لما البيانات أرقام", "دايماً"], "a": 0, "why": "الإضافة بتكلفة ثابتة بدون نسخ."}
 ]
},
{
 "id": 38, "phase": "المشاريع", "min": 14, "video": "",
 "title": "مشروع: مكتبة صغيرة قابلة لإعادة الاستخدام",
 "blocks": [
  {"p": "تجميع الدوال المشتركة في مكتبة بملف رأس وملف تنفيذ، وربطها بأكتر من برنامج."},
  {"h": "الرأس"},
  {"code": "#ifndef TEXT_H\n#define TEXT_H\n\nint count_words(const char *text);\nint count_chars(const char *text);\nvoid to_upper(char *text);\n\n#endif", "file": "text.h"},
  {"h": "التنفيذ"},
  {"code": "#include \"text.h\"\n\nint count_chars(const char *text) {\n    int count = 0;\n    while (text[count] != '\\0') {\n        count++;\n    }\n    return count;\n}\n\nint count_words(const char *text) {\n    int words = 0;\n    int in_word = 0;\n\n    for (int i = 0; text[i] != '\\0'; i++) {\n        if (text[i] == ' ') {\n            in_word = 0;\n        } else if (!in_word) {\n            in_word = 1;\n            words++;\n        }\n    }\n\n    return words;\n}\n\nvoid to_upper(char *text) {\n    for (int i = 0; text[i] != '\\0'; i++) {\n        if (text[i] >= 'a' && text[i] <= 'z') {\n            text[i] = (char)(text[i] - 32);\n        }\n    }\n}", "file": "text.c"},
  {"h": "الاستخدام"},
  {"code": "#include <stdio.h>\n#include \"text.h\"\n\nint main(void) {\n    char title[] = \"beshoy platform\";\n\n    printf(\"%d\\n\", count_words(title));\n    printf(\"%d\\n\", count_chars(title));\n\n    to_upper(title);\n    printf(\"%s\\n\", title);\n\n    return 0;\n}", "file": "main.c"},
  {"h": "مكتبة ثابتة"},
  {"list": ["`gcc -c text.c -o text.o` ترجمة.", "`ar rcs libtext.a text.o` تكوين المكتبة.", "`gcc main.c -L. -ltext -o app` الربط."]},
  {"h": "الاختبار"},
  {"code": "#include <assert.h>\n#include \"text.h\"\n\nint main(void) {\n    assert(count_chars(\"abc\") == 3);\n    assert(count_words(\"a b c\") == 3);\n    assert(count_words(\"\") == 0);\n    return 0;\n}", "file": "test_text.c"},
  {"tip": "المكتبة اللي بتتختبر لوحدها بتبقى موثوقة. اكتب اختبار صغير لكل دالة في الرأس قبل ما تستخدمها في البرنامج الكبير."},
  {"warn": "كل دالة في المكتبة لازم تتحقق من المؤشرات الفاضية أو توثّق إنها مش مسموحة. مكتبة بتكسر على `NULL` بتسبب أعطال في كل مكان."}
 ],
 "quiz": [
  {"q": "إيه فايدة ملف الرأس في المكتبة؟", "o": ["بيصرّح بالدوال لمستخدمي المكتبة", "بيحتوي التنفيذ", "بيشغّل الاختبارات", "بيحذف الملفات"], "a": 0, "why": "المستخدم بيضم الرأس وياخد التنفيذ من المكتبة."},
  {"q": "إيه الأمر اللي بيعمل مكتبة ثابتة؟", "o": ["ar rcs", "gcc -c", "make", "gdb"], "a": 0, "why": "ar بيجمع ملفات الكائن."},
  {"q": "ليه نكتب اختبار للمكتبة؟", "o": ["للتأكد إن كل دالة شغالة قبل الاستخدام", "لتسريع البناء", "لتقليل الحجم", "لتجميل الكود"], "a": 0, "why": "المكتبة بتُستخدم في أماكن كتير."}
 ]
},
{
 "id": 39, "phase": "المشاريع", "min": 14, "video": "",
 "title": "اختبار الدوال في C",
 "blocks": [
  {"p": "C مفيش فيها إطار اختبار مدمج، لكن `assert` بتكفي لاختبار الوحدات. الفكرة: دالة لكل حالة، ومقارنة الناتج بالمطلوب."},
  {"h": "اختبار بسيط"},
  {"code": "#include <stdio.h>\n#include <assert.h>\n\nint add(int a, int b) { return a + b; }\n\nvoid test_add(void) {\n    assert(add(2, 3) == 5);\n    assert(add(-1, 1) == 0);\n    assert(add(0, 0) == 0);\n}\n\nint main(void) {\n    test_add();\n    printf(\"كل الاختبارات نجحت\\n\");\n    return 0;\n}", "file": "test.c"},
  {"h": "اختبار بدالة تحقق"},
  {"code": "#include <stdio.h>\n\nint failures = 0;\n\nvoid check(int condition, const char *name) {\n    if (!condition) {\n        printf(\"فشل: %s\\n\", name);\n        failures++;\n    }\n}\n\nint add(int a, int b) { return a + b; }\n\nint main(void) {\n    check(add(2, 3) == 5, \"جمع عادي\");\n    check(add(-1, 1) == 0, \"جمع سالب\");\n\n    printf(\"فشل %d اختبار\\n\", failures);\n    return failures == 0 ? 0 : 1;\n}", "file": "check.c"},
  {"p": "دالة `check` بتكمل بعد الفشل وبتعد الفشل، فتشوف كل المشاكل في مرة واحدة بدل ما تتوقف عند أول واحدة."},
  {"h": "الحالات المهمة"},
  {"list": ["القيم العادية.", "الصفر والسالب.", "الحد الأقصى.", "المؤشر الفاضي (لو مسموح).", "القايمة الفاضية."]},
  {"h": "تشغيل الاختبارات"},
  {"p": "`make test` هدف بيبني ملف الاختبار ويشغّله. لو رجّع كود غير صفر، البناء بيفشل، وده بيمنع دمج كود مكسور."},
  {"tip": "اكتب اختبار لكل دالة فيها منطق. الدوال اللي بتقرا ملف أو بتطبع مش محتاجة تغطية كاملة، لكن الحساب لازم."},
  {"warn": "الاختبار اللي بيعدّي وانت مش متأكد إنه بيفحص حاجة، غالباً مش بيفحص. غيّر الدالة عمداً وشوف الاختبار بيفشل."}
 ],
 "quiz": [
  {"q": "إيه فايدة assert في الاختبار؟", "o": ["بتوقف عند أول فشل", "بتطبع النتائج", "بتحفظ البيانات", "بتسرّع"], "a": 0, "why": "بتكشف الفشل فوراً."},
  {"q": "ليه نستخدم دالة check بدل assert؟", "o": ["بتكمل بعد الفشل وتعد كل المشاكل", "أسرع", "بتطبع أكثر", "بتوقف البرنامج"], "a": 0, "why": "بتشوف كل الفشل في مرة."},
  {"q": "إيه علامة نجاح الاختبارات في الأمر؟", "o": ["كود خروج صفر", "طباعة نص", "ملف ناتج", "لا شيء"], "a": 0, "why": "الأدوات بتعتمد على كود الخروج."}
 ]
},
{
 "id": 40, "phase": "المشاريع", "min": 14, "video": "",
 "title": "خطة اللي بعده بعد C",
 "blocks": [
  {"p": "بعد الأربعين درس، بقيت فاهم الذاكرة والمؤشرات والبناء. دي أقوى أساس لأي لغة أو نظام بعد كده."},
  {"h": "المسارات"},
  {"list": ["C++: نفس الأساس مع كائنات ومكتبة قياسية أوسع.", "الأنظمة المدمجة: تحكم في العتاد وذاكرة محدودة.", "أنظمة التشغيل: مؤشرات وذاكرة وإدارة عمليات.", "الأمن: تحليل الذاكرة والثغرات."]},
  {"h": "عادات بتحافظ على المستوى"},
  {"list": ["ترجم بـ`-Wall -Wextra` دايماً.", "جرّب بـAddressSanitizer مع أي كود ذاكرة.", "حرر كل حاجة حجزتها.", "اقرا التحذير قبل ما تكتب سطر جديد.", "قسّم المشروع لملفات من أول يوم."]},
  {"h": "مشروع تخرّج"},
  {"code": "#include <stdio.h>\n#include <stdlib.h>\n\ntypedef struct Node { int value; struct Node *next; } Node;\n\nint main(void) {\n    Node *head = NULL;\n\n    for (int i = 1; i <= 3; i++) {\n        Node *node = malloc(sizeof(*node));\n        if (node == NULL) {\n            return 1;\n        }\n        node->value = i;\n        node->next = head;\n        head = node;\n    }\n\n    for (Node *cur = head; cur != NULL; cur = cur->next) {\n        printf(\"%d\\n\", cur->value);\n    }\n\n    while (head != NULL) {\n        Node *next = head->next;\n        free(head);\n        head = next;\n    }\n\n    return 0;\n}", "file": "final.c"},
  {"p": "المشروع ده فيه حجز، ربط، مرور، وتحرير. لو قدرت تكتبه وتشرحه سطر بسطر، انت جاهز للمرحلة اللي بعدها."},
  {"h": "إزاي تعرف إنك جاهز"},
  {"p": "لما تقدر تكتب برنامج بمؤشرات من غير ما تسأل، وتلاقي أخطاء الذاكرة بأداة، وتفهم رسالة المترجم من أول قراءة."},
  {"tip": "اللغة اللي بعد C مش مهمة زي الممارسة. اكتب برامج صغيرة كتير، وكل واحد يعلّمك حاجة عن الذاكرة."},
  {"warn": "متقولش «شغال على جهازي» كفاية. C بتخبي أخطاء كتير، والأدوات هي اللي بتفرق بين شغال فعلاً وشغال بالحظ."}
 ],
 "quiz": [
  {"q": "إيه أهم أداة لكود C فيه ذاكرة؟", "o": ["AddressSanitizer", "محرر نصوص", "git", "make"], "a": 0, "why": "بتكشف أخطاء الذاكرة."},
  {"q": "إيه الخطوة المنطقية بعد C؟", "o": ["C++ أو الأنظمة", "تعلّم CSS", "مفيش", "SQL بس"], "a": 0, "why": "نفس الأساس بيمتد للاتنين."},
  {"q": "إيه علامة الجاهزية؟", "o": ["كتابة برنامج بمؤشرات وتحرير صح بدون مساعدة", "حفظ الأوامر", "إنهاء الدروس", "معرفة كل المكتبات"], "a": 0, "why": "الممارسة المستقلة هي المعيار."}
 ]
}
]

EX = {
 31: {
  'brief': 'اكتب برنامج صغير فيه دالة total، وعلّق فوقه بأمر الترجمة بمعلومات التصحيح -g، وعلّق بأوامر gdb: break وrun وnext وprint.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* gcc -g -Wall app.c -o app */\n    /* gdb ./app → break main → run → next → print sum */\n\n    #include <stdio.h>\n\n    int total(int *values, int count) {\n        int sum = 0;\n        for (int i = 0; i < count; i++) {\n            sum += values[i];\n        }\n        return sum;\n    }\n\n    int main(void) {\n        int scores[3] = {70, 95, 80};\n        printf("%d\\n", total(scores, 3));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه أمر ترجمة بـ-g', 'js': "return /gcc -g/.test(code);"},
    {'t': 'فيه أوامر gdb', 'js': "return /break main/.test(code)&&/run/.test(code)&&/print/.test(code);"},
    {'t': 'فيه دالة total بحلقة', 'js': "return /int total\\(int \\*values, int count\\)/.test(code)&&/for \\(int i = 0/.test(code);"},
  ]},
 32: {
  'brief': 'اكتب برنامج بيحجز ذاكرة ويحررها صح، وعلّق بأمر الترجمة بـ-fsanitize=address وأمر valgrind، وبيّن في تعليق إن التسريب مش بيظهر في التشغيل العادي.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* gcc -fsanitize=address -g ok.c -o ok */\n    /* valgrind --leak-check=full ./ok */\n    /* التسريب مش بيظهر في التشغيل العادي، الأدوات هي اللي بتكشفه */\n\n    #include <stdio.h>\n    #include <stdlib.h>\n\n    int main(void) {\n        int count = 4;\n        int *values = malloc((size_t)count * sizeof(*values));\n        if (values == NULL) {\n            return 1;\n        }\n\n        for (int i = 0; i < count; i++) {\n            values[i] = i;\n        }\n\n        printf("%d\\n", values[0]);\n        free(values);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه أمر sanitize', 'js': "return /-fsanitize=address/.test(code);"},
    {'t': 'فيه أمر valgrind', 'js': "return /valgrind --leak-check=full/.test(code);"},
    {'t': 'فيه حجز وتحرير', 'js': "return /malloc\\(/.test(code)&&/free\\(values\\)/.test(code);"},
  ]},
 33: {
  'brief': 'اكتب دالة average فيها assert على المؤشر والعدد، ودالة percent بتعالج القسمة على صفر بإرجاع ٠، وبيّن الحالة الطرفية في تعليق.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <assert.h>\n\n    int average(int *values, int count) {\n        assert(values != NULL);\n        assert(count > 0);\n\n        int total = 0;\n        for (int i = 0; i < count; i++) {\n            total += values[i];\n        }\n        return total / count;\n    }\n\n    int percent(int done, int total) {\n        if (total == 0) {   /* الحالة الطرفية: قسمة على صفر */\n            return 0;\n        }\n        return (done * 100) / total;\n    }\n\n    int main(void) {\n        int scores[2] = {80, 90};\n        printf("%d %d\\n", average(scores, 2), percent(0, 0));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه assert على المؤشر والعدد', 'js': "return /assert\\(values != NULL\\)/.test(code)&&/assert\\(count > 0\\)/.test(code);"},
    {'t': 'percent بتعالج الصفر', 'js': "return /if \\(total == 0\\)/.test(code);"},
    {'t': 'فيه تعليق عن الحالة الطرفية', 'js': "return /طرفية/.test(code);"},
  ]},
 34: {
  'brief': 'اكتب دالة divide بترجع ١ للنجاح و٠ للفشل وبتاخد مؤشر للنتيجة، وواجهة scanf بتقرا رقمين وعملية مع فحص النتيجة، وswitch على العملية.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': "<!DOCTYPE html>\n<html lang=\"ar\" dir=\"rtl\">\n<head>\n  <meta charset=\"utf-8\">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id=\"out\"></pre>\n  <script type=\"text/plain\">\n#include <stdio.h>\n\nint divide(int a, int b, int *result) {\n    if (b == 0) {\n        return 0;\n    }\n    *result = a / b;\n    return 1;\n}\n\nint main(void) {\n    int a = 0, b = 0, result = 0;\n    char op = 0;\n\n    if (scanf(\"%d %c %d\", &a, &op, &b) != 3) {\n        printf(\"مدخل غير صالح\\n\");\n        return 1;\n    }\n\n    switch (op) {\n        case '+': result = a + b; break;\n        case '-': result = a - b; break;\n        case '*': result = a * b; break;\n        case '/':\n            if (!divide(a, b, &result)) {\n                printf(\"مش ممكن نقسم على صفر\\n\");\n                return 1;\n            }\n            break;\n        default:\n            printf(\"عملية غير معروفة\\n\");\n            return 1;\n    }\n\n    printf(\"%d\\n\", result);\n    return 0;\n}\n  </script>\n</body>\n</html>",
  'tests': [
    {'t': 'فيه divide بترجع حالة', 'js': "return /int divide\\(int a, int b, int \\*result\\)/.test(code)&&/\\*result = a \\/ b;/.test(code);"},
    {'t': 'فيه scanf بفحص', 'js': "return /scanf\\(\"%d %c %d\", &a, &op, &b\\) != 3/.test(code);"},
    {'t': 'فيه switch على العملية', 'js': "return /switch \\(op\\)/.test(code)&&/case '\\/'/.test(code);"},
  ]},
 35: {
  'brief': 'اكتب دالة count_words بتاخد FILE * وبترجع عدد الكلمات باستخدام in_word، وmain بيفتح الملف ويتحقق من NULL ويطبع النتيجة ويقفل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int count_words(FILE *f) {\n        int words = 0;\n        int in_word = 0;\n        int ch = 0;\n\n        while ((ch = fgetc(f)) != EOF) {\n            if (ch == \' \' || ch == \'\\n\' || ch == \'\\t\') {\n                in_word = 0;\n            } else if (!in_word) {\n                in_word = 1;\n                words++;\n            }\n        }\n\n        return words;\n    }\n\n    int main(void) {\n        FILE *f = fopen("notes.txt", "r");\n        if (f == NULL) {\n            perror("fopen");\n            return 1;\n        }\n\n        printf("%d\\n", count_words(f));\n        fclose(f);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة على FILE *', 'js': "return /int count_words\\(FILE \\*f\\)/.test(code);"},
    {'t': 'فيه in_word وحلقة fgetc', 'js': "return /in_word/.test(code)&&/fgetc\\(f\\)/.test(code)&&/!= EOF/.test(code);"},
    {'t': 'main بيفحص NULL ويقفل', 'js': "return /f == NULL/.test(code)&&/fclose\\(f\\)/.test(code);"},
  ]},
 36: {
  'brief': 'اعمل بنية Student، واكتب سجلات بفاصلة في ملف بـfprintf، واقراها بـfgets وsscanf بنمط %31[^,] مع فحص == 2، واحسب المتوسط بدالة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    typedef struct {\n        char name[32];\n        int score;\n    } Student;\n\n    double average(const Student *list, int count) {\n        if (count == 0) {\n            return 0;\n        }\n\n        int total = 0;\n        for (int i = 0; i < count; i++) {\n            total += list[i].score;\n        }\n        return (double)total / count;\n    }\n\n    int main(void) {\n        Student list[10];\n        int count = 0;\n        char line[128];\n\n        FILE *f = fopen("students.txt", "r");\n        if (f == NULL) {\n            return 1;\n        }\n\n        while (count < 10 && fgets(line, sizeof(line), f) != NULL) {\n            if (sscanf(line, "%31[^,],%d", list[count].name, &list[count].score) == 2) {\n                count++;\n            }\n        }\n\n        fclose(f);\n        printf("%d %.1f\\n", count, average(list, count));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه بنية Student', 'js': "return /typedef struct \\{/.test(code)&&/\\} Student;/.test(code);"},
    {'t': 'القراءة بنمط آمن وفحص', 'js': "return /%31\\[\\^,\\],%d/.test(code)&&/== 2/.test(code);"},
    {'t': 'فيه دالة متوسط', 'js': "return /double average\\(const Student \\*list, int count\\)/.test(code);"},
  ]},
 37: {
  'brief': 'اعمل Node فيها value وnext، ودالة push بتحجز عقدة وتحطها في الأول، ودالة free_list بتحرر كل العقد مع حفظ next قبل free.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <stdlib.h>\n\n    typedef struct Node {\n        int value;\n        struct Node *next;\n    } Node;\n\n    Node *push(Node *head, int value) {\n        Node *node = malloc(sizeof(*node));\n        if (node == NULL) {\n            return head;\n        }\n\n        node->value = value;\n        node->next = head;\n        return node;\n    }\n\n    void free_list(Node *head) {\n        while (head != NULL) {\n            Node *next = head->next;\n            free(head);\n            head = next;\n        }\n    }\n\n    int main(void) {\n        Node *head = NULL;\n        head = push(head, 1);\n        head = push(head, 2);\n\n        printf("%d\\n", head->value);\n        free_list(head);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه عقدة بمؤشر لنفسها', 'js': "return /struct Node \\*next;/.test(code);"},
    {'t': 'push بتحجز وتربط', 'js': "return /node->next = head;/.test(code)&&/return node;/.test(code);"},
    {'t': 'free_list بتحفظ next قبل free', 'js': "return /Node \\*next = head->next;/.test(code)&&/free\\(head\\);/.test(code);"},
  ]},
 38: {
  'brief': 'اعمل رأس بحماية فيه تصريحات count_chars وcount_words وto_upper، وملف تنفيذ بيعرفهم، وmain بيستخدمهم، واكتب اختبار بـassert.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* text.h */\n    #ifndef TEXT_H\n    #define TEXT_H\n\n    int count_chars(const char *text);\n    int count_words(const char *text);\n    void to_upper(char *text);\n\n    #endif\n\n    /* text.c */\n    #include "text.h"\n\n    int count_chars(const char *text) {\n        int count = 0;\n        while (text[count] != \'\\0\') {\n            count++;\n        }\n        return count;\n    }\n\n    int count_words(const char *text) {\n        int words = 0;\n        int in_word = 0;\n        for (int i = 0; text[i] != \'\\0\'; i++) {\n            if (text[i] == \' \') {\n                in_word = 0;\n            } else if (!in_word) {\n                in_word = 1;\n                words++;\n            }\n        }\n        return words;\n    }\n\n    /* test_text.c */\n    #include <assert.h>\n    #include "text.h"\n\n    void test_text(void) {\n        assert(count_chars("abc") == 3);\n        assert(count_words("a b c") == 3);\n        assert(count_words("") == 0);\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه رأس بحماية وتصريحات', 'js': "return /#ifndef TEXT_H/.test(code)&&/int count_words\\(const char \\*text\\);/.test(code);"},
    {'t': 'فيه تنفيذ للدوال', 'js': "return /int count_chars\\(const char \\*text\\) \\{/.test(code)&&/while \\(text\\[count\\] != /.test(code);"},
    {'t': 'فيه اختبار assert', 'js': "return /#include <assert\\.h>/.test(code)&&/assert\\(count_chars/.test(code);"},
  ]},
 39: {
  'brief': 'اكتب دالة check بتعد الفشل وبتطبع اسم الاختبار، واختبارات لدالة add بحالات عادية وسالبة وصفر، وmain بيرجع كود غير صفر لو فيه فشل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int failures = 0;\n\n    void check(int condition, const char *name) {\n        if (!condition) {\n            printf("فشل: %s\\n", name);\n            failures++;\n        }\n    }\n\n    int add(int a, int b) {\n        return a + b;\n    }\n\n    int main(void) {\n        check(add(2, 3) == 5, "جمع عادي");\n        check(add(-1, 1) == 0, "جمع سالب");\n        check(add(0, 0) == 0, "جمع صفر");\n\n        printf("فشل %d اختبار\\n", failures);\n        return failures == 0 ? 0 : 1;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة check بعداد', 'js': "return /void check\\(int condition, const char \\*name\\)/.test(code)&&/failures\\+\\+/.test(code);"},
    {'t': 'فيه ٣ اختبارات', 'js': "return (code.match(/check\\(add/g)||[]).length>=3;"},
    {'t': 'بيرجع كود غير صفر عند الفشل', 'js': "return /return failures == 0 \\? 0 : 1;/.test(code);"},
  ]},
 40: {
  'brief': 'اكتب برنامج بيبني قائمة مرتبطة بثلاث عقد، يطبعها، ويحررها كلها، وبيّن في تعليق أهم عادة من أدوات C.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    /* العادة الأهم: ترجم بـ-Wall -Wextra وجرّب بـAddressSanitizer */\n\n    #include <stdio.h>\n    #include <stdlib.h>\n\n    typedef struct Node {\n        int value;\n        struct Node *next;\n    } Node;\n\n    int main(void) {\n        Node *head = NULL;\n\n        for (int i = 1; i <= 3; i++) {\n            Node *node = malloc(sizeof(*node));\n            if (node == NULL) {\n                return 1;\n            }\n            node->value = i;\n            node->next = head;\n            head = node;\n        }\n\n        for (Node *cur = head; cur != NULL; cur = cur->next) {\n            printf("%d\\n", cur->value);\n        }\n\n        while (head != NULL) {\n            Node *next = head->next;\n            free(head);\n            head = next;\n        }\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه بناء قائمة بحلقة', 'js': "return /node->next = head;/.test(code)&&/head = node;/.test(code);"},
    {'t': 'فيه مرور وطباعة', 'js': "return /for \\(Node \\*cur = head; cur != NULL; cur = cur->next\\)/.test(code);"},
    {'t': 'فيه تحرير كامل', 'js': "return /Node \\*next = head->next;/.test(code)&&/free\\(head\\);/.test(code);"},
  ]},
}
