# -*- coding: utf-8 -*-
"""مراجعة عينة: ٣ دروس عشوائية من كل ١٠ دروس (بوابة ٣).

الاستخدام:
  python3 tools/review.py <course>            # يطبع العينة للمراجعة
  python3 tools/review.py <course> --log "ملاحظات"   # يسجل نتيجة المراجعة في REVIEWS.md
"""
import json
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import build as B  # noqa: E402

LOG = os.path.join(ROOT, 'REVIEWS.md')


def blocks_of(lesson):
    out = []
    for b in lesson['blocks']:
        if 'h' in b:
            out.append('## ' + b['h'])
        elif 'p' in b:
            out.append(b['p'])
        elif 'code' in b:
            out.append('```' + (b.get('file') or '') + '\n' + b['code'] + '\n```')
        elif 'tip' in b:
            out.append('نصيحة: ' + b['tip'])
        elif 'warn' in b:
            out.append('تحذير: ' + b['warn'])
        elif 'list' in b:
            out.append('\n'.join('- ' + x for x in b['list']))
    return '\n'.join(out)


def main():
    if len(sys.argv) < 2:
        print('usage: review.py <course> [--log TEXT]')
        return 1
    cid = sys.argv[1]
    course = B.COURSE_BY_ID[cid]
    lessons = course['lessons']
    random.seed(len(lessons))
    sample = []
    for start in range(0, len(lessons), 10):
        chunk = lessons[start:start + 10]
        if len(chunk) >= 3:
            sample += random.sample(chunk, 3)
    if '--log' in sys.argv:
        text = sys.argv[sys.argv.index('--log') + 1]
        ids = ', '.join(str(l['_n']) for l in sample)
        with open(LOG, 'a', encoding='utf-8') as f:
            f.write('\n### %s — دفعة %s\n- العينة: دروس %s\n- النتيجة: %s\n' % (cid, len(lessons), ids, text))
        print('logged to REVIEWS.md')
        return 0
    print('عينة المراجعة (%s): %s درس' % (cid, len(sample)))
    for l in sample:
        print('=' * 70)
        print('الدرس %s: %s (%s دقيقة) — %s' % (l['_n'], l['title'], l['min'], l['phase']))
        print('-' * 70)
        print(blocks_of(l))
        print('--- كويز:')
        for q in l['quiz']:
            print('  س: %s | الإجابة الصح: %s | التفسير: %s' % (q['q'], q['o'][q['a']], q['why']))
        ex = B._ex_for(cid, l['id'])
        if ex:
            print('--- تمرين: %s' % ex['brief'])
            print('    حل مرجعي: %s' % ex.get('solution', '')[:200].replace('\n', ' '))
    return 0


if __name__ == '__main__':
    sys.exit(main())
