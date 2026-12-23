# -*- coding: utf-8 -*-
"""مكتبة المشاريع الصغيرة."""


def build_projects():
    import build as B
    from projects_data import PROJECTS

    cards = ''
    for i, p in enumerate(PROJECTS):
        cards += (
            '      <a class="wcard" href="/projects/' + p['slug'] + '.html">\n'
            '        <div class="top"><h3>' + B.esc(p['title']) + '</h3><span class="cat">' + B.esc(p['level']) + '</span></div>\n'
            '        <p>' + B.esc(p['goal'].replace('حسابا\ufffd\ufffdك', 'حساباتك')) + '</p>\n'
            '        <div class="tags"><span>HTML</span><span>' + B.ar_num(p['min']) + ' دقيقة</span><span>' + B.ar_num(len(p['steps'])) + ' خطوات</span></div>\n'
            '        <div class="go"><span>افتح المشروع ←</span><span class="u">' + p['slug'] + '</span></div>\n'
            '      </a>\n')

    body = (
        '<main class="wrap">\n'
        '  <section class="works-hero">\n'
        '    <div>\n'
        '      <span class="eyebrow">&#9670; مكتبة المشاريع</span>\n'
        '      <h1>مشاريع صغيرة تخلصها في نص ساعة</h1>\n'
        '      <p>كل مشروع فيه هدف واضح، خطوات مرقمة، الكود كامل جاهز للنسخ، وشكل النتيجة. تقدر تحفظ أي مشروع في حسابك وترجع له بعدين.</p>\n'
        '    </div>\n'
        '    <div class="wstats">\n'
        '      <div><b>' + B.ar_num(len(PROJECTS)) + '</b><span>مشروع جاهز</span></div>\n'
        '      <div><b>HTML</b><span>المستوى الحالي</span></div>\n'
        '      <div><b>&#10003;</b><span>كود كامل لكل مشروع</span></div>\n'
        '    </div>\n'
        '  </section>\n\n'
        '  <div class="wgrid" id="prjGrid">\n' + cards + '  </div>\n'
        '  <div style="height:50px"></div>\n'
        '</main>\n')

    B.write('projects.html', B.page('مكتبة المشاريع — بيشوي حسني فور بروجرامينج',
                                    'مشاريع HTML صغيرة جاهزة: خطوات وكود كامل ونتيجة، وتقدر تحفظها في حسابك.',
                                    body, '/library.html', canon='/projects.html'))

    for p in PROJECTS:
        steps = ''.join('        <li><span class="lbl">' + B.inline(s) + '</span></li>\n' for s in p['steps'])
        goal = p['goal'].replace('حسابا\ufffd\ufffdك', 'حساباتك')
        body = (
            '<main class="wrap" id="prjMain" data-slug="' + p['slug'] + '">\n'
            '  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/projects.html">المشاريع</a> / <span>' + B.esc(p['title']) + '</span></div>\n'
            '  <section style="padding:24px 0 0;max-width:900px">\n'
            '    <span class="eyebrow">&#9670; مشروع · ' + B.esc(p['level']) + ' · ' + B.ar_num(p['min']) + ' دقيقة</span>\n'
            '    <h1 style="font-size:30px;margin-bottom:10px">' + B.esc(p['title']) + '</h1>\n'
            '    <p style="color:var(--muted);font-size:15px">' + B.inline(goal) + '</p>\n\n'
            '    <h3 style="font-size:19px;margin:24px 0 10px">الخطوات</h3>\n'
            '    <ul class="exlist" style="display:flex;flex-direction:column;gap:8px">\n' + steps + '    </ul>\n\n'
            '    <h3 style="font-size:19px;margin:24px 0 10px">الكود كامل</h3>\n'
            '    <div class="codewrap">\n'
            '      <div class="cb"><span>' + p['slug'] + '.html</span><span class="copy" data-copy>نسخ الكود</span></div>\n'
            '      <pre class="code"><code>' + B.H.escape(p['code'], quote=False) + '</code></pre>\n'
            '    </div>\n\n'
            '    <div class="callout" style="margin-top:16px"><span>&#9670;</span><span><b>النتيجة:</b> ' + B.inline(p['result']) + '</span></div>\n\n'
            '    <div class="lnav" style="margin:22px 0 60px">\n'
            '      <a class="btn ghost" href="/projects.html">كل المشاريع</a>\n'
            '      <button class="btn gold" id="prjSave" type="button">احفظ المشروع</button>\n'
            '    </div>\n'
            '  </section>\n'
            '</main>\n')
        B.write('projects/' + p['slug'] + '.html',
                B.page(p['title'] + ' — مشروع HTML', goal[:150], body, '/library.html',
                       canon='/projects/' + p['slug'] + '.html'))
