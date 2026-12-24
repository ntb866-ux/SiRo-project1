// Sân Robot Ảo – phần xử lí của máy chủ. Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Tệp này không biết mình chạy ở đâu: chỉ dùng Request, Response và Web Crypto (có cả ở Cloudflare
// Workers lẫn Node), còn cơ sở dữ liệu đi qua csdl-d1.js hoặc csdl-sqlite.js. Nhờ vậy chuyển máy chủ
// không phải sửa phần này. Danh sách đường dẫn: docs/may-chu.md.
//
// cauHinh: { matKhauGiaoVien, khoaBiMat, nguon: ['https://…'], ip }
import KQ from '../../public/san-robot-ao/core/ket-qua.js';

const PHUT = 60000, NGAY = 24 * 60 * PHUT;
const HAN_HOC_SINH = 120 * NGAY, HAN_GIAO_VIEN = 7 * NGAY;
const TOI_DA = { than: 2000000, ma: 200000, xe: 30000, banGhi: 8000, baiMoiLan: 10, emMoiLop: 70, baiMoiEm: 400, lop: 100 };
const TRANG_EM = 20, TRANG_LOP = 500;
const CHU_MA = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';   // bỏ I, L, O, 0, 1 cho khỏi đọc nhầm

class Loi extends Error {
  constructor(ma, trangThai) { super(ma); this.trangThai = trangThai; }
}

// ---------- Tiện ích ----------

function ngauNhien(dai, bang) {
  let ra = '';
  while (ra.length < dai) {
    for (let b of crypto.getRandomValues(new Uint8Array(dai * 2))) {
      // Bỏ phần dư để mọi chữ có xác suất như nhau
      if (b < 256 - 256 % bang.length && ra.length < dai) ra += bang[b % bang.length];
    }
  }
  return ra;
}
const maSo = (dai) => ngauNhien(dai, 'abcdefghijklmnopqrstuvwxyz0123456789');
const hex = (buf) => Array.from(new Uint8Array(buf), (b) => b.toString(16).padStart(2, '0')).join('');
const byte = (s) => new TextEncoder().encode(s);
const bam = async (s) => hex(await crypto.subtle.digest('SHA-256', byte(s)));
async function hmac(khoa, s) {
  let k = await crypto.subtle.importKey('raw', byte(khoa), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', k, byte(s)));
}
// So sánh không để lộ qua thời gian là đúng được bao nhiêu chữ
function bangNhau(a, b) {
  let khac = a.length ^ b.length;
  for (let i = 0; i < a.length; i++) khac |= a.charCodeAt(i) ^ b.charCodeAt(i % (b.length || 1));
  return khac === 0;
}
const chuoi = (x, dai) => (typeof x == 'string' ? x : '').normalize('NFC').replace(/[\s\p{C}]+/gu, ' ').trim().slice(0, dai);
const khoaTen = (s) => s.toLowerCase().replace(/[^\p{L}\p{M}\p{N}]/gu, '') || s.toLowerCase();

async function docThan(yeuCau) {
  if (Number(yeuCau.headers.get('content-length')) > TOI_DA.than) throw new Loi('qua-lon', 413);
  let chu = await yeuCau.text();
  if (chu.length > TOI_DA.than) throw new Loi('qua-lon', 413);
  let d;
  try { d = JSON.parse(chu || '{}'); } catch (e) { throw new Loi('sai-du-lieu', 400); }
  if (!d || typeof d != 'object' || Array.isArray(d)) throw new Loi('sai-du-lieu', 400);
  return d;
}

// ---------- Chặn dò mật khẩu ----------

async function kiemTraKhoa(c, khoa, toiDa) {
  let r = await c.db.mot('SELECT so_lan, den FROM thu_sai WHERE khoa = ?', khoa);
  if (r && r.den > c.luc && r.so_lan >= toiDa) throw new Loi('thu-qua-nhieu', 429);
}
function ghiSai(c, khoa, phut) {
  return c.db.chay('INSERT INTO thu_sai (khoa, so_lan, den) VALUES (?1, 1, ?2) ON CONFLICT (khoa) DO UPDATE SET ' +
    'so_lan = CASE WHEN den <= ?3 THEN 1 ELSE so_lan + 1 END, den = ?2', khoa, c.luc + phut * PHUT, c.luc);
}
const khoaIP = async (c, loai) => loai + ':' + (await hmac(c.ch.khoaBiMat, c.ch.ip || '')).slice(0, 32);

// ---------- Phiên ----------

async function taoPhien(c, hocSinh, han) {
  let ma = maSo(40);
  await c.db.chay('INSERT INTO phien (khoa, hoc_sinh, het_han) VALUES (?, ?, ?)', await bam(ma), hocSinh, c.luc + han);
  return ma;
}
async function khoaPhien(c) {
  let m = /^Bearer ([a-z0-9]{40})$/.exec(c.yeuCau.headers.get('authorization') || '');
  if (!m) throw new Loi('chua-vao', 401);
  return bam(m[1]);
}
async function canGiaoVien(c) {
  let p = await c.db.mot('SELECT hoc_sinh FROM phien WHERE khoa = ? AND het_han > ?', await khoaPhien(c), c.luc);
  if (!p || p.hoc_sinh !== null) throw new Loi('chua-vao', 401);
}
async function canHocSinh(c) {
  let em = await c.db.mot('SELECT h.id, h.biet_danh, l.ten AS lop FROM phien p JOIN hoc_sinh h ON h.id = p.hoc_sinh ' +
    'JOIN lop l ON l.id = h.lop WHERE p.khoa = ? AND p.het_han > ?', await khoaPhien(c), c.luc);
  if (!em) throw new Loi('chua-vao', 401);
  return em;
}

// ---------- Học sinh ----------

async function vaoLop(c) {
  let d = await docThan(c.yeuCau);
  let ma = chuoi(d.ma, 20).toUpperCase().replace(/[^A-Z0-9]/g, '');
  let ten = chuoi(d.bietDanh, 40), pin = typeof d.pin == 'string' ? d.pin : '';
  if (!ten) throw new Loi('thieu-ten', 400);
  if (!/^\d{4,6}$/.test(pin)) throw new Loi('sai-dang-pin', 400);

  // Cả trường thường chung một địa chỉ mạng nên mức này để rộng
  let kLop = await khoaIP(c, 'lop');
  await kiemTraKhoa(c, kLop, 60);
  let lop = await c.db.mot('SELECT id, ten, mo_cua FROM lop WHERE ma = ?', ma);
  if (!lop) { await ghiSai(c, kLop, 10); throw new Loi('khong-co-lop', 404); }

  let em = await c.db.mot('SELECT id, biet_danh, pin FROM hoc_sinh WHERE lop = ? AND khoa_ten = ?', lop.id, khoaTen(ten));
  let moi = !em;
  if (em) {
    let kEm = 'em:' + em.id;
    await kiemTraKhoa(c, kEm, 8);
    if (!bangNhau(await hmac(c.ch.khoaBiMat, em.id + ':' + pin), em.pin)) { await ghiSai(c, kEm, 5); throw new Loi('sai-pin', 403); }
  } else {
    if (!lop.mo_cua) throw new Loi('lop-da-khoa', 403);
    if (d.taoMoi !== true) throw new Loi('chua-co-em', 404);
    let n = await c.db.mot('SELECT COUNT(*) AS n FROM hoc_sinh WHERE lop = ?', lop.id);
    if (n.n >= TOI_DA.emMoiLop) throw new Loi('lop-day', 403);
    em = { id: maSo(16), biet_danh: ten };
    // Hai máy cùng tạo một tên trong một lúc: chỉ một máy được
    let kq = await c.db.chay('INSERT INTO hoc_sinh (id, lop, biet_danh, khoa_ten, pin, tao_luc) VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT DO NOTHING',
      em.id, lop.id, ten, khoaTen(ten), await hmac(c.ch.khoaBiMat, em.id + ':' + pin), c.luc);
    if (!kq) throw new Loi('trung-ten', 409);
  }
  return { token: await taoPhien(c, em.id, HAN_HOC_SINH), id: em.id, bietDanh: em.biet_danh, lop: lop.ten, moi: moi };
}

async function roiMay(c) {
  await c.db.chay('DELETE FROM phien WHERE khoa = ?', await khoaPhien(c));
  return {};
}

// Các bài đổi sau mốc (tu, sau), mỗi lần một trang
async function docBai(c) {
  let em = await canHocSinh(c);
  let tu = Number(c.url.searchParams.get('tu')) || 0, sau = c.url.searchParams.get('sau') || '';
  let ds = await c.db.nhieu('SELECT bai, ban_ghi, ma, xe, cap_nhat FROM bai_lam WHERE hoc_sinh = ?1 AND (cap_nhat > ?2 OR (cap_nhat = ?2 AND bai > ?3)) ' +
    'ORDER BY cap_nhat, bai LIMIT ' + TRANG_EM, em.id, tu, sau);
  return {
    bai: ds.map((b) => ({ id: b.bai, banGhi: JSON.parse(b.ban_ghi), ma: b.ma, xe: b.xe ? JSON.parse(b.xe) : null, capNhat: b.cap_nhat })),
    con: ds.length == TRANG_EM,
  };
}

// than: { bai: [{ id, banGhi, ma, xe }] }. ma/xe bỏ trống (undefined) thì giữ bản đang có.
async function ghiBai(c) {
  let em = await canHocSinh(c);
  let ds = (await docThan(c.yeuCau)).bai;
  if (!Array.isArray(ds) || !ds.length || ds.length > TOI_DA.baiMoiLan) throw new Loi('sai-du-lieu', 400);

  let nhan = new Map(), tuChoi = [];
  for (let b of ds) {
    if (!b || !KQ.laMaBai(b.id)) throw new Loi('sai-du-lieu', 400);
    let xe = b.xe && typeof b.xe == 'object' ? JSON.stringify(b.xe) : b.xe === null ? '' : undefined;
    let ma = typeof b.ma == 'string' ? b.ma : undefined;
    if ((ma || '').length > TOI_DA.ma || (xe || '').length > TOI_DA.xe) tuChoi.push(b.id);
    else nhan.set(b.id, { banGhi: b.banGhi, ma: ma, xe: xe });
  }
  if (!nhan.size) return { tuChoi: tuChoi };

  let ids = [...nhan.keys()];
  let cu = await c.db.nhieu('SELECT bai, ban_ghi, ma, xe FROM bai_lam WHERE hoc_sinh = ? AND bai IN (' + ids.map(() => '?').join() + ')', em.id, ...ids);
  if (cu.length < ids.length) {
    let n = await c.db.mot('SELECT COUNT(*) AS n FROM bai_lam WHERE hoc_sinh = ?', em.id);
    if (n.n + ids.length - cu.length > TOI_DA.baiMoiEm) throw new Loi('qua-nhieu-bai', 403);
  }
  let lenh = [];
  for (let id of ids) {
    let m = nhan.get(id), c0 = cu.find((x) => x.bai == id) || { ban_ghi: '{}', ma: '', xe: '' };
    let banGhi = JSON.stringify(KQ.gopBanGhi(JSON.parse(c0.ban_ghi), m.banGhi));
    if (banGhi.length > TOI_DA.banGhi) { tuChoi.push(id); continue; }
    lenh.push(['INSERT INTO bai_lam (hoc_sinh, bai, ban_ghi, ma, xe, cap_nhat) VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT (hoc_sinh, bai) DO UPDATE SET ' +
      'ban_ghi = excluded.ban_ghi, ma = excluded.ma, xe = excluded.xe, cap_nhat = excluded.cap_nhat',
      em.id, id, banGhi, m.ma === undefined ? c0.ma : m.ma, m.xe === undefined ? c0.xe : m.xe, c.luc]);
  }
  if (lenh.length) await c.db.nhom(lenh);
  return { tuChoi: tuChoi };
}

// ---------- Giáo viên ----------

async function giaoVienVao(c) {
  let k = await khoaIP(c, 'gv');
  await kiemTraKhoa(c, k, 10);
  let d = await docThan(c.yeuCau);
  // Băm cả hai để so hai chuỗi dài bằng nhau
  if (!bangNhau(await hmac(c.ch.khoaBiMat, String(d.matKhau)), await hmac(c.ch.khoaBiMat, c.ch.matKhauGiaoVien))) {
    await ghiSai(c, k, 15);
    throw new Loi('sai-mat-khau', 403);
  }
  await c.db.nhom([['DELETE FROM phien WHERE het_han < ?', c.luc], ['DELETE FROM thu_sai WHERE den < ?', c.luc]]);
  return { token: await taoPhien(c, null, HAN_GIAO_VIEN) };
}

const goiLop = (l) => ({ id: l.id, ma: l.ma, ten: l.ten, moCua: !!l.mo_cua, soEm: l.so_em || 0 });

async function dsLop(c) {
  await canGiaoVien(c);
  let ds = await c.db.nhieu('SELECT l.*, (SELECT COUNT(*) FROM hoc_sinh h WHERE h.lop = l.id) AS so_em FROM lop l ORDER BY l.tao_luc');
  return { lop: ds.map(goiLop) };
}

async function taoLop(c) {
  await canGiaoVien(c);
  let ten = chuoi((await docThan(c.yeuCau)).ten, 20);
  if (!ten) throw new Loi('thieu-ten', 400);
  if ((await c.db.mot('SELECT COUNT(*) AS n FROM lop')).n >= TOI_DA.lop) throw new Loi('qua-nhieu-lop', 403);
  let lop = { id: maSo(12), ma: ngauNhien(6, CHU_MA), ten: ten, mo_cua: 1 };
  let kq = await c.db.chay('INSERT INTO lop (id, ma, ten, khoa_ten, mo_cua, tao_luc) VALUES (?, ?, ?, ?, 1, ?) ON CONFLICT DO NOTHING', lop.id, lop.ma, ten, khoaTen(ten), c.luc);
  if (!kq) throw new Loi('trung-ten', 409);
  return { lop: goiLop(lop) };
}

async function suaLop(c, id) {
  await canGiaoVien(c);
  let d = await docThan(c.yeuCau);
  if (typeof d.moCua != 'boolean') throw new Loi('sai-du-lieu', 400);
  if (!await c.db.chay('UPDATE lop SET mo_cua = ? WHERE id = ?', d.moCua ? 1 : 0, id)) throw new Loi('khong-co', 404);
  return {};
}

async function xoaLop(c, id) {
  await canGiaoVien(c);
  const EM = '(SELECT id FROM hoc_sinh WHERE lop = ?)';
  await c.db.nhom([
    ['DELETE FROM phien WHERE hoc_sinh IN ' + EM, id],
    ['DELETE FROM bai_lam WHERE hoc_sinh IN ' + EM, id],
    ['DELETE FROM hoc_sinh WHERE lop = ?', id],
    ['DELETE FROM lop WHERE id = ?', id],
  ]);
  return {};
}

// Trang đầu kèm danh sách em; các trang sau chỉ có bài. Không kèm chương trình cho nhẹ.
async function xemLop(c, id) {
  await canGiaoVien(c);
  let em = c.url.searchParams.get('em') || '', bai = c.url.searchParams.get('bai') || '';
  let ra = {};
  if (!em) {
    let lop = await c.db.mot('SELECT * FROM lop WHERE id = ?', id);
    if (!lop) throw new Loi('khong-co', 404);
    ra.lop = goiLop(lop);
    ra.em = (await c.db.nhieu('SELECT id, biet_danh FROM hoc_sinh WHERE lop = ?', id)).map((h) => ({ id: h.id, bietDanh: h.biet_danh }));
    ra.lop.soEm = ra.em.length;
  }
  let ds = await c.db.nhieu("SELECT b.hoc_sinh, b.bai, b.ban_ghi, b.ma <> '' AS co_ma, b.cap_nhat FROM hoc_sinh h JOIN bai_lam b ON b.hoc_sinh = h.id " +
    'WHERE h.lop = ?1 AND (b.hoc_sinh > ?2 OR (b.hoc_sinh = ?2 AND b.bai > ?3)) ORDER BY b.hoc_sinh, b.bai LIMIT ' + TRANG_LOP, id, em, bai);
  ra.bai = ds.map((b) => ({ em: b.hoc_sinh, id: b.bai, banGhi: JSON.parse(b.ban_ghi), coMa: !!b.co_ma, capNhat: b.cap_nhat }));
  ra.con = ds.length == TRANG_LOP;
  return ra;
}

async function xemBaiLam(c, id) {
  await canGiaoVien(c);
  let b = await c.db.mot('SELECT b.ma, b.xe, b.ban_ghi, b.cap_nhat, h.biet_danh, l.ten FROM bai_lam b JOIN hoc_sinh h ON h.id = b.hoc_sinh JOIN lop l ON l.id = h.lop ' +
    'WHERE b.hoc_sinh = ? AND b.bai = ?', id, c.url.searchParams.get('bai') || '');
  if (!b) throw new Loi('khong-co', 404);
  return { ma: b.ma, xe: b.xe ? JSON.parse(b.xe) : null, banGhi: JSON.parse(b.ban_ghi), capNhat: b.cap_nhat, bietDanh: b.biet_danh, lop: b.ten };
}

async function datLaiPin(c, id) {
  await canGiaoVien(c);
  let pin = ngauNhien(4, '0123456789');
  if (!await c.db.chay('UPDATE hoc_sinh SET pin = ? WHERE id = ?', await hmac(c.ch.khoaBiMat, id + ':' + pin), id)) throw new Loi('khong-co', 404);
  await c.db.nhom([['DELETE FROM phien WHERE hoc_sinh = ?', id], ['DELETE FROM thu_sai WHERE khoa = ?', 'em:' + id]]);
  return { pin: pin };
}

async function xoaEm(c, id) {
  await canGiaoVien(c);
  await c.db.nhom([
    ['DELETE FROM phien WHERE hoc_sinh = ?', id],
    ['DELETE FROM bai_lam WHERE hoc_sinh = ?', id],
    ['DELETE FROM hoc_sinh WHERE id = ?', id],
  ]);
  return {};
}

// ---------- Đường dẫn ----------

const DUONG = [
  ['GET', /^\/api\/khoe$/, async (c) => { await c.db.mot('SELECT COUNT(*) AS n FROM lop'); return { khoe: true }; }],
  ['POST', /^\/api\/vao-lop$/, vaoLop],
  ['POST', /^\/api\/roi$/, roiMay],
  ['GET', /^\/api\/em\/bai$/, docBai],
  ['POST', /^\/api\/em\/bai$/, ghiBai],
  ['POST', /^\/api\/gv\/vao$/, giaoVienVao],
  ['GET', /^\/api\/gv\/lop$/, dsLop],
  ['POST', /^\/api\/gv\/lop$/, taoLop],
  ['GET', /^\/api\/gv\/lop\/([a-z0-9]+)$/, xemLop],
  ['POST', /^\/api\/gv\/lop\/([a-z0-9]+)$/, suaLop],
  ['DELETE', /^\/api\/gv\/lop\/([a-z0-9]+)$/, xoaLop],
  ['GET', /^\/api\/gv\/em\/([a-z0-9]+)\/bai$/, xemBaiLam],
  ['POST', /^\/api\/gv\/em\/([a-z0-9]+)\/pin$/, datLaiPin],
  ['DELETE', /^\/api\/gv\/em\/([a-z0-9]+)$/, xoaEm],
];

export async function xuLi(yeuCau, db, cauHinh) {
  let nguon = yeuCau.headers.get('origin');
  let dau = { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', vary: 'Origin' };
  if (nguon && cauHinh.nguon.includes(nguon)) {
    dau['access-control-allow-origin'] = nguon;
    dau['access-control-allow-headers'] = 'authorization, content-type';
    dau['access-control-allow-methods'] = 'GET, POST, DELETE';
    dau['access-control-max-age'] = '86400';
  }
  const tra = (than, trangThai) => new Response(JSON.stringify(than), { status: trangThai, headers: dau });
  if (yeuCau.method == 'OPTIONS') return new Response(null, { status: 204, headers: dau });

  try {
    if ((cauHinh.khoaBiMat || '').length < 32 || (cauHinh.matKhauGiaoVien || '').length < 12) throw new Loi('chua-cau-hinh', 500);
    let url = new URL(yeuCau.url);
    let c = { yeuCau: yeuCau, url: url, db: db, ch: cauHinh, luc: Date.now() };
    for (let [phuong, mau, ham] of DUONG) {
      let m = phuong == yeuCau.method && mau.exec(url.pathname);
      if (m) return tra(await ham(c, m[1]), 200);
    }
    throw new Loi('khong-co', 404);
  } catch (e) {
    if (e instanceof Loi) return tra({ loi: e.message }, e.trangThai);
    // Hết lượt miễn phí trong ngày của D1 (về lại lúc 0 giờ UTC, 7 giờ sáng Việt Nam): máy học sinh giữ bài, gửi lại sau
    if (/daily row (read|write) limit/i.test(String(e && e.message))) return tra({ loi: 'het-luot' }, 503);
    console.error(e);
    return tra({ loi: 'may-chu' }, 500);
  }
}

export function docNguon(s) {
  return String(s || '').split(',').map((x) => x.trim().replace(/\/$/, '')).filter(Boolean);
}
