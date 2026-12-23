# Worker بوتات المنصة (١١ و٧)

`bh-bots.js` — Worker واحد بيخدم البوتين:
- `POST /ask/lesson` — بوت «اسأل عن الدرس» (١١): يشرح نقطة في درس.
- `POST /ask/code` — بوت «اسأل عن كودك» (٧): يقرا كود الطالب ويقول الغلط.

مستقل تمامًا عن `tbc-bot` (بوت بنك الأسئلة) — مش بيلمسه.

**الخطوات عند النشر:**
1. من داشبورد Cloudflare: Workers & Pages ← Create application ← Worker ← اسم `bh-bots`.
2. الصق الكود، وبعدين من Settings ← Bindings ضيف Workers AI binding بالاسم `AI`.
3. انشر، واختبر `POST /ask/lesson` من صفحة الاختبار.
4. بعدها أوصّل الصفحات على المنصة بالـ URL الجديد.
