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
