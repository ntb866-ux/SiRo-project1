// Gắn nhãn lớp, thời lượng, kĩ năng cho bài: ghi public/san-robot-ao/nhan/<chặng>/<bài>.json.
// Chạy: node scripts/thu-thach/gan-nhan.js <chặng>/<bài> <lớp 6–10> [kĩ năng thêm …]
//       node scripts/thu-thach/gan-nhan.js 09-do-line-nang-cao/gaps1-vach-dut 7
//       node scripts/thu-thach/gan-nhan.js 12-san-thi-robot/03-vo-dai-sumo 7 mangVat
//
// Lớp do người viết bài chọn. Kĩ năng và số phút được suy ra từ code mẫu (code-mau/<bài>.json), chỉ là
// ước lượng: mở tệp vừa ghi để sửa tay. Kiểm tra mọi bài: node scripts/thu-thach/kiem-tra-nhan.js
const fs = require('fs');
const path = require('path');
const GOC = path.join(__dirname, '../../public/san-robot-ao');
const NHAN = require('../../public/san-robot-ao/core/nhan-bai.js');

// Lệnh trong code mẫu (viết gọn, xem core/code-mau.js) → kĩ năng
const LENH = {
  lap: 'lap', lapDen: 'lap', lapMai: 'lap', moi: 'lap', neu: 'reNhanh', datBien: 'bien', dinhNghia: 'khoiRieng',
  conLan: 'mangVat', thaHop: 'mangVat',
  dsMoi: 'danhSach', dsLap: 'danhSach',
  cham: 'cham', nut: 'cham', kc: 'khoangCach', mau: 'mau', sang: 'mau', camera: 'mau', sangPhong: 'mau', goc: 'gyro',
  but: 'butVe', dongCo: 'mangVat', dongCoToi: 'mangVat',
  ngang: 'mecanum', huong: 'mecanum', chayNgang: 'mecanum', bonBanh: 'mecanum',
};
const CAM_BIEN = ['lua', 'cham', 'nut', 'kc', 'mau', 'sang', 'camera', 'sangPhong', 'goc'];

// Đi hết chương trình mẫu: { ten: các lệnh đã dùng, soKhoi, sau: độ sâu lồng nhau }
function doc(chuongTrinh) {
  let kq = { ten: new Set(), soKhoi: 0, sau: 0 };
  const laDay = (x) => Array.isArray(x) && (!x.length || Array.isArray(x[0]));
  function giaTri(v) {
    if (!Array.isArray(v) || typeof v[0] != 'string') return;
    kq.ten.add(v[0]);
    v.slice(1).forEach(giaTri);
  }
  function day(ds, muc) {
    kq.sau = Math.max(kq.sau, muc);
    ds.forEach(function(l) {
      kq.soKhoi++;
      kq.ten.add(l[0]);
      if (l[0] == 'dinhNghia') { day(l[2], muc); return; }   // l[3] là tên tham số
      l.slice(1).forEach(function(x) { if (laDay(x)) day(x, muc + 1); else giaTri(x); });
    });
  }
  day(chuongTrinh, 0);
  return kq;
}

function suyKiNang(id, bai, ten) {
  let ra = new Set();
  ten.forEach(function(t) { if (LENH[t]) ra.add(LENH[t]); });
  // Dò line: vừa đọc vạch vừa lái từng bánh trong vòng lặp
  if (ten.has('banh') && (ten.has('lapDen') || ten.has('lapMai')) && (ten.has('sang') || ten.has('mau'))) ra.add('doLine');
  if (/mê cung/i.test(bai.tieuDe)) ra.add('meCung');
  if (!CAM_BIEN.some(function(c) { return ten.has(c); })) ra.add('diQuay');
  return ra;
}

// Số phút làm bài trên sân: nhiều khối, lồng sâu, nhiều cảm biến, lượt chạy dài thì lâu hơn.
// Mốc chọn sao cho khớp lộ trình 26 buổi (30 phút làm bài mỗi buổi).
function suyPhut(bai, kq, lop) {
  let diem = kq.soKhoi + 2 * kq.sau + CAM_BIEN.filter(function(c) { return kq.ten.has(c); }).length +
    (bai.thoiGianToiDa || 90) / 60 + (lop >= 8 ? 6 : 0);
  let phut = diem <= 14 ? 15 : diem <= 30 ? 30 : diem <= 50 ? 60 : 90;
  // Bài chính trong lộ trình đã có chỗ sẵn: hai bài một buổi thì 15 phút, một bài thì không quá 30
  JSON.parse(fs.readFileSync(path.join(GOC, 'lo-trinh/chinh.json'), 'utf8')).chuong.forEach(function(c) {
    c.buoi.forEach(function(b) {
      if (b.bai.includes(bai.id)) phut = Math.min(phut, b.bai.length > 1 ? 15 : 30);
    });
  });
  return phut;
}

const [id, lopChu, ...them] = process.argv.slice(2);
const lop = Number(lopChu);
const saiThem = them.filter(function(k) { return !NHAN.KI_NANG.some(function(x) { return x.ma == k; }); });
if (!id || !NHAN.LOP.includes(lop) || saiThem.length) {
  if (saiThem.length) console.error('Kĩ năng lạ: ' + saiThem.join(', '));
  console.error('Cách dùng: node scripts/thu-thach/gan-nhan.js <chặng>/<bài> <lớp ' + NHAN.LOP.join('|') + '> [' +
    NHAN.KI_NANG.map(function(x) { return x.ma; }).join(' ') + ']');
  process.exit(1);
}
const bai = JSON.parse(fs.readFileSync(path.join(GOC, 'thu-thach', id + '.json'), 'utf8'));
bai.id = id;
const tepMau = path.join(GOC, 'code-mau', id + '.json');
if (!fs.existsSync(tepMau)) {
  console.error('Bài chưa có code mẫu, hãy viết tay nhan/' + id + '.json (xem docs/nhan-bai.md).');
  process.exit(1);
}
const kq = doc(JSON.parse(fs.readFileSync(tepMau, 'utf8')).chuongTrinh);
const kiNang = suyKiNang(id, bai, kq.ten);
them.forEach(function(k) { kiNang.add(k); });
const nhan = { lop: lop, phut: suyPhut(bai, kq, lop), kiNang: NHAN.KI_NANG.map(function(x) { return x.ma; }).filter(function(k) { return kiNang.has(k); }) };
const tep = path.join(GOC, 'nhan', id + '.json');
fs.mkdirSync(path.dirname(tep), { recursive: true });
fs.writeFileSync(tep, JSON.stringify(nhan) + '\n');
console.log(id + ' ' + JSON.stringify(nhan));
