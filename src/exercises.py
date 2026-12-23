# -*- coding: utf-8 -*-
"""تمرين كتابة كود لكل درس — بيتصحح آليًا في المتصفح."""

BASE = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
        '  <title>تمريني</title>\n</head>\n<body>\n\n</body>\n</html>')

EX = {
 1: {'brief': 'اعمل صفحة فيها عنوان h1 مكتوب جواه «أهلاً»، وفقرة p مكتوب جواها أي كلام.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه عنوان h1', 'js': "return !!doc.querySelector('h1');"},
       {'t': 'العنوان جواه كلمة «أهلاً»', 'js': "var h=doc.querySelector('h1');return !!h&&h.textContent.indexOf('أهلاً')>-1;"},
       {'t': 'فيه فقرة p مكتوب جواها كلام', 'js': "var p=doc.querySelector('p');return !!p&&p.textContent.trim().length>3;"},
     ]},
 2: {'brief': 'اكتب هيكل الصفحة كامل: doctype، html بلغة عربية واتجاه rtl، head فيه title، وbody فيه عنوان.',
     'starter': '',
     'tests': [
       {'t': 'فيه <!DOCTYPE html>', 'js': "return /<!doctype html>/i.test(code);"},
       {'t': 'وسم html فيه lang="ar" و dir="rtl"', 'js': "var h=doc.querySelector('html');return !!h&&h.getAttribute('lang')==='ar'&&h.getAttribute('dir')==='rtl';"},
       {'t': 'head فيه title مكتوب', 'js': "var t=doc.querySelector('head title');return !!t&&t.textContent.trim().length>2;"},
       {'t': 'body فيه عنوان h1', 'js': "return !!doc.querySelector('body h1');"},
     ]},
 3: {'brief': 'اعمل عنوان رئيسي h1، وتحته عنوان فرعي h2، وتحته h3 — كل واحد مكتوب جواه كلام.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه h1 وh2 وh3', 'js': "return ['h1','h2','h3'].every(function(s){return !!doc.querySelector(s)});"},
       {'t': 'كل عنوان مكتوب جواه كلام', 'js': "return ['h1','h2','h3'].every(function(s){var e=doc.querySelector(s);return e&&e.textContent.trim().length>2});"},
       {'t': 'الترتيب صح: h1 الأول', 'js': "var a=doc.querySelectorAll('h1,h2,h3');return a.length>=3&&a[0].tagName==='H1';"},
     ]},
 4: {'brief': 'اكتب فقرتين p، وحط بينهم سطر جديد بوسم br جوه فقرة واحدة.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه فقرتين p على الأقل', 'js': "return doc.querySelectorAll('p').length>=2;"},
       {'t': 'فيه وسم br', 'js': "return !!doc.querySelector('br');"},
       {'t': 'الفقرات مكتوب جواها كلام', 'js': "var p=doc.querySelectorAll('p');return p.length>=2&&Array.prototype.every.call(p,function(x){return x.textContent.trim().length>2});"},
     ]},
 5: {'brief': 'اكتب جملة فيها كلمة مهمة بوسم strong، وكلمة توكيد بوسم em.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه strong مكتوب جواه كلام', 'js': "var s=doc.querySelector('strong');return !!s&&s.textContent.trim().length>1;"},
       {'t': 'فيه em مكتوب جواه كلام', 'js': "var e=doc.querySelector('em');return !!e&&e.textContent.trim().length>1;"},
       {'t': 'الاتنين جوه فقرة p', 'js': "return !!doc.querySelector('p strong')&&!!doc.querySelector('p em');"},
     ]},
 6: {'brief': 'اعمل قائمة غير مرتبة ul فيها ٣ عناصر، وقائمة مرتبة ol فيها عنصرين.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه ul فيها ٣ عناصر', 'js': "return doc.querySelectorAll('ul li').length===3;"},
       {'t': 'فيه ol فيها عنصرين على الأقل', 'js': "return doc.querySelectorAll('ol li').length>=2;"},
       {'t': 'كل العناصر مكتوب جواها كلام', 'js': "var l=doc.querySelectorAll('li');return l.length>=5&&Array.prototype.every.call(l,function(x){return x.textContent.trim().length>1});"},
     ]},
 7: {'brief': 'اعمل لينكين: واحد لموقع خارجي بيبدأ بـ https، وواحد لصفحة تانية اسمها about.html.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه لينكين a', 'js': "return doc.querySelectorAll('a').length>=2;"},
       {'t': 'واحد بيروح لموقع https', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return /^https:\\/\\//.test(a.getAttribute('href')||'')});"},
       {'t': 'واحد بيروح لـ about.html', 'js': "return Array.prototype.some.call(doc.querySelectorAll('a'),function(a){return (a.getAttribute('href')||'')==='about.html'});"},
     ]},
 8: {'brief': 'حط صورة مسارها نسبي جوه فولدر images، ولينك لصفحة في نفس الفولدر.',
     'starter': BASE,
     'tests': [
       {'t': 'الصورة مسارها images/...', 'js': "var i=doc.querySelector('img');return !!i&&/^images\\//.test(i.getAttribute('src')||'');"},
       {'t': 'الصورة ليها alt', 'js': "var i=doc.querySelector('img');return !!i&&(i.getAttribute('alt')||'').trim().length>1;"},
       {'t': 'اللينك مساره نسبي (مش بيبدأ بـ /)', 'js': "var a=doc.querySelector('a');var h=a&&(a.getAttribute('href')||'');return !!h&&h.charAt(0)!=='/'&&h.indexOf('://')===-1;"},
     ]},
 9: {'brief': 'حط صورة img بمسار وalt يوصفها، وخليها بعرض ٣٠٠.',
     'starter': BASE,
     'tests': [
       {'t': 'فيه صورة img', 'js': "return !!doc.querySelector('img');"},
       {'t': 'الـ alt موجود ومش فاضي', 'js': "var i=doc.querySelector('img');return !!i&&(i.getAttribute('alt')||'').trim().length>2;"},
       {'t': 'الصورة بعرض ٣٠٠', 'js': "var i=doc.querySelector('img');return !!i&&String(i.getAttribute('width'))==='300';"},
     ]},
 10: {'brief': 'استخدم picture فيه source للشاشات الكبيرة وimg احتياطي.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه picture', 'js': "return !!doc.querySelector('picture');"},
        {'t': 'جواها source فيه media', 'js': "var s=doc.querySelector('picture source');return !!s&&!!s.getAttribute('media');"},
        {'t': 'جواها img احتياطي', 'js': "return !!doc.querySelector('picture img');"},
      ]},
}

EX.update({
 11: {'brief': 'حط مشغّل صوت audio فيه controls، ومشغّل فيديو video فيه controls وجواه source بمسار.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه وسم audio', 'js': "return !!doc.querySelector('audio');"},
        {'t': 'الـ audio فيه controls', 'js': "var a=doc.querySelector('audio');return !!a&&a.hasAttribute('controls');"},
        {'t': 'فيه video فيه controls', 'js': "var v=doc.querySelector('video');return !!v&&v.hasAttribute('controls');"},
        {'t': 'الفيديو جواه source بمسار', 'js': "var s=doc.querySelector('video source');return !!s&&(s.getAttribute('src')||'').length>2;"},
      ]},
 12: {'brief': 'حط iframe لفيديو يوتيوب: src بيبدأ بـ youtube.com/embed، وفيه title وwidth وheight.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه iframe', 'js': "return !!doc.querySelector('iframe');"},
        {'t': 'الـ src بتاع يوتيوب embed', 'js': "var f=doc.querySelector('iframe');var s=f&&(f.getAttribute('src')||'');return !!s&&s.indexOf('youtube.com/embed/')>-1;"},
        {'t': 'فيه title مش فاضي', 'js': "var f=doc.querySelector('iframe');return !!f&&(f.getAttribute('title')||'').trim().length>2;"},
        {'t': 'فيه width و height', 'js': "var f=doc.querySelector('iframe');return !!f&&f.hasAttribute('width')&&f.hasAttribute('height');"},
      ]},
 13: {'brief': 'اعمل جدول table فيه صف رأس بـ th لعمودين، وسطرين بيانات بـ td.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه table', 'js': "return !!doc.querySelector('table');"},
        {'t': 'فيه th للرأس', 'js': "return doc.querySelectorAll('th').length>=2;"},
        {'t': 'فيه ٣ صفوف على الأقل', 'js': "return doc.querySelectorAll('tr').length>=3;"},
        {'t': 'فيه ٤ خلايا td على الأقل', 'js': "return doc.querySelectorAll('td').length>=4;"},
      ]},
 14: {'brief': 'جدول متقدم: thead، خلية رأس مدموجة colspan="2"، خلية rowspan، وربط العناوين بـ scope.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه thead', 'js': "return !!doc.querySelector('thead');"},
        {'t': 'فيه th فيه scope', 'js': "return Array.prototype.some.call(doc.querySelectorAll('th'),function(t){return !!t.getAttribute('scope');});"},
        {'t': 'فيه خلية colspan="2"', 'js': "return !!doc.querySelector('[colspan=\"2\"]');"},
        {'t': 'فيه خلية rowspan', 'js': "return !!doc.querySelector('[rowspan]');"},
      ]},
 15: {'brief': 'قسّم الصفحة بعناصر دلالية: header فيه h1، nav فيه لينك، main جواه section فيها article، وfooter.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه header جواه h1', 'js': "return !!doc.querySelector('header h1');"},
        {'t': 'فيه nav جواه لينك', 'js': "return !!doc.querySelector('nav a');"},
        {'t': 'فيه main جواه section', 'js': "return !!doc.querySelector('main section');"},
        {'t': 'فيه article جوه section', 'js': "return !!doc.querySelector('section article');"},
        {'t': 'فيه footer', 'js': "return !!doc.querySelector('footer');"},
      ]},
 16: {'brief': 'اعمل div بكلاس card جواه h2 وفقرة، وجوه الفقرة span بكلاس hl حوالين كلمة مهمة.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه div بكلاس card', 'js': "return !!doc.querySelector('div.card');"},
        {'t': 'جواه عنوان h2', 'js': "return !!doc.querySelector('div.card h2');"},
        {'t': 'فيه span بكلاس hl', 'js': "return !!doc.querySelector('span.hl');"},
        {'t': 'الـ span جوه فقرة p', 'js': "return !!doc.querySelector('p span.hl');"},
      ]},
 17: {'brief': 'اعمل form فيه input، وlabel مربوط بيه بـ for = id، وزرار submit.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه form', 'js': "return !!doc.querySelector('form');"},
        {'t': 'فيه input جوه الفورم', 'js': "return !!doc.querySelector('form input');"},
        {'t': 'الـ label مربوط بالـ input بـ for', 'js': "var i=doc.querySelector('form input');var l=doc.querySelector('form label');return !!i&&!!l&&!!i.id&&l.getAttribute('for')===i.id;"},
        {'t': 'فيه زرار submit', 'js': "return !!doc.querySelector('form button[type=\"submit\"], form input[type=\"submit\"]');"},
      ]},
 18: {'brief': 'فورم فيه ٤ حقول بأنواع مختلفة: text وemail وpassword وdate، وكل واحد ليه label مربوط.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه ٤ حقول على الأقل', 'js': "return doc.querySelectorAll('form input').length>=4;"},
        {'t': 'فيه type="email" و type="password"', 'js': "return !!doc.querySelector('input[type=\"email\"]')&&!!doc.querySelector('input[type=\"password\"]');"},
        {'t': 'فيه type="date"', 'js': "return !!doc.querySelector('input[type=\"date\"]');"},
        {'t': 'كل حقل ليه label بـ for يطابق الـ id', 'js': "var ins=doc.querySelectorAll('form input');return ins.length>=4&&Array.prototype.every.call(ins,function(i){return !!i.id&&!!doc.querySelector('label[for=\"'+i.id+'\"]');});"},
      ]},
 19: {'brief': 'فورم فيه fieldset جواه legend، وselect فيه خيارين، وtextarea.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه fieldset جواه legend', 'js': "return !!doc.querySelector('fieldset legend');"},
        {'t': 'الـ select فيه خيارين على الأقل', 'js': "return doc.querySelectorAll('select option').length>=2;"},
        {'t': 'فيه textarea', 'js': "return !!doc.querySelector('textarea');"},
        {'t': 'التلاتة جوه الفورم', 'js': "return !!doc.querySelector('form fieldset')&&!!doc.querySelector('form select')&&!!doc.querySelector('form textarea');"},
      ]},
 20: {'brief': 'فورم بيتحقق قبل الإرسال: حقل إيميل required، وحقل باسورد minlength="8"، وزرار submit.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه حقل required', 'js': "return !!doc.querySelector('input[required]');"},
        {'t': 'حقل الإيميل required', 'js': "var e=doc.querySelector('input[type=\"email\"]');return !!e&&e.hasAttribute('required');"},
        {'t': 'الباسورد فيه minlength="8"', 'js': "return !!doc.querySelector('input[minlength=\"8\"]');"},
        {'t': 'فيه زرار submit', 'js': "return !!doc.querySelector('form button[type=\"submit\"], form input[type=\"submit\"]');"},
      ]},
 21: {'brief': 'حط عنصر id="hero"، وعنصرين بكلاس item، وعنصر فيه style مباشر، وعنصر فيه data-role="main".',
      'starter': BASE,
      'tests': [
        {'t': 'فيه id="hero"', 'js': "return !!doc.querySelector('#hero');"},
        {'t': 'فيه عنصرين بكلاس item', 'js': "return doc.querySelectorAll('.item').length>=2;"},
        {'t': 'فيه عنصر فيه style مباشر', 'js': "return Array.prototype.some.call(doc.querySelectorAll('*'),function(e){return (e.getAttribute('style')||'').trim().length>3;});"},
        {'t': 'فيه data-role="main"', 'js': "return !!doc.querySelector('[data-role=\"main\"]');"},
      ]},
 22: {'brief': 'ظبّط الـ head: title، meta charset، meta viewport، ولينك favicon.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه title مكتوب', 'js': "var t=doc.querySelector('head title');return !!t&&t.textContent.trim().length>2;"},
        {'t': 'فيه meta charset', 'js': "return !!doc.querySelector('meta[charset]');"},
        {'t': 'meta viewport فيه width=device-width', 'js': "var m=doc.querySelector('meta[name=\"viewport\"]');return !!m&&(m.getAttribute('content')||'').indexOf('width=device-width')>-1;"},
        {'t': 'فيه لينك favicon', 'js': "return Array.prototype.some.call(doc.querySelectorAll('link'),function(x){return (x.getAttribute('rel')||'').toLowerCase().indexOf('icon')>-1;});"},
      ]},
 23: {'brief': 'صفحة مفهومة لمحركات البحث: title وصفي، meta description، h1 واحد بس، ولينك canonical.',
      'starter': BASE,
      'tests': [
        {'t': 'title وصفي أطول من ١٠ حروف', 'js': "var t=doc.querySelector('title');return !!t&&t.textContent.trim().length>10;"},
        {'t': 'meta description مكتوب', 'js': "var m=doc.querySelector('meta[name=\"description\"]');return !!m&&(m.getAttribute('content')||'').trim().length>20;"},
        {'t': 'فيه h1 واحد بالظبط', 'js': "return doc.querySelectorAll('h1').length===1;"},
        {'t': 'فيه لينك canonical', 'js': "return Array.prototype.some.call(doc.querySelectorAll('link'),function(x){return (x.getAttribute('rel')||'')==='canonical';});"},
      ]},
 24: {'brief': 'خلي الصفحة عربية: html فيه lang="ar" وdir="rtl"، وجملة فيها كود لاتيني معزول في span dir="ltr".',
      'starter': BASE,
      'tests': [
        {'t': 'html فيه lang="ar"', 'js': "var h=doc.querySelector('html');return !!h&&h.getAttribute('lang')==='ar';"},
        {'t': 'html فيه dir="rtl"', 'js': "var h=doc.querySelector('html');return !!h&&h.getAttribute('dir')==='rtl';"},
        {'t': 'فيه span dir="ltr" جوه فقرة', 'js': "return !!doc.querySelector('p span[dir=\"ltr\"]');"},
        {'t': 'الـ span جواه كود لاتيني', 'js': "var s=doc.querySelector('p span[dir=\"ltr\"]');return !!s&&/[A-Za-z]/.test(s.textContent);"},
      ]},
 25: {'brief': 'صفحة يقدر يستخدمها أي حد: صورة ليها alt وصفي، حقل ليه label مربوط، لينك نصه مفهوم، وزرار type="button".',
      'starter': BASE,
      'tests': [
        {'t': 'الصورة ليها alt وصفي', 'js': "var i=doc.querySelector('img');return !!i&&(i.getAttribute('alt')||'').trim().length>3;"},
        {'t': 'حقل ليه label مربوط بـ for', 'js': "return Array.prototype.some.call(doc.querySelectorAll('input'),function(i){return !!i.id&&!!doc.querySelector('label[for=\"'+i.id+'\"]');});"},
        {'t': 'نص اللينك مفهوم (مش «اضغط هنا»)', 'js': "var a=doc.querySelector('a');return !!a&&a.textContent.trim().length>3&&a.textContent.indexOf('اضغط هنا')===-1;"},
        {'t': 'فيه زرار type="button"', 'js': "return !!doc.querySelector('button[type=\"button\"]');"},
      ]},
 26: {'brief': 'استخدم عناصر جاهزة: details جواه summary، وdialog، وprogress، وmeter.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه details جواه summary', 'js': "return !!doc.querySelector('details summary');"},
        {'t': 'فيه dialog', 'js': "return !!doc.querySelector('dialog');"},
        {'t': 'فيه progress', 'js': "return !!doc.querySelector('progress');"},
        {'t': 'فيه meter', 'js': "return !!doc.querySelector('meter');"},
      ]},
 27: {'brief': 'ارسم بـ svg: دائرة circle ومستطيل rect، وحط canvas فيه width وheight.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه svg', 'js': "return !!doc.querySelector('svg');"},
        {'t': 'جواه دائرة circle', 'js': "return !!doc.querySelector('svg circle');"},
        {'t': 'جواه مستطيل rect', 'js': "return !!doc.querySelector('svg rect');"},
        {'t': 'فيه canvas فيه width و height', 'js': "var c=doc.querySelector('canvas');return !!c&&c.hasAttribute('width')&&c.hasAttribute('height');"},
      ]},
 28: {'brief': 'المشروع النهائي: صفحة شخصية كاملة بـ title وviewport، وheader فيه h1 باسمك، وnav فيه لينكين، وmain فيه section جواها article، وfooter.',
      'starter': BASE,
      'tests': [
        {'t': 'فيه title و meta viewport', 'js': "var t=doc.querySelector('title');var m=doc.querySelector('meta[name=\"viewport\"]');return !!t&&t.textContent.trim().length>2&&!!m;"},
        {'t': 'فيه header جواه h1', 'js': "return !!doc.querySelector('header h1');"},
        {'t': 'فيه nav فيه لينكين', 'js': "return doc.querySelectorAll('nav a').length>=2;"},
        {'t': 'فيه main جواه section و article', 'js': "return !!doc.querySelector('main section article');"},
        {'t': 'فيه footer', 'js': "return !!doc.querySelector('footer');"},
      ]},
})

# ---------------------------------------------------------------- حلول مرجعية للفحص
DOC = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
       '  <title>تمريني</title>\n</head>\n<body>\n%s\n</body>\n</html>')

_SOLUTIONS = {
 1: DOC % '<h1>أهلاً</h1>\n  <p>دي أول فقرة بكتبها.</p>',
 2: ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <title>أول صفحة</title>\n</head>\n'
     '<body>\n  <h1>عنوان الصفحة</h1>\n</body>\n</html>'),
 3: DOC % '<h1>عنوان رئيسي</h1>\n  <h2>عنوان فرعي</h2>\n  <h3>عنوان أصغر</h3>',
 4: DOC % '<p>الفقرة الأولى بسيطة.</p>\n  <p>فقرة فيها سطر<br>وبعده سطر تاني.</p>',
 5: DOC % '<p>ده <strong>كلام مهم</strong> وده <em>كلام بتوكيد</em>.</p>',
 6: DOC % '<ul>\n    <li>عنصر أول</li>\n    <li>عنصر تاني</li>\n    <li>عنصر تالت</li>\n  </ul>\n  <ol>\n    <li>خطوة أولى</li>\n    <li>خطوة تانية</li>\n  </ol>',
 7: DOC % '<p><a href="https://github.com">جيت هاب</a> و<a href="about.html">عن الموقع</a></p>',
 8: DOC % '<img src="images/logo.png" alt="لوجو الموقع">\n  <a href="about.html">عن الموقع</a>',
 9: DOC % '<img src="images/hero.jpg" alt="صورة الصفحة الرئيسية" width="300">',
 10: DOC % ('<picture>\n    <source media="(min-width: 900px)" srcset="images/big.jpg">\n'
            '    <img src="images/small.jpg" alt="صورة الصفحة">\n  </picture>'),
 11: DOC % ('<audio controls src="audio/lesson.mp3"></audio>\n'
            '  <video controls>\n    <source src="video/intro.mp4" type="video/mp4">\n  </video>'),
 12: DOC % ('<iframe src="https://www.youtube.com/embed/abc123" width="560" height="315"\n'
            '          title="فيديو الشرح" loading="lazy"></iframe>'),
 13: DOC % ('<table>\n    <tr><th>المادة</th><th>الدرجة</th></tr>\n'
            '    <tr><td>عربي</td><td>٤٥</td></tr>\n    <tr><td>رياضة</td><td>٣٨</td></tr>\n  </table>'),
 14: DOC % ('<table>\n    <thead>\n      <tr><th colspan="2" scope="colgroup">الترم الأول</th></tr>\n'
            '      <tr><th scope="col">المادة</th><th scope="col">الدرجة</th></tr>\n    </thead>\n'
            '    <tbody>\n      <tr><td rowspan="2">لغات</td><td>عربي</td></tr>\n'
            '      <tr><td>إنجليزي</td></tr>\n    </tbody>\n  </table>'),
 15: DOC % ('<header><h1>اسم الموقع</h1></header>\n  <nav><a href="/">الرئيسية</a></nav>\n'
            '  <main>\n    <section><article><h2>مقال</h2><p>محتوى.</p></article></section>\n  </main>\n'
            '  <footer><p>© ٢٠٢٦</p></footer>'),
 16: DOC % ('<div class="card">\n    <h2>عنوان الكارد</h2>\n    <p>كلام فيه <span class="hl">كلمة مهمة</span> جوه الفقرة.</p>\n  </div>'),
 17: DOC % ('<form>\n    <label for="name">الاسم</label>\n    <input type="text" id="name" name="name">\n'
            '    <button type="submit">إرسال</button>\n  </form>'),
 18: DOC % ('<form>\n    <label for="n">الاسم</label><input type="text" id="n" name="name">\n'
            '    <label for="e">الإيميل</label><input type="email" id="e" name="email">\n'
            '    <label for="p">كلمة السر</label><input type="password" id="p" name="pass">\n'
            '    <label for="d">التاريخ</label><input type="date" id="d" name="date">\n  </form>'),
 19: DOC % ('<form>\n    <fieldset>\n      <legend>بياناتك</legend>\n'
            '      <select name="grade">\n        <option value="1">أولى</option>\n        <option value="2">تانية</option>\n      </select>\n'
            '      <textarea name="note" rows="4"></textarea>\n    </fieldset>\n  </form>'),
 20: DOC % ('<form>\n    <label for="e">الإيميل</label><input type="email" id="e" name="email" required>\n'
            '    <label for="p">كلمة السر</label><input type="password" id="p" name="pass" minlength="8" required>\n'
            '    <button type="submit">تسجيل</button>\n  </form>'),
 21: DOC % ('<div id="hero">\n    <p class="item" style="color: #D4AF37">عنصر أول</p>\n'
            '    <p class="item" data-role="main">عنصر تاني</p>\n  </div>'),
 22: ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
     '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '  <title>صفحة بمعاومات كاملة</title>\n  <link rel="icon" href="/icons/icon-192.png" type="image/png">\n'
     '</head>\n<body>\n  <h1>عنوان</h1>\n</body>\n</html>'),
 23: ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
     '  <title>كورس HTML بالعربي — شرح وكود وكويز</title>\n'
     '  <meta name="description" content="كورس HTML كامل بالعربي: شرح مكتوب، كود جاهز للنسخ، وكويز لكل درس.">\n'
     '  <link rel="canonical" href="https://example.com/courses/html.html">\n'
     '</head>\n<body>\n  <h1>كورس HTML</h1>\n  <p>محتوى الصفحة.</p>\n</body>\n</html>'),
 24: ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n  <title>اتجاه النص</title>\n'
     '</head>\n<body>\n  <p>اكتب <span dir="ltr">HTML</span> في أول سطر.</p>\n</body>\n</html>'),
 25: DOC % ('<img src="images/logo.png" alt="شعار المنصة الذهبي">\n'
            '  <label for="mail">بريدك</label><input type="email" id="mail" name="email">\n'
            '  <a href="/courses.html">كل الكورسات المتاحة</a>\n'
            '  <button type="button">تجربة</button>'),
 26: DOC % ('<details>\n    <summary>إزاي أشترك؟</summary>\n    <p>سجّل حساب واضغط اشترك.</p>\n  </details>\n'
            '  <dialog open>نافذة منبثقة</dialog>\n  <progress value="70" max="100">70%</progress>\n'
            '  <meter value="0.6">٦٠٪</meter>'),
 27: DOC % ('<svg width="200" height="120" viewBox="0 0 200 120">\n'
            '    <circle cx="50" cy="60" r="40" fill="#D4AF37"></circle>\n'
            '    <rect x="110" y="30" width="70" height="60" fill="#1B1B22"></rect>\n  </svg>\n'
            '  <canvas width="300" height="150"></canvas>'),
 28: ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
     '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '  <title>بيشوي حسني — صفحتي الشخصية</title>\n</head>\n<body>\n'
     '  <header><h1>بيشوي حسني</h1></header>\n'
     '  <nav><a href="index.html">الرئيسية</a><a href="projects.html">المشاريع</a></nav>\n'
     '  <main>\n    <section>\n      <article><h2>عني</h2><p>مطوّر ويب من القاهرة.</p></article>\n    </section>\n  </main>\n'
     '  <footer><p>© ٢٠٢٦</p></footer>\n</body>\n</html>'),
}

for _k, _v in _SOLUTIONS.items():
    if _k in EX:
        EX[_k]['solution'] = _v
