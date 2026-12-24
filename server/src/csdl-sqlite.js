// Cơ sở dữ liệu SQLite trong một tệp, dùng khi chạy máy chủ bằng Node. Cùng bốn hàm với csdl-d1.js.
import { DatabaseSync } from 'node:sqlite';
import { readdirSync, readFileSync } from 'node:fs';

const THU_MUC = new URL('../migrations/', import.meta.url);

export function moSqlite(tep) {
  const db = new DatabaseSync(tep);
  db.exec('PRAGMA journal_mode = WAL; PRAGMA synchronous = NORMAL; PRAGMA busy_timeout = 5000; PRAGMA foreign_keys = ON');

  // Ghi vào đúng bảng d1_migrations mà wrangler dùng, nên dữ liệu chép từ D1 về không bị tạo bảng lại
  db.exec('CREATE TABLE IF NOT EXISTS d1_migrations (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE, applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL)');
  let daCo = new Set(db.prepare('SELECT name FROM d1_migrations').all().map((r) => r.name));
  for (let ten of readdirSync(THU_MUC).filter((t) => t.endsWith('.sql')).sort()) {
    if (daCo.has(ten)) continue;
    giaoDich(() => {
      db.exec(readFileSync(new URL(ten, THU_MUC), 'utf8'));
      db.prepare('INSERT INTO d1_migrations (name) VALUES (?)').run(ten);
    });
  }

  function giaoDich(ham) {
    db.exec('BEGIN IMMEDIATE');
    try { ham(); db.exec('COMMIT'); } catch (e) { db.exec('ROLLBACK'); throw e; }
  }
  const nhoLenh = new Map();
  function lenh(sql) {
    if (!nhoLenh.has(sql)) nhoLenh.set(sql, db.prepare(sql));
    return nhoLenh.get(sql);
  }
  return {
    mot: async (sql, ...p) => lenh(sql).get(...p) || null,
    nhieu: async (sql, ...p) => lenh(sql).all(...p),
    chay: async (sql, ...p) => Number(lenh(sql).run(...p).changes),
    nhom: async (ds) => giaoDich(() => ds.forEach(([sql, ...p]) => lenh(sql).run(...p))),
    saoLuu: (toi) => db.prepare('VACUUM INTO ?').run(toi),
    dong: () => db.close(),
  };
}
