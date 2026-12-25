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
CREATE TABLE customers (
  id   INTEGER PRIMARY KEY,
  name TEXT NOT NULL
);
INSERT INTO customers (id, name) VALUES
  (1, 'شركة النور'), (2, 'مؤسسة الأمل'), (3, 'متجر السلام');
CREATE TABLE orders (
  id          INTEGER PRIMARY KEY,
  customer_id INTEGER,
  total       NUMERIC(10,2) NOT NULL
);
INSERT INTO orders (id, customer_id, total) VALUES
  (1, 1, 500.00), (2, 1, 250.50), (3, 2, 900.00), (4, NULL, 120.00);
CREATE TABLE products (
  id    INTEGER PRIMARY KEY,
  name  TEXT NOT NULL,
  price NUMERIC(10,2) NOT NULL
);
INSERT INTO products (id, name, price) VALUES
  (1, 'كورس HTML', 199.5), (2, 'كورس CSS', 249.99), (3, 'كورس SQL', 299);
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
    6: {
        'task': 'هات اسم كل منتج وسعره مقرّب لخانتين عشريتين (اسم المنتج الأول).',
        'solution': 'SELECT name, ROUND(price, 2) AS price FROM products ORDER BY id;',
        'expect': [['كورس HTML', 199.5], ['كورس CSS', 249.99], ['كورس SQL', 299.0]],
        'hint': 'ROUND(price, 2) وسمّي العمود بـAS price.',
        'starter': 'SELECT name, price * 2 AS price FROM products ORDER BY id;',
    },
    7: {
        'task': 'هات اسم كل طالب مش معاه مدينة (العمود الفاضي).',
        'solution': 'SELECT name FROM students WHERE city IS NULL;',
        'expect': [['علي محمود']],
        'hint': 'المقارنة العادية مع NULL مش شغالة — استخدم IS NULL.',
        'starter': 'SELECT name FROM students WHERE city = NULL;',
    },
    8: {
        'task': "صنّف كل طالب: 'صغير' لو أقل من 20، 'متوسط' لو أقل من 28، وغير كده 'كبير'. هات الاسم والفئة بالترتيب ده.",
        'solution': "SELECT name, CASE WHEN age < 20 THEN 'صغير' WHEN age < 28 THEN 'متوسط' ELSE 'كبير' END AS cat FROM students ORDER BY id;",
        'expect': [['أحمد سمير', 'متوسط'], ['منى عبد الله', 'متوسط'], ['كريم فؤاد', 'صغير'],
                   ['سارة حسن', 'كبير'], ['علي محمود', 'كبير']],
        'hint': 'CASE WHEN … THEN … WHEN … THEN … ELSE … END وسمّيه cat.',
        'starter': "SELECT name, 'صغير' AS cat FROM students;",
    },
    9: {
        'task': 'قبل أي حذف: هات كل الصفوف اللي هتتأثر لو مسحنا الطلاب اللي سنهم أكبر من 30 (كل الأعمدة).',
        'solution': 'SELECT * FROM students WHERE age > 30;',
        'expect': [[5, 'علي محمود', None, 31, '2026-03-15']],
        'hint': 'نفس شرط الحذف بالظبط، لكن في SELECT.',
        'starter': 'SELECT * FROM students;',
    },
    10: {
        'task': 'هات كل المدن المختلفة اللي عندنا فيها طلاب، من غير الفراغات، مرتبة أبجديًا.',
        'solution': 'SELECT DISTINCT city FROM students WHERE city IS NOT NULL ORDER BY city;',
        'expect': [['أسوان'] if False else ['الإسكندرية'], ['الجيزة'], ['القاهرة']],
        'hint': 'DISTINCT على city، ومعاها WHERE city IS NOT NULL وORDER BY city.',
        'starter': 'SELECT city FROM students;',
    },
    11: {
        'task': 'هات عدد الطلاب الكلي ومتوسط أعمارهم مقرّب لخانة عشرية واحدة (العمودين باسم total و avg_age).',
        'solution': 'SELECT COUNT(*) AS total, ROUND(AVG(age), 1) AS avg_age FROM students;',
        'expect': [[5, 25.0]],
        'hint': 'COUNT(*) و ROUND(AVG(age), 1) مع أسماء بديلة.',
        'starter': 'SELECT COUNT(*) AS total, MIN(age) AS avg_age FROM students;',
    },
    12: {
        'task': "هات عدد الطلاب في كل مدينة من المدينتين القاهرة والجيزة بس، مرتب بالعدد تنازليًا (المدينة والعدد باسم n).",
        'solution': "SELECT city, COUNT(*) AS n FROM students WHERE city IN ('القاهرة', 'الجيزة') GROUP BY city ORDER BY n DESC, city;",
        'expect': [['القاهرة', 2], ['الجيزة', 1]],
        'hint': "WHERE city IN (...) ثم GROUP BY city ثم ORDER BY n DESC.",
        'starter': "SELECT city, COUNT(*) AS n FROM students GROUP BY city;",
    },
    13: {
        'task': 'هات المدن اللي فيها أكتر من طالب واحد، مع عدد الطلاب في كل واحدة (اسم العمود n).',
        'solution': 'SELECT city, COUNT(*) AS n FROM students GROUP BY city HAVING COUNT(*) > 1;',
        'expect': [['القاهرة', 2]],
        'hint': 'الفلترة على عدد المجموعة بتحصل في HAVING مش WHERE.',
        'starter': 'SELECT city, COUNT(*) AS n FROM students WHERE COUNT(*) > 1 GROUP BY city;',
    },
    14: {
        'task': 'هات عدد الطلاب الكلي، وعدد الطلاب اللي سنهم ٢٥ أو أكتر في عمود اسمه older.',
        'solution': 'SELECT COUNT(*) AS total, COUNT(*) FILTER (WHERE age >= 25) AS older FROM students;',
        'expect': [[5, 3]],
        'hint': 'COUNT(*) FILTER (WHERE age >= 25).',
        'starter': 'SELECT COUNT(*) AS total, COUNT(*) AS older FROM students;',
    },
    15: {
        'task': 'هات اسم كل عميل مع رقم الطلب بتاعه (name و order_id)، مرتب بالاسم.',
        'solution': 'SELECT c.name, o.id AS order_id FROM customers c JOIN orders o ON o.customer_id = c.id ORDER BY c.name, o.id;',
        'expect': [['شركة النور', 1], ['شركة النور', 2], ['مؤسسة الأمل', 3]],
        'hint': 'JOIN orders o ON o.customer_id = c.id',
        'starter': 'SELECT c.name, o.id AS order_id FROM customers c JOIN orders o ON 1 = 1 ORDER BY c.name, o.id;',
    },
    16: {
        'task': 'هات اسم كل عميل وعدد طلباته (اسم العمود n)، لكل العملاء حتى اللي مش عنده طلبات، مرتب بالاسم.',
        'solution': 'SELECT c.name, COUNT(o.id) AS n FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY n DESC;',
        'expect': [['شركة النور', 2], ['مؤسسة الأمل', 1], ['متجر السلام', 0]],
        'hint': 'LEFT JOIN + COUNT(o.id) + GROUP BY',
        'starter': 'SELECT c.name, COUNT(o.id) AS n FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY n DESC;',
    },
    17: {
        'task': 'هات اسم العميل اللي معندوش أي طلب خالص.',
        'solution': 'SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.id IS NULL;',
        'expect': [['متجر السلام']],
        'hint': 'LEFT JOIN وبعدها WHERE o.id IS NULL.',
        'starter': 'SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id;',
    },
    18: {
        'task': 'هات إجمالي مشتريات كل عميل (اسم العميل وعمود total_spent)، للعملاء اللي عندهم طلبات بس، مرتب من الأعلى للأقل.',
        'solution': 'SELECT c.name, SUM(o.total) AS total_spent FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY total_spent DESC;',
        'expect': [['مؤسسة الأمل', 900.0], ['شركة النور', 750.5]],
        'hint': 'SUM(o.total) مع GROUP BY والترتيب على total_spent DESC.',
        'starter': 'SELECT c.name, SUM(o.total) AS total_spent FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY total_spent ASC;',
    },
    19: {
        'task': "هات كل الأسماء من جدول students ومن جدول customers في عمود واحد اسمه name، من غير تكرار، مرتبة أبجديًا.",
        'solution': 'SELECT name FROM students UNION SELECT name FROM customers;',
        'expect': [['أحمد سمير'], ['سارة حسن'], ['شركة النور'], ['علي محمود'], ['كريم فؤاد'], ['مؤسسة الأمل'], ['متجر السلام'], ['منى عبد الله']],
        'unordered': True,
        'hint': 'SELECT name FROM students UNION SELECT name FROM customers; (الترتيب مش مهم هنا)',
        'starter': 'SELECT name FROM students;',
    },
    20: {
        'task': 'هات اسم ورقم كل طلب إجماليه أكبر من متوسط إجمالي الطلبات (اسم العميل وعمود total).',
        'solution': 'SELECT c.name, o.total FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.total > (SELECT AVG(total) FROM orders) ORDER BY o.total DESC;',
        'expect': [['مؤسسة الأمل', 900.0], ['شركة النور', 500.0]],
        'hint': 'WHERE o.total > (SELECT AVG(total) FROM orders)',
        'starter': 'SELECT c.name, o.total FROM orders o JOIN customers c ON c.id = o.customer_id;',
    },
    21: {
        'task': 'هات اسم كل عميل عنده طلب واحد على الأقل (من غير تكرار).',
        'solution': 'SELECT c.name FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id);',
        'unordered': True,
        'expect': [['شركة النور'], ['مؤسسة الأمل']],
        'hint': 'EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id)',
        'starter': 'SELECT c.name FROM customers c;',
    },
    22: {
        'task': 'هات اسم كل عميل ومجموع مشترياته في عمود spent، باستخدام WITH، للعملاء اللي مجموعهم أكبر من 600.',
        'solution': 'WITH t AS (SELECT customer_id, SUM(total) AS spent FROM orders GROUP BY customer_id) SELECT c.name, t.spent FROM customers c JOIN t ON t.customer_id = c.id WHERE t.spent > 600;',
        'unordered': True,
        'expect': [['شركة النور', 750.5], ['مؤسسة الأمل', 900.0]],
        'hint': 'WITH t AS (…GROUP BY customer_id…) ثم JOIN و WHERE على spent.',
        'starter': 'SELECT c.name, MIN(o.total) AS spent FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name;',
    },
    23: {
        'task': 'اكتب استعلام يرجّع كل العملاء ومجموع مشترياتهم (spent) — حتى اللي مش عنده طلبات (المجموع 0) — باستخدام LEFT JOIN.',
        'solution': 'SELECT c.name, COALESCE(SUM(o.total), 0) AS spent FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY spent DESC;',
        'expect': [['مؤسسة الأمل', 900.0], ['شركة النور', 750.5], ['متجر السلام', 0.0]],
        'hint': 'COALESCE(SUM(o.total), 0) مع LEFT JOIN.',
        'starter': 'SELECT c.name, SUM(o.total) AS spent FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY spent DESC;',
    },
    24: {
        'task': 'صمّم جدول order_items يربط الطلبات بالمنتجات: order_id و product_id (مفاتيح أجنبية)، وquantity لازم تكون أكبر من صفر. المفتاح الأساسي مركّب من (order_id, product_id).',
        'starter': 'CREATE TABLE order_items (\n  order_id   INTEGER,\n  product_id INTEGER,\n  quantity   INTEGER\n);',
        'checks': {
            'reject': [
                "INSERT INTO order_items (order_id, product_id, quantity) VALUES (1, 1, 0);",
                "INSERT INTO order_items (order_id, product_id, quantity) VALUES (1, 1, 2); INSERT INTO order_items (order_id, product_id, quantity) VALUES (1, 1, 3);",
            ],
            'accept': [
                "INSERT INTO order_items (order_id, product_id, quantity) VALUES (1, 1, 2);",
            ],
        },
        'hint': 'PRIMARY KEY (order_id, product_id) و CHECK (quantity > 0).',
        'ref': 'CREATE TABLE order_items (order_id INTEGER, product_id INTEGER, quantity INTEGER NOT NULL CHECK (quantity > 0), PRIMARY KEY (order_id, product_id));',
    },
    25: {
        'task': 'صمّم جدول products لجدول منتجات: id مفتاح أساسي، name إجباري ومايتكررش، price رقم عشري مش سالب، stock عدد صحيح افتراضي 0 ومش سالب.',
        'starter': 'CREATE TABLE products (\n  id INTEGER PRIMARY KEY\n);',
        'checks': {
            'reject': [
                "INSERT INTO products (id, name, price, stock) VALUES (1, 'كورس', -5, 0);",
                "INSERT INTO products (id, name, price, stock) VALUES (1, 'كورس', 10, -1);",
                "INSERT INTO products (id, price, stock) VALUES (1, 10, 0);",
                "INSERT INTO products (id, name, price, stock) VALUES (1, 'كورس', 10, 0); INSERT INTO products (id, name, price, stock) VALUES (2, 'كورس', 10, 0);",
            ],
            'accept': [
                "INSERT INTO products (id, name, price) VALUES (1, 'كورس', 10);",
            ],
        },
        'hint': 'NOT NULL و UNIQUE على name، CHECK على price و stock، و DEFAULT 0 للـstock.',
        'ref': 'CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, price NUMERIC NOT NULL CHECK (price >= 0), stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0));',
    },
    26: {
        'task': 'صمّم جدولين: customers (id مفتاح أساسي، name إجباري) وorders (id مفتاح أساسي، customer_id مفتاح أجنبي إجباري بيشاور على customers.id).',
        'starter': 'CREATE TABLE customers (\n  id INTEGER PRIMARY KEY,\n  name TEXT\n);\nCREATE TABLE orders (\n  id INTEGER PRIMARY KEY,\n  customer_id INTEGER\n);',
        'checks': {
            'reject': [
                "INSERT INTO orders (id) VALUES (1);",
                "INSERT INTO orders (id, customer_id) VALUES (2, 99);",
            ],
            'accept': [
                "INSERT INTO customers (id, name) VALUES (9, 'عميل'); INSERT INTO orders (id, customer_id) VALUES (1, 9);",
            ],
        },
        'hint': 'customer_id INTEGER NOT NULL REFERENCES customers(id).',
        'ref': 'CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL); CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(id));',
    },
    28: {
        'task': "صمّم جدول orders بحالة إجبارية واحدة من ('new','paid') ووقت دفع paid_at، وبقيد إن أي حالة غير new لازم يكون معاها paid_at.",
        'starter': 'CREATE TABLE orders (\n  id INTEGER PRIMARY KEY,\n  status TEXT,\n  paid_at TEXT\n);',
        'checks': {
            'reject': [
                "INSERT INTO orders (id, status) VALUES (1, 'paid');",
                "INSERT INTO orders (id, status) VALUES (2, 'cancelled');",
            ],
            'accept': [
                "INSERT INTO orders (id, status) VALUES (3, 'new');",
                "INSERT INTO orders (id, status, paid_at) VALUES (4, 'paid', '2026-01-01');",
            ],
        },
        'hint': "CHECK (status IN ('new','paid')) و CHECK (status = 'new' OR paid_at IS NOT NULL).",
        'ref': "CREATE TABLE orders (id INTEGER PRIMARY KEY, status TEXT NOT NULL CHECK (status IN ('new','paid')), paid_at TEXT, CHECK (status = 'new' OR paid_at IS NOT NULL));",
    },
    37: {
        'task': 'هات اسم كل طالب ومدينته ورقمه داخل مدينته مرتب بالسن من الأكبر (عمود اسمه rn)، مرتب بالمدينة ثم rn.',
        'solution': 'SELECT name, city, ROW_NUMBER() OVER (PARTITION BY city ORDER BY age DESC) AS rn FROM students WHERE city IS NOT NULL ORDER BY city, rn;',
        'expect': [['منى عبد الله', 'الإسكندرية', 1], ['كريم فؤاد', 'الجيزة', 1], ['سارة حسن', 'القاهرة', 1], ['أحمد سمير', 'القاهرة', 2]],
        'hint': 'ROW_NUMBER() OVER (PARTITION BY city ORDER BY age DESC) AS rn',
        'starter': 'SELECT name, city, 1 AS rn FROM students WHERE city IS NOT NULL ORDER BY city, rn;',
    },
    39: {
        'task': 'تقرير إجمالي المشتريات: هات اسم كل عميل وعدد طلباته (orders_count) وإجمالي مشترياته (revenue)، لكل العملاء حتى اللي مشتروش، مرتب بالإيراد من الأعلى للأقل (الفاضي في الآخر).',
        'solution': 'SELECT c.name, COUNT(o.id) AS orders_count, COALESCE(SUM(o.total), 0) AS revenue FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY revenue DESC;',
        'expect': [['مؤسسة الأمل', 1, 900.0], ['شركة النور', 2, 750.5], ['متجر السلام', 0, 0.0]],
        'hint': 'LEFT JOIN + COUNT(o.id) + COALESCE(SUM(o.total), 0) + ORDER BY revenue DESC.',
        'starter': 'SELECT c.name, COUNT(o.id) AS orders_count, SUM(o.total) AS revenue FROM customers c JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name ORDER BY revenue DESC;',
    },
}
