// Sân Robot Ảo – xe lắp mô-đun: bảng lắp ráp (kéo thả cảm biến lên xe, kiểu Tinkercad).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Bảng gồm khay linh kiện và sơ đồ xe nhìn từ trên xuống. Kéo một cảm biến từ khay thả vào một vùng gắn
// (hoặc bấm cảm biến rồi bấm vào vùng gắn) thì cấu hình lắp đổi theo, xe 3D bên cạnh được dựng lại ngay:
// hình, hitbox, khối lượng và số cổng đều tính lại từ cùng danh mục linh kiện (linh-kien.js).
//
// Vùng gắn (giới hạn xem linh-kien.js):
//   duoi   thanh dưới mũi xe     mắt dò line (tối đa 3), cảm biến chạm (tối đa 1), đặt ở x bất kì
//   gia:truoc, gia:trai, gia:phai, gia:sau   bốn giá siêu âm (mỗi giá một cảm biến), trượt và xoay quanh trục đứng
//   nap    nắp mạch chủ          gyro, GPS, đặt ở (x, z) bất kì trên nắp
//   gam    gầm xe (dưới tấm đáy)  mắt dò line (tối đa 4), đặt ở (x, z) bất kì; chỉ hiện ở chế độ "Nhìn gầm xe"
//
// Cách kéo thả học theo Tinkercad:
//   - Bám lưới: vị trí làm tròn theo bước 0,5 cm (giữ Alt: 0,1 cm); góc xoay bám 15° (Shift: 45°, Alt: 5°).
//   - Hút: thả gần một chỗ đã có mô-đun khác thì mô-đun tự trượt tới chỗ trống gần nhất (trong 1,5 cm);
//     thả ngay lên mô-đun khác thì hai mô-đun đổi chỗ (hoặc mô-đun cũ về khay nếu kéo từ khay).
//   - Xem trước: trong lúc kéo, sơ đồ vẽ luôn kết quả nếu thả ở đây (bóng mờ, dây, số cổng, thước đo).
//   - Bàn phím: mũi tên dời mô-đun đang chọn, Q/E xoay siêu âm, Delete tháo, Enter trên thẻ khay tự gắn.
//   - Cơ cấu nâng (cánh tay, thanh trượt) và đầu công tác (kẹp, nam châm, quạt…): kéo thẻ vào hai ô nối nhau ở
//     đầu sơ đồ, hoặc thả thẳng lên xe 3D; chỗ nhận trên xe sáng lên trong lúc kéo.
//   - Hoàn tác / làm lại (Ctrl+Z, Ctrl+Y hoặc Ctrl+Shift+Z, hai nút trên thanh công cụ), giữ 30 bước.
//
// Bố cục học theo Tinkercad: thanh công cụ trên cùng (hoàn tác, hướng nhìn, về mặc định, tháo hết), sơ đồ
// bên trái, khay linh kiện bên phải luôn hiện khi cuộn; dưới sơ đồ là bảng thuộc tính của thứ đang chọn
// (bấm một cảm biến: chỉ hiện thông số của nó; bấm chỗ trống trên xe: khối lượng, cổng, sơn xe).
//
// Cấu hình của người dùng lưu trên máy (localStorage) và được dùng lại khi chọn "Xe lắp mô-đun".
var SRABangLapRap = new function() {
  'use strict';
  let self = this;
  const L = SRALinhKien, H = SRAHinhKhoi, V = H.V, Q = H.Q;
  const KHOA = 'sanRobotAo.xeLapRap';
  const TEN_ROBOT = 'siro_xeLapRap';
  const NS = 'http://www.w3.org/2000/svg';
  const T = typeof sraT == 'function' ? sraT : (vi) => vi;

  const LOAI = {
    sieuAm: { ten: T('Siêu âm', 'Ultrasonic'), tenDay: T('cảm biến siêu âm HC-SR04', 'HC-SR04 ultrasonic sensor'), vung: 'gia', moTa: T('Đo khoảng cách tới vật phía trước (gắn được trước, trái, phải, sau)', 'Measures the distance to an object ahead (mounts front, left, right or back)') },
    doLine: { ten: T('Dò line', 'Line sensor'), tenDay: T('mắt dò line TCRT5000', 'TCRT5000 line sensor'), vung: 'duoi', moTa: T('Phân biệt nền sáng và vạch tối dưới gầm', 'Tells a light floor from a dark line underneath') },
    mau: { ten: T('Màu', 'Color'), tenDay: T('cảm biến màu TCS34725', 'TCS34725 color sensor'), vung: 'duoi', moTa: T('Đo màu của sân (đỏ, lục, lam) bằng đèn trắng', 'Measures the floor color (red, green, blue) under a white light') },
    but: { ten: T('Bút vẽ', 'Pen'), tenDay: T('bút vẽ', 'pen'), vung: 'tam', moTa: T('Vẽ lên sân theo đường xe đi; gắn ở tâm quay giữa hai bánh', 'Draws on the field along the car path; mounts at the turning center between the wheels') },
    cham: { ten: T('Chạm', 'Touch'), tenDay: T('cảm biến chạm', 'touch sensor'), vung: 'duoi', moTa: T('Báo khi tấm cản ở mũi xe bị ép vào', 'Signals when the front bumper is pressed') },
    gyro: { ten: 'Gyro', tenDay: T('cảm biến gyro', 'gyro sensor'), vung: 'nap', moTa: T('Đo góc xe đã quay', 'Measures how far the car has turned') },
    gps: { ten: 'GPS', tenDay: T('mô-đun GPS', 'GPS module'), vung: 'nap', moTa: T('Cho biết toạ độ của xe trên sân', 'Gives the car position on the field') },
    servo: { ten: 'Servo', tenDay: T('servo SG90', 'SG90 servo'), vung: 'nap', moTa: T('Quay tay quay tới góc 0–180° (một cổng động cơ); gắn được siêu âm, laze, dò line, cảm biến màu nhìn xa lên tay quay', 'Turns its arm to 0–180° (one motor port); ultrasonic, laser, line and long-range color sensors can mount on the arm') },
    laze: { ten: 'Laze', tenDay: T('cảm biến laze VL53L1X', 'VL53L1X laser sensor'), vung: 'gia', moTa: T('Đo khoảng cách bằng tia laze tới 4 m, chùm hẹp (gắn lên giá như siêu âm, hoặc lên tay quay servo)', 'Measures distance with a laser beam up to 4 m, narrow beam (mounts on a bracket like the ultrasonic, or on the servo arm)') },
    camera: { ten: 'Camera', tenDay: T('camera OV2640', 'OV2640 camera'), vung: 'gia', moTa: T('Chụp ảnh 100 × 100 điểm, tìm vùng màu (gắn lên giá)', 'Takes 100 × 100 pixel images and finds color blobs (mounts on a bracket)') },
    mauXa: { ten: T('Màu nhìn xa', 'Far color'), tenDay: T('cảm biến màu nhìn xa', 'long-range color sensor'), vung: 'gia', moTa: T('Đọc màu vật phía trước cách tới 30 cm: gắn ở đầu xe (giá phía mũi), bên hông, đuôi hoặc lên tay quay servo', 'Reads the color of objects ahead up to 30 cm away: mounts at the front of the car (front bracket), the sides, the back or on the servo arm') },
    lua: { ten: T('Lửa', 'Flame'), tenDay: T('cảm biến lửa', 'flame sensor'), vung: 'gia', moTa: T('Đo ánh sáng hồng ngoại của ngọn lửa phía trước, từ 0 đến 100. Lại gần gấp đôi thì số tăng gấp bốn; nhìn được 60° mỗi bên nhưng rõ nhất khi hướng thẳng vào lửa', 'Measures infrared light from a flame ahead, 0 to 100. Twice as close reads four times higher; sees up to 60° to each side, strongest straight ahead') },
    mang: { ten: T('Máng thả hộp', 'Kit dispenser'), tenDay: T('máng thả hộp cứu thương', 'rescue kit dispenser'), vung: 'gia', moTa: T('Chứa 4 hộp cứu thương, mỗi lần servo quay 90° thì thả một hộp xuống sân (một cổng động cơ). Gắn ở giá bên trái, bên phải hoặc phía đuôi', 'Holds 4 rescue kits; each 90° servo step drops one onto the field (one motor port). Mounts on the left, right or rear bracket') },
    lidar: { ten: 'Lidar', tenDay: T('lidar LD06', 'LD06 lidar'), vung: 'nap', moTa: T('Quét khoảng cách 360° quanh xe, mỗi độ một số đo, xa tới 12 m', 'Scans distance 360° around the car, one reading per degree, up to 12 m') },
    namCham: { ten: T('Nam châm', 'Magnet'), tenDay: T('nam châm điện KK-P20/15', 'KK-P20/15 electromagnet'), vung: 'gam', moTa: T('Hút vật bằng sắt khi có điện (một cổng động cơ); gắn dưới gầm, hoặc làm đầu công tác của cơ cấu nâng', 'Attracts iron objects while powered (one motor port); mounts under the car, or as the tool on the lift') },
    // Cơ cấu nâng gắn ở mũi xe (coCau: mã trong KIEU_CO) và đầu công tác lắp ở đầu cơ cấu (dau: tên đầu trong cấu hình).
    // Nam châm điện ở trên cũng làm đầu công tác được.
    coTay1: { coCau: 'tay1', ten: T('Cánh tay 1 đoạn', '1-segment arm'), tenDay: T('cánh tay 1 đoạn', '1-segment arm'), vung: 'mui', moTa: T('Quay quanh trục ngang để nâng hạ đầu công tác theo cung tròn (một cổng động cơ)', 'Swings about a crosswise axis, so the tool rises and falls along an arc (one motor port)') },
    coTay2: { coCau: 'tay2', ten: T('Cánh tay 2 đoạn', '2-segment arm'), tenDay: T('cánh tay 2 đoạn', '2-segment arm'), vung: 'mui', moTa: T('Cần cẩu có khớp vai và khớp khuỷu, với được xa và cao hơn (hai cổng động cơ)', 'A crane with shoulder and elbow joints that reaches farther and higher (two motor ports)') },
    coTruot: { coCau: 'truot', ten: T('Thanh trượt', 'Linear lift'), tenDay: T('thanh trượt nâng hạ', 'linear lift'), vung: 'mui', moTa: T('Nâng thẳng đứng tới 6 cm nhờ bánh răng ăn vào thanh răng, đầu công tác luôn nằm ngang (một cổng động cơ)', 'Lifts straight up to 6 cm with a rack and pinion; the tool always stays level (one motor port)') },
    coCoDinh: { coCau: 'coDinh', ten: T('Giá cố định', 'Fixed bracket'), tenDay: T('giá cố định', 'fixed bracket'), vung: 'mui', moTa: T('Giữ đầu công tác cố định trước mũi xe, không nâng hạ', 'Holds the tool in front of the nose without lifting') },
    dauKep: { dau: 'kep', ten: T('Kẹp gắp', 'Gripper'), tenDay: T('kẹp gắp', 'gripper'), vung: 'dauCo', moTa: T('Hai má kẹp trượt song song, mở tới 7 cm (một cổng động cơ)', 'Two jaws slide in parallel and open up to 7 cm (one motor port)') },
    dauLong: { dau: 'long', ten: T('Lồng', 'Cage'), tenDay: T('lồng giữ khối', 'block cage'), vung: 'dauCo', moTa: T('Khung chữ U úp xuống để giữ và kéo khối theo xe; chỉ treo ở đầu cánh tay, không cần cổng', 'A U-shaped frame that drops over a block and drags it along; hangs from an arm only and needs no port') },
    dauConLan: { dau: 'conLan', ten: T('Con lăn hút vật', 'Intake rollers'), tenDay: T('con lăn hút vật', 'intake rollers'), vung: 'dauCo', moTa: T('Hai con lăn quay để cuốn khối vào hoặc đẩy ra; lắp trên thanh trượt hoặc thẳng vào mũi xe (một cổng động cơ)', 'Two spinning rollers pull a block in or push it out; mounts on the linear lift or directly on the nose (one motor port)') },
    dauQuat: { dau: 'quat', ten: T('Quạt thổi', 'Blower fan'), tenDay: T('quạt thổi', 'blower fan'), vung: 'dauCo', moTa: T('Thổi gió về phía trước, tắt được nến cách khoảng 25 cm (một cổng động cơ)', 'Blows air forward and can put out a candle about 25 cm away (one motor port)') },
    dauSung: { dau: 'sung', ten: T('Súng bắn bi', 'Ball launcher'), tenDay: T('súng bắn bi', 'ball launcher'), vung: 'dauCo', moTa: T('Kéo lò xo rồi thả để bắn viên bi ra trước (một cổng động cơ)', 'Draws back a spring and releases it to fire a ball forward (one motor port)') },
    dauCongTac: { dau: 'congTac', ten: T('Công tắc chạm', 'Touch switch'), tenDay: T('công tắc chạm ở đầu tay', 'arm-tip touch switch'), vung: 'dauCo', moTa: T('Báo khi đầu cánh tay chạm vào vật; chỉ gắn ở đầu cánh tay (một cổng cảm biến)', 'Signals when the arm tip touches something; mounts on an arm tip only (one sensor port)') }
  };
  const THU_TU = ['sieuAm', 'laze', 'camera', 'doLine', 'mau', 'mauXa', 'lua', 'cham', 'gyro', 'gps', 'lidar', 'servo', 'but', 'mang',
    'coTay1', 'coTay2', 'coTruot', 'namCham', 'dauKep', 'dauLong', 'dauConLan', 'dauQuat', 'dauSung', 'dauCongTac'];
  // Các nhóm trong khay: mỗi nhóm bắt đầu từ thẻ dau
  const NHOM_KHAY = [{ dau: 'sieuAm', ten: T('Cảm biến', 'Sensors') }, { dau: 'coTay1', ten: T('Nâng hạ', 'Lifts') }, { dau: 'namCham', ten: T('Đầu công tác', 'Tools') }];
  const laCo = (loai) => !!LOAI[loai] && !!(LOAI[loai].coCau || LOAI[loai].dau);
  // tên đầu công tác trong cấu hình (null: không làm đầu công tác được), và ngược lại
  const dauCua = (loai) => loai == 'namCham' ? 'namCham' : LOAI[loai].dau || null;
  const loaiDau = (dau) => dau == 'namCham' ? 'namCham' : Object.keys(LOAI).find((l) => LOAI[l].dau == dau);
  const loiGam = (x, z, ds, coBut, loai) => L.loiGam(x, z, ds, coBut, loai, self.cauHinh.banh);
  const laGia = (loai) => !!LOAI[loai] && LOAI[loai].vung == 'gia';
  const TEN_VUNG = T({ gam: 'gầm xe', duoi: 'thanh dưới mũi xe', gia: 'giá cảm biến', 'gia:truoc': 'giá phía mũi', 'gia:trai': 'giá bên trái', 'gia:phai': 'giá bên phải', 'gia:sau': 'giá phía đuôi', nap: 'nắp mạch chủ', tam: 'tâm quay giữa hai bánh', mui: 'chỗ gắn cơ cấu nâng ở mũi xe', dauCo: 'đầu cơ cấu nâng' },
    { gam: 'underside', duoi: 'front bar', gia: 'sensor bracket', 'gia:truoc': 'front bracket', 'gia:trai': 'left bracket', 'gia:phai': 'right bracket', 'gia:sau': 'rear bracket', nap: 'main board cover', tam: 'turning center between the wheels', mui: 'lift mount on the nose', dauCo: 'end of the lift' });
  // vùng v có nhận được loại cảm biến này không
  const hopVung = (loai, v) => !!v && (LOAI[loai].vung == 'gia' ? v.indexOf('gia:') == 0 : v == LOAI[loai].vung || ((loai == 'doLine' || loai == 'mau') && v == 'gam') || (loai == 'namCham' && v == 'dauCo'));
  // mô-đun m (trong cấu hình hoặc bóng thử) có nằm dưới gầm không: chỉ mô-đun dưới gầm có toạ độ z
  const laGam = (m) => !!m && (m.loai == 'doLine' || m.loai == 'mau' || m.loai == 'namCham') && m.z != null;
  const SON_GOC = { khung: '#b9c0c7', canGat: '#f07a1a', vanh: '#f09c0d' };
  const TEN_SON = T({ khung: 'Khung', canGat: 'Tấm cản', vanh: 'Vành bánh' }, { khung: 'Frame', canGat: 'Bumper', vanh: 'Wheel rims' });
  const TEN_MAU = T({ '#c62828': 'đỏ', '#ef6c00': 'cam', '#f9a825': 'vàng', '#2e7d32': 'xanh lá', '#00838f': 'xanh ngọc', '#1565c0': 'xanh dương', '#6a1b9a': 'tím', '#d81b60': 'hồng', '#263238': 'đen', '#eceff1': 'trắng' },
    { '#c62828': 'red', '#ef6c00': 'orange', '#f9a825': 'yellow', '#2e7d32': 'green', '#00838f': 'teal', '#1565c0': 'blue', '#6a1b9a': 'purple', '#d81b60': 'pink', '#263238': 'black', '#eceff1': 'white' });

  // Sơ đồ: đơn vị cm, x sang phải, z (phía trước xe) hướng lên trên màn hình.
  // Thân xe và nắp mạch vẽ đúng tỉ lệ. Thanh dưới mũi và giá siêu âm vẽ tách ra phía trước (kiểu hình vẽ
  // tháo rời); thanh dưới mũi phóng to theo chiều ngang KX lần để dễ kéo thả bằng chuột lẫn ngón tay.
  const Z_MUI = 22.0;                                     // hết phần vẽ xe; phía trên là hai ô cơ cấu nâng
  const SD = { x0: -10.2, x1: 10.2, z0: -9.2, z1: 28.0 };
  const SD_GAM = { x0: -7.5, x1: 7.5, z0: -6.6, z1: 16.35 };     // nhìn gầm: phóng to
  const Y = (z) => -z;
  const KX = 2.4, ZB = 13.4, TI_LE_DUOI = 1.8;           // thanh dưới mũi: x sơ đồ = KX · x thật
  const ZG = 16.9;                                        // giá siêu âm phía mũi (đúng tỉ lệ): đường mặt trước thanh giá trên sơ đồ
  const VUNG = {
    duoi: { x0: -8.6, x1: 8.6, z0: ZB - 2.2, z1: ZB + 2.2 },
    'gia:truoc': { x0: -4.9, x1: 4.9, z0: ZG - 0.45, z1: Z_MUI },
    'gia:sau': { x0: -4.9, x1: 4.9, z0: SD.z0, z1: -4.05 },
    'gia:trai': { x0: SD.x0 + 0.1, x1: -4.55, z0: -4.6, z1: 8.6 },
    'gia:phai': { x0: 4.55, x1: SD.x1 - 0.1, z0: -4.6, z1: 8.6 },
    // cơ cấu nâng ở mũi và đầu công tác: vẽ tách ra phía trước thành hai ô nối nhau
    mui: { x0: -9.9, x1: -0.9, z0: 22.7, z1: 27.5 },
    dauCo: { x0: 0.9, x1: 9.9, z0: 22.7, z1: 27.5 },
    nap: { x0: L.NAP.x0, x1: L.NAP.x1, z0: L.NAP.z0, z1: L.NAP.z1 },
    // tâm quay (điểm giữa trục hai bánh): chỗ duy nhất gắn bút vẽ
    tam: { x0: -1.3, x1: 1.3, z0: -3.4, z1: 0.35 },
    // gầm xe (chỉ ở chế độ nhìn gầm): đúng tỉ lệ, cả mạch đầu đo lẫn ổ cắm phía sau nằm gọn dưới tấm đáy
    gam: { x0: -L.GAM.x - L.GAM.nuaRong, x1: L.GAM.x + L.GAM.nuaRong, z0: -4.0, z1: L.GAM.z1 + L.GAM.nuaDai }
  };
  const BIEN_HUT = { gam: 0.8, duoi: 0.9, 'gia:truoc': 0.6, 'gia:sau': 0.6, 'gia:trai': 0.4, 'gia:phai': 0.4, nap: 1.0, tam: 1.5, mui: 0.4, dauCo: 0.4 };      // vùng nhận rộng thêm ra ngoài khung (cm sơ đồ)
  const HUT = 1.5;                                        // bán kính hút tới chỗ trống gần nhất (cm thật)

  const GOI_Y = T('Kéo cảm biến vào vùng gắn trên xe. Kéo ra ngoài bảng để tháo. Giữ Alt để đặt mịn hơn.', 'Drag a sensor onto a mounting area on the car. Drag it off the panel to remove it. Hold Alt for finer placement.');

  this.dangMo = false;
  this.cauHinh = null;
  let $bang = null, dangCam = null, keo = null, xoay = null, henDung = null, dangDung = false, canDungLai = false, camTruoc = null;
  let xemTruoc = null;       // kết quả đang vẽ thử (lúc kéo hoặc lúc cầm rê chuột)
  let xemGam = false;        // sơ đồ đang nhìn gầm xe (từ dưới lên) thay vì nhìn từ trên xuống
  let chon = null;           // khoá mô-đun đang chọn (bảng thuộc tính hiện thông số của nó); null: cả xe
  let lichSu = [], lamLai = [];   // các cấu hình trước đó (hoàn tác) và các cấu hình vừa hoàn tác (làm lại)
  const SO_BUOC_LUU = 30;

  // ---------- Lưu, đọc cấu hình ----------
  function docLuu() {
    try { let c = JSON.parse(localStorage.getItem(KHOA)); return c && typeof c == 'object' ? L.chuanHoaCauHinh(c) : null; } catch (e) { return null; }
  }
  // Trong bài học, xe đã sửa lưu riêng cho bài đó (chon-xe.js), không đụng tới bản lắp dùng ngoài bài
  const xeBai = () => trongBai() && SRA.chonXe || null;
  function luu(c) { if (xeBai()) { xeBai().luu(c); return; } try { localStorage.setItem(KHOA, JSON.stringify(c)); } catch (e) { /* trình duyệt chặn: vẫn dùng được trong phiên này */ } }
  function xoaLuu() { try { localStorage.removeItem(KHOA); } catch (e) {} }

  // Ghi cấu hình lắp vào một bản robot (tệp mẫu hoặc robot đang dùng): mô tả, kích thước, cổng
  function ghiVaoRobot(opt, c) {
    let banLap = L.lapXe(c), kl = L.tinhXe(banLap);
    Object.assign(opt, L.moTaRobot(banLap, kl));
    return { banLap: banLap, kl: kl };
  }
  // Gọi khi tệp mẫu của xe vừa nạp (xe.js): dùng lại bản lắp đã lưu của người dùng
  this.apVaoMau = function(mau) {
    let c = docLuu();
    if (mau && mau.name == TEN_ROBOT && c) ghiVaoRobot(mau, c);
  };

  const laXe = () => typeof robot != 'undefined' && robot.options && !!robot.options.sraXe;
  const trongBai = () => typeof SRA != 'undefined' && !!SRA.bai;
  this.dungDuoc = () => laXe() || !trongBai();

  // ---------- Cấu hình: mô-đun và vị trí ----------
  // Mỗi mô-đun đang gắn có một khoá: 'duoi:i', 'tren:i', 'gam:i' (i: thứ tự trái sang phải trong vùng), 'sa:<giá>',
  // 'co' (cơ cấu nâng ở mũi), 'co:dau' (đầu công tác của nó)
  const tho = (c) => ({ banh: c.banh, but: c.but, co: c.co ? Object.assign({}, c.co) : null, ir: c.ir, nghiengIR: c.nghiengIR, caoIR: c.caoIR, sa: c.sa.map((m) => Object.assign({}, m)), son: Object.assign({}, c.son),
    duoi: c.duoi.map((m) => Object.assign({}, m)), tren: c.tren.map((m) => Object.assign({}, m, m.gan ? { gan: m.gan.slice() } : {})), gam: c.gam.map((m) => Object.assign({}, m)) });
  // servo trên nắp và các cảm biến gắn trên tay quay của nó (khoá 'servo:i', i là điểm gắn)
  const servoCua = (c) => c.tren.find((m) => m.loai == 'servo') || null;
  const soGanServo = (c, loai) => { let sv = servoCua(c); return sv ? sv.gan.filter((x) => x && (!loai || x == loai)).length : 0; };
  // giữ hướng lắp, tay quay, cảm biến của servo khi dời servo sang chỗ khác
  const kemServo = (p, nguon) => p.loai == 'servo' && nguon ? Object.assign(p, { nghieng: nguon.nghieng, xoay: nguon.xoay, tay: nguon.tay, gan: (nguon.gan || []).slice() }) : p;
  const DS_KHOA = ['duoi', 'tren', 'gam'];
  function layMoDun(c, khoa) {
    if (!khoa || khoa == 'khay') return null;
    if (khoa.indexOf('sa:') == 0) { let m = c.sa.find((n) => 'sa:' + n.gia == khoa); return m ? Object.assign({ loai: 'sieuAm' }, m) : null; }
    if (khoa == 'but') return c.but ? { loai: 'but', x: 0, z: 0 } : null;
    if (khoa == 'co') return c.co ? { loai: Object.keys(LOAI).find((l) => LOAI[l].coCau == maCo(c.co)), co: khoa } : null;
    if (khoa == 'co:dau') return c.co && c.co.dau ? { loai: loaiDau(c.co.dau), co: khoa } : null;
    if (khoa.indexOf('servo:') == 0) { let sv = servoCua(c), i = Number(khoa.slice(6)); return sv && sv.gan[i] ? { loai: sv.gan[i], servo: i } : null; }
    let p = khoa.split(':'), ds = DS_KHOA.indexOf(p[0]) >= 0 ? c[p[0]] : [];
    return ds[Number(p[1])] || null;
  }
  function demLoai(c, loai) {
    if (laGia(loai)) return c.sa.filter((m) => (m.loai || 'sieuAm') == loai).length + soGanServo(c, loai);
    if (loai == 'but') return c.but ? 1 : 0;
    if (laCo(loai)) return c.co && (LOAI[loai].coCau ? maCo(c.co) == LOAI[loai].coCau : c.co.dau == LOAI[loai].dau) ? 1 : 0;
    // cảm biến màu trên cơ cấu: cạnh nam châm là loại nhìn xuống, trên lồng là loại nhìn xa
    let dau = c.co && (c.co.dau == loai || (c.co.mau && loai == (c.co.dau == 'long' ? 'mauXa' : 'mau'))) ? 1 : 0;      // trên cơ cấu công tác
    return c.duoi.concat(c.tren, c.gam).filter((m) => m.loai == loai).length + soGanServo(c, loai) + dau;
  }
  const tongMoDun = (c) => c.sa.length + c.duoi.length + c.tren.length + c.gam.length + soGanServo(c) + (c.but ? 1 : 0) + L.soOCo(c.co);
  const demDuoi = (c, loai) => c.duoi.filter((m) => m.loai == loai).length;
  const conLai = (c, loai) => (laCo(loai) ? 1 : L.TOI_DA[loai]) - demLoai(c, loai);
  const hetO = (c) => tongMoDun(c) >= L.SO_O;
  const LOI_CHAM_CO = T('Cơ cấu công tác đang chiếm mũi xe nên không lắp được tấm cản của cảm biến chạm. Tháo cơ cấu trước.', 'The front tool mechanism takes up the nose, so the touch sensor bumper cannot fit. Remove the mechanism first.');
  const LOI_HET_O = T('Mạch chủ chỉ có ' + L.SO_O + ' ổ cắm và đã cắm đủ. Tháo bớt một cảm biến trước.', 'The main board has only ' + L.SO_O + ' sockets and they are all in use. Remove a sensor first.');
  const LOI_MANG_TRUOC = T('Máng thả hộp không gắn được ở mũi xe, vì xe sẽ cán lên hộp vừa thả. Gắn ở giá bên trái, bên phải hoặc phía đuôi.', 'The kit dispenser cannot go on the nose, because the car would run over the kit it just dropped. Use the left, right or rear bracket.');
  // Khoá của mô-đun loai ở vị trí (x, z) trong cấu hình c
  function timKhoa(c, loai, x, z) {
    if (laGia(loai)) return c.sa.some((m) => m.gia == x) ? 'sa:' + x : null;      // x: tên giá
    if (loai == 'but') return c.but ? 'but' : null;
    let ten = (loai == 'doLine' || loai == 'mau' || loai == 'namCham') && z != null ? 'gam' : (LOAI[loai].vung == 'duoi' ? 'duoi' : 'tren'), ds = c[ten];
    let i = ds.findIndex((m) => m.loai == loai && Math.abs(m.x - x) < 1e-6 && (z == null || Math.abs(m.z - z) < 1e-6));
    return i < 0 ? null : ten + ':' + i;
  }
  function boMoDun(c, khoa) {
    if (khoa == 'but') { c.but = false; return; }
    if (khoa == 'co') { c.co = null; return; }
    if (khoa == 'co:dau') { if (c.co.loai == 'coDinh') c.co = null; else { c.co.dau = null; c.co.mau = false; } return; }
    if (khoa.indexOf('sa:') == 0) { c.sa = c.sa.filter((m) => 'sa:' + m.gia != khoa); return; }
    if (khoa.indexOf('servo:') == 0) { let sv = servoCua(c); if (sv) sv.gan[Number(khoa.slice(6))] = null; return; }
    let p = khoa.split(':');
    c[p[0]].splice(Number(p[1]), 1);
  }

  const lam = (x, b) => Math.round(x / b) * b;
  const tron2 = (x) => Math.round(x * 100) / 100;
  const kep = (x, a, b) => Math.max(a, Math.min(b, x));
  const soViet = (x) => String(tron2(x)).replace('.', T(',', '.')).replace('-', '−');

  // Tìm chỗ thả cho loai khi con trỏ ở vị trí thật diem = {vung, x, z} (z chỉ dùng cho nắp).
  // tu: khoá chỗ đang gắn, hoặc 'khay'. buoc: bước lưới (cm).
  // Trả về { c, den, doi, tb } nếu thả được (c: cấu hình mới đã chuẩn hoá, den: khoá mô-đun vừa đặt,
  // doi: khoá mô-đun bị đẩy sang chỗ khác nếu có), hoặc { loi } kèm câu giải thích.
  function timCho(loai, tu, diem, buoc) {
    let c0 = self.cauHinh, vung = LOAI[loai].vung;
    if (!diem) return { loi: '' };
    if (!hopVung(loai, diem.vung)) return { loi: lyDoKhongNhan(diem.vung, loai) };
    if (diem.vung == 'mui' || diem.vung == 'dauCo') return ghepCo(loai, tu);
    let goc = layMoDun(c0, tu);                           // mô-đun đang kéo (null nếu từ khay)
    let c = tho(c0);
    if (goc) boMoDun(c, tu);
    let ketQua = (cMoi, ten, toaDo, doi, tb) => {
      let cc = L.chuanHoaCauHinh(cMoi);
      let den = timKhoa(cc, loai, toaDo.x, toaDo.z);
      if (!den) return { loi: T('Không đặt được ở đây.', 'Cannot place it here.') };
      if (JSON.stringify(cc) == JSON.stringify(c0) && tu == den) return { loi: '', khongDoi: true, den: den, c: cc };
      return { c: cc, den: den, doi: doi ? timKhoa(cc, doi.loai, doi.x, doi.z) : null, tb: tb };
    };
    let tuKhay = !goc;
    if (tuKhay && conLai(c0, loai) <= 0) {
      return { loi: T('Trong khay không còn ', 'No more in the tray: ') + LOAI[loai].tenDay + '.' };
    }
    if (tuKhay && hetO(c0)) return { loi: LOI_HET_O };

    if (vung == 'gia') {
      let gia = diem.vung.slice(4), tenGia = TEN_VUNG[diem.vung];
      if (!L.giaNhan(loai, gia)) return { loi: LOI_MANG_TRUOC };
      let dangCo = c.sa.find((m) => m.gia == gia);         // giá đích đã có cảm biến khác (không kể cái đang kéo)
      let gocXoay = goc && goc.gia == gia ? goc.goc : (dangCo ? dangCo.goc : 0);
      let gh = L.gioiHanU(gia, gocXoay), u = tron2(kep(lam(diem.u, buoc), gh[0], gh[1]));
      let doi = null;
      if (dangCo) {
        if (!goc) return { loi: viet(tenGia) + T(' đã có ', ' already has a ') + LOAI[dangCo.loai || 'sieuAm'].tenDay + T('. Mỗi giá gắn một mô-đun; kéo vào giá khác còn trống.', '. One module per bracket; drag it to a free bracket.') };
        if (!L.giaNhan(dangCo.loai, goc.gia)) return { loi: LOI_MANG_TRUOC };
        // đổi chỗ: cảm biến đang ở giá đích chuyển sang giá của cảm biến đang kéo
        c.sa = c.sa.filter((m) => m.gia != gia);
        let gh2 = L.gioiHanU(goc.gia, goc.goc);
        doi = { gia: goc.gia, loai: dangCo.loai, u: tron2(kep(goc.u, gh2[0], gh2[1])), goc: goc.goc, cao: goc.cao };      // độ cao gắn với giá: mỗi giá giữ độ cao của mình
        c.sa.push(doi);
      }
      c.sa.push({ gia: gia, loai: loai, u: u, goc: gocXoay, cao: goc && goc.gia == gia ? goc.cao : (dangCo ? dangCo.cao : null) });
      let cc = L.chuanHoaCauHinh(c), den = 'sa:' + gia;
      if (JSON.stringify(cc) == JSON.stringify(c0) && tu == den) return { loi: '', khongDoi: true, den: den, c: cc };
      return { c: cc, den: den, doi: doi ? 'sa:' + doi.gia : null,
        tb: doi ? T('Đã đổi chỗ hai mô-đun trên giá.', 'Swapped the two bracket modules.') : T('Đã gắn ', 'Mounted the ') + LOAI[loai].tenDay + T(' lên ', ' on the ') + tenGia + ', ' + (L.GIA[gia].truc == 'x' ? 'x' : 'z') + ' = ' + soViet(u) + ' cm.' + ghiNang(goc && goc.gia == gia ? goc.cao : null, cc, gia) };
    }

    if (diem.vung == 'tam') {
      if (c.but) return { loi: T('Xe đã có bút vẽ.', 'The car already has a pen.') };
      c.but = true;
      let cc = L.chuanHoaCauHinh(c);
      for (let m of cc.gam) if (loiGam(m.x, m.z, [], true)) return { loi: T('Một mắt dò line dưới gầm đang chiếm chỗ ống giữ bút ở tâm xe. Dời mắt đó đi trước.', 'An underside line sensor is in the way of the pen holder at the center. Move it first.') };
      return ketQua(c, 'but', { x: 0, z: 0 }, null, T('Đã gắn bút vẽ ở tâm quay. Hộp pin dời lên phía mũi để nhường chỗ cho ống giữ bút.', 'Mounted the pen at the turning center. The battery box moved toward the nose to make room for the pen holder.'));
    }

    if (diem.vung == 'gam') {
      let G = L.GAM, p0 = { loai: loai, x: tron2(kep(lam(diem.x, buoc), -G.x, G.x)), z: tron2(kep(lam(diem.z, buoc), G.z0, G.z1)) };
      // thả ngay lên mắt dò line khác dưới gầm (kéo từ gầm): đổi chỗ hai mắt
      let tren = c.gam.findIndex((m) => Math.abs(diem.x - m.x) < G.nuaRong && diem.z > m.z - G.nuaDai - 1.9 && diem.z < m.z + G.nuaDai);
      if (tren >= 0 && goc && laGam(goc)) {
        let m = c.gam[tren], ds = c.gam.slice(); ds.splice(tren, 1);
        let moi = { loai: loai, x: m.x, z: m.z }, cu = { loai: m.loai, x: goc.x, z: goc.z };
        if (!loiGam(moi.x, moi.z, ds, c.but, moi.loai) && !loiGam(cu.x, cu.z, ds.concat([moi]), c.but, cu.loai)) {
          c.gam = ds.concat([moi, cu]);
          return ketQua(c, 'gam', moi, cu, T('Đã đổi chỗ hai mô-đun dưới gầm.', 'Swapped the two underside modules.'));
        }
      }
      if (c.gam.length >= G.toiDa) return { loi: T('Gầm xe gắn tối đa ' + G.toiDa + ' mô-đun.', 'The underside holds at most ' + G.toiDa + ' modules.') };
      if (loai == 'namCham' && c.gam.some((m) => m.loai == 'namCham')) return { loi: T('Gầm xe gắn một nam châm điện.', 'Only one electromagnet fits under the car.') };
      let n = Math.round(HUT / buoc), ung = [];
      for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) {
        let p = { loai: loai, x: tron2(p0.x + i * buoc), z: tron2(p0.z + j * buoc) };
        if (Math.hypot(i, j) * buoc <= HUT + 1e-6) ung.push({ p: p, d: Math.hypot(p.x - diem.x, p.z - diem.z) });
      }
      ung.sort((a, b) => a.d - b.d);
      for (let u of ung) {
        if (loiGam(u.p.x, u.p.z, c.gam, c.but, loai)) continue;
        c.gam.push(u.p);
        return ketQua(c, 'gam', u.p, null, T('Đã gắn ', 'Mounted the ') + LOAI[loai].tenDay + T(' dưới gầm xe, x = ', ' under the car, x = ') + soViet(u.p.x) + ' cm, z = ' + soViet(u.p.z) + ' cm.');
      }
      return { loi: loiGam(p0.x, p0.z, c.gam, c.but, loai) || T('Không còn chỗ trống ở đây.', 'No free space here.') };
    }

    if (diem.vung == 'duoi') {
      if (loai == 'cham' && c.co) return { loi: LOI_CHAM_CO };
      if (demDuoi(c, loai) >= L.TOI_DA_DUOI[loai] && !c.duoi.some((m) => Math.abs(m.x - diem.x) < 0.7 && m.loai == loai)) {
        return { loi: T('Thanh dưới mũi gắn tối đa ' + L.TOI_DA_DUOI[loai] + ' ' + LOAI[loai].tenDay + '.', 'The front bar holds at most ' + L.TOI_DA_DUOI[loai] + ' × ' + LOAI[loai].tenDay + '.') + (loai == 'doLine' ? T(' Chuyển sang "Nhìn gầm xe" để gắn thêm mắt dưới gầm.', ' Switch to "Underside view" to add more sensors under the car.') : '') };
      }
      let lim = L.X_DUOI[loai], x0 = tron2(kep(lam(diem.x, buoc), -lim, lim));
      // thả ngay lên một mô-đun khác: đổi chỗ (kéo từ xe) hoặc thay thế (kéo từ khay)
      let tren = c.duoi.findIndex((m) => Math.abs(m.x - diem.x) < 0.7);
      if (tren >= 0) {
        let m = c.duoi[tren];
        if (goc && LOAI[goc.loai].vung == 'duoi' && !laGam(goc)) {
          let ds = c.duoi.slice(); ds.splice(tren, 1);
          let moi = { loai: loai, x: m.x }, cu = { loai: m.loai, x: goc.x };
          if (!L.loiDuoi(loai, moi.x, ds) && !L.loiDuoi(m.loai, cu.x, ds.concat([moi]))) {
            c.duoi = ds.concat([moi, cu]);
            return ketQua(c, 'duoi', moi, cu, T('Đã đổi chỗ ', 'Swapped the ') + LOAI[loai].tenDay + T(' và ', ' and the ') + LOAI[m.loai].tenDay + '.');
          }
        } else if (!goc) {
          let ds = c.duoi.slice(); ds.splice(tren, 1);
          let cc = { loai: loai, x: m.x };
          if ((m.loai == loai || conLai(c0, loai) > 0) && !L.loiDuoi(loai, cc.x, ds)) {
            c.duoi = ds.concat([cc]);
            return ketQua(c, 'duoi', cc, null, T('Đã thay ', 'Replaced the ') + LOAI[m.loai].tenDay + T(' bằng ', ' with the ') + LOAI[loai].tenDay + '. ' + viet(LOAI[m.loai].tenDay) + T(' trở về khay.', ' went back to the tray.'));
          }
        }
      }
      // hút tới chỗ trống gần nhất
      let n = Math.round(HUT / buoc);
      for (let k = 0; k <= n; k++) {
        for (let s of k ? [1, -1].sort((a, b) => Math.abs(x0 + a * k * buoc - diem.x) - Math.abs(x0 + b * k * buoc - diem.x)) : [1]) {
          let x = tron2(x0 + s * k * buoc);
          if (L.loiDuoi(loai, x, c.duoi)) continue;
          c.duoi.push({ loai: loai, x: x });
          return ketQua(c, 'duoi', { x: x }, null, T('Đã gắn ', 'Mounted the ') + LOAI[loai].tenDay + T(' dưới mũi xe, ', ' under the nose, ') + moTaX(x) + '.');
        }
      }
      return { loi: L.loiDuoi(loai, x0, c.duoi) || T('Không còn chỗ trống ở đây.', 'No free space here.') };
    }

    // vung == 'nap'
    let mi = L.mienNap(loai);
    let p0 = { loai: loai, x: tron2(kep(lam(diem.x, buoc), mi.x0, mi.x1)), z: tron2(kep(lam(diem.z, buoc), mi.z0, mi.z1)) };
    let tren = c.tren.findIndex(function(m) { let k = L.KHUON_NAP[m.loai]; return Math.abs(diem.x - m.x) < k.nx && diem.z > m.z + k.z0 && diem.z < m.z + k.z1; });
    if (tren >= 0) {
      let m = c.tren[tren], ds = c.tren.slice(); ds.splice(tren, 1);
      let miM = L.mienNap(m.loai);
      if (goc) {
        let moi = kemServo({ loai: loai, x: tron2(kep(m.x, mi.x0, mi.x1)), z: tron2(kep(m.z, mi.z0, mi.z1)) }, goc);
        let cu = kemServo({ loai: m.loai, x: tron2(kep(goc.x, miM.x0, miM.x1)), z: tron2(kep(goc.z, miM.z0, miM.z1)) }, m);
        if (!L.loiNap(moi, ds) && !L.loiNap(cu, ds.concat([moi]))) {
          c.tren = ds.concat([moi, cu]);
          return ketQua(c, 'tren', moi, cu, T('Đã đổi chỗ ', 'Swapped the ') + LOAI[loai].tenDay + T(' và ', ' and the ') + LOAI[m.loai].tenDay + '.');
        }
      } else {
        let moi = { loai: loai, x: tron2(kep(m.x, mi.x0, mi.x1)), z: tron2(kep(m.z, mi.z0, mi.z1)) };
        if (!L.loiNap(moi, ds)) {
          c.tren = ds.concat([moi]);
          return ketQua(c, 'tren', moi, null, T('Đã thay ', 'Replaced the ') + LOAI[m.loai].tenDay + T(' bằng ', ' with the ') + LOAI[loai].tenDay + '. ' + viet(LOAI[m.loai].tenDay) + T(' trở về khay.', ' went back to the tray.'));
        }
      }
    }
    let n = Math.round(HUT / buoc), ung = [];
    for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) {
      let p = kemServo({ loai: loai, x: tron2(p0.x + i * buoc), z: tron2(p0.z + j * buoc) }, goc);
      let d = Math.hypot(p.x - diem.x, p.z - diem.z);
      if (Math.hypot(i, j) * buoc <= HUT + 1e-6) ung.push({ p: p, d: d });
    }
    ung.sort((a, b) => a.d - b.d);
    for (let u of ung) {
      if (L.loiNap(u.p, c.tren)) continue;
      c.tren.push(u.p);
      return ketQua(c, 'tren', u.p, null, T('Đã gắn ', 'Mounted the ') + LOAI[loai].tenDay + T(' lên nắp mạch chủ.', ' on the main board cover.'));
    }
    return { loi: L.loiNap(p0, c.tren) || T('Không còn chỗ trống ở đây.', 'No free space here.') };
  }
  const viet = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  const moTaX = (x) => Math.abs(x) < 1e-6 ? T('ngay giữa', 'in the middle') : T('cách giữa ' + soViet(Math.abs(x)) + ' cm về bên ' + (x < 0 ? 'trái' : 'phải'), soViet(Math.abs(x)) + ' cm ' + (x < 0 ? 'left' : 'right') + ' of the middle');

  // Tháo mô-đun ở khoá tu về khay
  function thao(tu) {
    if (tu == 'co' || (tu == 'co:dau' && self.cauHinh.co && self.cauHinh.co.loai == 'coDinh')) return datCo(null);
    if (tu == 'co:mau') return datCo(Object.assign({}, self.cauHinh.co, { mau: false }));
    let c0 = self.cauHinh, m = layMoDun(c0, tu);
    if (!m) return null;
    let c = tho(c0); boMoDun(c, tu);
    return { c: L.chuanHoaCauHinh(c), boChon: true, tb: T('Đã tháo ', 'Removed the ') + LOAI[m.loai].tenDay + '.' };
  }
  // Tự gắn loai vào chỗ trống đầu tiên (dùng cho phím Enter trên thẻ khay)
  function tuGan(loai) {
    if (conLai(self.cauHinh, loai) <= 0) return { loi: T('Trong khay không còn ', 'No more in the tray: ') + LOAI[loai].tenDay + '.' };
    let vung = LOAI[loai].vung;
    if (laCo(loai)) return ghepCo(loai, 'khay');
    if (hetO(self.cauHinh)) return { loi: LOI_HET_O };
    if (vung == 'tam') return timCho(loai, 'khay', { vung: 'tam', x: 0, z: 0 }, 0.5);
    if (vung == 'gia') {
      let gia = L.DS_GIA.find((g) => L.giaNhan(loai, g) && !self.cauHinh.sa.some((m) => m.gia == g)) || 'sau';
      return timCho(loai, 'khay', { vung: 'gia:' + gia, u: L.GIA[gia].u ? 1.5 : 0 }, 0.5);
    }
    if (vung == 'gam' || (vung == 'duoi' && (xemGam || demDuoi(self.cauHinh, loai) >= L.TOI_DA_DUOI[loai]) && (loai == 'doLine' || loai == 'mau'))) {
      // đang nhìn gầm, hoặc thanh dưới mũi đã đủ mắt: gắn dưới gầm, thử từ giữa xe ra hai bên
      for (let z of [4, 6, 2, 8, 0]) for (let x of [0, -1.5, 1.5, -3, 3, -3.75, 3.75]) {
        if (!loiGam(x, z, self.cauHinh.gam, self.cauHinh.but, loai)) return timCho(loai, 'khay', { vung: 'gam', x: x, z: z }, 0.5);
      }
      return { loi: T('Gầm xe không còn chỗ trống.', 'No free space under the car.') };
    }
    if (vung == 'duoi') {
      if (loai == 'cham' && self.cauHinh.co) return { loi: LOI_CHAM_CO };
      if (demDuoi(self.cauHinh, loai) >= L.TOI_DA_DUOI[loai]) return { loi: T('Thanh dưới mũi đã đủ ' + LOAI[loai].tenDay + '.', 'The front bar is full of ' + LOAI[loai].tenDay + 's.') };
      for (let k = 0; k <= 2 * L.X_DUOI[loai]; k++) {
        for (let x of k ? [-k * 0.5, k * 0.5] : [0]) {
          if (Math.abs(x) > L.X_DUOI[loai] || L.loiDuoi(loai, x, self.cauHinh.duoi)) continue;
          return timCho(loai, 'khay', { vung: 'duoi', x: x }, 0.5);
        }
      }
      return { loi: T('Thanh dưới mũi không còn chỗ trống.', 'No free space on the front bar.') };
    }
    // trên nắp: thử chỗ của bản cũ (gyro bên trái, GPS bên phải) trước, rồi bên kia, rồi tìm quanh đó
    let mac = loai == 'gyro' ? L.X_NAP : L.X_NAP.slice().reverse();
    for (let x of mac) {
      let p = { loai: loai, x: x, z: L.KHUON_NAP[loai].z };
      if (L.loiNap(p, self.cauHinh.tren)) continue;
      let c = tho(self.cauHinh); c.tren.push(p);
      let cc = L.chuanHoaCauHinh(c);
      return { c: cc, den: timKhoa(cc, loai, p.x, p.z), tb: T('Đã gắn ', 'Mounted the ') + LOAI[loai].tenDay + T(' lên nắp mạch chủ.', ' on the main board cover.') };
    }
    return timCho(loai, 'khay', { vung: 'nap', x: mac[0], z: L.KHUON_NAP[loai].z }, 0.5);
  }
  // Dời mô-đun ở khoá tu đi (dx, dz) cm; nếu chỗ mới bị chiếm thì nhảy qua mô-đun bên cạnh
  function nhich(tu, dx, dz) {
    let m = layMoDun(self.cauHinh, tu);
    if (!m) return null;
    if (m.loai == 'but') return { loi: T('Bút vẽ chỉ gắn được ở tâm quay.', 'The pen only mounts at the turning center.') };
    if (m.co) return { loi: T('Cơ cấu nâng và đầu công tác chỉ có một chỗ gắn, không dời được.', 'The lift and its tool have a single mounting place, so they cannot be moved.') };
    let c = tho(self.cauHinh); boMoDun(c, tu);
    for (let k = 1; k <= 40; k++) {
      if (laGia(m.loai)) {
        let doc = L.GIA[m.gia].truc == 'z', d = doc ? dz : dx, gh = L.gioiHanU(m.gia, m.goc), u = tron2(m.u + d);
        if (d == 0) return null;
        if (u < gh[0] - 1e-6 || u > gh[1] + 1e-6) return { loi: viet(LOAI[m.loai].tenDay) + T(' đã ra tới mép giá.', ' is at the edge of the bracket.') };
        c.sa.push({ gia: m.gia, loai: m.loai, u: u, goc: m.goc, cao: m.cao });
        let cc = L.chuanHoaCauHinh(c);
        return { c: cc, den: tu, tb: LOAI[m.loai].ten + ' ' + L.GIA[m.gia].ten + T(' ở ', ' at ') + (doc ? 'z' : 'x') + ' = ' + soViet(u) + ' cm.' + ghiNang(m.cao, cc, m.gia) };
      }
      if (laGam(m)) {
        let x = tron2(m.x + k * dx), z = tron2(m.z + k * dz), G = L.GAM;
        if (loiGam(x, z, [], false, m.loai)) return { loi: loiGam(x, z, [], false, m.loai) };
        if (loiGam(x, z, c.gam, c.but, m.loai)) { if (k * Math.abs(dz) > 3 || k * Math.abs(dx) > 4) return { loi: loiGam(x, z, c.gam, c.but, m.loai) }; continue; }
        c.gam.push({ loai: m.loai, x: x, z: z });
        let cc = L.chuanHoaCauHinh(c);
        return { c: cc, den: timKhoa(cc, m.loai, x, z), tb: viet(LOAI[m.loai].tenDay) + T(' dưới gầm ở x = ', ' under the car at x = ') + soViet(x) + ' cm, z = ' + soViet(z) + ' cm.' };
      }
      if (LOAI[m.loai].vung == 'duoi') {
        let x = tron2(m.x + k * dx);
        if (Math.abs(x) > L.X_DUOI[m.loai] + 1e-6 || dx == 0) return { loi: L.loiDuoi(m.loai, x, []) || '' };
        if (L.loiDuoi(m.loai, x, c.duoi)) continue;
        c.duoi.push({ loai: m.loai, x: x });
        let cc = L.chuanHoaCauHinh(c);
        return { c: cc, den: timKhoa(cc, m.loai, x), tb: viet(LOAI[m.loai].tenDay) + ' ' + moTaX(x) + '.' };
      }
      let p = kemServo({ loai: m.loai, x: tron2(m.x + k * dx), z: tron2(m.z + k * dz) }, m), mi = L.mienNap(m.loai);
      if (p.x < mi.x0 - 1e-6 || p.x > mi.x1 + 1e-6 || p.z < mi.z0 - 1e-6 || p.z > mi.z1 + 1e-6) return { loi: T('Mô-đun đã ra tới mép nắp mạch chủ.', 'The module is at the edge of the main board cover.') };
      if (L.loiNap(p, c.tren)) continue;
      c.tren.push(p);
      let cc = L.chuanHoaCauHinh(c);
      return { c: cc, den: timKhoa(cc, p.loai, p.x, p.z), tb: viet(LOAI[m.loai].tenDay) + T(' ở x = ', ' at x = ') + soViet(p.x) + ' cm, z = ' + soViet(p.z) + ' cm.' };
    }
    return null;
  }
  // Xoay cảm biến siêu âm tới góc g (độ, dương là sang trái); x bị kéo vào trong nếu mô-đun chạm mép giá
  function datGoc(khoa, g) {
    let c = tho(self.cauHinh), m = c.sa.find((n) => 'sa:' + n.gia == khoa);
    if (!m) return null;
    if (m.loai == 'mang') return { loi: T('Máng thả hộp không xoay được, hộp luôn rơi thẳng xuống.', 'The kit dispenser does not rotate; kits always drop straight down.') };
    g = kep(g, -L.GOC_SA, L.GOC_SA);
    let gh = L.gioiHanU(m.gia, g);
    m.goc = g; m.u = tron2(kep(m.u, gh[0], gh[1]));
    return { c: L.chuanHoaCauHinh(c), den: khoa, tb: T('Siêu âm ', 'Ultrasonic ') + L.GIA[m.gia].ten + ' ' + moTaGoc(g) + '.' };
  }
  // Sơn một phần của xe (khung, tấm cản, vành bánh); mau null là trả về màu gốc
  function datSon(phan, mau) {
    if (!TEN_SON[phan]) return null;
    let c = tho(self.cauHinh);
    c.son = Object.assign({}, c.son); c.son[phan] = mau || null;
    return { c: L.chuanHoaCauHinh(c), tb: mau ? T('Đã sơn ' + TEN_SON[phan].toLowerCase() + ' màu ' + (TEN_MAU[mau] || mau) + '.', 'Painted the ' + TEN_SON[phan].toLowerCase() + ' ' + (TEN_MAU[mau] || mau) + '.') : TEN_SON[phan] + T(' về màu gốc.', ' back to the original color.') };
  }
  // Vị trí u nhỏ nhất (bước 0,5 cm) để cảm biến trên giá bên qua khỏi bánh xe
  function zQuaBanh(gia, goc) {
    let u = L.GIA[gia].u[0];
    while (u < L.GIA[gia].u[1] && L.nganBanh(gia, u, goc, self.cauHinh)) u += 0.5;
    return u;
  }
  // Đổi độ cao (cm, tâm cảm biến so với mặt sân) của cảm biến siêu âm khoa
  function datCao(khoa, cao) {
    let c = tho(self.cauHinh), m = c.sa.find((n) => 'sa:' + n.gia == khoa);
    if (!m) return null;
    let gh = L.gioiHanCao(m.gia, m.u, m.goc, self.cauHinh);
    cao = tron2(kep(Math.round(cao * 10) / 10, gh[0], gh[1]));
    if (cao == m.cao) {
      if (cao > gh[0] + 1e-6) return { loi: T('Siêu âm ' + L.GIA[m.gia].ten + ' đã ở cao nhất (', 'Ultrasonic ' + L.GIA[m.gia].ten + ' is already at its highest (') + soViet(gh[1]) + ' cm).' };
      let lyDo = m.gia == 'truoc' && self.cauHinh.co ? T('hạ nữa thì đụng cơ cấu công tác ở mũi.', 'any lower and it hits the front tool mechanism.') : m.gia == 'truoc' ? T('hạ nữa thì đụng công tắc chạm.', 'any lower and it hits the touch switch.') : (m.gia == 'sau' ? T('hạ nữa thì quá sát mặt sân.', 'any lower and it is too close to the floor.')
        : (L.bonBanh(self.cauHinh) ? T('xe 4 bánh: giá bên luôn nằm ngang bánh xe, nên cảm biến phải cao ít nhất ' + soViet(L.GIA[m.gia].caoTrenBanh) + ' cm.', '4-wheel car: the side bracket is always level with a wheel, so the sensor must be at least ' + soViet(L.GIA[m.gia].caoTrenBanh) + ' cm high.')
        : L.nganBanh(m.gia, m.u, m.goc, self.cauHinh) ? T('cảm biến đang nằm ngang bánh xe. Dời nó lên phía mũi (z từ ' + soViet(zQuaBanh(m.gia, m.goc)) + ' cm) thì hạ được tới ' + soViet(L.GIA[m.gia].cao[0]) + ' cm.', 'the sensor is level with the wheel. Move it toward the nose (z from ' + soViet(zQuaBanh(m.gia, m.goc)) + ' cm) to lower it down to ' + soViet(L.GIA[m.gia].cao[0]) + ' cm.') : T('hạ nữa thì quá sát mặt sân.', 'any lower and it is too close to the floor.')));
      return { loi: T('Siêu âm ' + L.GIA[m.gia].ten + ' đã ở thấp nhất (', 'Ultrasonic ' + L.GIA[m.gia].ten + ' is already at its lowest (') + soViet(gh[0]) + ' cm): ' + lyDo };
    }
    m.cao = cao;
    return { c: L.chuanHoaCauHinh(c), den: khoa, tb: T('Siêu âm ' + L.GIA[m.gia].ten + ' cao ' + soViet(cao) + ' cm so với mặt sân.', 'Ultrasonic ' + L.GIA[m.gia].ten + ' is ' + soViet(cao) + ' cm above the floor.') };
  }
  // Câu ghi thêm khi độ cao bị nâng lên tự động vì cảm biến đã dời về chỗ ngang bánh xe
  function ghiNang(cu, cc, gia) {
    let moi = cc.sa.find((n) => n.gia == gia);
    return cu != null && moi && moi.cao > cu + 1e-6 ? T(' Cảm biến được nâng lên ' + soViet(moi.cao) + ' cm để vỏ không đụng bánh xe.', ' The sensor was raised to ' + soViet(moi.cao) + ' cm so its case clears the wheel.') : '';
  }
  const moTaGoc = (g) => Math.abs(g) < 1e-6 ? T('nhìn thẳng ra trước', 'facing straight ahead') : T('xoay ' + soViet(Math.abs(g)) + '° sang ' + (g > 0 ? 'trái' : 'phải'), 'turned ' + soViet(Math.abs(g)) + '° ' + (g > 0 ? 'left' : 'right'));

  // Khoá của động cơ phụ td: nam châm dưới gầm, máng trên giá, khớp của cơ cấu nâng, còn lại là đầu công tác
  const khoaTD = (td) => td.gam != null ? 'gam:' + td.gam : td.gia ? 'sa:' + td.gia : td.loai == 'tay' || td.loai == 'truot' ? 'co' : 'co:dau';
  function tenMoDun(khoa, banLap, c) {
    let m = layMoDun(c || self.cauHinh, khoa);
    if (!m) return '';
    let cb = banLap && (banLap.camBien.find((x) => khoaCua(x) == khoa) || banLap.tacDong.find((t) => khoaTD(t) == khoa));
    if (m.co) return tenCo(khoa, m, banLap);
    let ten = LOAI[m.loai].tenDay + (cb && cb.ten && m.loai != 'cham' && m.loai != 'namCham' ? ' (' + cb.ten + ')' : '');
    let congMach = !cb ? '.' : cb.cong.indexOf('out') == 0 ? T('. Động cơ ' + cb.cong.slice(3) + ' trong chương trình, cắm ổ ' + cb.oMach + ' trên mạch chủ.', '. Motor ' + cb.cong.slice(3) + ' in the program, plugged into socket ' + cb.oMach + ' on the main board.')
      : T('. Cổng ' + cb.cong.slice(2) + ' trong chương trình, cắm ổ ' + cb.oMach + ' trên mạch chủ.', '. Port ' + cb.cong.slice(2) + ' in the program, plugged into socket ' + cb.oMach + ' on the main board.');
    if (m.loai == 'but') return T('Bút vẽ ở tâm quay, ngay giữa hai bánh: xe quay tại chỗ thì ngòi bút đứng yên', 'Pen at the turning center, right between the wheels: when the car turns on the spot the tip stays still') + congMach;
    if (m.servo != null) return viet(LOAI[m.loai].tenDay) + T(' trên tay quay servo, điểm gắn ', ' on the servo arm, mount point ') + (m.servo + 1) + congMach;
    let viTri = laGia(m.loai) && m.gia ? T('trên ', 'on the ') + TEN_VUNG['gia:' + m.gia] + ', ' + (L.GIA[m.gia].truc == 'x' ? 'x' : 'z') + ' = ' + soViet(m.u) + T(' cm, cao ', ' cm, height ') + soViet(m.cao) + ' cm' + (m.loai == 'mang' ? '' : ', ' + moTaGoc(m.goc))
      : laGam(m) ? T('dưới gầm xe, x = ', 'under the car, x = ') + soViet(m.x) + ' cm, z = ' + soViet(m.z) + ' cm'
      : (LOAI[m.loai].vung == 'duoi' ? T('dưới mũi xe, ', 'under the nose, ') + moTaX(m.x) : T('trên nắp mạch chủ, x = ', 'on the main board cover, x = ') + soViet(m.x) + ' cm, z = ' + soViet(m.z) + ' cm');
    return viet(ten) + ' ' + viTri + congMach;
  }
  function tenCo(khoa, m, banLap) {
    let dc = banLap ? banLap.tacDong.filter((t) => khoaTD(t) == khoa) : [], cb = banLap ? banLap.camBien.filter((x) => khoaCua(x) == khoa) : [];
    let cong = dc.map((t) => T('động cơ ' + t.cong.slice(3) + ' (ổ ' + t.oMach + ')', 'motor ' + t.cong.slice(3) + ' (socket ' + t.oMach + ')'))
      .concat(cb.map((x) => T('cổng ' + x.cong.slice(2) + ' (ổ ' + x.oMach + ')', 'port ' + x.cong.slice(2) + ' (socket ' + x.oMach + ')')));
    return viet(LOAI[m.loai].tenDay) + (khoa == 'co' ? T(' ở mũi xe', ' on the nose') : T(' ở đầu cơ cấu mũi xe', ' at the end of the front mechanism')) + (cong.length ? ': ' + cong.join(', ') : '') + '.';
  }
  // chỗ gắn của một loại cảm biến, viết cho thẻ trong khay và lời báo lỗi
  function noiGan(loai) {
    return loai == 'mang' ? T('giá bên trái, bên phải hoặc phía đuôi', 'the left, right or rear bracket') : LOAI[loai].vung == 'gia' ? T('một trong bốn giá cảm biến (trước, trái, phải, sau)', 'one of the four sensor brackets (front, left, right, back)')
      : TEN_VUNG[LOAI[loai].vung] + (loai == 'doLine' || loai == 'mau' ? T(' hoặc gầm xe', ' or the underside') : loai == 'namCham' ? T(' hoặc đầu cơ cấu nâng', ' or the end of the lift') : loai == 'dauConLan' || loai == 'dauQuat' || loai == 'dauSung' || loai == 'dauKep' ? T(', hoặc thẳng vào mũi xe', ', or directly on the nose') : '');
  }
  function lyDoKhongNhan(vung, loai) {
    if (!vung) return '';
    let dung = THU_TU.filter((l) => hopVung(l, vung)).map((l) => LOAI[l].tenDay);
    let o = noiGan(loai);
    if (vung == 'gam') return T('Gầm xe chỉ gắn được mắt dò line, cảm biến màu và nam châm điện. ', 'Only line sensors, color sensors and the electromagnet mount under the car. ') + viet(LOAI[loai].tenDay) + T(' gắn ở ', ' mounts on the ') + o + T(': bấm "Nhìn từ trên" để thấy chỗ đó.', ': press "Top view" to see it.');
    return viet(TEN_VUNG[vung]) + T(' chỉ gắn được ', ' only takes ') + dung.join(T(' hoặc ', ' or ')) + '. ' + viet(LOAI[loai].tenDay) + T(' gắn ở ', ' mounts on the ') + o + '.';
  }
  // (cảm biến trên cơ cấu ở mũi: công tắc chạm là đầu công tác, cảm biến màu đi kèm đầu)
  const khoaCua = (cb) => cb.loai == 'but' ? 'but' : cb.chiTiet == 'dauCongTac' || cb.chiTiet == 'mauXaMui' ? (cb.loai == 'cham' ? 'co:dau' : 'co:mau') : cb.servo != null ? 'servo:' + cb.servo : laGia(cb.loai) && cb.gia ? 'sa:' + cb.gia : (cb.gam != null ? 'gam:' + cb.gam : (cb.duoi != null ? 'duoi:' + cb.duoi : 'tren:' + cb.tren));

  // ---------- Vẽ ----------
  function svg(ten, thuoc, cha) {
    let e = document.createElementNS(NS, ten);
    for (let k in thuoc) e.setAttribute(k, thuoc[k]);
    if (cha) cha.appendChild(e);
    return e;
  }
  const so = (x) => Math.round(x * 1000) / 1000;

  // Hình chiếu từ trên xuống của một khối đặc: { tron: [x, z, r] } hoặc { da: [[x, z]…] }, kèm độ cao mặt trên
  function baoLoi(ds) {
    ds = ds.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    let cheo = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
    let duoi = [], tren = [];
    for (let p of ds) { while (duoi.length >= 2 && cheo(duoi[duoi.length - 2], duoi[duoi.length - 1], p) <= 1e-9) duoi.pop(); duoi.push(p); }
    for (let i = ds.length - 1; i >= 0; i--) { let p = ds[i]; while (tren.length >= 2 && cheo(tren[tren.length - 2], tren[tren.length - 1], p) <= 1e-9) tren.pop(); tren.push(p); }
    duoi.pop(); tren.pop();
    return duoi.concat(tren);
  }
  function chieu(k, goc) {
    goc = goc || [0, 0, 0];
    let ra = (p) => V.cong(goc, V.cong(k.vt, Q.quay(k.q, p)));
    if (k.k == 'cau') { let c = ra([0, 0, 0]); return { tron: [c[0], c[2], k.d / 2], cao: c[1] + k.d / 2, thap: c[1] - k.d / 2 }; }
    if (k.k == 'tru') {
      let a = Q.quay(k.q, [0, 1, 0]), c = ra([0, 0, 0]);
      if (Math.abs(a[1]) > 0.95) return { tron: [c[0], c[2], k.d / 2], cao: c[1] + k.h / 2, thap: c[1] - k.h / 2 };
      let d = V.donVi([a[0], 0, a[2]]), n = [-d[2], 0, d[0]], ds = [];
      for (let s of [-1, 1]) for (let t of [-1, 1]) ds.push([c[0] + s * d[0] * k.h / 2 + t * n[0] * k.d / 2, c[2] + s * d[2] * k.h / 2 + t * n[2] * k.d / 2]);
      return { da: baoLoi(ds), cao: c[1] + k.d / 2, thap: c[1] - k.d / 2 };
    }
    let dinh = [];
    if (k.k == 'hop') { for (let i = 0; i < 8; i++) dinh.push([(i & 1 ? 1 : -1) * k.kt[0] / 2, (i & 2 ? 1 : -1) * k.kt[1] / 2, (i & 4 ? 1 : -1) * k.kt[2] / 2]); }
    else dinh = k.dinh;
    let w = dinh.map(ra);
    return { da: baoLoi(w.map((p) => [p[0], p[2]])), cao: Math.max.apply(null, w.map((p) => p[1])), thap: Math.min.apply(null, w.map((p) => p[1])) };
  }
  function mauVatLieu(ten) {
    let v = (typeof SRAXeDungHinh != 'undefined' && (SRAXeDungHinh.laySon(ten) || SRAXeDungHinh.VAT_LIEU[ten])) || { mau: '#888' };
    return v.mau;
  }

  // Thân xe chưa gắn cảm biến, nhìn từ trên xuống (tính lại khi đổi màu sơn)
  let hinhNen = null, sonNen = null;
  function veNen(cha, son, banh) {
    if (!hinhNen || JSON.stringify([son, banh]) != sonNen) {
      sonNen = JSON.stringify([son, banh]);
      let tran = L.lapXe({ sa: [], duoi: [], tren: [], son: son, banh: banh });
      L.tinhXe(tran);
      let ds = [];
      tran.than.forEach(function(ct) { ct.khoi.forEach(function(k) { ds.push(Object.assign(chieu(k), { vl: k.vl })); }); });
      tran.banh.forEach(function(b) { b.khoi.forEach(function(k) { if (!k.trong) ds.push(Object.assign(chieu(k, b.tam), { vl: k.vl })); }); });
      ds.sort((a, b) => a.cao - b.cao);
      hinhNen = ds;
    }
    let g = svg('g', { 'class': 'sra-lr-nen' }, cha);
    hinhNen.forEach(function(h) {
      let thuoc = { fill: mauVatLieu(h.vl) };
      if (h.vl == 'nap_mach') thuoc['fill-opacity'] = 0.88;
      if (h.tron) svg('circle', Object.assign(thuoc, { cx: so(h.tron[0]), cy: so(Y(h.tron[1])), r: so(h.tron[2]) }), g);
      else svg('polygon', Object.assign(thuoc, { points: h.da.map((p) => so(p[0]) + ',' + so(Y(p[1]))).join(' ') }), g);
    });
    return g;
  }

  // Gầm xe nhìn từ dưới lên (không lật trái phải để bên trái sơ đồ vẫn là bên trái xe): chỉ vẽ các chi tiết
  // thò xuống dưới mặt trên tấm đáy, chi tiết càng thấp (càng gần người nhìn) vẽ càng sau
  let hinhGam = null, khoaGam = null;
  function veNenGam(cha, c) {
    let khoa = JSON.stringify([c.son, c.duoi, c.banh]);
    if (!hinhGam || khoa != khoaGam) {
      khoaGam = khoa;
      let tran = L.lapXe({ sa: [], duoi: c.duoi, tren: [], gam: [], son: c.son, banh: c.banh });
      L.tinhXe(tran);
      let ds = [], yTren = L.TS.yDay + L.TS.dayKhung - 0.05;
      tran.than.forEach(function(ct) {
        if (ct.id.indexOf('day_') == 0) return;
        ct.khoi.forEach(function(k) { let h = chieu(k); if (h.thap < yTren) ds.push(Object.assign(h, { vl: k.vl })); });
      });
      tran.banh.forEach(function(b) { b.khoi.forEach(function(k) { if (!k.trong) ds.push(Object.assign(chieu(k, b.tam), { vl: k.vl })); }); });
      if (tran.bi) ds.push({ tron: [0, L.TS.zBi, L.TS.dBi / 2], thap: 0, vl: 'thep_ma' });          // viên bi tự do
      ds.sort((a, b) => b.thap - a.thap);
      hinhGam = ds;
    }
    let g = svg('g', { 'class': 'sra-lr-nen sra-lr-nen-gam' }, cha);
    hinhGam.forEach(function(h) {
      let thuoc = { fill: mauVatLieu(h.vl) };
      if (h.tron) svg('circle', Object.assign(thuoc, { cx: so(h.tron[0]), cy: so(Y(h.tron[1])), r: so(h.tron[2]) }), g);
      else svg('polygon', Object.assign(thuoc, { points: h.da.map((p) => so(p[0]) + ',' + so(Y(p[1]))).join(' ') }), g);
    });
    return g;
  }
  function veGam(s, c, opt, banLap) {
    veNenGam(s, c);
    let K = SD_GAM;
    svg('text', { x: K.x1 - 0.25, y: Y(K.z1) + 0.8, 'class': 'sra-lr-chu-mo', 'text-anchor': 'end' }, s).textContent = T('Mũi xe', 'Nose');
    svg('text', { x: K.x0 + 0.25, y: Y(K.z0) - 0.3, 'class': 'sra-lr-chu-mo' }, s).textContent = T('Đuôi xe', 'Tail');
    svg('text', { x: K.x0 + 0.25, y: Y(K.z1) + 0.8, 'class': 'sra-lr-chu-mo' }, s).textContent = T('Nhìn từ dưới lên', 'Seen from below');
    svg('text', { x: K.x0 + 0.25, y: Y(0) - 0.15, 'class': 'sra-lr-chu-mo' }, s).textContent = 'z = 0';
    let v = VUNG.gam, nhan = !!opt.dangKeo && hopVung(opt.dangKeo, 'gam');
    svg('rect', { 'class': 'sra-lr-vung sra-lr-vung-gam' + (nhan ? ' nhan-duoc' : '') + (opt.vungTren == 'gam' ? ' dang-tren' : ''), 'data-vung': 'gam',
      x: v.x0, y: Y(v.z1), width: v.x1 - v.x0, height: v.z1 - v.z0, rx: 0.5 }, s);
    // trục dọc của xe và trục bánh (z = 0) làm mốc đo
    svg('path', { 'class': 'sra-lr-truc', d: 'M 0 ' + Y(v.z1 - 0.1) + ' L 0 ' + Y(v.z0 + 0.1) + ' M ' + v.x0 + ' 0 L ' + v.x1 + ' 0' }, s);
    // dây: từ ổ cắm chạy thẳng dọc gầm ra mép đuôi rồi vòng lên mạch chủ
    let gDay = svg('g', { 'class': 'sra-lr-day' }, s);
    banLap.camBien.concat(banLap.tacDong.filter((t) => t.gam != null)).forEach(function(cb) {
      if (cb.gam == null) return;
      let khoa = 'gam:' + cb.gam, m = layMoDun(c, khoa);
      if (!m) return;
      let a = hinhMoDun(m).ra;
      svg('path', { d: 'M ' + so(a[0]) + ' ' + so(Y(a[1])) + ' L ' + so(a[0]) + ' ' + so(Y(-4.4)), 'data-day': khoa, 'class': opt.moi && opt.moi.indexOf(khoa) >= 0 ? 'xem-truoc' : '' }, gDay);
      svg('circle', { cx: so(a[0]), cy: so(Y(-4.4)), r: 0.28 }, gDay);
    });
  }

  // Hình vẽ nhỏ của từng loại cảm biến (đơn vị cm, tâm ở gốc; nhìn từ trên xuống, mũi xe hướng lên)
  function veLinhKien(loai, cha, tiLe) {
    let g = svg('g', { 'class': 'sra-lr-hinh', transform: 'scale(' + (tiLe || 1) + ')' }, cha);
    let hcn = (x, y, w, h, mau, r, them) => svg('rect', Object.assign({ x: x - w / 2, y: y - h / 2, width: w, height: h, rx: r || 0, fill: mau }, them), g);
    let tron = (x, y, r, mau, them) => svg('circle', Object.assign({ cx: x, cy: y, r: r, fill: mau }, them), g);
    if (loai == 'sieuAm') {
      hcn(0, 0, 4.7, 1.9, '#1f6fb5', 0.25);
      for (let s of [-1, 1]) { tron(s * 1.3, 0, 0.8, '#d7d9dc'); tron(s * 1.3, 0, 0.55, '#8d9299'); tron(s * 1.3, 0, 0.18, '#d7d9dc'); }
    } else if (loai == 'laze') {
      hcn(0, 0, 3.0, 1.0, '#4b2a7a', 0.2);
      hcn(0, -0.2, 0.9, 0.45, '#1b1d22', 0.08); tron(-0.2, -0.3, 0.12, '#e8505b'); tron(0.2, -0.3, 0.12, '#7fb6ff');
      for (let s of [-1, 1]) tron(s * 1.15, 0.1, 0.18, '#d7d9dc');
    } else if (loai == 'mauXa') {
      // TCS34725 trong ống che sáng nhìn từ trên: đế nhựa đen, mạch xanh lá, ống đen có thấu kính hướng ra mũi
      hcn(0, 0.2, 2.6, 0.8, '#26282c', 0.15);
      hcn(0, -0.35, 1.4, 0.7, '#1c7a4a', 0.12);
      hcn(0, -0.95, 1.2, 1.6, '#15171a', 0.2); tron(0, -1.7, 0.42, '#3a3f47'); tron(0, -1.7, 0.22, '#0c0c0e', { stroke: '#7fb6ff', 'stroke-width': 0.05 });
    } else if (loai == 'camera') {
      hcn(0, 0, 3.6, 2.1, '#1f6fb5', 0.25);
      hcn(0, -0.35, 1.6, 1.2, '#1b1d22', 0.12); tron(0, -0.6, 0.55, '#3a3f47'); tron(0, -0.6, 0.3, '#0c0c0e', { stroke: '#7fb6ff', 'stroke-width': 0.06 });
    } else if (loai == 'lidar') {
      hcn(0, 0, 3.9, 3.9, '#1b1d22', 0.4);
      tron(0, 0, 1.75, '#2a2d33'); tron(0, 0, 1.2, '#3a3f47'); hcn(0, -0.9, 0.9, 0.35, '#e8505b', 0.08);
    } else if (loai == 'doLine') {
      hcn(0, 0, 1.3, 2.0, '#1b1d22', 0.18);
      // TCRT5000 dọc theo thân xe: đầu phát (xanh nhạt) phía mũi, đầu thu (đen) phía sau
      hcn(0, -0.35, 0.62, 1.0, '#34373d', 0.08);
      tron(0, -0.6, 0.17, '#7fb6ff'); tron(0, -0.1, 0.17, '#0c0c0e', { stroke: '#555a61', 'stroke-width': 0.05 });
      hcn(0, 0.55, 0.9, 0.5, '#ecebe6', 0.06);
    } else if (loai == 'mau') {
      // TCS34725 nhìn từ trên: mạch xanh lá, ống che sáng đen, đèn trắng phía mũi, chip phía sau
      hcn(0, 0, 1.4, 1.5, '#1c7a4a', 0.15);
      tron(0, 0, 0.52, '#26282c');
      tron(0, -0.15, 0.15, '#fbfbf2'); tron(0, 0.15, 0.12, '#0c0c0e', { stroke: '#555a61', 'stroke-width': 0.04 });
      hcn(0, 0.95, 0.9, 0.4, '#ecebe6', 0.06);
    } else if (loai == 'but') {
      // bút vẽ nhìn từ trên: vành kẹp nhôm, cuộn nâng bằng đồng, nắp bút, mạch điều khiển phía sau
      hcn(0, 0, 2.4, 2.4, '#b9c0c7', 0.2);
      tron(0, 0, 1.0, '#c9a24a');
      tron(0, 0, 0.6, '#15171a');
      tron(0, 0, 0.2, '#f3f4f2');
    } else if (loai == 'cham') {
      hcn(0, -0.78, 1.5, 0.34, '#f07a1a', 0.1);
      hcn(0, 0.2, 1.3, 1.1, '#26282c', 0.14);
      tron(0, -0.42, 0.2, '#d43a2f');
      hcn(0, 0.82, 0.9, 0.36, '#ecebe6', 0.06);
    } else if (loai == 'gyro') {
      hcn(0, 0, 2.2, 2.6, '#6a4bb3', 0.25);
      svg('path', { d: 'M -0.62 0.12 A 0.64 0.64 0 1 1 0.2 0.6', fill: 'none', stroke: '#fff', 'stroke-width': 0.17, 'stroke-linecap': 'round' }, g);
      svg('path', { d: 'M 0.02 0.3 L 0.5 0.64 L -0.02 0.92 Z', fill: '#fff' }, g);
    } else if (loai == 'servo') {
      // servo SG90 nhìn từ trên: thân xanh, tai bắt vít, tay quay trắng trên trục
      hcn(0, 0.35, 1.25, 3.2, '#2453b8', 0.12);
      hcn(0, 0.35, 1.25, 2.3, '#2f66d0', 0.15);
      hcn(0, -0.55, 0.5, 2.6, '#f3f4f2', 0.25, { transform: 'translate(0 -0.65)' });
      tron(0, -0.55, 0.42, '#f3f4f2', { stroke: '#9aa0a6', 'stroke-width': 0.06 });
      tron(0, -0.55, 0.14, '#9aa0a6');
    } else if (loai == 'namCham') {
      // nam châm điện nhìn thẳng mặt hút: lõi thép, vòng đồng ở giữa
      tron(0, 0, 1.0, '#c9ccd1', { stroke: '#8d9299', 'stroke-width': 0.08 });
      tron(0, 0, 0.55, '#c9a24a');
      tron(0, 0, 0.2, '#8d9299');
    } else if (loai == 'lua') {
      // cảm biến lửa: mạch đỏ, bóng thu hồng ngoại đen hướng ra ngoài
      hcn(0, 0.45, 2.6, 0.7, '#26282c', 0.12);
      hcn(0, 0.05, 1.7, 0.35, '#c62828', 0.08);
      hcn(0, -0.4, 0.62, 0.8, '#15171a', 0.3);
      svg('path', { d: 'M 0.95 0 C 0.7 -0.25 0.95 -0.45 0.95 -0.75 C 1.3 -0.45 1.25 -0.1 0.95 0 Z', fill: '#f97316' }, g);
    } else if (loai == 'mang') {
      // máng nhìn từ trên: tay đỡ, ống vuông, hộp trắng dấu thập đỏ, servo xanh ở bên
      hcn(0, 1.2, 0.8, 1.6, '#b9c0c7');
      hcn(0.98, -0.95, 0.5, 1.4, '#2f66d0', 0.08);
      hcn(-0.1, -0.95, 1.9, 1.9, '#dfe5ea', 0.1, { stroke: '#8d9299', 'stroke-width': 0.08 });
      hcn(-0.1, -0.95, 1.5, 1.5, '#ffffff', 0.08); hcn(-0.1, -0.95, 0.38, 1.0, '#ef4444'); hcn(-0.1, -0.95, 1.0, 0.38, '#ef4444');
    } else if (laCo(loai)) {
      veHinhCo(loai, g, hcn, tron);
    } else if (loai == 'gps') {
      hcn(0, 0, 2.6, 2.9, '#5d646d', 0.25);
      hcn(0, -0.1, 1.5, 1.5, '#e7dcc1', 0.1);
      tron(0, -0.1, 0.22, '#a9adb3');
    }
    return g;
  }

  // Cơ cấu nâng (nhìn từ bên hông, mũi xe hướng sang phải) và đầu công tác, trong ô 4 × 4 cm
  function veHinhCo(loai, g, hcn, tron) {
    let net = (d, mau, day, them) => svg('path', Object.assign({ d: d, fill: 'none', stroke: mau, 'stroke-width': day, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, them), g);
    let muiTen = (x, y0, y1) => net('M ' + x + ' ' + y0 + ' L ' + x + ' ' + y1 + ' M ' + (x - 0.3) + ' ' + (y0 + 0.35) + ' L ' + x + ' ' + y0 + ' L ' + (x + 0.3) + ' ' + (y0 + 0.35) + ' M ' + (x - 0.3) + ' ' + (y1 - 0.35) + ' L ' + x + ' ' + y1 + ' L ' + (x + 0.3) + ' ' + (y1 - 0.35), '#2563eb', 0.18);
    const NHOM = '#aeb6bf', DAM = '#59616b', THEP = '#d7d9dc';
    if (loai == 'coTay1' || loai == 'coTay2') {
      hcn(-1.7, 0.5, 0.4, 2.6, DAM, 0.08);                                       // tấm công tác ở mũi xe
      if (loai == 'coTay1') {
        net('M -1.0 0.5 L 1.4 1.3', NHOM, 0.42, { opacity: 0.45 });
        net('M -1.0 0.5 L 1.2 -0.9', NHOM, 0.5);
        net('M 1.85 -0.7 A 2.95 2.95 0 0 1 1.95 0.95', '#2563eb', 0.18);
        net('M 1.6 -0.35 L 1.82 -0.75 L 2.1 -0.4 M 1.65 0.75 L 1.93 0.98 L 2.05 0.6', '#2563eb', 0.18);
        tron(1.2, -0.9, 0.26, DAM);
      } else {
        net('M -1.0 0.5 L -0.2 -1.3 L 1.7 -0.5', NHOM, 0.5);
        tron(-0.2, -1.3, 0.42, '#c9a24a', { stroke: DAM, 'stroke-width': 0.08 }); tron(-0.2, -1.3, 0.14, DAM);
        tron(1.7, -0.5, 0.26, DAM);
        net('M 1.7 -0.1 L 1.7 1.2', '#2563eb', 0.14, { 'stroke-dasharray': '0.25 0.25' });
      }
      tron(-1.0, 0.5, 0.5, '#c9a24a', { stroke: DAM, 'stroke-width': 0.08 }); tron(-1.0, 0.5, 0.16, DAM);
    } else if (loai == 'coTruot') {
      hcn(-1.3, 0, 0.4, 2.4, DAM, 0.08);
      hcn(-0.7, 0, 0.5, 3.7, NHOM, 0.08);                                        // ray và thanh răng
      for (let y = -1.6; y <= 1.7; y += 0.4) hcn(-0.36, y, 0.2, 0.2, '#f3f4f2');
      hcn(0.25, 0.5, 0.9, 1.5, THEP, 0.1, { stroke: DAM, 'stroke-width': 0.08 });      // xe trượt
      tron(0.0, 0.5, 0.36, '#c9a24a', { stroke: DAM, 'stroke-width': 0.08 });
      hcn(1.0, 1.05, 0.7, 0.3, DAM, 0.05);
      muiTen(1.65, -1.6, 1.6);
    } else if (loai == 'coCoDinh') {
      hcn(-1.5, -0.4, 0.4, 2.4, DAM, 0.08);
      net('M -1.1 -0.6 L 0.6 -0.6 L 0.6 1.0 L 1.4 1.0', NHOM, 0.45);
    } else if (loai == 'dauKep') {
      // nhìn từ trên: thân servo, hai má trượt trên ray, khối vàng ở giữa
      hcn(0, 1.3, 1.5, 0.9, '#2f66d0', 0.12); hcn(0, 0.7, 3.6, 0.35, NHOM, 0.08);
      for (let x of [-1, 1]) { hcn(x * 1.15, -0.4, 0.4, 2.2, '#f07a1a', 0.12); hcn(x * 0.88, -1.0, 0.18, 1.0, '#26282c', 0.05); }
      hcn(0, -1.0, 1.35, 1.0, '#f9c74f', 0.08);
    } else if (loai == 'dauLong') {
      net('M -1.4 1.4 L -1.4 -1.4 L 1.4 -1.4 L 1.4 1.4', NHOM, 0.5);
      hcn(0, 0.1, 1.3, 1.3, '#f9c74f', 0.08);
    } else if (loai == 'dauConLan') {
      hcn(0, 1.35, 3.4, 0.4, DAM, 0.08);
      for (let x of [-1, 1]) { tron(x * 1.15, 0, 0.8, '#2e7d32'); tron(x * 1.15, 0, 0.28, THEP); }
      net('M 0 -1.7 L 0 -0.2 M -0.28 -0.5 L 0 -0.2 L 0.28 -0.5', '#2563eb', 0.18);
    } else if (loai == 'dauQuat') {
      tron(0, 0, 1.7, '#e5e7eb', { stroke: DAM, 'stroke-width': 0.2 });
      for (let a of [0, 120, 240]) svg('path', { d: 'M 0 0 C 0.9 -0.4 1.0 -1.3 0.2 -1.45 C -0.3 -1.2 -0.1 -0.5 0 0 Z', fill: '#1565c0', transform: 'rotate(' + a + ')' }, g);
      tron(0, 0, 0.32, '#26282c');
    } else if (loai == 'dauSung') {
      hcn(0, 0.9, 1.5, 1.4, DAM, 0.12); hcn(0, -0.4, 0.9, 1.7, '#26282c', 0.1);
      net('M -0.3 1.35 L 0.3 1.1 L -0.3 0.85 L 0.3 0.6', '#d7d9dc', 0.12);
      tron(0, -1.55, 0.38, '#e8505b');
    } else if (loai == 'dauCongTac') {
      hcn(0, 0.6, 2.0, 1.6, '#26282c', 0.14); hcn(0, -0.35, 0.9, 0.5, THEP, 0.06);
      tron(0, -0.75, 0.42, '#d43a2f'); hcn(0, 1.5, 1.0, 0.4, '#ecebe6', 0.06);
    }
  }
  const KICH_CO = [4.4, 4.2];        // khung hình của cơ cấu, đầu công tác trên thẻ và lúc kéo

  // Vị trí trên sơ đồ của một mô-đun: điểm đặt, góc xoay (độ, theo chiều SVG) và chỗ dây đi ra
  // Siêu âm: điểm đặt là khớp xoay (giữa mặt sau vỏ); goc SVG = hướng của giá (gocN) trừ góc xoay
  const KT_GIA = { laze: [3.0, 1.0], camera: [3.6, 2.1], mauXa: [2.6, 2.4], lua: [2.6, 1.6], mang: [2.2, 3.9] };      // bề rộng, bề sâu; loại khác: 4,7 × 1,9
  const GOC_SVG = { truoc: 0, trai: -90, phai: 90, sau: 180 };
  function hinhMoDun(m) {
    if (m.co) { let v = VUNG[m.co == 'co' ? 'mui' : 'dauCo']; return { x: (v.x0 + v.x1) / 2, z: (v.z0 + v.z1) / 2, goc: 0, tiLe: 1, w: 8.0, h: 3.9, lech: 0, ra: [0, 0] }; }
    if (laGia(m.loai) && m.gia) {
      let [w, hh] = KT_GIA[m.loai] || [4.7, 1.9];
      let g = L.GIA[m.gia], day0 = w / 2 * Math.sin(Math.abs(m.goc) * Math.PI / 180), p, ra;
      if (m.gia == 'truoc') { p = [m.u, ZG + day0]; ra = [m.u, ZG - 0.3]; }
      else if (m.gia == 'sau') { p = [m.u, g.mat - day0]; ra = [m.u, -5.05]; }
      else { let sg = Math.sign(g.mat); p = [g.mat + sg * day0, m.u]; ra = [sg * 5.55, m.u]; }
      return { x: p[0], z: p[1], goc: GOC_SVG[m.gia] - m.goc, goc0: GOC_SVG[m.gia], tiLe: 1, w: w, h: hh, lech: hh / 2, ra: ra };
    }
    if (m.loai == 'but') return { x: 0, z: 0, goc: 0, tiLe: 1, w: 2.4, h: 2.4, lech: 0, ra: [0, -3.4] };
    if (laGam(m)) { let w = L.nuaGam(m.loai); return { x: m.x, z: m.z, goc: 0, tiLe: 1, w: 2 * w, h: m.loai == 'namCham' ? 2.0 : 2.0, lech: 0, ra: [m.x, m.z - (m.loai == 'namCham' ? 1.0 : L.GAM.nuaDai) - 1.9] }; }
    if (LOAI[m.loai].vung == 'duoi') return { x: KX * m.x, z: ZB, goc: 0, tiLe: TI_LE_DUOI, w: 1.5, h: 2.0, lech: 0, ra: [KX * m.x, ZB - 1.0 * TI_LE_DUOI] };
    let k = L.KHUON_NAP[m.loai];
    return { x: m.x, z: m.z, goc: 0, tiLe: 1, w: 2 * k.nx, h: m.loai == 'gyro' ? 2.6 : m.loai == 'servo' ? 2.0 : m.loai == 'lidar' ? 3.9 : 2.9, lech: 0, ra: [m.x, m.z + k.z0] };
  }
  function veMoDun(cha, m, khoa, them) {
    let h = hinhMoDun(m);
    let g = svg('g', Object.assign({ 'class': 'sra-lr-mo-dun', 'data-cho': khoa, 'data-loai': m.loai, tabindex: 0, role: 'button',
      transform: 'translate(' + so(h.x) + ' ' + so(Y(h.z)) + ')' + (h.goc ? ' rotate(' + so(h.goc) + ')' : '') }, them || {}), cha);
    let trong = svg('g', { transform: 'translate(0 ' + so(-h.lech * h.tiLe) + ')' }, g);
    if (laGia(m.loai) && m.gia) {
      // chùm sóng 15° phía trước (vẽ ngắn, chỉ để thấy hướng); laze chùm hẹp, camera góc nhìn rộng
      let nua = (m.loai == 'laze' ? 2 : m.loai == 'camera' ? 25 : m.loai == 'mauXa' ? 15 : m.loai == 'lua' ? 30 : 7.5) * Math.PI / 180, dai = 3.6, y0 = -h.h / 2 * h.tiLe, mo = m.loai == 'sieuAm' ? 0.9 : 0.3;
      if (m.loai != 'mang') svg('path', { 'class': 'sra-lr-chum', d: 'M 0 ' + so(y0) + ' L ' + so(-dai * Math.tan(nua) - mo) + ' ' + so(y0 - dai) + ' L ' + so(dai * Math.tan(nua) + mo) + ' ' + so(y0 - dai) + ' Z' }, trong);
    }
    if (laGam(m)) {
      // ổ RJ25 ngay sau mạch đầu đo (cũng treo dưới tấm đáy)
      svg('rect', { 'class': 'sra-lr-o-cam', x: -0.75, y: so(m.loai == 'namCham' ? 1.0 : L.GAM.nuaDai), width: 1.5, height: 1.9, rx: 0.15 }, trong);
    }
    if (m.loai == 'but') {
      // mạch điều khiển cuộn nâng và ổ RJ25 sau ống giữ bút
      svg('rect', { 'class': 'sra-lr-o-cam', x: -0.75, y: 1.45, width: 1.5, height: 1.9, rx: 0.15 }, trong);
    }
    if (LOAI[m.loai].vung == 'nap') {
      // ổ RJ25 phía sau mô-đun
      let k = L.KHUON_NAP[m.loai], tz = m.z + k.z0 + 0.95;
      svg('rect', { 'class': 'sra-lr-o-cam', x: -0.75, y: so(Y(tz) - Y(m.z) - 0.95), width: 1.5, height: 1.9, rx: 0.15 }, trong);
    }
    svg('rect', { 'class': 'sra-lr-khung', x: so(-h.w / 2 * h.tiLe - 0.15), y: so(-h.h / 2 * h.tiLe - 0.15), width: so(h.w * h.tiLe + 0.3), height: so(h.h * h.tiLe + 0.3), rx: 0.35 }, trong);
    if (m.co) {
      veLinhKien(m.loai, svg('g', { transform: 'translate(-2.05 0.05)' }, trong), m.loai == 'namCham' ? 1.6 : 0.95);
      let tu = LOAI[m.loai].ten.split(' '), nua = Math.ceil(tu.length / 2), dong = [tu.slice(0, nua).join(' '), tu.slice(nua).join(' ')].filter(Boolean);
      dong.forEach((d, i) => { svg('text', { 'class': 'sra-lr-ten-co', x: 0.2, y: so(0.65 + (i - (dong.length - 1) / 2) * 1.05) }, trong).textContent = d; });
    } else veLinhKien(m.loai, trong, h.tiLe);
    if (khoa != 'loi') {
      // nút tháo (×) ở góc trên bên trái, hiện khi rê chuột, khi chọn hoặc khi đang cầm
      let nx = -h.w / 2 * h.tiLe - 0.1, ny = -h.h / 2 * h.tiLe - 0.1;
      let t = svg('g', { 'class': 'sra-lr-thao', 'data-thao': khoa, role: 'button', 'aria-label': T('Tháo cảm biến này', 'Remove this sensor') }, trong);
      svg('circle', { cx: so(nx), cy: so(ny), r: 0.62 }, t);
      svg('path', { d: 'M ' + so(nx - 0.26) + ' ' + so(ny - 0.26) + ' l 0.52 0.52 M ' + so(nx + 0.26) + ' ' + so(ny - 0.26) + ' l -0.52 0.52' }, t);
    }
    return g;
  }

  // Vẽ sơ đồ theo cấu hình c. opt.moi: các khoá vẽ dạng xem trước; opt.an: khoá đang kéo (vẽ mờ đi);
  // opt.loi: { loai, vung, x, z } vẽ bóng đỏ ở chỗ không thả được; opt.dangKeo: loại đang kéo (tô vùng nhận)
  function veSoDo(c, opt) {
    opt = opt || {};
    let banLap = L.lapXe(c), kl = L.tinhXe(banLap);
    let gam = opt.gam != null ? opt.gam : xemGam, K = gam ? SD_GAM : SD;
    let s = svg('svg', { viewBox: [K.x0, Y(K.z1), K.x1 - K.x0, K.z1 - K.z0].join(' '), 'class': 'sra-lr-so-do', role: 'group', 'aria-label': T('Sơ đồ xe nhìn từ trên xuống, mũi xe ở phía trên', 'Car diagram seen from above, nose at the top') });
    if (gam) {
      s.setAttribute('aria-label', T('Sơ đồ gầm xe nhìn từ dưới lên, mũi xe ở phía trên, bên trái sơ đồ là bên trái xe', 'Underside diagram seen from below, nose at the top, the left of the diagram is the left of the car'));
      veGam(s, c, opt, banLap);
    } else {
      veNen(s, c.son, c.banh);
      svg('text', { x: SD.x1 - 0.3, y: Y(Z_MUI) + 1.0, 'class': 'sra-lr-chu-mo', 'text-anchor': 'end' }, s).textContent = T('Mũi xe', 'Nose');
      svg('text', { x: SD.x0 + 0.3, y: Y(SD.z0) - 0.35, 'class': 'sra-lr-chu-mo' }, s).textContent = T('Đuôi xe', 'Tail');

      // vùng gắn
      let veVung = function(ten, lop) {
        let v = VUNG[ten], nhan = !!opt.dangKeo && hopVung(opt.dangKeo, ten);
        return svg('rect', { 'class': 'sra-lr-vung ' + lop + (nhan ? ' nhan-duoc' : '') + (opt.vungTren == ten ? ' dang-tren' : ''), 'data-vung': ten,
          x: v.x0, y: Y(v.z1), width: v.x1 - v.x0, height: v.z1 - v.z0, rx: 0.5 }, s);
      };
      // giá siêu âm phía mũi (vẽ tách ra phía trước): hai chân nối về mũi xe và thanh ngang
      svg('path', { d: 'M -4.15 ' + Y(ZG - 0.4) + ' L -4.15 ' + Y(VUNG.duoi.z1 + 0.05) + ' M 4.15 ' + Y(ZG - 0.4) + ' L 4.15 ' + Y(VUNG.duoi.z1 + 0.05), 'class': 'sra-lr-gia' }, s);
      veVung('gia:truoc', 'sra-lr-vung-gia');
      svg('rect', { x: -4.45, y: Y(ZG), width: 8.9, height: 0.3, rx: 0.1, 'class': 'sra-lr-thanh-gia' }, s);
      // ba giá còn lại đúng chỗ thật: hai bên (trên bánh xe) và phía đuôi
      ['gia:trai', 'gia:phai', 'gia:sau'].forEach((ten) => veVung(ten, 'sra-lr-vung-gia sra-lr-vung-gia-phu'));
      c.sa.forEach(function(m) {
        if (m.gia == 'truoc') return;
        let g = L.GIA[m.gia];
        if (m.gia == 'sau') {
          svg('rect', { x: -4.45, y: Y(-4.0), width: 8.9, height: 0.2, 'class': 'sra-lr-thanh-gia' }, s);
          svg('rect', { x: so(m.u - 0.85), y: Y(-4.2), width: 1.7, height: 1.7, 'class': 'sra-lr-thanh-gia' }, s);
        } else {
          let sg = Math.sign(g.mat);
          svg('rect', { x: so(sg < 0 ? -4.7 : 4.5), y: so(Y(m.u + 1.5)), width: 0.2, height: 3.0, 'class': 'sra-lr-thanh-gia' }, s);
          svg('rect', { x: so(sg < 0 ? -6.4 : 4.7), y: so(Y(m.u + 0.85)), width: 1.7, height: 1.7, 'class': 'sra-lr-thanh-gia' }, s);
        }
      });
      // cơ cấu nâng bắt vào mũi xe, đầu công tác lắp ở đầu cơ cấu: hai ô nối nhau, chưa lắp thì ghi tên chỗ
      svg('path', { d: 'M -7.4 ' + Y(VUNG.mui.z0) + ' L -7.4 ' + Y(VUNG.duoi.z1 + 0.05) + ' M ' + VUNG.mui.x1 + ' ' + Y(25.1) + ' L ' + VUNG.dauCo.x0 + ' ' + Y(25.1), 'class': 'sra-lr-gia sra-lr-noi-co' + (c.co ? '' : ' trong') }, s);
      veVung('mui', 'sra-lr-vung-co'); veVung('dauCo', 'sra-lr-vung-co');
      [['mui', !c.co, T('Cơ cấu nâng', 'Lift'), T('kéo thẻ vào đây', 'drag a card here')], ['dauCo', !c.co || !c.co.dau, T('Đầu công tác', 'Tool'), T('kẹp, nam châm, quạt…', 'gripper, magnet, fan…')]].forEach(function(o) {
        if (!o[1]) return;
        let v = VUNG[o[0]], x = (v.x0 + v.x1) / 2;
        svg('text', { x: x, y: Y(25.3), 'class': 'sra-lr-chu-mo sra-lr-ten-o', 'text-anchor': 'middle' }, s).textContent = o[2];
        svg('text', { x: x, y: Y(24.0), 'class': 'sra-lr-chu-mo', 'text-anchor': 'middle' }, s).textContent = o[3];
      });
      veVung('duoi', 'sra-lr-thanh');
      veVung('nap', 'sra-lr-vung-nap');
      veVung('tam', 'sra-lr-vung-tam');
      // trục dọc của xe trên thanh dưới mũi (để thấy hai bên có cân không)
      svg('path', { 'class': 'sra-lr-truc', d: 'M 0 ' + Y(VUNG.duoi.z1 - 0.1) + ' L 0 ' + Y(VUNG.duoi.z0 + 0.1) }, s);
      // vạch lưới 0,5 cm trên thanh dưới mũi
      let gVach = svg('g', { 'class': 'sra-lr-vach' }, s);
      for (let i = -6; i <= 6; i++) {
        let x = KX * i * 0.5, dai = i % 2 == 0 ? 0.5 : 0.28;
        svg('path', { d: 'M ' + so(x) + ' ' + so(Y(VUNG.duoi.z0)) + ' l 0 ' + so(-dai) }, gVach);
      }

      // dây nối từ mỗi cảm biến về ổ trên mạch chủ
      let gDay = svg('g', { 'class': 'sra-lr-day' }, s);
      let dsDay = banLap.camBien.slice();
      if (banLap.servo) dsDay.push({ servoThan: true, oMach: banLap.servo.oMach });
      banLap.tacDong.forEach((td) => { if (td.gia) dsDay.push({ khoa: khoaTD(td), oMach: td.oMach }); });
      dsDay.forEach(function(cb) {
        let khoa = cb.servoThan ? 'tren:' + c.tren.indexOf(servoCua(c)) : cb.khoa || khoaCua(cb), m = layMoDun(c, khoa);
        if (!m) return;
        if (m.servo != null) m = servoCua(c);       // cảm biến trên tay quay: dây đi xuống theo trụ servo
        let h = hinhMoDun(m), truoc = cb.oMach <= 5;
        let xo = truoc ? (cb.oMach - 3) * 1.7 : (cb.oMach - 7) * 3, zo = truoc ? 7.55 : -0.45;
        let a = h.ra, d;
        if (!truoc) d = 'M ' + so(a[0]) + ' ' + so(Y(a[1])) + ' C ' + so(a[0]) + ' ' + so(Y(a[1] - 1.2)) + ', ' + so(xo) + ' ' + so(Y(zo - 2.2)) + ', ' + so(xo) + ' ' + so(Y(zo - 0.9));
        else d = 'M ' + so(a[0]) + ' ' + so(Y(a[1])) + ' C ' + so(a[0]) + ' ' + so(Y(a[1] - 1.6)) + ', ' + so(xo) + ' ' + so(Y(zo + 2.4)) + ', ' + so(xo) + ' ' + so(Y(zo));
        svg('path', { d: d, 'data-day': khoa, 'class': opt.moi && opt.moi.indexOf(khoa) >= 0 ? 'xem-truoc' : '' }, gDay);
        svg('circle', { cx: so(xo), cy: so(Y(truoc ? zo : zo - 0.9)), r: 0.28 }, gDay);
      });

      // thước đo: khoảng cách tâm đến tâm giữa các mô-đun cạnh nhau dưới mũi xe
      let gThuoc = svg('g', { 'class': 'sra-lr-thuoc' }, s), zt = VUNG.duoi.z1 + 0.55;
      for (let i = 0; i + 1 < c.duoi.length; i++) {
        let a = KX * c.duoi[i].x, b = KX * c.duoi[i + 1].x, kc = c.duoi[i + 1].x - c.duoi[i].x;
        let moi = opt.moi && (opt.moi.indexOf('duoi:' + i) >= 0 || opt.moi.indexOf('duoi:' + (i + 1)) >= 0);
        let g = svg('g', { 'class': moi ? 'xem-truoc' : '' }, gThuoc);
        svg('path', { d: 'M ' + so(a) + ' ' + so(Y(zt)) + ' L ' + so(b) + ' ' + so(Y(zt)) + ' M ' + so(a) + ' ' + so(Y(zt - 0.25)) + ' l 0 -0.5 M ' + so(b) + ' ' + so(Y(zt - 0.25)) + ' l 0 -0.5' }, g);
        svg('text', { x: so((a + b) / 2), y: so(Y(zt) - 0.2) }, g).textContent = soViet(kc) + ' cm';
      }

    }

    // mô-đun đang gắn
    let congCua = {};
    banLap.camBien.forEach((cb) => { congCua[khoaCua(cb)] = cb.cong.slice(2); });
    banLap.tacDong.forEach((td) => { if (td.gia) congCua[khoaTD(td)] = td.cong.slice(3); });
    // cơ cấu ở mũi có thể có nhiều cổng: động cơ trước, rồi cảm biến trên đầu công tác
    ['co', 'co:dau'].forEach(function(k) {
      congCua[k] = banLap.tacDong.filter((td) => khoaTD(td) == k).map((td) => td.cong.slice(3))
        .concat(banLap.camBien.filter((cb) => khoaCua(cb) == k || (k == 'co:dau' && khoaCua(cb) == 'co:mau')).map((cb) => cb.cong.slice(2)));
    });
    let dsKhoa = gam ? c.gam.map((m, i) => 'gam:' + i) : c.sa.map((m) => 'sa:' + m.gia).concat(c.duoi.map((m, i) => 'duoi:' + i), c.tren.map((m, i) => 'tren:' + i), c.but ? ['but'] : [], c.co ? ['co'] : [], c.co && c.co.dau ? ['co:dau'] : []);
    dsKhoa.forEach(function(khoa) {
      let m = layMoDun(c, khoa);
      let lop = 'sra-lr-mo-dun' + (opt.moi && opt.moi.indexOf(khoa) >= 0 ? ' xem-truoc' : '') + (opt.an == khoa ? ' dang-keo' : '') + (opt.chon == khoa ? ' dang-chon' : '');
      let g = veMoDun(s, m, khoa, { 'class': lop });
      g.setAttribute('aria-label', tenMoDun(khoa, banLap, c) + (m.co ? T(' Bấm để xem thông số', ' Click to see its settings') : T(' Bấm để cầm lên, dùng phím mũi tên để dời', ' Click to pick it up, use the arrow keys to move it')) + (khoa.indexOf('sa:') == 0 ? T(', Q hoặc E để xoay', ', Q or E to rotate') : '') + T(', Delete để tháo.', ', Delete to remove.'));
      // số cổng ở góc trên bên phải của mô-đun (tính theo góc xoay của mô-đun)
      let h = hinhMoDun(m), t = h.goc * Math.PI / 180;
      let lx = h.w / 2 * h.tiLe - 0.1, ly = -(h.lech + h.h / 2) * h.tiLe + 0.1;
      if (laGia(m.loai) && m.gia) { lx = h.w / 2 * h.tiLe + 0.45; ly = -0.4; }     // siêu âm: cạnh sau bên phải (núm xoay ở phía trước)
      let bx = h.x + lx * Math.cos(t) - ly * Math.sin(t), by = Y(h.z) + lx * Math.sin(t) + ly * Math.cos(t);
      let gc = svg('g', { 'class': 'sra-lr-nhan-cong' }, s);
      [].concat(congCua[khoa]).reverse().forEach(function(cong, i) {
        svg('circle', { 'class': 'sra-lr-cong', cx: so(bx - 1.6 * i), cy: so(by), r: 0.74 }, gc);
        svg('text', { 'class': 'sra-lr-so-cong', x: so(bx - 1.6 * i), y: so(by + 0.37) }, gc).textContent = cong;
      });
      if (laGia(m.loai) && m.gia && m.loai != 'mang') veNumXoay(s, m, h, khoa);
    });
    if (opt.loi) {
      // bóng đỏ ở chỗ không thả được
      let g = veMoDun(s, opt.loi, 'loi', { 'class': 'sra-lr-mo-dun loi', tabindex: -1, role: 'presentation' });
      g.removeAttribute('data-cho'); g.removeAttribute('data-loai');
    }
    return { svg: s, banLap: banLap, kl: kl };
  }
  // Núm xoay của cảm biến siêu âm: một cung tròn quanh khớp xoay và một núm ở đầu cung
  // Điểm trên vòng tròn bán kính r quanh khớp xoay, ứng với góc xoay t (độ) của cảm biến
  function diemCung(h, t, r) {
    let a = (h.goc0 - t) * Math.PI / 180;
    return [h.x + r * Math.sin(a), h.z + r * Math.cos(a)];
  }
  function veNumXoay(s, m, h, khoa) {
    let r = 2.9;
    let g = svg('g', { 'class': 'sra-lr-xoay' }, s);
    let a0 = diemCung(h, -L.GOC_SA, r), a1 = diemCung(h, L.GOC_SA, r);
    svg('path', { 'class': 'sra-lr-cung', d: 'M ' + so(a0[0]) + ' ' + so(Y(a0[1])) + ' A ' + r + ' ' + r + ' 0 0 0 ' + so(a1[0]) + ' ' + so(Y(a1[1])) }, g);
    for (let t = -L.GOC_SA; t <= L.GOC_SA; t += 15) {
      let p = diemCung(h, t, r), q = diemCung(h, t, r - 0.35);
      svg('path', { 'class': 'sra-lr-vach-goc', d: 'M ' + so(p[0]) + ' ' + so(Y(p[1])) + ' L ' + so(q[0]) + ' ' + so(Y(q[1])) }, g);
    }
    let n = diemCung(h, m.goc, r);
    let num = svg('g', { 'class': 'sra-lr-num', 'data-xoay': khoa, tabindex: 0, role: 'slider', 'aria-label': T('Xoay cảm biến siêu âm ', 'Rotate ultrasonic sensor ') + L.GIA[m.gia].ten,
      'aria-valuemin': -L.GOC_SA, 'aria-valuemax': L.GOC_SA, 'aria-valuenow': m.goc, 'aria-valuetext': moTaGoc(m.goc) }, g);
    svg('circle', { cx: so(n[0]), cy: so(Y(n[1])), r: 0.62 }, num);
    svg('path', { d: 'M ' + so(n[0] - 0.3) + ' ' + so(Y(n[1]) - 0.05) + ' a 0.36 0.36 0 1 1 0.6 0.1', fill: 'none' }, num);
    if (Math.abs(m.goc) > 1e-6) {
      let c = diemCung(h, m.goc, r + 1.25);
      svg('text', { 'class': 'sra-lr-chu-goc', x: so(c[0]), y: so(Y(c[1]) + 0.3), 'text-anchor': 'middle' }, g).textContent = soViet(Math.abs(m.goc)) + '°';
    }
  }

  function veKhay() {
    let $k = $('<div class="sra-lr-khay" data-cho="khay" role="group" aria-label="' + T('Khay linh kiện', 'Parts tray') + '"></div>');
    let het = hetO(self.cauHinh);
    let hetChung = het;
    THU_TU.forEach(function(loai) {
      let con = conLai(self.cauHinh, loai);
      // cơ cấu và đầu công tác có thể thay cho cái đang lắp, nên chỉ khoá thẻ khi đủ ổ mà cũng không thay được
      let het = hetChung && !(dauCua(loai) || LOAI[loai].coCau ? ghepCo(loai, 'khay').c : false);
      let nhom = NHOM_KHAY.find((n) => n.dau == loai);
      if (nhom) $k.append($('<div class="sra-lr-ten-nhom"></div>').text(nhom.ten));
      let $the = $('<button type="button" class="sra-lr-the"></button>').attr('data-loai', loai).attr('data-tu', 'khay')
        .attr('title', het && con > 0 ? LOI_HET_O : LOAI[loai].moTa).prop('disabled', con <= 0 || het)
        .attr('aria-label', LOAI[loai].tenDay + T(', còn ' + con + ' trong khay. ', ', ' + con + ' left in the tray. ') + (het ? LOI_HET_O : LOAI[loai].moTa + T('. Enter để tự gắn vào chỗ trống.', '. Enter to mount it in a free spot.')));
      let kich = { sieuAm: [5.2, 2.4], laze: [3.4, 2.4], camera: [4.0, 2.5], mauXa: [3.0, 3.2], lua: [3.0, 2.2], mang: [3.0, 4.4], doLine: [2.2, 2.4], mau: [2.2, 2.6], but: [2.8, 2.8], cham: [2.2, 2.4], gyro: [3.0, 3.0], gps: [3.0, 3.3], lidar: [4.3, 4.3], servo: [2.6, 3.6], namCham: [2.4, 2.4] }[loai] || KICH_CO;
      // thẻ lớn: hình to, tên, mô tả và chỗ gắn, để cuộn chuột xem lần lượt từng cảm biến
      let s = svg('svg', { viewBox: [-kich[0] / 2, -kich[1] / 2, kich[0], kich[1]].join(' '), width: kich[0] * 22, height: kich[1] * 22, 'aria-hidden': 'true' });
      veLinhKien(loai, s);
      $the.append(s);
      $the.append($('<span class="sra-lr-ten"></span>').text(LOAI[loai].ten));
      $the.append($('<span class="sra-lr-con"></span>').text(con <= 0 ? T('đã gắn', 'all used') : (het ? T('hết ổ', 'no socket') : T('còn ', '') + con + T('', ' left'))));
      $the.append($('<span class="sra-lr-mo-ta-the"></span>').text(LOAI[loai].moTa));
      $the.append($('<span class="sra-lr-gan-o"></span>').text(T('Gắn ở: ', 'Mounts on: ') + noiGan(loai)));
      $k.append($the);
    });
    return $k;
  }

  function veDanhSachCong(banLap) {
    let $d = $('<div class="sra-lr-thong-tin"></div>');
    let $ds = $('<ol class="sra-lr-ds-cong"></ol>');
    banLap.camBien.forEach(function(cb) {
      let ten = LOAI[cb.loai].ten + ((cb.loai == 'doLine' || cb.loai == 'mau' || laGia(cb.loai)) && cb.ten ? ' ' + cb.ten : '');
      let khoa = khoaCua(cb);
      $ds.append($('<li></li>').attr('data-khoa', khoa).attr('data-chon-khoa', khoa).attr('title', T('Bấm để chọn cảm biến này', 'Click to select this sensor'))
        .append($('<span class="sra-lr-huy-hieu"></span>').text(cb.cong.slice(2)))
        .append($('<span class="sra-lr-ten-cong"></span>').text(ten).append(cb.oMach ? $('<small></small>').text(T(' ổ ', ' socket ') + cb.oMach) : ''))
        .append($('<button type="button" class="sra-lr-nut-thao"></button>').text(T('Tháo', 'Remove')).attr('data-thao', khoa).attr('aria-label', T('Tháo ', 'Remove ') + LOAI[cb.loai].tenDay + (cb.ten ? ' ' + cb.ten : ''))));
    });
    let sv = servoCua(self.cauHinh);
    if (sv && banLap.servo) {
      let khoa = 'tren:' + self.cauHinh.tren.indexOf(sv);
      $ds.append($('<li class="sra-lr-cong-servo"></li>').attr('data-khoa', khoa).attr('data-chon-khoa', khoa).attr('title', T('Bấm để chọn servo', 'Click to select the servo'))
        .append($('<span class="sra-lr-huy-hieu"></span>').text('C'))
        .append($('<span class="sra-lr-ten-cong"></span>').text('Servo').append($('<small></small>').text(T(' ổ ', ' socket ') + banLap.servo.oMach)))
        .append($('<button type="button" class="sra-lr-nut-thao"></button>').text(T('Tháo', 'Remove')).attr('data-thao', khoa).attr('aria-label', T('Tháo servo và các cảm biến trên tay quay', 'Remove the servo and the sensors on its arm'))));
    }
    // động cơ ngoài hai bánh: nam châm dưới gầm, cơ cấu công tác
    banLap.tacDong.forEach(function(td) {
      let khoa = khoaTD(td);
      let ten = td.loai == 'namCham' ? LOAI.namCham.ten + ' ' + td.ten : TEN_TD[td.loai] + (td.ten ? ' ' + td.ten : '');
      $ds.append($('<li class="sra-lr-cong-servo"></li>').attr('data-khoa', khoa).attr('data-chon-khoa', khoa)
        .append($('<span class="sra-lr-huy-hieu"></span>').text(td.cong.slice(3)))
        .append($('<span class="sra-lr-ten-cong"></span>').text(ten).append($('<small></small>').text(T(' ổ ', ' socket ') + td.oMach)))
        .append($('<button type="button" class="sra-lr-nut-thao"></button>').text(T('Tháo', 'Remove')).attr('data-thao', khoa).attr('aria-label', T('Tháo ', 'Remove ') + ten)));
    });
    $d.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Cổng trong chương trình (' + tongMoDun(self.cauHinh) + '/' + L.SO_O + ' ổ cắm)', 'Ports in the program (' + tongMoDun(self.cauHinh) + '/' + L.SO_O + ' sockets)')));
    if (banLap.camBien.length || sv || banLap.tacDong.length) $d.append($ds); else $d.append($('<p class="sra-lr-trong-khong"></p>').text(T('Xe chưa có cảm biến nào. Kéo một cảm biến từ khay vào xe.', 'The car has no sensors yet. Drag a sensor from the tray onto the car.')));
    return $d;
  }

  // Độ cao từng cảm biến siêu âm (tâm cảm biến so với mặt sân): nút − và + bước 0,5 cm
  function veDoCao(khoaChon) {
    let $s = $('<div class="sra-lr-do-cao"></div>');
    $s.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Độ cao (tâm cảm biến so với mặt sân)', 'Height (sensor center above the floor)')));
    self.cauHinh.sa.filter((m) => !khoaChon || 'sa:' + m.gia == khoaChon).forEach(function(m) {
      let gh = L.gioiHanCao(m.gia, m.u, m.goc, self.cauHinh), khoa = 'sa:' + m.gia, ten = T('siêu âm ', 'ultrasonic ') + L.GIA[m.gia].ten;
      $s.append($('<div class="sra-lr-hang-cao"></div>').attr('data-khoa', khoa)
        .append($('<span class="sra-lr-ten-cao"></span>').text(viet(L.GIA[m.gia].ten)))
        .append($('<button type="button" class="sra-lr-nut-cao">−</button>').attr({ 'data-cao': khoa, 'data-buoc': -0.5, 'aria-label': T('Hạ ' + ten + ' 0,5 cm', 'Lower ' + ten + ' 0.5 cm') }).prop('disabled', m.cao <= gh[0] && !L.nganBanh(m.gia, m.u, m.goc, self.cauHinh)))      // ngang bánh: vẫn bấm được để xem gợi ý dời lên trước
        .append($('<output class="sra-lr-gia-tri-cao"></output>').text(soViet(m.cao) + ' cm').attr('aria-label', ten + ' cao ' + soViet(m.cao) + ' cm'))
        .append($('<button type="button" class="sra-lr-nut-cao">+</button>').attr({ 'data-cao': khoa, 'data-buoc': 0.5, 'aria-label': T('Nâng ' + ten + ' 0,5 cm', 'Raise ' + ten + ' 0.5 cm') }).prop('disabled', m.cao >= gh[1]))
        .append($('<span class="sra-lr-mien-cao"></span>').text(soViet(gh[0]) + '–' + soViet(gh[1]))));
    });
    return $s;
  }

  // Servo: hướng lắp, tay quay, cảm biến trên tay quay, thử góc
  const KIEU_TRUC = [
    { ma: 'dung', ten: T('Trục đứng', 'Vertical axis'), moTa: T('tay quay quét ngang, từ phải qua trước sang trái', 'the arm sweeps sideways, from right through front to left'), nghieng: 0, xoay: 0 },
    { ma: 'lac', ten: T('Trục nằm dọc', 'Lengthwise axis'), moTa: T('tay quay quét dọc: từ phải lên đỉnh rồi sang trái', 'the arm sweeps up: from right over the top to left'), nghieng: 90, xoay: 0 },
    { ma: 'gat', ten: T('Trục nằm ngang', 'Crosswise axis'), moTa: T('tay quay gật: từ trước lên đỉnh rồi ra sau', 'the arm nods: from front over the top to back'), nghieng: 90, xoay: 90 }
  ];
  const kieuTruc = (sv) => (KIEU_TRUC.find((k) => k.nghieng == sv.nghieng && (k.nghieng == 0 || k.xoay == sv.xoay)) || { ma: 'tuy' }).ma;
  const TEN_DIEM = T({ don: ['đầu tay'], doi: ['đầu trước', 'đầu sau'], chuThap: ['nhánh trước', 'nhánh trái', 'nhánh sau', 'nhánh phải'], dia: ['giữa đĩa'], ngang: ['bên trái', 'bên phải'] },
    { don: ['arm tip'], doi: ['front end', 'back end'], chuThap: ['front branch', 'left branch', 'back branch', 'right branch'], dia: ['disc center'], ngang: ['left side', 'right side'] });
  function veServo(banLap) {
    let sv = servoCua(self.cauHinh), c = self.cauHinh;
    let $s = $('<div class="sra-lr-servo"></div>');
    let cDc = banLap && banLap.servo ? banLap.servo.cong.replace('out', '') : 'C';
    $s.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Servo (động cơ ' + cDc + ')', 'Servo (motor ' + cDc + ')')));
    let nut = (thuoc, chu, chon, tat, goiY) => $('<button type="button" class="sra-lr-nut-servo"></button>').attr(thuoc).text(chu)
      .toggleClass('chon', !!chon).prop('disabled', !!tat).attr('aria-pressed', chon ? 'true' : 'false').attr('title', goiY || '');
    // hướng lắp
    let kt = kieuTruc(sv);
    let $h = $('<div class="sra-lr-hang-servo" role="group"></div>').attr('aria-label', T('Hướng lắp servo', 'Servo mounting direction')).append($('<span class="sra-lr-ten-servo"></span>').text(T('Hướng', 'Axis')));
    KIEU_TRUC.forEach((k) => $h.append(nut({ 'data-servo-truc': k.ma }, k.ten, kt == k.ma, false, k.moTa)));
    $s.append($h);
    [['nghieng', T('Nghiêng', 'Tilt'), 0, 90], ['xoay', T('Xoay', 'Rotate'), -180, 180]].forEach(function(v) {
      let $t = $('<div class="sra-lr-hang-servo sra-lr-servo-tuy" role="group"></div>').attr('aria-label', v[1] + T(' hướng lắp', ' mounting'));
      $s.append($t);
      $t.append($('<span class="sra-lr-ten-servo"></span>').text(v[1]))
        .append(nut({ 'data-servo-goc': v[0], 'data-buoc': -15, 'aria-label': T('Giảm ', 'Decrease ') + v[1].toLowerCase() + ' 15°' }, '−', false, v[0] == 'nghieng' && sv[v[0]] <= v[2]))
        .append($('<output class="sra-lr-gia-tri-cao"></output>').text(soViet(sv[v[0]]) + '°'))
        .append(nut({ 'data-servo-goc': v[0], 'data-buoc': 15, 'aria-label': T('Tăng ', 'Increase ') + v[1].toLowerCase() + ' 15°' }, '+', false, v[0] == 'nghieng' && sv[v[0]] >= v[3]));
    });
    $s.append($('<p class="sra-lr-servo-mo-ta"></p>').text(moTaServo(sv)));
    // tay quay
    let $q = $('<div class="sra-lr-hang-servo" role="group" aria-label="Tay quay"></div>').append('<span class="sra-lr-ten-servo">Tay quay</span>');
    L.DS_TAY.forEach((t) => $q.append(nut({ 'data-servo-tay': t }, L.TAY[t].ten.replace('Tay ', '').replace(/^./, (a) => a.toUpperCase()), sv.tay == t)));
    $s.append($q);
    // cảm biến trên từng điểm gắn
    L.TAY[sv.tay].diem.forEach(function(d, i) {
      let $g = $('<div class="sra-lr-hang-servo" role="group"></div>').attr('aria-label', T('Cảm biến ở ', 'Sensor at ') + TEN_DIEM[sv.tay][i]).attr('data-khoa', 'servo:' + i);
      $g.append($('<span class="sra-lr-ten-servo"></span>').text(viet(TEN_DIEM[sv.tay][i])));
      [[null, T('Trống', 'Empty')], ['sieuAm', LOAI.sieuAm.ten], ['laze', LOAI.laze.ten], ['doLine', LOAI.doLine.ten], ['mauXa', T('Màu nhìn xa', 'Far color')]].forEach(function(l) {
        let dang = sv.gan[i] == l[0], lyDo = '';
        if (l[0] && !dang) {
          let gan = sv.gan.slice(); gan[i] = null;
          lyDo = L.loiGanServo(sv.tay, gan, i, l[0]) || (conLai(c, l[0]) <= 0 ? T('Trong khay không còn ', 'No more in the tray: ') + LOAI[l[0]].tenDay + '.' : '') || (!sv.gan[i] && hetO(c) ? LOI_HET_O : '');
        }
        $g.append(nut({ 'data-servo-gan': i, 'data-loai-gan': l[0] || '' }, l[1], dang, !!lyDo, lyDo));
      });
      $s.append($g);
    });
    // thử góc trên xe 3D
    let gocDang = typeof robot != 'undefined' && robot.sraServo ? Math.round(robot.sraServo.position_target) : L.SERVO.gocDau;
    $s.append($('<label class="sra-lr-hang-servo sra-lr-thu-goc"></label>').append($('<span class="sra-lr-ten-servo"></span>').text(T('Thử góc', 'Try angle')))
      .append($('<input type="range" min="0" max="180" step="5" class="sra-lr-thanh-goc">').val(gocDang).attr('aria-label', T('Thử quay servo tới góc', 'Try turning the servo to an angle')))
      .append($('<output class="sra-lr-gia-tri-cao"></output>').text(gocDang + '°')));
    return $s;
  }
  function moTaServo(sv) {
    let k = KIEU_TRUC.find((x) => x.ma == kieuTruc(sv));
    if (k) return viet(k.moTa) + '.';
    return T('Mặt quét nghiêng ' + soViet(sv.nghieng) + '°, hướng giữa hành trình (90°) xoay ' + soViet(Math.abs(sv.xoay)) + '° sang ' + (sv.xoay >= 0 ? 'trái' : 'phải') + '.', 'Sweep plane tilted ' + soViet(sv.nghieng) + '°, mid-travel direction (90°) turned ' + soViet(Math.abs(sv.xoay)) + '° ' + (sv.xoay >= 0 ? 'left' : 'right') + '.');
  }
  // Đổi servo: patch là các trường mới (nghieng, xoay, tay, gan)
  function datServo(patch, tb) {
    let c = tho(self.cauHinh), sv = servoCua(c);
    if (!sv) return null;
    Object.assign(sv, patch);
    if (patch.tay) sv.gan = L.TAY[patch.tay].diem.map((d, i) => sv.gan[i] || null).map((l, i, a) => l && !L.loiGanServo(sv.tay, a.slice(0, i).concat([null], a.slice(i + 1)), i, l) ? l : null);
    let cc = L.chuanHoaCauHinh(c);
    return { c: cc, den: 'tren:' + cc.tren.findIndex((m) => m.loai == 'servo'), tb: tb };
  }
  function bamServo(e) {
    let sv = servoCua(self.cauHinh);
    if (!sv) return false;
    if (e.getAttribute('data-servo-truc')) {
      let k = KIEU_TRUC.find((x) => x.ma == e.getAttribute('data-servo-truc'));
      apDung(datServo({ nghieng: k.nghieng, xoay: k.xoay }, T('Servo lắp ', 'Servo mounted on ') + k.ten.toLowerCase() + ': ' + k.moTa + '.'));
    } else if (e.getAttribute('data-servo-goc')) {
      let ten = e.getAttribute('data-servo-goc'), moi = sv[ten] + Number(e.getAttribute('data-buoc'));
      let p = {}; p[ten] = ten == 'nghieng' ? kep(moi, 0, 90) : moi;
      let kq = datServo(p, '');
      if (kq) kq.tb = moTaServo(servoCua(kq.c));
      apDung(kq);
    } else if (e.getAttribute('data-servo-tay')) {
      let t = e.getAttribute('data-servo-tay');
      apDung(datServo({ tay: t }, T('Đã lắp ', 'Fitted ') + L.TAY[t].ten.toLowerCase() + '.'));
    } else if (e.getAttribute('data-servo-gan') != null) {
      let i = Number(e.getAttribute('data-servo-gan')), l = e.getAttribute('data-loai-gan') || null, gan = sv.gan.slice();
      gan[i] = l;
      apDung(datServo({ gan: gan }, l ? T('Đã gắn ' + LOAI[l].tenDay + ' lên ' + TEN_DIEM[sv.tay][i] + ' của tay quay.', 'Mounted the ' + LOAI[l].tenDay + ' on the ' + TEN_DIEM[sv.tay][i] + ' of the arm.') : T('Đã tháo cảm biến ở ' + TEN_DIEM[sv.tay][i] + ' của tay quay.', 'Removed the sensor from the ' + TEN_DIEM[sv.tay][i] + ' of the arm.')));
    } else return false;
    let k = ['data-servo-truc', 'data-servo-goc', 'data-servo-tay', 'data-servo-gan'].find((a) => e.getAttribute(a) != null);
    let sel = '[' + k + '="' + e.getAttribute(k) + '"]' + (e.getAttribute('data-buoc') ? '[data-buoc="' + e.getAttribute('data-buoc') + '"]' : '') + (e.getAttribute('data-loai-gan') != null ? '[data-loai-gan="' + e.getAttribute('data-loai-gan') + '"]' : '');
    let n = $bang && $bang.find('.sra-lr-servo ' + sel)[0];
    if (n && !n.disabled) n.focus();
    return true;
  }

  // ---------- Cơ cấu công tác phía mũi ----------
  const TEN_TD = T({ tay: 'Cánh tay', truot: 'Thanh trượt', kep: 'Kẹp gắp', namCham: 'Nam châm', sung: 'Súng bắn bi', quat: 'Quạt thổi', conLan: 'Con lăn hút vật', mang: 'Máng thả hộp' }, { tay: 'Arm', truot: 'Linear lift', kep: 'Gripper', namCham: 'Magnet', sung: 'Ball launcher', quat: 'Blower fan', conLan: 'Intake rollers', mang: 'Kit dispenser' });
  const KIEU_CO = [
    { ma: null, ten: T('Không có', 'None') },
    { ma: 'coDinh', ten: T('Giá cố định', 'Fixed bracket'), moTa: T('Đầu công tác bắt cố định trước mũi xe, sát mặt sân.', 'The tool is fixed in front of the nose, close to the floor.') },
    { ma: 'tay1', ten: T('Cánh tay 1 đoạn', '1-segment arm'), moTa: T('Cánh tay nâng hạ quanh trục ngang, motor N20 1:298 (một cổng động cơ). Góc 0° là nằm ngang, dương là nâng lên.', 'An arm that swings up and down about a crosswise axis, N20 1:298 motor (one motor port). 0° is level, positive is up.') },
    { ma: 'tay2', ten: T('Cánh tay 2 đoạn', '2-segment arm'), moTa: T('Cần cẩu hai đoạn: khớp vai và khớp khuỷu, mỗi khớp một motor N20 1:298 (hai cổng động cơ). Góc khớp khuỷu tính so với đoạn 1.', 'A two-segment crane: shoulder and elbow joints, one N20 1:298 motor each (two motor ports). The elbow angle is measured from segment 1.') },
    { ma: 'truot', ten: T('Thanh trượt', 'Linear lift'), moTa: T('Xe trượt chạy lên xuống trên ray đứng nhờ motor N20 1:100 và bánh răng – thanh răng; vị trí đọc bằng độ của bánh răng.', 'A carriage runs up and down a vertical rail, driven by an N20 1:100 motor through a rack and pinion; position is read in pinion degrees.') }
  ];
  const maCo = (co) => !co ? null : co.loai == 'tay' ? 'tay' + (co.doan || 1) : co.loai;
  const coTuMa = (ma, cu) => !ma ? null : Object.assign({ dau: cu ? cu.dau : 'namCham', mau: cu ? cu.mau : false }, ma.indexOf('tay') == 0 ? { loai: 'tay', doan: Number(ma.slice(3)) } : { loai: ma });
  // Đặt cơ cấu co vào cấu hình c (mặc định: cấu hình đang dùng). gon: câu báo không kèm mô tả cơ cấu
  function datCo(co, c, gon) {
    c = c || tho(self.cauHinh);
    c.co = co;
    // quá số ổ cắm thì báo, không để bước chuẩn hoá tự bỏ bớt cảm biến khác cho vừa
    if (co && (co.loai != 'coDinh' || co.dau) && !c.duoi.some((m) => m.loai == 'cham')) {
      let can = L.soOCo(Object.assign({}, co, { mau: false })), con = L.SO_O - tongMoDun(Object.assign({}, c, { co: null }));
      if (can > con) return { loi: T('Bộ này cần ' + can + ' ổ cắm nhưng mạch chủ chỉ còn ' + con + ' ổ dành cho nó. Tháo bớt cảm biến trước.', 'This set needs ' + can + ' sockets but the main board has only ' + con + ' for it. Remove a sensor first.') };
    }
    let cc = L.chuanHoaCauHinh(c);
    if (!co) return { c: cc, tb: T('Đã tháo cơ cấu công tác ở mũi xe.', 'Removed the front tool mechanism.') };
    if (!cc.co) {
      if (c.duoi.some((m) => m.loai == 'cham')) return { loi: T('Tấm cản của cảm biến chạm đang chiếm mũi xe. Tháo cảm biến chạm trước.', 'The touch sensor bumper takes up the nose. Remove the touch sensor first.') };
      if (co.loai == 'coDinh' && !co.dau) return { loi: T('Giá cố định cần một đầu công tác (ví dụ nam châm, quạt hoặc con lăn).', 'The fixed bracket needs a tool (for example a magnet, fan or rollers).') };
      return { loi: LOI_HET_O };
    }
    if (L.soOCo(cc.co) < L.soOCo(co) && co.mau && !cc.co.mau) return { c: cc, tb: T('Không còn cảm biến màu hoặc ổ cắm cho cảm biến màu ở đầu cần.', 'No color sensor or socket left for the arm tip.') };
    let k = KIEU_CO.find((x) => x.ma == maCo(cc.co));
    let sa = cc.sa.find((m) => m.gia == 'truoc');
    return { c: cc, tb: T('Đã lắp ', 'Fitted ') + k.ten.toLowerCase() + (cc.co.dau ? T(' với ', ' with ') + (cc.co.dau == 'kep' ? T('kẹp gắp', 'a gripper') : cc.co.dau == 'quat' ? T('quạt thổi', 'a blower fan') : cc.co.dau == 'conLan' ? T('con lăn hút vật', 'intake rollers') : cc.co.dau == 'sung' ? T('súng bắn bi', 'a ball launcher') : cc.co.dau == 'long' ? T('lồng giữ khối', 'a block cage') : cc.co.dau == 'congTac' ? T('công tắc chạm', 'a touch switch') : T('nam châm điện', 'an electromagnet')) : '') + '.' + (gon ? '' : ' ' + k.moTa) +
      (sa ? T(' ' + viet(LOAI[sa.loai].tenDay) + ' ở mũi nâng lên ' + soViet(sa.cao) + ' cm để cao hơn cơ cấu.', ' The front ' + LOAI[sa.loai].tenDay + ' was raised to ' + soViet(sa.cao) + ' cm to clear the mechanism.') : '') };
  }
  // Lắp một thẻ cơ cấu nâng hoặc đầu công tác vào mũi xe. Đổi cơ cấu thì giữ lại đầu đang có nếu lắp được;
  // thả đầu công tác khi chưa có cơ cấu thì đầu bắt thẳng vào giá cố định ở mũi.
  const dauHop = (loaiCo, dau) => dau == 'long' || dau == 'congTac' ? loaiCo == 'tay' : dau == 'conLan' ? loaiCo != 'tay' : true;
  function ghepCo(loai, tu) {
    let co0 = self.cauHinh.co, c = tho(self.cauHinh);
    if (tu == 'co' || tu == 'co:dau') return { loi: '', khongDoi: true, den: tu, c: self.cauHinh };
    if (layMoDun(c, tu)) boMoDun(c, tu);          // nam châm dời từ dưới gầm lên
    else if (conLai(c, loai) <= 0) return { loi: T('Trong khay không còn ', 'No more in the tray: ') + LOAI[loai].tenDay + '.' };
    let kq, den;
    if (LOAI[loai].coCau) {
      let co = coTuMa(LOAI[loai].coCau, co0 || { dau: null, mau: false }), bo = co.dau && !dauHop(co.loai, co.dau) ? co.dau : null;
      if (bo) { co.dau = null; co.mau = false; }
      den = 'co';
      kq = datCo(co, c, true);
      if (kq.c && bo) kq.tb += ' ' + viet(LOAI[loaiDau(bo)].tenDay) + T(' không lắp được trên cơ cấu này nên đã cất vào khay.', ' does not fit this mechanism, so it went back to the tray.');
      else if (kq.c && !co.dau) kq.tb += T(' Giờ kéo một đầu công tác vào đầu cơ cấu.', ' Now drag a tool onto its end.');
    } else {
      let dau = dauCua(loai), kieu = co0 ? co0.loai : 'coDinh';
      if (!dauHop(kieu, dau)) {
        return { loi: dau == 'conLan' ? T('Con lăn phải nằm ngang sát sân nên không lắp được ở đầu cánh tay. Đổi cánh tay thành thanh trượt, hoặc tháo cánh tay.', 'The rollers must stay level and close to the floor, so they do not fit on an arm. Swap the arm for the linear lift, or remove it.')
          : viet(LOAI[loai].tenDay) + T(' chỉ lắp được ở đầu cánh tay. Kéo một cánh tay lên mũi xe trước.', ' only fits at the end of an arm. Drag an arm onto the nose first.') };
      }
      den = 'co:dau';
      kq = datCo(Object.assign({}, co0 || { loai: 'coDinh' }, { dau: dau, mau: false }), c, true);
    }
    if (kq.c) kq.den = den;
    return kq;
  }
  function veCoCau(banLap) {
    let c = self.cauHinh, co = c.co;
    let $s = $('<div class="sra-lr-servo sra-lr-co-cau"></div>');
    $s.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Cơ cấu công tác ở mũi xe', 'Front tool mechanism')));
    let nut = (thuoc, chu, chon, tat, goiY) => $('<button type="button" class="sra-lr-nut-servo"></button>').attr(thuoc).text(chu)
      .toggleClass('chon', !!chon).prop('disabled', !!tat).attr('aria-pressed', chon ? 'true' : 'false').attr('title', goiY || '');
    let coCham = c.duoi.some((m) => m.loai == 'cham');
    let $h = $('<div class="sra-lr-hang-servo" role="group"></div>').attr('aria-label', T('Kiểu cơ cấu', 'Mechanism type')).append($('<span class="sra-lr-ten-servo"></span>').text(T('Kiểu', 'Type')));
    KIEU_CO.forEach((k) => $h.append(nut({ 'data-co-kieu': k.ma || '' }, k.ten, maCo(co) == k.ma, !!k.ma && coCham, coCham && k.ma ? T('Tháo cảm biến chạm trước: tấm cản chiếm mũi xe.', 'Remove the touch sensor first: its bumper takes up the nose.') : (k.moTa || ''))));
    $s.append($h);
    if (co) {
      let $d = $('<div class="sra-lr-hang-servo" role="group"></div>').attr('aria-label', T('Đầu công tác', 'Tool')).append($('<span class="sra-lr-ten-servo"></span>').text(T('Đầu', 'Tool')));
      [[null, T('Không có', 'None')], ['namCham', T('Nam châm điện', 'Electromagnet')], ['kep', T('Kẹp gắp', 'Gripper')], ['quat', T('Quạt thổi', 'Blower fan')], ['conLan', T('Con lăn hút vật', 'Intake rollers')], ['sung', T('Súng bắn bi', 'Ball launcher')], ['long', T('Lồng', 'Cage')], ['congTac', T('Công tắc chạm', 'Touch switch')]].forEach(function(d) {
        $d.append(nut({ 'data-co-dau': d[0] || '' }, d[1], co.dau == d[0], (co.loai == 'coDinh' && !d[0]) || ((d[0] == 'long' || d[0] == 'congTac') && co.loai != 'tay') || (d[0] == 'conLan' && co.loai == 'tay'),
          d[0] == 'quat' ? T('Cánh quạt Ø 5 cm thổi gió về phía trước, tắt được nến cách khoảng 25 cm.', 'A 5 cm fan that blows forward; it can blow out a candle about 25 cm away.') : d[0] == 'conLan' ? (co.loai == 'tay' ? T('Con lăn phải nằm ngang sát sân nên chỉ bắt được trên giá cố định hoặc thanh trượt.', 'The rollers must stay level and close to the floor, so they fit only the fixed bracket or the lift.') : T('Hai con lăn quay ngược chiều kéo vật rộng 2 đến 3,5 cm (vật tròn tới 4 cm) vào giữa bằng ma sát.', 'Two rollers spin in opposite directions and pull in objects 2 to 3.5 cm wide (round ones up to 4 cm) by friction.')) : d[0] == 'congTac' ? T('Công tắc ở mút cánh tay, bị nhấn khi tay nâng lên chạm vật. Chỉ bắt được trên cánh tay.', 'A switch at the tip of the arm, pressed when the rising arm meets something. Fits the lift arm only.') : d[0] == 'long' ? (co.loai != 'tay' ? T('Lồng chỉ treo ở đầu cánh tay.', 'The cage only hangs from the lift arm.') : T('Lồng chữ U hở về phía mũi xe: hạ tay để úp lên khối, nâng tay để mở.', 'U-shaped cage open towards the nose: lower the arm to trap a block, raise it to let go.')) : ''));
      });
      $s.append($d);
      if (co.dau == 'namCham') $s.append($('<div class="sra-lr-hang-servo" role="group"></div>').append($('<span class="sra-lr-ten-servo"></span>').text(T('Màu', 'Color')))
        .append(nut({ 'data-co-mau': co.mau ? '0' : '1' }, co.mau ? T('Có cảm biến màu ở đầu', 'Color sensor on the tool') : T('Thêm cảm biến màu ở đầu', 'Add a color sensor on the tool'), co.mau)));
      if (co.dau == 'long') $s.append($('<div class="sra-lr-hang-servo" role="group"></div>').append($('<span class="sra-lr-ten-servo"></span>').text(T('Màu', 'Color')))
        .append(nut({ 'data-co-mau': co.mau ? '0' : '1' }, co.mau ? T('Có cảm biến màu nhìn ra trước', 'Forward-looking color sensor fitted') : T('Thêm cảm biến màu nhìn ra trước', 'Add a forward-looking color sensor'), co.mau)));
      let k = KIEU_CO.find((x) => x.ma == maCo(co));
      $s.append($('<p class="sra-lr-servo-mo-ta"></p>').text(k.moTa + moTaGioiHan(banLap)));
      // thử trên xe 3D
      let r = typeof robot != 'undefined' && robot.sraTacDong ? robot.sraTacDong : [];
      r.forEach(function(td, i) {
        if (td.sraLoai == 'namCham') {
          if (td.sraMoTa.gam != null) return;
          $s.append($('<div class="sra-lr-hang-servo sra-lr-thu-goc"></div>').append($('<span class="sra-lr-ten-servo"></span>').text(T('Thử', 'Try')))
            .append(nut({ 'data-thu-nam-cham': i }, td.power ? T('Tắt nam châm', 'Magnet off') : T('Bật nam châm', 'Magnet on'), !!td.power)));
          return;
        }
        if (td.sraLoai == 'sung') {
          $s.append($('<div class="sra-lr-hang-servo sra-lr-thu-goc"></div>').append($('<span class="sra-lr-ten-servo"></span>').text(T('Thử', 'Try')))
            .append(nut({ 'data-thu-sung': i, 'data-viec': 'keo' }, T('Lên dây', 'Draw back')))
            .append(nut({ 'data-thu-sung': i, 'data-viec': 'ban' }, T('Bắn', 'Fire'))));
          return;
        }
        if (td.sraLoai == 'mang') return;
        if (td.sraLoai == 'quat' || td.sraLoai == 'conLan') {
          let quat = td.sraLoai == 'quat';
          let $t = $('<div class="sra-lr-hang-servo sra-lr-thu-goc"></div>').append($('<span class="sra-lr-ten-servo"></span>').text(T('Thử', 'Try')));
          (quat ? [[1, T('Bật quạt', 'Fan on')], [0, T('Tắt quạt', 'Fan off')]] : [[1, T('Hút vào', 'Pull in')], [-1, T('Đẩy ra', 'Push out')], [0, T('Đứng yên', 'Stop')]])
            .forEach((x) => $t.append(nut({ 'data-thu-quay': i, 'data-muc': x[0] }, x[1])));
          $t.append(quat ? nut({ 'data-thu-vat': 'nen' }, T('Đặt nến trước xe', 'Put a candle ahead')) : nut({ 'data-thu-vat': 'khoi' }, T('Đặt khối trước xe', 'Put a block ahead')));
          $s.append($t);
          return;
        }
        let ten = td.sraLoai == 'kep' ? T('Độ mở', 'Opening') : td.sraLoai == 'truot' ? T('Độ cao', 'Height') : (td.sraMoTa.khop == 2 ? T('Khuỷu', 'Elbow') : T('Vai', 'Shoulder'));
        let dv = td.doMoiCm ? (v) => soViet(Math.round(v / td.doMoiCm * 10) / 10) + ' cm' : (v) => Math.round(v) + '°';
        let buoc = td.doMoiCm ? Math.max(1, Math.round(td.doMoiCm / 10)) : 5;
        let v = Math.round(td.position_target);
        $s.append($('<label class="sra-lr-hang-servo sra-lr-thu-goc"></label>').append($('<span class="sra-lr-ten-servo"></span>').text(ten))
          .append($('<input type="range" class="sra-lr-thanh-co">').attr({ min: Math.ceil(td.gocMin), max: Math.floor(td.gocMax), step: buoc, 'data-thu-co': i, 'aria-label': T('Thử ', 'Try ') + ten.toLowerCase() }).val(v))
          .append($('<output class="sra-lr-gia-tri-cao"></output>').text(dv(v))));
      });
    }
    return $s;
  }
  function moTaGioiHan(banLap) {
    let ds = [];
    (banLap.vatPhu || []).forEach(function(v) {
      if (v.kep || !v.gioiHan) return;
      if (v.kieu == 'truot') ds.push(T('hành trình ' + soViet(v.gioiHan[1]) + ' cm', 'stroke ' + soViet(v.gioiHan[1]) + ' cm'));
      else ds.push((v.id == 'tay2' ? T('khuỷu ', 'elbow ') : T('vai ', 'shoulder ')) + soViet(v.gioiHan[0]) + '°…' + soViet(v.gioiHan[1]) + '°');
    });
    return ds.length ? T(' Với bản lắp này: ', ' With this build: ') + ds.join(', ') + T(' (tới đó thì đụng phần khác của xe).', ' (beyond that it hits another part of the car).') : '';
  }
  // Đặt vật thử trên trục giữa xe, trước mũi: nến đang cháy (thử cảm biến lửa, quạt) hoặc khối gỗ (thử con lăn)
  let vatThu = null;
  function datVatThu(loai) {
    if (typeof robot == 'undefined' || !robot.body) return;
    if (vatThu) try { vatThu(); } catch (e) { /* sân vừa nạp lại, vật đã mất */ }
    let s = babylon.scene, d = robot.body.getDirection(BABYLON.Axis.Z), p = robot.body.getAbsolutePosition();
    let xa = loai == 'nen' ? 34 : 22, x = p.x + d.x * xa, z = p.z + d.z * xa;
    if (loai == 'nen') { let l = new SRAThietBiThem.NgonLua(s, { x: x, y: z, cao: 7.5, nen: true }); vatThu = l.bo; return; }
    let m = BABYLON.MeshBuilder.CreateBox('sraKhoiThu', { size: 3 }, s);
    m.position.set(x, 1.55, z); m.rotation.y = Math.atan2(d.x, d.z);
    m.material = babylon.getMaterial(s, '#F59E0B');
    m.physicsImpostor = new BABYLON.PhysicsImpostor(m, BABYLON.PhysicsImpostor.BoxImpostor, { mass: 20, friction: 0.5, restitution: 0.1 }, s);
    vatThu = function() { m.physicsImpostor.dispose(); m.dispose(); };
  }
  function bamCoCau(e) {
    if (e.getAttribute('data-co-kieu') != null) { apDung(datCo(coTuMa(e.getAttribute('data-co-kieu') || null, self.cauHinh.co))); return true; }
    if (e.getAttribute('data-co-dau') != null) { let co = Object.assign({}, self.cauHinh.co, { dau: e.getAttribute('data-co-dau') || null }); apDung(datCo(co)); return true; }
    if (e.getAttribute('data-co-mau') != null) { let co = Object.assign({}, self.cauHinh.co, { mau: e.getAttribute('data-co-mau') == '1' }); apDung(datCo(co)); return true; }
    if (e.getAttribute('data-thu-sung') != null) {
      let td = robot.sraTacDong[Number(e.getAttribute('data-thu-sung'))], S = L.SUNG;
      td.speed_sp = S.tocDoMotor;
      if (e.getAttribute('data-viec') == 'keo') { td.position_target = -S.keoMax; td.runToPosition(); }
      else { td.time_target = Date.now() + 200; td.runTimed(); }
      return true;
    }
    if (e.getAttribute('data-thu-quay') != null) {
      let td = robot.sraTacDong[Number(e.getAttribute('data-thu-quay'))], u = Number(e.getAttribute('data-muc'));
      if (u) td.bat(u); else td.tat();
      return true;
    }
    if (e.getAttribute('data-thu-vat') != null) { datVatThu(e.getAttribute('data-thu-vat')); return true; }
    if (e.getAttribute('data-thu-nam-cham') != null) {
      let td = robot.sraTacDong[Number(e.getAttribute('data-thu-nam-cham'))];
      if (td.power) td.tat(); else td.bat();
      $(e).text(td.power ? T('Tắt nam châm', 'Magnet off') : T('Bật nam châm', 'Magnet on')).toggleClass('chon', !!td.power).attr('aria-pressed', td.power ? 'true' : 'false');
      return true;
    }
    return false;
  }

  // Kiểu bánh xe: bánh thường (2 bánh + bi tự do) hoặc 4 bánh omni, 4 bánh mecanum (4 motor, cổng A B C D)
  const KIEU_BANH = [
    { ma: 'thuong', ten: T('Thường', 'Standard'), moTa: T('Hai bánh cao su (động cơ A trái, B phải) và bi tự do ở mũi. Rẽ bằng cách cho hai bánh quay khác nhau.', 'Two rubber wheels (motor A left, B right) and a ball caster at the nose. Turns by running the wheels at different speeds.') },
    { ma: 'to', ten: T('Bánh to', 'Large'), moTa: T('Hai bánh cao su chu vi 30 cm (bán kính 4,8 cm) và bi tự do. Mỗi vòng xe đi 30 cm. Cùng tốc độ quay thì v = ω·r lớn hơn nên xe chạy nhanh hơn, nhưng lực kéo F = M/r nhỏ hơn nên leo dốc, đẩy vật yếu hơn.', 'Two rubber wheels, circumference 30 cm (radius 4.8 cm), and a ball caster. Each turn moves the car 30 cm. At the same motor speed v = ω·r is larger, so the car is faster, but the pull F = M/r is smaller, so it climbs and pushes less.') },
    { ma: 'nho', ten: T('Bánh nhỏ', 'Small'), moTa: T('Hai bánh cao su chu vi 15 cm (bán kính 2,4 cm) và bi tự do. Mỗi vòng xe đi 15 cm: chậm hơn nhưng lực kéo F = M/r lớn hơn, dừng chính xác hơn. Khung xe vẫn ở độ cao cũ, trục bánh thấp xuống.', 'Two rubber wheels, circumference 15 cm (radius 2.4 cm), and a ball caster. Each turn moves the car 15 cm: slower, but the pull F = M/r is larger and it stops more precisely. The frame stays at the same height; the axle sits lower.') },
    { ma: 'omni', ten: 'Omni', moTa: T('Bốn bánh omni, mỗi bánh một motor: A sau trái, B sau phải, C trước trái, D trước phải. Con lăn quanh vành nằm theo chiều lăn nên bánh trượt ngang dễ dàng: xe quay tại chỗ rất nhẹ, nhưng bốn bánh cùng hướng nên không đi ngang được.', 'Four omni wheels, one motor each: A rear left, B rear right, C front left, D front right. The rollers let each wheel slide sideways, so the car turns in place easily, but with all four wheels facing the same way it cannot drive sideways.') },
    { ma: 'mecanum', ten: 'Mecanum', moTa: T('Bốn bánh mecanum (A sau trái, B sau phải, C trước trái, D trước phải), con lăn nghiêng 45°, xếp chữ X. Cả bốn quay tới: đi thẳng. A và D lùi, B và C tới: đi ngang sang phải. Chỉ B và C tới: đi chéo lên bên phải.', 'Four mecanum wheels (A rear left, B rear right, C front left, D front right), rollers at 45°, in an X pattern. All four forward: straight ahead. A and D backward, B and C forward: sideways to the right. Only B and C forward: diagonally forward right.') }
  ];
  function veBanh() {
    let $s = $('<div class="sra-lr-ir sra-lr-banh"></div>');
    $s.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Bánh xe', 'Wheels')));
    let $h = $('<div class="sra-lr-hang-servo" role="radiogroup"></div>').attr('aria-label', T('Kiểu bánh xe', 'Wheel type'));
    let hien = self.cauHinh.banh || 'thuong';
    KIEU_BANH.forEach(function(k) {
      $h.append($('<button type="button" class="sra-lr-nut-servo" role="radio"></button>').attr('data-banh', k.ma).text(k.ten)
        .toggleClass('chon', hien == k.ma).attr('aria-checked', hien == k.ma ? 'true' : 'false').attr('title', k.moTa));
    });
    $s.append($h);
    $s.append($('<p class="sra-lr-servo-mo-ta"></p>').text(KIEU_BANH.find((k) => k.ma == hien).moTa));
    return $s;
  }
  function datBanh(ma) {
    let k = KIEU_BANH.find((x) => x.ma == ma);
    if (!k) return null;
    let c = tho(self.cauHinh);
    c.banh = ma;
    return { c: L.chuanHoaCauHinh(c), tb: T('Xe dùng bánh ' + k.ten.toLowerCase().replace('bánh ', '') + '.', 'The car now uses ' + k.ten.toLowerCase() + ' wheels.') };
  }

  // Chế độ đọc của mắt dò line (chung cho mọi mắt): tương tự (A0) hoặc số (D0)
  const CHE_IR = [
    { ma: 'tuongTu', ten: T('Tương tự (A0)', 'Analog (A0)'), moTa: T('Chương trình đọc mức 0–100: càng sáng càng lớn. Đèn cam trước mỗi mắt càng đậm khi tín hiệu càng mạnh.', 'The program reads 0–100: brighter means higher. The orange light in front of each sensor gets stronger with the signal.') },
    { ma: 'so', ten: T('Số (D0)', 'Digital (D0)'), moTa: T('Chương trình chỉ đọc 0 (vạch tối) hoặc 100 (nền sáng). Đèn xanh trước mỗi mắt sáng khi ngõ ra bật, tắt khi gặp vạch.', 'The program reads only 0 (dark line) or 100 (light floor). The green light in front of each sensor is on when the output is on, off over a line.') }
  ];
  function veIR() {
    let $s = $('<div class="sra-lr-ir"></div>');
    $s.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Mắt dò line: chế độ đọc', 'Line sensor: reading mode')));
    let $h = $('<div class="sra-lr-hang-servo" role="radiogroup"></div>').attr('aria-label', T('Chế độ đọc của mắt dò line', 'Line sensor reading mode'));
    CHE_IR.forEach(function(k) {
      let chon = (self.cauHinh.ir || 'tuongTu') == k.ma;
      $h.append($('<button type="button" class="sra-lr-nut-servo" role="radio"></button>').attr('data-ir', k.ma).text(k.ten)
        .toggleClass('chon', chon).attr('aria-checked', chon ? 'true' : 'false').attr('title', k.moTa));
    });
    $s.append($h);
    $s.append($('<p class="sra-lr-servo-mo-ta"></p>').text(CHE_IR.find((k) => k.ma == (self.cauHinh.ir || 'tuongTu')).moTa));
    // Tư thế đầu đo (mắt dưới mũi và dưới gầm): nghiêng trước/sau và độ cao mặt đo so với sân
    let c = self.cauHinh, gh = L.gioiHanIR(c.nghiengIR);
    let nut = (thuoc, chu, tat) => $('<button type="button" class="sra-lr-nut-servo"></button>').attr(thuoc).text(chu).prop('disabled', !!tat);
    [['nghiengIR', T('Nghiêng', 'Tilt'), L.IR.buocNghieng, -L.IR.nghiengMax, L.IR.nghiengMax, (v) => soViet(v) + '°'],
     ['caoIR', T('Độ cao', 'Height'), 0.1, gh.caoMin, L.IR.caoMax, (v) => soViet(Math.round(v * 10)) + ' mm']].forEach(function(t) {
      let v = c[t[0]];
      $s.append($('<div class="sra-lr-hang-servo" role="group"></div>').attr('aria-label', t[1] + T(' đầu đo dò line', ' of the line sensor head'))
        .append($('<span class="sra-lr-ten-servo"></span>').text(t[1]))
        .append(nut({ 'data-ir-tu-the': t[0], 'data-buoc': -t[2], 'aria-label': T('Giảm ', 'Decrease ') + t[1].toLowerCase() }, '−', v <= t[3] + 1e-6))
        .append($('<output class="sra-lr-gia-tri-cao"></output>').text(t[5](v)))
        .append(nut({ 'data-ir-tu-the': t[0], 'data-buoc': t[2], 'aria-label': T('Tăng ', 'Increase ') + t[1].toLowerCase() }, '+', v >= t[4] - 1e-6)));
    });
    $s.append($('<p class="sra-lr-servo-mo-ta"></p>').text(moTaTuTheIR(c)));
    return $s;
  }
  function moTaTuTheIR(c) {
    let g = c.nghiengIR, cao = soViet(Math.round(c.caoIR * 10)) + ' mm';
    return T('Mặt đầu đo cách sân ' + cao + (g == 0 ? ', nhìn thẳng xuống.' : ', chúc ' + soViet(Math.abs(g)) + '° về phía ' + (g > 0 ? 'mũi' : 'đuôi') + ' xe.')
      + ' Cảm biến đọc mạnh nhất khi cách sân 2,5 mm; nghiêng đi thì ánh sáng tới sân xiên hơn nên tín hiệu yếu đi.',
      'Sensor face ' + cao + ' above the floor' + (g == 0 ? ', looking straight down.' : ', tilted ' + soViet(Math.abs(g)) + '° toward the ' + (g > 0 ? 'nose' : 'tail') + '.')
      + ' The sensor reads strongest 2.5 mm above the floor; tilting it makes the light hit the floor at a slant, so the signal gets weaker.');
  }
  function datTuTheIR(ten, buoc) {
    let c = tho(self.cauHinh);
    c[ten] = tron2(c[ten] + buoc);
    let cc = L.chuanHoaCauHinh(c);
    return { c: cc, tb: moTaTuTheIR(cc) };
  }
  function datIR(che) {
    let k = CHE_IR.find((x) => x.ma == che);
    if (!k) return null;
    let c = tho(self.cauHinh);
    c.ir = che;
    return { c: L.chuanHoaCauHinh(c), tb: T('Mắt dò line đọc ở chế độ ' + k.ten.replace(/^./, (a) => a.toLowerCase()) + '.', 'Line sensors now read in ' + k.ten + ' mode.') };
  }

  // Ô chọn màu sơn: mỗi phần một hàng, ô đầu là màu gốc
  function veSon() {
    let $s = $('<div class="sra-lr-son"></div>');
    $s.append($('<div class="sra-lr-tieu-de-nho"></div>').text(T('Sơn xe', 'Paint')));
    Object.keys(TEN_SON).forEach(function(phan) {
      let dang = self.cauHinh.son[phan] || null;
      let $h = $('<div class="sra-lr-hang-son" role="radiogroup"></div>').attr('aria-label', T('Màu ' + TEN_SON[phan].toLowerCase(), TEN_SON[phan] + ' color'));
      $h.append($('<span class="sra-lr-ten-son"></span>').text(TEN_SON[phan]));
      // màu đang dùng nằm ngoài bảng (robot mẫu có thể sơn màu riêng) thì thêm một ô cho nó
      [null].concat(L.SON, dang && L.SON.indexOf(dang) < 0 ? [dang] : []).forEach(function(mau) {
        let chon = mau == dang, tenMau = mau ? TEN_MAU[mau] || T('màu riêng ', 'custom color ') + mau : T('màu gốc', 'original color');
        $h.append($('<button type="button" class="sra-lr-o-son" role="radio"></button>').toggleClass('goc', !mau).toggleClass('chon', chon)
          .attr('data-son-phan', phan).attr('data-son-mau', mau || '').attr('aria-checked', chon ? 'true' : 'false')
          .attr('title', tenMau).attr('aria-label', tenMau)
          .css('background', mau || SON_GOC[phan]));
      });
      $s.append($h);
    });
    return $s;
  }
  // Bảng thuộc tính (học theo bảng Shape của Tinkercad): chỉ hiện thông số của thứ đang chọn.
  // Chưa chọn gì: thông số cả xe (khối lượng, cổng, sơn). Chọn một mô-đun: tên, cổng, các thông số riêng, nút Tháo.
  let klHien = null;
  function veThuocTinh(banLap, kl) {
    let $p = $('<div class="sra-lr-thuoc-tinh"></div>');
    let m = chon && layMoDun(self.cauHinh, chon);
    if (!m) {
      chon = null;
      $p.append($('<div class="sra-lr-tieu-de-tt"></div>').append($('<h3></h3>').text(T('Xe', 'Car'))))
        .append($('<p class="sra-lr-goi-y-tt"></p>').text(T('Bấm một cảm biến trên sơ đồ để xem và chỉnh thông số của nó.', 'Click a sensor on the diagram to see and change its settings.')))
        .append($('<p class="sra-lr-khoi-luong"></p>').text(kl.taiSau != null
          ? T('Xe nặng ' + Math.round(kl.tong) + ' g, ' + Math.round(kl.taiSau * 100) + ' % trọng lượng đè lên hai bánh sau.', 'The car weighs ' + Math.round(kl.tong) + ' g, ' + Math.round(kl.taiSau * 100) + ' % of it on the two rear wheels.')
          : T('Xe nặng ' + Math.round(kl.tong) + ' g, ' + Math.round(kl.taiBanh * 100) + ' % trọng lượng đè lên hai bánh chủ động.', 'The car weighs ' + Math.round(kl.tong) + ' g, ' + Math.round(kl.taiBanh * 100) + ' % of it on the two drive wheels.')))
        .append(veBanh(), veDanhSachCong(banLap), veCoCau(banLap), veSon());
      return $p;
    }
    let cb = banLap.camBien.find((x) => khoaCua(x) == chon);
    let ten = LOAI[m.loai].ten + (cb && cb.ten && m.loai != 'cham' ? ' ' + cb.ten : '');
    $p.append($('<div class="sra-lr-tieu-de-tt"></div>')
      .append($('<button type="button" class="sra-lr-ve-xe"></button>').attr('data-chon-khoa', '').text(T('← Xe', '← Car')).attr('title', T('Bỏ chọn, xem thông số cả xe', 'Deselect and show the whole car')))
      .append($('<h3></h3>').text(ten)));
    $p.append($('<p class="sra-lr-mo-ta-tt"></p>').text(m.loai == 'servo' && banLap.servo ? T('Servo SG90 trên nắp mạch chủ, động cơ ' + banLap.servo.cong.replace('out', '') + ', cắm ổ ' + banLap.servo.oMach + '.', 'SG90 servo on the main board cover, motor ' + banLap.servo.cong.replace('out', '') + ', plugged into socket ' + banLap.servo.oMach + '.') : tenMoDun(chon, banLap)));
    if (laGia(m.loai) && m.gia && m.loai != 'mang') $p.append(veDoCao(chon));
    if (m.loai == 'doLine') $p.append(veIR());
    if (m.loai == 'servo') $p.append(veServo(banLap));
    if (m.co) $p.append(veCoCau(banLap));
    $p.append($('<button type="button" class="sra-lr-nut-thao sra-lr-thao-chon"></button>').attr('data-thao', chon)
      .text(m.loai == 'servo' ? T('Tháo servo (cùng cảm biến trên tay quay)', 'Remove the servo (and the sensors on its arm)') : T('Tháo ', 'Remove the ') + LOAI[m.loai].tenDay));
    return $p;
  }
  // Chọn mô-đun khoa (null: cả xe) mà không dựng lại sơ đồ, để giữ chỗ đang focus
  function datChon(khoa) {
    if (khoa && !layMoDun(self.cauHinh, khoa)) khoa = null;
    if (khoa == chon || !$bang) { chon = khoa; return; }
    chon = khoa;
    $bang.find('.sra-lr-so-do .sra-lr-mo-dun').each(function() { this.classList.toggle('dang-chon', !!khoa && this.getAttribute('data-cho') == khoa); });
    if (banLapHien) $bang.find('.sra-lr-vung-thuoc-tinh').empty().append(veThuocTinh(banLapHien, klHien));
    $bang.find('.sra-lr-xoa-chon').prop('disabled', !chon);
  }

  // Hoàn tác, làm lại: lưu cả cấu hình (nhỏ, vài trăm byte) trước mỗi lần đổi
  function ghiLichSu() {
    lichSu.push(JSON.stringify(self.cauHinh));
    if (lichSu.length > SO_BUOC_LUU) lichSu.shift();
    lamLai = [];
  }
  function quayLai(tu, sang, tb) {
    if (!tu.length || !$bang) return false;
    sang.push(JSON.stringify(self.cauHinh));
    self.cauHinh = L.chuanHoaCauHinh(JSON.parse(tu.pop()));
    luu(self.cauHinh);
    dangCam = null; chon = null;
    veLai(tb);
    henDungLai();
    return true;
  }
  this.hoanTac = function() { quayLai(lichSu, lamLai, T('Đã hoàn tác.', 'Undone.')); return self.choDungXong(); };
  this.lamLai = function() { quayLai(lamLai, lichSu, T('Đã làm lại.', 'Redone.')); return self.choDungXong(); };

  function bamThongTin(ev) {
    let c = $(ev.target).closest('[data-chon-khoa]')[0];
    if (c && !$(ev.target).closest('[data-thao]').length) {
      let k = c.getAttribute('data-chon-khoa') || null;
      datChon(k);
      let e = k && $bang.find('.sra-lr-so-do [data-cho="' + k + '"]')[0];
      if (e && e.focus) e.focus(); else { let n = $bang.find('.sra-lr-vung-thuoc-tinh h3')[0]; if (n) n.focus && n.focus(); }
      if (k) chiTiet(k);
      return;
    }
    let e = $(ev.target).closest('[data-thao], [data-son-phan], [data-cao], [data-servo-truc], [data-servo-goc], [data-servo-tay], [data-servo-gan], [data-ir], [data-banh], [data-ir-tu-the], [data-co-kieu], [data-co-dau], [data-co-mau], [data-thu-nam-cham], [data-thu-sung], [data-thu-quay], [data-thu-vat]')[0];
    if (!e) return;
    if (bamServo(e)) return;
    if (bamCoCau(e)) return;
    if (e.getAttribute('data-ir-tu-the')) {
      let ten = e.getAttribute('data-ir-tu-the'), buoc = Number(e.getAttribute('data-buoc'));
      if (apDung(datTuTheIR(ten, buoc))) {
        let n = $bang.find('[data-ir-tu-the="' + ten + '"][data-buoc="' + buoc + '"]')[0];
        if (n && !n.disabled) n.focus();
      }
      return;
    }
    if (e.getAttribute('data-banh')) {
      let ma = e.getAttribute('data-banh');
      if (apDung(datBanh(ma))) { let n = $bang.find('[data-banh="' + ma + '"]')[0]; if (n) n.focus(); }
      return;
    }
    if (e.getAttribute('data-ir')) {
      let che = e.getAttribute('data-ir');
      if (apDung(datIR(che))) { let n = $bang.find('[data-ir="' + che + '"]')[0]; if (n) n.focus(); }
      return;
    }
    if (e.getAttribute('data-cao')) {
      let khoa = e.getAttribute('data-cao'), buoc = Number(e.getAttribute('data-buoc'));
      if (apDung(datCao(khoa, layMoDun(self.cauHinh, khoa).cao + buoc))) {
        let n = $bang.find('.sra-lr-nut-cao[data-cao="' + khoa + '"][data-buoc="' + buoc + '"]')[0];
        if (n && !n.disabled) n.focus();
      }
      return;
    }
    if (e.getAttribute('data-thao')) { dangCam = null; apDung(thao(e.getAttribute('data-thao'))); return; }
    let phan = e.getAttribute('data-son-phan'), mau = e.getAttribute('data-son-mau') || null;
    if (apDung(datSon(phan, mau))) {
      let o = $bang.find('.sra-lr-o-son[data-son-phan="' + phan + '"][data-son-mau="' + (mau || '') + '"]')[0];
      if (o) o.focus();
    }
  }

  let banLapHien = null;
  // Vẽ lại cả bảng theo cấu hình đang dùng
  function veLai(thongBao, giuChon) {
    if (!$bang) return;
    xemTruoc = null;
    if (chon && !layMoDun(self.cauHinh, chon)) chon = null;
    let sd = veSoDo(self.cauHinh, { chon: dangCam && dangCam.tu != 'khay' ? dangCam.tu : chon, dangKeo: dangCam ? dangCam.loai : null });
    banLapHien = sd.banLap; klHien = sd.kl;
    $bang.find('.sra-lr-vung-khay').empty().append(veKhay());
    $bang.find('.sra-lr-vung-so-do').empty().append(sd.svg);
    $bang.find('.sra-lr-vung-thuoc-tinh').empty().append(veThuocTinh(sd.banLap, sd.kl));
    $bang.find('.sra-lr-che-do [data-xem]').each(function() {
      let chon = (this.getAttribute('data-xem') == 'gam') == xemGam;
      this.classList.toggle('chon', chon); this.setAttribute('aria-checked', chon ? 'true' : 'false');
    });
    if (xeBai()) {
      let kieu = xeBai().kieu();
      $bang.find('[data-kieu]').each(function() {
        let chon = this.getAttribute('data-kieu') == kieu;
        this.classList.toggle('chon', chon); this.setAttribute('aria-checked', chon ? 'true' : 'false');
      });
      $bang.find('.sra-lr-mac-dinh').toggle(kieu == 'mau');
    }
    $bang.find('.sra-lr-hoan-tac').prop('disabled', !lichSu.length);
    $bang.find('.sra-lr-lam-lai').prop('disabled', !lamLai.length);
    $bang.find('.sra-lr-xoa-chon').prop('disabled', !chon);
    let so = tongMoDun(self.cauHinh);
    $bang.find('.sra-lr-so-o').text(so + '/' + L.SO_O + T(' ổ', ' sockets')).toggleClass('day', so >= L.SO_O)
      .attr('title', T('Đã cắm ' + so + ' trong ' + L.SO_O + ' ổ trên mạch chủ', so + ' of ' + L.SO_O + ' main board sockets in use'));
    if (thongBao != null) $bang.find('.sra-lr-thong-bao').text(thongBao || GOI_Y).toggleClass('goi-y', !thongBao);
    if (!giuChon) chiTiet(null);
    danhDau();
  }
  // Chỉ vẽ lại sơ đồ để xem trước kết quả (không đổi cấu hình, không dựng lại xe 3D)
  function veThu(kq, loai, tu, diem) {
    let khoa = JSON.stringify([kq && kq.c, kq && kq.loi, diem && diem.vung, kq && kq.loi != null && diem ? [diem.x, diem.z] : null]);
    if (xemTruoc == khoa) return;
    xemTruoc = khoa;
    let sd;
    if (kq && kq.c && !kq.khongDoi) {
      sd = veSoDo(kq.c, { moi: [kq.den, kq.doi].filter(Boolean), dangKeo: loai, vungTren: diem && diem.vung });
    } else {
      let loi = null;
      if (diem && kq && kq.loi && hopVung(loai, diem.vung)) loi = diem.vung == 'mui' || diem.vung == 'dauCo' ? { loai: loai, co: diem.vung == 'mui' ? 'co' : 'co:dau' } : laGia(loai) ? { loai: loai, gia: diem.vung.slice(4), u: diem.u, goc: 0 } : { loai: loai, x: diem.x, z: diem.vung == 'duoi' ? undefined : diem.z, goc: 0 };
      sd = veSoDo(self.cauHinh, { an: tu != 'khay' ? tu : null, dangKeo: loai, loi: loi, vungTren: diem && diem.vung });
    }
    $bang.find('.sra-lr-vung-so-do').empty().append(sd.svg);
    if (kq && kq.loi) $bang.find('.sra-lr-thong-bao').text(kq.loi).removeClass('goi-y');
    else if (kq && kq.c && !kq.khongDoi) $bang.find('.sra-lr-thong-bao').text(T('Thả ra: ', 'Release: ') + kq.tb.replace(/^Đã /, '').replace(/^./, (a) => a.toLowerCase())).removeClass('goi-y');
  }

  // Dòng chi tiết dưới sơ đồ: mô-đun đang rê chuột hoặc đang chọn bằng bàn phím
  function chiTiet(khoa) {
    if (!$bang) return;
    let t = khoa ? tenMoDun(khoa, banLapHien) : '';
    $bang.find('.sra-lr-chi-tiet').text(t || T('Rê chuột lên một cảm biến để xem cổng và vị trí.', 'Hover over a sensor to see its port and position.')).toggleClass('goi-y', !t);
    $bang.find('.sra-lr-day path').each(function() { this.classList.toggle('sang', !!khoa && this.getAttribute('data-day') == khoa); });
    $bang.find('.sra-lr-ds-cong li, .sra-lr-hang-cao, .sra-lr-hang-servo[data-khoa]').each(function() { this.classList.toggle('sang', !!khoa && this.getAttribute('data-khoa') == khoa); });
  }

  // Tô sáng vùng nhận được linh kiện đang cầm (bấm chọn)
  function danhDau() {
    if (!$bang) return;
    let dang = keo && keo.dangKeo ? keo : dangCam;
    $bang.toggleClass('dang-cam', !!dang);
    $bang.find('.sra-lr-khay').toggleClass('nhan-duoc', !!dang && dang.tu != 'khay');
    $bang.find('.sra-lr-the').each(function() {
      this.classList.toggle('dang-chon', !!dang && dang.tu == 'khay' && this.getAttribute('data-loai') == dang.loai);
    });
  }

  // ---------- Áp kết quả ----------
  function apDung(kq, giuFocus) {
    dangCam = null;
    if (!kq || !kq.c || kq.khongDoi) { veLai(kq && kq.loi != null ? kq.loi : ''); return false; }
    if (JSON.stringify(kq.c) != JSON.stringify(self.cauHinh)) ghiLichSu();
    let cu = chon && layMoDun(self.cauHinh, chon);
    self.cauHinh = kq.c;
    if (kq.den) chon = kq.den;
    else if (kq.boChon) chon = null;
    else if (chon) { let moi = layMoDun(self.cauHinh, chon); if (!moi || !cu || (moi.loai != cu.loai && !moi.co)) chon = null; }
    luu(self.cauHinh);
    veLai(kq.tb, !!giuFocus);
    if (giuFocus && kq.den) {
      let e = $bang.find('.sra-lr-so-do [data-cho="' + kq.den + '"]')[0];
      if (giuFocus == 'xoay') e = $bang.find('.sra-lr-num[data-xoay="' + kq.den + '"]')[0];
      if (e && e.focus) { e.focus(); chiTiet(kq.den); }
    }
    henDungLai();
    return true;
  }

  // ---------- Toạ độ con trỏ ----------
  // Đổi toạ độ màn hình sang toạ độ sơ đồ, rồi sang vùng gắn và toạ độ thật trên xe
  function diemTai(cx, cy, loai) {
    let s = $bang && $bang.find('.sra-lr-so-do')[0];
    if (!s || !s.getScreenCTM) return null;
    let m = s.getScreenCTM();
    if (!m) return null;
    let p = s.createSVGPoint(); p.x = cx; p.y = cy;
    p = p.matrixTransform(m.inverse());
    let bx = p.x, bz = -p.y;
    let trong = (ten, bien) => { let v = VUNG[ten]; return bx >= v.x0 - bien && bx <= v.x1 + bien && bz >= v.z0 - bien && bz <= v.z1 + bien; };
    // ưu tiên vùng của loại đang kéo khi các vùng mở rộng chạm nhau
    let thu = xemGam ? ['gam'] : ['duoi', 'gia:truoc', 'gia:trai', 'gia:phai', 'gia:sau', 'mui', 'dauCo', 'tam', 'nap'];
    if (loai) thu.sort((a, b) => hopVung(loai, b) - hopVung(loai, a));
    for (let ten of thu) {
      if (!trong(ten, loai && hopVung(loai, ten) ? BIEN_HUT[ten] : 0)) continue;
      if (ten == 'duoi') return { vung: ten, x: bx / KX };
      if (ten.indexOf('gia:') == 0) return { vung: ten, u: L.GIA[ten.slice(4)].truc == 'x' ? bx : bz };
      return { vung: ten, x: bx, z: bz };
    }
    return null;
  }
  // ---------- Thả cơ cấu nâng, đầu công tác thẳng lên xe 3D ----------
  // Khung chữ nhật (toạ độ màn hình) bao quanh xe 3D; null nếu không thấy xe
  function khungXe() {
    try {
      let cv = babylon.engine.getRenderingCanvas(), o = cv.getBoundingClientRect(), sc = babylon.scene;
      let vp = new BABYLON.Viewport(0, 0, 1, 1).toGlobal(o.width, o.height), mt = sc.getTransformMatrix();
      let k = { x0: Infinity, y0: Infinity, x1: -Infinity, y1: -Infinity };
      robot.sraLuoi.forEach(function(m) {
        m.computeWorldMatrix(true);
        m.getBoundingInfo().boundingBox.vectorsWorld.forEach(function(v) {
          let p = BABYLON.Vector3.Project(v, BABYLON.Matrix.IdentityReadOnly, mt, vp);
          if (p.z < 0 || p.z > 1) return;
          k.x0 = Math.min(k.x0, o.left + p.x); k.x1 = Math.max(k.x1, o.left + p.x);
          k.y0 = Math.min(k.y0, o.top + p.y); k.y1 = Math.max(k.y1, o.top + p.y);
        });
      });
      return k.x1 > k.x0 ? k : null;
    } catch (e) { return null; }      // sân đang dựng lại
  }
  // Con trỏ đang ở trên xe 3D thì trả về chỗ nhận loai (mỗi thứ chỉ có một chỗ nên thả đâu trên xe cũng được)
  function diemXe(ev, loai) {
    if (xemGam || !(LOAI[loai].coCau || dauCua(loai))) return null;
    if (typeof babylon == 'undefined' || document.elementFromPoint(ev.clientX, ev.clientY) != babylon.engine.getRenderingCanvas()) return null;
    let k = khungXe(), le = 16;
    if (!k || ev.clientX < k.x0 - le || ev.clientX > k.x1 + le || ev.clientY < k.y0 - le || ev.clientY > k.y1 + le) return null;
    return { vung: LOAI[loai].coCau ? 'mui' : 'dauCo' };
  }
  // Hộp xanh trong suốt đánh dấu chỗ nhận trên xe 3D trong lúc kéo; muc: 0 bỏ, 1 đang kéo, 2 con trỏ ở trên xe
  let hopNhan = null;
  function danhDau3D(loai, muc) {
    if (hopNhan && (!muc || hopNhan.isDisposed())) { hopNhan.dispose(false, true); hopNhan = null; }
    if (!muc) return;
    try {
      let co = self.cauHinh.co, mui = !!LOAI[loai].coCau, C = L.CO, vat = null, p;
      if (mui) p = [0, 5, 14.2];
      else if (co && co.loai == 'tay') {
        vat = robot.sraVatNut['tay' + co.doan];
        p = V.cong(C.tay.P, [0, 0, C.tay.dai[0] + (co.doan == 2 ? C.tay.dai[1] : 0) + 1]);
      } else if (co && co.loai == 'truot') { vat = robot.sraVatNut.truot; p = [0, C.truot.y0 - 0.7, C.truot.zRay + 2.8]; }
      else p = [0, C.coDinh.M[1], C.coDinh.M[2] + 1.5];
      let nut = vat ? vat.nut : robot.body, tam = vat ? vat.tam : robot.sraKhoiLuong.than.tam;
      if (!hopNhan) {
        hopNhan = BABYLON.MeshBuilder.CreateBox('sraChoNhan', { width: mui ? 9.4 : 5, height: mui ? 5.6 : 4, depth: mui ? 5 : 4.4 }, babylon.scene);
        let vl = new BABYLON.StandardMaterial('sraChoNhan', babylon.scene);
        vl.emissiveColor = BABYLON.Color3.FromHexString('#22c55e'); vl.disableLighting = true;
        hopNhan.material = vl; hopNhan.isPickable = false;
        hopNhan.enableEdgesRendering(); hopNhan.edgesWidth = 10; hopNhan.edgesColor = new BABYLON.Color4(0.08, 0.5, 0.24, 1);
      }
      hopNhan.material.alpha = muc == 2 ? 0.55 : 0.25;
      nut.computeWorldMatrix(true);
      hopNhan.position = BABYLON.Vector3.TransformCoordinates(new BABYLON.Vector3(p[0] - tam[0], p[1] - tam[1], p[2] - tam[2]), nut.getWorldMatrix());
      hopNhan.rotationQuaternion = nut.absoluteRotationQuaternion.clone();
    } catch (e) { /* sân đang dựng lại */ }
  }
  // Bước bám lưới chọn ở ô "Bám lưới" dưới sơ đồ (như ô Snap Grid góc dưới phải của Tinkercad); giữ Alt: 0,1 cm
  let buocChon = 0.5;
  const BUOC_LUOI = [0.1, 0.5, 1];
  const buocLuoi = (ev) => ev && ev.altKey ? 0.1 : buocChon;

  // ---------- Kéo thả và bấm chọn ----------
  function nguonTu(e) {
    while (e && e != document.body) {
      if (e.getAttribute && e.getAttribute('data-thao')) return { thao: e.getAttribute('data-thao') };
      if (e.getAttribute && e.getAttribute('data-son-phan')) return { son: true };
      if (e.getAttribute && e.getAttribute('data-xoay')) return { xoay: e.getAttribute('data-xoay') };
      if (e.getAttribute && e.getAttribute('data-loai') && e.getAttribute('data-cho') != 'loi') {
        if (e.disabled) return null;
        return { loai: e.getAttribute('data-loai'), tu: e.getAttribute('data-tu') || e.getAttribute('data-cho'), phanTu: e };
      }
      e = e.parentNode;
    }
    return null;
  }

  let chonLucBam = null;      // mô-đun đang chọn ngay trước cú bấm (focus từ cú bấm chuột cũng chọn mô-đun)
  function batDauKeo(ev) {
    chonLucBam = chon;
    if (ev.button != null && ev.button > 0) return;
    let n = nguonTu(ev.target);
    if (!n) return;
    if (n.thao || n.son) return;
    if (n.xoay) { batDauXoay(ev, n.xoay); return; }
    keo = { loai: n.loai, tu: n.tu, x0: ev.clientX, y0: ev.clientY, dangKeo: false, id: ev.pointerId, bong: null, kq: null };
    document.addEventListener('pointermove', diChuyen);
    document.addEventListener('pointerup', tha);
    document.addEventListener('pointercancel', huyKeo);
  }
  function diChuyen(ev) {
    if (!keo || ev.pointerId != keo.id) return;
    if (!keo.dangKeo) {
      if (Math.hypot(ev.clientX - keo.x0, ev.clientY - keo.y0) < 6) return;
      keo.dangKeo = true;
      dangCam = null;
      chiTiet(null);
      let b = document.createElement('div');
      b.className = 'sra-lr-bong';
      let kich = { sieuAm: [5.2, 2.4], laze: [3.4, 2.4], camera: [4.0, 2.5], mauXa: [3.0, 3.2], lua: [3.0, 2.2], mang: [3.0, 4.4], doLine: [1.8, 2.4], cham: [1.8, 2.4], gyro: [2.6, 3.0], gps: [3.0, 3.3], lidar: [4.3, 4.3], servo: [2.6, 3.6] }[keo.loai] || (laCo(keo.loai) ? KICH_CO : [3.0, 3.0]);
      let s = svg('svg', { viewBox: [-kich[0] / 2, -kich[1] / 2, kich[0], kich[1]].join(' '), width: kich[0] * 24, height: kich[1] * 24 });
      veLinhKien(keo.loai, s);
      b.appendChild(s);
      document.body.appendChild(b);
      keo.bong = b;
      danhDau();
    }
    keo.bong.style.transform = 'translate(' + ev.clientX + 'px,' + ev.clientY + 'px) translate(-50%,-50%)';
    let trenXe = diemXe(ev, keo.loai), diem = trenXe || diemTai(ev.clientX, ev.clientY, keo.loai);
    keo.kq = diem ? timCho(keo.loai, keo.tu, diem, buocLuoi(ev)) : null;
    // trong vùng gắn: bóng theo con trỏ mờ đi, sơ đồ vẽ luôn kết quả (như Tinkercad di chuyển chính vật thể)
    keo.bong.classList.toggle('trong-vung', !!(keo.kq && keo.kq.c));
    veThu(keo.kq, keo.loai, keo.tu, diem);
    // chỗ nhận trên xe 3D sáng lên khi thẻ đang kéo lắp được
    let laThe = keo.tu == 'khay' && (LOAI[keo.loai].coCau || dauCua(keo.loai)) && !xemGam;
    danhDau3D(keo.loai, laThe && (keo.kq || ghepCo(keo.loai, 'khay')).c ? (trenXe ? 2 : 1) : 0);
    if (!diem) $bang.find('.sra-lr-thong-bao').text(keo.tu != 'khay' && !trongBang(ev) ? T('Thả ra: tháo ' + LOAI[keo.loai].tenDay + ' khỏi xe.', 'Release: remove the ' + LOAI[keo.loai].tenDay + ' from the car.') : GOI_Y).toggleClass('goi-y', !(keo.tu != 'khay' && !trongBang(ev)));
    ev.preventDefault();
  }
  const trongBang = (ev) => $bang && $bang[0].contains(document.elementFromPoint(ev.clientX, ev.clientY));
  function gocKeo() {
    document.removeEventListener('pointermove', diChuyen);
    document.removeEventListener('pointerup', tha);
    document.removeEventListener('pointercancel', huyKeo);
    if (keo && keo.bong) keo.bong.remove();
    danhDau3D(null, 0);
    let k = keo; keo = null;
    return k;
  }
  function huyKeo() { gocKeo(); veLai(''); }
  function tha(ev) {
    if (!keo || ev.pointerId != keo.id) return;
    let k = gocKeo();
    if (!k.dangKeo) return;         // chỉ là bấm: sự kiện click xử lí
    self._vuaKeo = Date.now();
    let diem = diemXe(ev, k.loai) || diemTai(ev.clientX, ev.clientY, k.loai);
    if (!diem) {
      // thả ra ngoài bảng lắp ráp: tháo linh kiện đang gắn; thả vào chỗ khác trong bảng: để nguyên
      if (!trongBang(ev) && k.tu != 'khay') apDung(thao(k.tu));
      else veLai('');
      return;
    }
    apDung(timCho(k.loai, k.tu, diem, buocLuoi(ev)));
  }

  // Kéo núm xoay của cảm biến siêu âm
  function batDauXoay(ev, khoa) {
    let m = layMoDun(self.cauHinh, khoa);
    if (!m) return;
    xoay = { id: ev.pointerId, kq: null, khoa: khoa };
    document.addEventListener('pointermove', diXoay);
    document.addEventListener('pointerup', thaXoay);
    document.addEventListener('pointercancel', thaXoay);
    ev.preventDefault();
  }
  function gocTai(ev) {
    let s = $bang.find('.sra-lr-so-do')[0], mt = s.getScreenCTM();
    let p = s.createSVGPoint(); p.x = ev.clientX; p.y = ev.clientY;
    p = p.matrixTransform(mt.inverse());
    let m = layMoDun(self.cauHinh, xoay.khoa), h = hinhMoDun(m);
    // góc của con trỏ quanh khớp xoay (0 = hướng lên, dương theo chiều kim đồng hồ), đổi sang góc xoay của cảm biến
    let a = Math.atan2(p.x - h.x, -p.y - h.z) * 180 / Math.PI;
    let g = ((h.goc0 - a) % 360 + 540) % 360 - 180;
    let buoc = ev.shiftKey ? 45 : (ev.altKey ? 5 : 15);
    return kep(lam(g, buoc), -L.GOC_SA, L.GOC_SA);
  }
  function diXoay(ev) {
    if (!xoay || ev.pointerId != xoay.id) return;
    xoay.kq = datGoc(xoay.khoa, gocTai(ev));
    if (xoay.kq) {
      let sd = veSoDo(xoay.kq.c, { moi: [xoay.khoa] });
      $bang.find('.sra-lr-vung-so-do').empty().append(sd.svg);
      let m = layMoDun(xoay.kq.c, xoay.khoa);
      $bang.find('.sra-lr-thong-bao').text(T('Thả ra: siêu âm ', 'Release: ultrasonic ') + L.GIA[m.gia].ten + ' ' + moTaGoc(m.goc) + T('. Giữ Shift để bám 45°.', '. Hold Shift to snap to 45°.')).removeClass('goi-y');
    }
    ev.preventDefault();
  }
  function thaXoay(ev) {
    if (!xoay || ev.pointerId != xoay.id) return;
    document.removeEventListener('pointermove', diXoay);
    document.removeEventListener('pointerup', thaXoay);
    document.removeEventListener('pointercancel', thaXoay);
    let kq = xoay.kq; xoay = null;
    self._vuaKeo = Date.now();
    if (kq && JSON.stringify(kq.c) != JSON.stringify(self.cauHinh)) apDung(kq, 'xoay'); else veLai('');
  }

  // Cầm bằng cú bấm: rê chuột trên sơ đồ thì xem trước, bấm vào vùng gắn thì đặt
  function rePhuot(ev) {
    if (keo || xoay) return;
    if (dangCam) {
      let diem = diemTai(ev.clientX, ev.clientY, dangCam.loai);
      veThu(diem ? timCho(dangCam.loai, dangCam.tu, diem, buocLuoi(ev)) : null, dangCam.loai, dangCam.tu, diem);
      return;
    }
    let e = ev.target, khoa = null;
    while (e && e != $bang[0]) { if (e.getAttribute && e.getAttribute('data-cho') && e.getAttribute('data-loai') && !e.getAttribute('data-tu')) { khoa = e.getAttribute('data-cho'); break; } e = e.parentNode; }
    if (khoa != self._dangRe) { self._dangRe = khoa; chiTiet(khoa); }
  }

  function bam(ev) {
    if (self._vuaKeo && Date.now() - self._vuaKeo < 350) return;
    let n = nguonTu(ev.target);
    if (n && n.xoay) return;
    if (n && n.thao) { dangCam = null; apDung(thao(n.thao)); return; }
    if (n && n.son) return;
    let trongKhay = $(ev.target).closest('.sra-lr-khay').length > 0;
    if (dangCam) {
      if (n && n.loai == dangCam.loai && n.tu == dangCam.tu) { dangCam = null; veLai(''); return; }     // bấm lại: đặt xuống
      if (trongKhay) {
        if (dangCam.tu != 'khay') { apDung(thao(dangCam.tu)); return; }
        if (n) { dangCam = { loai: n.loai, tu: 'khay' }; veLai(loiCam(n)); return; }
        return;
      }
      let diem = diemTai(ev.clientX, ev.clientY, dangCam.loai);
      if (diem) {
        if (!hopVung(dangCam.loai, diem.vung) && n) { dangCam = { loai: n.loai, tu: n.tu }; veLai(loiCam(n)); return; }
        apDung(timCho(dangCam.loai, dangCam.tu, diem, buocLuoi(ev)));
        return;
      }
    }
    // mô-đun đã gắn: bấm lần đầu là chọn (bảng thuộc tính hiện thông số), bấm lại lần nữa mới cầm lên để dời
    if (n && n.tu != 'khay' && n.tu != chonLucBam) { chonLucBam = n.tu; datChon(n.tu); chiTiet(n.tu); $bang.find('.sra-lr-thong-bao').text(T('Đã chọn ', 'Selected the ') + LOAI[n.loai].tenDay + (laCo(n.loai) || n.tu == 'co:dau' ? T('. Kéo ra ngoài để tháo, hoặc kéo thẻ khác vào để thay.', '. Drag it off to remove it, or drop another card on it to swap.') : T('. Kéo để dời, bấm lần nữa để cầm lên.', '. Drag to move it, click again to pick it up.'))).removeClass('goi-y'); return; }
    if (n) { dangCam = { loai: n.loai, tu: n.tu }; veLai(loiCam(n)); return; }
    if (!$(ev.target).closest('.sra-lr-vung-so-do').length) return;
    let diem = diemTai(ev.clientX, ev.clientY);
    chon = null;       // bấm chỗ trống trên sơ đồ: bỏ chọn, bảng thuộc tính về thông số cả xe (như Tinkercad)
    veLai(diem ? T('Vùng này là ' + TEN_VUNG[diem.vung] + '. Kéo một ', 'This area is the ' + TEN_VUNG[diem.vung] + '. Drag a ') + (diem.vung == 'mui' ? T('cơ cấu nâng', 'lift') : diem.vung == 'dauCo' ? T('đầu công tác', 'tool') : T('cảm biến', 'sensor')) + T(' từ khay vào đây.', ' from the tray here.') : '');
  }
  const loiCam = (n) => T('Đang cầm ', 'Holding the ') + LOAI[n.loai].tenDay + T('. Bấm vào ', '. Click the ') + (xemGam && n.loai == 'doLine' ? TEN_VUNG.gam : TEN_VUNG[LOAI[n.loai].vung]) + T(' (được tô sáng) để đặt', ' (highlighted) to place it') + (n.tu != 'khay' ? T(', hoặc bấm vào khay để tháo.', ', or click the tray to remove it.') : '.') +
    (n.loai == 'doLine' && !xemGam ? T(' Muốn gắn dưới gầm thì bấm "Nhìn gầm xe".', ' To mount it under the car, press "Underside view".') : '');

  function phim(ev) {
    let e = ev.target, khoa = e.getAttribute && e.getAttribute('data-cho'), loai = e.getAttribute && e.getAttribute('data-loai');
    // Ctrl+Z hoàn tác, Ctrl+Y hoặc Ctrl+Shift+Z làm lại (Cmd trên máy Mac); chặn lại để Blockly không hoàn tác chương trình
    if ((ev.ctrlKey || ev.metaKey) && !ev.altKey && /^[zZyY]$/.test(ev.key)) {
      ev.preventDefault(); ev.stopPropagation();
      if (keo || xoay) return;
      if (/^[yY]$/.test(ev.key) || ev.shiftKey) quayLai(lamLai, lichSu, T('Đã làm lại.', 'Redone.'));
      else quayLai(lichSu, lamLai, T('Đã hoàn tác.', 'Undone.'));
      let n = $bang && $bang.find('.sra-lr-cong-cu button:not(:disabled)')[0];
      if (n && !$.contains($bang[0], document.activeElement)) n.focus();
      return;
    }
    if (ev.key == 'Escape') { if (dangCam) { dangCam = null; veLai(''); ev.stopPropagation(); } return; }
    // thẻ trong khay: Enter, Space tự gắn vào chỗ trống
    if ((ev.key == 'Enter' || ev.key == ' ') && e.getAttribute && e.getAttribute('data-tu') == 'khay') {
      ev.preventDefault();
      let kq = tuGan(loai);
      if (apDung(kq)) { let t = $bang.find('.sra-lr-so-do [data-cho="' + kq.den + '"]')[0]; if (t) { t.focus(); chiTiet(kq.den); } }
      return;
    }
    let num = e.getAttribute && e.getAttribute('data-xoay');
    if (num || (khoa && khoa.indexOf('sa:') == 0 && /^[qQeE]$/.test(ev.key))) {
      let kx = num || khoa, g = layMoDun(self.cauHinh, kx).goc, buoc = ev.shiftKey ? 45 : (ev.altKey ? 5 : 15), moi = null;
      if (ev.key == 'ArrowLeft' || ev.key == 'ArrowUp' || ev.key == 'q' || ev.key == 'Q') moi = g + buoc;
      if (ev.key == 'ArrowRight' || ev.key == 'ArrowDown' || ev.key == 'e' || ev.key == 'E') moi = g - buoc;
      if (moi != null) { ev.preventDefault(); let kq = datGoc(kx, kep(lam(moi, buoc), -L.GOC_SA, L.GOC_SA)); if (kq) apDung(kq, num ? 'xoay' : true); }
      return;
    }
    if (!khoa || !loai || e.getAttribute('data-tu')) return;
    if (ev.key == 'Delete' || ev.key == 'Backspace') { ev.preventDefault(); apDung(thao(khoa)); return; }
    if ((ev.key == 'PageUp' || ev.key == 'PageDown') && laGia(loai) && /^sa:/.test(khoa)) {
      ev.preventDefault();
      let m = layMoDun(self.cauHinh, khoa), kq = datCao(khoa, m.cao + (ev.key == 'PageUp' ? 1 : -1) * buocLuoi(ev));
      if (kq) apDung(kq, true);
      return;
    }
    let b = buocLuoi(ev), d = { ArrowLeft: [-b, 0], ArrowRight: [b, 0], ArrowUp: [0, b], ArrowDown: [0, -b] }[ev.key];
    if (d) {
      ev.preventDefault();
      if (khoa.indexOf('duoi:') == 0 && d[0] == 0) return;
      let kq = nhich(khoa, d[0], d[1]);
      if (kq && kq.c) apDung(kq, true);
      else if (kq && kq.loi) $bang.find('.sra-lr-thong-bao').text(kq.loi).removeClass('goi-y');
      return;
    }
    if (ev.key == 'Enter' || ev.key == ' ') { ev.preventDefault(); dangCam = { loai: loai, tu: khoa }; veLai(loiCam({ loai: loai, tu: khoa })); }
  }

  // Trong bài: đổi giữa lắp thêm vào robot mẫu và lắp từ xe trống. Mỗi bên giữ nguyên xe của nó, nên hoàn tác bắt đầu lại từ đây.
  function doiKieu(k) {
    if (k == xeBai().kieu()) return;
    self.cauHinh = xeBai().doiKieu(k, self.cauHinh);
    lichSu = []; lamLai = []; chon = null; dangCam = null;
    luu(self.cauHinh);
    veLai(k == 'mau' ? T('Đây là robot mẫu của bài. Kéo thêm cảm biến từ khay vào xe.', 'This is the lesson sample robot. Drag more sensors from the tray onto it.')
      : tongMoDun(self.cauHinh) ? T('Đây là xe bạn đang tự lắp. Muốn bắt đầu lại thì bấm "Tháo hết cảm biến".', 'This is the car you were building. To start over, press "Remove all sensors".')
      : T('Xe trống: khung, hai bánh và mạch chủ. Kéo cảm biến từ khay vào xe.', 'Bare car: frame, two wheels and main board. Drag sensors from the tray onto it.'));
    henDungLai();
  }

  // ---------- Dựng lại xe 3D ----------
  let dangHen = false;
  function henDungLai() {
    dangHen = true;
    clearTimeout(henDung);
    henDung = setTimeout(function() { dangHen = false; dungLai(); }, 120);
  }
  function dungLai() {
    if (dangDung) { canDungLai = true; return; }
    if (typeof robot == 'undefined' || typeof simPanel == 'undefined') return;
    dangDung = true;
    ghiVaoRobot(robot.options, self.cauHinh);
    // đổi bánh thì tâm quay dời: tính lại chỗ đặt xe để xe vẫn đứng đúng ô xuất phát của bài
    if (trongBai() && SRA.dungOptionsSan) simPanel.worldOptionsSetting = SRA.dungOptionsSan(SRA.san, SRA.baiHienTai());
    let mau = typeof robotTemplates != 'undefined' && robotTemplates.find((t) => t.name == robot.options.name);
    if (mau) ghiVaoRobot(mau, self.cauHinh);
    let xong = function() {
      dangDung = false;
      datCamera();
      // thanh thử của cơ cấu đọc động cơ trên xe 3D vừa dựng
      if ($bang && self.cauHinh.co) $bang.find('.sra-lr-co-cau').replaceWith(veCoCau(banLapHien));
      if (canDungLai) { canDungLai = false; dungLai(); }
    };
    Promise.resolve(simPanel.resetSim()).then(xong, xong);
  }
  // Lời hứa hoàn tất khi xe 3D đã dựng xong theo cấu hình mới nhất
  this.choDungXong = function() {
    return new Promise(function(xong) {
      (function cho() { if (!dangDung && !canDungLai && !dangHen) xong(); else setTimeout(cho, 50); })();
    });
  };

  // Đưa camera lại gần xe để thấy rõ chỗ vừa lắp; bảng che bên trái nên dời xe sang phải khung hình
  function datCamera() {
    if (!self.dangMo || typeof babylon == 'undefined' || !babylon.cameraArc) return;
    let cam = babylon.cameraArc;
    try {
      let rong = $('#simPanel').width() || 0, bang = $bang ? $bang.outerWidth() : 0;
      let hep = $bang && $bang.hasClass('hep');
      // nửa bề rộng khung nhìn tại khoảng cách của xe, tính theo đơn vị sân
      let nuaRong = cam.radius * Math.tan(cam.fov / 2) * (cam.fovMode == BABYLON.Camera.FOVMODE_HORIZONTAL_FIXED ? 1 : babylon.engine.getAspectRatio(cam));
      let nuaCao = cam.radius * Math.tan(cam.fov / 2);
      cam.targetScreenOffset = hep ? new BABYLON.Vector2(0, nuaCao * 0.6) : new BABYLON.Vector2(nuaRong * (bang + 16) / rong, 0);
    } catch (e) {}
  }
  function cameraGan() {
    if (typeof babylon == 'undefined' || !babylon.cameraArc) return;
    let cam = babylon.cameraArc;
    camTruoc = { cheDo: babylon.cameraMode, radius: cam.radius, alpha: cam.alpha, beta: cam.beta };
    try {
      babylon.setCameraMode('follow');
      cam = babylon.cameraArc;
      cam.radius = 50; cam.beta = 1.0;
      // nhìn chéo từ phía trước bên trái của xe
      let huong = robot.body.absoluteRotationQuaternion.toEulerAngles().y;
      cam.alpha = -Math.PI / 2 - huong + Math.PI + 0.75;
    } catch (e) {}
    datCamera();
  }
  // Máy quay 3D theo hướng nhìn của sơ đồ: nhìn gầm thì hạ xuống dưới mặt sân (mặt sân tự trong suốt nhẹ)
  function gocNhin() {
    if (!self.dangMo || typeof babylon == 'undefined' || !babylon.cameraArc) return;
    try {
      let cam = babylon.cameraArc;
      if (typeof SRAMayQuay != 'undefined' && SRAMayQuay.goc) SRAMayQuay.chon(null);
      if (babylon.cameraMode != 'follow') { babylon.setCameraMode('follow'); cam = babylon.cameraArc; }
      let huong = robot.body.absoluteRotationQuaternion.toEulerAngles().y;
      cam.radius = xemGam ? 34 : 50;
      cam.beta = xemGam ? 2.35 : 1.0;
      cam.alpha = -Math.PI / 2 - huong + Math.PI + (xemGam ? 0.5 : 0.75);
    } catch (e) {}
    datCamera();
  }
  function cameraVe() {
    if (typeof babylon == 'undefined' || !babylon.cameraArc) return;
    try {
      babylon.cameraArc.targetScreenOffset = new BABYLON.Vector2(0, 0);
      if (camTruoc) {
        babylon.setCameraMode(camTruoc.cheDo);
        babylon.cameraArc.radius = camTruoc.radius; babylon.cameraArc.alpha = camTruoc.alpha; babylon.cameraArc.beta = camTruoc.beta;
      }
    } catch (e) {}
    camTruoc = null;
  }

  // Cạnh phải của bảng kéo được; cỡ chọn được nhớ trong localStorage, bấm đúp để về tự động
  const LR_RONG_MIN = 750;   // ba cột (300 + 190 + 212 px) cộng khoảng cách và lề
  let rongTuChon = null;
  try { rongTuChon = parseInt(localStorage.getItem('sra.lrRong'), 10) || null; } catch (e) {}
  function luuRongBang() { try { if (rongTuChon) localStorage.setItem('sra.lrRong', rongTuChon); else localStorage.removeItem('sra.lrRong'); } catch (e) {} }
  function ganThanhKeoRong() {
    let $c = $bang.find('.sra-lr-chia'), dang = false, x0 = 0, r0 = 0;
    $c.on('pointerdown', function(e) {
      e.stopPropagation();
      if (e.button > 0) return;
      e.preventDefault();
      dang = true; x0 = e.clientX; r0 = $bang.outerWidth();
      this.setPointerCapture(e.pointerId);
    }).on('pointermove', function(e) {
      if (!dang) return;
      rongTuChon = Math.round(r0 + e.clientX - x0);
      datBoCuc();
    }).on('pointerup pointercancel', function(e) {
      if (!dang) return;
      dang = false; luuRongBang();
      try { this.releasePointerCapture(e.pointerId); } catch (x) {}
    }).on('click', function(e) { e.stopPropagation(); })
      .on('dblclick', function() { rongTuChon = null; luuRongBang(); datBoCuc(); })
      .on('keydown', function(e) {
        let b = $bang.outerWidth(), buoc = e.shiftKey ? 100 : 20;
        if (e.key == 'ArrowLeft') rongTuChon = b - buoc; else if (e.key == 'ArrowRight') rongTuChon = b + buoc;
        else if (e.key == 'Enter') rongTuChon = null; else return;
        e.preventDefault(); luuRongBang(); datBoCuc();
      });
  }

  // Trong bài, lúc lắp xe thì sân mô phỏng phủ tạm lên vùng lập trình để đủ chỗ cho bảng ba cột và xe 3D
  function datRongTrongBai(bat) {
    if (!trongBai()) return;
    document.body.classList.toggle('sra-dang-lap-rap', bat);
    window.dispatchEvent(new Event('resize'));
  }

  // Khung mô phỏng hẹp thì bảng chuyển sang nằm ngang ở nửa dưới
  function datBoCuc() {
    if (!$bang) return;
    let rong = $('#simPanel').width() || 0;
    let hep = rong > 0 && rong < 960;
    $bang.toggleClass('hep', hep);
    // bảng rộng ra theo khung mô phỏng (tối thiểu 750 px, tối đa 960 px), chừa phần còn lại để thấy xe 3D
    let bangRong = Math.max(LR_RONG_MIN, Math.min(960, Math.round(rong * 0.58)));
    // người dùng kéo cạnh phải của bảng để đổi chỗ giữa bảng và xe 3D: dùng cỡ họ chọn
    if (rongTuChon) bangRong = Math.max(LR_RONG_MIN, Math.min(Math.max(LR_RONG_MIN, rong - 140), rongTuChon));
    $('#simPanel')[0].style.setProperty('--lr-rong', bangRong + 'px');
    $('#simPanel').toggleClass('sra-lr-dang-mo', !hep);     // dời các nút chạy, đặt lại… ra khỏi vùng bảng che
    datCamera();
  }
  if (typeof window != 'undefined') window.addEventListener('resize', datBoCuc);

  // Khay linh kiện: mỗi thẻ một cảm biến, cuộn chuột một nấc thì sang cảm biến kế tiếp (bám từng thẻ)
  function cuonKhay() {
    let cuon = $bang.find('.sra-lr-cuon-khay')[0], goiY = $bang.find('.sra-lr-goi-y-khay')[0];
    if (!cuon) return;
    let chiSo = () => {
      let the = Array.from(cuon.querySelectorAll('.sra-lr-the')), ra = cuon.getBoundingClientRect().top;
      let i = the.findIndex((t) => t.getBoundingClientRect().bottom > ra + 8);
      return { the: the, i: i < 0 ? 0 : i };
    };
    let capNhat = () => {
      let c = chiSo();
      goiY.textContent = T('Cuộn chuột để xem từng thẻ', 'Scroll to browse the cards one by one') + ' · ' + (c.i + 1) + '/' + c.the.length;
      let vt = (l) => THU_TU.indexOf(l), nhom = NHOM_KHAY.filter((n) => vt(n.dau) <= c.i).pop();
      $bang.find('.sra-lr-nhom-khay [data-nhom]').each(function() { let chon = !!nhom && this.getAttribute('data-nhom') == nhom.dau; this.classList.toggle('chon', chon); this.setAttribute('aria-pressed', chon ? 'true' : 'false'); });
    };
    // cuộn tới một thẻ (null: về đầu khay)
    let cuonToi = (the) => cuon.scrollTo({ top: the ? cuon.scrollTop + the.getBoundingClientRect().top - cuon.getBoundingClientRect().top - 5 : 0, behavior: 'smooth' });
    let hen = 0;
    cuon.addEventListener('wheel', function(e) {
      if (e.ctrlKey) return;
      let c = chiSo(), sang = Math.max(0, Math.min(c.the.length - 1, c.i + (e.deltaY > 0 ? 1 : -1)));
      if (!c.the.length) return;
      // chạm đầu hoặc cuối danh sách thì để trang cuộn bình thường
      if (sang == c.i && ((e.deltaY < 0 && c.i == 0) || (e.deltaY > 0 && c.i == c.the.length - 1 && cuon.scrollTop + cuon.clientHeight >= cuon.scrollHeight - 2))) return;
      e.preventDefault();
      let bay = Date.now();
      if (bay - hen < 170) return;                  // bàn rê hai ngón bắn nhiều sự kiện: mỗi lần cuộn chỉ qua một thẻ
      hen = bay;
      cuonToi(sang ? c.the[sang] : null);
    }, { passive: false });
    // nút nhóm: nhảy tới thẻ đầu tiên của nhóm
    $bang.find('.sra-lr-nhom-khay').on('click', '[data-nhom]', function() {
      let loai = this.getAttribute('data-nhom');
      cuonToi(loai == THU_TU[0] ? null : cuon.querySelector('.sra-lr-the[data-loai="' + loai + '"]'));
    });
    cuon.addEventListener('scroll', capNhat);
    capNhat();
  }

  // ---------- Mở, đóng ----------
  this.mo = function() {
    if (self.dangMo) return Promise.resolve();
    let buoc = Promise.resolve();
    if (!laXe()) {
      // đang dùng robot khác (ngoài bài học): chuyển sang xe lắp mô-đun
      let mau = typeof robotTemplates != 'undefined' && robotTemplates.find((t) => t.name == TEN_ROBOT);
      if (!mau || trongBai()) return Promise.resolve();
      robot.options = JSON.parse(JSON.stringify(mau));
      buoc = Promise.resolve(simPanel.resetSim());
    }
    return buoc.then(function() {
      self.cauHinh = L.chuanHoaCauHinh(robot.options.sraXe === true ? {} : robot.options.sraXe);
      self.dangMo = true;
      dangCam = null;
      xemGam = false;
      lichSu = []; lamLai = []; chon = null;
      $bang = $(
        '<section class="sra-lr-bang" aria-label="' + T('Bảng lắp ráp xe', 'Car builder') + '">' +
          '<header><h2>' + T('Lắp ráp xe', 'Build car') + '</h2>' +
            (xeBai() ? '<div class="sra-lr-che-do sra-lr-kieu" role="radiogroup" aria-label="' + T('Lắp từ robot nào', 'Which robot to build from') + '">' +
              '<button type="button" role="radio" data-kieu="mau">' + T('Lắp thêm vào robot mẫu', 'Add to sample robot') + '</button><button type="button" role="radio" data-kieu="tu">' + T('Lắp robot từ đầu', 'Build from scratch') + '</button></div>' : '') +
            '<span class="sra-lr-so-o"></span><button type="button" class="sra-lr-dong" aria-label="' + T('Đóng bảng lắp ráp', 'Close car builder') + '">&times;</button></header>' +
          '<div class="sra-lr-cong-cu" role="toolbar" aria-label="' + T('Thanh công cụ lắp ráp', 'Builder toolbar') + '">' +
            '<button type="button" class="sra-lr-hoan-tac" title="' + T('Hoàn tác (Ctrl+Z)', 'Undo (Ctrl+Z)') + '" aria-label="' + T('Hoàn tác', 'Undo') + '">↶</button>' +
            '<button type="button" class="sra-lr-lam-lai" title="' + T('Làm lại (Ctrl+Y)', 'Redo (Ctrl+Y)') + '" aria-label="' + T('Làm lại', 'Redo') + '">↷</button>' +
            '<div class="sra-lr-che-do" role="radiogroup" aria-label="' + T('Hướng nhìn sơ đồ', 'Diagram view') + '">' +
              '<button type="button" role="radio" data-xem="tren">' + T('Nhìn từ trên', 'Top view') + '</button><button type="button" role="radio" data-xem="gam">' + T('Nhìn gầm xe', 'Underside view') + '</button></div>' +
            '<button type="button" class="sra-lr-xoa-chon" title="' + T('Tháo cảm biến đang chọn (Delete)', 'Remove the selected sensor (Delete)') + '" aria-label="' + T('Tháo cảm biến đang chọn', 'Remove the selected sensor') + '">' +
              '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 4h10M6.5 4V2.5h3V4M4.5 4l.7 9.5h5.6l.7-9.5M7 6.5v5M9 6.5v5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' +
            '<button type="button" class="sra-lr-mac-dinh">' + (xeBai() ? T('Về robot mẫu', 'Back to sample robot') : T('Về mặc định', 'Reset to default')) + '</button>' +
            '<button type="button" class="sra-lr-thao-het">' + T('Tháo hết cảm biến', 'Remove all sensors') + '</button>' +
          '</div>' +
          '<div class="sra-lr-than">' +
            '<div class="sra-lr-cot sra-lr-cot-so-do">' +
              '<div class="sra-lr-vung-so-do"></div>' +
              '<div class="sra-lr-duoi-so-do"><p class="sra-lr-chi-tiet" aria-live="polite"></p>' +
                '<label class="sra-lr-buoc">' + T('Bám lưới', 'Snap grid') + ' <select class="sra-lr-chon-buoc">' + BUOC_LUOI.map((b) => '<option value="' + b + '"' + (b == buocChon ? ' selected' : '') + '>' + soViet(b) + ' cm</option>').join('') + '</select></label></div></div>' +
            '<div class="sra-lr-cot sra-lr-cot-tt">' +
              '<p class="sra-lr-thong-bao" role="status" aria-live="polite"></p>' +
              '<div class="sra-lr-vung-thuoc-tinh" role="region" aria-label="' + T('Thông số của thứ đang chọn', 'Settings of the selection') + '"></div></div>' +
            '<div class="sra-lr-cot sra-lr-cot-khay"><div class="sra-lr-nhom-khay" role="group" aria-label="' + T('Nhóm linh kiện', 'Part groups') + '">' + NHOM_KHAY.map((n) => '<button type="button" data-nhom="' + n.dau + '">' + n.ten + '</button>').join('') + '</div><p class="sra-lr-goi-y-khay"></p><div class="sra-lr-cuon-khay" tabindex="-1"><div class="sra-lr-vung-khay"></div></div></div>' +
          '</div>' +
          '<div class="sra-lr-chia" role="separator" aria-orientation="vertical" tabindex="0" title="' + T('Kéo để đổi độ rộng bảng (bấm đúp để về tự động)', 'Drag to resize the builder (double-click to reset)') + '" aria-label="' + T('Đổi độ rộng bảng lắp ráp', 'Resize car builder') + '"></div>' +
        '</section>');
      $('#simPanel').append($bang);
      datRongTrongBai(true);
      ganThanhKeoRong();
      datBoCuc();
      $bang.on('pointerdown', batDauKeo);
      $bang.on('click', '.sra-lr-vung-khay, .sra-lr-vung-so-do', bam);
      $bang.on('click', '.sra-lr-vung-thuoc-tinh', bamThongTin);
      $bang.find('.sra-lr-hoan-tac').on('click', function() { quayLai(lichSu, lamLai, T('Đã hoàn tác.', 'Undone.')); let n = $bang.find(this.disabled ? '.sra-lr-lam-lai' : '.sra-lr-hoan-tac')[0]; if (n) n.focus(); });
      $bang.find('.sra-lr-xoa-chon').on('click', function() { if (chon) apDung(thao(chon)); });
      $bang.find('.sra-lr-chon-buoc').on('change', function() {
        buocChon = Number(this.value) || 0.5;
        $bang.find('.sra-lr-thong-bao').text(T('Kéo thả và phím mũi tên giờ bám lưới ' + soViet(buocChon) + ' cm.', 'Dragging and arrow keys now snap to ' + soViet(buocChon) + ' cm.')).removeClass('goi-y');
      });
      $bang.find('.sra-lr-lam-lai').on('click', function() { quayLai(lamLai, lichSu, T('Đã làm lại.', 'Redone.')); let n = $bang.find('.sra-lr-lam-lai:not(:disabled), .sra-lr-hoan-tac')[0]; if (n) n.focus(); });
      $bang.on('input', '.sra-lr-thanh-goc', function() {
        let g = Number(this.value);
        $(this).next('output').text(g + '°');
        if (typeof robot != 'undefined' && robot.sraServo) robot.sraServo.quayToi(g);
      });
      $bang.on('input', '.sra-lr-thanh-co', function() {
        let td = typeof robot != 'undefined' && robot.sraTacDong && robot.sraTacDong[Number(this.getAttribute('data-thu-co'))];
        if (!td) return;
        let g = Number(this.value);
        $(this).next('output').text(td.sraLoai == 'truot' ? soViet(Math.round(g / td.doMoiCm * 10) / 10) + ' cm' : g + '°');
        td.quayToi(g);
      });
      cuonKhay();
      $bang.on('pointermove', rePhuot);
      $bang.on('pointerleave', function() { if (!keo && !xoay && dangCam) veThu(null, dangCam.loai, dangCam.tu, null); });
      $bang.on('focusin', function(e) { let k = e.target.getAttribute && e.target.getAttribute('data-cho'); if (k && e.target.getAttribute('data-loai') && !e.target.getAttribute('data-tu')) { datChon(k); chiTiet(k); } });
      $bang.on('keydown', phim);
      $bang.on('dragstart', (e) => e.preventDefault());
      $bang.find('.sra-lr-dong').on('click', self.dong);
      $bang.find('.sra-lr-kieu').on('click', '[data-kieu]', function() { doiKieu(this.getAttribute('data-kieu')); });
      $bang.find('.sra-lr-che-do').on('click', '[data-xem]', function() { self.xemGam(this.getAttribute('data-xem') == 'gam'); });
      $bang.find('.sra-lr-mac-dinh').on('click', function() {
        if (xeBai()) {
          apDung({ c: xeBai().cauHinhMau(), boChon: true, tb: T('Đã lắp lại robot mẫu của bài. Bấm ↶ để hoàn tác.', 'The lesson sample robot is back. Press ↶ to undo.') });
          return;
        }
        apDung({ c: L.chuanHoaCauHinh({}), boChon: true, tb: T('Đã đưa xe về bản lắp mặc định. Bấm ↶ để hoàn tác.', 'The car is back to the default build. Press ↶ to undo.') }); xoaLuu();
      });
      $bang.find('.sra-lr-thao-het').on('click', function() {
        apDung({ c: L.chuanHoaCauHinh({ banh: self.cauHinh.banh, sa: [], duoi: [], tren: [], gam: [], son: self.cauHinh.son, ir: self.cauHinh.ir, nghiengIR: self.cauHinh.nghiengIR, caoIR: self.cauHinh.caoIR }), boChon: true, tb: T('Đã tháo hết cảm biến. Bấm ↶ để hoàn tác.', 'Removed all sensors. Press ↶ to undo.') });
      });
      veLai('');
      cameraGan();
      $bang.find('.sra-lr-dong').trigger('focus');
    });
  };
  this.dong = function() {
    if (!self.dangMo) return;
    gocKeo();
    if (xoay) { document.removeEventListener('pointermove', diXoay); document.removeEventListener('pointerup', thaXoay); document.removeEventListener('pointercancel', thaXoay); xoay = null; }
    self.dangMo = false;
    dangCam = null;
    if ($bang) $bang.remove();
    $bang = null;
    $('#simPanel').removeClass('sra-lr-dang-mo');
    datRongTrongBai(false);
    cameraVe();
    // góc nhìn toàn sân tính theo cỡ khung: đặt lại sau khi khung đã co về cỡ cũ
    if (trongBai() && SRA.kieuCamera == 'toanSan') setTimeout(function() { if (!self.dangMo && babylon.cameraMode == 'orthoTop') SRA.datCamera('toanSan'); }, 100);
  };
  this.batTat = function() { return self.dangMo ? self.dong() : self.mo(); };

  // Danh sách thiết bị trên một xe lắp theo cấu hình xe, tên ngắn như trên bảng:
  // [{ loai, ten, cong: '3' hoặc 'C' (null: không có cổng), dongCo: chạy bằng khối động cơ }]
  this.dsThietBi = function(xe) {
    let banLap = L.lapXe(xe), c = banLap.cauHinh, ds = [];
    if (c.banh && c.banh != 'thuong') ds.push({ loai: 'banh:' + c.banh, ten: { to: T('Bánh to', 'Large wheels'), nho: T('Bánh nhỏ', 'Small wheels'), omni: T('Bánh omni', 'Omni wheels'), mecanum: T('Bánh mecanum', 'Mecanum wheels') }[c.banh], cong: null });
    banLap.camBien.forEach((cb) => ds.push({ loai: cb.loai, ten: LOAI[cb.loai].ten + (cb.ten && cb.loai != 'cham' && cb.loai != 'but' ? ' ' + cb.ten : ''), cong: cb.loai == 'but' ? null : cb.cong.replace('in', '') }));
    L.dongCoPhu(banLap).forEach((d) => ds.push({ loai: d.loai, ten: (d.loai == 'servo' ? 'Servo' : TEN_TD[d.loai]) + (d.ten ? ' ' + d.ten : ''), cong: d.cong.replace('out', ''), dongCo: true }));
    if (c.co && c.co.dau == 'long') ds.push({ loai: 'long', ten: T('Lồng giữ khối', 'Block cage'), cong: null });
    return ds;
  };

  // Dùng cho kiểm tra tự động và cho ai muốn lắp bằng lệnh:
  //   SRABangLapRap.dat('doLine', 'khay', { vung: 'duoi', x: -1 })   gắn mắt dò line ở x = −1 cm
  //   SRABangLapRap.dat('gyro', 'tren:0', 'khay')                     tháo mô-đun đầu tiên trên nắp
  this.dat = function(loai, tu, diem, buoc) {
    let kq = diem == 'khay' ? thao(tu) : timCho(loai, tu, diem, buoc || 0.5);
    apDung(kq);
    return self.choDungXong().then(() => kq);
  };
  //   SRABangLapRap.chon('sa:trai')          chọn một mô-đun (bảng thuộc tính hiện thông số của nó); null: cả xe
  this.chon = function(khoa) { datChon(khoa || null); return chon; };
  this.dangChon = () => chon;
  //   SRABangLapRap.xemGam(true)            sơ đồ nhìn gầm xe (gắn mắt dò line dưới gầm), máy quay xuống dưới gầm
  this.xemGam = function(bat) {
    bat = !!bat;
    if (bat == xemGam) return;
    xemGam = bat;
    dangCam = null;
    veLai(bat ? T('Đang nhìn gầm xe từ dưới lên. Kéo mắt dò line vào vùng dưới tấm đáy.', 'Viewing the underside from below. Drag line sensors into the area under the base plate.') : '');
    gocNhin();
  };
  this.dangXemGam = () => xemGam;
  //   SRABangLapRap.cao(9, 'sa:trai')          đặt tâm siêu âm bên trái cao 9 cm so với mặt sân
  this.cao = function(cao, khoa) { apDung(datCao(khoa || 'sa:truoc', cao)); return self.choDungXong(); };
  this.xoay = function(goc, khoa) { apDung(datGoc(khoa || 'sa:truoc', goc)); return self.choDungXong(); };
  //   SRABangLapRap.son('khung', '#c62828')    sơn khung xe; mau null là màu gốc
  this.son = function(phan, mau) { apDung(datSon(phan, mau)); return self.choDungXong(); };
  this.cheIR = function(che) { apDung(datIR(che)); return self.choDungXong(); };
  // co: { loai: 'coDinh' | 'tay' | 'truot', doan, dau: 'namCham' | 'kep' | null, mau } hoặc null để tháo
  this.coCau = function(co) { let kq = datCo(co); apDung(kq); return self.choDungXong().then(() => kq); };
  // Toạ độ trên màn hình của một vị trí thật trên xe (để kiểm tra tự động kéo chuột tới đó)
  this.toaDoManHinh = function(diem) {
    let s = $bang && $bang.find('.sra-lr-so-do')[0];
    if (!s) return null;
    if (diem.vung == 'xoay') {      // điểm trên cung xoay của siêu âm diem.khoa ứng với góc diem.goc
      let h = hinhMoDun(layMoDun(self.cauHinh, diem.khoa || 'sa:truoc')), q = diemCung(h, diem.goc, 2.9);
      diem = { vung: 'tho', x: q[0], z: q[1] };
    }
    let bx = diem.x, bz = diem.z;
    if (diem.vung == 'duoi') { bx = KX * diem.x; bz = ZB; }
    if (diem.vung == 'gam' && !xemGam) return null;
    if (diem.vung == 'mui' || diem.vung == 'dauCo') { let v = VUNG[diem.vung]; bx = (v.x0 + v.x1) / 2; bz = (v.z0 + v.z1) / 2; }
    if (diem.vung && diem.vung.indexOf('gia:') == 0) {     // giữa vùng giá, tại toạ độ u dọc giá
      let v = VUNG[diem.vung], doc = L.GIA[diem.vung.slice(4)].truc == 'x';
      bx = doc ? diem.u : (v.x0 + v.x1) / 2; bz = doc ? (diem.vung == 'gia:truoc' ? ZG + 1.1 : -5.6) : diem.u;
    }
    let p = s.createSVGPoint(); p.x = bx; p.y = Y(bz);
    p = p.matrixTransform(s.getScreenCTM());
    return [p.x, p.y];
  };

  // Khung bao quanh xe 3D trên màn hình (để kiểm tra tự động thả lên xe)
  this.khungXe3D = khungXe;

  // Đổi robot khác trong lúc bảng đang mở thì đóng bảng
  if (typeof window != 'undefined') {
    setInterval(function() { if (self.dangMo && !dangDung && !laXe()) self.dong(); }, 500);
  }
};
