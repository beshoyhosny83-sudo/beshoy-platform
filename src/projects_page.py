# -*- coding: utf-8 -*-
"""مكتبة المشاريع الصغيرة."""

from html import escape as B_esc



CRITERIA_BY_SLUG = {
    'profile-card': [
        'الصورة ظاهرة وباين فيها وشك، ومكتوب لها alt بيقول مين في الصورة',
        'الاسم والوصف القصير مكتوبين بصيغة حقيقية، ومفيش نص مؤقت زي «نص هنا»',
        'اللينكات شغالة وبتفتح في تاب جديد (target="_blank")',
    ],
    'grades-table': [
        'الصف الأول كله <th> جوّه <thead>، ومفيش خلية عنوان متكررة في النص',
        'كل مادة ليها صف، وعدد الخلايا في كل صف نفس عدد الأعمدة',
        'صف الإجمالي جوّه <tfoot>، والجدول فيه <caption> بيقول هو عن إيه',
    ],
    'contact-form': [
        'كل حقل ليه <label for> مطابق للـ id بتاعه، مش بلاص هولدر بس',
        'حقل الإيميل نوعه type="email" ومكتوب فيه required',
        'الزرار type="submit" جوّه <form>، والـ form ليه طريقة إرسال واضحة',
    ],
    'faq': [
        'كل سؤال جوّه <summary> والجواب جوّه <details>، من غير أي JavaScript',
        'الأسئلة مكتوبة بصيغة سؤال، وكل جواب بيرد على سؤاله فعلاً',
        'بتفتح وتقفل بالكيبورد: Tab للوصول و Enter للفتح',
    ],
    'gallery': [
        'كل صورة ليها alt بيوصفها، والصور كلها بنفس المقاس أو aspect-ratio ثابت',
        'الشبكة بتترتب صح على الموبايل (عمود أو اتنين بالكتير)',
        'الصورة الكبيرة بتفتح لما تدوس على الصورة الصغيرة، وتقدر تقفلها',
    ],
    'landing': [
        'عنوان واحد واضح (h1) بيقول فايدة المنتج في سطر',
        'قسم المميزات فيه ٣ مميزات على الأقل، كل واحدة بعنوان وسطر شرح',
        'زرار الشراء واحد وواضح، ولونه مختلف عن باقي الصفحة',
    ],
}

CRITERIA_GENERAL = [
    'الكود متقفل صح ومفيش خطأ في الكونسول',
    'جرّبته على الموبايل وعلى الشاشة الكبيرة',
]

CRITERIA = CRITERIA_GENERAL


def criteria_for(slug):
    return list(CRITERIA_BY_SLUG.get(slug, [])) + list(CRITERIA_GENERAL)



def _crit_html(slug):
    out = ''
    items = criteria_for(slug)
    n_spec = len(CRITERIA_BY_SLUG.get(slug, []))
    for i, c in enumerate(items):
        gen = ' class="gen"' if i >= n_spec else ''
        out += ('      <li' + gen + '><label><input type="checkbox" value="' + str(i) + '"> <span>' +
                B_esc(c) + '</span></label></li>\n')
    return out, len(items)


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
        crit_html, n_crit = _crit_html(p['slug'])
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
            '    <div class="callout" style="margin-top:16px"><span>&#9670;</span><span><b>النتيجة:</b> ' + B.inline(p['result']) + '</span></div>\n\n'            '    <h3 style="font-size:19px;margin:24px 0 10px">معايير التقييم — راجع نفسك قبل ما تعتبره خلص</h3>\n'
            '    <p style="color:var(--muted);font-size:14px;margin-bottom:10px">دول معايير المشروع ده بالذات، وآخر اتنين جودة عامة. علّم على اللي خلصته، والتقييم بيتحفظ على جهازك.</p>\n'
            '    <ul class="prjcrit" id="prjCriteria" data-slug="' + p['slug'] + '">\n'
            + crit_html + '    </ul>\n'
            '    <div class="prjscore" id="prjScore" data-total="' + str(n_crit) + '">المعايير المكتملة: ٠ من ' + B.ar_num(n_crit) + '</div>\n\n'
            '    <div class="lnav" style="margin:22px 0 60px">\n'
            '      <a class="btn ghost" href="/projects.html">كل المشاريع</a>\n'
            '      <button class="btn gold" id="prjSave" type="button">احفظ المشروع</button>\n'
            '    </div>\n'
            '  </section>\n'
            '</main>\n')
        B.write('projects/' + p['slug'] + '.html',
                B.page(p['title'] + ' — مشروع HTML', goal[:150], body, '/library.html',
                       canon='/projects/' + p['slug'] + '.html'))
