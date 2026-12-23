// Kiểm tra nhãn lọc bài (public/san-robot-ao/nhan/): bài nào cũng có nhãn, nhãn đúng định dạng,
// không có nhãn thừa. Chạy: node scripts/thu-thach/kiem-tra-nhan.js
const fs = require('fs');
const path = require('path');
const GOC = path.join(__dirname, '../../public/san-robot-ao');
const NHAN = require('../../public/san-robot-ao/core/nhan-bai.js');
const ids = [].concat(...require('../../public/san-robot-ao/core/danh-sach.js')
  .docTuODia(path.join(GOC, 'thu-thach')).chang.map((c) => c.bai));
const nhan = NHAN.docTuODia(path.join(GOC, 'nhan'), ids);
const loi = [];

ids.forEach((id) => {
  if (!nhan[id]) loi.push(id + ' chưa có nhãn. Chạy: node scripts/thu-thach/gan-nhan.js ' + id + ' <lớp>');
  else NHAN.kiemTra(nhan[id]).forEach((l) => loi.push('nhan/' + id + '.json: ' + l));
});
fs.readdirSync(path.join(GOC, 'nhan')).forEach((chang) => {
  fs.readdirSync(path.join(GOC, 'nhan', chang)).forEach((tep) => {
    const id = chang + '/' + tep.replace(/\.json$/, '');
    if (!ids.includes(id)) loi.push('nhan/' + id + '.json không ứng với bài nào.');
  });
});

const dem = (ds, lay) => ds.map((x) => x + ': ' + Object.values(nhan).filter((n) => lay(n, x)).length).join(', ');
console.log(ids.length + ' bài, ' + Object.keys(nhan).length + ' có nhãn.');
console.log('Lớp      ' + dem(NHAN.LOP, (n, x) => n.lop == x));
console.log('Phút     ' + dem(NHAN.PHUT, (n, x) => n.phut == x));
console.log('Kĩ năng  ' + dem(NHAN.KI_NANG.map((k) => k.ma), (n, x) => (n.kiNang || []).includes(x)));
loi.forEach((l) => console.error('LỖI ' + l));
process.exit(loi.length ? 1 : 0);
