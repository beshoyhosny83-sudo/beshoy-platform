# -*- coding: utf-8 -*-
# كورس Python — الدروس 31 إلى 40

LESSONS = [
{
 "id": 31, "phase": "الكائنات", "min": 13, "video": "",
 "title": "الفئات: بناء نوع خاص بيك",
 "blocks": [
  {"p": "الفئة (class) بتجمع بيانات وسلوك في كائن واحد. بدل قاموس فيه حقول ودوال منفصلة، بتعمل نوع بيوصف الحاجة."},
  {"h": "أول فئة"},
  {"code": "class Lesson:\n    def __init__(self, title, minutes):\n        self.title = title\n        self.minutes = minutes\n\n    def summary(self):\n        return f\"{self.title} — {self.minutes} دقيقة\"\n\n\nlesson = Lesson(\"الدوال\", 14)\nprint(lesson.summary())", "file": "class.py"},
  {"p": "`__init__` بتشتغل تلقائياً عند الإنشاء وبتحدد الحقول. `self` هي الكائن نفسه، ولازم تكون أول معامل في كل طريقة."},
  {"h": "إيه اللي بيحصل عند الإنشاء"},
  {"list": ["`Lesson(\"الدوال\", 14)` بتنشئ كائن جديد.", "`__init__` بتتنادى بالكائن والقيم.", "الحقول بتتحط على الكائن.", "الكائن بيترجع جاهز للاستخدام."]},
  {"h": "الطرق"},
  {"code": "class Counter:\n    def __init__(self):\n        self.value = 0\n\n    def increment(self):\n        self.value += 1\n        return self.value\n\nc = Counter()\nc.increment()\nprint(c.value)   # 1", "file": "counter.py"},
  {"h": "قاموس ولا فئة"},
  {"p": "القاموس مناسب لبيانات عابرة من API أو ملف. الفئة مناسبة لما البيانات ليها قواعد وسلوك متكرر: حساب الإجمالي، التحقق من صحة الحقول، أو تحويل لصيغة تانية."},
  {"tip": "خلي الفئة تعمل حاجة واحدة. لو عدد طرقها كبر أو فيها طرق مش بتستخدم حقولها، دي إشارة إن فيها أكتر من مسؤولية."},
  {"warn": "متستخدمش `self` كاسم لمتغير تاني جوه الطريقة. `self` اسم تقليدي لكن معناه الكائن، وتغييره بيلخبط أي حد يقرا الكود."}
 ],
 "quiz": [
  {"q": "إمتى بتتنفذ __init__؟", "o": ["عند إنشاء الكائن", "عند الطباعة", "عند الحذف", "عند الاستيراد"], "a": 0, "why": "بتهيئ الكائن وقت الإنشاء."},
  {"q": "إيه المقصود بـself جوه الطريقة؟", "o": ["الكائن نفسه", "اسم الفئة", "وحدة خارجية", "متغير عام"], "a": 0, "why": "بتمثل الكائن اللي الطريقة بتشتغل عليه."},
  {"q": "إمتى الفئة أفضل من القاموس؟", "o": ["لما فيه قواعد وسلوك مرتبط بالبيانات", "دايماً", "لما البيانات بسيطة", "لما البيانات من API"], "a": 0, "why": "الفئة بتجمع البيانات وسلوكها."}
 ]
},
{
 "id": 32, "phase": "الكائنات", "min": 13, "video": "",
 "title": "الخصائص والطرق والقيم الافتراضية",
 "blocks": [
  {"p": "الكائن بيجمع بيانات (خصائص) وسلوك (طرق). الفصل بينهم هو اللي بيخلي الكود مفهوم: الحقول بتتحفظ، والطرق بتحسب."},
  {"h": "خصائص على مستوى الكائن"},
  {"code": "class Lesson:\n    def __init__(self, title, minutes=10):\n        self.title = title\n        self.minutes = minutes\n        self.done = False\n\n    def finish(self):\n        self.done = True\n\n    def duration_text(self):\n        return f\"{self.minutes} دقيقة\"", "file": "lesson.py"},
  {"h": "خاصية على مستوى الفئة"},
  {"code": "class Lesson:\n    platform = \"بيشوي فور بروجرامنج\"   # مشتركة بين كل الكائنات\n\n    def __init__(self, title):\n        self.title = title\n\nprint(Lesson.platform)\nprint(Lesson(\"الدوال\").platform)", "file": "class_attr.py"},
  {"p": "الخصيصة على مستوى الفئة مشتركة، واللي على مستوى الكائن خاصة بكل كائن. لو عدّلت خصيصة فئة من كائن، بتتعمل نسخة على الكائن مش بتعدّل الفئة."},
  {"h": "طرق بترجع نسخة جديدة"},
  {"code": "class Money:\n    def __init__(self, piasters):\n        self.piasters = piasters\n\n    def with_discount(self, percent):\n        return Money(int(self.piasters * (100 - percent) / 100))", "file": "money.py"},
  {"p": "الطريقة اللي بترجع كائن جديد بتحافظ على الكائن الأصلي زي ما هو. ده أأمن من التعديل في المكان، خصوصاً في الحسابات."},
  {"h": "التحقق في الإنشاء"},
  {"code": "class Age:\n    def __init__(self, value):\n        if not 0 <= value <= 120:\n            raise ValueError(\"العمر لازم يكون بين ٠ و١٢٠\")\n        self.value = value", "file": "validate.py"},
  {"tip": "حط التحقق في `__init__` عشان يستحيل تعمل كائن غير صالح. كده أي مكان في البرنامج بيطمن للبيانات."},
  {"warn": "متحطش منطق تقيل في `__init__` زي طلبات شبكة أو قراءة ملفات. الإنشاء لازم يكون سريع ومضمون، والشغل ده مكانه دالة منفصلة."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين خاصية فئة وخاصية كائن؟", "o": ["خصيصة الفئة مشتركة، وخاصية الكائن خاصة", "مفيش فرق", "خصيصة الكائن أسرع", "خصيصة الفئة للقراءة بس"], "a": 0, "why": "المشتركة معرّفة على الفئة، والخاصة على الكائن."},
  {"q": "ليه نرجع كائن جديد بدل تعديل الأصل؟", "o": ["للحفاظ على الأصل", "لأن التعديل ممنوع", "للسرعة", "لتوفير الذاكرة"], "a": 0, "why": "بيمنع آثار جانبية غير متوقعة."},
  {"q": "فين أحسن مكان للتحقق من القيم؟", "o": ["في __init__", "في الطباعة", "في الحذف", "في الاستيراد"], "a": 0, "why": "بيمنع إنشاء كائن غير صالح من الأساس."}
 ]
},
{
 "id": 33, "phase": "الكائنات", "min": 13, "video": "",
 "title": "الوراثة وsuper",
 "blocks": [
  {"p": "الوراثة بتخلي فئة تاخد خصائص وطرق فئة تانية وتضيف عليها. مفيدة لما فيه علاقة «نوع من» حقيقية."},
  {"h": "المثال"},
  {"code": "class Lesson:\n    def __init__(self, title, minutes):\n        self.title = title\n        self.minutes = minutes\n\n    def summary(self):\n        return f\"{self.title} ({self.minutes} د)\"\n\n\nclass VideoLesson(Lesson):\n    def __init__(self, title, minutes, video_url):\n        super().__init__(title, minutes)\n        self.video_url = video_url\n\n    def summary(self):\n        return super().summary() + \" — فيديو\"", "file": "inherit.py"},
  {"p": "`super()` بتنادي نسخة الفئة الأب. من غيرها لازم تكرر التهيئة، وأي تعديل في الأب مش هيوصل للابن."},
  {"h": "الاستخدام"},
  {"code": "lesson = Lesson(\"الشروط\", 9)\nvideo = VideoLesson(\"الشروط\", 9, \"https://example.com/v/1\")\n\nprint(lesson.summary())\nprint(video.summary())", "file": "use.py"},
  {"h": "إمتى تستخدم الوراثة"},
  {"list": ["لما العلاقة «نوع من» واضحة: درس فيديو نوع من درس.", "لما الأب فيه سلوك مشترك حقيقي.", "لما تحتاج تعديل سلوك موجود في مكان واحد."]},
  {"h": "إمتى ما تستخدمهاش"},
  {"p": "لو العلاقة «فيه» مش «نوع من»، استخدم التركيب: الكائن بيحتوي كائن تاني كخاصية. الوراثة الزيادة بتعمل شجرة فئات معقدة بيصعب تتبعها."},
  {"code": "class Course:\n    def __init__(self, title):\n        self.title = title\n        self.lessons = []      # تركيب: الكورس فيه دروس\n\n    def add(self, lesson):\n        self.lessons.append(lesson)", "file": "composition.py"},
  {"tip": "لو محتاج تشارك كود مشترك من غير علاقة «نوع من»، استخدم دالة أو mixin أو تركيب. الوراثة مش أداة لإعادة استخدام أي كود."},
  {"warn": "الوراثة المتعددة والتداخل العميق بيصعّبوا التصحيح. لو شجرة الوراثة بقت أكتر من مستويين، فكر في التركيب."}
 ],
 "quiz": [
  {"q": "إيه وظيفة super()؟", "o": ["بتنادي نسخة الفئة الأب", "بتنشئ كائن جديد", "بتحذف الفئة", "بتنسخ الكائن"], "a": 0, "why": "بتوصل لتنفيذ الأب من غير تكرار."},
  {"q": "إمتى الوراثة مناسبة؟", "o": ["لما العلاقة نوع من", "لما العلاقة فيه", "دايماً", "لما الكود متكرر بس"], "a": 0, "why": "الوراثة بتعبّر عن تخصيص نوع."},
  {"q": "إيه البديل للوراثة الزيادة؟", "o": ["التركيب", "المزيد من الوراثة", "القواميس", "الحلقات"], "a": 0, "why": "الكائن بيحتوي كائن تاني بدل ما يورث منه."}
 ]
},
{
 "id": 34, "phase": "الكائنات", "min": 13, "video": "",
 "title": "المميزات الخاصة: الطباعة والمقارنة",
 "blocks": [
  {"p": "لما تطبع كائن، Python بتطبع شكله الافتراضي الغامض. الطرق الخاصة بتخلي الطباعة والمقارنة معنى واضح."},
  {"h": "الطباعة"},
  {"code": "class Lesson:\n    def __init__(self, title, minutes):\n        self.title = title\n        self.minutes = minutes\n\n    def __str__(self):\n        return f\"{self.title} ({self.minutes} دقيقة)\"\n\n    def __repr__(self):\n        return f\"Lesson(title={self.title!r}, minutes={self.minutes})\"\n\nprint(Lesson(\"الدوال\", 14))", "file": "dunder.py"},
  {"p": "`__str__` للمستخدم، و`__repr__` للمطور. لو `__str__` مش موجودة، الطباعة بتستخدم `__repr__`. و`__repr__` لازم تكون واضحة بما يكفي لإعادة إنشاء الكائن."},
  {"h": "المقارنة"},
  {"code": "class Lesson:\n    def __init__(self, title):\n        self.title = title\n\n    def __eq__(self, other):\n        return isinstance(other, Lesson) and other.title == self.title\n\nprint(Lesson(\"الدوال\") == Lesson(\"الدوال\"))   # True", "file": "eq.py"},
  {"p": "من غير `__eq__`، المقارنة بتقارن الهوية في الذاكرة، فكائنين بنفس البيانات بيبقوا غير متساويين."},
  {"h": "الطول والحجم"},
  {"code": "class Course:\n    def __init__(self, lessons):\n        self.lessons = lessons\n\n    def __len__(self):\n        return len(self.lessons)\n\nprint(len(Course([1, 2, 3])))   # 3", "file": "len.py"},
  {"h": "الاستخدام في الاختبار"},
  {"p": "`__repr__` الواضحة بتخلي فشل الاختبار مفهوم: بدل `<object at 0x7f...>` هتشوف قيم الحقول، وتعرف السبب في ثانية."},
  {"tip": "ابدأ بـ`__repr__` لكل فئة بيانات. بتحسّن التصحيح والتسجيل، وتكلفتها سطر واحد."},
  {"warn": "لو عرّفت `__eq__`، الكائن بيفقد إمكانية استخدامه كمفتاح قاموس إلا لو عرّفت `__hash__` كمان. خد بالك لو بتستخدم الكائن في set."}
 ],
 "quiz": [
  {"q": "إيه الفرق بين __str__ و__repr__؟", "o": ["__str__ للمستخدم و__repr__ للمطور", "مفيش فرق", "__repr__ أسرع", "__str__ للمقارنة"], "a": 0, "why": "لكل واحدة جمهور مختلف."},
  {"q": "إيه اللي بيحصل لو مفيش __eq__؟", "o": ["المقارنة بالهوية في الذاكرة", "المقارنة بالحقول", "خطأ", "دائماً True"], "a": 0, "why": "المقارنة الافتراضية على المرجع."},
  {"q": "إيه فايدة __repr__ واضحة؟", "o": ["تصحيح وتتبع أسهل", "تشغيل أسرع", "ذاكرة أقل", "طباعة أجمل بس"], "a": 0, "why": "بتبين الحقول في الأخطاء والسجلات."}
 ]
},
{
 "id": 35, "phase": "الكائنات", "min": 14, "video": "",
 "title": "dataclasses وproperty",
 "blocks": [
  {"p": "فئات البيانات البسيطة بتتكتب كل مرة بـ`__init__` و`__repr__` و`__eq__`. `dataclass` بتعملهم تلقائياً."},
  {"h": "dataclass"},
  {"code": "from dataclasses import dataclass, field\n\n\n@dataclass\nclass Lesson:\n    title: str\n    minutes: int = 10\n    tags: list = field(default_factory=list)\n\n\nlesson = Lesson(\"الدوال\", 14)\nprint(lesson)\nprint(lesson == Lesson(\"الدوال\", 14))   # True", "file": "dataclass.py"},
  {"p": "`field(default_factory=list)` بيعمل قايمة جديدة لكل كائن. القيمة الافتراضية المباشرة `[]` كانت هتشارك نفس القايمة بين كل الكائنات."},
  {"h": "property"},
  {"code": "class Lesson:\n    def __init__(self, seconds):\n        self.seconds = seconds\n\n    @property\n    def minutes(self):\n        return round(self.seconds / 60)\n\nlesson = Lesson(840)\nprint(lesson.minutes)   # 14", "file": "property.py"},
  {"p": "`@property` بتخلي الطريقة تتقرا كأنها خصيصة، من غير أقواس. مفيدة للقيم المحسوبة من حقول تانية."},
  {"h": "setter"},
  {"code": "class Lesson:\n    def __init__(self, minutes):\n        self.minutes = minutes\n\n    @property\n    def hours(self):\n        return self.minutes / 60\n\n    @hours.setter\n    def hours(self, value):\n        if value < 0:\n            raise ValueError(\"مش ممكن قيمة سالبة\")\n        self.minutes = value * 60", "file": "setter.py"},
  {"h": "إمتى dataclass"},
  {"p": "استخدم `dataclass` لما الفئة أساساً بيانات بحقول، من غير منطق معقد. لو فيه قواعد كتير أو سلوك، فئة عادية أوضح."},
  {"tip": "`dataclass(frozen=True)` بتعمل كائن غير قابل للتعديل، وده مفيد للقيم اللي لازم تفضل ثابتة زي الإعدادات."},
  {"warn": "متحطش قيم متعددة زي `[]` أو `{}` كقيمة افتراضية في dataclass. استخدم `field(default_factory=...)` وإلا كل الكائنات هتشارك نفس القايمة."}
 ],
 "quiz": [
  {"q": "إيه اللي بتعمله dataclass تلقائياً؟", "o": ["__init__ و__repr__ و__eq__", "قاعدة بيانات", "واجهة", "اختبارات"], "a": 0, "why": "بتولّد الطرق الأساسية من الحقول."},
  {"q": "ليه نستخدم default_factory للقايمة؟", "o": ["عشان كل كائن ياخد قايمة جديدة", "لأنها أسرع", "لأن dataclass بتطلبها", "لتوفير الذاكرة"], "a": 0, "why": "بتمنع مشاركة نفس القايمة بين الكائنات."},
  {"q": "إيه فايدة @property؟", "o": ["بتخلي الطريقة تتقرا كخصيصة", "بتسرّع الحساب", "بتخزن القيمة", "بتمنع التعديل"], "a": 0, "why": "واجهة أنضف للقيم المحسوبة."}
 ]
},
{
 "id": 36, "phase": "المكتبات والأدوات", "min": 12, "video": "",
 "title": "pip وتثبيت المكتبات",
 "blocks": [
  {"p": "Python القياسية فيها كتير، لكن المكتبات الخارجية بتوفر شغل جاهز: طلبات HTTP، تحليل بيانات، صور، وويب."},
  {"h": "التثبيت"},
  {"list": ["`pip install requests` لتثبيت مكتبة.", "`pip list` لعرض المثبت.", "`pip show requests` لتفاصيل نسخة.", "`pip uninstall requests` للإزالة."]},
  {"h": "في الكود"},
  {"code": "import requests\n\nresponse = requests.get(\"https://api.example.com/lessons\", timeout=10)\nresponse.raise_for_status()\nlessons = response.json()\nprint(len(lessons))", "file": "use_lib.py"},
  {"h": "النسخ"},
  {"code": "# تثبيت نسخة محددة\n# pip install \"requests==2.32.3\"\n\nimport requests\nprint(requests.__version__)", "file": "version.py"},
  {"p": "حدد النسخة في المشاريع المهمة. تحديث مكتبة ممكن يغيّر سلوك الكود من غير ما تعدّل حاجة، والنسخة المثبتة بتمنع المفاجآت."},
  {"h": "تسجيل الاعتماديات"},
  {"p": "`pip freeze > requirements.txt` بيكتب كل المكتبات ونسخها. وأي حد تاني بيثبتها بأمر `pip install -r requirements.txt`."},
  {"tip": "ثبّت المكتبة في بيئة افتراضية للمشروع، مش في بايثون النظام. كده مشروعين بنسخ مختلفة مايتعارضوش."},
  {"warn": "متشغّلش `pip install` على مكتبة مش معروفة من غير ما تتأكد من مصدرها. أي مكتبة بتشتغل بكودها على جهازك وبياناتك."}
 ],
 "quiz": [
  {"q": "إيه الأمر اللي بيثبت مكتبة؟", "o": ["pip install", "pip list", "python install", "import pip"], "a": 0, "why": "pip install بيحمّل ويثبت."},
  {"q": "إيه فايدة requirements.txt؟", "o": ["بيسجل المكتبات ونسخها", "بيشغّل الكود", "بيختبر", "بيحفظ البيانات"], "a": 0, "why": "بيسمح بإعادة بناء نفس البيئة."},
  {"q": "ليه نحدد النسخة؟", "o": ["لمنع تغييرات غير متوقعة", "للسرعة", "لتوفير المساحة", "لأن pip بيطلب كده"], "a": 0, "why": "التحديثات ممكن تغيّر السلوك."}
 ]
},
{
 "id": 37, "phase": "المكتبات والأدوات", "min": 13, "video": "",
 "title": "البيئات الافتراضية: مشروع مستقل",
 "blocks": [
  {"p": "البيئة الافتراضية مجلد فيه نسخة بايثون ومكتبات المشروع لوحده. كل مشروع بيبقى معزول عن التاني."},
  {"h": "الإنشاء"},
  {"list": ["`python3 -m venv .venv` لإنشاء البيئة.", "`source .venv/bin/activate` على لينكس وماك.", "`.venv\\Scripts\\activate` على ويندوز.", "`deactivate` للخروج."]},
  {"h": "بعد التنشيط"},
  {"p": "أي `pip install` بعد التنشيط بيروح للبيئة دي بس. وهتلاقي اسم البيئة ظاهر في بداية سطر الطرفية."},
  {"h": "الملفات"},
  {"code": "# requirements.txt\n# requests==2.32.3\n# python-dotenv==1.0.1\n\nimport os\nfrom pathlib import Path\n\nprint(Path(\".venv\").exists())", "file": "env_check.py"},
  {"h": "متشاركش البيئة"},
  {"p": "مجلد `.venv` بيتحط في `.gitignore`، ومحدش بيشاركه. اللي بيشارك هو `requirements.txt`، وكل واحد بيبني بيئته."},
  {"h": "الأسرار"},
  {"code": "import os\n\nAPI_KEY = os.environ.get(\"API_KEY\")\nif not API_KEY:\n    raise RuntimeError(\"API_KEY مش موجود في البيئة\")", "file": "secrets.py"},
  {"p": "المفاتيح بتتحط في متغيرات البيئة أو ملف `.env` مش في الكود. ملف `.env` كمان بيتحط في `.gitignore`."},
  {"tip": "اعمل بيئة افتراضية لكل مشروع من أول يوم. لو بدأت من غيرها، هتلاقي نفسك بتصلّح تعارض نسخ بعد شهور."},
  {"warn": "لو `python` و`pip` بيشاوروا على نسخ مختلفة، المكتبات بتتثبت في مكان والكود بيقرا من مكان تاني. استخدم `python -m pip` لضمان التطابق."}
 ],
 "quiz": [
  {"q": "إيه فايدة البيئة الافتراضية؟", "o": ["عزل مكتبات كل مشروع", "تسريع بايثون", "تشفير الكود", "ضغط الملفات"], "a": 0, "why": "بتمنع تعارض النسخ بين المشاريع."},
  {"q": "إيه اللي بيتشارك مع الفريق؟", "o": ["requirements.txt", "مجلد .venv", "ملف .env", "مجلد الكاش"], "a": 0, "why": "كل واحد بيبني بيئته من الملف ده."},
  {"q": "فين بيتحفظ المفتاح السري؟", "o": ["متغيرات البيئة", "في الكود", "في requirements", "في README"], "a": 0, "why": "الكود بيتنشر، والمتغيرات بتفضل على السيرفر."}
 ]
},
{
 "id": 38, "phase": "المكتبات والأدوات", "min": 13, "video": "",
 "title": "datetime: التواريخ والوقت",
 "blocks": [
  {"p": "التواريخ في البرمجة مصدر أخطاء دائم. الفهم الصح: تاريخ ووقت معاً، ومنطقة زمنية، وفرق بين «الآن» و«تاريخ محدد»."},
  {"h": "الأساسيات"},
  {"code": "from datetime import datetime, date, timedelta\n\nnow = datetime.now()\ntoday = date.today()\nprint(now.year, now.month, now.day)\nprint(now.strftime(\"%Y-%m-%d %H:%M\"))", "file": "datetime_basic.py"},
  {"h": "التحويل من وإلى نص"},
  {"code": "from datetime import datetime\n\ntext = \"2026-12-24\"\nparsed = datetime.strptime(text, \"%Y-%m-%d\")\nprint(parsed.date())\nprint(parsed.strftime(\"%d/%m/%Y\"))", "file": "parse.py"},
  {"p": "`strptime` بتحوّل نص لتاريخ بتنسيق محدد، و`strftime` بتعمل العكس. التنسيق لازم يطابق النص حرفياً وإلا هترمي `ValueError`."},
  {"h": "الحساب"},
  {"code": "from datetime import date, timedelta\n\ntoday = date(2026, 12, 24)\nnext_week = today + timedelta(days=7)\ndiff = next_week - today\nprint(diff.days)   # 7", "file": "delta.py"},
  {"h": "المناطق الزمنية"},
  {"code": "from datetime import datetime, timezone\n\nutc = datetime.now(timezone.utc)\nprint(utc.isoformat())", "file": "tz.py"},
  {"p": "خزّن الوقت بـUTC وحوّله لمنطقة المستخدم في العرض. الاعتماد على وقت الجهاز من غير منطقة بيسبب فروق ساعات في السيرفرات."},
  {"h": "المقارنة"},
  {"code": "if next_week > today:\n    print(\"بعد النهاردة\")\n\nif today.weekday() == 3:\n    print(\"الخميس\")", "file": "compare_dates.py"},
  {"tip": "خلي التنسيق في مكان واحد لكل نوع تاريخ. `%Y-%m-%d` للتخزين، وتنسيق بشري للعرض، ومتحطش تنسيقات متفرقة في الكود."},
  {"warn": "`datetime.now()` بترجع وقت محلي بدون منطقة زمنية. لو التطبيق بيخدم ناس في مناطق مختلفة، استخدم `timezone.utc` دايماً في التخزين."}
 ],
 "quiz": [
  {"q": "إيه وظيفة strftime؟", "o": ["تحويل تاريخ لنص بتنسيق", "تحويل نص لتاريخ", "جمع تاريخين", "حذف تاريخ"], "a": 0, "why": "بتحوّل الكائن لنص منسق."},
  {"q": "إيه اللي بيحصل لو التنسيق مش مطابق؟", "o": ["ValueError", "None", "تاريخ افتراضي", "يتجاهل"], "a": 0, "why": "التحليل بيفشل لو النص مش مطابق للتنسيق."},
  {"q": "إزاي نخزن الوقت؟", "o": ["UTC", "وقت الجهاز المحلي", "نص من غير تنسيق", "أرقام عشوائية"], "a": 0, "why": "UTC بيتجنب فروق المناطق."}
 ]
},
{
 "id": 39, "phase": "المكتبات والأدوات", "min": 13, "video": "",
 "title": "os وsys وبيئة التشغيل",
 "blocks": [
  {"p": "السكربت بيشتغل في بيئة: مجلد، متغيرات، وسائط من سطر الأوامر. الوصول للبيئة بيخلي السكربت قابل للاستخدام في أماكن مختلفة."},
  {"h": "المجلد الحالي"},
  {"code": "import os\nfrom pathlib import Path\n\nprint(os.getcwd())\nprint(Path.cwd())\nprint(Path(__file__).parent)", "file": "cwd.py"},
  {"p": "`Path(__file__).parent` بيدي مجلد الملف نفسه، وده أدق من المجلد الحالي لأن السكربت ممكن يتشغّل من مكان تاني."},
  {"h": "متغيرات البيئة"},
  {"code": "import os\n\nhome = os.environ.get(\"HOME\")\ndebug = os.environ.get(\"DEBUG\", \"0\") == \"1\"\nprint(home, debug)", "file": "env.py"},
  {"h": "وسائط سطر الأوامر"},
  {"code": "import sys\n\nif len(sys.argv) < 2:\n    print(\"الاستخدام: python app.py <filename>\")\n    sys.exit(1)\n\nfilename = sys.argv[1]\nprint(\"الملف:\", filename)", "file": "args.py"},
  {"p": "`sys.argv` قايمة فيها اسم السكربت وأي وسائط. `sys.exit(1)` بتوقف السكربت بكود خطأ، وده اللي الأدوات التانية بتقراه."},
  {"h": "التنفيذ الآمن"},
  {"code": "import sys\n\ndef main():\n    print(\"بدأ\")\n\nif __name__ == \"__main__\":\n    main()", "file": "main_guard.py"},
  {"p": "`if __name__ == \"__main__\"` بتخلي الكود يتنفذ لما تشغّل الملف مباشرة، ومش بيتنفذ لما تيجي تستورده في ملف تاني. مهم للاختبارات."},
  {"tip": "خلي مدخلات السكربت تتحقق من الأول واطبع رسالة استخدام واضحة. السكربت اللي بيقول إيه الناقص أسهل في الاستخدام."},
  {"warn": "`sys.exit()` بترمي استثناء داخلياً. لو حاططها جوه `try` واسع، ممكن تتمسك بالغلط وتكمل تنفيذ بعد الخروج."}
 ],
 "quiz": [
  {"q": "إيه أدق طريقة لمسار الملف نفسه؟", "o": ["Path(__file__).parent", "os.getcwd()", "os.chdir", "sys.path"], "a": 0, "why": "بتعتمد على مكان الملف مش مجلد التشغيل."},
  {"q": "إيه sys.argv؟", "o": ["وسائط سطر الأوامر", "متغيرات البيئة", "مسار بايثون", "قايمة الملفات"], "a": 0, "why": "فيها اسم السكربت والوسائط."},
  {"q": "إيه فايدة __name__ == \"__main__\"؟", "o": ["تشغيل الكود عند التنفيذ المباشر بس", "تسريع الاستيراد", "منع الأخطاء", "طباعة الاسم"], "a": 0, "why": "بتمنع تنفيذ الكود وقت الاستيراد."}
 ]
},
{
 "id": 40, "phase": "المكتبات والأدوات", "min": 14, "video": "",
 "title": "طلبات HTTP بـrequests",
 "blocks": [
  {"p": "مكتبة `requests` بتبسّط طلبات الشبكة: تبعت طلب، تفحص الحالة، وتقرا JSON في سطرين."},
  {"h": "طلب GET"},
  {"code": "import requests\n\nresponse = requests.get(\"https://api.example.com/lessons\", timeout=10)\nprint(response.status_code)\nprint(response.headers[\"content-type\"])\ndata = response.json()", "file": "get.py"},
  {"p": "حدد `timeout` دايماً. من غيرها الطلب ممكن يعلّق للابد لو السيرفر مش بيرد."},
  {"h": "فحص الحالة"},
  {"code": "import requests\n\nresponse = requests.get(url, timeout=10)\nif response.status_code == 404:\n    print(\"مش موجود\")\nelif response.status_code != 200:\n    print(\"خطأ:\", response.status_code)\n\n# أو باختصار\nresponse.raise_for_status()", "file": "status.py"},
  {"p": "`raise_for_status()` بترمي استثناء لأي رد خطأ. أوضح من فحص كل كود بنفسك، وأسهل في المعالجة."},
  {"h": "المعاملات والرأس"},
  {"code": "params = {\"q\": \"python\", \"page\": 2}\nheaders = {\"Accept\": \"application/json\"}\n\nresponse = requests.get(url, params=params, headers=headers, timeout=10)", "file": "params.py"},
  {"h": "POST"},
  {"code": "response = requests.post(\n    \"https://api.example.com/lessons\",\n    json={\"title\": \"الدوال\", \"minutes\": 14},\n    timeout=10,\n)\nresponse.raise_for_status()", "file": "post.py"},
  {"h": "الأخطاء"},
  {"code": "import requests\n\ntry:\n    response = requests.get(url, timeout=10)\n    response.raise_for_status()\nexcept requests.Timeout:\n    print(\"السيرفر مش بيرد\")\nexcept requests.RequestException as err:\n    print(\"فشل الطلب:\", err)", "file": "errors.py"},
  {"p": "`requests` ليها استثناءات خاصة: `Timeout` للوقت، و`ConnectionError` للاتصال، و`HTTPError` لردود الخطأ. `RequestException` أب لكلهم."},
  {"tip": "خلي الطلبات في دالة بترجع البيانات أو `None` عند الفشل. كده باقي الكود ما بيتعاملش مع تفاصيل الشبكة."},
  {"warn": "متحطش مفتاح API في الكود. لو محتاج مفتاح، اقراه من متغيرات البيئة، وخد بالك إن كود السكربت على جهازك بيشوف كل حاجة."}
 ],
 "quiz": [
  {"q": "ليه نحدد timeout؟", "o": ["لمنع تعليق الطلب للأبد", "لتسريع السيرفر", "لتقليل الحجم", "لأن المكتبة بتطلبه"], "a": 0, "why": "الطلب من غير حد زمني ممكن يعلّق."},
  {"q": "إيه اللي بتعمله raise_for_status؟", "o": ["بترمي استثناء لردود الخطأ", "بتعيد الطلب", "بتطبع الحالة", "بتغلق الاتصال"], "a": 0, "why": "بتحوّل رد الخطأ لاستثناء."},
  {"q": "إيه اللي بيحوّل رد JSON لقاموس؟", "o": ["response.json()", "response.text", "response.headers", "response.ok"], "a": 0, "why": "بتحلل النص لكائن بايثون."}
 ]
}
]

EX = {
 31: {
  'brief': 'اعمل فئة Lesson فيها __init__ بياخد title وminutes، وطريقة summary بترجع نص فيه العنوان والدقائق، واعمل كائن واطبع ملخصه.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    class Lesson:\n        def __init__(self, title, minutes):\n            self.title = title\n            self.minutes = minutes\n\n        def summary(self):\n            return f"{self.title} — {self.minutes} دقيقة"\n\n    lesson = Lesson("الدوال", 14)\n    print(lesson.summary())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه فئة Lesson و__init__', 'js': "return /class Lesson:/.test(code)&&/def __init__\\(self, title, minutes\\):/.test(code);"},
    {'t': 'الحقول بتتحط على self', 'js': "return /self\\.title = title/.test(code)&&/self\\.minutes = minutes/.test(code);"},
    {'t': 'فيه طريقة summary وطباعة', 'js': "return /def summary\\(self\\):/.test(code)&&/print\\(lesson\\.summary\\(\\)\\)/.test(code);"},
  ]},
 32: {
  'brief': 'اعمل فئة Lesson فيها done بقيمة False، وطريقة finish بتخليها True، وطريقة duration_text بترجع الدقائق كنص، وخاصية platform على مستوى الفئة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    class Lesson:\n        platform = "بيشوي فور بروجرامنج"\n\n        def __init__(self, title, minutes=10):\n            self.title = title\n            self.minutes = minutes\n            self.done = False\n\n        def finish(self):\n            self.done = True\n\n        def duration_text(self):\n            return f"{self.minutes} دقيقة"\n\n    lesson = Lesson("الدوال")\n    lesson.finish()\n    print(lesson.done, lesson.duration_text())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه خاصية فئة', 'js': "return /platform = /.test(code);"},
    {'t': 'done بتبدأ False وfinish بتغيّرها', 'js': "return /self\\.done = False/.test(code)&&/self\\.done = True/.test(code);"},
    {'t': 'فيه قيمة افتراضية للدقائق', 'js': "return /minutes=10/.test(code);"},
  ]},
 33: {
  'brief': 'اعمل فئة Lesson، وفئة VideoLesson بتورث منها وتضيف video_url، وتستخدم super().__init__ وتعيد تعريف summary بإضافة «فيديو».',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    class Lesson:\n        def __init__(self, title, minutes):\n            self.title = title\n            self.minutes = minutes\n\n        def summary(self):\n            return f"{self.title} ({self.minutes} د)"\n\n    class VideoLesson(Lesson):\n        def __init__(self, title, minutes, video_url):\n            super().__init__(title, minutes)\n            self.video_url = video_url\n\n        def summary(self):\n            return super().summary() + " — فيديو"\n\n    print(VideoLesson("الشروط", 9, "https://example.com/v/1").summary())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه وراثة من Lesson', 'js': "return /class VideoLesson\\(Lesson\\):/.test(code);"},
    {'t': 'بيستخدم super().__init__', 'js': "return /super\\(\\)\\.__init__\\(title, minutes\\)/.test(code);"},
    {'t': 'بيعيد تعريف summary', 'js': "return /super\\(\\)\\.summary\\(\\)/.test(code);"},
  ]},
 34: {
  'brief': 'اعمل فئة Lesson فيها __str__ بترجع نص مفهوم و__repr__ بترجع شكل واضح بالحقول، و__eq__ بتقارن بالعنوان، واطبع الكائن وقارن كائنين.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    class Lesson:\n        def __init__(self, title, minutes):\n            self.title = title\n            self.minutes = minutes\n\n        def __str__(self):\n            return f"{self.title} ({self.minutes} دقيقة)"\n\n        def __repr__(self):\n            return f"Lesson(title={self.title!r}, minutes={self.minutes})"\n\n        def __eq__(self, other):\n            return isinstance(other, Lesson) and other.title == self.title\n\n    print(Lesson("الدوال", 14))\n    print(Lesson("الدوال", 14) == Lesson("الدوال", 20))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه __str__ و__repr__', 'js': "return /def __str__\\(self\\):/.test(code)&&/def __repr__\\(self\\):/.test(code);"},
    {'t': 'فيه __eq__ بتقارن العنوان', 'js': "return /def __eq__\\(self, other\\):/.test(code)&&/other\\.title == self\\.title/.test(code);"},
    {'t': 'فيه مقارنة كائنين', 'js': "return /== Lesson\\(/.test(code);"},
  ]},
 35: {
  'brief': 'اعمل dataclass اسمها Lesson فيها title وminutes بقيمة افتراضية وtags بـfield(default_factory=list)، وفئة فيها property بتحوّل seconds لدقائق.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    from dataclasses import dataclass, field\n\n    @dataclass\n    class Lesson:\n        title: str\n        minutes: int = 10\n        tags: list = field(default_factory=list)\n\n    class Timing:\n        def __init__(self, seconds):\n            self.seconds = seconds\n\n        @property\n        def minutes(self):\n            return round(self.seconds / 60)\n\n    print(Lesson("الدوال"))\n    print(Timing(840).minutes)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه @dataclass وحقول', 'js': "return /@dataclass/.test(code)&&/title: str/.test(code);"},
    {'t': 'بيستخدم default_factory', 'js': "return /field\\(default_factory=list\\)/.test(code);"},
    {'t': 'فيه @property', 'js': "return /@property/.test(code);"},
  ]},
 36: {
  'brief': 'اكتب كود بيستورد requests ويعمل طلب GET بـtimeout، ويفحص الحالة بـraise_for_status، ويطبع عدد العناصر من JSON، مع تعليق يوضح أمر تثبيت النسخة.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    # pip install "requests==2.32.3"\n    import requests\n\n    response = requests.get("https://api.example.com/lessons", timeout=10)\n    response.raise_for_status()\n    lessons = response.json()\n    print(len(lessons))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه استيراد requests', 'js': "return /import requests/.test(code);"},
    {'t': 'فيه timeout وraise_for_status', 'js': "return /timeout=10/.test(code)&&/raise_for_status\\(\\)/.test(code);"},
    {'t': 'فيه تعليق بأمر التثبيت', 'js': "return /pip install/.test(code);"},
  ]},
 37: {
  'brief': 'اكتب كود بيقرا مفتاح API من متغيرات البيئة ويرمي خطأ واضح لو مش موجود، ويطبع هل مجلد .venv موجود باستخدام pathlib.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import os\n    from pathlib import Path\n\n    API_KEY = os.environ.get("API_KEY")\n    if not API_KEY:\n        raise RuntimeError("API_KEY مش موجود في البيئة")\n\n    print(Path(".venv").exists())\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'بيقرا من متغيرات البيئة', 'js': "return /os\\.environ\\.get\\(\"API_KEY\"\\)/.test(code);"},
    {'t': 'بيرمي خطأ لو مش موجود', 'js': "return /if not API_KEY:[\\s\\S]{0,60}raise/.test(code);"},
    {'t': 'بيستخدم pathlib للفحص', 'js': "return /Path\\(\"\\.venv\"\\)\\.exists\\(\\)/.test(code);"},
  ]},
 38: {
  'brief': 'حوّل نص تاريخ لتاريخ بـstrptime، اطبعه بصيغة تانية بـstrftime، احسب تاريخ بعد ٧ أيام بـtimedelta، واطبع الفرق بالأيام.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    from datetime import datetime, timedelta\n\n    parsed = datetime.strptime("2026-12-24", "%Y-%m-%d")\n    print(parsed.strftime("%d/%m/%Y"))\n\n    later = parsed + timedelta(days=7)\n    print((later - parsed).days)\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه strptime بالتنسيق', 'js': "return /strptime\\(\"2026-12-24\", \"%Y-%m-%d\"\\)/.test(code);"},
    {'t': 'فيه strftime للعرض', 'js': "return /strftime\\(\"%d\\/%m\\/%Y\"\\)/.test(code);"},
    {'t': 'فيه timedelta وفرق أيام', 'js': "return /timedelta\\(days=7\\)/.test(code)&&/\\.days/.test(code);"},
  ]},
 39: {
  'brief': 'اكتب سكربت بيقرا اسم ملف من sys.argv، ولو مش موجود يطبع رسالة استخدام ويخرج بكود ١، وحط المنطق في دالة main تحت شرط __main__.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import sys\n\n    def main():\n        if len(sys.argv) < 2:\n            print("الاستخدام: python app.py <filename>")\n            sys.exit(1)\n\n        filename = sys.argv[1]\n        print("الملف:", filename)\n\n    if __name__ == "__main__":\n        main()\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه sys.argv وفحص الطول', 'js': "return /sys\\.argv/.test(code)&&/len\\(sys\\.argv\\) < 2/.test(code);"},
    {'t': 'فيه sys.exit(1)', 'js': "return /sys\\.exit\\(1\\)/.test(code);"},
    {'t': 'فيه حارس __main__', 'js': "return /if __name__ == \"__main__\":/.test(code);"},
  ]},
 40: {
  'brief': 'اكتب دالة get_lessons(url) بتعمل طلب GET بـtimeout وparams، تفحص الحالة بـraise_for_status، ترجع JSON، وتمسك Timeout وRequestException وترجع None.',
  'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n\n  </script>\n</body>\n</html>',
  'solution': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تمريني</title>\n</head>\n<body>\n  <pre id="out"></pre>\n  <script type="text/python">\n    import requests\n\n    def get_lessons(url):\n        try:\n            response = requests.get(url, params={"page": 1}, timeout=10)\n            response.raise_for_status()\n            return response.json()\n        except requests.Timeout:\n            print("السيرفر مش بيرد")\n            return None\n        except requests.RequestException as err:\n            print("فشل الطلب:", err)\n            return None\n\n    print(get_lessons("https://api.example.com/lessons"))\n  </script>\n</body>\n</html>',
  'tests': [
    {'t': 'فيه دالة بترجع JSON', 'js': "return /def get_lessons\\(url\\):/.test(code)&&/response\\.json\\(\\)/.test(code);"},
    {'t': 'فيه timeout وparams', 'js': "return /timeout=10/.test(code)&&/params=/.test(code);"},
    {'t': 'بيمسك Timeout وRequestException', 'js': "return /except requests\\.Timeout:/.test(code)&&/except requests\\.RequestException/.test(code);"},
  ]},
}
