# -*- coding: utf-8 -*-
"""يبني موقع منصة بيشوي حسني فور بروجرامينج من المحتوى المكتوب."""
import html as H
import json
import os
import re
import io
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
# ---------------- كورسات المنصة ----------------
CSS_LESSONS = []
CSS_EX = {}
for _i in range(1, 13):
    try:
        _mod = __import__('content_css_%d' % _i)
    except ImportError:
        continue
    CSS_LESSONS += getattr(_mod, 'LESSONS', [])
    CSS_EX.update(getattr(_mod, 'EX', {}))

try:
    from css_exam import EXAM as CSS_EXAM
except ImportError:
    CSS_EXAM = []

JS_LESSONS = []
JS_EX = {}
for _i in range(1, 13):
    try:
        _m = __import__('content_js_%d' % _i)
    except ImportError:
        continue
    JS_LESSONS += getattr(_m, 'LESSONS', [])
    JS_EX.update(getattr(_m, 'EX', {}))

SQL_LESSONS = []
SQL_EX = {}
for _i in range(1, 13):
    try:
        _m = __import__('content_sql_%d' % _i)
    except ImportError:
        continue
    SQL_LESSONS += getattr(_m, 'LESSONS', [])
    SQL_EX.update(getattr(_m, 'EX', {}))

REACT_LESSONS = []
REACT_EX = {}
for _i in range(1, 8):
    try:
        _m = __import__('content_react_%d' % _i)
    except ImportError:
        continue
    REACT_LESSONS += getattr(_m, 'LESSONS', [])
    REACT_EX.update(getattr(_m, 'EX', {}))

PYTHON_LESSONS = []
PYTHON_EX = {}
for _i in range(1, 8):
    try:
        _m = __import__('content_py_%d' % _i)
    except ImportError:
        continue
    PYTHON_LESSONS += getattr(_m, 'LESSONS', [])
    PYTHON_EX.update(getattr(_m, 'EX', {}))

C_LESSONS = []
C_EX = {}
for _i in range(1, 6):
    try:
        _m = __import__('content_c_%d' % _i)
    except ImportError:
        continue
    C_LESSONS += getattr(_m, 'LESSONS', [])
    C_EX.update(getattr(_m, 'EX', {}))

CPP_LESSONS = []
CPP_EX = {}
for _i in range(1, 7):
    try:
        _m = __import__('content_cpp_%d' % _i)
    except ImportError:
        continue
    CPP_LESSONS += getattr(_m, 'LESSONS', [])
    CPP_EX.update(getattr(_m, 'EX', {}))

CS_LESSONS = []
CS_EX = {}
for _i in range(1, 9):
    try:
        _m = __import__('content_cs_%d' % _i)
    except ImportError:
        continue
    CS_LESSONS += getattr(_m, 'LESSONS', [])
    CS_EX.update(getattr(_m, 'EX', {}))

from courses_data import COURSES as COURSE_META
from content_e import LESSONS as H_E, EX as H_EX_E
from content_f import LESSONS as H_F, EX as H_EX_F
from content_g import LESSONS as H_G, EX as H_EX_G
from content_h import LESSONS as H_H, EX as H_EX_H
from content_i import LESSONS as H_I, EX as H_EX_I

EXERCISES_BY_COURSE = {'sql': SQL_EX, 'css': CSS_EX, 'js': JS_EX, 'react': REACT_EX, 'python': PYTHON_EX, 'c': C_EX, 'cpp': CPP_EX, 'cs': CS_EX}

LESSONS = LA + LB + LC + LD
LIB = LIBS1 + LIBS2
COURSE_ID = 'html'
SITE = 'بيشوي حسني فور بروجرامينج'

# خطة كورس HTML: ١٠ وحدات و٥٠ درس. الأرقام هي أرقام الدروس الثابتة (اللينكات)،
# والترتيب جوه الوحدة هو ترتيب السير في الكورس.
HTML_UNITS = [
    ('مقدمة وإعداد', [1, 29, 2]),
    ('النص', [3, 4, 5, 30, 31, 32, 33, 34]),
    ('القوايم والروابط', [6, 7, 8, 35, 36]),
    ('الوسائط', [9, 10, 37, 11, 12, 27]),
    ('البنية الدلالية', [15, 38, 16, 39, 40, 21]),
    ('الجداول', [13, 41, 14]),
    ('الفورمات', [17, 18, 20, 42, 19, 43, 44, 26]),
    ('الميتا والسيو', [22, 23, 45, 24]),
    ('الوصولية', [25, 46, 47]),
    ('المشاريع', [48, 49, 50, 28]),
]

_HTML_RAW = LA + LB + LC + LD + H_E + H_F + H_G + H_H + H_I
_HTML_BY_ID = {l['id']: l for l in _HTML_RAW}


_HTML_NUM = {}


def _html_ordered():
    out = []
    n = 0
    for unit, ids in HTML_UNITS:
        for lid in ids:
            l = dict(_HTML_BY_ID[lid])
            l['phase'] = unit
            n += 1
            l['_n'] = n
            _HTML_NUM[lid] = n
            out.append(l)
    assert n == len(_HTML_RAW) == len(_HTML_BY_ID), (n, len(_HTML_RAW), len(_HTML_BY_ID))
    return out


HTML_LESSONS = _html_ordered()

# تمارين HTML: القديمة + الجديدة
for _d in (H_EX_E, H_EX_F, H_EX_G, H_EX_H, H_EX_I):
    EXERCISES.update(_d)

COURSE_LESSONS = {
    'html': HTML_LESSONS,
    'css': CSS_LESSONS,
    'js': JS_LESSONS,
    'react': REACT_LESSONS,
    'python': PYTHON_LESSONS,
    'c': C_LESSONS,
    'cpp': CPP_LESSONS,
    'cs': CS_LESSONS,
    'sql': SQL_LESSONS,
}
COURSE_EXAMS = {'html': FINAL_EXAM, 'css': CSS_EXAM}
_COURSE_IDS = ['html', 'css', 'js', 'react', 'python', 'c', 'cpp', 'cs', 'sql']

# كورسات الخطة اللي لسه مش جاهزة: بتظهر في الخريطة بشارة «قريبًا» ومش بتفتح
SOON_COURSES = [
    {'id': 'cf', 'name': 'Computer Fundamentals', 'glyph': 'PC', 'sub': 'أساسيات الكمبيوتر والإنترنت', 'level': 'مبتدئ', 'total': 25},
    {'id': 'pf', 'name': 'Programming Fundamentals', 'glyph': 'PF', 'sub': 'المتغيرات والشروط والحلقات', 'level': 'مبتدئ', 'total': 30},
    {'id': 'ps', 'name': 'Problem Solving', 'glyph': 'PS', 'sub': 'حل المشكلات والتفكير المنطقي', 'level': 'مبتدئ', 'total': 25},
    {'id': 'git', 'name': 'Git & GitHub', 'glyph': 'GIT', 'sub': 'إدارة الأكواد والمشاريع', 'level': 'مبتدئ', 'total': 20},
    {'id': 'ds', 'name': 'Data Structures', 'glyph': 'DS', 'sub': 'هياكل البيانات', 'level': 'متوسط', 'total': 30},
    {'id': 'algo', 'name': 'Algorithms', 'glyph': 'AL', 'sub': 'الخوارزميات', 'level': 'متقدم', 'total': 30},
    {'id': 'php', 'name': 'PHP', 'glyph': 'PHP', 'sub': 'ويب وMySQL وLaravel', 'level': 'متوسط', 'total': 35},
    {'id': 'sql', 'name': 'SQL', 'glyph': 'DB', 'sub': 'قواعد البيانات والاستعلامات', 'level': 'متوسط', 'total': 40},
    {'id': 'ts', 'name': 'TypeScript', 'glyph': 'TS', 'sub': 'JavaScript بأنواع', 'level': 'متوسط', 'total': 40},
    {'id': 'node', 'name': 'Node.js', 'glyph': 'N', 'sub': 'سيرفر بـJavaScript', 'level': 'متقدم', 'total': 40},
    {'id': 'java', 'name': 'Java', 'glyph': 'JV', 'sub': 'كائنات وأنظمة كبيرة', 'level': 'متوسط', 'total': 40},
    {'id': 'go', 'name': 'Go', 'glyph': 'GO', 'sub': 'Backend والسحابة', 'level': 'متقدم', 'total': 30},
    {'id': 'rust', 'name': 'Rust', 'glyph': 'RS', 'sub': 'أنظمة وأمان الذاكرة', 'level': 'متقدم', 'total': 30},
    {'id': 'kotlin', 'name': 'Kotlin', 'glyph': 'KT', 'sub': 'تطبيقات أندرويد', 'level': 'متقدم', 'total': 30},
    {'id': 'swift', 'name': 'Swift', 'glyph': 'SW', 'sub': 'تطبيقات iOS', 'level': 'متقدم', 'total': 30},
    {'id': 'dart', 'name': 'Dart & Flutter', 'glyph': 'FL', 'sub': 'تطبيقات موبايل بواجهة واحدة', 'level': 'متقدم', 'total': 30},
    {'id': 'r', 'name': 'R', 'glyph': 'R', 'sub': 'إحصاء وتحليل بيانات', 'level': 'متوسط', 'total': 25},
    {'id': 'nextjs', 'name': 'Next.js', 'glyph': 'NX', 'sub': 'React بإطار كامل: صفحات وسيرفر', 'level': 'متقدم', 'total': 40},
    {'id': 'vue', 'name': 'Vue', 'glyph': 'VU', 'sub': 'واجهات تدريجية وسهلة', 'level': 'متوسط', 'total': 35},
    {'id': 'angular', 'name': 'Angular', 'glyph': 'NG', 'sub': 'تطبيقات كبيرة بمنهج منظم', 'level': 'متقدم', 'total': 40},
    {'id': 'numpy', 'name': 'NumPy و Pandas', 'glyph': 'NP', 'sub': 'تحليل بيانات بايثون', 'level': 'متوسط', 'total': 30},
    {'id': 'ai', 'name': 'الذكاء الاصطناعي وتعلّم الآلة', 'glyph': 'AI', 'sub': 'من أول موديل لحد مشروع حقيقي', 'level': 'متقدم', 'total': 40},
    {'id': 'unity', 'name': 'Unity', 'glyph': 'U3', 'sub': 'ألعاب ثلاثية الأبعاد بـC#', 'level': 'متقدم', 'total': 35},
]
_META = {m['id']: m for m in COURSE_META}
_HTML_LEAD = ('خمسون درسًا من الصفر: من أول سطر لحد مشروع صفحة شخصية كاملة. كل درس فيه شرح مكتوب، '
              'كود جاهز للنسخ، وكويز قصير. وفي الآخر اختبار نهائي وشهادة إتمام باسمك.')


def _exam_label(n):
    if not n:
        return 'اختبار نهائي'
    return '%s اختبارات + نهائي' % ar_num(n)


def _build_course_defs():
    out = []
    for i, cid in enumerate(_COURSE_IDS, 1):
        m = _META.get(cid, {})
        lessons = [dict(l, _n=i + 1) for i, l in enumerate(COURSE_LESSONS.get(cid, []))]
        out.append({
            'id': cid,
            'num': i,
            'name': 'HTML' if cid == 'html' else m.get('name', cid.upper()),
            'glyph': '</>' if cid == 'html' else m.get('glyph', cid),
            'sub': 'هيكل أي صفحة ويب' if cid == 'html' else m.get('sub', ''),
            'level': 'مبتدئ' if cid == 'html' else m.get('level', 'مبتدئ'),
            'total': len(lessons) or m.get('lessons', 0),
            'lessons': lessons,
            'exam': COURSE_EXAMS.get(cid) or [],
            'legacy': cid == 'html',
            'title': m.get('title', 'كورس HTML كامل بالعربي — بيشوي حسني فور بروجرامينج'),
            'desc': m.get('desc', '٥٠ درس HTML بالعربي: شرح مكتوب، كود جاهز، كويز لكل درس، واختبار نهائي وشهادة إتمام.'),
            'lead': _HTML_LEAD if cid == 'html' else m.get('lead', ''),
        })
    return out


# الكورسات اللي بقت جاهزة بالكامل وبتظهر على المنصة (الباقي بيتجهّز)
READY_COURSES = {'html', 'css', 'js', 'react', 'python', 'c', 'cpp', 'cs'}

COURSE_DEFS = _build_course_defs()
_next_num = len(COURSE_DEFS)
for _sc in SOON_COURSES:
    if any(_c['id'] == _sc['id'] for _c in COURSE_DEFS):
        continue
    _next_num += 1
    COURSE_DEFS.append({
        'id': _sc['id'], 'num': _next_num, 'name': _sc['name'], 'glyph': _sc['glyph'],
        'sub': _sc['sub'], 'level': _sc['level'], 'total': _sc['total'], 'lessons': [],
        'exam': [], 'legacy': False, 'title': 'كورس %s — قريبًا' % _sc['name'],
        'desc': 'كورس %s بالعربي — قريبًا على منصة بيشوي حسني فور بروجرامينج.' % _sc['name'],
        'lead': '', 'soon': True,
    })
for _c in COURSE_DEFS:
    _c['live'] = _c['id'] in READY_COURSES and bool(_c['lessons'])
    # الاختبار النهائي بيتولّد من بنك الأسئلة على السيرفر، فمحتاج بس علامة إن الكورس ليه اختبار
    if _c['live'] and not _c['exam']:
        _c['exam'] = ['server'] * 25
PLAN_TOTAL = {'sql': 40}
for _c in COURSE_DEFS:
    if not _c['live'] and _c['id'] in PLAN_TOTAL:
        _c['total'] = PLAN_TOTAL[_c['id']]
COURSE_BY_ID = {c['id']: c for c in COURSE_DEFS}
LIVE_COURSES = [c for c in COURSE_DEFS if c['live']]
LIVE_COURSE_IDS = [c['id'] for c in LIVE_COURSES]


def lesson_url(c, lid):
    if c['id'] == 'html':
        return '/learn/html/%02d.html' % _HTML_NUM.get(lid, lid)
    return '/learn/%s/%02d.html' % (c['id'], lid)


def lesson_file(c, lid):
    if c['id'] == 'html':
        return 'learn/html/%02d.html' % _HTML_NUM.get(lid, lid)
    return 'learn/%s/%02d.html' % (c['id'], lid)


def course_url(c):
    return '/courses/%s.html' % c['id']


def course_file(c):
    return 'courses/%s.html' % c['id']


def exam_url(c):
    return '/exam.html' if c['legacy'] else '/exam/%s.html' % c['id']


def exam_file(c):
    return 'exam.html' if c['legacy'] else 'exam/%s.html' % c['id']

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


def latn(n):
    # أرقام لاتينية للعدّادات الصغيرة: «٥» العربي بيتقري «٠» في الخط الصغير
    return str(n)

_OLD_HTML_LINK = re.compile(r'/learn/(\d{2})\.html')


def _fix_old_links(html):
    def rep(m):
        n = _HTML_NUM.get(int(m.group(1)))
        return '/learn/html/%02d.html' % n if n else m.group(0)
    return _OLD_HTML_LINK.sub(rep, html)


def write(path, content):
    if path.endswith('.html'):
        content = _fix_old_links(content)
    full = os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)

# ---------------------------------------------------------------- layout
NAV = [
    ('/', 'الرئيسية'),
    ('/courses.html', 'الكورسات'),
    ('/paths.html', 'المسارات'),
    ('/roadmap.html', 'المسار'),
    ('/library.html', 'المكتبة'),
    ('/challenges.html', 'التحديات'),
    ('/projects.html', 'المشاريع'),
    ('/progress.html', 'تقدّمي'),
    ('/skills.html', 'مهاراتي'),
    ('/mistakes.html', 'أخطائي'),
    ('/works.html', 'أعمالي'),
    ('/about.html', 'عن المنصة'),
]

def header(active=''):
    links = ''
    for href, label in NAV:
        cls = ' class="on"' if (href == active or (href == '/courses.html' and active.startswith('/courses'))) else ''
        links += '      <a href="%s"%s>%s</a>\n' % (href, cls, label)
    return '''<header>
  <div class="wrap nav">
    <a class="brand" href="/">
      <span class="script">Beshoy</span>
      <span class="bar"></span>
      <span class="who"><b>BESHOY HOSNY</b><span>FOR PROGRAMMING</span></span>
    </a>
    <nav class="menu" id="mainMenu">
%s      <div class="navmore" id="navMore" hidden>
        <button class="navmore-btn" id="navMoreBtn" type="button" aria-expanded="false" aria-controls="navMoreList">المزيد <span aria-hidden="true">&#9662;</span></button>
        <div class="navmore-list" id="navMoreList" hidden></div>
      </div>
    </nav>
    <div class="navcta">
      <a class="offbadge" id="offBadge" href="/offline.html" hidden aria-label="التعلّم أوفلاين"><span class="ico2">&#8623;</span><span class="lbl">أوفلاين</span></a>
      <button class="themebtn" id="themeBtn" type="button"><span class="ico">☀</span><span class="lbl">نهاري</span></button>
      <span id="authSlot"><a class="btn gold" href="/register.html">اعمل حساب</a><a class="btn ghost sec" href="/login.html">سجّل دخول</a></span>
    </div>
  </div>
</header>
''' % links

def footer():
    return '''<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><span class="sig">Beshoy Hosny</span><p style="margin-top:8px">منصة تعليم برمجة بالعربي، من الصفر لحد ما تكتب كود لوحدك.</p></div>
      <div><h4>المنصة</h4><a href="/courses/html.html">الكورسات</a><a href="/roadmap.html">المسار</a><a href="/library.html">المكتبة</a><a href="/challenges.html">التحديات</a><a href="/projects.html">المشاريع</a><a href="/skills.html">مهاراتي</a><a href="/daily.html">تحدي اليوم</a><a href="/offline.html">أوفلاين</a><a href="/works.html">أعمالي</a></div>
      <div><h4>حسابك</h4><a href="/ask-code.html">اسأل عن كودك</a><a href="/newsletter.html">النشرة الأسبوعية</a><a href="/login.html">تسجيل الدخول</a><a href="/register.html">إنشاء حساب</a><a href="/account.html">شهاداتي</a></div>
      <div><h4>تواصل</h4><a href="mailto:beshoyhosny83@gmail.com">beshoyhosny83@gmail.com</a><a href="tel:+201551454381">+20 155 145 4381</a><a href="https://portfolio-alpha-ivory-45.vercel.app/" target="_blank" rel="noopener">البورتفوليو</a></div>
    </div>
    <div class="fbot"><span>© 2026 بيشوي حسني فور بروجرامينج، كل الحقوق محفوظة.</span><span>صُمم وطُوّر بواسطة بيشوي حسني</span></div>
  </div>
</footer>
'''

def course_lessons_map():
    return {c['id']: (len(c['lessons']) or c['total']) for c in COURSE_DEFS}

def write_lesson_index():
    idx = {}
    for c in LIVE_COURSES:
        rows = []
        for l in c['lessons']:
            rows.append([l['id'], l.get('_n', l['id']), l['title'], lesson_url(c, l['id'])])
        idx[c['id']] = rows
    write('assets/lesson-index.js', 'window.BH_LESSON_INDEX = ' + json.dumps(idx, ensure_ascii=False) + ';\n')


def write_course_lessons():
    _cl = course_lessons_map()
    _names = {c['id']: 'كورس ' + c['name'] + ' كامل بالعربي' for c in COURSE_DEFS}
    write('assets/course-lessons.js',
          'window.BH_COURSE_LESSONS = ' + json.dumps(_cl) + ';\n'
          'window.BH_COURSE_NAMES = ' + json.dumps(_names, ensure_ascii=False) + ';\n')
    return _cl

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
<script src="/assets/course-lessons.js"></script>
<script src="/assets/lesson-index.js"></script>
<script src="/assets/config.js"></script>
<script src="/assets/auth.js"></script>
<script src="/assets/app.js"></script>
</body>
</html>
''' % (title, desc, extra_head, head_extra, header(active), body, footer())

# ---------------------------------------------------------------- index
def course_card(i, c):
    badge = {'مبتدئ': 'beg', 'متوسط': 'mid', 'متقدم': 'adv'}[c['level']]
    live = bool(c.get('live'))
    n = len(c['lessons']) if live else c['total']
    if live:
        foot = ('<div class="pbar"><i id="cbar-%s" style="width:0%%"></i></div>'
                '<div style="display:flex;justify-content:space-between"><span class="small" id="ctext-%s">0 من %s درس</span>'
                '<span class="small" style="color:var(--gold-l)">ابدأ</span></div>' % (c['id'], c['id'], latn(n)))
        cls = 'card'
        href = course_url(c)
        soon = '<span class="badge ready">كامل</span>'
        ready = ''
    else:
        foot = ('<span class="small">%s درس مخطط · شرح مكتوب وكود وتمارين ومشروع</span>'
                % latn(c['total']))
        cls = 'card soon-card'
        href = course_url(c)
        soon = '<span class="soon">قيد الإعداد</span>'
        ready = ''
    LANG_IMG = {'html': 'html.svg', 'css': 'css.svg', 'js': 'js.png', 'react': 'react.svg',
                'python': 'python.svg', 'c': 'c.png', 'cpp': 'cpp.svg', 'cs': 'cs.png',
                'sql': 'postgresql-orig.svg', 'ts': 'typescript-orig.svg', 'node': 'nodejs-orig.svg',
                'java': 'java-orig.svg', 'go': 'go-orig.svg', 'rust': 'rust-orig.svg',
                'kotlin': 'kotlin-orig.svg', 'swift': 'swift-orig.svg', 'dart': 'flutter-orig.svg',
                'r': 'r-orig.svg'}
    img = LANG_IMG.get(c['id'])
    if img:
        glyph_html = ('<img src="/assets/lang/%s" alt="%s" loading="lazy" decoding="async" '
                      'width="44" height="44">' % (img, H.escape(c['name'], quote=False)))
    else:
        glyph_html = '<b class="glyph-t">%s</b>' % H.escape(c.get('glyph', c['name'])[:3], quote=False)
    tag = 'a' if href else 'div'
    hattr = (' href="%s"' % href) if href else ' role="link" aria-disabled="true" tabindex="-1"'
    return '''    <%(tag)s class="%(cls)s"%(hattr)s>
      <span class="num">%(num)s</span>
      <span class="glyph">%(glyph)s</span>
      <h3 dir="ltr" style="text-align:right">%(name)s</h3>
      <span class="sub">%(sub)s</span>
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><span class="badge %(badge)s">%(level)s</span>%(soon)s%(ready)s</div>
      <div class="meta"><span>%(total)s درس</span><i>&#183;</i><span>كويز لكل درس + اختبار نهائي</span></div>
      <div class="foot" style="flex-direction:column;align-items:stretch;gap:8px">%(foot)s</div>
    </%(tag)s>''' % {'tag': tag, 'cls': cls, 'hattr': hattr, 'num': '%02d' % (i + 1),
                     'glyph': glyph_html, 'name': H.escape(c['name'], quote=False), 'sub': c['sub'],
                     'badge': badge, 'level': c['level'], 'soon': soon, 'ready': ready,
                     'total': latn(n), 'foot': foot}



# ---------------------------------------------------------------- career paths
CAREER_PATHS = [
    ('fullstack', 'Full-Stack Web Developer', 'مطوّر ويب متكامل', 'أساسي',
     ['HTML', 'CSS', 'JavaScript', 'TypeScript', 'React', 'Next.js', 'Node.js', 'PostgreSQL'],
     ['متجر إلكتروني', 'منطقة تعليمية', 'نظام إدارة'],
     ['بناء صفحات متوافقة مع الموبايل', 'ربط الواجهة بـAPI', 'إدارة حالة التطبيق', 'قواعد بيانات علائقية', 'نشر تطبيق كامل']),
    ('ai', 'AI & Machine Learning', 'ذكاء اصطناعي وتعلّم آلي', 'متقدم',
     ['Python', 'NumPy', 'Pandas', 'إحصاء', 'Machine Learning', 'Deep Learning', 'AI APIs'],
     ['نظام توصيات', 'تحليل بيانات', 'مساعد ذكي'],
     ['تنظيف وتحليل البيانات', 'التفكير الإحصائي', 'بناء نموذج تنبؤي', 'تقييم النموذج', 'ربط نموذج بـAPI']),
    ('data', 'Data Science & Analytics', 'علم وتحليل البيانات', 'متوسط',
     ['Python', 'SQL', 'Excel', 'إحصاء', 'Pandas', 'Visualization', 'Power BI'],
     ['Dashboard مبيعات', 'تحليل بيانات حقيقية', 'تقارير'],
     ['كتابة استعلامات تحليلية', 'تحويل البيانات لأرقام مفهومة', 'بناء لوحة مؤشرات', 'سرد النتائج لغير التقنيين']),
    ('security', 'Cybersecurity', 'الأمن السيبراني', 'متقدم',
     ['Networking', 'Linux', 'Python', 'أساسيات الأمان', 'Web Security', 'Ethical Hacking Labs'],
     ['مختبر تحليل سجلات', 'فحص أمان تطبيق تجريبي'],
     ['فهم الشبكات والبروتوكولات', 'أوامر لينكس الأساسية', 'أتمتة الفحص بـPython', 'تحليل السجلات', 'اكتشاف الثغرات الشائعة']),
    ('mobile', 'Mobile Development', 'تطوير تطبيقات الموبايل', 'متوسط',
     ['Dart', 'Flutter', 'APIs', 'Firebase', 'State Management'],
     ['تطبيق مهام', 'تطبيق متجر', 'تطبيق محادثات'],
     ['بناء واجهات موبايل', 'التعامل مع API', 'تخزين محلي ومزامنة', 'إدارة الحالة', 'نشر التطبيق']),
    ('devops', 'DevOps & Cloud', 'ديفوبس والسحابة', 'متقدم',
     ['Linux', 'Git', 'Bash', 'Docker', 'CI/CD', 'Cloud', 'Kubernetes'],
     ['نشر تطبيق كامل مع Pipeline آلي'],
     ['إدارة سيرفرات لينكس', 'أتمتة بـBash', 'تعبئة التطبيقات بـDocker', 'بناء خط نشر آلي', 'مراقبة الخدمات']),
    ('gamedev', 'Game Development', 'تطوير الألعاب', 'متوسط',
     ['C#', 'Unity', 'فيزياء الألعاب', 'تصميم الألعاب', 'أساسيات 3D'],
     ['لعبة 2D', 'لعبة 3D بسيطة'],
     ['برمجة ميكانيكا اللعب', 'إدارة المشاهد والكائنات', 'فيزياء وتصادم', 'تجربة لاعب قابلة للتعديل']),
    ('swe', 'Software Engineering', 'هندسة البرمجيات', 'متقدم',
     ['C++ أو Java', 'OOP', 'Data Structures', 'Algorithms', 'Design Patterns', 'Testing', 'Architecture'],
     ['نظام إدارة متكامل بتصميم احترافي'],
     ['تصميم كود قابل للتوسع', 'هياكل بيانات وخوارزميات', 'أنماط تصميم', 'اختبارات آلية', 'مراجعة كود']),
]

PATH_BY_SLUG = {p[0]: p for p in CAREER_PATHS}


def build_paths():
    cards = []
    for i, (slug, en, ar, level, track, projects, skills) in enumerate(CAREER_PATHS, 1):
        chips = ''.join('<span class="pchip ltr">%s</span>' % H.escape(t, quote=False) for t in track)
        cards.append('''    <a class="card pathcard" href="/paths/%s.html">
      <span class="num">%02d</span>
      <h3>%s</h3>
      <span class="sub" dir="ltr" style="text-align:right">%s</span>
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><span class="badge mid">%s</span><span class="badge ready">التفاصيل</span></div>
      <div class="ptrack">%s</div>
      <div class="foot"><span class="small">مشاريع التخرج: %s</span></div>
    </a>''' % (slug, i, H.escape(ar, quote=False), H.escape(en, quote=False), level, chips,
                 ' &#183; '.join(H.escape(x, quote=False) for x in projects)))
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>المسارات</span></div>
  <section style="padding:26px 0 6px;max-width:880px">
    <span class="eyebrow">&#9670; المسارات التخصصية</span>
    <h1 style="font-size:34px;margin:12px 0 10px">٨ مسارات، كل واحد بيوصل لمجال شغل</h1>
    <p style="color:var(--muted);font-size:15.5px;line-height:2">اختار المجال اللي عايز تشتغل فيه، وافتح المسار تشوف ترتيب الكورسات والمهارات ومشاريع التخرج. المسار مفتوح للقراءة من دلوقتي، والكورس اللي لسه مش جاهز عليه «قريبًا» وبيتفتح لما يخلص.</p>
  </section>
  <div class="grid" style="margin-top:18px">
%s
  </div>
  <p class="small" style="margin:18px 0 70px">الأساس الأول لكل المسارات: <a href="/courses.html">كورسات البرمجة</a>.</p>
</main>''' % chr(10).join(cards)
    write('paths.html', page('المسارات التخصصية — بيشوي حسني فور بروجرامينج',
                             'ثمانية مسارات تخصصية في البرمجة: ويب متكامل، ذكاء اصطناعي، تحليل بيانات، أمن سيبراني، موبايل، ديفوبس، ألعاب، وهندسة برمجيات.',
                             body, '/paths.html'))

    for i, (slug, en, ar, level, track, projects, skills) in enumerate(CAREER_PATHS, 1):
        steps = []
        for j, t in enumerate(track, 1):
            cid = _course_for_track(t)
            c = COURSE_BY_ID.get(cid) if cid else None
            if c and c['live']:
                link = '<a class="pstep live" href="%s"><b>%s</b><span>%s</span></a>' % (
                    course_url(c), H.escape(t, quote=False), 'كورس جاهز — افتحه')
            else:
                link = '<div class="pstep soon"><b>%s</b><span>قريبًا</span></div>' % H.escape(t, quote=False)
            steps.append('      <li>%s</li>' % link)
        skills_html = ''.join('<li>%s</li>' % H.escape(x, quote=False) for x in skills)
        projects_html = ''.join('<li>%s</li>' % H.escape(x, quote=False) for x in projects)
        pbody = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/paths.html">المسارات</a> / <span>%s</span></div>
  <section style="padding:26px 0 8px;max-width:900px">
    <span class="eyebrow">&#9670; مسار تخصصي &#183; %s</span>
    <h1 style="font-size:32px;margin:12px 0 6px">%s</h1>
    <p class="sub" dir="ltr" style="text-align:right;color:var(--muted);font-size:15px">%s</p>
    <p style="color:var(--muted);font-size:15.5px;line-height:2;margin-top:10px">المسار ده بيمشي بالترتيب من أول كورس لآخره. الكورس اللي عليه «قريبًا» لسه بيتكتب، وبيتفتح أول ما يخلص — والكورس الجاهز بتدوس عليه وبتدخل دروسه على طول.</p>
  </section>
  <div class="pgrid">
    <section class="panel">
      <b style="font-size:15px">ترتيب الكورسات</b>
      <ol class="psteps">
%s
      </ol>
    </section>
    <aside>
      <div class="panel"><b style="font-size:15px">المهارات اللي بتطلع بيها</b><ul class="plist">%s</ul></div>
      <div class="panel" style="margin-top:14px"><b style="font-size:15px">مشاريع التخرج</b><ul class="plist">%s</ul></div>
      <div class="panel" style="margin-top:14px"><b style="font-size:15px">الاختبار والشهادة</b><p class="small" style="margin:6px 0 0;color:var(--muted)">كل كورس في المسار ليه اختبار نهائي (٢٥ سؤال، النجاح ٧٠٪) وشهادة إتمام برقم تحقق. وخلاص المسار بتطلع لك شهادة المسار الكامل.</p></div>
    </aside>
  </div>
  <p class="small" style="margin:20px 0 70px"><a href="/paths.html">&#8592; كل المسارات</a> &#183; <a href="/courses.html">كل الكورسات</a></p>
</main>''' % (H.escape(ar, quote=False), H.escape(level, quote=False), H.escape(ar, quote=False),
                H.escape(en, quote=False), chr(10).join(steps), skills_html, projects_html)
        write('paths/%s.html' % slug, page('%s — مسار تخصصي في منصة بيشوي حسني' % ar,
                                           'مسار %s: ترتيب الكورسات والمهارات ومشاريع التخرج على منصة بيشوي حسني فور بروجرامينج.' % ar,
                                           pbody, '/paths.html'))


def _course_for_track(label):
    t = label.lower()
    table = {
        'html': 'html', 'css': 'css', 'javascript': 'js', 'react': 'react', 'python': 'python',
        'typescript': 'ts', 'node.js': 'node', 'postgresql': 'sql', 'sql': 'sql', 'java': 'java',
        'go': 'go', 'rust': 'rust', 'kotlin': 'kotlin', 'swift': 'swift', 'flutter': 'dart',
        'dart': 'dart', 'c#': 'cs', 'c++': 'cpp', 'c': 'c', 'r': 'r',
    }
    return table.get(t)


def build_index():
    cards = '\n'.join(course_card(i, c) for i, c in enumerate(COURSE_DEFS))
    sec_cards = []
    for sid, title, sub, ids in SECTION_DEFS:
        cs = [COURSE_BY_ID[i] for i in ids if i in COURSE_BY_ID]
        ready = sum(1 for c in cs if c['live'])
        sec_cards.append('''    <a class="seccard" href="%s">
      <b>%s</b>
      <span class="secmeta">%s كورس &#183; %s جاهز دلوقتي</span>
      <span class="secdesc">%s</span>
      <span class="seclink">افتح القسم &#8592;</span>
    </a>''' % (section_url(sid), H.escape(title, quote=False), latn(len(cs)), latn(ready), H.escape(sub, quote=False)))
    sec_block = '''  <div class="sec-head">
    <div>
      <h2>الأقسام</h2>
      <p>خمسة أقسام، وكل قسم فيه كورساته كلها: الجاهز بيفتح على طول، واللي قيد الإعداد بتشوف خطته.</p>
    </div>
    <a class="btn ghost" href="/courses.html">كل الكورسات</a>
  </div>
  <div class="secgrid">
%s
  </div>

''' % '\n'.join(sec_cards)
    body = '''<main class="wrap">
  <section class="hero">
    <div>
      <span class="eyebrow">◆ منصة بيشوي حسني للبرمجة، كلها بالعربي ومجانية</span>
      <h1>اتعلم البرمجة من الصفر،<br>ودرس ورا درس <em>لحد ما تكتب كود لوحدك</em></h1>
      <p>٨ كورسات مرتّبة بالترتيب الصح: <span class="ltr">HTML</span> وبعده <span class="ltr">CSS</span> وبعده <span class="ltr">JavaScript</span>، لحد <span class="ltr">C#</span>. كل درس فيه شرح مكتوب، كود جاهز تنسخه وتجربه، وكويز صغير يتأكد إنك فهمت. وفي آخر كل كورس اختبار نهائي وشهادة إتمام باسمك.</p>
      <div class="herocta">
        <a class="btn gold" id="startBtn" href="/learn/html/01.html">ابدأ من الصفر</a>
        <a class="btn ghost" id="resumeBtn" href="/courses.html" hidden>كمّل من حيث وقفت</a>
        <a class="btn ghost" href="/library.html">شوف المكتبة</a>
        <span class="streakchip" id="streakChip" hidden></span>
      </div>
      <div class="stats">
        <div class="stat"><b>٨</b><span>كورسات مرتبة</span></div>
        <div class="stat"><b>%s</b><span>درس جاهز</span></div>
        <div class="stat"><b>%s</b><span>سؤال كويز</span></div>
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

  <section class="dailycard">
    <div>
      <span class="eyebrow">&#9670; تحدي اليوم</span>
      <h2>5 أسئلة من كورسات مختلفة، في 5 دقايق</h2>
      <p>سؤال جديد كل يوم من بنك أسئلة المنصة. كل غلطة بتتسجل في «أخطائي» وترجعلك للمراجعة بعد يوم — فالتحدي بيفضل يبني على اللي نسيت.</p>
    </div>
    <div class="dcR">
      <a class="btn gold" href="/daily.html">ابدأ تحدي النهاردة</a>
      <span class="small" id="dailyState"></span>
      <a class="small" href="/offline.html" id="offLine" style="color:#ffd47a;text-decoration:none">التعلّم أوفلاين</a>
    </div>
  </section>

%s  <div class="sec-head">
    <div>
      <h2>الكورسات</h2>
      <p>ابدأ من الأول وامشي بالترتيب، أو ادخل على الكورس اللي محتاجه.</p>
    </div>
    <span class="small">٨ كورسات كاملة · ٣٧٠ درس جاهز</span>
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
''' % (ar_num(sum(len(c['lessons']) for c in LIVE_COURSES)),
       ar_num(sum(len(l['quiz']) for c in LIVE_COURSES for l in c['lessons'])), sec_block, cards)
    write('index.html', page('بيشوي حسني فور بروجرامينج — تعلّم البرمجة بالعربي', 'منصة تعليم برمجة بالعربي: كورسات HTML وCSS وJavaScript وغيرها، شرح مكتوب وكود وكويز وشهادة إتمام.', body, '/'))

# ---------------------------------------------------------------- catalog
SECTION_DEFS = [
    ('web', 'أساسيات الويب', 'هيكل الصفحة، التنسيق، التفاعل، الأنواع، وقواعد البيانات — الأساس اللي أي مسار ويب بيبدأ منه.',
     ['html', 'css', 'js', 'ts', 'sql']),
    ('frontend', 'الواجهات الحديثة', 'أطر عمل الواجهات اللي بتشتغل بيها الشركات: React وNext.js وVue وAngular.',
     ['react', 'nextjs', 'vue', 'angular']),
    ('python-ai', 'بايثون والذكاء الاصطناعي', 'من أساسيات بايثون لحد تحليل البيانات وبناء موديلات تعلّم الآلة.',
     ['python', 'numpy', 'ai']),
    ('systems', 'أساسيات الأنظمة', 'لغات قريبة من الهاردوير وسريعة: C وC++ وRust وGo.',
     ['c', 'cpp', 'rust', 'go']),
    ('apps-games', 'التطبيقات والألعاب', 'تطبيقات وموبايل وألعاب: C# وJava وKotlin وUnity وSwift.',
     ['cs', 'java', 'kotlin', 'unity', 'swift']),
]
SECTION_BY_ID = {d[0]: d for d in SECTION_DEFS}
CATALOG_SECTIONS = [(d[1], d[2], d[3]) for d in SECTION_DEFS]


def section_url(sid):
    return '/sections/%s.html' % sid


def build_section(sec):
    sid, title, sub, ids = sec
    courses = [COURSE_BY_ID[i] for i in ids if i in COURSE_BY_ID]
    ready = [c for c in courses if c['live']]
    cards = '\n'.join(course_card(k, c) for k, c in enumerate(courses))
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses.html">الكورسات</a> / <span>%s</span></div>
  <section class="sec-hero">
    <span class="eyebrow">&#9670; قسم</span>
    <h1>%s</h1>
    <p>%s</p>
    <div class="seccount"><b>%s</b> كورس في القسم &#183; <b>%s</b> جاهز دلوقتي &#183; <b>%s</b> قيد الإعداد</div>
    <div class="herocta">
      <a class="btn gold" href="%s">ابدأ من أول كورس جاهز</a>
      <a class="btn ghost" href="/courses.html">كل الأقسام</a>
    </div>
  </section>
  <div class="sec-head"><div><h2>كورسات القسم</h2><p>الجاهز بيفتح على طول، واللي قيد الإعداد بتشوف خطته.</p></div></div>
  <div class="grid">
%s
  </div>
</main>''' % (H.escape(title, quote=False), H.escape(title, quote=False), H.escape(sub, quote=False),
                latn(len(courses)), latn(len(ready)), latn(len(courses) - len(ready)),
                course_url(ready[0]) if ready else '/courses.html', cards)
    write('sections/%s.html' % sid, page('%s — كورسات بيشوي حسني فور بروجرامينج' % title,
                                          '%s: %s' % (title, sub), body, '/courses.html',
                                          canon=section_url(sid)))


def build_soon_course(c):
    others = [x for x in COURSE_BY_ID.values() if x['live']][:3]
    rows = ''.join('      <li>%s</li>\n' % t for t in (
        'شرح مكتوب مفصّل لكل درس، بنفس عمق كورس HTML.',
        'كود جاهز للنسخ والتجربة في المتصفح على طول.',
        'تمرين بعد كل درس + كويز قصير يتأكد إنك فهمت.',
        'مشروع صغير في آخر كل مرحلة، واختبار نهائي وشهادة إتمام.'))
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses.html">الكورسات</a> / <span>%s</span></div>
  <section class="hero hero-course soonhero">
    <div>
      <span class="eyebrow">&#9670; قيد الإعداد</span>
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0 2px"><span class="soon">قيد الإعداد</span><span class="small">%s درس مخطط</span><span class="small">%s</span></div>
      <h1>كورس <em>%s</em></h1>
      <p>%s الكورس بيتجهّز بنفس الطريقة: دروس متسلسلة من الصفر، كود بيتكتب قدامك خطوة بخطوة، وتمارين بتتحل في المتصفح.</p>
      <form class="notifyform" id="notifyForm" data-course="%s" novalidate>
        <label class="field" style="margin:0"><span>بريدك الإلكتروني</span>
          <input type="email" name="email" required autocomplete="email" placeholder="you@example.com" dir="ltr"></label>
        <button class="btn gold" type="submit" id="notifyBtn">عرّفني لما ينزل</button>
        <div class="formmsg" id="notifyMsg"></div>
      </form>
      <p class="small" style="margin-top:10px">هنبعتلك إيميل واحد لما الكورس ينزل — مفيش رسائل تانية، ومفيش مشاركة لبريدك مع أي حد.</p>
      <div class="herocta" style="margin-top:6px"><a class="btn ghost" href="%s">شوف كورس جاهز</a></div>
    </div>
    <div class="panel">
      <b style="font-size:14.5px">الخطة</b>
      <ul class="crlist" style="grid-template-columns:1fr;padding-inline-start:18px;margin-top:10px">%s</ul>
    </div>
  </section>
</main>''' % (H.escape(c['name'], quote=False), latn(c['total']), H.escape(c['level'], quote=False),
                H.escape(c['name'], quote=False), H.escape(c['sub'], quote=False),
                H.escape(c['id'], quote=False), course_url(others[0]) if others else '/courses.html', rows)
    write('courses/%s.html' % c['id'], page('كورس %s — قيد الإعداد | بيشوي حسني فور بروجرامينج' % c['name'],
                                             'كورس %s بالعربي — قيد الإعداد على منصة بيشوي حسني فور بروجرامينج.' % c['name'],
                                             body, '/courses.html', canon=course_url(c)))


def build_sections():
    for sec in SECTION_DEFS:
        build_section(sec)


def build_catalog():
    idx = {c['id']: i for i, c in enumerate(COURSE_DEFS)}
    sections_html = []
    for title, subtitle, ids in CATALOG_SECTIONS:
        ordered = sorted([cid for cid in ids if cid in COURSE_BY_ID],
                         key=lambda cid: 0 if COURSE_BY_ID[cid]['live'] else 1)
        cards = '\n'.join(course_card(k, COURSE_BY_ID[cid]) for k, cid in enumerate(ordered))
        ready = sum(1 for cid in ids if cid in COURSE_BY_ID and COURSE_BY_ID[cid]['live'])
        sections_html.append('''  <section class="catsec">
    <div class="cathead">
      <h2>%s</h2>
      <span class="small">%s</span>
      <span class="catcount">%s من %s جاهز</span>
    </div>
    <div class="grid">
%s
    </div>
  </section>''' % (H.escape(title, quote=False), H.escape(subtitle, quote=False),
                      latn(ready), latn(len(ids)), cards))
    paths_block = '''  <section class="catsec">
    <div class="cathead">
      <h2>المسارات التخصصية</h2>
      <span class="small">مش متأكد تبدأ منين؟ اختار المجال اللي عايز تشتغل فيه، وشوف ترتيب الكورسات والمهارات ومشاريع التخرج في كل مسار.</span>
    </div>
    <a class="card pathlink" href="/paths.html">
      <b>٨ مسارات: ويب متكامل، ذكاء اصطناعي، تحليل بيانات، أمن سيبراني، موبايل، ديفوبس، ألعاب، هندسة برمجيات</b>
      <span class="small">افتح المسارات ←</span>
    </a>
  </section>'''
    live_n = len(LIVE_COURSES)
    body = '''<main class="wrap">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>الكورسات</span></div>
  <section style="padding:26px 0 6px;max-width:860px">
    <span class="eyebrow">&#9670; الكورسات</span>
    <h1 style="font-size:34px;margin:12px 0 10px">خريطة الكورسات كاملة</h1>
    <p style="color:var(--muted);font-size:15.5px;line-height:2">الكورسات متقسمة بالترتيب الصح للتعلم: أساسيات الأول، وبعدها الويب، وبعدها لغات البرمجة العامة، وبعدها المتقدمة. الجاهز بيفتح على طول، واللي عليه «قريبًا» بيتفتح لما يخلص. كل كورس فيه شرح مكتوب وكود جاهز وكويز لكل درس، وفي آخره اختبار نهائي وشهادة إتمام.</p>
  </section>
%s
%s
  <p class="small" style="margin:18px 0 8px;color:var(--muted)">شعارات اللغات ملك أصحابها، مصدرها devicon وWikimedia Commons، ومستخدمة للتعريف بالتقنية فقط.</p>
  <p class="small" style="margin:0 0 70px">الجاهز دلوقتي: %s كورس كامل، %s درس، وكويز لكل درس واختبار نهائي وشهادة في آخر كل كورس.</p>
</main>''' % (chr(10).join(sections_html), paths_block, ar_num(live_n),
              ar_num(sum(len(c['lessons']) for c in LIVE_COURSES)))
    write('courses.html', page('الكورسات — بيشوي حسني فور بروجرامينج',
                               'كورسات البرمجة بالعربي مقسمة: أساسيات، لغات ويب، لغات عامة، ولغات متقدمة — شرح مكتوب وكود وكويز وشهادة إتمام.',
                               body, '/courses.html'))


# ---------------------------------------------------------------- course page
def build_course(c):
    ls = c['lessons']
    phases = []
    for l in ls:
        if not phases or phases[-1][0] != l['phase']:
            phases.append((l['phase'], []))
        phases[-1][1].append(l)

    parts = []
    for ph, items in phases:
        rows = ''
        for l in items:
            rows += ('      <li data-l="%d"><span class="st">%s</span> <a class="tx" href="%s">%s</a><span class="d">%s د</span></li>\n'
                     % (l['id'], ar_num(l.get('_n', l['id'])), lesson_url(c, l['id']), esc(l['title']), ar_num(l['min'])))
        parts.append('''    <section style="margin-bottom:26px">
      <h2 style="font-size:20px;margin-bottom:10px">%s</h2>
      <ul class="llist" style="max-height:none">%s      </ul>
    </section>''' % (esc(ph), '\n' + rows))

    ranges = ''.join('%s: %s درس (من %s لـ %s)<br>' % (esc(ph), ar_num(len(items)), ar_num(items[0].get('_n', items[0]['id'])), ar_num(items[-1].get('_n', items[-1]['id'])))
                     for ph, items in phases)
    n = len(ls)
    body = '''<main class="wrap" id="courseMain" data-course="%s" data-total="%d">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses.html">الكورسات</a> / <span>كورس %s</span></div>

  <section class="hero hero-course" style="padding:34px 0 10px">
    <div>
      <span class="eyebrow">&#9670; كورس %s &#183; %s</span>
      <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:6px 0 2px"><span class="badge ready">كامل</span><span class="small">%s درس جاهز</span></div>
      <h1>كورس <em>%s</em> كامل بالعربي</h1>
      <p>%s</p>
      <div class="cprog">
        <div class="pbar" style="flex:1"><i id="courseBar" style="width:0%%"></i></div>
        <b id="coursePct" style="font-size:13px;color:var(--gold-l)">٠٪</b>
      </div>
      <p class="small" id="courseDone" style="margin-bottom:16px">0 من %s درس</p>
      <div class="herocta">
        <a class="btn gold" id="continueBtn" href="%s">ابدأ الدرس الأول</a>
        <a class="btn ghost" href="%s">الاختبار النهائي</a>
      </div>
    </div>
    <div class="panel">
      <div class="ring">
        <div class="circ"><span id="ringVal">٠٪</span></div>
        <div><b style="font-size:14.5px">كورس %s</b><br><span class="small">%s درس &#183; %s مراحل &#183; اختبار نهائي</span></div>
      </div>
      <div class="hr"></div>
      <p class="small" style="line-height:1.9">%s</p>
    </div>
  </section>

%s

  <section style="margin:10px 0 70px">
    <div class="panel" style="display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap">
      <div><b style="font-size:16px">الاختبار النهائي</b><br><span class="small">%s سؤال، لازم تجيب ٧٠٪ عشان تستلم شهادة إتمام الكورس.</span></div>
      <a class="btn gold" href="%s">ابدأ الاختبار</a>
    </div>
  </section>
</main>
''' % (c['id'], n, c['name'], latn(c['num']), esc(c['level']), latn(n), c['name'], c['lead'],
           latn(n), lesson_url(c, ls[0]['id']), exam_url(c), c['name'], latn(n), latn(len(phases)),
           ranges, chr(10).join(parts), ar_num(len(c['exam'])), exam_url(c))
    write(course_file(c), page(c['title'], c['desc'], body, '/courses.html'))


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
        return '        <div class="callout"><span>&#9670;</span><span><b>نصيحة.</b> %s</span></div>\n' % inline(b['tip'])
    if 'warn' in b:
        return '        <div class="callout" style="border-color:rgba(220,110,110,.35);background:rgba(220,110,110,.07);color:#E8B4B4"><span>&#9888;</span><span><b>خد بالك.</b> %s</span></div>\n' % inline(b['warn'])
    if 'list' in b:
        items = ''.join('          <li><span class="lbl">%s</span></li>\n' % inline(x) for x in b['list'])
        return '        <ul class="exlist" style="margin:10px 0 16px;display:flex;flex-direction:column;gap:8px">\n%s        </ul>\n' % items
    return ''


def lesson_sidebar(cur, c):
    rows = ''
    for l in c['lessons']:
        cls = ' class="cur"' if l['id'] == cur else ''
        st = '&#9654;' if l['id'] == cur else '&#9675;'
        rows += '          <li data-l="%d"%s><span class="st">%s</span> <a class="tx" href="%s">%s</a><span class="d">%s د</span></li>\n' % (
            l['id'], cls, st, lesson_url(c, l['id']), esc(l['title']), ar_num(l['min']))
    return rows


def _ex_for(course, lid):
    if course == 'html':
        return EXERCISES.get(lid)
    return EXERCISES_BY_COURSE.get(course, {}).get(lid)


def sql_exercise_block(l, c, ex):
    import json as _j
    if 'checks' in ex:
        return sql_schema_block(l, c, ex)
    expect = _j.dumps(ex.get('expect', []), ensure_ascii=False)
    return ('''
    <div class="sqlbox" data-lesson="%(lid)s" data-expect='%(expect)s'%(unordered)s>
      <b class="sqltask">%(task)s</b>
      <textarea class="sqlarea" spellcheck="false" dir="ltr">%(starter)s</textarea>
      <div class="sqlrow">
        <button class="btn gold" type="button" data-sql-run>شغّل الاستعلام</button>
        <span class="sqlmsg"></span>
      </div>
      <p class="small sqlhint">تلميح: %(hint)s</p>
      <p class="small sqlnote">التدريب بيشتغل على قاعدة بيانات تجريبية جوه صفحتك — استعلام قراءة بس (SELECT)، وأي تعديل مرفوض.</p>
    </div>''' % {'lid': l.get('_n', l['id']), 'expect': expect,
                  'unordered': ' data-unordered="1"' if ex.get('unordered') else '',
                  'task': H.escape(ex.get('task', ''), quote=False),
                  'starter': H.escape(ex.get('starter', ''), quote=False),
                  'hint': H.escape(ex.get('hint', ''), quote=False)})



def sql_schema_block(l, c, ex):
    import json as _j
    checks = _j.dumps(ex.get('checks', {}), ensure_ascii=False)
    return ('''
    <div class="sqlbox" data-lesson="%(lid)s" data-checks='%(checks)s'>
      <b class="sqltask">%(task)s</b>
      <textarea class="sqlarea" spellcheck="false" dir="ltr">%(starter)s</textarea>
      <div class="sqlrow">
        <button class="btn gold" type="button" data-schema-run>جرّب التصميم</button>
        <span class="sqlmsg"></span>
      </div>
      <p class="small sqlhint">تلميح: %(hint)s</p>
      <p class="small sqlnote">الفحص بيبني جداولك في قاعدة فاضية لوحدها، وبعدها بيجرب يدخل صفوف غلط ويتأكد إن قيودك بترفضها.</p>
    </div>''' % {'lid': l.get('_n', l['id']), 'checks': checks.replace("'", '&#39;'),
                  'task': H.escape(ex.get('task', ''), quote=False),
                  'starter': H.escape(ex.get('starter', ''), quote=False),
                  'hint': H.escape(ex.get('hint', ''), quote=False)})


def exercise_block(l, c):
    ex = _ex_for(c['id'], l['id'])
    if not ex:
        return ''
    if 'expect' in ex or 'checks' in ex:
        return sql_exercise_block(l, c, ex)
    import json as _j
    tests = _j.dumps(ex['tests'], ensure_ascii=False)
    return (
        '\n      <div class="exercise" id="lessonEx" data-course="' + c['id'] + '" data-lesson="' + str(l['id']) + '">\n'
        '        <b>تمرين الدرس: اكتب الكود بنفسك</b>\n'
        '        <p class="small">' + esc(ex['brief']) + '</p>\n'
        '        <div class="chsplit">\n'
        '          <div>\n'
        '            <div class="chlabel">الكود</div>\n'
        '            <textarea id="exCode" dir="ltr" spellcheck="false" rows="12">' + esc(ex['starter']) + '</textarea>\n'
        '            <div class="chactions">\n'
        '              <button class="btn gold" id="exRun" type="button">شغّل الكود</button>\n'
        '              <button class="btn ghost" id="exCheck" type="button">تحقق من الحل</button>\n'
        '              <button class="btn ghost" id="exHint" type="button">تلميح</button>\n'
        '              <button class="btn ghost" id="exReset" type="button">رجّع الكود</button>\n'
        '            </div>\n'
        '          </div>\n'
        '          <div>\n'
        '            <div class="chlabel">النتيجة</div>\n'
        '            <iframe id="exPrev" sandbox="allow-scripts" title="نتيجة الكود"></iframe>\n'
        '            <div id="exTests" class="chtests"></div>\n'
        '            <div id="exHintBox" class="exhint" hidden></div>\n'
        '          </div>\n'
        '        </div>\n'
        '      </div>\n'
        '      <script>window.BH_EX=' + tests + ';</script>\n'
    )


def sandbox_block(l, course='html'):
    """صندوق حر جوه الدرس: الطالب يكتب كود ويشوف النتيجة، والكود بيتحفظ على جهازه."""
    starter = ('<!DOCTYPE html>\n<html lang="ar" dir="rtl">\n<head>\n  <meta charset="utf-8">\n'
               '  <style>\n    body{font-family:sans-serif;padding:12px}\n  </style>\n</head>\n<body>\n\n</body>\n</html>')
    return (
        '\n      <div class="exercise" id="lessonSandbox" data-course="' + course + '" data-lesson="' + str(l['id']) + '">\n'
        '        <b>جرّب بنفسك</b>\n'
        '        <p class="small">صندوق حر: اكتب أي HTML أو CSS أو JavaScript وشوف النتيجة على طول. '
        'الكود بيتحفظ على جهازك وبيرجعلك لما تفتح الدرس تاني.</p>\n'
        '        <div class="chsplit">\n'
        '          <div>\n'
        '            <div class="chlabel">الكود</div>\n'
        '            <textarea id="sbCode" dir="ltr" spellcheck="false" rows="14">' + esc(starter) + '</textarea>\n'
        '            <div class="chactions">\n'
        '              <button class="btn gold" id="sbRun" type="button">شغّل</button>\n'
        '              <button class="btn ghost" id="sbReset" type="button">رجّع الفاضي</button>\n'
        '            </div>\n'
        '          </div>\n'
        '          <div>\n'
        '            <div class="chlabel">النتيجة</div>\n'
        '            <iframe id="sbPrev" sandbox="allow-scripts allow-modals" title="نتيجة تجربتك"></iframe>\n'
        '          </div>\n'
        '        </div>\n'
        '      </div>\n'
    )


import json as _json

VIDEOS = {}
try:
    VIDEOS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'videos.json'), encoding='utf-8'))
except Exception:
    VIDEOS = {}

def tryit_block(lang, code):
    return '''        <div class="tryit" data-lang="%s" data-code="%s">
          <button class="btn gold trybtn" type="button">&#9654; جرّب الكود</button>
          <span class="small">افتح محرر صغير وشغّل الكود هنا وشوف النتيجة على طول.</span>
        </div>
''' % (lang, H.escape(code, quote=True))


def _block_lang(b):
    f = (b.get('file') or '').lower()
    if f.endswith(('.html', '.htm')):
        return 'html'
    if f.endswith('.css'):
        return 'css'
    if f.endswith('.js'):
        return 'js'
    return ''


def split_sections(html):
    """يحوّل جسم الدرس لأقسام تفتح وتقفل (details) عند كل h3، وأول قسم مفتوح."""
    import re as _re
    parts = _re.split(r'(?=<h3[\s>])', html)
    out, idx = [], 0
    for chunk in parts:
        if not chunk.strip():
            continue
        m = _re.match(r'<h3[^>]*>(.*?)</h3>', chunk, _re.S)
        if not m:
            out.append(chunk)
            continue
        title = m.group(1)
        rest = chunk[m.end():]
        openattr = ' open' if idx == 0 else ''
        out.append('<details class="lsec"%s><summary><span class="lsecT">%s</span></summary>'
                   '<div class="lsecin">%s</div></details>' % (openattr, title, rest))
        idx += 1
    if not idx:
        return html
    tools = ('<div class="lsectools"><span class="small">%s قسم</span>'
             '<button class="btn ghost sm" id="lsecAll" type="button">افتح كل الأقسام</button></div>'
             % ar_num(idx))
    return tools + '\n' + '\n'.join(out)


def build_lesson(l, prev_l, next_l, c):
    blocks = ''
    _tried = False
    for _b in l['blocks']:
        blocks += render_block(_b)
        if not _tried and 'code' in _b and len(_b['code']) < 4000:
            _lang = _block_lang(_b)
            if _lang:
                blocks += tryit_block(_lang, _b['code'])
                _tried = True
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

    prev_link = ('<a class="btn ghost" href="%s">&#8594; الدرس السابق</a>' % lesson_url(c, prev_l['id'])) if prev_l else '<span></span>'
    if next_l:
        next_link = '<a class="btn gold" href="%s">الدرس الجاي &#8592;</a>' % lesson_url(c, next_l['id'])
    else:
        next_link = '<a class="btn gold" href="%s">الاختبار النهائي &#8592;</a>' % exam_url(c)

    vid = (VIDEOS.get(c['id']) or {}).get(str(l.get('_n', l['id']))) or ''
    dead = set(VIDEOS.get('unavailable') or [])
    if vid and vid in dead:
        video = '''      <div class="player" style="display:grid;place-items:center;text-align:center;padding:24px">
        <div>
          <b style="display:block;font-size:15px;margin-bottom:6px">فيديو الدرس مش متاح دلوقتي</b>
          <span class="small">حساب يوتيوب اللي كان عليه فيديوهات الدروس اتقفل. الشرح المكتوب تحت كامل، والكويز والتمارين وتقدمك زي ما هما.</span>
        </div>
      </div>'''
    elif vid:
        video = '''      <div class="player yt" data-video="%s" role="button" tabindex="0" aria-label="تشغيل فيديو الدرس">
        <img class="ytposter" src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="" loading="lazy" decoding="async">
        <span class="ytplay" aria-hidden="true">&#9654;</span>
        <span class="ytlabel">شغّل فيديو الدرس</span>
      </div>''' % (esc(vid), esc(vid))
    else:
        video = '''      <div class="player" style="display:grid;place-items:center;text-align:center;padding:24px">
        <div>
          <b style="display:block;font-size:15px;margin-bottom:6px">فيديو الدرس</b>
          <span class="small">هيتضاف هنا من يوتيوب أول ما ينزل على القناة. الشرح المكتوب تحت كامل.</span>
        </div>
      </div>'''

    n = len(c['lessons'])
    body = '''<main class="wrap" id="lessonMain" data-course="%s" data-lesson="%d" data-total="%d">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="%s">%s</a> / <span>الدرس %s</span></div>

  <div class="signupbar" id="signupBar">
    <div><b>تقدّمك بيتحفظ لما تعمل حساب مجاني</b><span>الدروس اللي خلصتها، درجات الكويزات، وشهادتك — كلها بتتحفظ في حسابك.</span></div>
    <div class="sbcta"><a class="btn gold" href="/register.html">اعمل حساب مجاني وابدأ</a><a class="btn ghost" href="/login.html">سجّل دخول</a></div>
  </div>

  <div class="lwrap">
    <div>
%s

      <h1 class="ltitle">الدرس %s: %s</h1>
      <div class="lsub">%s &#183; %s دقيقة</div>

      <div class="acts">
        <span class="act">&#128077; أعجبني</span>
        <span class="act">سهل</span>
        <span class="act">صعب</span>
        <a class="act" href="/library.html">&#128278; المكتبة</a>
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
        <span class="small">الدرس %s من %s</span>
        <span class="small" id="lessonProgressText">تقدمك: ٠ من %s</span>
      </div>

      %s
      <div class="askbox" id="askLesson" data-course="%s" data-lesson="الدرس %s: %s">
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
          <div><b style="font-size:14.5px">تقدمك في كورس %s</b><br><span class="small">%s درس &#183; اختبار نهائي</span></div>
        </div>
        <div class="hr"></div>
        <b style="font-size:13.5px">دروس الكورس</b>
        <ul class="llist">
%s        </ul>
        <div class="hr"></div>
        <a class="btn ghost wide" href="%s">كل دروس الكورس</a>
      </div>
    </aside>
  </div>
</main>
''' % (c['id'], l['id'], n, course_url(c), c['name'], ar_num(l.get('_n', l['id'])),
           video, ar_num(l.get('_n', l['id'])), esc(l['title']), esc(l['phase']), ar_num(l['min']),
           split_sections(blocks), quiz, prev_link, next_link,
           ar_num(l.get('_n', l['id'])), ar_num(n), ar_num(n),
           exercise_block(l, c) + sandbox_block(l, c['id']),
           c['id'], ar_num(l.get('_n', l['id'])), esc(l['title']),
           c['name'], ar_num(n), lesson_sidebar(l['id'], c), course_url(c))
    ld = '<script type="application/ld+json">' + json.dumps({
        '@context': 'https://schema.org', '@type': 'LearningResource',
        'name': 'الدرس %s: %s' % (l['id'], l['title']),
        'description': l['blocks'][0].get('p', l['title'])[:160],
        'inLanguage': 'ar',
        'isPartOf': {'@type': 'Course', 'name': 'كورس %s بالعربي' % c['name']},
        'provider': {'@type': 'Organization', 'name': 'بيشوي حسني فور بروجرامينج'},
        'timeRequired': 'PT%dM' % l['min'],
        'learningResourceType': 'lesson'
    }, ensure_ascii=False) + '</script>\n'
    if c['id'] == 'sql':
        from sql_data import SEED_SQL
        ld += ('<script>window.BH_SQL_SEED=%s;</script>\n<script defer src="/assets/sql_runner.js"></script>\n'
               % json.dumps(SEED_SQL, ensure_ascii=False))
    write(lesson_file(c, l['id']),
          page('الدرس %s: %s — كورس %s' % (ar_num(l.get('_n', l['id'])), l['title'], c['name']),
               l['blocks'][0].get('p', l['title'])[:150], body, course_url(c),
               extra_head=ld, canon=lesson_url(c, l['id']), og_type='article'))


EXAM_COUNT = 25


def build_exam(c):
    n = len(c['lessons'])
    body = '''<main class="wrap" id="examRoot" data-course="%s" data-lessons="%d" data-count="%d">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="%s">%s</a> / <span>الاختبار النهائي</span></div>
  <section style="padding:26px 0 0;max-width:820px">
    <span class="eyebrow">&#9670; الاختبار النهائي</span>
    <h1 style="font-size:32px;margin-bottom:10px">اختبار كورس <em>%s</em></h1>
    <p style="color:var(--muted);font-size:14.5px">%s سؤال بيتولّدوا من كويزات دروس الكورس مع كل محاولة، والترتيب والاختيارات بيتغيّروا. لازم تجيب ٧٠%% عشان تستلم شهادة إتمام باسمك.</p>
    <form id="examForm" data-course="%s" data-total="0" style="margin:22px 0 70px">
      <div id="examQuestions"><p class="small">بنجهّز الأسئلة…</p></div>
      <div id="examResult" class="formmsg" style="margin-top:20px"></div>
      <div class="lnav" style="margin-top:18px">
        <a class="btn ghost" href="%s">رجوع للكورس</a>
        <button class="btn gold" type="submit" id="examSubmit">صحّح الاختبار</button>
      </div>
    </form>
  </section>
</main>''' % (c['id'], n, EXAM_COUNT, course_url(c), c['name'], c['name'], ar_num(EXAM_COUNT), c['id'], course_url(c))
    write(exam_file(c), page('الاختبار النهائي — كورس %s' % c['name'],
                             'اختبار كورس %s النهائي: %s سؤال، والنجاح ٧٠٪ للحصول على شهادة إتمام.' % (c['name'], ar_num(EXAM_COUNT)),
                             body, course_url(c),
                             extra_head='<script src="/assets/quizbank.js"></script>\n'))



# ---------------------------------------------------------------- dashboard
def build_progress():
    body = """<main class="wrap" id="dashRoot">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>تقدّمي</span></div>
  <section style="padding:22px 0 4px;max-width:900px">
    <span class="eyebrow">&#9670; تقدّمي</span>
    <h1 style="font-size:32px;margin:10px 0 8px">كل حاجة عملتها، في مكان واحد</h1>
    <p style="color:var(--muted);font-size:14.5px">نسبة إنجازك في كل كورس، درجات الكويزات والامتحان، وكام شفت من كل فيديو.</p>
  </section>
  <section id="dashGate" style="display:none;padding:24px 0 60px">
    <div class="panel" style="max-width:560px">
      <b style="font-size:16px">سجّل دخولك الأول</b>
      <p class="small" style="margin:8px 0 14px">تقدّمك محفوظ على حسابك، فمحتاج تسجّل دخول عشان تشوفه.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap">
        <a class="btn gold" href="/login.html">تسجيل الدخول</a>
        <a class="btn ghost" href="/register.html">إنشاء حساب</a>
      </div>
    </div>
  </section>
  <section id="dashSum" class="dashsum"></section>
  <section id="dashList" class="dashlist" style="padding-bottom:70px"></section>
</main>"""
    write('progress.html', page('تقدّمي — بيشوي حسني فور بروجرامينج',
                                'لوحة تقدّمك: نسبة الإنجاز في كل كورس، درجات الكويزات والامتحان، ونسبة مشاهدة الفيديوهات.',
                                body, '/progress.html', '<script src="/assets/lesson-index.js"></script>', canon='/progress.html'))


# ---------------------------------------------------------------- mistakes
def build_mistakes():
    body = """<main class="wrap" id="mistakesPage">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>أخطائي</span></div>
  <section style="padding:22px 0 4px;max-width:900px">
    <span class="eyebrow">&#9670; أخطائي</span>
    <h1 style="font-size:32px;margin:10px 0 8px">السؤال اللي غلطت فيه، بيرجعلك</h1>
    <p style="color:var(--muted);font-size:14.5px">كل سؤال تغلط فيه في كويز درس أو في الامتحان النهائي بيتسجل هنا لوحده، مع إجابتك والإجابة الصح والسبب. راجعه بعد يوم، وبعدها بعد ٣ أيام، وبعدها بعد أسبوع — ولما تحس إنه ثبت اضغط «فهمتها».</p>
  </section>
  <section id="mistakesRoot" style="padding-bottom:70px"></section>
</main>"""
    write('mistakes.html', page('أخطائي — بيشوي حسني فور بروجرامينج',
                                'كل سؤال غلطت فيه في كويزات المنصة والامتحانات، مع الإجابة الصح والشرح وموعد المراجعة.',
                                body, '/mistakes.html',
                                '<script src="/assets/lesson-index.js"></script>', canon='/mistakes.html'))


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
      <p class="small" style="margin-top:10px">المكتبة بدأت بوسوم <span class="ltr">HTML</span> (١١٣ عنصر)، وهتضم <span class="ltr">CSS</span> و<span class="ltr">JavaScript</span> و<span class="ltr">Python</span> بنفس الشكل: كل عنصر بشرحه وكوده ولينك درسه.</p>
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

  <div class="grid grid3" style="margin:30px 0 20px">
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

    _chtotal = len(__import__('challenges_data').CHALLENGES)
    acc_body = '''<main class="wrap" id="accountRoot">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>حسابي</span></div>
  <h1 style="font-size:32px;margin:18px 0 4px">حسابي</h1>
  <p class="small" style="margin-bottom:10px"><span id="accName"></span> · <span id="accEmail"></span> · <span id="accMode"></span></p>

  <div class="accgrid">
    <div class="accbox">
      <h2>تقدمي</h2>
      <div class="cprog"><div class="pbar" style="flex:1"><i id="accBar" style="width:0%"></i></div><b id="accPct" style="font-size:13px;color:var(--gold-l)">٠٪</b></div>
      <p class="small" id="accCount" style="margin-bottom:6px">جاري التحميل…</p>
      <p class="small" id="accSync" style="margin-bottom:16px;color:var(--muted)">تقدمك وشهاداتك محفوظين على الجهاز ده.</p>
      <div class="accrow"><span>كورس HTML</span><a class="btn ghost" href="/courses/html.html">كمّل</a></div>
      <div class="accrow"><span>الاختبار النهائي</span><a class="btn ghost" href="/exam.html">ابدأ</a></div>
      <div class="accrow"><span id="accCh" data-total="{{CHTOTAL}}">التحديات المحلولة: ٠</span><a class="btn ghost" href="/challenges.html">حلّ تحديات</a></div>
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
    acc_body = acc_body.replace('{{CHTOTAL}}', str(_chtotal))
    write('account.html', page('حسابي — بيشوي حسني فور بروجرامينج', 'تقدمك في الكورسات وشهاداتك.', acc_body, ''))

    cert_body = '''<main class="certwrap" id="certRoot">
  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses.html">الكورسات</a> / <span>الشهادة</span></div>

  <div id="certGate" style="display:none" class="authcard" style="margin-top:20px">
    <h2 style="font-size:20px">الشهادة محتاجة اسمك</h2>
    <p class="small" style="margin:8px 0 14px">سجّل دخولك عشان الشهادة تطلع باسمك، أو اكتب اسمك تحت.</p>
    <a class="btn gold" href="/login.html">تسجيل الدخول</a>
  </div>

  <div id="certBody" style="display:none">
    <div class="certsheet">
      <div class="cbar"></div>
      <div class="ctop">
        <div class="cbrand"><b>BESHOY HOSNY FOR PROGRAMMING</b><span>منصة بيشوي حسني فور بروجرامينج</span></div>
        <div class="cqrcard">
          <img id="certQr" alt="QR للتحقق">
          <div><b>تحقّق فوري</b><span>امسح الكود أو افتح صفحة التحقق برقم الشهادة</span></div>
        </div>
      </div>

      <div class="cmain">
        <div class="clabel">Certificate of Completion</div>
        <div class="clabel2">شهادة إتمام محتوى تعليمي</div>
        <h1 id="certName">—</h1>
        <div id="certNameEn" class="cnameen"></div>
        <div class="crule"></div>
        <div class="cline">أتمّ بنجاح دراسة <b id="certCourseInline">الكورس</b> واجتاز الاختبار النهائي</div>
        <div class="ccourse" id="certCourse">—</div>
        <div class="chours" id="certHours">—</div>
        <div class="cchip">شهادة إتمام محتوى تعليمي — ليست شهادة أكاديمية</div>
      </div>

      <div class="cverify" id="certVerifyLine">—</div>

      <div class="cmetarow">
        <div><small>تاريخ الإصدار</small><b id="certDate" dir="rtl" style="unicode-bidi:isolate">—</b></div>
        <div><small>رقم الشهادة</small><b id="certNo" dir="ltr">—</b></div>
        <div><small>الكورس</small><b id="certMetaCourse">—</b></div>
      </div>

      <div class="crow">
        <div class="cseal">BH<span>2026</span></div>
        <div class="csign">
          <div class="cscript">Beshoy Hosny</div>
          <div class="csignline"></div>
          <small>المؤسس — منصة بيشوي حسني فور بروجرامينج</small>
        </div>
      </div>
    </div>

    <div class="lnav" style="margin-top:22px;justify-content:center;gap:10px;flex-wrap:wrap">
      <a class="btn ghost" href="/courses.html">رجوع للكورسات</a>
      <button class="btn gold" type="button" onclick="window.print()">اطبع أو احفظ PDF</button>
      <a class="btn ghost" id="shareWa" href="#" target="_blank" rel="noopener">شارك على واتساب</a>
      <a class="btn ghost" id="shareLi" href="#" target="_blank" rel="noopener">أضف على لينكدإن</a>
    </div>
  </div>
</main>
'''
    _cl = write_course_lessons()
    cert_head = ('<script src="/assets/qrcode.js"></script>\n'
                 '<script>window.BH_COURSE_LESSONS=' + json.dumps(_cl) + ';'
                 + 'window.BH_COURSE_NAMES=' + json.dumps({c['id']: 'كورس ' + c['name'] + ' كامل بالعربي' for c in COURSE_DEFS}, ensure_ascii=False) + ';</script>\n')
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
    bank = {}
    for c in LIVE_COURSES:
        bank[c['id']] = [{'id': l['id'], 'phase': l['phase'], 'title': l['title'], 'quiz': l['quiz']}
                         for l in c['lessons'] if l['quiz']]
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
            %s
          </select>
        </label>
        <label class="field" style="margin:0;min-width:200px;flex:1">
          <span>المستوى</span>
          <select id="qzPhase" style="width:100%;padding:12px 14px;border-radius:11px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.03);color:var(--txt);font-family:inherit">
            <option value="all">كل المستويات</option>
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
    langs = ''.join('<option value="%s">%s</option>' % (c['id'], c['name']) for c in LIVE_COURSES)
    body = body.replace('%s\n          </select>', langs + '\n          </select>', 1)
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
    urls += ['/courses.html']
    for c in LIVE_COURSES:
        urls += [lesson_url(c, l['id']) for l in c['lessons']]
        urls += [exam_url(c)]
    items = ''.join('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>\n'
                    % (base, u, '1.0' if u == '/' else ('0.9' if '/learn/' in u else '0.7')) for u in urls)
    # تحويلات من لينكات HTML القديمة /learn/NN.html للجديدة /learn/html/MM.html
    redirects = []
    for _l in HTML_LESSONS:
        redirects.append({
            'source': '/learn/%02d.html' % _l['id'],
            'destination': '/learn/html/%02d.html' % _l['_n'],
            'permanent': True,
        })
    write('vercel.json', json.dumps({'redirects': redirects}, ensure_ascii=False, indent=1))

    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + '</urlset>\n')
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: ' + base + '/sitemap.xml\n')


def build_assets():
    base = open('/workspace/mockups/style.css', encoding='utf-8').read()
    extra = open(os.path.join(SRC, 'extra.css'), encoding='utf-8').read()
    write('assets/style.css', base + '\n' + extra)

    for f in ['app.js', 'auth.js', 'sql_runner.js']:
        shutil.copy(os.path.join(SRC, f), os.path.join(OUT, 'assets', f))
    vendor = os.path.join(SRC, 'vendor')
    if os.path.isdir(vendor):
        for f in os.listdir(vendor):
            srcf = os.path.join(vendor, f)
            if os.path.isdir(srcf):
                # مجلدات فرعية زي محرك SQL (sql.js) بتتنسخ زي ما هي
                shutil.copytree(srcf, os.path.join(OUT, 'assets', f), dirs_exist_ok=True)
            else:
                shutil.copy(srcf, os.path.join(OUT, 'assets', f))

    # أصول ثابتة (خطوط + أيقونات) بتتنسخ من static/ في الريبو
    static = os.path.join(os.path.dirname(SRC), 'static')
    if os.path.isdir(static):
        for sub in os.listdir(static):
            src_dir = os.path.join(static, sub)
            if not os.path.isdir(src_dir):
                continue
            dst_dir = os.path.join(OUT, 'assets', sub) if sub == 'fonts' else os.path.join(OUT, sub)
            os.makedirs(dst_dir, exist_ok=True)
            for f in os.listdir(src_dir):
                shutil.copy(os.path.join(src_dir, f), os.path.join(dst_dir, f))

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
const CACHE = 'bh-__BUILD_ID__';
const CORE = ['/', '/courses/html.html', '/library.html', '/works.html', '/about.html',
  '/skills.html', '/daily.html', '/mistakes.html', '/offline.html', '/challenges.html',
  '/assets/style.css', '/assets/app.js', '/assets/auth.js', '/assets/config.js',
  '/assets/course-lessons.js', '/assets/lesson-index.js',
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
    fetch(req).then((res) => {
      if (res && res.status === 200) {
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(req, copy));
      }
      return res;
    }).catch(() => caches.match(req)
      .then((hit) => hit || caches.match(req, { ignoreSearch: true }))
      .then((hit) => hit || caches.match('/')))
  );
});
''')

# ---------------------------------------------------------------- main
import extras_pages as _x


def main():
    os.makedirs(OUT, exist_ok=True)
    # دروس الكورسات اللي لسه مش منشورة متفضلش في المخرجات (صفحات قديمة أو ناقصة)
    for _c in COURSE_DEFS:
        if _c not in LIVE_COURSES:
            shutil.rmtree(os.path.join(OUT, 'learn', _c['id']), ignore_errors=True)
            _ex = os.path.join(OUT, 'exam', _c['id'] + '.html')
            if os.path.exists(_ex):
                os.remove(_ex)
    build_assets()
    build_index()
    build_catalog()
    build_sections()
    for c in COURSE_DEFS:
        if c not in LIVE_COURSES:
            build_soon_course(c)
    for c in LIVE_COURSES:
        build_course(c)
        ls = c['lessons']
        for i, l in enumerate(ls):
            prev_l = ls[i - 1] if i > 0 else None
            next_l = ls[i + 1] if i + 1 < len(ls) else None
            build_lesson(l, prev_l, next_l, c)
        if c['exam']:
            build_exam(c)
    build_library()
    build_works()
    build_quiz()
    build_roadmap()
    build_projects()
    build_mistakes()
    build_challenges()
    _x.build_skills()
    _x.build_daily()
    _x.build_offline()
    build_course_pages()
    build_paths()
    build_newsletter()
    build_askcode()
    build_progress()
    write_lesson_index()
    build_seo()
    build_about()
    build_auth()
    # بصمة البناء: تغيّر أي ملف من الأساسيات = نسخة كاش جديدة
    import hashlib
    _h = hashlib.sha1()
    for _f in ('assets/app.js', 'assets/style.css', 'assets/auth.js', 'assets/config.js',
               'assets/course-lessons.js', 'assets/quizbank.js', 'index.html'):
        _p = os.path.join(OUT, _f)
        if os.path.exists(_p):
            _h.update(io.open(_p, 'rb').read())
    _bid = _h.hexdigest()[:10]
    _swp = os.path.join(OUT, 'sw.js')
    _sw = io.open(_swp, encoding='utf-8').read().replace('__BUILD_ID__', _bid)
    io.open(_swp, 'w', encoding='utf-8').write(_sw)
    print('build id:', _bid)
    print('courses:', [(c['id'], len(c['lessons'])) for c in LIVE_COURSES])
    print('library items:', len(LIB))
    stamp_assets(OUT)
    print('built into', OUT)

def stamp_assets(root):
    """Append a content hash to local asset URLs so browsers pick up new builds."""
    import hashlib, os, re
    names = ('app.js', 'style.css', 'auth.js', 'config.js', 'course-lessons.js',
             'lesson-index.js', 'sql_runner.js', 'qrcode.js', 'quizbank.js')
    assets = {}
    adir = os.path.join(root, 'assets')
    for name in names:
        ap = os.path.join(adir, name)
        if os.path.exists(ap):
            with open(ap, 'rb') as fh:
                assets[name] = hashlib.sha1(fh.read()).hexdigest()[:8]
    for dirpath, _dirs, files in os.walk(root):
        for fn in files:
            if not fn.endswith('.html'):
                continue
            fp = os.path.join(dirpath, fn)
            with open(fp, encoding='utf-8') as fh:
                src = fh.read()
            out = src
            for name, h in assets.items():
                out = re.sub(r'/assets/' + re.escape(name) + r'(?!\?)(["\'])',
                             '/assets/' + name + '?v=' + h + r'\1', out)
            if out != src:
                with open(fp, 'w', encoding='utf-8') as fh:
                    fh.write(out)


if __name__ == '__main__':
    main()
