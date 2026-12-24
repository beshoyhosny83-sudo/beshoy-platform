# -*- coding: utf-8 -*-
"""صفحة المكتبة — مرجع كامل لكل وسوم HTML."""


def build_library():
    import build as B

    LIB = B.LIB
    cats = []
    for it in LIB:
        if it[1] not in cats:
            cats.append(it[1])

    chips = '<span class="chip on" data-cat="all">الكل</span>'
    for c in cats:
        chips += '<span class="chip" data-cat="%s">%s</span>' % (B.esc(c), B.esc(c))

    cards = ''
    for cat in cats:
        items = [x for x in LIB if x[1] == cat]
        cards += '      <h3 class="libcat" data-cat="%s">%s <span class="small">(%s)</span></h3>\n' % (
            B.esc(cat), B.esc(cat), B.ar_num(len(items)))
        for tag, c2, what, when, code, lesson in items:
            s_ = (tag + ' ' + what + ' ' + when + ' ' + code + ' ' + c2).lower()
            cards += (
                '      <article class="codecard" data-cat="' + B.esc(cat) + '" data-s="' + B.H.escape(s_, quote=True) + '">\n'
                '        <div class="cchead">\n'
                '          <h3 dir="ltr" style="font-family:Mono,monospace">&lt;' + B.esc(tag) + '&gt;</h3>\n'
                '          <span class="lesson">&#9670; الدرس ' + B.ar_num(lesson) + '</span>\n'
                '          <button class="copybtn" type="button" data-copy><span class="ci">&#10697;</span><span class="cl">نسخ</span></button>\n'
                '        </div>\n'
                '        <pre class="code" dir="ltr"><code>' + B.H.escape(code, quote=False) + '</code></pre>\n'
                '        <div class="expl">\n'
                '          <div><span class="k">بيعمل إيه</span><p>' + B.inline(what) + '</p></div>\n'
                '          <div><span class="k">امتى تستخدمه</span><p>' + B.inline(when) + '</p></div>\n'
                '        </div>\n'
                '        <div style="padding:0 18px 16px"><a class="small" href="/learn/html/' + ('%02d' % lesson) +
                '.html" style="color:var(--gold-l);font-weight:800">&#9670; افتح الدرس ' + B.ar_num(lesson) + '</a></div>\n'
                '      </article>\n')

    others = ''
    for name, glyph, tag in [('CSS', '{ }', 'الخصائص والوحدات والدوال'), ('JavaScript', 'JS', 'الأوامر والدوال والأحداث'),
                             ('React', '&#9883;', 'المكوّنات والخطافات'), ('Python', 'Py', 'الأوامر والمكتبات'),
                             ('C', 'C', 'المكتبة القياسية'), ('C++', 'C++', 'الستندرد تيمبلت'), ('C#', 'C#', 'المكتبة القياسية')]:
        others += ('      <div class="langcard" style="opacity:.55;cursor:default">'
                   '<span class="lg" dir="ltr">' + glyph + '</span><span class="nm" dir="ltr">' + name + '</span>'
                   '<span class="tag">' + tag + '</span><span class="ct">قريبًا مع كورسها</span></div>\n')

    body = (
        '<main class="wrap" id="libraryRoot">\n'
        '  <section class="works-hero">\n'
        '    <div>\n'
        '      <span class="eyebrow">&#9670; المكتبة</span>\n'
        '      <h1>مرجع كامل لكل أكواد المنصة</h1>\n'
        '      <p>اختار اللغة، وهتلاقي كل عناصرها قدامك: بيعمل إيه، امتى تستخدمه، وكود جاهز تنسخه، ولينك الدرس اللي شرحه.</p>\n'
        '      <p class="small" style="margin-top:10px">المكتبة بدأت بوسوم <span class="ltr">HTML</span> (١١٣ عنصر)، وهتضم <span class="ltr">CSS</span> و<span class="ltr">JavaScript</span> و<span class="ltr">Python</span> بنفس الشكل: كل عنصر بشرحه وكوده ولينك درسه.</p>\n'
        '    </div>\n'
        '    <div class="wstats">\n'
        '      <div><b>' + B.ar_num(len(LIB)) + '</b><span>عنصر HTML</span></div>\n'
        '      <div><b>' + B.ar_num(len(cats)) + '</b><span>أقسام</span></div>\n'
        '      <div><b>٨</b><span>لغات في الخطة</span></div>\n'
        '    </div>\n'
        '  </section>\n\n'
        '  <div class="libpick" id="pick">\n'
        '    <div class="pickhead"><h2>اختار اللغة الأول</h2><span>بعد ما تختار، كل عناصر اللغة تظهر تحت.</span></div>\n'
        '    <div class="langgrid">\n'
        '      <button class="langcard" type="button" data-lang="html">\n'
        '        <span class="lg" dir="ltr">&lt;/&gt;</span>\n'
        '        <span class="nm">HTML</span>\n'
        '        <span class="tag">هيكل الصفحة</span>\n'
        '        <span class="ct">' + B.ar_num(len(LIB)) + ' عنصر</span>\n'
        '      </button>\n'
        + others +
        '    </div>\n'
        '    <div class="emptybox">\n'
        '      <span class="eb">&#9671;</span>\n'
        '      <b>لسه مختارتش لغة</b>\n'
        '      <p>دوس على HTML فوق، وهتلاقي كل وسومها بشرحها في نفس الصفحة.</p>\n'
        '    </div>\n'
        '  </div>\n\n'
        '  <section class="libsec" id="sec-html">\n'
        '    <div class="libhead">\n'
        '      <h2>HTML</h2>\n'
        '      <span class="libtag">مرجع كامل</span>\n'
        '      <span class="libcount" id="libCount">' + B.ar_num(len(LIB)) + ' عنصر</span>\n'
        '      <button class="backbtn" type="button" id="libBack">&#8617; غيّر اللغة</button>\n'
        '    </div>\n'
        '    <p class="libnote">كل وسوم HTML: بيعمل إيه، امتى تستخدمه، وكود جاهز للنسخ.</p>\n'
        '    <div class="toolbar">\n'
        '      <div class="search"><span style="color:#8A8A99">&#9906;</span>'
        '<input id="lq" type="search" placeholder="دوّر باسم الوسم أو بأي كلمة في الشرح"></div>\n'
        '    </div>\n'
        '    <div class="filters" id="libCats">' + chips + '</div>\n'
        '    <div class="codelist">\n'
        + cards +
        '    </div>\n'
        '    <p class="small" id="lempty" style="display:none;text-align:center;padding:36px 0">'
        'مفيش عنصر بالكلمة دي. جرّب كلمة تانية.</p>\n'
        '  </section>\n'
        '</main>\n')

    B.write('library.html', B.page('المكتبة — مرجع أكواد HTML',
                                   'مرجع كامل لكل وسوم HTML: شرح، أمثلة كود جاهزة للنسخ، ولينك الدرس.',
                                   body, '/library.html'))
