// Dựng mục lục bài từ các thư mục trong public/san-robot-ao/thu-thach/ (xem core/danh-sach.js).
// Chạy: node scripts/thu-thach/tao-danh-sach.js            → in mục lục, báo trùng/thiếu "thuTu"
//       node scripts/thu-thach/tao-danh-sach.js --ghi      → ghi thu-thach/danh-sach.json (bước deploy GitHub Pages),
//                                                        kèm nhãn lọc bài từ nhan/ (core/nhan-bai.js)
//       node scripts/thu-thach/tao-danh-sach.js --nghiem   → như trên nhưng thoát với mã lỗi nếu có cảnh báo
// Tệp danh-sach.json là tệp sinh ra, không đưa vào git (.gitignore). Ở máy, trang tự dựng mục lục
// từ trang liệt kê thư mục của python -m http.server, không cần chạy lệnh này.
const fs = require('fs');
const path = require('path');

const THU_THACH = path.join(__dirname, '../../public/san-robot-ao/thu-thach');
const NHAN_BAI = path.join(__dirname, '../../public/san-robot-ao/nhan');
const DS = require('../../public/san-robot-ao/core/danh-sach.js');
const NB = require('../../public/san-robot-ao/core/nhan-bai.js');

const ds = DS.docTuODia(THU_THACH);
let soBai = 0;
for (const c of ds.chang) {
  console.log(c.ten + '  (' + c.id + ')');
  for (const b of c.bai) { console.log('   ' + b); soBai++; }
}
console.log(ds.chang.length + ' chặng, ' + soBai + ' bài.');
for (const w of ds.canhBao) console.warn('Cảnh báo: ' + w);

if (process.argv.includes('--ghi')) {
  const ra = { tieuDe: ds.tieuDe, chang: ds.chang, nhan: NB.docTuODia(NHAN_BAI, [].concat(...ds.chang.map((c) => c.bai))) };
  fs.writeFileSync(path.join(THU_THACH, DS.TEP_SINH), JSON.stringify(ra, null, 2) + '\n');
  console.log('Đã ghi ' + path.relative(process.cwd(), path.join(THU_THACH, DS.TEP_SINH)));
}
if (process.argv.includes('--nghiem') && ds.canhBao.length) process.exit(1);
