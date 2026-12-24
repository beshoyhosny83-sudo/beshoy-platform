# HANDOFF — منصة بيشوي حسني فور بروجرامينج

آخر تحديث: ٢٤ ديسمبر ٢٠٢٦، ١٢:٤٠ ص (القاهرة).

## ١. الحالة باختصار
- **HTML:** الكورس كامل — ٢٨ درس مكتوب، كل درس فيه كويز، وكل درس فيه تمرين تصحيح آلي. **منشور على اللايف.**
- **التحديات:** ١٥ تحدي (HTML + CSS + JS) باختبارات تلقائية ونقاط. **منشور على اللايف.**
- **الشهادة المقفولة + ربط Supabase:** مبنيين ومتجربين على **preview بس**، مستنيين النشر النهائي.
- **الباقي:** المحرر الحر جوه الدرس، وكورسات CSS و JS و React و Python و C و C++ و C# — لسه.

## ٢. اللي خلص (كل حاجة متجربة فعليًا)
1. ٢٨ درس HTML بشرح كامل + كود + كويز.
2. تمرين تصحيح آلي في كل درس من الـ٢٨ (محرر + تشغيل + فحص شرط شرط + حفظ في التقدم).
3. ١٥ تحدي باختبارات (اتجربوا كلهم بحل صح وحل ناقص: ٧٦ + ٣٤ + ١٣ شرط).
4. صفحات تعريف ٧ كورسات (CSS, JS, React, Python, C, C++, C#) + SEO.
5. المكتبة (١١٣ عنصر)، المسار (٣٠ يوم)، المشاريع (٦).
6. بوتين على Cloudflare Worker: `/ask/lesson` و`/ask/code` (٢٥ سؤال/ساعة لكل IP).
7. صفحات: عن المنصة، حسابي، تسجيل الدخول، إنشاء حساب، الاختبار النهائي، التحقق من شهادة، النشرة.
8. **الشهادة المقفولة:** مش بتطلع إلا بعد إتمام دروس الكورس أو اجتياز الاختبار النهائي، ومفيش اسم ولا شهادة قبل كده.
9. **Supabase للمنصة:** مشروع منفصل (حساب 221): `bh_progress` + `bh_certificates` + `bh_profiles` + دالة `bh_leaderboard`، RLS مفعّلة، تأكيد الإيميل مقفول. متجرب بحسابين وعلى متصفحين مختلفين.

## ٣. اللي فاضل (بالترتيب المتفق عليه مع بيشوي)
1. **صندوق «جرّب بنفسك»** حر جوه صفحة الدرس (التمرين المقفول موجود؛ المطلوب محرر حر بيتحفظ على الجهاز). الفكرة جاهزة في الـhandoff ده، التنفيذ لسه.
2. **كورس CSS كامل** — ٥٢ درس بنفس معيار HTML.
3. كورس JS (٨١ درس)، React (٥٥)، Python (٣٤)، C (٤٠)، C++ (٤٤)، C# (٣٨).
4. في الآخر: نشر واحد على اللايف فيه كل حاجة — **بموافقة بيشوي بس**.

## ٤. قواعد ثابتة (من بيشوي)
- كل حاجة مجانية، مفيش أسعار، والشهادة اسمها «شهادة إتمام» وممنوع كلمة «معتمدة».
- المحتوى بتاعنا: ممنوع نسخ نص أو فيديو أو أسماء دروس من أي منصة تانية.
- الفيديوهات بتتحط بـ YouTube id بس، والخانات فاضية لحد ما بيشوي يدي اللينك.
- العربي RTL، والكود اللاتيني معزول في `dir="ltr"`، ومفيش سكرول أفقي على ٣٦٠/٣٩٠ بكسل.
- **مفيش نشر على اللايف غير بموافقته.**
- متلمسش مشروعي Supabase: `Codely` ولا `quiz` (بنك الأسئلة).
- الدقة قبل السرعة: كل كود في الدروس بيتنفذ فعليًا، وكل تمرين متجرب بحل صح وحل ناقص.

## ٥. المفاتيح والخدمات (مفيش أي سر في الريبو)
| الحاجة | فين |
| --- | --- |
| Vercel token (نشر) | ملف `.vercel-token` في `/workspace/platform` — **مش في الريبو** |
| Supabase URL + anon key | `src/supabase.json` — **مش في الريبو**؛ الشكل: `{"url":"https://<ref>.supabase.co","anon":"<anon>"}` |
| Supabase login + DB password | خزنة Instinct: «Supabase (beshoyhosny221)» و«Supabase DB — beshoy-platform» |
| GitHub token (push) | خزنة Instinct: «GitHub token — beshoy-platform push» (scope: repo) |
| Cloudflare (البوتين) | `worker/` + الرابط `https://bh-bots.beshoyhosny83.workers.dev`؛ التوكن في خزنة Instinct باسم «Cloudflare API token — instinct-worker-deploy» |
| مشروع Vercel | `beshoy-platform` · team `team_9N9wdvSD2Rl5mReiZYWYlO98` · project id `prj_w4yKiwvSLLvKYtJy6WKI6qJz2nLq` |
| مشروع Supabase | ref `pyylvoprrpdydlwntrym` · مؤسسة «Beshoy Platform» (`hrxoanwtizkprpwityvt`) · منطقة Europe |

## ٦. اللينكات
- اللايف: https://beshoy-platform-beshoyhosny83-4121.vercel.app
- آخر preview فيه الشهادة المقفولة + Supabase: https://beshoy-platform-qsaya697l-beshoyhosny83-4121.vercel.app

## ٧. إزاي تبني وتنشر
```bash
cd /workspace/platform/src && python3 build.py    # يبني ../site (٥٨ صفحة)
cd /workspace/platform && python3 deploy_preview.py # preview جديد
# deploy.py = production — ممنوع من غير موافقة بيشوي
```
- النشر بيتبعت لـVercel API (v13 deployments) بكل ملفات `site/` في الطلب الواحد، مش عن طريق git.
- **مهم:** نشرات الـpreview محمية بـVercel Authentication، فأي `curl` عليها بيرجع 302 «Protected by Vercel Authentication». لازم تتأكد منها من متصفح (cloud browser) أو من لينك production.
- بناء الموقع بيعتمد على `/workspace/mockups/style.css` كأساس للتصميم، و`src/extra.css` فوقه.

## ٨. اختبار السكيما والتقدم
`python3 supabase_test.py` بيعمل حسابين، يكتب تقدم، يتأكد إن كل طالب شايف تقدمه بس، يشوف الترتيب، ويصدر شهادة ويتحقق منها بدون أي جلسة.
- حسابات تجريبية موجودة في المشروع (بإيميلات `bh.t…@example.com` و`bh.ui.224620@example.com`) — ينفع تمسحها من Authentication في الداشبورد وقت ما تحب.
- السكيما كاملة في `src/supabase_schema.sql`، **ومهم تشغّل آخر جزء فيها (الـGRANTs)** وإلا الـREST بيرجع 403.

## ٩. رفع الكود على GitHub (الطريقة اللي اشتغلت)
الـworkspace بيمنع `git remote add` تمامًا، فالرفع بيتم عن طريق GitHub API:
1. `PUT /repos/{owner}/{repo}/contents/README.md` — أول كوميت (بيشتغل على ريبو فاضي).
2. `POST /git/blobs` لكل ملف (base64).
3. `POST /git/trees` مع `base_tree`.
4. `POST /git/commits` مع `parents`.
5. `PATCH /git/refs/heads/main` بالـsha الجديد.
التوكن من الخزنة، والريبو: `beshoyhosny83-sudo/beshoy-platform` (private).

## ١٠. هيكل البناء ومهمة أول كورس جديد
- `src/build.py` بيجمع `LESSONS = LA + LB + LC + LD` (من `content_a..d`) وبيبني كل صفحة درس على `/learn/NN.html`، والكورس الحالي ثابت في `COURSE_ID = 'html'`.
- **أول حاجة لازم تتعمل قبل كورس CSS:** تعميم البناء على كورسات متعددة — مجموعة دروس لكل كورس، ومسارات زي `/learn/css/01.html`، وسايدبار وصفحة كورس لكل واحد، مع الحفاظ على مسارات HTML الحالية زي ما هي (مفيش كسر لأي لينك شغال).
- `exercises.py` مفتاحه رقم الدرس (`EX[15]`)، فلازم يتحول لمفتاح مركّب (كورس + رقم) قبل ما تبدأ دروس CSS.
- `challenges_data.py` مستقل وجاهز لأي لغة.

## ١١. معيار الدرس (اللي اتطبّق في HTML)
كل درس: مقدمة ليه لازمة، تعريف كل مصطلح أول مرة، مثال كود بيشتغل فعلًا، «غلطة شائعة»، خلاصة، وكويز ٣ أسئلة. التمرين: brief + starter + ٣–٥ اختبارات JS بتشتغل على `doc` و`code`.
**التحقق قبل ما أي تمرين يتحسب جاهز:** حل صح بيعدّي كل الشروط + كود البداية بيفشل (اتعمل بـnode + jsdom، مثبتين في `/workspace/node_modules`).

## ١٢. حالة بنود الـ١٨ (اللي اتنفّذ)
خلص: التمارين (١)، التحديات (٥)، بوتات الأسئلة (٧/١١)، المشاريع (١٣)، صفحات SEO للكورسات (١٥)، إحصائيات الأسبوع (١٧)، النشرة (١٨)، والشهادة + Supabase.
مرفوض بقرار بيشوي: ربط ببنك الأسئلة (١٦) وتعاون المدرسين (٢٠).

## ١٣. تحديث ٢٤ ديسمبر ٢٠٢٦ (الوكيل الجديد)
- **HTML بقى ٥٠ درس** في ١٠ وحدات (خطة بيشوي). الترتيب في `HTML_UNITS` جوه `build.py`، وكل درس ليه `_n` رقم عرض مستقل عن رقم اللينك، فاللينكات القديمة `/learn/NN.html` شغالة زي ما هي.
- **محرر حر جوه صفحة الدرس** (`sandbox_block` + كود في `app.js`، بيتحفظ في localStorage بمفتاح `bh-sandbox-<course>-<lesson>`).
- **بناء متعدد الكورسات:** `COURSE_DEFS` + `READY_COURSES` (الكورس بيظهر بس لما يكون جاهز). مسارات الكورسات الجديدة: `/learn/<course>/NN.html` و`/courses/<course>.html`، وصفحة كتالوج `/courses.html`. امتحان لكل كورس على `/exam/<course>.html` (HTML القديم فضل `/exam.html`).
- **الاختبار النهائي بقى ٢٥ سؤال** بيتولّدوا من `quizbank.js` مع كل محاولة (20–30 مسموح). النجاح 70%، وعدد الأسئلة بيتسجل في `localStorage['bh-exam-<course>']` وبيظهر على الشهادة.
- **الشهادة بالتصميم المودرن** (اختيار بيشوي): ورقة بيضا + شريط ذهبي + QR حقيقي (مكتبة `src/vendor/qrcode.js`) + سطر تحقق + ختم + توقيع. تصاميم بديلة محفوظة في `design/certificate/`.
- **أداة فحص المحتوى:** `python3 tools/validate.py [course]` بتفحص بنية كل درس وكويزه، وبتشغّل كل تمرين بحل صحيح وبكود البداية (node + jsdom في `/workspace/node_modules`). كل تمرين لازم يكون فيه `solution` في ملف المحتوى.
- **حالة الكورسات:** HTML 50/50 مفحوص، CSS 17/50 (دروس ١–١٧ مفحوصة).
- **أصول ثابتة في الريبو:** `static/fonts` (Cairo + Amiri + Playfair + Great Vibes) و`static/icons`، وبتتنسخ وقت البناء.

## C# code checking (added 24 Dec 2026)
- .NET SDK 8.0.428 installed at `/workspace/dotnet` (dotnet-install.sh). If it is missing after a
  rebuild, reinstall: `curl -sSL https://dot.net/v1/dotnet-install.sh | bash -s -- --channel 8.0 --install-dir /workspace/dotnet`
- `tools/validate.py` compiles every `.cs` code block with Roslyn `csc.dll` against the
  `Microsoft.NETCore.App.Ref` reference assemblies (real compile, ~0.7s per block). If the SDK is
  absent it falls back to a structural check only. Mark a fragment block `"frag": True` to skip.
