// Nhập dữ liệu xuất từ Cloudflare D1 (tệp .sql) vào tệp SQLite mới cho máy chủ chạy bằng Node.
// Chạy: node src/nhap-du-lieu.js <tệp .sql> [thư mục dữ liệu]   (xem docs/may-chu.md)
import { DatabaseSync } from 'node:sqlite';
import { existsSync, mkdirSync, readFileSync, rmSync } from 'node:fs';
import { join } from 'node:path';

const [, , tepSql, duLieu = process.env.DU_LIEU || 'du-lieu'] = process.argv;
if (!tepSql) { console.error('Thiếu tệp .sql'); process.exit(1); }
const dich = join(duLieu, 'san-robot-ao.db');
if (existsSync(dich)) { console.error('Đã có ' + dich + '. Dừng máy chủ và dời tệp này đi chỗ khác trước (kèm tệp -wal, -shm nếu có).'); process.exit(1); }
mkdirSync(duLieu, { recursive: true });

const db = new DatabaseSync(dich, { enableForeignKeyConstraints: false });
try {
  db.exec('BEGIN');
  db.exec(readFileSync(tepSql, 'utf8'));
  db.exec('COMMIT');
  if (db.prepare('PRAGMA foreign_key_check').all().length) throw new Error('Dữ liệu bị thiếu: có bài làm không thuộc em nào');
  let dem = (bang) => db.prepare('SELECT COUNT(*) AS n FROM ' + bang).get().n;
  console.log('Đã nhập ' + dem('lop') + ' lớp, ' + dem('hoc_sinh') + ' học sinh, ' + dem('bai_lam') + ' bài làm vào ' + dich);
  db.close();
} catch (e) {
  db.close();
  rmSync(dich, { force: true });
  console.error('Nhập hỏng, chưa ghi gì:', e.message);
  process.exit(1);
}
