# -*- coding: utf-8 -*-
"""يضيف دومين معاينة عام ثابت ويعمل alias لآخر نشر preview عليه."""
import json
import urllib.request
import urllib.error

TOKEN = open('/workspace/platform/.vercel-token').read().strip()
TEAM = 'team_9N9wdvSD2Rl5mReiZYWYlO98'
PRJ = 'prj_w4yKiwvSLLvKYtJy6WKI6qJz2nLq'
DOMAIN = 'beshoy-platform-preview.vercel.app'
API = 'https://api.vercel.com'


def call(path, method='GET', body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method,
                                 headers={'Authorization': 'Bearer ' + TOKEN,
                                          'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            t = r.read().decode()
            return r.status, (json.loads(t) if t.strip() else {})
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:400]


print('add domain:', call('/v10/projects/%s/domains?teamId=%s' % (PRJ, TEAM), 'POST', {'name': DOMAIN}))
st, dep = call('/v6/deployments?projectId=%s&teamId=%s&limit=1&target=preview' % (PRJ, TEAM))
dpl = dep['deployments'][0]['uid'] if st == 200 and dep.get('deployments') else None
print('latest preview:', dpl)
if dpl:
    print('alias:', call('/v2/deployments/%s/aliases?teamId=%s' % (dpl, TEAM), 'POST', {'alias': DOMAIN}))
