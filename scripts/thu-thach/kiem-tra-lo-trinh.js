// Kiểm tra lộ trình theo buổi (lo-trinh/chinh.json) và câu hỏi củng cố (cau-hoi/).
// Chạy: node scripts/thu-thach/kiem-tra-lo-trinh.js
// Báo lỗi khi: buổi trỏ tới bài không có, một bài nằm ở hai buổi, bài trong lộ trình thiếu câu hỏi,
// buổi thiếu phiếu dạy (lo-trinh/phieu-day.json) hoặc phiếu thiếu mục,
// tệp câu hỏi không ứng với bài nào, câu hỏi thiếu trường hoặc có hai lựa chọn trùng nhau.
const fs = require('fs');
const path = require('path');
const GOC = path.join(__dirname, '../../public/san-robot-ao');
const loi = [];
const doc = (p) => JSON.parse(fs.readFileSync(path.join(GOC, p), 'utf8'));
const co = (p) => fs.existsSync(path.join(GOC, p));

const lt = doc('lo-trinh/chinh.json');
const phieu = doc('lo-trinh/phieu-day.json').phieu;
const maBuoi = {};
const daCo = {};
let soBuoi = 0;
lt.chuong.forEach((c) => c.buoi.forEach((b) => {
  soBuoi++;
  if (!b.ten || !b.tenEn || !b.mucTieu) loi.push('Buổi ' + soBuoi + ' thiếu ten, tenEn hoặc mucTieu.');
  if (!b.bai || !b.bai.length) loi.push('Buổi ' + soBuoi + ' không có bài.');
  kiemTraPhieu(b);
  [].concat(b.bai || [], b.lamThem || []).forEach((id) => {
    if (daCo[id]) loi.push(id + ' nằm ở cả buổi ' + daCo[id] + ' và buổi ' + soBuoi + '.');
    daCo[id] = soBuoi;
    if (!co('thu-thach/' + id + '.json')) loi.push('Buổi ' + soBuoi + ': không có bài ' + id + '.');
    if (!co('cau-hoi/' + id + '.json')) loi.push('Buổi ' + soBuoi + ': bài ' + id + ' chưa có câu hỏi.');
  });
}));

Object.keys(phieu).forEach((ma) => { if (!maBuoi[ma]) loi.push('Phiếu dạy "' + ma + '" không ứng với buổi nào.'); });

// Mỗi buổi có trường "ma" riêng, trỏ tới phiếu dạy cùng mã
function kiemTraPhieu(b) {
  const ten = 'Buổi ' + soBuoi;
  if (!b.ma || maBuoi[b.ma]) { loi.push(ten + ' thiếu "ma" hoặc trùng mã với buổi ' + maBuoi[b.ma] + '.'); return; }
  maBuoi[b.ma] = soBuoi;
  const p = phieu[b.ma];
  if (!p) { loi.push(ten + ' chưa có phiếu dạy "' + b.ma + '".'); return; }
  ['mucTieu', 'nguyenLi', 'noiVoiHocSinh', 'loiHayGap', 'goiY'].forEach((k) => {
    if (!Array.isArray(p[k]) || !p[k].length) loi.push(ten + ': phiếu dạy thiếu ' + k + '.');
  });
  if (!p.xongSom) loi.push(ten + ': phiếu dạy thiếu xongSom.');
  (p.loiHayGap || []).forEach((l) => { if (!l.thay || !l.viSao || !l.hoi) loi.push(ten + ': một lỗi hay gặp thiếu thay, viSao hoặc hoi.'); });
  const trongBuoi = [].concat(b.bai || [], b.lamThem || []);
  const coGoiY = (p.goiY || []).map((g) => g.bai);
  (b.bai || []).forEach((id) => { if (!coGoiY.includes(id)) loi.push(ten + ': phiếu dạy chưa có gợi ý cho ' + id + '.'); });
  (p.goiY || []).forEach((g) => {
    if (!trongBuoi.includes(g.bai)) loi.push(ten + ': phiếu dạy gợi ý cho ' + g.bai + ', bài này không thuộc buổi.');
    if (!Array.isArray(g.muc) || g.muc.length != 3) loi.push(ten + ': gợi ý cho ' + g.bai + ' phải có đúng 3 mức.');
  });
}

let soCau = 0, soTep = 0;
fs.readdirSync(path.join(GOC, 'cau-hoi')).forEach((chang) => {
  fs.readdirSync(path.join(GOC, 'cau-hoi', chang)).forEach((tep) => {
    const id = chang + '/' + tep.replace(/\.json$/, '');
    soTep++;
    if (!co('thu-thach/' + id + '.json')) loi.push('cau-hoi/' + id + '.json không ứng với bài nào.');
    const ds = doc('cau-hoi/' + id + '.json').cauHoi;
    if (!Array.isArray(ds) || !ds.length) { loi.push(id + ': không có câu hỏi.'); return; }
    ds.forEach((c, i) => {
      soCau++;
      const ten = id + ' câu ' + (i + 1);
      if (!c.hoi || !c.dung || !c.viSao || !Array.isArray(c.sai) || !c.sai.length) { loi.push(ten + ' thiếu hoi, dung, sai hoặc viSao.'); return; }
      const chon = [c.dung].concat(c.sai);
      if (new Set(chon).size != chon.length) loi.push(ten + ' có hai lựa chọn trùng nhau.');
    });
  });
});

console.log(soBuoi + ' buổi, ' + Object.keys(daCo).length + ' bài trong lộ trình; ' + soTep + ' tệp câu hỏi, ' + soCau + ' câu.');
loi.forEach((l) => console.error('LỖI ' + l));
process.exit(loi.length ? 1 : 0);
