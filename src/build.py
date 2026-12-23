# -*- coding: utf-8 -*-
"""يبني موقع منصة بيشوي حسني فور بروجرامينج من المحتوى المكتوب."""
import html as H
import json
import os
import re
import shutil

from content_a import LESSONS as LA
from content_b import LESSONS as LB
from content_c import LESSONS as LC
from content_d import LESSONS as LD, FINAL_EXAM
from library_1 import ITEMS as LIBS1
from library_2 import ITEMS as LIBS2
from library_page import build_library
from roadmap_page import build_roadmap
from projects_page import build_projects
from courses_page import build_course_pages
from challenges_page import build_challenges
from exercises import EX as EXERCISES

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(SRC), 'site')
LESSONS = LA + LB + LC + LD
LIB = LIBS1 + LIBS2
COURSE_ID = 'html'
SITE = 'بيشوي حسني فور بروجرامينج'

# ---------------------------------------------------------------- helpers
def esc(s):
    return H.escape(s, quote=False)

def inline(s):
    """نص فيه `كود` بين علامتين → عنصر لاتيني معزول."""
    out = []
    parts = s.split('`')
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append('<span class="ltr">' + esc(p) + '</span>')
        else:
            out.append(esc(p))
    return ''.join(out)

def ar_num(n):
    return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def write(path, content):
    full = os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)

# ---------------------------------------------------------------- layout
NAV = [
    ('/', 'الرئيسية'),
    ('/courses/html.html', 'الكورسات'),
    ('/roadmap.html', 'المسار'),
    ('/library.html', 'المكتبة'),
    ('/challenges.html', 'التحديات'),
    ('/projects.html', 'المشاريع'),
    ('/works.html', 'أعمالي'),
    ('/about.html', 'عن المنصة'),
]

def header(active=''):
    links = ''
    for href, label in NAV:
        cls = ' class="on"' if href == active else ''
        links += '      <a href="%s"%s>%s</a>\n' % (href, cls, label)
    return '''<header>
  <div class="wrap nav">
    <a class="brand" href="/">
      <span class="script">Beshoy</span>
      <span class="bar"></span>
      <span class="who"><b>BESHOY HOSNY</b><span>FOR PROGRAMMING</span></span>
    </a>
    <nav class="menu">
%s    </nav>
    <div class="navcta">
      <button class="themebtn" id="themeBtn" type="button"><span class="ico">☀</span><span class="lbl">نهاري</span></button>
      <span id="authSlot"><a class="btn ghost" href="/login.html">دخول</a></span>
    </div>
  </div>
</header>
''' % links

def footer():
    return '''<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><span class="sig">Beshoy Hosny</span><p style="margin-top:8px">منصة تعليم برمجة بالعربي، من الصفر لحد ما تكتب كود لوحدك.</p></div>
      <div><h4>المنصة</h4><a href="/courses/html.html">الكورسات</a><a href="/roadmap.html">المسار</a><a href="/library.html">المكتبة</a><a href="/challenges.html">التحديات</a><a href="/projects.html">المشاريع</a><a href="/works.html">أعمالي</a></div>
      <div><h4>حسابك</h4><a href="/ask-code.html">اسأل عن كودك</a><a href="/newsletter.html">النشرة الأسبوعية</a><a href="/login.html">تسجيل الدخول</a><a href="/register.html">إنشاء حساب</a><a href="/account.html">شهاداتي</a></div>
      <div><h4>تواصل</h4><a href="mailto:beshoyhosny83@gmail.com">beshoyhosny83@gmail.com</a><a href="tel:+201551454381">+20 155 145 4381</a><a href="https://portfolio-alpha-ivory-45.vercel.app/" target="_blank" rel="noopener">البورتفوليو</a></div>
    </div>
    <div class="fbot"><span>© 2026 بيشوي حسني فور بروجرامينج، كل الحقوق محفوظة.</span><span>صُمم وطُوّر بواسطة بيشوي حسني</span></div>
  </div>
</footer>
'''

def page(title, desc, body, active='', extra_head='', canon='', og_type='website'):
    base = 'https://beshoy-platform-beshoyhosny83-4121.vercel.app'
    url = base + (canon or '/')
    head_extra = (
        '<link rel="canonical" href="' + url + '">\n'
        '<meta property="og:type" content="' + og_type + '">\n'
        '<meta property="og:site_name" content="بيشوي حسني فور بروجرامينج">\n'
        '<meta property="og:title" content="' + H.escape(title, quote=True) + '">\n'
        '<meta property="og:description" content="' + H.escape(desc, quote=True) + '">\n'
        '<meta property="og:url" content="' + url + '">\n'
        '<meta property="og:image" content="' + base + '/icons/icon-512.png">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
    )
    return '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#08080B">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" href="/icons/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="/icons/icon-192.png">
<link rel="stylesheet" href="/assets/style.css">
%s%s</head>
<body>
%s
%s
%s
<script src="/assets/config.js"></script>
<script src="/assets/auth.js"></script>
<script src="/assets/app.js"></script>
</body>
</html>
''' % (title, desc, extra_head, head_extra, header(active), body, footer())

# ---------------------------------------------------------------- index
COURSES = [
    ('html', 'HTML', '</>', 'هيكل أي صفحة ويب', 'مبتدئ', 28, '٣ اختبارات + نهائي', True),
    ('css', 'CSS', '{ }', 'تنسيق وتصميم الصفحة', 'مبتدئ', 52, '٥ اختبارات + نهائي', False),
    ('js', 'JavaScript', 'JS', 'المنطق والتفاعل', 'متوسط', 81, '٦ اختبارات + نهائي', False),
    ('react', 'React', 'Re', 'واجهات بمكوّنات', 'متقدم', 55, '٥ اختبارات', False),
    ('python', 'Python', 'Py', 'لغة عامة سهلة', 'مبتدئ', 34, '٤ اختبارات + نهائي', False),
    ('c', 'C', 'C', 'أساس الأنظمة', 'متوسط', 40, '٤ اختبارات + نهائي', False),
    ('cpp', 'C++', 'C++', 'سرعة + كائنات', 'متقدم', 44, '٤ اختبارات + نهائي', False),
    ('cs', 'C#', 'C#', 'تطبيقات وويب', 'متوسط', 38, '٤ اختبارات + نهائي', False),
]

def course_card(i, c):
    cid, name, glyph, sub, level, n, exams, live = c
    badge = {'مبتدئ': 'beg', 'متوسط': 'mid', 'متقدم': 'adv'}[level]
    if live:
        foot = '<div class="pbar"><i id="cbar-%s" style="width:0%%"></i></div><div style="display:flex;justify-content:space-between"><span class="small" id="ctext-%s">٠ من ٢٨ درس</span><span class="small" style="color:var(--gold-l)">ابدأ</span></div>' % (cid, cid)
        cls = 'card'
        href = '/courses/html.html'
        soon = ''
    else:
        foot = '<span class="small">هيبدأ بعد ما تخلص <span class="ltr">HTML</span></span>'
        cls = 'card locked'
        href = '/courses/%s.html' % cid
        soon = '<span class="soon">قريبًا</span>'
    return '''    <a class="%s" href="%s">
      <span class="num">%s</span>
      <span class="glyph" dir="ltr">%s</span>
      <h3 dir="ltr" style="text-align:right">%s</h3>
      <span class="sub">%s</span>
      <div style="display:flex;gap:8px;align-items:center"><span class="badge %s">%s</span>%s</div>
      <div class="meta"><span>%s درس</span><i>·</i><span>%s</span></div>
      <div class="foot" style="flex-direction:column;align-items:stretch;gap:8px">%s</div>
    </a>''' % (cls, href, '%02d' % (i + 1), H.escape(glyph, quote=False), name, sub, badge, level, soon, ar_num(n), exams, foot)

def build_index():
    cards = '\n'.join(course_card(i, c) for i, c in enumerate(COURSES))
    body = '''<main class="wrap">
  <section class="hero">
    <div>
      <span class="eyebrow">◆ منصة بيشوي حسني للبرمجة، كلها بالعربي ومجانية</span>
      <h1>اتعلم البرمجة من الصفر،<br>ودرس ورا درس <em>لحد ما تكتب كود لوحدك</em></h1>
      <p>٨ كورسات مرتّبة بالترتيب الصح: <span class="ltr">HTML</span> وبعده <span class="ltr">CSS</span> وبعده <span class="ltr">JavaScript</span>، لحد <span class="ltr">C#</span>. كل درس فيه شرح مكتوب، كود جاهز تنسخه وتجربه، وكويز صغير يتأكد إنك فهمت. وفي آخر كل كورس اختبار نهائي وشهادة إتمام باسمك.</p>
      <div class="herocta">
        <a class="btn gold" href="/courses/html.html">ابدأ بكورس HTML</a>
        <a class="btn ghost" href="/library.html">شوف المكتبة</a>
      </div>
      <div class="stats">
        <div class="stat"><b>٨</b><span>كورسات مرتبة</span></div>
        <div class="stat"><b>٢٨</b><span>درس HTML جاهز</span></div>
        <div class="stat"><b>٨٤</b><span>سؤال كويز</span></div>
        <div class="stat"><b>شهادة</b><span>في آخر كل كورس</span></div>
      </div>
    </div>

    <div class="codepanel">
      <div class="bar"><i class="dot g"></i><i class="dot"></i><i class="dot"></i><span class="file">index.html</span></div>
<pre class="code"><span class="tk-com">&lt;!-- أول صفحة في الكورس --&gt;</span>
<span class="tk-tag">&lt;h1&gt;</span>Hello, Beshoy<span class="tk-tag">&lt;/h1&gt;</span>

<span class="tk-tag">&lt;p</span> <span class="tk-attr">class</span>=<span class="tk-str">"note"</span><span class="tk-tag">&gt;</span>
  Copy the code. Run it. Break it.
<span class="tk-tag">&lt;/p&gt;</span>

<span class="tk-tag">&lt;img</span> <span class="tk-attr">src</span>=<span class="tk-str">"beshoy.png"</span>
     <span class="tk-attr">alt</span>=<span class="tk-str">"Beshoy Hosny"</span><span class="tk-tag">&gt;</span></pre>
    </div>
  </section>

  <div class="sec-head">
    <div>
      <h2>الكورسات</h2>
      <p>ابدأ من الأول وامشي بالترتيب، أو ادخل على الكورس اللي محتاجه.</p>
    </div>
    <span class="small">كورس <span class="ltr">HTML</span> كامل جاهز دلوقتي</span>
  </div>

  <div class="grid">
%s
  </div>

  <div class="sec-head">
    <div>
      <h2>المكتبة</h2>
      <p>مرجع كامل لكل وسوم <span class="ltr">HTML</span>: بيعمل إيه، امتى تستخدمه، وكود جاهز للنسخ.</p>
    </div>
    <a class="btn ghost" href="/library.html">افتح المكتبة</a>
  </div>
</main>
''' % cards
    write('index.html', page('بيشوي حسني فور بروجرامينج — تعلّم البرمجة بالعربي', 'منصة تعليم برمجة بالعربي: كورسات HTML وCSS وJavaScript وغيرها، شرح مكتوب وكود وكويز وشهادة إتمام.', body, '/'))

# ---------------------------------------------------------------- course page
def build_course():
    phases = []
    for l in LESSONS:
        if not phases or phases[-1][0] != l['phase']:
            phases.append((l['phase'], []))
        phases[-1][1].append(l)

    parts = []
    for ph, items in phases:
        rows = ''
        for l in items:
            rows += ('      <li data-l="%d"><span class="st">%s</span> <a class="tx" href="/learn/%02d.html">%s</a><span class="d">%s د</span></li>\n'
                     % (l['id'], ar_num(l['id']), l['id'], esc(l['title']), ar_num(l['min'])))
        parts.append('''    <section style="margin-bottom:26px">
      <h2 style="font-size:20px;margin-bottom:10px">%s</h2>
      <ul class="llist" style="max-height:none">%s      </ul>
    </section>''' % (esc(ph), '\n' + rows))

    body = '''<main class="wrap" id="courseMain" data-course="html" data-total="28">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>كورس HTML</span></div>

  <section class="hero" style="padding:34px 0 10px;grid-template-columns:1.3fr .7fr">
    <div>
      <span class="eyebrow">◆ كورس ٠١ — مبتدئ</span>
      <h1>كورس <em>HTML</em> كامل بالعربي</h1>
      <p>٢٨ درس من الصفر: من أول سطر لحد مشروع صفحة شخصية كاملة. كل درس فيه شرح مكتوب، كود جاهز للنسخ، وكويز قصير. وفي الآخر اختبار نهائي وشهادة إتمام باسمك.</p>
      <div class="cprog">
        <div class="pbar" style="flex:1"><i id="courseBar" style="width:0%%"></i></div>
        <b id="coursePct" style="font-size:13px;color:var(--gold-l)">٠٪</b>
      </div>
      <p class="small" id="courseDone" style="margin-bottom:16px">٠ من ٢٨ درس</p>
      <div class="herocta">
        <a class="btn gold" id="continueBtn" href="/learn/01.html">ابدأ الدرس الأول</a>
        <a class="btn ghost" href="/exam.html">الاختبار النهائي</a>
      </div>
    </div>
    <div class="panel">
      <div class="ring">
        <div class="circ"><span id="ringVal">٠٪</span></div>
        <div><b style="font-size:14.5px">كورس HTML</b><br><span class="small">٢٨ درس · ٣ مراحل · اختبار نهائي</span></div>
      </div>
      <div class="hr"></div>
      <p class="small" style="line-height:1.9">المرحلة الأولى: الأساسيات (١–٧)<br>المرحلة التانية: الروابط والوسائط والبيانات (٨–١٤)<br>المرحلة التالتة: الهيكل والفورمات والاحتراف (١٥–٢٨)</p>
    </div>
  </section>

%s

  <section style="margin:10px 0 70px">
    <div class="panel" style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap">
      <div><b style="font-size:16px">الاختبار النهائي</b><br><span class="small">١٢ سؤال، لازم تجيب ٧٠٪ عشان تستلم شهادة إتمام الكورس.</span></div>
      <a class="btn gold" href="/exam.html">ابدأ الاختبار</a>
    </div>
  </section>
</main>
''' % '\n'.join(parts)
    write('courses/html.html', page('كورس HTML كامل بالعربي — بيشوي حسني فور بروجرامينج', '٢٨ درس HTML بالعربي: شرح مكتوب، كود جاهز، كويز لكل درس، واختبار نهائي وشهادة إتمام.', body, '/courses/html.html'))

# ---------------------------------------------------------------- lessons
def render_block(b):
    if 'h' in b:
        return '        <h3>%s</h3>\n' % inline(b['h'])
    if 'p' in b:
        return '        <p>%s</p>\n' % inline(b['p'])
    if 'code' in b:
        fname = b.get('file', 'index.html')
        return '''        <div class="codewrap">
          <div class="cb"><span>%s</span><span class="copy" data-copy>نسخ الكود</span></div>
          <pre class="code"><code>%s</code></pre>
        </div>
''' % (esc(fname), H.escape(b['code'], quote=False))
    if 'tip' in b:
        return '        <div class="callout"><span>◆</span><span><b>نصيحة.</b> %s</span></div>\n' % inline(b['tip'])
    if 'warn' in b:
        return '        <div class="callout" style="border-color:rgba(220,110,110,.35);background:rgba(220,110,110,.07);color:#E8B4B4"><span>⚠</span><span><b>خد بالك.</b> %s</span></div>\n' % inline(b['warn'])
    if 'list' in b:
        items = ''.join('          <li><span class="lbl">%s</span></li>\n' % inline(x) for x in b['list'])
        return '        <ul class="exlist" style="margin:10px 0 16px;display:flex;flex-direction:column;gap:8px">\n%s        </ul>\n' % items
    return ''

def lesson_sidebar(cur):
    rows = ''
    for l in LESSONS:
        cls = ' class="cur"' if l['id'] == cur else ''
        st = '▶' if l['id'] == cur else '○'
        rows += '          <li data-l="%d"%s><span class="st">%s</span> <a class="tx" href="/learn/%02d.html">%s</a><span class="d">%s د</span></li>\n' % (
            l['id'], cls, st, l['id'], esc(l['title']), ar_num(l['min']))
    return rows

def exercise_block(l):
    ex = EXERCISES.get(l['id'])
    if not ex:
        return ''
    import json as _j
    tests = _j.dumps(ex['tests'], ensure_ascii=False)
    return (
        '\n      <div class="exercise" id="lessonEx" data-lesson="' + str(l['id']) + '">\n'
        '        <b>تمرين الدرس: اكتب الكود بنفسك</b>\n'
        '        <p class="small">' + esc(ex['brief']) + '</p>\n'
        '        <div class="chsplit">\n'
        '          <div>\n'
        '            <div class="chlabel">الكود</div>\n'
        '            <textarea id="exCode" dir="ltr" spellcheck="false" rows="12">' + esc(ex['starter']) + '</textarea>\n'
        '            <div class="chactions">\n'
        '              <button class="btn gold" id="exRun" type="button">شغّل الكود</button>\n'
        '              <button class="btn ghost" id="exCheck" type="button">تحقق من الحل</button>\n'
        '              <button class="btn ghost" id="exReset" type="button">رجّع الكود</button>\n'
        '            </div>\n'
        '          </div>\n'
        '          <div>\n'
        '            <div class="chlabel">النتيجة</div>\n'
        '            <iframe id="exPrev" sandbox="allow-scripts" title="نتيجة الكود"></iframe>\n'
        '            <div id="exTests" class="chtests"></div>\n'
        '          </div>\n'
        '        </div>\n'
        '      </div>\n'
        '      <script>window.BH_EX=' + tests + ';</script>\n'
    )


def build_lesson(l, prev_l, next_l):
    blocks = ''.join(render_block(b) for b in l['blocks'])
    quiz = ''
    if l['quiz']:
        qs = ''
        for qi, q in enumerate(l['quiz']):
            opts = ''
            for oi, o in enumerate(q['o']):
                opts += '          <div class="opt" data-i="%d"><span class="k">%s</span> %s</div>\n' % (
                    oi, 'أبجد'[oi], inline(o))
            qs += '''        <div class="quizcard quizq" data-a="%d" style="margin-top:12px">
          <h4>%s</h4>
%s          <p class="qwhy"><b>السبب:</b> %s</p>
        </div>
''' % (q['a'], inline(q['q']), opts, inline(q['why']))
        quiz = '''        <h3>كويز الدرس</h3>
        <p class="small">٣ أسئلة قصيرة، بتتجاوب في ثانية، وبتثبت إنك فهمت.</p>
        <div id="quizResult" data-score="0" data-total="%d" style="display:none;margin:14px 0 4px;font-weight:800;color:var(--gold-l)"></div>
%s''' % (len(l['quiz']), qs)

    prev_link = ('<a class="btn ghost" href="/learn/%02d.html">→ الدرس السابق</a>' % prev_l['id']) if prev_l else '<span></span>'
    if next_l:
        next_link = '<a class="btn gold" href="/learn/%02d.html">الدرس الجاي ←</a>' % next_l['id']
    else:
        next_link = '<a class="btn gold" href="/exam.html">الاختبار النهائي ←</a>'

    video = '''      <div class="player" style="display:grid;place-items:center;text-align:center;padding:24px">
        <div>
          <b style="display:block;font-size:15px;margin-bottom:6px">فيديو الدرس</b>
          <span class="small">هيتضاف هنا من يوتيوب أول ما ينزل على القناة. الشرح المكتوب تحت كامل.</span>
        </div>
      </div>'''

    body = '''<main class="wrap" id="lessonMain" data-course="html" data-lesson="%d">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses/html.html">HTML</a> / <span>الدرس %s</span></div>

  <div class="lwrap">
    <div>
%s

      <h1 class="ltitle">الدرس %s: %s</h1>
      <div class="lsub">%s · %s دقيقة</div>

      <div class="acts">
        <span class="act">👍 أعجبني</span>
        <span class="act">سهل</span>
        <span class="act">صعب</span>
        <a class="act" href="/library.html">🔖 المكتبة</a>
        <span class="act" id="lessonState"></span>
      </div>

      <div class="body">
%s
%s
      </div>

      <div class="lnav">
        %s
        <button class="btn gold" id="doneBtn" type="button">خلصت الدرس</button>
        %s
      </div>
      <div class="lnav" style="margin-top:10px">
        <span class="small">الدرس %s من ٢٨</span>
        <span class="small" id="lessonProgressText">تقدمك: ٠ من ٢٨</span>
      </div>

      %s
      <div class="askbox" id="askLesson" data-course="html" data-lesson="الدرس %s: %s">
        <b>مش فاهم حاجة في الدرس؟</b>
        <p class="small">اسأل عن أي نقطة في الدرس ده، والمساعد هيشرحها لك ببساطة.</p>
        <div class="askrow">
          <input id="askQ" type="text" placeholder="اكتب سؤالك…" autocomplete="off">
          <button class="btn gold" id="askBtn" type="button">اسأل</button>
        </div>
        <div class="askans" id="askA" style="display:none"></div>
      </div>
    </div>

    <aside class="side">
      <div class="panel">
        <div class="ring">
          <div class="circ"><span id="ringVal">٠٪</span></div>
          <div><b style="font-size:14.5px">كورس HTML</b><br><span class="small">٢٨ درس · اختبار نهائي</span></div>
        </div>
        <div class="hr"></div>
        <b style="font-size:13.5px">دروس الكورس</b>
        <ul class="llist">
%s        </ul>
        <div class="hr"></div>
        <a class="btn ghost wide" href="/courses/html.html">كل دروس الكورس</a>
      </div>
    </aside>
  </div>
</main>
''' % (l['id'], ar_num(l['id']), video, ar_num(l['id']), esc(l['title']), esc(l['phase']), ar_num(l['min']),
       blocks, quiz, prev_link, next_link, exercise_block(l), ar_num(l['id']), ar_num(l['id']), esc(l['title']), lesson_sidebar(l['id']))
    ld = '<script type="application/ld+json">' + json.dumps({
        '@context': 'https://schema.org', '@type': 'LearningResource',
        'name': 'الدرس %s: %s' % (l['id'], l['title']),
        'description': l['blocks'][0].get('p', l['title'])[:160],
        'inLanguage': 'ar',
        'isPartOf': {'@type': 'Course', 'name': 'كورس HTML بالعربي'},
        'provider': {'@type': 'Organization', 'name': 'بيشوي حسني فور بروجرامينج'},
        'timeRequired': 'PT%dM' % l['min'],
        'learningResourceType': 'lesson'
    }, ensure_ascii=False) + '</script>\n'
    write('learn/%02d.html' % l['id'],
          page('الدرس %s: %s — كورس HTML' % (ar_num(l['id']), l['title']),
               l['blocks'][0].get('p', l['title'])[:150], body, '/courses/html.html',
               extra_head=ld, canon='/learn/%02d.html' % l['id'], og_type='article'))

def build_exam():
    qs = ''
    for qi, q in enumerate(FINAL_EXAM):
        opts = ''
        for oi, o in enumerate(q['o']):
            opts += ('          <label class="opt" style="cursor:pointer"><span class="k">%s</span> %s'
                     '<input type="radio" name="q%d" value="%d" style="margin-inline-start:auto"></label>\n'
                     % ('أبجد'[oi], inline(o), qi, oi))
        qs += '''      <div class="quizcard quizq" data-a="%d" style="margin-top:12px">
        <h4>%s. %s</h4>
%s      </div>
''' % (q['a'], ar_num(qi + 1), inline(q['q']), opts)
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses/html.html">HTML</a> / <span>الاختبار النهائي</span></div>
  <section style="padding:26px 0 0;max-width:820px">
    <span class="eyebrow">◆ الاختبار النهائي</span>
    <h1 style="font-size:32px;margin-bottom:10px">اختبار كورس <em>HTML</em></h1>
    <p style="color:var(--muted);font-size:14.5px">١٢ سؤال على كل الكورس. لازم تجيب ٧٠٪ عشان تستلم شهادة إتمام باسمك.</p>
    <form id="examForm" data-total="12" style="margin:22px 0 70px">
%s      <div id="examResult" class="formmsg" style="margin-top:20px"></div>
      <div class="lnav" style="margin-top:18px">
        <a class="btn ghost" href="/courses/html.html">رجوع للكورس</a>
        <button class="btn gold" type="submit">صحّح الاختبار</button>
      </div>
    </form>
  </section>
</main>
''' % qs
    write('exam.html', page('الاختبار النهائي — كورس HTML', 'اختبار كورس HTML النهائي: ١٢ سؤال، والنجاح ٧٠٪ للحصول على شهادة إتمام.', body, '/courses/html.html'))

# ---------------------------------------------------------------- library
def _unused_build_library():
    cats = []
    for it in LIB:
        if it[1] not in cats:
            cats.append(it[1])
    cards = ''
    for c in cats:
        n = len([x for x in LIB if x[1] == c])
        cards += '''      <button class="langcard" type="button" data-lang="%s">
        <span class="lg" dir="ltr">HTML</span>
        <span class="nm">%s</span>
        <span class="tag">%s</span>
        <span class="ct">%s عنصر</span>
      </button>
''' % ('html-' + str(cats.index(c)), c, 'مرجع HTML', ar_num(n))

    others = ''
    for lid, name, tag in [('css', 'CSS', 'الخصائص والوحدات والدوال'), ('js', 'JavaScript', 'الأوامر والدوال والأحداث'),
                           ('react', 'React', 'المكوّنات والخطافات'), ('python', 'Python', 'الأوامر والمكتبات'),
                           ('c', 'C', 'المكتبة القياسية'), ('cpp', 'C++', 'الستاندرد تيمبلت'), ('cs', 'C#', 'المكتبة القياسية')]:
        others += ('      <div class="langcard" style="opacity:.6;cursor:default">'
                   '<span class="lg" dir="ltr">%s</span><span class="nm">%s</span>'
                   '<span class="tag">%s</span><span class="ct">قريبًا</span></div>\n' % (name, name, tag))

    secs = ''
    for c in cats:
        items = [x for x in LIB if x[1] == c]
        code_cards = ''
        for tag, cat, what, when, code, lesson in items:
            s = (tag + ' ' + what + ' ' + when + ' ' + code).lower()
            code_cards += '''        <article class="codecard" data-s="%s">
          <div class="cchead">
            <h3 dir="ltr" style="font-family:Mono,monospace">%s</h3>
            <span class="lesson">◆ الدرس %s</span>
            <button class="copybtn" type="button" data-copy><span class="ci">⧉</span><span class="cl">نسخ</span></button>
          </div>
          <pre class="code" dir="ltr"><code>%s</code></pre>
          <div class="expl">
            <div><span class="k">بيعمل إيه</span><p>%s</p></div>
            <div><span class="k">امتى تستخدمه</span><p>%s</p></div>
          </div>
          <div style="padding:0 18px 16px"><a class="small" href="/learn/%02d.html" style="color:var(--gold-l);font-weight:800">◆ افتح الدرس %s</a></div>
        </article>
''' % (H.escape(s, quote=True), esc(tag), ar_num(lesson), H.escape(code, quote=False), inline(what), inline(when), lesson, ar_num(lesson))
        secs += '''  <section class="libsec" id="sec-html-%d">
    <div class="libhead">
      <h2>HTML</h2>
      <span class="libtag">%s</span>
      <span class="libcount" id="cnt-html-%d">%s عنصر</span>
      <button class="backbtn" type="button">↩ غيّر اللغة</button>
    </div>
    <p class="libnote">مرجع كامل لكل وسوم HTML: بيعمل إيه، امتى تستخدمه، وكود جاهز للنسخ.</p>
    <div class="toolbar">
      <div class="search"><span style="color:#8A8A99">⌕</span><input id="lq" type="search" placeholder="دوّر باسم الوسم أو بأي كلمة في الشرح"></div>
    </div>
    <div class="codelist">
%s    </div>
    <p class="small" id="lempty" style="display:none;text-align:center;padding:36px 0">مفيش عنصر بالكلمة دي. جرّب كلمة تانية.</p>
  </section>
''' % (cats.index(c), esc(c), cats.index(c), ar_num(len(items)), code_cards)

    body = '''<main class="wrap" id="libraryRoot">
  <section class="works-hero">
    <div>
      <span class="eyebrow">◆ المكتبة</span>
      <h1>مرجع كامل لكل أكواد المنصة</h1>
      <p>اختار اللغة، وهتلاقي كل عناصرها قدامك: بيعمل إيه، امتى تستخدمه، وكود جاهز تنسخه، ولينك الدرس اللي شرحه.</p>
    </div>
    <div class="wstats">
      <div><b>%s</b><span>عنصر HTML</span></div>
      <div><b>%s</b><span>أقسام</span></div>
      <div><b>٨</b><span>لغات في الخطة</span></div>
    </div>
  </section>

  <div class="libpick" id="pick">
    <div class="pickhead"><h2>اختار اللغة الأول</h2><span>بعد ما تختار، كل عناصر اللغة تظهر تحت.</span></div>
    <div class="langgrid">
%s    </div>
    <div style="margin-top:16px">
      <p class="small" style="margin-bottom:10px">باقي اللغات بتتضاف مع كورساتها:</p>
      <div class="langgrid">
%s      </div>
    </div>
    <div class="emptybox">
      <span class="eb">◇</span>
      <b>لسه مختارتش لغة</b>
      <p>دوس على أي لغة فوق، وهتلاقي كل عناصرها بشرحها في نفس الصفحة.</p>
    </div>
  </div>

%s</main>
''' % (ar_num(len(LIB)), ar_num(len(cats)), cards, others, secs)
    write('library.html', page('المكتبة — مرجع أكواد HTML', 'مرجع كامل لكل وسوم HTML: شرح، أمثلة كود جاهزة للنسخ، ولينك الدرس.', body, '/library.html'))

# ---------------------------------------------------------------- works
def build_works():
    src = open('/workspace/mockups/works.html', encoding='utf-8').read()
    cards = re.findall(r'<a class="wcard" data-cat="([^"]+)" href="([^"]+)"[^>]*>(.*?)</a>', src, re.S)
    out = ''
    for cat, url, inner in cards:
        h3 = re.search(r'<h3>(.*?)</h3>', inner, re.S)
        p = re.search(r'<p>(.*?)</p>', inner, re.S)
        tags = re.findall(r'<span>([^<]+)</span>', re.search(r'<div class="tags">(.*?)</div>', inner, re.S).group(1))
        u = re.search(r'<span class="u">([^<]+)</span>', inner)
        catname = {'client': 'شغل عملاء', 'learn': 'تعليم', 'fun': 'ألعاب وترفيه', 'church': 'الكنيسة', 'tools': 'أدوات'}.get(cat, cat)
        out += '''    <a class="wcard" data-cat="%s" href="%s" target="_blank" rel="noopener">
      <div class="top"><h3>%s</h3><span class="cat">%s</span></div>
      <p>%s</p>
      <div class="tags">%s</div>
      <div class="go"><span>افتح الموقع ↗</span><span class="u">%s</span></div>
    </a>

''' % (cat, url, h3.group(1).strip(), catname, p.group(1).strip(), ''.join('<span>%s</span>' % t for t in tags), u.group(1).strip())

    body = '''<main class="wrap">
  <section class="works-hero">
    <div>
      <span class="eyebrow">◆ أعمالي</span>
      <h1>%s موقع، كلهم لايف</h1>
      <p>كل موقع هنا شغال على لينكه الحقيقي. دوّر بالاسم أو اختار قسم، والكارت بيفتح الموقع نفسه.</p>
    </div>
    <div class="wstats">
      <div><b>%s</b><span>موقع شغال</span></div>
      <div><b>٥</b><span>أقسام</span></div>
      <div><b>١٠٠٪</b><span>لايف على لينك حقيقي</span></div>
    </div>
  </section>

  <div class="toolbar">
    <div class="search"><span style="color:#8A8A99">⌕</span><input id="q" type="search" placeholder="دوّر باسم الموقع أو بالتقنية"></div>
    <div class="filters" style="margin:0">
      <span class="chip on" data-cat="all">الكل</span>
      <span class="chip" data-cat="client">شغل عملاء</span>
      <span class="chip" data-cat="learn">تعليم</span>
      <span class="chip" data-cat="fun">ألعاب وترفيه</span>
      <span class="chip" data-cat="church">الكنيسة</span>
      <span class="chip" data-cat="tools">أدوات</span>
    </div>
  </div>

  <div class="wgrid" id="grid">
%s  </div>

  <p class="small" id="empty" style="display:none;text-align:center;padding:40px 0">مفيش موقع بالاسم ده. جرّب كلمة تانية.</p>

  <section style="margin:26px 0 70px">
    <div class="panel" style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap">
      <div style="flex:1;min-width:240px">
        <b style="font-size:17px">عايز موقع زي ده؟</b><br>
        <span class="small">ابعتلي فكرة موقعك في سطرين، وأنا أرد عليك بخطة مبدئية وموعد التسليم.</span>
      </div>
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <a class="btn gold" href="https://wa.me/201551454381" target="_blank" rel="noopener">كلّمني على واتساب</a>
        <a class="btn ghost" href="mailto:beshoyhosny83@gmail.com">أو على الإيميل</a>
      </div>
    </div>
  </section>
</main>
''' % (ar_num(len(cards)), ar_num(len(cards)), out)
    write('works.html', page('أعمالي — بيشوي حسني', '٣٣ موقع من تطوير بيشوي حسني، كلهم شغالين على لينك حقيقي.', body, '/works.html'))

# ---------------------------------------------------------------- about
def build_about():
    body = '''<main class="wrap">
  <section style="padding:40px 0 10px;max-width:760px">
    <span class="eyebrow">◆ عن المنصة</span>
    <h1 style="font-size:38px">المنصة دي ليه موجودة</h1>
    <p style="color:var(--muted);font-size:16px;margin-top:16px">فيه كورسات برمجة بالعربي كتير، بس أغلبها إما فيديو من غير شرح مكتوب ترجع له، أو كلام نظري من غير كود تكتبه بإيدك. المنصة دي مبنية على العكس: كل درس شرح مكتوب كامل، كود جاهز تنسخه وتعدّل فيه، وكويز قصير يتأكد إنك فهمت قبل ما تكمل.</p>
    <p style="color:var(--muted);font-size:16px;margin-top:12px">وكل حاجة مجانية. مفيش أسعار، ولا اشتراك، ولا محتوى مقفول.</p>
  </section>

  <div class="grid" style="grid-template-columns:repeat(3,1fr);margin:30px 0 20px">
    <div class="panel"><b style="font-size:16px">شرح مكتوب كامل</b><p class="small" style="margin-top:8px;line-height:1.9">كل درس مكتوب بالكامل، مش ملخص. ترجع له في أي وقت وتقراه بالسرعة اللي تحبها.</p></div>
    <div class="panel"><b style="font-size:16px">كود جاهز للنسخ</b><p class="small" style="margin-top:8px;line-height:1.9">كل مثال كود بزرار نسخ. جرّبه، اكسره، وصلحه. ده اللي بيتعلم منه الناس فعلًا.</p></div>
    <div class="panel"><b style="font-size:16px">كويز بعد كل درس</b><p class="small" style="margin-top:8px;line-height:1.9">أسئلة قصيرة بتتجاوب في ثانية، وبتوريك السبب في الإجابة الصح.</p></div>
    <div class="panel"><b style="font-size:16px">مكتبة مرجعية</b><p class="small" style="margin-top:8px;line-height:1.9">كل وسوم اللغة في مكان واحد: بيعمل إيه، امتى تستخدمه، وكود جاهز.</p></div>
    <div class="panel"><b style="font-size:16px">تقدم محفوظ</b><p class="small" style="margin-top:8px;line-height:1.9">سجّل دخولك، وتقدمك يتحفظ على الجهاز اللي بتذاكر عليه. المزامنة بين الأجهزة لسه بتتجهّز.</p></div>
    <div class="panel"><b style="font-size:16px">شهادة إتمام</b><p class="small" style="margin-top:8px;line-height:1.9">بعد الاختبار النهائي، شهادة باسمك ورقم تحقق تقدر تشاركه.</p></div>
  </div>

  <section style="margin:30px 0 80px">
    <div class="panel" style="display:flex;align-items:center;gap:20px;flex-wrap:wrap">
      <span class="sig" style="font-size:34px">Beshoy Hosny</span>
      <div style="flex:1;min-width:240px">
        <b style="font-size:15px">مين بيشرح</b>
        <p class="small" style="margin-top:6px;line-height:1.9">بيشوي حسني، مطور ويب. بنى عشرات المواقع الحقيقية، وبيشرح اللي اتعلمه بالعربي وبس. تقدر تشوف أعمالي كلها على لينك حقيقي.</p>
      </div>
      <a class="btn gold" href="/works.html">شوف أعمالي</a>
    </div>
  </section>
</main>
'''
    write('about.html', page('عن المنصة — بيشوي حسني فور بروجرامينج', 'منصة تعليم برمجة بالعربي مجانية: شرح مكتوب، كود جاهز، كويز، وشهادة إتمام.', body, '/about.html'))

# ---------------------------------------------------------------- auth pages
def build_auth():
    login_body = '''<main class="authwrap">
  <div class="authcard">
    <h1>تسجيل الدخول</h1>
    <p class="lead">سجّل دخولك عشان تقدمك يتحفظ وتقدر تستلم شهادتك.</p>
    <form id="loginForm">
      <label class="field"><span>البريد الإلكتروني</span><input type="email" name="email" required autocomplete="email"></label>
      <label class="field"><span>كلمة السر</span><input type="password" name="password" required autocomplete="current-password"></label>
      <div class="formmsg" id="formMsg"></div>
      <button class="btn gold wide" type="submit">دخول</button>
    </form>
    <p class="authalt">مفيش حساب؟ <a href="/register.html">اعمل حساب جديد</a></p>
  </div>
</main>
'''
    write('login.html', page('تسجيل الدخول — بيشوي حسني فور بروجرامينج', 'سجّل دخولك لمتابعة تقدمك في الكورسات.', login_body, ''))

    reg_body = '''<main class="authwrap">
  <div class="authcard">
    <h1>إنشاء حساب</h1>
    <p class="lead">مجاني بالكامل. الحساب بيحفظ تقدمك وشهاداتك.</p>
    <form id="registerForm">
      <label class="field"><span>اسمك</span><input type="text" name="fullname" required autocomplete="name"></label>
      <label class="field"><span>البريد الإلكتروني</span><input type="email" name="email" required autocomplete="email"></label>
      <label class="field"><span>كلمة السر</span><input type="password" name="password" required minlength="6" autocomplete="new-password"></label>
      <div class="formmsg" id="formMsg"></div>
      <button class="btn gold wide" type="submit">إنشاء الحساب</button>
    </form>
    <p class="authalt">عندك حساب؟ <a href="/login.html">سجّل دخول</a></p>
  </div>
</main>
'''
    write('register.html', page('إنشاء حساب — بيشوي حسني فور بروجرامينج', 'اعمل حساب مجاني في منصة بيشوي حسني لمتابعة تقدمك واستلام شهادتك.', reg_body, ''))

    acc_body = '''<main class="wrap" id="accountRoot">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>حسابي</span></div>
  <h1 style="font-size:32px;margin:18px 0 4px">حسابي</h1>
  <p class="small" style="margin-bottom:10px"><span id="accName"></span> · <span id="accEmail"></span> · <span id="accMode"></span></p>

  <div class="accgrid">
    <div class="accbox">
      <h2>تقدمي</h2>
      <div class="cprog"><div class="pbar" style="flex:1"><i id="accBar" style="width:0%"></i></div><b id="accPct" style="font-size:13px;color:var(--gold-l)">٠٪</b></div>
      <p class="small" id="accCount" style="margin-bottom:6px">٠ من ٢٨ درس</p>
      <p class="small" id="accSync" style="margin-bottom:16px;color:var(--muted)">تقدمك وشهاداتك محفوظين على الجهاز ده.</p>
      <div class="accrow"><span>كورس HTML</span><a class="btn ghost" href="/courses/html.html">كمّل</a></div>
      <div class="accrow"><span>الاختبار النهائي</span><a class="btn ghost" href="/exam.html">ابدأ</a></div>
      <div class="hr"></div>
      <button class="btn ghost" id="signOut" type="button">تسجيل الخروج</button>
    </div>
    <div class="accbox">
      <h2>شهاداتي</h2>
      <div id="accCerts"><div class="accrow"><span>جاري التحميل…</span></div></div>
    </div>
  </div>

  <div class="accbox" id="accStatsBox" style="margin-top:16px">
    <h2>إحصائيات الأسبوع</h2>
    <p class="small" style="margin-bottom:4px">آخر ٧ أيام: الدروس اللي خلصتها، والأسئلة اللي حلّتها، وأيام المسار، والمشاريع.</p>
    <div class="wkgrid" id="wkBars"></div>
    <div class="wknums" id="wkNums"></div>
    <h2 style="margin-top:24px">الترتيب بين الطلبة</h2>
    <p class="small" style="margin-bottom:6px">أعلى ٢٠ طالب بعدد الدروس اللي خلّصوها. بيتحدّث مع كل درس.</p>
    <div id="lbList"><div class="accrow"><span>جاري التحميل…</span></div></div>
  </div>
</main>
'''
    write('account.html', page('حسابي — بيشوي حسني فور بروجرامينج', 'تقدمك في الكورسات وشهاداتك.', acc_body, ''))

    cert_body = '''<main class="certwrap" id="certRoot">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses/html.html">HTML</a> / <span>الشهادة</span></div>

  <div id="certGate" style="display:none" class="authcard" style="margin-top:20px">
    <h2 style="font-size:20px">الشهادة محتاجة اسمك</h2>
    <p class="small" style="margin:8px 0 14px">سجّل دخولك عشان الشهادة تطلع باسمك، أو اكتب اسمك تحت.</p>
    <a class="btn gold" href="/login.html">تسجيل الدخول</a>
  </div>

  <div id="certBody" style="display:none">
    <div class="cert">
      <div class="ribbon">شهادة إتمام</div>
      <div class="chead">
        <span class="cname">Beshoy Hosny</span>
        <span class="seal">BH<br>2026</span>
      </div>
      <h1>شهادة إتمام</h1>
      <div class="note">تشهد منصة بيشوي حسني فور بروجرامينج بأن</div>
      <div class="certname" id="certName">—</div>
      <div class="note">قد أتمّ بنجاح</div>
      <div class="course" id="certCourse">كورس HTML كامل</div>
      <div class="note">بعد اجتياز الاختبار النهائي والكويزات.</div>
      <div class="cgrid">
        <div>رقم الشهادة<b id="certNo" dir="ltr">—</b></div>
        <div>تاريخ الإصدار<b id="certDate" dir="ltr">—</b></div>
        <div>التحقق<b><a id="certLink" href="/verify.html" style="font-size:12px">صفحة التحقق</a></b></div>
      </div>
    </div>
    <div class="lnav" style="margin-top:22px">
      <a class="btn ghost" href="/courses/html.html">رجوع للكورس</a>
      <button class="btn gold" type="button" onclick="window.print()">اطبع أو احفظ PDF</button>
    </div>
    <div class="lnav" style="margin-top:10px;flex-wrap:wrap">
      <a class="btn ghost" id="shareWa" href="#" target="_blank" rel="noopener">شارك على واتساب</a>
      <a class="btn ghost" id="shareLi" href="#" target="_blank" rel="noopener">شارك على لينكدإن</a>
    </div>
  </div>
</main>
'''
    from courses_data import COURSES as _CRS
    _cl = {c['id']: c['lessons'] for c in _CRS}
    cert_head = '<script>window.BH_COURSE_LESSONS=' + json.dumps(_cl) + ';</script>\n'
    write('certificate.html', page('شهادة إتمام — بيشوي حسني فور بروجرامينج', 'شهادة إتمام كورس HTML باسمك ورقم تحقق.', cert_body, '', cert_head))

    verify_body = '''<main class="verifybox">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>التحقق من شهادة</span></div>
  <h1 style="font-size:30px;margin:16px 0 6px">التحقق من شهادة</h1>
  <p class="small" style="margin-bottom:18px">اكتب رقم الشهادة زي ما هو مكتوب عليها، وهيظهرلك اسم صاحبها والكورس وتاريخ الإصدار.</p>
  <form id="verifyForm">
    <label class="field"><span>رقم الشهادة</span><input type="text" name="no" placeholder="BH-HTML-2026-XXXXXX" dir="ltr" required></label>
    <button class="btn gold" type="submit">تحقق</button>
  </form>
  <div class="verifyres" id="verifyRes"></div>
</main>
'''
    write('verify.html', page('التحقق من شهادة — بيشوي حسني فور بروجرامينج', 'تحقق من صحة شهادة إتمام صادرة من المنصة.', verify_body, ''))

# ---------------------------------------------------------------- assets
# ---------------------------------------------------------------- quiz (امتحن نفسك)
def build_quiz():
    bank = [{'id': l['id'], 'phase': l['phase'], 'title': l['title'], 'quiz': l['quiz']} for l in LESSONS if l['quiz']]
    write('assets/quizbank.js', 'window.BH_QUIZBANK = ' + json.dumps(bank, ensure_ascii=False) + ';\n')

    body = '''<main class="wrap" id="quizRoot">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>امتحن نفسك</span></div>
  <section style="padding:26px 0 0;max-width:860px">
    <span class="eyebrow">&#9670; امتحن نفسك</span>
    <h1 style="font-size:32px;margin-bottom:10px">امتحن نفسك على اللي خلصته</h1>
    <p style="color:var(--muted);font-size:14.5px">الأسئلة بتتجاب من الدروس اللي أنت خلصتها بس، فمفيش سؤال في حاجة لسه مذاكرتهاش.</p>

    <div class="panel" style="margin:20px 0 18px">
      <div style="display:flex;gap:12px;flex-wrap:wrap;align-items:flex-end">
        <label class="field" style="margin:0;min-width:200px;flex:1">
          <span>اللغة</span>
          <select id="qzLang" style="width:100%;padding:12px 14px;border-radius:11px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.03);color:var(--txt);font-family:inherit">
            <option value="html">HTML</option>
          </select>
        </label>
        <label class="field" style="margin:0;min-width:200px;flex:1">
          <span>المستوى</span>
          <select id="qzPhase" style="width:100%;padding:12px 14px;border-radius:11px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.03);color:var(--txt);font-family:inherit">
            <option value="all">كل المستويات</option>
            <option value="الأساسيات">الأساسيات</option>
            <option value="الروابط والوسائط">الروابط والوسائط</option>
            <option value="البيانات">البيانات</option>
            <option value="الهيكل الدلالي">الهيكل الدلالي</option>
            <option value="الفورمات">الفورمات</option>
            <option value="الاحتراف">الاحتراف</option>
            <option value="المشروع">المشروع</option>
          </select>
        </label>
        <button class="btn gold" id="qzStart" type="button">ابدأ الامتحان</button>
      </div>
      <p class="small" id="qzInfo" style="margin-top:12px">لسه مختارتش. دوس «ابدأ الامتحان» وهنجهزلك ١٠ أسئلة.</p>
    </div>

    <div id="qzBox"></div>
    <div id="qzResult" class="formmsg" style="margin-bottom:60px"></div>
  </section>
</main>
'''
    write('quiz.html', page('امتحن نفسك — بيشوي حسني فور بروجرامينج',
                            'امتحن نفسك على دروس البرمجة اللي خلصتها: ١٠ أسئلة من الدروس المكتملة بس.',
                            body, '/courses/html.html', canon='/quiz.html',
                            extra_head='<script src="/assets/quizbank.js"></script>\n'))


# ---------------------------------------------------------------- ask my code
def build_askcode():
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>اسأل عن كودك</span></div>
  <section style="max-width:820px;padding:26px 0 0">
    <span class="eyebrow">&#9670; اسأل عن كودك</span>
    <h1 style="font-size:32px;margin:12px 0 10px">كودك مش شغال؟ الصقه هنا</h1>
    <p style="color:var(--muted);font-size:15px;line-height:2">الصق الكود اللي كتبته وقول المشكلة، والمساعد هيقول لك السطر الغلط والسبب والكود الصح. الكود مش بيتحفظ عندنا.</p>

    <form id="codeForm" style="margin-top:18px">
      <label class="field"><span>الكود</span>
        <textarea id="codeIn" rows="10" dir="ltr" spellcheck="false" placeholder="&lt;h1&gt;عنواني&lt;/h1&gt;&#10;&lt;p&gt;فقرة&lt;/p&gt;"></textarea>
      </label>
      <label class="field"><span>المشكلة إيه؟</span>
        <input id="codeQ" type="text" placeholder="مثال: العنوان مش ظاهر، أو الصفحة فاضية" autocomplete="off">
      </label>
      <button class="btn gold wide" id="codeBtn" type="submit">اسأل عن الكود</button>
      <div class="formmsg" id="codeMsg"></div>
    </form>
    <div class="askans" id="codeA" style="display:none"></div>
  </section>
</main>
'''
    write('ask-code.html', page('اسأل عن كودك — بيشوي حسني فور بروجرامينج',
                                'الصق كود HTML اللي كتبته، والمساعد يقول لك الغلط فين وليه والكود الصح.',
                                body, '', canon='/ask-code.html'))

# ---------------------------------------------------------------- newsletter
def build_newsletter():
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>النشرة</span></div>
  <section style="max-width:760px;padding:26px 0 0">
    <span class="eyebrow">&#9670; النشرة الأسبوعية</span>
    <h1 style="font-size:32px;margin:12px 0 10px">رسالة واحدة في الأسبوع، فيها اللي يفيدك فعلاً</h1>
    <p style="color:var(--muted);font-size:15.5px;line-height:2">درس مختار من دروس الأسبوع، وأي كورس جديد ينزل على المنصة، وأي أداة أو نصيحة تستاهل. مفيش إعلانات، ومفيش رسالة كل يوم.</p>

    <form id="nlForm" class="authcard" style="margin-top:22px;max-width:none">
      <label class="field"><span>اسمك (اختياري)</span><input type="text" name="name" autocomplete="name" placeholder="اسمك"></label>
      <label class="field"><span>بريدك الإلكتروني</span><input type="email" name="email" required autocomplete="email" placeholder="you@example.com" dir="ltr"></label>
      <button class="btn gold wide" type="submit" id="nlBtn">اشترك في النشرة</button>
      <div class="formmsg" id="nlMsg"></div>
    </form>

    <div class="hr"></div>
    <ul class="crlist" style="grid-template-columns:1fr;padding-inline-start:18px">
      <li>هنبعتلك رسالة تأكيد الأول، والاشتراك بيتم لما تدوس على اللينك اللي جواها.</li>
      <li>بريدك مش بيتباع ولا بيتشارك مع أي حد.</li>
      <li>تقدر تلغي الاشتراك في أي وقت من أي رسالة.</li>
    </ul>
  </section>
</main>
'''
    write('newsletter.html', page('النشرة الأسبوعية — بيشوي حسني فور بروجرامينج',
                                 'نشرة أسبوعية من منصة بيشوي حسني فور بروجرامينج: درس مختار، كورسات جديدة، ونصايح برمجة. رسالة واحدة في الأسبوع.',
                                 body, '', canon='/newsletter.html'))

# ---------------------------------------------------------------- seo
def build_seo():
    base = 'https://beshoy-platform-beshoyhosny83-4121.vercel.app'
    urls = ['/', '/courses/html.html', '/library.html', '/works.html', '/about.html', '/quiz.html',
            '/projects.html', '/roadmap.html', '/challenges.html',
            '/newsletter.html', '/ask-code.html', '/login.html', '/register.html', '/exam.html', '/verify.html']
    from courses_data import COURSES as CRS
    urls += ['/courses/%s.html' % c['id'] for c in CRS]
    urls += ['/learn/%02d.html' % l['id'] for l in LESSONS]
    items = ''.join('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>\n'
                    % (base, u, '1.0' if u == '/' else ('0.9' if '/learn/' in u else '0.7')) for u in urls)
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + '</urlset>\n')
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: ' + base + '/sitemap.xml\n')


def build_assets():
    base = open('/workspace/mockups/style.css', encoding='utf-8').read()
    extra = open(os.path.join(SRC, 'extra.css'), encoding='utf-8').read()
    write('assets/style.css', base + '\n' + extra)

    for f in ['app.js', 'auth.js']:
        shutil.copy(os.path.join(SRC, f), os.path.join(OUT, 'assets', f))

    import json as _json
    _cfg = {}
    _cfgp = os.path.join(SRC, 'supabase.json')
    if os.path.exists(_cfgp):
        _cfg = _json.load(open(_cfgp, encoding='utf-8'))
    _url = os.environ.get('SUPABASE_URL') or _cfg.get('url', '')
    _key = os.environ.get('SUPABASE_ANON_KEY') or _cfg.get('anon', '')
    write('assets/config.js', '/* مفاتيح Supabase — بتتولد وقت البناء من src/supabase.json */\n'
          'window.BH_CONFIG = ' + _json.dumps({
              'supabaseUrl': _url,
              'supabaseAnonKey': _key,
              'newsletterEndpoint': '',
              'botsBase': 'https://bh-bots.beshoyhosny83.workers.dev'
          }, ensure_ascii=False) + ';\n')

    write('manifest.webmanifest', '''{
  "name": "بيشوي حسني فور بروجرامينج",
  "short_name": "Beshoy Hosny",
  "description": "منصة تعليم برمجة بالعربي: شرح مكتوب، كود، كويز، وشهادة إتمام.",
  "lang": "ar",
  "dir": "rtl",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "background_color": "#08080B",
  "theme_color": "#08080B",
  "icons": [
    { "src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
''')

    write('sw.js', '''/* Service worker — تحميل أوفلاين للصفحات الأساسية */
const CACHE = 'bh-v1';
const CORE = ['/', '/courses/html.html', '/library.html', '/works.html', '/about.html',
  '/assets/style.css', '/assets/app.js', '/assets/auth.js', '/assets/config.js',
  '/icons/icon-192.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) =>
    Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
  ).then(() => self.clients.claim()));
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  e.respondWith(
    caches.match(req).then((hit) => {
      const net = fetch(req).then((res) => {
        if (res && res.status === 200) {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
        }
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
''')

# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    build_assets()
    build_index()
    build_course()
    for i, l in enumerate(LESSONS):
        prev_l = LESSONS[i - 1] if i > 0 else None
        next_l = LESSONS[i + 1] if i + 1 < len(LESSONS) else None
        build_lesson(l, prev_l, next_l)
    build_exam()
    build_library()
    build_works()
    build_quiz()
    build_roadmap()
    build_projects()
    build_challenges()
    build_course_pages()
    build_newsletter()
    build_askcode()
    build_seo()
    build_about()
    build_auth()
    print('lessons:', len(LESSONS), 'library items:', len(LIB))
    print('built into', OUT)

if __name__ == '__main__':
    main()
