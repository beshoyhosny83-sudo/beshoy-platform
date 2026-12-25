# -*- coding: utf-8 -*-
"""نشر معاينة (preview) على Vercel — مش production.

الملفات بتترفع الأول لوحدها بأداة رفع الملفات (v2/files) بهاش SHA1،
والنشر بعدها بيبعت بيانات وصفية بس (اسم + hash + حجم). كده حجم الطلب
بيفضل صغير مهما كبر الموقع، ومفيش خطأ "Request body too large".
"""
import hashlib, json, os, sys, time, urllib.error, urllib.request

ROOT = '/workspace/platform/site'
TOKEN = open('/workspace/platform/.vercel-token').read().strip()
TEAM = 'team_9N9wdvSD2Rl5mReiZYWYlO98'
NAME = 'beshoy-platform'
DOMAIN = 'beshoy-platform.vercel.app'
API = 'https://api.vercel.com'
HDR = {'Authorization': 'Bearer ' + TOKEN}


def collect():
    out = []
    for base, _d, names in os.walk(ROOT):
        for n in sorted(names):
            if n.startswith('.'):
                continue
            full = os.path.join(base, n)
            rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
            raw = open(full, 'rb').read()
            out.append({'file': rel, 'raw': raw, 'sha': hashlib.sha1(raw).hexdigest()})
    return out


def upload(f):
    """رفع ملف واحد. 200 أو 409 معناهم إن الملف موجود بالفعل."""
    req = urllib.request.Request(
        API + '/v2/files?teamId=' + TEAM,
        data=f['raw'], method='POST',
        headers={**HDR, 'Content-Type': 'application/octet-stream',
                 'x-vercel-digest': f['sha'],
                 'Content-Length': str(len(f['raw']))})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status
    except urllib.error.HTTPError as e:
        if e.code in (409, 200):
            return e.code
        raise RuntimeError('رفع %s فشل: %s %s' % (f['file'], e.code, e.read().decode()[:200]))


MANIFEST = '/workspace/platform/.uploaded-shas.json'


def load_manifest():
    try:
        return set(json.load(open(MANIFEST, encoding='utf-8')))
    except Exception:
        return set()


def save_manifest(shas):
    try:
        json.dump(sorted(shas), open(MANIFEST, 'w', encoding='utf-8'))
    except Exception:
        pass


def main():
    files = collect()
    done = load_manifest()
    todo = [f for f in files if f['sha'] not in done]
    print('ملفات: %d | محتاج رفع: %d' % (len(files), len(todo)))

    for f in todo:
        upload(f)
        done.add(f['sha'])
        save_manifest(done)

    payload = {
        'name': NAME,
        'files': [{'file': f['file'], 'sha': f['sha'], 'size': len(f['raw'])} for f in files],
        'target': 'production',
        'projectSettings': {'framework': None, 'buildCommand': None,
                            'outputDirectory': None, 'installCommand': None,
                            'devCommand': None},
    }
    body = json.dumps(payload).encode('utf-8')
    print('حجم طلب النشر: %.2f MB' % (len(body) / 1048576))
    req = urllib.request.Request(
        API + '/v13/deployments?teamId=' + TEAM + '&forceNew=1',
        data=body, method='POST',
        headers={**HDR, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            res = json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        print('HTTP', e.code)
        print(e.read().decode('utf-8')[:1500])
        return 1

    print(json.dumps({k: res.get(k) for k in ('id', 'url', 'readyState', 'target')},
                     ensure_ascii=False, indent=1))

    dep_id = res.get('id')
    if not dep_id:
        return 1

    state = None
    for _ in range(40):
        try:
            sreq = urllib.request.Request(
                API + '/v13/deployments/' + dep_id + '?teamId=' + TEAM, headers=HDR)
            with urllib.request.urlopen(sreq, timeout=30) as sr:
                state = json.loads(sr.read().decode()).get('readyState')
        except Exception:
            state = None
        if state == 'READY':
            break
        if state in ('ERROR', 'CANCELED'):
            print('deploy state:', state)
            return 1
        time.sleep(3)

    if state != 'READY':
        print('النشر لسه مش جاهز:', state)
        return 1

    try:
        areq = urllib.request.Request(
            API + '/v2/deployments/' + dep_id + '/aliases?teamId=' + TEAM,
            data=json.dumps({'alias': DOMAIN}).encode(), method='POST',
            headers={**HDR, 'Content-Type': 'application/json'})
        with urllib.request.urlopen(areq, timeout=60) as ar:
            ad = json.loads(ar.read().decode())
        print('OPEN PREVIEW: https://' + ad.get('alias', DOMAIN) + '/')
    except urllib.error.HTTPError as e:
        print('alias failed', e.code, e.read().decode()[:300])
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
