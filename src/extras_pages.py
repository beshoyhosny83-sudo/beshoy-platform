# -*- coding: utf-8 -*-
"""صفحات المهارات والتحدي اليومي والأوفلاين."""

import json


def _skill_map():
    import build as B
    courses = []
    total = 0
    for c in B.LIVE_COURSES:
        units = []
        for l in c['lessons']:
            if not units or units[-1]['p'] != l['phase']:
                units.append({'p': l['phase'], 'ls': []})
            units[-1]['ls'].append({'id': l['id'], 'n': l.get('_n', l['id']), 't': l['title']})
        total += len(units)
        courses.append({
            'id': c['id'],
            'name': c['name'],
            'glyph': c.get('glyph', ''),
            'url': '/courses/%s.html' % c['id'],
            'units': units,
        })
    return {'courses': courses, 'total': total}


def build_skills():
    import build as B
    data = json.dumps(_skill_map(), ensure_ascii=False, separators=(',', ':'))
    body = ('''<main class="wrap" id="skillsPage">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>مهاراتي</span></div>
  <section style="padding:22px 0 4px;max-width:900px">
    <span class="eyebrow">&#9670; خريطة المهارات</span>
    <h1 style="font-size:32px;margin:10px 0 8px">كل مهارة في المنصة، وانت واقف فين فيها</h1>
    <p style="color:var(--muted);font-size:14.5px;line-height:2">كل وحدة في الكورس = مهارة. المهارة بتتحسب مكتملة لما تخلّص كل دروس الوحدة (شرح + كويز ٣/٣ + تمرين). الخريطة دي بتتحدّث لوحدها من تقدّمك، وبتوريك المهارة اللي جاية بالظبط.</p>
  </section>
  <section class="skbar" id="skillsTop"></section>
  <section id="skillsRoot" style="padding-bottom:70px"></section>
</main>''')
    B.write('skills.html', B.page('مهاراتي — خريطة المهارات',
                                  'خريطة مهاراتك في كل كورس: المهارات المكتملة والجاري واللي لسه، محسوبة من تقدّمك الحقيقي.',
                                  body, '/skills.html',
                                  '<script src="/assets/lesson-index.js"></script>\n<script>window.BH_SKILLMAP=%s;</script>\n' % data,
                                  canon='/skills.html'))


def build_daily():
    import build as B
    body = '''<main class="wrap" id="dailyPage">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>تحدي اليوم</span></div>
  <section style="padding:22px 0 4px;max-width:900px">
    <span class="eyebrow">&#9670; تحدي يومي</span>
    <h1 style="font-size:32px;margin:10px 0 8px">5 أسئلة، 5 دقايق، كل يوم</h1>
    <p style="color:var(--muted);font-size:14.5px;line-height:2">5 أسئلة من كورسات مختلفة، بيتغيّروا كل يوم. كل غلطة بتتسجل في «أخطائي» وترجعلك للمراجعة بعد يوم، فالتحدي بيفضل يبني على اللي اتنسى.</p>
  </section>
  <section id="dailyRoot" style="padding-bottom:70px"></section>
</main>'''
    B.write('daily.html', B.page('تحدي اليوم — بيشوي حسني فور بروجرامينج',
                                 'تحدي برمجة يومي: خمسة أسئلة في خمس دقايق من كورسات المنصة، وكل غلطة تتسجل في أخطائك.',
                                 body, '/daily.html',
                                 '<script src="/assets/quizbank.js"></script>\n', canon='/daily.html'))


def build_offline():
    import build as B
    body = '''<main class="wrap" id="offlinePage">
  <div class="crumb"><a href="/">الرئيسية</a> / <span>التعلّم أوفلاين</span></div>
  <section style="padding:22px 0 4px;max-width:900px">
    <span class="eyebrow">&#9670; أوفلاين</span>
    <h1 style="font-size:32px;margin:10px 0 8px">المنصة بتشتغل من غير نت</h1>
    <p style="color:var(--muted);font-size:14.5px;line-height:2">الدروس والمحرر والتحديات كلها بتشتغل من غير إنترنت بعد ما تفتحها مرة. من هنا تقدر تحمّل الكورسات اللي بتذاكرها كلها، وتشوف إيه المتاح أوفلاين دلوقتي بالظبط.</p>
    <p style="color:var(--muted);font-size:13.5px;line-height:2;margin-top:10px"><b style="color:#ffd47a">اللي لسه محتاج إنترنت:</b> الفيديوهات المدمجة من يوتيوب، والامتحانات اللي بتتصحح على السيرفر، وتسجيل الدخول والحساب. الباقي — الشرح المكتوب والكود والكويزات والتمارين والتحديات وأخطائي — بيشتغل أوفلاين.</p>
  </section>
  <section class="offbar" id="offlineTop"></section>
  <section id="offlineRoot" style="padding-bottom:70px"></section>
</main>'''
    B.write('offline.html', B.page('التعلّم أوفلاين — بيشوي حسني فور بروجرامينج',
                                   'شغّل المنصة من غير إنترنت: حمّل دروس الكورسات، وشوف إيه المتاح أوفلاين على جهازك.',
                                   body, '/offline.html',
                                   '<script src="/assets/lesson-index.js"></script>\n', canon='/offline.html'))
