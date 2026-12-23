# -*- coding: utf-8 -*-
"""نشر معاينة (preview) على Vercel — مش production."""
import base64, json, os, sys, urllib.request
ROOT='/workspace/platform/site'
TOKEN=open('/workspace/platform/.vercel-token').read().strip()
TEAM='team_9N9wdvSD2Rl5mReiZYWYlO98'
NAME='beshoy-platform'
TEXT={'.html','.css','.js','.json','.webmanifest','.txt','.svg','.xml'}
files=[]
for base,_d,names in os.walk(ROOT):
    for n in names:
        if n.startswith('.'): continue
        full=os.path.join(base,n); rel=os.path.relpath(full,ROOT)
        ext=os.path.splitext(n)[1].lower()
        raw=open(full,'rb').read()
        if ext in TEXT: files.append({'file':rel,'data':raw.decode('utf-8')})
        else: files.append({'file':rel,'data':base64.b64encode(raw).decode('ascii'),'encoding':'base64'})
payload={'name':NAME,'files':files,'projectSettings':{'framework':None,'buildCommand':None,'outputDirectory':None,'installCommand':None,'devCommand':None}}
body=json.dumps(payload).encode('utf-8')
req=urllib.request.Request('https://api.vercel.com/v13/deployments?teamId='+TEAM+'&forceNew=1',data=body,method='POST',headers={'Authorization':'Bearer '+TOKEN,'Content-Type':'application/json'})
try:
    with urllib.request.urlopen(req,timeout=120) as r:
        res=json.loads(r.read().decode('utf-8'))
except urllib.error.HTTPError as e:
    print('HTTP',e.code); print(e.read().decode('utf-8')[:1500]); sys.exit(1)
print(json.dumps({k:res.get(k) for k in ('id','url','readyState','target','alias')},ensure_ascii=False,indent=1))

# بعد النشر: وجّه الدومين العام الثابت على النشر الجديد
DOMAIN = 'beshoy-platform-preview.vercel.app'
dep_id = res.get('id')
if dep_id:
    # استنى لحد ما النشر يبقى READY
    import time
    for _ in range(40):
        try:
            sreq = urllib.request.Request(
                'https://api.vercel.com/v13/deployments/' + dep_id + '?teamId=' + TEAM,
                headers={'Authorization': 'Bearer ' + TOKEN})
            with urllib.request.urlopen(sreq, timeout=30) as sr:
                st = json.loads(sr.read().decode()).get('readyState')
        except Exception:
            st = None
        if st == 'READY':
            break
        if st in ('ERROR', 'CANCELED'):
            print('deploy state:', st)
            break
        time.sleep(3)
if dep_id:
    try:
        areq = urllib.request.Request(
            'https://api.vercel.com/v2/deployments/' + dep_id + '/aliases?teamId=' + TEAM,
            data=json.dumps({'alias': DOMAIN}).encode(), method='POST',
            headers={'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'})
        with urllib.request.urlopen(areq, timeout=60) as ar:
            ad = json.loads(ar.read().decode())
        print('OPEN PREVIEW: https://' + ad.get('alias', DOMAIN) + '/')
    except urllib.error.HTTPError as e:
        print('alias failed', e.code, e.read().decode()[:300])
