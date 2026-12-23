# -*- coding: utf-8 -*-
"""صفحة التحديات — قايمة تحديات + محرر + فحص تلقائي."""
import json


def build_challenges():
    import build as B
    from challenges_data import CHALLENGES, UPCOMING

    total_points = sum(c['points'] for c in CHALLENGES)

    cards = ''
    for i, c in enumerate(CHALLENGES):
        lvl = {'سهل': 'beg', 'متوسط': 'mid', 'صعب': 'adv'}[c['level']]
        cards += (
            '      <button class="chcard" data-id="' + c['id'] + '" type="button">\n'
            '        <div class="chhead"><span class="chnum">' + B.ar_num(i + 1) + '</span>'
            '<span class="badge ' + lvl + '">' + B.esc(c['level']) + '</span></div>\n'
            '        <h3>' + B.esc(c['title']) + '</h3>\n'
            '        <p>' + B.esc(c['brief']) + '</p>\n'
            '        <div class="chfoot"><span class="ltr">' + B.esc(c['tech']) + '</span>'
            '<span class="chpts">+' + B.ar_num(c['points']) + ' نقطة</span>'
            '<span class="chdone" style="display:none">✓ محلول</span></div>\n'
            '      </button>\n')

    soon = ''
    for title, tech, level in UPCOMING:
        soon += ('        <div class="chsoon"><b>' + B.esc(title) + '</b>'
                 '<span><span class="ltr">' + B.esc(tech) + '</span> · ' + B.esc(level) + '</span></div>\n')

    soon_block = ''
    if UPCOMING:
        soon_block = ('    <h2 style="font-size:21px;margin:34px 0 4px">جاي في المرحلة الجاية</h2>\n'
                      '    <p class="small">تحديات CSS وJavaScript وصفحات كاملة، بتتضاف تباعًا.</p>\n'
                      '    <div class="chsgrid">\n' + soon + '    </div>\n')

    body = (
        '<main class="wrap">\n'
        '  <div class="crumb"><a href="/">الرئيسية</a> / <span>التحديات</span></div>\n'
        '  <section class="works-hero">\n'
        '    <div>\n'
        '      <span class="eyebrow">&#9670; التحديات</span>\n'
        '      <h1>اكتب كود، شغّله، واتأكد بنفسك</h1>\n'
        '      <p>كل تحدي فيه المطلوب بالظبط، ومحرر تجرب فيه، وفحص تلقائي يقولك عدّيت ولا لأ. كل تحدي بيجيبلك نقاط.</p>\n'
        '    </div>\n'
        '    <div class="wstats">\n'
        '      <div><b id="chSolved">٠</b><span>تحدي محلول</span></div>\n'
        '      <div><b id="chPoints">٠</b><span>نقطة</span></div>\n'
        '      <div><b>' + B.ar_num(len(CHALLENGES)) + '</b><span>تحدي متاح دلوقتي</span></div>\n'
        '    </div>\n'
        '  </section>\n'
        '\n'
        '  <div id="chList">\n'
        '    <h2 style="font-size:21px;margin:26px 0 4px">التحديات المتاحة</h2>\n'
        '    <p class="small">المجموع الكلي ' + B.ar_num(total_points) + ' نقطة. الحل بيتحفظ في حسابك على الجهاز ده.</p>\n'
        '    <div class="chgrid">\n' + cards + '    </div>\n'
        '\n'
        + soon_block +
        '  </div>\n'
        '\n'
        '  <section id="chWork" style="display:none">\n'
        '    <button class="btn ghost" id="chBack" type="button">← كل التحديات</button>\n'
        '    <div class="chworkhead">\n'
        '      <div>\n'
        '        <span class="badge" id="chLevel"></span>\n'
        '        <h2 id="chTitle" style="font-size:26px;margin:10px 0 6px"></h2>\n'
        '        <p id="chBrief" style="color:var(--muted);font-size:15px;line-height:2"></p>\n'
        '      </div>\n'
        '      <div class="chptbox"><b id="chPts"></b><span>نقطة</span></div>\n'
        '    </div>\n'
        '    <p class="small" id="chHint" style="margin-bottom:10px"></p>\n'
        '    <div class="chsplit">\n'
        '      <div>\n'
        '        <div class="chlabel">الكود</div>\n'
        '        <textarea id="chCode" dir="ltr" spellcheck="false" rows="18"></textarea>\n'
        '        <div class="chactions">\n'
        '          <button class="btn gold" id="chRun" type="button">شغّل الكود</button>\n'
        '          <button class="btn ghost" id="chCheck" type="button">تحقق من الحل</button>\n'
        '          <button class="btn ghost" id="chReset" type="button">رجّع الكود الأصلي</button>\n'
        '        </div>\n'
        '      </div>\n'
        '      <div>\n'
        '        <div class="chlabel">النتيجة</div>\n'
        '        <iframe id="chPrev" sandbox="allow-scripts" title="نتيجة الكود"></iframe>\n'
        '        <div id="chTests" class="chtests"></div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n'
        '</main>\n'
    )

    data = {
        'challenges': CHALLENGES,
        'upcoming': [{'title': t, 'tech': tech, 'level': lv} for t, tech, lv in UPCOMING],
    }
    extra = '<script>window.BH_CHALLENGES=' + json.dumps(data, ensure_ascii=False) + ';</script>\n'

    B.write('challenges.html', B.page('تحديات برمجية بالعربي — بيشوي حسني فور بروجرامينج',
                                      'تحديات برمجة بالعربي بمستويات: اقرا المطلوب، اكتب الكود في المحرر، وافحص حلّك تلقائيًا واجمع نقاط.',
                                      body, '', extra_head=extra, canon='/challenges.html'))
