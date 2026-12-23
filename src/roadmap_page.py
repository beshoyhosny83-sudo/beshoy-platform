# -*- coding: utf-8 -*-
"""صفحة مسار المبتدئ ٣٠ يوم."""


def build_roadmap():
    import build as B
    from roadmap_data import DAYS, WEEKS

    rows = ''
    cur_week = None
    for day, week, title, task, lesson in DAYS:
        if week != cur_week:
            if cur_week is not None:
                rows += '      </div>\n'
            rows += ('      <h2 class="rmweek">' + B.esc(WEEKS[week]) + '</h2>\n      <div class="rmgrid">\n')
            cur_week = week
        link = ('<a class="small" href="/learn/%02d.html" style="color:var(--gold-l);font-weight:800">◆ الدرس</a>' % lesson) if lesson else ''
        rows += (
            '        <div class="rmcard" data-d="' + str(day) + '">\n'
            '          <div class="rmtop"><span class="rmnum">يوم ' + B.ar_num(day) + '</span>'
            '<span class="rmchk">○</span></div>\n'
            '          <b>' + B.esc(title) + '</b>\n'
            '          <p>' + B.inline(task) + '</p>\n'
            '          ' + link + '\n'
            '        </div>\n')
    rows += '      </div>\n'

    body = (
        '<main class="wrap" id="roadmapRoot">\n'
        '  <section class="works-hero">\n'
        '    <div>\n'
        '      <span class="eyebrow">&#9670; مسار المبتدئ</span>\n'
        '      <h1>٣٠ يوم من الصفر لأول موقع منشور</h1>\n'
        '      <p>خطة يوم بيوم: كل يوم درس قصير ومهمة عملية صغيرة. علّم على اليوم اللي خلصته، وتقدمك بيتحفظ، وفي آخر ٣٠ يوم شهادة إتمام المسار.</p>\n'
        '    </div>\n'
        '    <div class="wstats">\n'
        '      <div><b>٣٠</b><span>يوم</span></div>\n'
        '      <div><b>٤</b><span>أسابيع</span></div>\n'
        '      <div><b>١</b><span>موقع منشور</span></div>\n'
        '    </div>\n'
        '  </section>\n\n'
        '  <div class="toolbar" style="margin-top:8px">\n'
        '    <div class="pbar" style="flex:1;height:8px"><i id="rmBar" style="width:0%"></i></div>\n'
        '    <b id="rmPct" style="font-size:13px;color:var(--gold-l)">٠٪</b>\n'
        '    <span class="small" id="rmCount">٠ من ٣٠ يوم</span>\n'
        '  </div>\n\n'
        '  <div id="rmCert" class="panel" style="display:none;margin:14px 0;align-items:center;gap:16px;flex-wrap:wrap">\n'
        '    <b style="font-size:16px">خلصت المسار كله ✓</b>\n'
        '    <span class="small" style="flex:1;min-width:200px">استلم شهادة إتمام مسار المبتدئ باسمك.</span>\n'
        '    <a class="btn gold" href="/certificate.html?course=roadmap">استلم الشهادة</a>\n'
        '  </div>\n\n'
        + rows +
        '  <div style="height:60px"></div>\n'
        '</main>\n')

    B.write('roadmap.html', B.page('مسار المبتدئ — ٣٠ يوم لأول موقع',
                                   'خطة ٣٠ يوم لتعلم HTML من الصفر: درس ومهمة كل يوم، وشهادة إتمام في الآخر.',
                                   body, '/courses/html.html', canon='/roadmap.html'))
