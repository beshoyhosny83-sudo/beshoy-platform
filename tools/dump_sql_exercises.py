# -*- coding: utf-8 -*-
"""يطلّع بيانات تمارين SQL في JSON لفحصها بمحرك sql.js (tools/verify_sql_exercises.js)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import sql_data as D

out = {'seed': D.SEED_SQL, 'ex': {
    str(k): {'sol': v.get('solution'), 'st': v['starter'], 'exp': v.get('expect'),
             'un': bool(v.get('unordered')), 'checks': v.get('checks'), 'ref': v.get('ref')}
    for k, v in D.EX.items()}}
print(json.dumps(out, ensure_ascii=False))
