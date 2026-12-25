#!/usr/bin/env node
/* فحص تمارين SQL بالمحرك نفسه اللي بيشتغل في المتصفح (sql.js).
   التشغيل: node tools/verify_sql_exercises.js
   بيعمل: يحمّل القاعدة التجريبية + كل تمرين، يشغّل الحل ويتأكد إنه بيدي النتيجة المتوقعة،
   ويشغّل «الحل الناقص» ويتأكد إنه مش بيديها. */
const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const initSqlJs = require(path.join(ROOT, 'site/assets/sql/sql-wasm.js'));

/* البيانات بتتولد من بايثون: python3 tools/dump_sql_exercises.py > /tmp/sql_ex.json */
const data = require(process.argv[2] || '/tmp/sql_ex.json');
const key = r => JSON.stringify(r);

function run(seed, sql) {
  const db = new SQL.Database();
  db.run(seed);
  try {
    const res = db.exec(sql);
    return { rows: res.length ? res[0].values : [], err: null };
  } catch (e) {
    return { rows: null, err: e.message };
  } finally {
    db.close();
  }
}

let SQL;
initSqlJs({ locateFile: f => path.join(ROOT, 'site/assets/sql/', f) }).then(mod => {
  SQL = mod;
  let bad = 0;
  /* تمارين الـschema: DDL على قاعدة فاضية + اختبارات القيود */
  function evalDdl(ddl, spec) {
    let problems = 0, ddlErr = null;
    const fresh = fn => {
      const db = new SQL.Database();
      try { db.run('PRAGMA foreign_keys = ON'); } catch (e) {}
      try { db.run(ddl); } catch (e) { ddlErr = e.message; db.close(); return; }
      try { fn(db); } finally { db.close(); }
    };
    (spec.reject || []).forEach(q => fresh(db => { try { db.run(q); problems++; } catch (e) {} }));
    (spec.accept || []).forEach(q => fresh(db => { try { db.run(q); } catch (e) { problems++; } }));
    return { problems, ddlErr };
  }
  for (const [lid, ex] of Object.entries(data.ex)) {
    if (ex.checks) {
      const r = evalDdl(ex.ref, ex.checks);
      if (r.ddlErr || r.problems) { console.log('✗', lid, 'schema reference fails:', r.ddlErr || r.problems); bad++; }
      const st = evalDdl(ex.st, ex.checks);
      if (!st.ddlErr && st.problems === 0) { console.log('✗', lid, 'schema starter wrongly passes'); bad++; }
      continue;
    }
    const sol = run(data.seed, ex.sol);
    if (sol.err) { console.log('✗', lid, 'solution error:', sol.err); bad++; continue; }
    let got = sol.rows, exp = ex.exp;
    if (ex.un) { got = [...got].sort((a, b) => key(a) < key(b) ? -1 : 1); exp = [...exp].sort((a, b) => key(a) < key(b) ? -1 : 1); }
    if (key(got) !== key(exp)) { console.log('✗', lid, 'solution mismatch'); bad++; }
    const st = run(data.seed, ex.st);
    if (!st.err) {
      let g2 = st.rows, e2 = ex.exp;
      if (ex.un) { g2 = [...g2].sort((a, b) => key(a) < key(b) ? -1 : 1); e2 = [...e2].sort((a, b) => key(a) < key(b) ? -1 : 1); }
      if (key(g2) === key(e2)) { console.log('✗', lid, 'starter wrongly passes'); bad++; }
    }
  }
  console.log(`تمارين: ${Object.keys(data.ex).length} | مشاكل: ${bad}`);
  process.exit(bad ? 1 : 0);
}).catch(e => { console.log('INIT FAIL', e.message); process.exit(1); });
