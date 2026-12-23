# -*- coding: utf-8 -*-
"""تحديات المنصة — كل تحدي فيه وصف، كود بداية، واختبارات تلقائية.

الاختبارات بتتنفذ في المتصفح: `doc` صفحة HTML متبنية من كود المتدرب،
و`code` النص الخام اللي كتبه. الاختبار بيرجّع true لو عدّى.
"""

CHALLENGES = [
    {
        'id': 'h1-welcome',
        'title': 'أول عنوان في صفحتك',
        'level': 'سهل',
        'points': 10,
        'tech': 'HTML',
        'brief': 'اعمل صفحة فيها عنوان رئيسي واحد بوسم h1، ومكتوب جواه كلمة «مرحبا».',
        'hint': 'العنوان الرئيسي بيتكتب بوسم <h1>…</h1>، ومسموح واحد بس في الصفحة.',
        'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>صفحتي</title>\n</head>\n<body>\n\n</body>\n</html>',
        'tests': [
            {'t': 'فيه وسم h1 في الصفحة', 'js': "return !!doc.querySelector('h1');"},
            {'t': 'العنوان مكتوب جواه «مرحبا»', 'js': "var h=doc.querySelector('h1'); return !!h && h.textContent.indexOf('مرحبا')>-1;"},
            {'t': 'مفيش أكتر من عنوان h1', 'js': "return doc.querySelectorAll('h1').length===1;"},
        ],
    },
    {
        'id': 'img-alt',
        'title': 'صورة بنص بديل',
        'level': 'سهل',
        'points': 15,
        'tech': 'HTML',
        'brief': 'ضيف صورة بوسم img، وحط لها مسار في src ونص بديل في alt يوصف الصورة.',
        'hint': 'alt مش رفاهية: بيظهر لو الصورة مش حملت، وبيقراه قارئ الشاشة.',
        'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head><meta charset="utf-8"><title>صورة</title></head>\n<body>\n\n</body>\n</html>',
        'tests': [
            {'t': 'فيه وسم img', 'js': "return !!doc.querySelector('img');"},
            {'t': 'الـ src متكتوب', 'js': "var i=doc.querySelector('img'); return !!i && (i.getAttribute('src')||'').trim().length>2;"},
            {'t': 'الـ alt موجود ومش فاضي', 'js': "var i=doc.querySelector('img'); return !!i && (i.getAttribute('alt')||'').trim().length>2;"},
        ],
    },
    {
        'id': 'link-out',
        'title': 'لينك لموقع خارجي',
        'level': 'سهل',
        'points': 15,
        'tech': 'HTML',
        'brief': 'اعمل لينك بوسم a بيروح لموقع بيبدأ بـ https، ومكتوب جواه نص واضح للزائر.',
        'hint': 'اللينك بيتكتب كده: <a href="https://example.com">اسم اللينك</a>.',
        'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head><meta charset="utf-8"><title>لينك</title></head>\n<body>\n\n</body>\n</html>',
        'tests': [
            {'t': 'فيه لينك a', 'js': "return !!doc.querySelector('a');"},
            {'t': 'اللينك بيبدأ بـ https', 'js': "var a=doc.querySelector('a'); return !!a && /^https:\\/\\//.test(a.getAttribute('href')||'');"},
            {'t': 'اللينك مكتوب جواه نص', 'js': "var a=doc.querySelector('a'); return !!a && a.textContent.trim().length>2;"},
        ],
    },
    {
        'id': 'list-three',
        'title': 'قائمة من ٣ عناصر',
        'level': 'متوسط',
        'points': 20,
        'tech': 'HTML',
        'brief': 'اعمل قائمة غير مرتبة ul فيها ٣ عناصر li بالظبط، وكل عنصر مكتوب جواه حاجة.',
        'hint': 'القائمة: <ul> وكل عنصر جواها <li>.',
        'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head><meta charset="utf-8"><title>قائمة</title></head>\n<body>\n\n</body>\n</html>',
        'tests': [
            {'t': 'فيه قائمة ul', 'js': "return !!doc.querySelector('ul');"},
            {'t': 'فيها ٣ عناصر li بالظبط', 'js': "return doc.querySelectorAll('ul li').length===3;"},
            {'t': 'كل عنصر مكتوب جواه نص', 'js': "var l=doc.querySelectorAll('ul li'); return l.length===3 && Array.prototype.every.call(l,function(x){return x.textContent.trim().length>1});"},
        ],
    },
    {
        'id': 'grades-table',
        'title': 'جدول درجات',
        'level': 'متوسط',
        'points': 25,
        'tech': 'HTML',
        'brief': 'اعمل جدول فيه صف عناوين (th) للمادة والدرجة، و٣ صفوف بيانات كل صف فيه خليتين.',
        'hint': 'الجدول: table جواها thead للعناوين وtbody للبيانات، وكل خلية td.',
        'starter': '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head><meta charset="utf-8"><title>درجاتي</title></head>\n<body>\n\n</body>\n</html>',
        'tests': [
            {'t': 'فيه جدول table', 'js': "return !!doc.querySelector('table');"},
            {'t': 'فيه عنوانين th على الأقل', 'js': "return doc.querySelectorAll('th').length>=2;"},
            {'t': 'فيه ٣ صفوف بيانات', 'js': "return doc.querySelectorAll('tbody tr').length===3;"},
            {'t': 'كل صف فيه خليتين', 'js': "var r=doc.querySelectorAll('tbody tr'); return r.length===3 && Array.prototype.every.call(r,function(x){return x.querySelectorAll('td').length>=2});"},
        ],
    },
]

# تحديات المرحلة الجاية (معروضة كـ«قريبًا»، مش قابلة للحل بعد)
UPCOMING = [
    ('لون الخلفية والخط', 'CSS', 'سهل'),
    ('صندوق بحدود وظل', 'CSS', 'سهل'),
    ('زرار بيتغير لونه', 'CSS', 'متوسط'),
    ('زر بيغيّر نص الصفحة', 'JS', 'متوسط'),
    ('عدّاد من ١ لـ ١٠', 'JS', 'متوسط'),
    ('تحقق من فورم', 'JS', 'متوسط'),
    ('فورم تسجيل كامل', 'HTML', 'متوسط'),
    ('فيديو مشغّل', 'HTML', 'سهل'),
    ('صفحة سيرة ذاتية', 'HTML', 'صعب'),
    ('قائمة مهام بالكامل', 'JS', 'صعب'),
]

BASE2 = '<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>تحدي</title>\n</head>\n<body>\n\n</body>\n</html>'

STYLE_HINT = "قواعد CSS بتتكتب جوه <style> في الـhead، وكل قاعدة بتبدأ بمحدد وبعدها { ... }."

CHALLENGES.extend([
    {
        'id': 'css-body-colors',
        'title': 'لون الخلفية والخط',
        'level': 'سهل',
        'points': 15,
        'tech': 'CSS',
        'brief': 'حط جوه الـhead وسم style فيه قاعدة للـbody بتحدد background وcolor وfont-family.',
        'hint': STYLE_HINT + ' مثال: body { background: #111; color: #eee; font-family: system-ui; }',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه وسم style', 'js': "return !!doc.querySelector('style');"},
            {'t': 'قاعدة الـbody فيها background', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf('body')>-1&&b.indexOf('background')>-1;});"},
            {'t': 'قاعدة الـbody فيها color', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf('body')>-1&&b.indexOf('color')>-1;});"},
            {'t': 'قاعدة الـbody فيها font-family', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf('body')>-1&&b.indexOf('font-family')>-1;});"},
        ],
    },
    {
        'id': 'css-box',
        'title': 'صندوق بحدود وظل',
        'level': 'سهل',
        'points': 15,
        'tech': 'CSS',
        'brief': 'اعمل div بكلاس box، واكتب له في style: border وpadding وbox-shadow.',
        'hint': 'المحدد بيكتب بنقطة قبل الكلاس: .box { border: 1px solid #444; padding: 16px; box-shadow: 0 4px 12px rgba(0,0,0,.3); }',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه div بكلاس box', 'js': "return !!doc.querySelector('div.box');"},
            {'t': 'قاعدة .box فيها border', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf('.box')>-1&&b.indexOf('border')>-1;});"},
            {'t': 'قاعدة .box فيها padding', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf('.box')>-1&&b.indexOf('padding')>-1;});"},
            {'t': 'قاعدة .box فيها box-shadow', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf('.box')>-1&&b.indexOf('box-shadow')>-1;});"},
        ],
    },
    {
        'id': 'css-hover-btn',
        'title': 'زرار بيتغير لونه',
        'level': 'متوسط',
        'points': 25,
        'tech': 'CSS',
        'brief': 'اعمل زرار بكلاس btn، واكتب قاعدة :hover بتغيّر لونه.',
        'hint': 'الحالة بتتكتب بعد المحدد: .btn:hover { background: #f5c451; color: #111; }',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه زرار بكلاس btn', 'js': "return !!doc.querySelector('button.btn, .btn');"},
            {'t': 'فيه قاعدة :hover', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.indexOf(':hover')>-1;"},
            {'t': 'قاعدة :hover بتغيّر اللون', 'js': "var t=(doc.querySelector('style')||{}).textContent||'';return t.split('}').some(function(b){return b.indexOf(':hover')>-1&&(b.indexOf('background')>-1||b.indexOf('color')>-1);});"},
        ],
    },
    {
        'id': 'video-player',
        'title': 'فيديو مشغّل',
        'level': 'سهل',
        'points': 15,
        'tech': 'HTML',
        'brief': 'حط مشغّل فيديو video فيه controls وجواه source بمسار، وحدد width.',
        'hint': 'الفيديو: <video controls width="480"><source src="clip.mp4" type="video/mp4"></video>.',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه video', 'js': "return !!doc.querySelector('video');"},
            {'t': 'فيه controls', 'js': "var v=doc.querySelector('video');return !!v&&v.hasAttribute('controls');"},
            {'t': 'جواه source بمسار', 'js': "var s=doc.querySelector('video source');return !!s&&(s.getAttribute('src')||'').trim().length>2;"},
            {'t': 'فيه width', 'js': "var v=doc.querySelector('video');return !!v&&v.hasAttribute('width');"},
        ],
    },
    {
        'id': 'signup-form',
        'title': 'فورم تسجيل كامل',
        'level': 'متوسط',
        'points': 30,
        'tech': 'HTML',
        'brief': 'اعمل فورم تسجيل: حقل اسم، حقل إيميل، حقل باسورد، وكل واحد ليه label مربوط بـ for، وزرار submit.',
        'hint': 'الربط بينهم: <label for="email">الإيميل</label> و<input id="email" type="email">.',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه form', 'js': "return !!doc.querySelector('form');"},
            {'t': 'فيه ٣ حقول على الأقل', 'js': "return doc.querySelectorAll('form input').length>=3;"},
            {'t': 'فيه type=email و type=password', 'js': "return !!doc.querySelector('input[type=\"email\"]')&&!!doc.querySelector('input[type=\"password\"]');"},
            {'t': 'كل حقل ليه label بـ for يطابق الـid', 'js': "var ins=doc.querySelectorAll('form input');return ins.length>=3&&Array.prototype.every.call(ins,function(i){return !!i.id&&!!doc.querySelector('label[for=\"'+i.id+'\"]');});"},
            {'t': 'فيه زرار submit', 'js': "return !!doc.querySelector('form button[type=\"submit\"], form input[type=\"submit\"]');"},
        ],
    },
    {
        'id': 'cv-page',
        'title': 'صفحة سيرة ذاتية',
        'level': 'صعب',
        'points': 40,
        'tech': 'HTML',
        'brief': 'اعمل صفحة سيرة ذاتية: header فيه اسمك h1، وقسم خبرات فيه قائمة، وقسم مهارات، ولينك إيميل بـ mailto، وfooter.',
        'hint': 'اللينك: <a href="mailto:you@example.com">راسلني</a>. القسم: <section> جواه <h2> وقائمة ul.',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه header جواه h1', 'js': "return !!doc.querySelector('header h1');"},
            {'t': 'فيه قسمين section على الأقل', 'js': "return doc.querySelectorAll('section').length>=2;"},
            {'t': 'جوه الأقسام قائمة ul فيها عناصر', 'js': "return doc.querySelectorAll('section ul li').length>=2;"},
            {'t': 'فيه لينك mailto', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return (a.getAttribute('href')||'').indexOf('mailto:')===0;});"},
            {'t': 'فيه footer', 'js': "return !!doc.querySelector('footer');"},
        ],
    },
    {
        'id': 'js-change-text',
        'title': 'زر بيغيّر نص الصفحة',
        'level': 'متوسط',
        'points': 30,
        'tech': 'JS',
        'brief': 'اعمل فقرة id="out" وزر، واكتب script بيسمع على click ويغيّر نص الفقرة.',
        'hint': 'const btn = document.querySelector("#go"); btn.addEventListener("click", () => { document.querySelector("#out").textContent = "اتغير"; });',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه فقرة id="out"', 'js': "return !!doc.querySelector('#out');"},
            {'t': 'فيه زرار', 'js': "return !!doc.querySelector('button');"},
            {'t': 'فيه script', 'js': "return !!doc.querySelector('script');"},
            {'t': 'بيسمع على click', 'js': "return code.indexOf('addEventListener')>-1&&code.indexOf('click')>-1||code.indexOf('onclick')>-1;"},
            {'t': 'بيغيّر النص', 'js': "return code.indexOf('textContent')>-1||code.indexOf('innerText')>-1||code.indexOf('innerHTML')>-1;"},
        ],
    },
    {
        'id': 'js-form-check',
        'title': 'تحقق من فورم',
        'level': 'متوسط',
        'points': 30,
        'tech': 'JS',
        'brief': 'فورم فيه حقل required وزر submit، وscript بيمنع الإرسال لو الحقل فاضي.',
        'hint': 'استخدم event.preventDefault() وبعدها اتأكد من القيمة: if (!input.value.trim()) { ... }.',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه form وحقل required', 'js': "return !!doc.querySelector('form input[required]');"},
            {'t': 'فيه زرار submit', 'js': "return !!doc.querySelector('form button[type=\"submit\"], form input[type=\"submit\"]');"},
            {'t': 'فيه script', 'js': "return !!doc.querySelector('script');"},
            {'t': 'بيمنع الإرسال بـ preventDefault', 'js': "return code.indexOf('preventDefault')>-1;"},
            {'t': 'بيقرا قيمة الحقل', 'js': "return code.indexOf('.value')>-1;"},
        ],
    },
])

# اللي لسه في القائمة: اتشال منه اللي اتنفّذ
UPCOMING = [
    ('عدّاد من ١ لـ ١٠', 'JS', 'متوسط'),
    ('قائمة مهام بالكامل', 'JS', 'صعب'),
]

CHALLENGES.extend([
    {
        'id': 'js-counter',
        'title': 'عدّاد من ١ لـ ١٠',
        'level': 'متوسط',
        'points': 30,
        'tech': 'JS',
        'brief': 'حط رقم في عنصر id="num" يبدأ من ١، وزرار كل دوسة بيزوّده لحد ١٠ وبعدها بيقف.',
        'hint': 'خزّن الرقم في متغير، وكل دوسة زوّده، وبعدها حط الشرط: if (n >= 10) return;',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه عنصر id="num"', 'js': "return !!doc.querySelector('#num');"},
            {'t': 'فيه زرار', 'js': "return !!doc.querySelector('button');"},
            {'t': 'فيه script', 'js': "return !!doc.querySelector('script');"},
            {'t': 'بيسمع على click', 'js': "return (code.indexOf('addEventListener')>-1&&code.indexOf('click')>-1)||code.indexOf('onclick')>-1;"},
            {'t': 'بيزوّد الرقم', 'js': "return code.indexOf('++')>-1||code.indexOf('+= 1')>-1||code.indexOf('+=1')>-1;"},
            {'t': 'بيسقّف عند ١٠', 'js': "return code.indexOf('10')>-1;"},
        ],
    },
    {
        'id': 'js-todo-list',
        'title': 'قائمة مهام بالكامل',
        'level': 'صعب',
        'points': 40,
        'tech': 'JS',
        'brief': 'اعمل قائمة مهام: حقل إدخال، وزرار «إضافة»، وقائمة ul، والscript بيضيف المهمة الجديدة كعنصر li جوه القائمة.',
        'hint': 'اقرا القيمة من الحقل، اعمل عنصر بـ document.createElement("li")، حط جواه النص، وبعدها appendChild على الـul.',
        'starter': BASE2,
        'tests': [
            {'t': 'فيه حقل إدخال', 'js': "return !!doc.querySelector('input');"},
            {'t': 'فيه قائمة ul', 'js': "return !!doc.querySelector('ul');"},
            {'t': 'فيه زرار', 'js': "return !!doc.querySelector('button');"},
            {'t': 'فيه script', 'js': "return !!doc.querySelector('script');"},
            {'t': 'بيعمل عنصر li جديد بـ createElement', 'js': "return code.indexOf('createElement')>-1&&code.indexOf('li')>-1;"},
            {'t': 'بيضيفه جوه القائمة', 'js': "return code.indexOf('appendChild')>-1||code.indexOf('append(')>-1||code.indexOf('innerHTML')>-1;"},
            {'t': 'بيقرا قيمة الحقل', 'js': "return code.indexOf('.value')>-1;"},
        ],
    },
])

# مفيش تحديات مؤجلة خلاص — كل اللي كان في القائمة اتنفّذ
UPCOMING = []
