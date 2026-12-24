# -*- coding: utf-8 -*-
# كورس C — الدروس 1 إلى 10

LESSONS = [
{
 "id": 1, "phase": "البداية", "min": 12, "video": "",
 "title": "C إيه وليه لسه بتتعلم",
 "blocks": [
  {"p": "C لغة قريبة من الجهاز: بتتحول لكود آلة، وبتديك تحكم مباشر في الذاكرة. أنظمة التشغيل وقواعد البيانات والمترجمات والأجهزة الصغيرة مكتوبة بيها."},
  {"h": "أول برنامج"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    printf(\"أهلاً بيك في C\\n\");\n    return 0;\n}", "file": "hello.c"},
  {"p": "`#include <stdio.h>` بتضيف مكتبة الإدخال والإخراج، و`main` هي نقطة البداية، و`return 0` معناها إن البرنامج خلص بنجاح."},
  {"h": "الترجمة والتشغيل"},
  {"list": ["`gcc hello.c -o hello` بتترجم وتعمل ملف تنفيذي.", "`./hello` بتشغّل البرنامج على لينكس وماك.", "`hello.exe` على ويندوز."]},
  {"h": "الفرق عن Python"},
  {"list": ["الأنواع مكتوبة صريح: `int` و`double` و`char`.", "الذاكرة بتتحكم فيها بنفسك.", "مفيش جمع تلقائي للنصوص.", "المترجم بيمسك أخطاء قبل التشغيل."]},
  {"h": "الأنواع في C"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int count = 3;\n    double price = 12.5;\n    char grade = 'A';\n\n    printf(\"%d %.2f %c\\n\", count, price, grade);\n    return 0;\n}", "file": "types.c"},
  {"tip": "اكتب واترجم كل مثال بإيدك. C بتعلمك تفهم إيه اللي بيحصل فعلاً، وده اللي بيفرق بعدين."},
  {"warn": "C مش بتسامح: قراءة من ذاكرة غلط ممكن توقّع البرنامج أو تعمل نتيجة عشوائية بدون رسالة خطأ. الانتباه هنا جزء من اللغة."}
 ],
 "quiz": [
  {"q": "إيه نقطة بداية أي برنامج C؟", "o": ["main", "start", "begin", "init"], "a": 0, "why": "التنفيذ بيبدأ من دالة main."},
  {"q": "إيه وظيفة #include <stdio.h>؟", "o": ["بتضيف تعريفات الإدخال والإخراج", "بتشغّل البرنامج", "بتنشئ ملف", "بتعرّف متغير"], "a": 0, "why": "بتحتوي تعريفات printf وغيرها."},
  {"q": "إيه الأمر اللي بيترجم ملف C؟", "o": ["gcc file.c -o file", "python file.c", "run file.c", "c file.c"], "a": 0, "why": "gcc هو المترجم."}
 ]
},
{
 "id": 2, "phase": "البداية", "min": 13, "video": "",
 "title": "المتغيرات والأنواع في C",
 "blocks": [
  {"p": "في C لازم تعلن نوع كل متغير قبل استخدامه. النوع بيحدد الحجم في الذاكرة والعمليات المسموحة."},
  {"h": "الأنواع الأساسية"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int age = 22;\n    long population = 1000000L;\n    float ratio = 0.75f;\n    double precise = 3.141592653589793;\n    char letter = 'A';\n\n    printf(\"%d %ld %f %f %c\\n\", age, population, ratio, precise, letter);\n    return 0;\n}", "file": "types.c"},
  {"h": "الأحجام"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    printf(\"int: %zu bytes\\n\", sizeof(int));\n    printf(\"double: %zu bytes\\n\", sizeof(double));\n    printf(\"char: %zu bytes\\n\", sizeof(char));\n    return 0;\n}", "file": "sizes.c"},
  {"p": "`sizeof` بترجع الحجم بالبايت. الأحجام بتختلف بين الأنظمة، فمتكتبش أرقام ثابتة في الكود."},
  {"h": "الإعلان والتهيئة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int total = 0;          /* تهيئة */\n    int count;              /* غير مهيأ */\n    count = 5;              /* تعيين بعدين */\n\n    total = count * 2;\n    printf(\"%d\\n\", total);\n    return 0;\n}", "file": "init.c"},
  {"p": "المتغير غير المهيأ بيحتوي قيمة عشوائية من الذاكرة. ده أشهر سبب لنتايج غريبة في C، ومش بيطلع رسالة خطأ."},
  {"h": "الثوابت"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    const int MAX_LESSONS = 50;\n    printf(\"%d\\n\", MAX_LESSONS);\n    return 0;\n}", "file": "const.c"},
  {"tip": "هيّئ كل متغير وقت إعلانه. `int total = 0;` أوضح وأأمن من إعلان وبعدين تعيين في مكان تاني."},
  {"warn": "`%d` للـint و`%f` للـdouble و`%c` للـchar. استخدام تنسيق غلط مع نوع غلط بيطبع قيم غريبة أو بيهنج."}
 ],
 "quiz": [
  {"q": "إيه اللي بيحتويه المتغير غير المهيأ؟", "o": ["قيمة عشوائية من الذاكرة", "صفر دايماً", "NULL", "آخر قيمة"], "a": 0, "why": "C مش بتصفّر الذاكرة تلقائياً."},
  {"q": "إيه وظيفة sizeof؟", "o": ["بترجع الحجم بالبايت", "بترجع القيمة", "بتحذف المتغير", "بتطبع"], "a": 0, "why": "بتحسب حجم النوع أو المتغير."},
  {"q": "إيه التنسيق الصح للـdouble في printf؟", "o": ["%f", "%d", "%c", "%s"], "a": 0, "why": "الـdouble بيتطبع بـ%f."}
 ]
},
{
 "id": 3, "phase": "البداية", "min": 13, "video": "",
 "title": "printf وscanf: الكلام مع المستخدم",
 "blocks": [
  {"p": "`printf` بتطبع، و`scanf` بتقرا. الاتنين بيستخدموا تنسيقات لازم تطابق الأنواع، وإلا النتيجة تبقى غلط."},
  {"h": "printf"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int lessons = 50;\n    double price = 19.5;\n\n    printf(\"الدروس: %d\\n\", lessons);\n    printf(\"السعر: %.2f\\n\", price);\n    printf(\"نسبة: %d%%\\n\", 75);\n    return 0;\n}", "file": "printf.c"},
  {"h": "scanf"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int age = 0;\n\n    printf(\"اكتب عمرك: \");\n    if (scanf(\"%d\", &age) != 1) {\n        printf(\"مدخل غير صالح\\n\");\n        return 1;\n    }\n\n    printf(\"عمرك %d\\n\", age);\n    return 0;\n}", "file": "scanf.c"},
  {"p": "`&age` بتبعت عنوان المتغير عشان `scanf` تكتب فيه. من غير `&` البرنامج بيكسر أو بيكتب في مكان غلط."},
  {"h": "فحص النتيجة"},
  {"p": "`scanf` بترجع عدد القيم اللي قراتها. لو رجعت أقل من المطلوب، المدخل مش بالشكل المتوقع. الفحص ده ضروري مع أي إدخال من المستخدم."},
  {"h": "قراءة نص"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    char name[32];\n\n    printf(\"اسمك: \");\n    if (scanf(\"%31s\", name) == 1) {\n        printf(\"أهلاً %s\\n\", name);\n    }\n    return 0;\n}", "file": "name.c"},
  {"p": "`%31s` بتحدد أقصى عدد حروف عشان مايتكتبش أكتر من حجم المصفوفة. من غير الحد ده، الإدخال الطويل بيكتب بره المصفوفة."},
  {"tip": "أي `scanf` مع مستخدم لازم يبقى معاها فحص للنتيجة وحد أقصى للنص. ده الفرق بين برنامج بيتحمل الخطأ وبرنامج بيكسر."},
  {"warn": "`scanf(\"%d\")` بتسيب حرف السطر الجديد في المدخل، وده بيلخبط أي قراءة نص بعدها. خد بالك من ترتيب القراءات."}
 ],
 "quiz": [
  {"q": "ليه بنستخدم & مع scanf؟", "o": ["عشان نبعت عنوان المتغير", "عشان نطبع", "عشان نحجز ذاكرة", "عشان نحول النوع"], "a": 0, "why": "scanf بتحتاج مكان تكتب فيه."},
  {"q": "إيه اللي بترجعه scanf؟", "o": ["عدد القيم اللي قراتها", "نص المدخل", "طول المدخل", "دائماً 0"], "a": 0, "why": "الفحص بيعتمد على العدد."},
  {"q": "إيه فايدة %31s؟", "o": ["بتمنع كتابة أكتر من حجم المصفوفة", "بتقرا ٣١ كلمة", "بتطبع ٣١ حرف", "بتحدد النوع"], "a": 0, "why": "بتحدد أقصى عرض للنص."}
 ]
},
{
 "id": 4, "phase": "البداية", "min": 12, "video": "",
 "title": "العمليات الحسابية في C",
 "blocks": [
  {"p": "العمليات في C زي باقي اللغات، لكن فيه تفاصيل مهمة: القسمة بين الأعداد الصحيحة، وتحويل الأنواع."},
  {"h": "الأساسيات"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int a = 7, b = 2;\n\n    printf(\"%d\\n\", a + b);\n    printf(\"%d\\n\", a - b);\n    printf(\"%d\\n\", a * b);\n    printf(\"%d\\n\", a / b);      /* 3 مش 3.5 */\n    printf(\"%d\\n\", a % b);\n    return 0;\n}", "file": "math.c"},
  {"p": "القسمة بين عددين صحيحين بترجع عدد صحيح. عشان تحصل على الكسر، لازم واحد على الأقل يكون `double`."},
  {"h": "القسمة العشرية"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int a = 7, b = 2;\n    double result = (double)a / b;\n    printf(\"%.2f\\n\", result);\n    return 0;\n}", "file": "divide.c"},
  {"h": "الاختصارات"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int total = 10;\n    total += 5;\n    total -= 3;\n    total *= 2;\n    total /= 4;\n    printf(\"%d\\n\", total);\n    return 0;\n}", "file": "short.c"},
  {"h": "الزيادة والنقصان"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int i = 5;\n    printf(\"%d\\n\", i++);   /* 5 ثم 6 */\n    printf(\"%d\\n\", i);\n    printf(\"%d\\n\", ++i);   /* 7 */\n    return 0;\n}", "file": "inc.c"},
  {"p": "`i++` بترجع القيمة القديمة وبعدين تزود، و`++i` بتزود الأول وبعدين ترجع. الفرق بيفرق في التعبيرات المركبة."},
  {"tip": "لو مش محتاج القيمة القديمة، استخدم `++i` أو اكتب الزيادة في سطر لوحدها. ده بيقلل الالتباس."},
  {"warn": "القسمة على صفر في C مش بترمي استثناء زي Python: البرنامج بيكسر أو بيعطي سلوك غير معرّف. افحص المقام قبل القسمة."}
 ],
 "quiz": [
  {"q": "إيه نتيجة 7 / 2 لو الاتنين int؟", "o": ["3", "3.5", "4", "2"], "a": 0, "why": "القسمة الصحيحة بتشيل الكسر."},
  {"q": "إزاي تحصل على 3.5؟", "o": ["(double)a / b", "a / b", "a % b", "(int)a / b"], "a": 0, "why": "تحويل أحد الطرفين لـdouble."},
  {"q": "إيه الفرق بين i++ و++i؟", "o": ["الأولى بترجع القيمة القديمة والتانية الجديدة", "مفيش فرق", "التانية بطيئة", "الأولى بتزود ٢"], "a": 0, "why": "الفرق في ترتيب الإرجاع والزيادة."}
 ]
},
{
 "id": 5, "phase": "البداية", "min": 13, "video": "",
 "title": "الشروط: if وelse وswitch",
 "blocks": [
  {"p": "الشروط في C بتتحكم في مسار التنفيذ. أي قيمة غير صفر بتتحسب «صح»، والصفر «غلط»."},
  {"h": "if وelse"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int score = 85;\n\n    if (score >= 90) {\n        printf(\"ممتاز\\n\");\n    } else if (score >= 70) {\n        printf(\"جيد\\n\");\n    } else {\n        printf(\"محتاج مراجعة\\n\");\n    }\n\n    return 0;\n}", "file": "if.c"},
  {"h": "العمليات المنطقية"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int age = 20;\n    int has_id = 1;\n\n    if (age >= 18 && has_id) {\n        printf(\"مسموح\\n\");\n    }\n\n    if (age < 18 || !has_id) {\n        printf(\"مش مسموح\\n\");\n    }\n\n    return 0;\n}", "file": "logic.c"},
  {"p": "في C مفيش نوع `bool` أصلي في النسخ القديمة. الصفر غلط وأي قيمة تانية صح. في C99 تقدر تستخدم `#include <stdbool.h>` وتكتب `true` و`false`."},
  {"h": "switch"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int day = 3;\n\n    switch (day) {\n        case 1:\n            printf(\"السبت\\n\");\n            break;\n        case 2:\n            printf(\"الأحد\\n\");\n            break;\n        default:\n            printf(\"يوم تاني\\n\");\n    }\n\n    return 0;\n}", "file": "switch.c"},
  {"p": "`break` بتوقف التنفيذ جوه الـswitch. من غيرها، التنفيذ بيكمل على الحالات اللي بعدها، وده سبب أخطاء شائع."},
  {"tip": "استخدم `switch` لما بتقارن نفس المتغير بقيم ثابتة كتير. و`if` لما الشروط مركبة أو مقارنات مدى."},
  {"warn": "`if (x = 5)` تعيين مش مقارنة، والشرط بيبقى صح دايماً. اكتب `if (x == 5)`. المترجم بينبّه بـ`-Wall`."}
 ],
 "quiz": [
  {"q": "إيه اللي بيتحسب صح في C؟", "o": ["أي قيمة غير صفر", "1 بس", "true بس", "الأرقام الموجبة بس"], "a": 0, "why": "الصفر غلط وأي قيمة تانية صح."},
  {"q": "إيه وظيفة break في switch؟", "o": ["بتوقف تنفيذ الحالات التالية", "بتخرج من البرنامج", "بتعيد الحالة", "بتطبع"], "a": 0, "why": "من غيرها التنفيذ بيكمل للحالات التالية."},
  {"q": "إيه غلطة if (x = 5)؟", "o": ["تعيين بدل مقارنة", "خطأ في النوع", "بطيئة", "مفيش غلطة"], "a": 0, "why": "التعيين بيرجع قيمة غير صفر فالشرط يبقى صح دايماً."}
 ]
},
{
 "id": 6, "phase": "التحكم في المسار", "min": 13, "video": "",
 "title": "حلقة for",
 "blocks": [
  {"p": "`for` في C بتجمع التهيئة والشرط والزيادة في سطر واحد. أكتر حلقة هتستخدمها في المصفوفات والعد."},
  {"h": "الشكل"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    for (int i = 0; i < 5; i++) {\n        printf(\"%d\\n\", i);\n    }\n    return 0;\n}", "file": "for.c"},
  {"p": "الترتيب: تهيئة مرة واحدة، شرط قبل كل لفة، زيادة بعد كل لفة. أول قيمة عند `i = 0`، وآخر لفة عند `i = 4`."},
  {"h": "العد التنازلي"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    for (int i = 5; i > 0; i--) {\n        printf(\"%d \", i);\n    }\n    printf(\"\\n\");\n    return 0;\n}", "file": "down.c"},
  {"h": "على مصفوفة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n    int total = 0;\n\n    for (int i = 0; i < 3; i++) {\n        total += scores[i];\n    }\n\n    printf(\"المجموع: %d\\n\", total);\n    return 0;\n}", "file": "array_loop.c"},
  {"p": "حدود الحلقة مهمة: `i < 3` لمصفوفة فيها ٣ عناصر (الفهارس 0 و1 و2). لو كتبت `i <= 3` هتقرا خارج المصفوفة."},
  {"h": "حلقات متداخلة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    for (int row = 1; row <= 3; row++) {\n        for (int col = 1; col <= row; col++) {\n            printf(\"*\");\n        }\n        printf(\"\\n\");\n    }\n    return 0;\n}", "file": "nested.c"},
  {"tip": "استخدم `i < n` مع المصفوفات دايماً. الحد ده أنسب من `i <= n-1` وأقل عرضة للخطأ."},
  {"warn": "الحلقة اللي شرطها دايماً صح بتعلّق البرنامج. لو البرنامج وقف من غير رسالة، أول حاجة تشوفها شرط الحلقة."}
 ],
 "quiz": [
  {"q": "إمتى بتتنفذ الزيادة في for؟", "o": ["بعد كل لفة", "قبل كل لفة", "مرة واحدة", "مش بتتنفذ"], "a": 0, "why": "الزيادة بعد جسم الحلقة."},
  {"q": "إيه الصح لمصفوفة ٣ عناصر؟", "o": ["i < 3", "i <= 3", "i < 4", "i > 3"], "a": 0, "why": "الفهارس من ٠ لـ٢."},
  {"q": "إيه اللي يحصل لو الشرط دايماً صح؟", "o": ["حلقة لا نهائية والبرنامج بيعلّق", "خطأ في الترجمة", "الحلقة بتتخطى", "البرنامج بيقفل"], "a": 0, "why": "الحلقة ما بتخلصش."}
 ]
},
{
 "id": 7, "phase": "التحكم في المسار", "min": 13, "video": "",
 "title": "while وdo-while",
 "blocks": [
  {"p": "`while` بتلف طول ما الشرط صح، و`do-while` بتنفذ الجسم مرة على الأقل قبل ما تفحص الشرط."},
  {"h": "while"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int count = 0;\n\n    while (count < 3) {\n        printf(\"%d\\n\", count);\n        count++;\n    }\n\n    return 0;\n}", "file": "while.c"},
  {"h": "do-while"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int value = 0;\n\n    do {\n        printf(\"هيتنفذ مرة على الأقل\\n\");\n        value++;\n    } while (value < 0);\n\n    return 0;\n}", "file": "dowhile.c"},
  {"p": "في `do-while` الجسم بيتنفذ قبل فحص الشرط، فحتى لو الشرط غلط من الأول، الجسم بيتنفذ مرة. مفيدة في القوايم اللي لازم تظهر مرة على الأقل."},
  {"h": "قراءة لحد ما المستخدم يوقف"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int value = 0;\n    int total = 0;\n\n    while (scanf(\"%d\", &value) == 1) {\n        total += value;\n    }\n\n    printf(\"المجموع: %d\\n\", total);\n    return 0;\n}", "file": "sum_loop.c"},
  {"p": "`while (scanf(...) == 1)` بيكمل لحد ما الإدخال يخلص أو يبقى غير صالح. نمط شائع لقراءة أرقام لحد نهاية الملف."},
  {"h": "الفرق العملي"},
  {"list": ["`while`: ممكن ما يتنفذش خالص لو الشرط غلط من الأول.", "`do-while`: بيتنفذ مرة على الأقل دايماً.", "`for`: لما فيه عدّاد معروف."]},
  {"tip": "اختار الحلقة حسب المعنى: عدّاد معروف `for`، شرط `while`، تنفيذ مرة على الأقل `do-while`."},
  {"warn": "لو نسيت تغيير المتغير اللي في الشرط جوه `while`، الحلقة ما بتخلصش. أي `while` محتاج مسار واضح للخروج."}
 ],
 "quiz": [
  {"q": "إيه اللي بيميز do-while؟", "o": ["بيتنفذ مرة على الأقل قبل فحص الشرط", "أسرع", "مش بيتنفذ لو الشرط غلط", "بيعيد بلا شرط"], "a": 0, "why": "الفحص بعد الجسم."},
  {"q": "إيه شرط الخروج من while؟", "o": ["الشرط يبقى غلط", "break بس", "return", "البرنامج يقفل"], "a": 0, "why": "الحلقة بتكمل طول ما الشرط صح."},
  {"q": "إمتى نستخدم for؟", "o": ["لما فيه عدّاد معروف", "لما فيه إدخال", "لما الشرط مركب", "دايماً"], "a": 0, "why": "for بتجمع العدّاد والشرط والزيادة."}
 ]
},
{
 "id": 8, "phase": "التحكم في المسار", "min": 12, "video": "",
 "title": "break وcontinue",
 "blocks": [
  {"p": "`break` بتخرج من الحلقة فوراً، و`continue` بتتخطى باقي اللفة وتكمل اللي بعدها."},
  {"h": "break"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    for (int i = 0; i < 10; i++) {\n        if (i == 5) {\n            break;\n        }\n        printf(\"%d\\n\", i);\n    }\n    return 0;\n}", "file": "break.c"},
  {"h": "continue"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    for (int i = 0; i < 6; i++) {\n        if (i % 2 == 0) {\n            continue;\n        }\n        printf(\"%d\\n\", i);\n    }\n    return 0;\n}", "file": "continue.c"},
  {"p": "`continue` بتروح للزيادة في `for` وللشرط في `while`. خد بالك: لو الزيادة يدوية في `while` وجوه `continue` قبلها، الحلقة ممكن تعلّق."},
  {"h": "البحث مع الخروج المبكر"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int numbers[5] = {4, 8, 15, 16, 23};\n    int found = -1;\n\n    for (int i = 0; i < 5; i++) {\n        if (numbers[i] == 16) {\n            found = i;\n            break;\n        }\n    }\n\n    if (found >= 0) {\n        printf(\"لقيناه في الفهرس %d\\n\", found);\n    }\n\n    return 0;\n}", "file": "search.c"},
  {"h": "الخروج من حلقات متداخلة"},
  {"p": "`break` بتخرج من الحلقة الداخلية بس. للخروج من الكل، استخدم متغير علم أو `goto` بحذر، أو انقل الحلقة لدالة وارجع منها."},
  {"tip": "البحث مع `break` أسرع من المرور على كل العناصر. استخدمه لما أول نتيجة كفاية."},
  {"warn": "`break` جوه `switch` بتخرج من الـswitch مش من الحلقة اللي حواليه. لو عايز تخرج من الحلقة، خد بالك من مكان الـbreak."}
 ],
 "quiz": [
  {"q": "إيه وظيفة continue؟", "o": ["بتتخطى باقي اللفة وتكمل", "بتخرج من الحلقة", "بتوقف البرنامج", "بتعيد الحلقة"], "a": 0, "why": "بتكمل للفة التالية."},
  {"q": "إيه اللي بيعمله break جوه switch؟", "o": ["بيخرج من الـswitch", "بيخرج من البرنامج", "بيعيد الحالة", "بيكمل للـdefault"], "a": 0, "why": "بيوقف تنفيذ الحالات التالية."},
  {"q": "إزاي تخرج من حلقتين متداخلتين؟", "o": ["بعلم أو دالة", "بـbreak مرتين", "بـcontinue", "مينفعش"], "a": 0, "why": "break بتخرج من حلقة واحدة."}
 ]
},
{
 "id": 9, "phase": "التحكم في المسار", "min": 13, "video": "",
 "title": "المصفوفات: تخزين مجموعة قيم",
 "blocks": [
  {"p": "المصفوفة في C مجموعة عناصر من نفس النوع، متخزنة ورا بعض في الذاكرة، والفهرس بيبدأ من صفر."},
  {"h": "الإعلان"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n\n    printf(\"%d\\n\", scores[0]);\n    printf(\"%d\\n\", scores[2]);\n\n    scores[1] = 90;\n    printf(\"%d\\n\", scores[1]);\n\n    return 0;\n}", "file": "array.c"},
  {"h": "الحدود"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int scores[3] = {70, 95, 80};\n    int n = (int)(sizeof(scores) / sizeof(scores[0]));\n\n    printf(\"عدد العناصر: %d\\n\", n);\n    return 0;\n}", "file": "bounds.c"},
  {"p": "`sizeof(scores) / sizeof(scores[0])` بتحسب عدد العناصر. لو قرأت `scores[3]` في مصفوفة ٣ عناصر، ده سلوك غير معرّف وممكن يبوّظ بيانات تانية."},
  {"h": "تهيئة"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    int zeros[4] = {0};          /* كله أصفار */\n    int partial[4] = {1, 2};     /* الباقي أصفار */\n\n    for (int i = 0; i < 4; i++) {\n        printf(\"%d %d\\n\", zeros[i], partial[i]);\n    }\n\n    return 0;\n}", "file": "init_array.c"},
  {"h": "مصفوفة نصوص"},
  {"code": "#include <stdio.h>\n\nint main(void) {\n    char name[16] = \"Beshoy\";\n    printf(\"%s\\n\", name);\n    printf(\"%c\\n\", name[0]);\n    return 0;\n}", "file": "char_array.c"},
  {"p": "نص في C هو مصفوفة حروف بتنتهي بحرف الصفر `\\0`. لازم تسيب مكان للحرف الأخير ده في الحجم."},
  {"tip": "احسب عدد العناصر بـ`sizeof` بدل ما تكتب الرقم بإيدك. لو حجم المصفوفة اتغير، الحلقة بتتغير معاه تلقائياً."},
  {"warn": "C مش بتفحص حدود المصفوفة. القراءة أو الكتابة خارجها مش بترمي خطأ، لكنها بتخرّب ذاكرة تانية وبتسبب مشاكل صعبة التتبع."}
 ],
 "quiz": [
  {"q": "إيه فهرس أول عنصر؟", "o": ["0", "1", "-1", "حسب المصفوفة"], "a": 0, "why": "الفهرسة في C بتبدأ من الصفر."},
  {"q": "إيه اللي بيحصل لو قرأت خارج المصفوفة؟", "o": ["سلوك غير معرّف", "خطأ في الترجمة", "بيرجع صفر", "بيرمي استثناء"], "a": 0, "why": "C مش بتفحص الحدود."},
  {"q": "إزاي تحسب عدد العناصر؟", "o": ["sizeof(array) / sizeof(array[0])", "len(array)", "array.size", "sizeof(array)"], "a": 0, "why": "قسمة حجم المصفوفة على حجم عنصر."}
 ]
},
{
 "id": 10, "phase": "التحكم في المسار", "min": 14, "video": "",
 "title": "النصوص وstrlen وstrcpy",
 "blocks": [
  {"p": "النص في C مش نوع مستقل: هو مصفوفة `char` بتنتهي بـ`\\0`. كل عمليات النصوص بتعتمد على الحرف ده."},
  {"h": "الطول"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    char name[32] = \"Beshoy\";\n\n    printf(\"الطول: %zu\\n\", strlen(name));\n    printf(\"الحجم: %zu\\n\", sizeof(name));\n    return 0;\n}", "file": "strlen.c"},
  {"p": "`strlen` بتحسب لحد `\\0` من غير ما تحسبه. `sizeof` بترجع حجم المصفوفة كامل. الفرق بينهم مهم."},
  {"h": "النسخ والدمج"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    char first[16] = \"Beshoy\";\n    char last[16] = \" Hosny\";\n    char full[32];\n\n    strcpy(full, first);\n    strcat(full, last);\n\n    printf(\"%s\\n\", full);\n    return 0;\n}", "file": "strcpy.c"},
  {"p": "`strcpy` بتنسخ، و`strcat` بتضيف في الآخر. لازم تتأكد إن المصفوفة الهدف كبيرة كفاية، وإلا الكتابة بتخرج عن الحدود."},
  {"h": "المقارنة"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    char a[] = \"html\";\n    char b[] = \"html\";\n\n    if (strcmp(a, b) == 0) {\n        printf(\"متساويين\\n\");\n    }\n    return 0;\n}", "file": "strcmp.c"},
  {"p": "مقارنة النصوص بـ`==` بتقارن العناوين مش المحتوى. استخدم `strcmp`، والمساواة معناها إن النتيجة صفر."},
  {"h": "النسخ الآمن"},
  {"code": "#include <stdio.h>\n#include <string.h>\n\nint main(void) {\n    char target[8];\n    const char *source = \"Beshoy Hosny\";\n\n    snprintf(target, sizeof(target), \"%s\", source);\n    printf(\"%s\\n\", target);\n    return 0;\n}", "file": "safe.c"},
  {"p": "`snprintf` بتحدد الحجم، فبتمنع الكتابة الزيادة. في الكود الجديد، استخدمها بدل `strcpy` مع نصوص مش مضمونة الطول."},
  {"tip": "خلي دايماً مساحة زيادة في مصفوفة النص. النص اللي بياخد بالظبط طوله من غير `\\0` بيكسر أي عملية بعديه."},
  {"warn": "`gets` ممنوعة: مش بتعرف حجم المصفوفة وبتملأ الذاكرة. استخدم `fgets(buffer, sizeof(buffer), stdin)`."}
 ],
 "quiz": [
  {"q": "إيه اللي بينهي النص في C؟", "o": ["حرف \\0", "المسافة", "آخر حرف", "الفاصلة"], "a": 0, "why": "النص بينتهي بحرف الصفر."},
  {"q": "إيه الفرق بين strlen وsizeof؟", "o": ["strlen بتحسب لحد \\0 وsizeof بترجع حجم المصفوفة", "مفيش فرق", "sizeof أسرع", "strlen للأنواع"], "a": 0, "why": "الأولى طول المحتوى والتانية حجم الذاكرة."},
  {"q": "إزاي تقارن نصين؟", "o": ["بـstrcmp", "بـ==", "بـstrlen", "بـstrcpy"], "a": 0, "why": "== بتقارن العناوين مش المحتوى."}
 ]
}
]

EX = {
 1: {
  'brief': 'اكتب برنامج C كامل فيه main بيطبع سطر ترحيب بـprintf وبيرجع ٠.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        printf("أهلاً بيك في C\\n");\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه include للمكتبة', 'js': "return /#include <stdio\\.h>/.test(code);"},
    {'t': 'فيه main بترجع ٠', 'js': "return /int main\\(void\\)/.test(code)&&/return 0;/.test(code);"},
    {'t': 'فيه printf بسطر جديد', 'js': "return /printf\\([^)]*\\\\n\"\\)/.test(code);"},
  ]},
 2: {
  'brief': 'اعمل برنامج بيعلن int وdouble وchar وبيطبعهم بـprintf بالتنسيقات الصح.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int age = 22;\n        double height = 1.75;\n        char grade = \'A\';\n\n        printf("%d %.2f %c\\n", age, height, grade);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه الأنواع التلاتة', 'js': "return /int age/.test(code)&&/double height/.test(code)&&/char grade/.test(code);"},
    {'t': 'فيه التنسيقات الصح', 'js': "return /%d/.test(code)&&/%.2f/.test(code)&&/%c/.test(code);"},
    {'t': 'المتغيرات مهيأة', 'js': "return /int age = 22;/.test(code);"},
  ]},
 3: {
  'brief': 'اكتب برنامج بيطبع رسالة، ويقرا رقم بـscanf مع فحص النتيجة، ويطبع الرقم، ويستخدم %31s لقراءة نص في مصفوفة ٣٢.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int age = 0;\n        char name[32];\n\n        printf("اكتب عمرك: ");\n        if (scanf("%d", &age) != 1) {\n            printf("مدخل غير صالح\\n");\n            return 1;\n        }\n\n        printf("اسمك: ");\n        scanf("%31s", name);\n\n        printf("%s عمره %d\\n", name, age);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه scanf بعنوان المتغير', 'js': "return /scanf\\(\"%d\", &age\\)/.test(code);"},
    {'t': 'بيفحص نتيجة scanf', 'js': "return /scanf\\([^)]*\\) != 1/.test(code);"},
    {'t': 'فيه حد للنص ٣١', 'js': "return /%31s/.test(code);"},
  ]},
 4: {
  'brief': 'اكتب برنامج بيحسب قسمة صحيحة وقسمة عشرية لنفس الرقمين (٧ و٢)، ويستخدم += مرة، ويطبع ++i وi++.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int a = 7, b = 2;\n        printf("%d\\n", a / b);\n        printf("%.2f\\n", (double)a / b);\n\n        int total = 10;\n        total += 5;\n        printf("%d\\n", total);\n\n        int i = 5;\n        printf("%d\\n", i++);\n        printf("%d\\n", ++i);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه قسمة صحيحة وعشرية', 'js': "return /a \\/ b/.test(code)&&/\\(double\\)a \\/ b/.test(code);"},
    {'t': 'فيه اختصار +=', 'js': "return /\\+=/.test(code);"},
    {'t': 'فيه i++ و++i', 'js': "return /i\\+\\+/.test(code)&&/\\+\\+i/.test(code);"},
  ]},
 5: {
  'brief': 'اكتب برنامج فيه if/else if/else على score، وswitch على day فيه case وbreak وdefault، وشرط مركب بـ&&.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int score = 85;\n        int day = 3;\n        int has_id = 1;\n\n        if (score >= 90) {\n            printf("ممتاز\\n");\n        } else if (score >= 70) {\n            printf("جيد\\n");\n        } else {\n            printf("محتاج مراجعة\\n");\n        }\n\n        if (score >= 70 && has_id) {\n            printf("ناجح\\n");\n        }\n\n        switch (day) {\n            case 1:\n                printf("السبت\\n");\n                break;\n            default:\n                printf("يوم تاني\\n");\n        }\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه سلسلة if/else', 'js': "return /if \\(score >= 90\\)/.test(code)&&/else if \\(score >= 70\\)/.test(code)&&/else \\{/.test(code);"},
    {'t': 'فيه switch بـcase وbreak وdefault', 'js': "return /switch \\(day\\)/.test(code)&&/case 1:/.test(code)&&/break;/.test(code)&&/default:/.test(code);"},
    {'t': 'فيه شرط مركب &&', 'js': "return /&&/.test(code);"},
  ]},
 6: {
  'brief': 'اكتب برنامج فيه for من ٠ لأقل من ٥ بيطبع الأرقام، وfor تنازلي، وfor على مصفوفة ٣ نتايج بيجمعها.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        for (int i = 0; i < 5; i++) {\n            printf("%d\\n", i);\n        }\n\n        for (int i = 5; i > 0; i--) {\n            printf("%d ", i);\n        }\n\n        int scores[3] = {70, 95, 80};\n        int total = 0;\n        for (int i = 0; i < 3; i++) {\n            total += scores[i];\n        }\n\n        printf("\\n%d\\n", total);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه for تصاعدي وتنازلي', 'js': "return /for \\(int i = 0; i < 5; i\\+\\+\\)/.test(code)&&/for \\(int i = 5; i > 0; i--\\)/.test(code);"},
    {'t': 'فيه for على مصفوفة', 'js': "return /scores\\[3\\]/.test(code)&&/i < 3/.test(code);"},
    {'t': 'بيجمع في total', 'js': "return /total \\+= scores\\[i\\]/.test(code);"},
  ]},
 7: {
  'brief': 'اكتب برنامج فيه while بعداد بيوقف عند ٣، وdo-while بيتنفذ مرة على الأقل، وحلقة while على scanf بتجمع الأرقام.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int count = 0;\n        while (count < 3) {\n            printf("%d\\n", count);\n            count++;\n        }\n\n        int value = 0;\n        do {\n            printf("مرة على الأقل\\n");\n            value++;\n        } while (value < 0);\n\n        int number = 0;\n        int total = 0;\n        while (scanf("%d", &number) == 1) {\n            total += number;\n        }\n\n        printf("المجموع: %d\\n", total);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه while بشرط وزيادة', 'js': "return /while \\(count < 3\\)/.test(code)&&/count\\+\\+;/.test(code);"},
    {'t': 'فيه do-while', 'js': "return /do \\{/.test(code)&&/\\} while \\(/.test(code);"},
    {'t': 'فيه حلقة على scanf', 'js': "return /while \\(scanf\\([^)]*\\) == 1\\)/.test(code);"},
  ]},
 8: {
  'brief': 'اكتب برنامج فيه break عند قيمة معينة، وcontinue للأرقام الزوجية، وبحث في مصفوفة بيوقف لما يلاقي القيمة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        for (int i = 0; i < 10; i++) {\n            if (i == 5) {\n                break;\n            }\n            if (i % 2 == 0) {\n                continue;\n            }\n            printf("%d\\n", i);\n        }\n\n        int numbers[5] = {4, 8, 15, 16, 23};\n        int found = -1;\n        for (int i = 0; i < 5; i++) {\n            if (numbers[i] == 16) {\n                found = i;\n                break;\n            }\n        }\n\n        printf("الفهرس: %d\\n", found);\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه break وcontinue', 'js': "return /break;/.test(code)&&/continue;/.test(code);"},
    {'t': 'فيه بحث بيحفظ الفهرس', 'js': "return /found = i;/.test(code);"},
    {'t': 'فيه فحص modulo', 'js': "return /i % 2 == 0/.test(code);"},
  ]},
 9: {
  'brief': 'اعمل مصفوفة ٣ نتائج، اطبع أول عنصر، عدّل عنصر، احسب عدد العناصر بـsizeof، والف عليها واطبع الكل.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n\n    int main(void) {\n        int scores[3] = {70, 95, 80};\n        int n = (int)(sizeof(scores) / sizeof(scores[0]));\n\n        printf("%d\\n", scores[0]);\n        scores[1] = 90;\n\n        for (int i = 0; i < n; i++) {\n            printf("%d\\n", scores[i]);\n        }\n\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه مصفوفة مهيأة', 'js': "return /int scores\\[3\\] = \\{/.test(code);"},
    {'t': 'بيحسب العدد بـsizeof', 'js': "return /sizeof\\(scores\\) \\/ sizeof\\(scores\\[0\\]\\)/.test(code);"},
    {'t': 'فيه تعديل وحلقة عرض', 'js': "return /scores\\[1\\] =/.test(code)&&/for \\(int i = 0; i < n; i\\+\\+\\)/.test(code);"},
  ]},
 10: {
  'brief': 'اكتب برنامج بيستخدم strlen وstrcpy وstrcat وstrcmp على نصوص في مصفوفات، ويطبع الطول والنص المدموج ونتيجة المقارنة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/plain">\n    #include <stdio.h>\n    #include <string.h>\n\n    int main(void) {\n        char first[16] = "Beshoy";\n        char full[32];\n\n        printf("%zu\\n", strlen(first));\n\n        strcpy(full, first);\n        strcat(full, " Hosny");\n        printf("%s\\n", full);\n\n        printf("%d\\n", strcmp(first, "Beshoy"));\n        return 0;\n    }\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه include لـstring.h', 'js': "return /#include <string\\.h>/.test(code);"},
    {'t': 'فيه strlen وstrcpy وstrcat', 'js': "return /strlen\\(/.test(code)&&/strcpy\\(/.test(code)&&/strcat\\(/.test(code);"},
    {'t': 'فيه strcmp', 'js': "return /strcmp\\(/.test(code);"},
  ]},
}
