# -*- coding: utf-8 -*-
"""مكتبة مشاريع صغيرة جاهزة (HTML)."""

PROJECTS = [
 {
  "slug": "profile-card",
  "title": "بطاقة تعريف شخصية",
  "level": "مبتدئ",
  "min": 15,
  "goal": "كارت فيه صورتك واسمك ووصف قصير ولينكات حسابا��ك، جاهز تحطه في أي صفحة.",
  "steps": [
   "اعمل ملف `card.html`، واكتب الهيكل الأساسي.",
   "حط الصورة والاسم في `div` اسمه `card`.",
   "ضيف الوصف في `p`، واللينكات في `ul`.",
   "افتح الملف في المتصفح، وصلّح أي صورة مش ظاهرة."
  ],
  "code": "<!DOCTYPE html>\n<html lang=\"ar\" dir=\"rtl\">\n<head>\n  <meta charset=\"utf-8\">\n  <title>بطاقتي</title>\n</head>\n<body>\n  <div class=\"card\">\n    <img src=\"me.jpg\" alt=\"صورتي\" width=\"120\" height=\"120\">\n    <h2>بيشوي حسني</h2>\n    <p>مطور ويب، بشرح البرمجة بالعربي.</p>\n    <ul>\n      <li><a href=\"https://github.com/\">GitHub</a></li>\n      <li><a href=\"mailto:you@example.com\">الإيميل</a></li>\n    </ul>\n  </div>\n</body>\n</html>",
  "result": "كارت بسيط في نص الصفحة، فيه صورة دايرية واسم ووصف ولينكين."
 },
 {
  "slug": "grades-table",
  "title": "جدول درجات",
  "level": "مبتدئ",
  "min": 20,
  "goal": "جدول فيه موادك ودرجاتك، برأس واضح وصف إجمالي في الآخر.",
  "steps": [
   "اعمل `table` وجواه `caption` باسم الجدول.",
   "حط `thead` فيه صف العناوين بخلايا `th`.",
   "حط `tbody` فيه صف لكل مادة بخلايا `td`.",
   "ضيف `tfoot` فيه صف الإجمالي."
  ],
  "code": "<table>\n  <caption>درجات الترم الأول</caption>\n  <thead>\n    <tr>\n      <th scope=\"col\">المادة</th>\n      <th scope=\"col\">الدرجة</th>\n    </tr>\n  </thead>\n  <tbody>\n    <tr><td>HTML</td><td>19</td></tr>\n    <tr><td>CSS</td><td>18</td></tr>\n    <tr><td>JavaScript</td><td>17</td></tr>\n  </tbody>\n  <tfoot>\n    <tr><td>الإجمالي</td><td>54 من 60</td></tr>\n  </tfoot>\n</table>",
  "result": "جدول منظم بعناوين أعمدة، وصف إجمالي في آخر الجدول."
 },
 {
  "slug": "contact-form",
  "title": "فورم تواصل",
  "level": "مبتدئ",
  "min": 25,
  "goal": "فورم فيه اسم وبريد ورسالة، كل حقل ليه ليبل وتحقق قبل الإرسال.",
  "steps": [
   "اعمل `form` وحط جواه `fieldset` و`legend`.",
   "لكل حقل: `label` بـ `for` يساوي `id` الحقل.",
   "حدد `type` الصح لكل حقل، وضيف `required`.",
   "جرّب ترسل الفورم فاضي وشوف رسالة المتصفح."
  ],
  "code": "<form action=\"#\" method=\"post\">\n  <fieldset>\n    <legend>كلّمني</legend>\n    <label for=\"n\">اسمك</label>\n    <input id=\"n\" name=\"name\" type=\"text\" required>\n\n    <label for=\"m\">بريدك</label>\n    <input id=\"m\" name=\"email\" type=\"email\" required>\n\n    <label for=\"msg\">رسالتك</label>\n    <textarea id=\"msg\" name=\"message\" rows=\"4\" required></textarea>\n\n    <button type=\"submit\">ابعت</button>\n  </fieldset>\n</form>",
  "result": "فورم مرتب، والمتصفح بيمنع الإرسال لو حقل مطلوب فاضي أو البريد غلط."
 },
 {
  "slug": "faq",
  "title": "أسئلة شائعة",
  "level": "مبتدئ",
  "min": 15,
  "goal": "قايمة أسئلة بتتفتح وتقفل من غير أي JavaScript.",
  "steps": [
   "اعمل `details` لكل سؤال.",
   "حط السؤال في `summary`، والجواب في `p`.",
   "كرر لكل سؤال، وخلي أول واحد مفتوح بـ `open`."
  ],
  "code": "<h2>أسئلة شائعة</h2>\n\n<details open>\n  <summary>الكورس مجاني؟</summary>\n  <p>أيوه، كله مجاني ومفيش أسعار.</p>\n</details>\n\n<details>\n  <summary>محتاج خبرة قبل ما أبدأ؟</summary>\n  <p>لأ، الكورس بيبدأ من الصفر خالص.</p>\n</details>",
  "result": "سؤالين، الأول مفتوح والتاني مقفول، والزائر بيدوس على العنوان يفتح ويقفل."
 },
 {
  "slug": "gallery",
  "title": "معرض صور",
  "level": "متوسط",
  "min": 20,
  "goal": "شبكة صور بتفتح الصورة كاملة لما تدوس عليها، وبتحمّل بالتدريج.",
  "steps": [
   "اعمل `div` لكل صورة، وجواه `a` بيفتح الصورة الكبيرة.",
   "حط `img` بـ `alt` وصفي و`loading=\"lazy\"`.",
   "رتب الصور في شبكة بـ CSS `grid`.",
   "ضيف `figure` و`figcaption` لو محتاج تعليق تحت كل صورة."
  ],
  "code": "<div class=\"gallery\">\n  <figure>\n    <a href=\"images/big1.jpg\">\n      <img src=\"images/small1.jpg\" alt=\"صورة من الرحلة\" loading=\"lazy\">\n    </a>\n    <figcaption>الرحلة الأولى</figcaption>\n  </figure>\n  <figure>\n    <a href=\"images/big2.jpg\">\n      <img src=\"images/small2.jpg\" alt=\"صورة من المعرض\" loading=\"lazy\">\n    </a>\n    <figcaption>المعرض</figcaption>\n  </figure>\n</div>\n\n<style>\n  .gallery { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }\n  .gallery img { width: 100%; border-radius: 12px; }\n</style>",
  "result": "شبكة صور تلات أعمدة، كل صورة ليها تعليق، والدوس عليها بيفتح النسخة الكبيرة."
 },
 {
  "slug": "landing",
  "title": "صفحة هبوط لمنتج",
  "level": "متوسط",
  "min": 30,
  "goal": "صفحة من قسم واحد: عنوان قوي، مميزات، وزرار شراء.",
  "steps": [
   "ابدأ بـ `header` فيه الاسم، وبعده `main`.",
   "حط `h1` فيه وعد واضح للزائر، وتحته فقرة قصيرة.",
   "اعمل `ul` بثلاث مميزات، وكل واحدة في `li`.",
   "اقفل بـ `a` بشكل زرار، وبعده `footer` فيه الحقوق."
  ],
  "code": "<header>\n  <b>كتابي</b>\n</header>\n\n<main>\n  <h1>اتعلم HTML في أسبوع</h1>\n  <p>شرح مبسط بالعربي، وكود جاهز تجربه بنفسك.</p>\n\n  <ul>\n    <li>٢٨ درس قصير</li>\n    <li>كود جاهز للنسخ</li>\n    <li>شهادة في الآخر</li>\n  </ul>\n\n  <a class=\"btn\" href=\"#\">ابدأ دلوقتي</a>\n</main>\n\n<footer>\n  <p>© 2026 بيشوي حسني</p>\n</footer>",
  "result": "صفحة قصيرة فيها وعد واضح ومميزات وزرار، بدون أي حاجة زيادة تشتت الزائر."
 },
]
