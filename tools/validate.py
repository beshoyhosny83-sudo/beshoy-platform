# -*- coding: utf-8 -*-
"""فحص محتوى الكورسات: بنية الدروس + الكويزات + التمارين (بحل صحيح وحل ناقص).

الاستخدام: python3 tools/validate.py [course_id ...]
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
import build as B  # noqa: E402

BLOCK_KEYS = {'h', 'p', 'code', 'tip', 'warn', 'list'}
PLACEHOLDERS = ['TODO', 'TBD', 'لوريم', 'lorem', 'xxx', 'هنا الشرح']


VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr'}


def check_css_text(css):
    errs = []
    if css.count('{') != css.count('}'):
        errs.append('أقواس CSS مش متوازنة')
    if re.search(r'(^|\s)//', css):
        errs.append('فيه تعليق // في CSS (الصح /* */)')
    css = re.sub(r'/\*[\s\S]*?\*/', '', css)
    for block in re.findall(r'\{([^{}]*)\}', css):
        for decl in block.split(';'):
            decl = decl.strip()
            if not decl:
                continue
            if ':' not in decl:
                errs.append('تصريح CSS من غير نقطتين: %s' % decl[:40])
    return errs


def check_html_text(html):
    errs = []
    text = re.sub(r'<!--[\s\S]*?-->', '', html)
    text = re.sub(r'<!DOCTYPE[^>]*>', '', text, flags=re.I)
    # محتوى style/script ممكن يحتوي < > فبنشيله من فحص الوسوم
    styles = re.findall(r'<style[^>]*>([\s\S]*?)</style>', text, flags=re.I)
    text = re.sub(r'<style[^>]*>[\s\S]*?</style>', '', text, flags=re.I)
    text = re.sub(r'<script[^>]*>[\s\S]*?</script>', '', text, flags=re.I)
    stack = []
    for m in re.finditer(r'<(/?)([a-zA-Z][\w:-]*)([^>]*?)(/?)>', text):
        closing, name, attrs, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if name in VOID or selfclose:
            continue
        if closing:
            if not stack:
                errs.append('قفل </%s> من غير فتح' % name)
            elif stack[-1] != name:
                errs.append('قفل </%s> جاي بدل </%s>' % (name, stack[-1]))
                if name in stack:
                    while stack and stack.pop() != name:
                        pass
            else:
                stack.pop()
        else:
            stack.append(name)
    if stack:
        errs.append('وسوم مفتوحة من غير قفل: %s' % ', '.join(stack[:4]))
    for css in styles:
        for e in check_css_text(css):
            errs.append('داخل <style>: ' + e)
    return errs


def check_cs_text(code):
    """فحص شكلي لكود C# (مفيش مترجم C# في البيئة)."""
    errs = []
    stripped = re.sub(r'"(?:[^"\\]|\\.)*"', '""', code)
    stripped = re.sub(r"'(?:[^'\\]|\\.)*'", "''", stripped)
    stripped = re.sub(r'//[^\n]*', '', stripped)
    stripped = re.sub(r'/\*[\s\S]*?\*/', '', stripped)
    if stripped.count('{') != stripped.count('}'):
        errs.append('أقواس C# مش متوازنة')
    if stripped.count('(') != stripped.count(')'):
        errs.append('أقواس C# الدائرية مش متوازنة')
    if code.count('"') % 2 != 0:
        errs.append('علامات تنصيص C# فردية')
    if 'Console.' in code and 'using System;' not in code and 'System.Console' not in code:
        errs.append('بيستخدم Console من غير using System;')
    if re.search(r'(^|\n)\s*(int|string|double|bool)\s+\w+\s*\([^)]*\)\s*\{', code):
        errs.append('دالة C# من غير نوع إرجاع صريح')
    return errs


_CS_TOOL = {}


def cs_toolchain():
    """بترجع (dotnet, csc.dll, ref_dir) لو متاحين، وإلا None."""
    if 'v' in _CS_TOOL:
        return _CS_TOOL['v']
    import glob
    import shutil
    dotnet = shutil.which('dotnet') or '/workspace/dotnet/dotnet'
    tool = None
    if os.path.exists(dotnet):
        sdks = sorted(glob.glob('/workspace/dotnet/sdk/*/Roslyn/bincore/csc.dll'))
        refs = sorted(glob.glob('/workspace/dotnet/packs/Microsoft.NETCore.App.Ref/*/ref/net8.0'))
        if not sdks:
            sdks = sorted(glob.glob(os.path.dirname(os.path.dirname(dotnet)) + '/sdk/*/Roslyn/bincore/csc.dll'))
        if sdks and refs:
            tool = (dotnet, sdks[-1], refs[-1])
    _CS_TOOL['v'] = tool
    return tool


def check_cs_compile(code):
    tool = cs_toolchain()
    if tool is None:
        return check_cs_text(code)
    import glob
    import tempfile
    dotnet, csc, ref_dir = tool
    refs = ['-r:' + p for p in sorted(glob.glob(os.path.join(ref_dir, '*.dll')))]
    with tempfile.NamedTemporaryFile('w', suffix='.cs', delete=False, encoding='utf-8') as f:
        f.write(code)
        src = f.name
    out = src + '.dll'
    cmd = [dotnet, csc, '-nologo', '-target:library', '-langversion:latest',
           '-nullable:disable', '-nowarn:CS0169,CS0414,CS0649,CS8618'] + refs + [src, '-out:' + out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        lines = [l for l in (r.stdout + r.stderr).splitlines() if ': error ' in l]
        first = lines[0].split(': error ')[-1] if lines else (r.stderr.strip().splitlines() or [''])[0]
        return ['خطأ في C#: ' + first[:110]]
    return []


def check_code_block(course_id, block):
    errs = []
    code = block.get('code', '')
    fname = (block.get('file') or '').lower()
    if not code.strip():
        return ['مثال كود فاضي']
    if fname.endswith('.js'):
        import tempfile
        import subprocess
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
            f.write(code)
            path = f.name
        r = subprocess.run(['node', '--check', path], capture_output=True, text=True)
        if r.returncode != 0:
            errs.append('خطأ في JS: ' + (r.stderr.strip().splitlines() or [''])[0][:80])
    elif (fname.endswith('.cpp') or fname.endswith('.hpp')) and '#include "' not in code and 'int main' in code:
        import subprocess
        import tempfile
        with tempfile.NamedTemporaryFile('w', suffix='.cpp', delete=False, encoding='utf-8') as f:
            f.write(code)
            path = f.name
        r = subprocess.run(['g++', '-fsyntax-only', '-std=c++17', path],
                           capture_output=True, text=True)
        if r.returncode != 0:
            errs.append('خطأ في C++: ' + (r.stderr.strip().splitlines() or [''])[0][:90])
    elif (fname.endswith('.c') or fname.endswith('.h')) and '#include "' not in code:
        import subprocess
        import tempfile
        with tempfile.NamedTemporaryFile('w', suffix='.c', delete=False, encoding='utf-8') as f:
            f.write(code)
            path = f.name
        r = subprocess.run(['gcc', '-fsyntax-only', '-std=c17', path],
                           capture_output=True, text=True)
        if r.returncode != 0:
            errs.append('خطأ في C: ' + (r.stderr.strip().splitlines() or [''])[0][:90])
    elif course_id == 'python' and fname.endswith('.py'):
        import subprocess
        import tempfile
        with tempfile.NamedTemporaryFile('w', suffix='.py', delete=False, encoding='utf-8') as f:
            f.write(code)
            path = f.name
        r = subprocess.run([sys.executable, '-c',
                            'import ast,sys;ast.parse(open(sys.argv[1],encoding="utf-8").read())',
                            path], capture_output=True, text=True)
        if r.returncode != 0:
            errs.append('خطأ في Python: ' + (r.stderr.strip().splitlines() or [''])[-1][:90])
    elif course_id == 'react' and not fname.endswith('.css'):
        # JSX مش بيتفحص بـnode --check، والفحص الشكلي ليه مش CSS
        pass
    elif fname.endswith('.cs'):
        errs += check_cs_compile(code)
    elif fname.endswith(('.cpp', '.hpp', '.c', '.h')):
        pass
    elif course_id == 'css' or fname.endswith('.css') or ('<' not in code and '{' in code):
        errs += check_css_text(code)
    elif course_id == 'html' or fname.endswith('.html'):
        errs += check_html_text(code)
    return errs


def check_lessons(course):
    errs = []
    ls = course['lessons']
    cid = course['id']
    if not ls:
        return errs
    ids = [l.get('id') for l in ls]
    if len(set(ids)) != len(ids):
        errs.append('%s: فيه أرقام دروس مكررة' % cid)
    disp = [l.get('_n') for l in ls]
    if disp and disp != list(range(1, len(ls) + 1)):
        errs.append('%s: ترتيب العرض مش متسلسل من ١' % cid)
    phases_seen = []
    for l in ls:
        tag = '%s#%s' % (cid, l.get('id'))
        for k in ('id', 'phase', 'min', 'title', 'blocks', 'quiz'):
            if k not in l:
                errs.append('%s: ناقص المفتاح %s' % (tag, k))
        if not isinstance(l.get('min'), int) or l.get('min', 0) < 4:
            errs.append('%s: مدة الدرس غلط' % tag)
        title = l.get('title', '')
        if not (8 <= len(title) <= 90):
            errs.append('%s: طول العنوان غريب (%s)' % (tag, len(title)))
        if 'video' not in l:
            errs.append('%s: مفيش حقل video' % tag)
        blocks = l.get('blocks') or []
        if len(blocks) < 6:
            errs.append('%s: البلوكات قليلة (%d)' % (tag, len(blocks)))
        if not any('code' in b for b in blocks):
            errs.append('%s: مفيش مثال كود' % tag)
        if not any('h' in b for b in blocks):
            errs.append('%s: مفيش عناوين فرعية' % tag)
        for b in blocks:
            keys = set(b.keys()) - {'file', 'frag'}
            if len(keys) != 1 or not (keys & BLOCK_KEYS):
                errs.append('%s: بلوك بنوع غلط %s' % (tag, list(b.keys())))
                continue
            val = b.get(list(keys)[0])
            if 'code' in b and not b.get('frag'):
                for e in check_code_block(cid, b):
                    errs.append('%s: كود الدرس: %s' % (tag, e))
            if isinstance(val, str):
                if not val.strip():
                    errs.append('%s: بلوك فاضي' % tag)
                kind = list(keys)[0]
                min_len = 3 if kind == 'h' else 25
                if kind in ('p', 'h', 'tip', 'warn') and len(val) < min_len:
                    errs.append('%s: نص قصير أوي: %s' % (tag, val[:30]))
                for ph in PLACEHOLDERS:
                    if ph.lower() in val.lower():
                        errs.append('%s: فيه مكان مؤقت (%s)' % (tag, ph))
        ph = l.get('phase')
        if not phases_seen or phases_seen[-1] != ph:
            if ph in phases_seen:
                errs.append('%s: المرحلة %s متكررة بعد مرحلة تانية' % (tag, ph))
            phases_seen.append(ph)
        quiz = l.get('quiz') or []
        if len(quiz) != 3:
            errs.append('%s: الكويز %d أسئلة (المطلوب ٣)' % (tag, len(quiz)))
        for qi, q in enumerate(quiz):
            for k in ('q', 'o', 'a', 'why'):
                if k not in q:
                    errs.append('%s: سؤال %d ناقص %s' % (tag, qi + 1, k))
            if len(q.get('o', [])) != 4:
                errs.append('%s: سؤال %d مش ٤ اختيارات' % (tag, qi + 1))
            if len(set(q.get('o', []))) != len(q.get('o', [])):
                errs.append('%s: سؤال %d فيه اختيار مكرر' % (tag, qi + 1))
            if not (0 <= q.get('a', -1) < 4):
                errs.append('%s: سؤال %d إجابته غلط' % (tag, qi + 1))
            if len(q.get('why', '')) < 10:
                errs.append('%s: سؤال %d تفسيره قصير' % (tag, qi + 1))
            if len(q.get('q', '')) < 10:
                errs.append('%s: سؤال %d قصير أوي' % (tag, qi + 1))
    return errs


def collect_exercises(course):
    out = []
    for l in course['lessons']:
        ex = B._ex_for(course['id'], l['id'])
        if not ex:
            continue
        out.append({
            'course': course['id'], 'lesson': l['id'],
            'brief': ex.get('brief', ''), 'starter': ex.get('starter', ''),
            'solution': ex.get('solution', ''), 'tests': ex.get('tests', []),
        })
    return out


def check_exercise_shape(course, ex):
    errs = []
    tag = '%s#%s' % (course['id'], ex['lesson'])
    if not ex['brief'] or len(ex['brief']) < 15:
        errs.append('%s: brief التمرين قصير' % tag)
    if 'starter' not in ex:
        errs.append('%s: مفيش starter' % tag)
    if not ex['solution']:
        errs.append('%s: مفيش حل مرجعي (solution)' % tag)
    n = len(ex['tests'])
    if not (2 <= n <= 6):
        errs.append('%s: عدد الشروط %d (المطلوب ٢–٦)' % (tag, n))
    for t in ex['tests']:
        if not t.get('t') or not t.get('js'):
            errs.append('%s: شرط ناقص' % tag)
    return errs


def main():
    wanted = sys.argv[1:] or [c['id'] for c in B.COURSE_DEFS if c['lessons']]
    all_errs = []
    all_ex = []
    for c in B.COURSE_DEFS:
        if not c['lessons'] or c['id'] not in wanted:
            continue
        all_errs += check_lessons(c)
        exs = collect_exercises(c)
        missing = [l['id'] for l in c['lessons'] if not B._ex_for(c['id'], l['id'])]
        if missing:
            all_errs.append('%s: دروس من غير تمرين: %s' % (c['id'], missing))
        for ex in exs:
            all_errs += check_exercise_shape(c, ex)
        all_ex += exs

    if all_errs:
        print('مشاكل المحتوى: %d' % len(all_errs))
        for e in all_errs[:80]:
            print(' -', e)
    else:
        print('بنية المحتوى سليمة ✓')

    tmp = '/tmp/bh_exercises.json'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(all_ex, f, ensure_ascii=False)
    node = os.environ.get('NODE', 'node')
    script = os.path.join(ROOT, 'tools', 'check_exercises.js')
    r = subprocess.run([node, script, tmp], capture_output=True, text=True)
    print(r.stdout.strip())
    if r.stderr.strip():
        print('stderr:', r.stderr.strip()[:800])
    ok = (not all_errs) and r.returncode == 0
    print('النتيجة:', 'كل حاجة سليمة ✓' if ok else 'فيه حاجات محتاجة تصليح')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
