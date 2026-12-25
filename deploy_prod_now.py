import json, sys, time, urllib.request, urllib.error
sys.path.insert(0, '/workspace/platform')
import deploy_prod as dp

files = dp.collect()
payload = {
    'name': dp.NAME,
    'files': [{'file': f['file'], 'sha': f['sha'], 'size': len(f['raw'])} for f in files],
    'target': 'production',
    'projectSettings': {'framework': None, 'buildCommand': None, 'outputDirectory': None,
                        'installCommand': None, 'devCommand': None},
}
body = json.dumps(payload).encode()
req = urllib.request.Request(dp.API + '/v13/deployments?teamId=' + dp.TEAM + '&forceNew=1',
                             data=body, method='POST',
                             headers={**dp.HDR, 'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.loads(r.read().decode())
except urllib.error.HTTPError as e:
    print('HTTP', e.code, e.read().decode()[:400]); sys.exit(1)
print(json.dumps({k: res.get(k) for k in ('id', 'url', 'readyState', 'target')}, indent=1))
dep = res.get('id')
state = None
for _ in range(14):
    try:
        s = urllib.request.Request(dp.API + '/v13/deployments/' + dep + '?teamId=' + dp.TEAM, headers=dp.HDR)
        state = json.loads(urllib.request.urlopen(s, timeout=20).read()).get('readyState')
    except Exception:
        state = None
    if state in ('READY', 'ERROR', 'CANCELED'):
        break
    time.sleep(4)
print('state:', state)
if state != 'READY':
    print('not ready yet; dep=' + str(dep)); sys.exit(2)
areq = urllib.request.Request(dp.API + '/v2/deployments/' + dep + '/aliases?teamId=' + dp.TEAM,
                              data=json.dumps({'alias': dp.DOMAIN}).encode(), method='POST',
                              headers={**dp.HDR, 'Content-Type': 'application/json'})
try:
    with urllib.request.urlopen(areq, timeout=40) as ar:
        print('alias ok:', json.loads(ar.read().decode()).get('alias'))
except urllib.error.HTTPError as e:
    print('alias failed', e.code, e.read().decode()[:200]); sys.exit(1)
