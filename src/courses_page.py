# -*- coding: utf-8 -*-
"""صفحة تعريفية لكل كورس (SEO) — تتولد لكل كورس لسه بيتجهّز."""


def _isolate(s):
    """يعزل الكلمات اللاتينية بعلامات ` ` عشان اتجاه النص يفضل صح."""
    import re
    parts = s.split('`')
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            out.append('`' + p + '`')
        else:
            out.append(re.sub(r'([A-Za-z][A-Za-z0-9+#.\-]*)', r'`\1`', p))
    return ''.join(out)


def build_course_pages():
    import json
    import build as B
    from courses_data import COURSES

    base = 'https://beshoy-platform-beshoyhosny83-4121.vercel.app'

    for c in COURSES:
        if c['id'] in B.LIVE_COURSE_IDS:
            continue  # الكورس بقى ليه صفحة كورس حقيقية فيها الدروس
        learn = ''.join('        <li>' + B.inline(_isolate(x)) + '</li>\n' for x in c['learn'])

        units = ''
        for title, topics in c['units']:
            lis = ''.join('<li>' + B.inline(_isolate(t)) + '</li>' for t in topics)
            units += ('      <div class="crunit"><h3>' + B.esc(title) + '</h3><ul>' + lis + '</ul></div>\n')

        faq_dl = ''
        faq_ld = []
        for q, a in c['faq']:
            faq_dl += '        <dt>' + B.esc(q) + '</dt><dd>' + B.esc(a) + '</dd>\n'
            faq_ld.append({'@type': 'Question', 'name': q,
                           'acceptedAnswer': {'@type': 'Answer', 'text': a}})

        body = (
            '<main class="wrap">\n'
            '  <div class="crumb"><a href="/">الرئيسية</a> / <a href="/courses/html.html">الكورسات</a> / <span>' + B.esc(c['name']) + '</span></div>\n'
            '  <section style="padding:26px 0 0;max-width:820px">\n'
            '    <span class="eyebrow">&#9670; كورس ' + B.esc(c['name']) + ' &#183; ' + B.esc(c['level']) + '</span>\n'
            '    <h1 style="font-size:34px;margin:12px 0 10px">كورس <span class="ltr">' + B.esc(c['name']) + '</span> بالعربي، من الصفر</h1>\n'
            '    <p class="crprose" style="color:var(--muted);font-size:15.5px;line-height:2">' + B.inline(_isolate(c['lead'])) + '</p>\n'
            '    <div class="herocta" style="margin-top:18px">\n'
            '      <a class="btn gold" href="/courses/html.html">ابدأ من كورس HTML</a>\n'
            '      <a class="btn ghost" href="/library.html">شوف مكتبة الأكواد</a>\n'
            '    </div>\n'
            '    <div class="crnote">الكورس ده لسه بيتجهّز وبيتفتح بعد ما تخلص <span class="ltr">HTML</span>. الدروس بتتنزل درس ورا درس، وكل درس فيه شرح مكتوب وكود جاهز وكويز.</div>\n'
            '  </section>\n'
            '\n'
            '  <section class="crprose" style="max-width:820px;margin-top:34px">\n'
            '    <h2 style="font-size:23px;margin-bottom:6px">اللي هتتعلمه في كورس <span class="ltr">' + B.esc(c['name']) + '</span></h2>\n'
            '    <ul class="crlist">\n' + learn + '    </ul>\n'
            '  </section>\n'
            '\n'
            '  <section class="crprose" style="max-width:820px;margin-top:34px">\n'
            '    <h2 style="font-size:23px;margin-bottom:4px">خطة الكورس</h2>\n'
            '    <p class="small">' + B.ar_num(c['lessons']) + ' درس مقسّمين على ' + B.ar_num(len(c['units'])) + ' وحدات، والترتيب من الأسهل للأصعب.</p>\n'
            '    <div class="crgrid">\n' + units + '    </div>\n'
            '  </section>\n'
            '\n'
            '  <section class="crprose" style="max-width:820px;margin-top:34px">\n'
            '    <h2 style="font-size:23px;margin-bottom:10px">أسئلة شائعة</h2>\n'
            '    <dl class="crfaq">\n' + faq_dl + '    </dl>\n'
            '  </section>\n'
            '\n'
            '  <section style="max-width:820px;margin:34px 0 70px">\n'
            '    <div class="crnote" style="margin-top:0">لو مستني الكورس، ابدأ من دلوقتي بـ <a href="/courses/html.html" style="color:inherit;text-decoration:underline">كورس HTML</a> — هو الأساس اللي كل حاجة بعده بتبنى عليه.</div>\n'
            '  </section>\n'
            '</main>\n'
        )

        ld = [
            {'@context': 'https://schema.org', '@type': 'Course',
             'name': 'كورس ' + c['name'] + ' بالعربي',
             'description': c['desc'],
             'inLanguage': 'ar',
             'provider': {'@type': 'Organization', 'name': 'بيشوي حسني فور بروجرامينج',
                          'sameAs': base},
             'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'online',
                                   'courseWorkload': 'PT%dH' % max(1, c['lessons'] // 2)},
             'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EGP',
                        'availability': 'https://schema.org/PreOrder'},
             'url': base + '/courses/' + c['id'] + '.html'},
            {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': 'ar',
             'mainEntity': faq_ld},
        ]
        extra = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>\n' for x in ld)

        B.write('courses/%s.html' % c['id'],
                B.page(c['title'], c['desc'], body, '/courses/html.html',
                       extra_head=extra, canon='/courses/%s.html' % c['id']))

    return ['/courses/%s.html' % c['id'] for c in COURSES]
