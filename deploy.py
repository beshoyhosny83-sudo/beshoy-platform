# -*- coding: utf-8 -*-
"""نشر مجلد الموقع على Vercel عبر الـ API."""
import base64
import json
import mimetypes
import os
import sys
import urllib.request

ROOT = '/workspace/platform/site'
TOKEN = open('/workspace/platform/.vercel-token').read().strip()
TEAM = 'team_9N9wdvSD2Rl5mReiZYWYlO98'
NAME = 'beshoy-platform'

TEXT_EXT = {'.html', '.css', '.js', '.json', '.webmanifest', '.txt', '.svg', '.xml'}

files = []
for base, _dirs, names in os.walk(ROOT):
    for n in names:
        if n.startswith('.'):
            continue
        full = os.path.join(base, n)
        rel = os.path.relpath(full, ROOT)
        ext = os.path.splitext(n)[1].lower()
        with open(full, 'rb') as f:
            raw = f.read()
        if ext in TEXT_EXT:
            files.append({'file': rel, 'data': raw.decode('utf-8')})
        else:
            files.append({'file': rel, 'data': base64.b64encode(raw).decode('ascii'), 'encoding': 'base64'})

payload = {
    'name': NAME,
    'files': files,
    'target': 'production',
    'projectSettings': {'framework': None, 'buildCommand': None, 'outputDirectory': None,
                        'installCommand': None, 'devCommand': None},
}

body = json.dumps(payload).encode('utf-8')
url = 'https://api.vercel.com/v13/deployments?teamId=' + TEAM + '&forceNew=1'
req = urllib.request.Request(url, data=body, method='POST', headers={
    'Authorization': 'Bearer ' + TOKEN,
    'Content-Type': 'application/json',
})
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.loads(r.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print('HTTP', e.code)
    print(e.read().decode('utf-8')[:2000])
    sys.exit(1)

print(json.dumps({k: res.get(k) for k in ('id', 'url', 'name', 'readyState', 'alias')}, ensure_ascii=False, indent=2))
open('/tmp/deploy.json', 'w').write(json.dumps(res))
