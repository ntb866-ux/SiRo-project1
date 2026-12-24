// Sân Robot Ảo – động cơ: motor yếu, gia tốc bánh (gói G5) và giữ xe đi thẳng.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Nạp từ giao-dien.js, chạy cả ở chế độ tự do lẫn chế độ thử thách.
//
// 1. Motor yếu. Tệp robot có trường
//        "sraMotorYeu": { "banh": "phai", "phanTram": 8 }
//    thì bánh phải chỉ quay được 92 % tốc độ được lệnh (như motor thật bị mòn,
//    pin yếu, bánh bị kẹt). Lệnh "quay N độ" vẫn quay đủ N độ, chỉ chậm hơn;
//    lệnh chạy theo tốc độ thì bánh yếu tụt lại nên xe đi cong.
//    Tệp bài có trường "motorYeu" (cùng dạng) thì ghi đè tệp robot;
//    "motorYeu": null tắt motor yếu.
//
// 2. Gia tốc bánh. GEARS mặc định cho bánh đạt tốc độ gần như tức thì nên bánh
//    trượt lúc khởi động, xe lệch hướng ngẫu nhiên vài độ. Tệp robot dùng trường
//    có sẵn của GEARS "wheelMaxAcceleration" (độ/giây sau mỗi mili giây);
//    tệp bài có thể ghi đè bằng "giaTocBanh" (cùng đơn vị). 2,5 nghĩa là từ đứng
//    yên lên 500 độ/giây mất 0,2 giây.
//
// 3. Giữ thẳng. Xe coi như đã được hiệu chỉnh: hai bánh nhận cùng một tốc độ thì xe đi
//    thẳng, không cần con quay và không cần lệnh Python nào (xe 4 bánh: mọi lệnh tịnh tiến,
//    kể cả đi ngang). Cách làm: nhớ hướng thân xe lúc nhận lệnh, mỗi khung hình bù một ít
//    tốc độ cho hai bên bánh để xe về hướng đó. Lệnh có hai bên khác tốc độ thì không đụng tới.
//    Xe bị vật khác đẩy lệch hay ủi vào tường thì nhận hướng mới, không chống lại.
//    Không áp dụng cho: chặng hiệu chỉnh động cơ (03-hieu-chinh), robot có motor yếu, và lệnh
//    quay bánh tới góc (encoder đã giữ hai bánh bằng nhau). Tệp bài có trường "tuGiuThang"
//    (true/false) thì theo trường đó.

var sraDongCo = new function() {
  let self = this;

  function bai() {
    return (window.SRA && SRA.bai) ? SRA.bai : {};
  }

  this.motorYeu = function() {
    let b = bai();
    let c = ('motorYeu' in b) ? b.motorYeu : (robot.options || {}).sraMotorYeu;
    if (!c || !Number(c.phanTram)) return null;
    return { banh: c.banh == 'trai' ? 'leftWheel' : 'rightWheel', heSo: 1 - Number(c.phanTram) / 100 };
  };

  // Sửa tốc độ gửi xuống motor khi bánh đang được lệnh chạy (setMotorSpeed),
  // không đụng tới lực giữ bánh lúc dừng.
  function suaTocDo(w, sua) {
    let dangChay = false;
    let chayGoc = w.setMotorSpeed;
    w.setMotorSpeed = function() {
      dangChay = true;
      try { return chayGoc.apply(w, arguments); } finally { dangChay = false; }
    };
    let joint = w.joint;
    let datGoc = joint.setMotor.bind(joint);
    joint.setMotor = function(tocDo, luc) {
      return datGoc(dangChay ? sua(tocDo) : tocDo, luc);
    };
  }

  // ---------- Giữ thẳng ----------
  const HE_SO = 16;          // bù bao nhiêu độ/giây bánh cho mỗi độ thân xe bị lệch
  const BU_TOI_DA = 120;     // độ/giây
  const LUC_DAU = 0.6;       // giây đầu sau khi nhận lệnh: xe đang tăng tốc, bánh có thể trượt nhiều
  const LECH_NGOAI = 4;      // sau đó lệch quá chừng này (độ) là do bị đẩy: nhận hướng mới
  const BI_CHAN = 0.4;       // xe chạy chậm hơn 40 % tốc độ lệnh là đang bị chặn (ủi tường)
  let giu = null;            // { huong, t, x, z, v } khi đang giữ thẳng
  let bu = 0;                // độ/giây, dương: bên trái chậm lại, bên phải nhanh lên

  this.giuThang = function() {
    let b = bai();
    if ('tuGiuThang' in b) return !!b.tuGiuThang;
    return !/^03-hieu-chinh\//.test(b.id || '') && !self.motorYeu();
  };

  function goc180(g) {
    return ((g % 360) + 540) % 360 - 180;
  }

  // Tốc độ lệnh (độ/giây) của xe nếu lệnh là tịnh tiến (hai bên bằng nhau), không thì 0
  function lenhThang() {
    let l = robot.leftWheel, r = robot.rightWheel, phu = robot.sraBanhPhu || [];
    let banh = [l, r].concat(phu.slice(0, 2));
    if (l.mode != l.modes.RUN && l.mode != l.modes.RUN_TIL_TIME) return 0;
    if (r.mode != l.mode) return 0;
    if (banh.some(w => w.mode == w.modes.RUN_TO_POS)) return 0;
    let v = banh.map(w => w.mode == w.modes.STOP ? 0 : Number(w.speed_sp) || 0);
    let trai = 0, phai = 0, lon = 0;
    v.forEach(function(x, i) {
      if (i % 2) phai += x; else trai += x;
      lon = Math.max(lon, Math.abs(x));
    });
    return Math.abs(trai - phai) < 0.5 ? lon : 0;
  }

  function tinhBu(delta) {
    let v = self.giuThang() ? lenhThang() : 0;
    if (!v || !robot.body || !(delta > 0)) { giu = null; bu = 0; return; }
    let m = robot.body.getWorldMatrix().m;
    let huong = Math.atan2(m[8], m[10]) * 180 / Math.PI;      // hướng mũi xe, dương: sang phải
    let p = robot.body.position;
    if (!giu) { giu = { huong: huong, t: 0, x: p.x, z: p.z, v: 0 }; bu = 0; return; }

    let dt = delta / 1000;
    giu.t += dt;
    giu.v += (Math.hypot(p.x - giu.x, p.z - giu.z) / dt - giu.v) * Math.min(1, dt / 0.15);
    giu.x = p.x; giu.z = p.z;
    let lech = goc180(huong - giu.huong);
    if (giu.t > LUC_DAU) {
      let vLenh = v * Math.PI / 180 * ((robot.leftWheel.options || {}).diameter || 5.6) / 2;
      if (Math.abs(lech) > LECH_NGOAI || giu.v < BI_CHAN * vLenh) {
        giu.huong = huong;
        lech = 0;
      }
    }
    let gioiHan = Math.min(BU_TOI_DA, v / 2);
    bu = Math.max(-gioiHan, Math.min(gioiHan, lech * HE_SO));
  }

  // Robot được dựng lại mỗi lần đặt lại sân, nên kiểm tra mỗi khung hình
  // và áp lên bánh mới (đánh dấu trên khớp bánh để không áp hai lần).
  this.render = function(delta) {
    if (typeof robot == 'undefined' || !robot || !robot.leftWheel || !robot.rightWheel) return;
    let l = robot.leftWheel, r = robot.rightWheel;
    if (!l.joint || !r.joint) return;
    if (l.joint._sraDongCo) { tinhBu(delta); return; }
    giu = null; bu = 0;
    l.joint._sraDongCo = r.joint._sraDongCo = true;

    let giaToc = Number(bai().giaTocBanh);
    if (giaToc > 0) l.maxAcceleration = r.maxAcceleration = giaToc;

    let yeu = self.motorYeu();
    if (yeu) suaTocDo(robot[yeu.banh], tocDo => tocDo * yeu.heSo);

    // Tốc độ gửi xuống motor ngược dấu với tốc độ lệnh
    let phu = robot.sraBanhPhu || [];
    [l, phu[0]].forEach(w => { if (w) suaTocDo(w, tocDo => tocDo + bu * Math.PI / 180); });
    [r, phu[1]].forEach(w => { if (w) suaTocDo(w, tocDo => tocDo - bu * Math.PI / 180); });
  };

  if (typeof babylon != 'undefined' && babylon.renders) babylon.renders.push(self.render);
};
