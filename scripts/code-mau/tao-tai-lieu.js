// Sinh docs/code-mau-xe-lap-rap.md từ các tệp public/san-robot-ao/code-mau/**.json.
// Chạy: node scripts/code-mau/tao-tai-lieu.js
const fs = require('fs');
const path = require('path');

const GOC = path.join(__dirname, '../../public/san-robot-ao');
const RA = path.join(__dirname, '../../docs/code-mau-xe-lap-rap.md');
const C = require(path.join(GOC, 'core/code-mau.js'));

const VT = { GIUA: 'giữa', TRAI: 'trái', PHAI: 'phải' };
const viTri = (v) => VT[v] || 'cổng ' + String(v).replace('CONG', '');
const HUONG = { PHAI: 'sang phải', TRAI: 'sang trái' };
const so = (x) => String(x).replace('.', ',');
function gt(v) {
  if (typeof v == 'number') return so(v);
  switch (v[0]) {
    case 'kc': return 'khoảng cách';
    case 'cham': return 'đang chạm';
    case 'nut': return 'nút trên xe đang được bấm';
    case 'goc': return 'góc quay';
    case 'sang': return 'độ sáng ' + viTri(v[1] || 'GIUA');
    case 'mau': return 'mắt ' + viTri(v[1] || 'GIUA') + ' thấy ' + v[2];
    case 'lua': return 'độ mạnh ngọn lửa';
    case 'dh': return 'đồng hồ (giây)';
    case 'vongBanh': return 'số vòng bánh ' + (v[1] == 'PHAI' ? 'phải' : 'trái') + ' đã lăn';
    case 'sangPhong': return 'độ sáng phòng';
    case 'camera': return 'vị trí màu ' + v[1] + ' trong ảnh camera';
    case 'ngauNhien': return 'số ngẫu nhiên từ ' + gt(v[1]) + ' đến ' + gt(v[2]);
    case 'dsLay': return 'mục số ' + gt(v[2]) + ' của danh sách ' + v[1];
    case 'bien': return v[1];
    case 'va': return gt(v[1]) + ' và ' + gt(v[2]);
    case 'hoac': return '(' + gt(v[1]) + ' hoặc ' + gt(v[2]) + ')';
    case 'khong': return 'không ' + gt(v[1]);
  }
  return '(' + gt(v[1]) + ' ' + v[0] + ' ' + gt(v[2]) + ')';
}
function dong(ds, lui) {
  let r = [];
  const t = '    '.repeat(lui);
  for (const l of ds) {
    switch (l[0]) {
      case 'di': r.push(t + 'đi tới ' + gt(l[1]) + ' cm'); break;
      case 'lui': r.push(t + 'đi lùi ' + gt(l[1]) + ' cm'); break;
      case 'phai': r.push(t + 'quay phải ' + gt(l[1]) + ' độ'); break;
      case 'trai': r.push(t + 'quay trái ' + gt(l[1]) + ' độ'); break;
      case 'chay': r.push(t + 'đi tới mãi'); break;
      case 'chayLui': r.push(t + 'đi lùi mãi'); break;
      case 'xoay': r.push(t + 'quay ' + (l[1] == 'TRAI' ? 'trái' : 'phải') + ' mãi'); break;
      case 'dung': r.push(t + 'dừng lại'); break;
      case 'toc': r.push(t + 'đặt tốc độ ' + gt(l[1]) + ' %'); break;
      case 'banh': r.push(t + 'chạy bánh trái ' + gt(l[1]) + ' % bánh phải ' + gt(l[2]) + ' %'); break;
      case 'quayBanh': r.push(t + 'quay bánh trái ' + gt(l[1]) + ' bánh phải ' + gt(l[2]) + ' ' + (l[3] == 'DO' ? 'độ' : 'vòng')); break;
      case 'nghi': r.push(t + 'chờ ' + gt(l[1]) + ' giây'); break;
      case 'cho': r.push(t + 'chờ đến khi ' + gt(l[1])); break;
      case 'bip': r.push(t + 'bíp'); break;
      case 'nhayDen': r.push(t + 'sáng đèn báo ' + gt(l[1]) + ' giây'); break;
      case 'but': r.push(t + 'hạ bút'); break;
      case 'nhacBut': r.push(t + 'nhấc bút'); break;
      case 'ngang': r.push(t + 'đi ngang ' + HUONG[l[1] || 'PHAI'] + ' ' + gt(l[2]) + ' cm'); break;
      case 'huong': r.push(t + 'đi theo hướng ' + gt(l[1]) + ' ° được ' + gt(l[2]) + ' cm'); break;
      case 'chayNgang': r.push(t + 'đi ngang ' + HUONG[l[1] || 'PHAI'] + ' mãi'); break;
      case 'bonBanh': r.push(t + 'chạy bánh A ' + gt(l[1]) + ' % B ' + gt(l[2]) + ' % C ' + gt(l[3]) + ' % D ' + gt(l[4]) + ' %'); break;
      case 'dongHo0': r.push(t + 'đặt lại đồng hồ về 0'); break;
      case 'dsMoi': r.push(t + 'đặt ' + l[1] + ' = danh sách trống'); break;
      case 'dsThem': r.push(t + 'thêm ' + gt(l[2]) + ' vào cuối danh sách ' + l[1]); break;
      case 'dsChen': r.push(t + 'chèn ' + gt(l[2]) + ' vào đầu danh sách ' + l[1]); break;
      case 'dsLap': r.push(t + 'đặt ' + l[1] + ' = danh sách ' + gt(l[2]) + ' mục, mục nào cũng là ' + gt(l[3])); break;
      case 'dsDat': r.push(t + 'đặt mục số ' + gt(l[2]) + ' của danh sách ' + l[1] + ' = ' + gt(l[3])); break;
      case 'moi': r.push(t + 'với mỗi ' + l[1] + ' trong danh sách ' + l[2]); r.push(...dong(l[3], lui + 1)); break;
      case 'dongCo': r.push(t + 'chạy động cơ ' + l[1] + ' ở ' + gt(l[2]) + ' %'); break;
      case 'dongCoToi': r.push(t + 'quay động cơ ' + l[1] + ' tới ' + gt(l[3]) + ' độ, tốc độ ' + gt(l[2]) + ' %'); break;
      case 'dungDongCo': r.push(t + 'dừng động cơ ' + l[1]); break;
      case 'quat': r.push(t + (l[1] ? 'bật' : 'tắt') + ' quạt thổi'); break;
      case 'conLan': r.push(t + 'con lăn: ' + { VAO: 'hút vật vào', RA: 'đẩy vật ra', DUNG: 'đứng yên' }[l[1]]); break;
      case 'thaHop': r.push(t + 'thả ' + gt(l[1]) + ' hộp cứu thương'); break;
      case 'dinhNghia': r.push(t + 'định nghĩa khối ' + l[1] + (l[3] ? ' (' + l[3].join(', ') + ')' : '')); r.push(...dong(l[2], lui + 1)); break;
      case 'goi': r.push(t + l[1] + (l.length > 2 ? ' (' + l.slice(2).map(gt).join('; ') + ')' : '')); break;
      case 'goc0': r.push(t + 'đặt lại góc quay'); break;
      case 'datBien': r.push(t + 'đặt ' + l[1] + ' = ' + gt(l[2])); break;
      case 'tangBien': r.push(t + 'thay đổi ' + l[1] + ' thêm ' + gt(l[2])); break;
      case 'lap': r.push(t + 'lặp lại ' + gt(l[1]) + ' lần'); r.push(...dong(l[2], lui + 1)); break;
      case 'lapMai': r.push(t + 'lặp mãi'); r.push(...dong(l[1], lui + 1)); break;
      case 'lapDen': r.push(t + 'lặp đến khi ' + gt(l[1])); r.push(...dong(l[2], lui + 1)); break;
      case 'neu':
        r.push(t + 'nếu ' + gt(l[1]) + ' thì'); r.push(...dong(l[2], lui + 1));
        if (l[3]) { r.push(t + 'không thì'); r.push(...dong(l[3], lui + 1)); }
        break;
      default: r.push(t + l[0]);
    }
  }
  return r;
}
const TREN_GIA = { sieuAm: 'siêu âm', laze: 'laze', camera: 'camera', mauXa: 'cảm biến màu nhìn xa', lua: 'cảm biến lửa', mang: 'máng thả hộp' };
const DAU_CO = { quat: 'quạt thổi ở mũi', conLan: 'con lăn hút vật ở mũi' };
function camBien(x) {
  let ds = [];
  for (const s of x.sa || []) ds.push((TREN_GIA[s.loai] || 'siêu âm') + ' trên giá ' + { truoc: 'mũi', trai: 'trái', phai: 'phải', sau: 'đuôi' }[s.gia] + (s.goc ? ' xoay ' + s.goc + '°' : ''));
  for (const d of x.duoi || []) ds.push((d.loai == 'cham' ? 'công tắc chạm' : 'mắt dò line') + ' dưới mũi (x = ' + so(d.x) + ' cm)');
  for (const g of x.gam || []) ds.push((g.loai == 'mau' ? 'cảm biến màu' : 'mắt dò line') + ' dưới gầm (x = ' + so(g.x) + ', z = ' + so(g.z) + ' cm)');
  for (const t of x.tren || []) ds.push({ gyro: 'con quay', gps: 'GPS', servo: 'servo' }[t.loai] + ' trên nắp');
  if (x.co && DAU_CO[x.co.dau]) ds.push(DAU_CO[x.co.dau]);
  if (x.banh == 'to' || x.banh == 'nho') ds.push(x.banh == 'to' ? 'bánh to' : 'bánh nhỏ');
  return ds.length ? ds.join('; ') : 'không gắn cảm biến';
}

const dm = require(path.join(GOC, 'core/danh-sach.js')).docTuODia(path.join(GOC, 'thu-thach'));
let md = '# Kho code mẫu cho xe lắp mô-đun\n\n' +
  'Tệp này sinh tự động bằng `node scripts/code-mau/tao-tai-lieu.js` từ các tệp `public/san-robot-ao/code-mau/<mã-bài>.json`. Đừng sửa tay tệp này. PR thêm bài cũng đừng commit tệp này: sau khi gộp vào master, GitHub Actions tự chạy lại lệnh và commit (tránh xung đột giữa các PR chạy song song).\n\n' +
  '## Dùng trong lớp\n\n' +
  'Mọi bài chạy bằng xe lắp mô-đun (kiểu mBot); robot cũ của GEARS đã bỏ. Robot mẫu của mỗi bài lắp theo cách ghi bên dưới. Dưới đề bài có mục **Xe của bạn** giải thích vì sao lắp như vậy.\n\n' +
  '- Học sinh không thấy code mẫu. Khung đề bài có mục **Khối cần dùng**: các khối di chuyển, cảm biến, thiết bị, điều khiển (đợi, lặp, nếu) và biến lấy tự động từ chương trình mẫu, để rời với số mặc định; kéo hoặc bấm để đưa sang vùng khối. Kiểm tra: `node scripts/code-mau/kiem-tra-khoi-can-dung.js`.\n' +
  '- Cuối khung đề bài có mục **Dành cho giáo viên**: nhập đúng mật khẩu thì xem được code mẫu, nhớ tới khi đóng tab hoặc bấm **Khóa lại**. Đổi mật khẩu: `node scripts/code-mau/doi-mat-khau.js`; đừng ghi mật khẩu vào kho mã. Khóa chỉ che trên trang, các tệp `code-mau/*.json` vẫn công khai. Nút **Mở code mẫu** trong mục đó lắp lại xe đúng như xe của mẫu (cảm biến đúng chỗ, đúng cổng; bỏ chỗ đã sửa trên bảng lắp ráp) rồi nạp chương trình mẫu vào vùng khối (không ghi đè bài làm đã lưu). Kiểm tra: `node scripts/code-mau/kiem-tra-nut-code-mau.js`.\n' +
  '- Vào bài, học sinh chọn **Robot mẫu** hoặc **Tự lắp robot** (xe trống, mở luôn bảng Lắp ráp xe). Robot mẫu sửa được hết: tháo, dời, thêm cảm biến và thiết bị, đổi bánh, cơ cấu ở mũi, màu sơn. Trong bảng Lắp ráp xe có hai lựa chọn **Lắp thêm vào robot mẫu** và **Lắp robot từ đầu**, đổi qua lại không mất xe đang lắp. Xe đã sửa hoặc tự lắp lưu riêng cho từng bài trên máy đó; lần sau vào bài có thêm lựa chọn **Dùng tiếp xe này**. Đổi lại lúc nào cũng được ở mục **Xe của bạn**: nút **Lắp ráp xe**, **Đổi robot**, **Về robot mẫu**. Thêm `&chonXe=0` vào địa chỉ bài thì vào thẳng bằng robot mẫu, không hỏi. Kiểm tra: `node scripts/code-mau/kiem-tra-chon-xe.js`.\n' +
  '- Học sinh dùng xe khác robot mẫu thì mục **Xe của bạn** nêu thiết bị còn thiếu so với robot mẫu, và mục **Khối cần dùng** đổi cổng động cơ theo xe đang dùng.\n\n' +
  'Mở thẳng bài kèm chương trình mẫu (để chiếu trên lớp): nhập mật khẩu ở một bài rồi, trong cùng tab đó, thêm `&xe=mau` vào địa chỉ bài, ví dụ `index.html?baiTap=03-cam-bien-mau/01-dung-o-vach&xe=mau`.\n\n' +
  '## Kiểm tra\n\n' +
  '```bash\ncd public && python3 -m http.server 1337 &\nnode scripts/code-mau/kiem-tra-code-mau.js            # mọi bài\nnode scripts/code-mau/kiem-tra-code-mau.js cam-bien-mau   # một nhóm bài\n```\n\n' +
  'Mỗi tệp ghi số sao mong đợi (`sao`); lệnh chạy code mẫu trên mọi phiên bản sân và báo sai nếu số sao khác.\n\n' +
  '## Định dạng tệp\n\n' +
  '| Trường | Nghĩa |\n|---|---|\n' +
  '| `tenXe` | Tên ngắn của cách lắp xe |\n| `giaiThichXe` | Vì sao gắn cảm biến ở những chỗ đó |\n' +
  '| `xe` | Cấu hình lắp ráp, cùng định dạng trường `sraXe` (xem `public/san-robot-ao/xe/README.md`) |\n' +
  '| `robotThem` | (tuỳ chọn) Trường thêm vào tệp robot, ví dụ `sraMotorYeu` |\n' +
  '| `chuongTrinh` | Chương trình viết gọn, xem chú thích đầu `public/san-robot-ao/core/code-mau.js` |\n' +
  '| `giaiThichCode` | Chương trình làm gì |\n| `sao` | Số sao code mẫu đạt được trên mọi phiên bản sân (mảng nếu số sao thay đổi giữa các lượt) |\n| `ghiChu` | (tuỳ chọn) Giới hạn của xe trong bài này |\n\n';

let khongCo = [];
for (const c of dm.chang) {
  let phan = '';
  for (const id of c.bai) {
    let tep = path.join(GOC, 'code-mau', id + '.json');
    let bai = JSON.parse(fs.readFileSync(path.join(GOC, 'thu-thach', id + '.json'), 'utf8'));
    if (!fs.existsSync(tep)) { khongCo.push('- ' + bai.tieuDe + ' (`' + id + '`)'); continue; }
    let m = JSON.parse(fs.readFileSync(tep, 'utf8'));
    phan += '### ' + bai.tieuDe + '\n\n' +
      '`' + id + '` · sân `' + bai.san + '` · code mẫu đạt **' + (Array.isArray(m.sao) ? Math.min(...m.sao) + ' đến ' + Math.max(...m.sao) : m.sao) + ' sao** · ' + C.demKhoi(m.chuongTrinh) + ' khối\n\n' +
      '**Xe: ' + m.tenXe + '.** ' + camBien(m.xe) + '.\n\n' + m.giaiThichXe + '\n\n' +
      '```\nkhi bắt đầu\n' + dong(m.chuongTrinh, 1).join('\n') + '\n```\n\n' + m.giaiThichCode + '\n\n' +
      (m.ghiChu ? '> ' + m.ghiChu + '\n\n' : '');
  }
  if (phan) md += '## ' + c.ten + '\n\n' + phan;
}
if (khongCo.length) {
  md += '## Bài chưa có code mẫu\n\n' +
    'Xe lắp mô-đun chưa có bút vẽ, nên các bài vẽ hình theo mẫu (chấm điểm bằng nét bút) chưa làm được bằng xe này:\n\n' + khongCo.join('\n') + '\n';
}
fs.writeFileSync(RA, md);
console.log('Đã ghi ' + path.relative(process.cwd(), RA));
