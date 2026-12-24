// Kiểm tra máy chủ qua HTTP. Mặc định tự mở bản Node + SQLite trong bộ nhớ tạm.
// Thử bản Cloudflare: chạy npm run thu-cloudflare rồi THU_DIA_CHI=http://localhost:8787 npm run kiem-tra
// (tệp .dev.vars đặt MAT_KHAU_GIAO_VIEN và KHOA_BI_MAT như hai hằng bên dưới, cơ sở dữ liệu còn trống)
import test, { before, after } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync, readdirSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { taoMayChu, saoLuu } from '../src/may-chu-node.js';
import { moSqlite } from '../src/csdl-sqlite.js';

const MAT_KHAU = 'mat-khau-de-thu', BI_MAT = 'bi-mat-de-thu-0123456789-0123456789', NGUON = 'https://ntb866-ux.github.io';
const A = '01-di-chuyen/01-tien-toi-o-dich', B = '01-di-chuyen/02-re-toi-o-dich';
let goc = process.env.THU_DIA_CHI, mayChu, db, thuMuc;

before(async () => {
  if (goc) return;
  thuMuc = mkdtempSync(join(tmpdir(), 'sra-'));
  db = moSqlite(join(thuMuc, 'thu.db'));
  mayChu = taoMayChu(db, { matKhauGiaoVien: MAT_KHAU, khoaBiMat: BI_MAT, nguon: [NGUON] }, false);
  await new Promise((xong) => mayChu.listen(0, '127.0.0.1', xong));
  goc = 'http://127.0.0.1:' + mayChu.address().port;
});
after(() => { if (mayChu) { mayChu.close(); mayChu.closeAllConnections(); db.dong(); rmSync(thuMuc, { recursive: true }); } });

async function goi(phuong, duong, token, than) {
  let r = await fetch(goc + '/api' + duong, { method: phuong, headers: { origin: NGUON, ...(token ? { authorization: 'Bearer ' + token } : {}) }, body: than && JSON.stringify(than) });
  return { ma: r.status, dau: r.headers, ...(await r.json()) };
}

test('trọn một vòng: giáo viên tạo lớp, học sinh vào, lưu bài, đổi máy, giáo viên xem', async () => {
  assert.equal((await goi('GET', '/khoe')).khoe, true);

  // Giáo viên
  assert.deepEqual([(await goi('GET', '/gv/lop')).ma, (await goi('POST', '/gv/vao', null, { matKhau: 'sai' })).loi], [401, 'sai-mat-khau']);
  let gv = (await goi('POST', '/gv/vao', null, { matKhau: MAT_KHAU })).token;
  let lop = (await goi('POST', '/gv/lop', gv, { ten: '6A1' })).lop;
  assert.match(lop.ma, /^[A-HJKMNP-Z2-9]{6}$/);
  assert.equal((await goi('POST', '/gv/lop', gv, { ten: '6a.1' })).loi, 'trung-ten');

  // Học sinh vào lớp
  let vao = (them) => goi('POST', '/vao-lop', null, { ma: ' ' + lop.ma.toLowerCase() + ' ', bietDanh: 'Sóc  Nâu', pin: '1234', ...them });
  assert.equal((await vao({ ma: 'ZZZZZZ' })).loi, 'khong-co-lop');
  assert.equal((await vao({ pin: '12' })).loi, 'sai-dang-pin');
  assert.equal((await vao()).loi, 'chua-co-em');
  let em = await vao({ taoMoi: true });
  assert.deepEqual([em.ma, em.bietDanh, em.lop, em.moi], [200, 'Sóc Nâu', '6A1', true]);
  assert.equal((await vao({ pin: '9999' })).loi, 'sai-pin');
  let may2 = await vao({ bietDanh: 'sóc nâu' });
  assert.deepEqual([may2.id, may2.moi], [em.id, false]);

  // Lưu bài từ hai máy: giữ kết quả tốt nhất, chương trình mới nhất
  assert.equal((await goi('GET', '/em/bai')).ma, 401);
  assert.equal((await goi('GET', '/em/bai', gv)).ma, 401);
  assert.equal((await goi('GET', '/gv/lop', em.token)).ma, 401);
  await goi('POST', '/em/bai', em.token, { bai: [{ id: A, banGhi: { sao: 2, saoDat: [true, true, false], soLanChay: 3, robotDaXong: ['a'] }, ma: '<xml>1</xml>', xe: { kieu: 'tu', xe: { banh: 'to' } } }, { id: B, banGhi: {}, ma: '<xml/>' }] });
  await goi('POST', '/em/bai', may2.token, { bai: [{ id: A, banGhi: { sao: 1, saoDat: [true, false, true], soLanChay: 9, robotDaXong: ['b'], la: '<b>' }, ma: '<xml>2</xml>' }] });
  let ve = await goi('GET', '/em/bai', em.token);
  assert.deepEqual(ve.bai.map((b) => b.id).sort(), [A, B]);
  let a = ve.bai.find((b) => b.id == A);
  assert.deepEqual(a.banGhi, { sao: 2, soLanChay: 9, goiYDaXem: 0, saoDat: [true, true, true], robotDaXong: ['a', 'b'] });
  assert.equal(a.ma, '<xml>2</xml>');
  assert.equal(a.xe.xe.banh, 'to');
  let cuoi = ve.bai.at(-1);
  assert.equal((await goi('GET', '/em/bai?tu=' + cuoi.capNhat + '&sau=' + encodeURIComponent(cuoi.id), em.token)).bai.length, 0);

  // Dữ liệu sai hoặc quá lớn
  assert.equal((await goi('POST', '/em/bai', em.token, { bai: [{ id: '../x', banGhi: {} }] })).ma, 400);
  assert.deepEqual((await goi('POST', '/em/bai', em.token, { bai: [{ id: B, banGhi: {}, ma: 'x'.repeat(200001) }] })).tuChoi, [B]);

  // Giáo viên xem
  let xem = await goi('GET', '/gv/lop/' + lop.id, gv);
  assert.deepEqual(xem.em, [{ id: em.id, bietDanh: 'Sóc Nâu' }]);
  assert.equal(xem.bai.length, 2);
  assert.equal(xem.bai[0].ma, undefined);
  let lam = await goi('GET', '/gv/em/' + em.id + '/bai?bai=' + encodeURIComponent(A), gv);
  assert.deepEqual([lam.bietDanh, lam.lop, lam.xe.kieu], ['Sóc Nâu', '6A1', 'tu']);

  // Khóa lớp: em mới không vào được, em cũ vẫn vào
  await goi('POST', '/gv/lop/' + lop.id, gv, { moCua: false });
  assert.equal((await vao({ bietDanh: 'Mèo', taoMoi: true })).loi, 'lop-da-khoa');
  assert.equal((await vao()).ma, 200);

  // Rời máy, đặt lại PIN thì phiên cũ hết dùng được
  await goi('POST', '/roi', may2.token);
  assert.equal((await goi('GET', '/em/bai', may2.token)).ma, 401);
  let pin = (await goi('POST', '/gv/em/' + em.id + '/pin', gv)).pin;
  assert.equal((await goi('GET', '/em/bai', em.token)).ma, 401);
  assert.equal((await vao({ pin })).ma, 200);

  // Dò PIN thì bị chặn, kể cả khi sau đó nhập đúng
  for (let i = 0; i < 8; i++) assert.equal((await vao({ pin: '00000' })).loi, 'sai-pin');
  assert.equal((await vao({ pin })).ma, 429);

  // Xóa lớp thì xóa hết
  await goi('DELETE', '/gv/lop/' + lop.id, gv);
  assert.equal((await goi('GET', '/gv/em/' + em.id + '/bai?bai=' + encodeURIComponent(A), gv)).ma, 404);
  assert.equal((await vao({ pin })).loi, 'khong-co-lop');
});

test('đọc theo trang đủ bài, không trùng', async () => {
  let gv = (await goi('POST', '/gv/vao', null, { matKhau: MAT_KHAU })).token;
  let lop = (await goi('POST', '/gv/lop', gv, { ten: 'Trang' })).lop;
  let em = await goi('POST', '/vao-lop', null, { ma: lop.ma, bietDanh: 'X', pin: '1234', taoMoi: true });
  let tat = Array.from({ length: 50 }, (_, i) => 'thu/bai-' + String(i).padStart(2, '0'));
  for (let i = 0; i < 50; i += 10) await goi('POST', '/em/bai', em.token, { bai: tat.slice(i, i + 10).map((id) => ({ id, banGhi: { sao: 1 }, ma: '' })) });
  let thay = [], tu = 0, sau = '', con = true;
  while (con) {
    let r = await goi('GET', '/em/bai?tu=' + tu + '&sau=' + encodeURIComponent(sau), em.token);
    r.bai.forEach((b) => { thay.push(b.id); tu = b.capNhat; sau = b.id; });
    con = r.con;
  }
  assert.deepEqual(thay.sort(), tat);
  await goi('DELETE', '/gv/lop/' + lop.id, gv);
});

test('chỉ trang web của mình được gọi từ trình duyệt', async () => {
  let r = await fetch(goc + '/api/khoe', { method: 'OPTIONS', headers: { origin: NGUON } });
  assert.deepEqual([r.status, r.headers.get('access-control-allow-origin')], [204, NGUON]);
  r = await fetch(goc + '/api/khoe', { headers: { origin: 'https://la.example' } });
  assert.equal(r.headers.get('access-control-allow-origin'), null);
});

test('sao lưu ra tệp mở được', { skip: !!process.env.THU_DIA_CHI }, async () => {
  let tm = join(thuMuc, 'sao-luu');
  saoLuu(db, tm);
  let ban = moSqlite(join(tm, readdirSync(tm)[0]));
  assert.equal((await ban.mot('SELECT COUNT(*) AS n FROM lop')).n, 0);
  ban.dong();
});
