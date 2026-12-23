// Đổi mật khẩu mở code mẫu: ghi muối và mã băm mới vào public/san-robot-ao/core/khoa-code-mau.js.
// Chạy: node scripts/code-mau/doi-mat-khau.js   rồi nhập mật khẩu (không truyền qua dòng lệnh, kẻo còn trong lịch sử).
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');
const TEP = path.join(__dirname, '../../public/san-robot-ao/core/khoa-code-mau.js');
const rl = require('readline').createInterface({ input: process.stdin, output: process.stdout });
rl.question('Mật khẩu mới: ', (mk) => {
  rl.close();
  if (!mk) { console.log('Chưa nhập, giữ mật khẩu cũ.'); process.exit(1); }
  let ma = fs.readFileSync(TEP, 'utf8');
  const soVong = +ma.match(/SO_VONG = (\d+)/)[1], muoi = crypto.randomBytes(16);
  const bam = crypto.pbkdf2Sync(mk, muoi, soVong, 32, 'sha256').toString('hex');
  ma = ma.replace(/MUOI = '[0-9a-f]+'/, "MUOI = '" + muoi.toString('hex') + "'").replace(/BAM = '[0-9a-f]+'/, "BAM = '" + bam + "'");
  fs.writeFileSync(TEP, ma);
  console.log('Đã đổi. Commit tệp core/khoa-code-mau.js và tăng PB trong core/loader.js.');
});
