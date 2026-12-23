# Beshoy Hosny for Programming — منصة البرمجة

منصة تعليم برمجة بالعربي (RTL)، سوداء وذهبية. الموقع استاتيكي بالكامل:
مولّد بايثون بيبني صفحات HTML من ملفات المحتوى، وبعدها الموقع بينشر على Vercel.

## التشغيل السريع
```bash
cd src
python3 build.py          # بيبني الموقع في ../site
cd ..
python3 deploy_preview.py # نشر معاينة (preview) على Vercel
python3 deploy.py         # نشر production — ممنوع من غير موافقة بيشوي
```

## المحتوى
- `src/content_a.py … content_d.py` — دروس كورس HTML (٢٨ درس) + الكويزات.
- `src/exercises.py` — تمرين تصحيح آلي لكل درس.
- `src/challenges_data.py` — التحديات واختباراتها.
- `src/courses_data.py` + `courses_page.py` — صفحات تعريف الكورسات.
- `src/library_*.py`، `src/roadmap_*.py`، `src/projects_*.py` — المكتبة والمسار والمشاريع.
- `src/app.js` + `src/auth.js` — سلوك الصفحات وطبقة الحساب/التقدم (Supabase أو محلي).
- `src/supabase_schema.sql` — جداول قاعدة البيانات وسياساتها.

اقرا `HANDOFF.md` قبل ما تكمّل.
