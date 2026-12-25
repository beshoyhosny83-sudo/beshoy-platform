# -*- coding: utf-8 -*-
"""بيانات تدريب كورس SQL: قاعدة تجريبية صغيرة + تمارين الوحدة ١.
القاعدة بتشتغل في المتصفح بمحرك SQLite (sql.js) — لهجة SQLite في الإنشاء،
والاستعلامات اللي الطالب بيكتبها هي نفس SQL القياسية اللي في الدروس.
"""

SEED_SQL = """
CREATE TABLE students (
  id        INTEGER PRIMARY KEY,
  name      TEXT NOT NULL,
  city      TEXT,
  age       INTEGER,
  joined_on TEXT
);
INSERT INTO students (id, name, city, age, joined_on) VALUES
  (1, 'أحمد سمير',    'القاهرة',    22, '2026-01-10'),
  (2, 'منى عبد الله', 'الإسكندرية', 25, '2026-02-03'),
  (3, 'كريم فؤاد',    'الجيزة',     19, '2026-02-20'),
  (4, 'سارة حسن',     'القاهرة',    28, '2026-03-01'),
  (5, 'علي محمود',    NULL,         31, '2026-03-15');
CREATE TABLE courses (
  id    INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  hours INTEGER
);
INSERT INTO courses (id, title, hours) VALUES
  (1, 'HTML', 12), (2, 'CSS', 14), (3, 'JavaScript', 20), (4, 'SQL', 16);
"""

EX = {
    1: {
        'task': 'اكتب استعلام يرجّع كل الأعمدة من جدول students.',
        'solution': 'SELECT * FROM students;',
        'expect': [
            [1, 'أحمد سمير', 'القاهرة', 22, '2026-01-10'],
            [2, 'منى عبد الله', 'الإسكندرية', 25, '2026-02-03'],
            [3, 'كريم فؤاد', 'الجيزة', 19, '2026-02-20'],
            [4, 'سارة حسن', 'القاهرة', 28, '2026-03-01'],
            [5, 'علي محمود', None, 31, '2026-03-15'],
        ],
        'hint': 'النجمة * معناها كل الأعمدة، وFROM بتحدد الجدول.',
        'starter': '-- اكتب الاستعلام هنا\n',
    },
    2: {
        'task': 'هات اسم ومدينة كل الطلاب (العمودين دول بس، بنفس الترتيب).',
        'solution': 'SELECT name, city FROM students;',
        'expect': [
            ['أحمد سمير', 'القاهرة'],
            ['منى عبد الله', 'الإسكندرية'],
            ['كريم فؤاد', 'الجيزة'],
            ['سارة حسن', 'القاهرة'],
            ['علي محمود', None],
        ],
        'hint': 'اكتب أسماء الأعمدة بعد SELECT وبينهم فاصلة.',
        'starter': 'SELECT \nFROM students;',
    },
    3: {
        'task': 'هات اسم كل طالب وعمره بالأشهر في عمود اسمه months (الاسم والعمر بالأشهر بس).',
        'solution': 'SELECT name, age * 12 AS months FROM students;',
        'expect': [
            ['أحمد سمير', 264], ['منى عبد الله', 300], ['كريم فؤاد', 228],
            ['سارة حسن', 336], ['علي محمود', 372],
        ],
        'hint': 'استخدم age * 12 واسمّي العمود بـAS months.',
        'starter': 'SELECT name, \nFROM students;',
    },
    4: {
        'task': 'هات اسم وسن كل طالب في القاهرة وسنه ٢٠ أو أكتر.',
        'solution': "SELECT name, age FROM students WHERE city = 'القاهرة' AND age >= 20;",
        'expect': [['أحمد سمير', 22], ['سارة حسن', 28]],
        'hint': "شرطين: city = 'القاهرة' و age >= 20، بينهم AND.",
        'starter': 'SELECT name, age FROM students\nWHERE ;',
    },
    5: {
        'task': 'هات اسم وسن الطالبين الأكبر سنًا (من الأكبر للأصغر).',
        'solution': 'SELECT name, age FROM students ORDER BY age DESC LIMIT 2;',
        'expect': [['علي محمود', 31], ['سارة حسن', 28]],
        'hint': 'ORDER BY age DESC ثم LIMIT 2.',
        'starter': 'SELECT name, age FROM students\nORDER BY ;',
    },
}
