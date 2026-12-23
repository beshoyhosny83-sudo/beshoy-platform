# -*- coding: utf-8 -*-
"""اختبار سريع لقاعدة بيانات المنصة: حسابين، تقدم، شهادة، ترتيب."""
import json, sys, urllib.request, urllib.error

def load_cfg():
    try:
        c = json.load(open('/workspace/platform/src/supabase.json', encoding='utf-8'))
        return c['url'].rstrip('/'), c['anon']
    except Exception:
        return None, None

URL, ANON = load_cfg()

def req(path, method='GET', body=None, token=None, key=None, prefer=None):
    h = {'apikey': key or ANON, 'Content-Type': 'application/json'}
    if token: h['Authorization'] = 'Bearer ' + token
    if prefer: h['Prefer'] = prefer
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(URL + path, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            t = resp.read().decode()
            return resp.status, (json.loads(t) if t.strip() else None)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:400]

def signup(email, password, name):
    st, j = req('/auth/v1/signup', 'POST', {'email': email, 'password': password, 'data': {'full_name': name}})
    if st >= 400: return None, j
    return j.get('access_token'), j.get('user', {}).get('id')

def signin(email, password):
    st, j = req('/auth/v1/token?grant_type=password', 'POST', {'email': email, 'password': password})
    if st >= 400: return None, None, j
    return j.get('access_token'), j.get('user', {}).get('id'), None

def mark(token, uid, course, lessons):
    rows = [{'user_id': uid, 'course': course, 'lesson': n} for n in lessons]
    return req('/rest/v1/bh_progress', 'POST', rows, token, prefer='resolution=merge-duplicates,return=minimal')

def my_progress(token, uid):
    return req('/rest/v1/bh_progress?user_id=eq.%s&select=course,lesson&order=lesson' % uid, token=token)

def upsert_profile(token, uid, name):
    return req('/rest/v1/bh_profiles', 'POST', {'user_id': uid, 'full_name': name}, token, prefer='resolution=merge-duplicates,return=minimal')

def issue_cert(token, uid, cert_no, course, name, date):
    return req('/rest/v1/bh_certificates', 'POST', {'cert_no': cert_no, 'user_id': uid, 'course': course, 'full_name': name, 'issued_at': date}, token, prefer='resolution=merge-duplicates,return=representation')

def verify_cert(cert_no):
    return req('/rest/v1/bh_certificates?cert_no=eq.%s&select=cert_no,course,full_name,issued_at' % cert_no)

def leaderboard(n=20):
    return req('/rest/v1/rpc/bh_leaderboard', 'POST', {'limit_n': n})

if __name__ == '__main__':
    if not URL:
        print('لا يوجد src/supabase.json بعد'); sys.exit(0)
    print('url', URL)
    print('leaderboard', leaderboard())
