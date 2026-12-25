# -*- coding: utf-8 -*-
"""فحص شريحة دروس من كورس واحد (عشان الفحص الكامل بيعدّي مهلة الأداة)."""
import json, os, subprocess, sys
ROOT = '/workspace/platform'
sys.path.insert(0, os.path.join(ROOT, 'src'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import build as B
import validate as V

cid = sys.argv[1]
start = int(sys.argv[2])
end = int(sys.argv[3])
c = [x for x in B.COURSE_DEFS if x['id'] == cid][0]
sub = dict(c, lessons=c['lessons'][start:end])

errs = V.check_lessons(sub)
exs = V.collect_exercises(sub)
for ex in exs:
    errs += V.check_exercise_shape(sub, ex)
missing = [l['id'] for l in sub['lessons'] if not B._ex_for(cid, l['id'])]
if missing:
    errs.append('%s: دروس من غير تمرين: %s' % (cid, missing))

tmp = '/tmp/bh_slice.json'
with open(tmp, 'w', encoding='utf-8') as f:
    json.dump(exs, f, ensure_ascii=False)
r = subprocess.run([os.environ.get('NODE', 'node'), os.path.join(ROOT, 'tools', 'check_exercises.js'), tmp],
                   capture_output=True, text=True)
print('دروس %d-%d | تمارين %d' % (start, end, len(exs)))
if errs:
    print('مشاكل: %d' % len(errs))
    for e in errs[:20]:
        print(' -', e)
print((r.stdout or '').strip()[:1500])
if r.stderr.strip():
    print('stderr:', r.stderr.strip()[:400])
ok = (not errs) and r.returncode == 0
print('النتيجة:', 'سليم ✓' if ok else 'فيه حاجات محتاجة تصليح')
sys.exit(0 if ok else 1)
