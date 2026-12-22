// Sân Robot Ảo – đo cú phanh: tốc độ lúc bắt đầu phanh, quãng đường phanh, giảm tốc mạnh nhất.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Bắt đầu phanh = lúc cả hai bánh nhận lệnh dừng trong khi xe còn chạy. Quãng đường phanh = đoạn xe còn
// đi thêm từ lúc đó tới khi đứng hẳn. Có nhiều cú phanh trong một lượt thì giữ số đo của cú cuối.
// Giảm tốc = tốc độ mất đi chia cho thời gian, tính trên cửa sổ 0,2 giây, lấy lúc mạnh nhất của lượt chạy.
//
// Dòng bảng số đo ("soDo" trong tệp bài): tocDoPhanh (cm/s), quangPhanh (cm), giamToc (cm/s²).
// Điều kiện chấm:
//   { "loai": "tocDoKhiPhanh", "tu": 45 }        lúc bắt đầu phanh, xe chạy ít nhất 45 cm/s
//   { "loai": "giamTocToiDa", "cmS2": 120 }       cả lượt chạy, xe không giảm tốc gắt hơn 120 cm/s²
//
// Tệp này bọc startSim/render của SRA.world (không sửa challenge-engine.js), dữ liệu ở SRA.phanh.

(function() {
  let w = SRA.world;
  if (!w || w.daGanPhanh) return;
  w.daGanPhanh = true;

  const CUA_SO_V = 0.2, CUA_SO_A = 0.2;      // giây: ngắn hơn thì máy chạy ít khung hình cho số đo rất nhiễu
  const DUNG = 1;                            // cm/s: chậm hơn thì coi như đã đứng
  const V_TOI_THIEU = 3;                     // cm/s: chậm hơn thì lệnh dừng không tính là phanh

  function moi() {
    return { t: 0, mau: [], v: 0, dangChay: false, dangPhanh: false, xP: 0, yP: 0,
      tocDoPhanh: null, quangPhanh: null, giamToc: 0 };
  }
  SRA.phanh = moi();

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    SRA.phanh = moi();
    return kq;
  };

  function duocLenh(b) { return b.mode != b.modes.STOP && b.speed_sp != 0; }

  // Mẫu gần nhất cách hiện tại ít nhất `giay`
  function mauTruoc(p, giay) {
    for (let i = p.mau.length - 1; i >= 0; i--) if (p.t - p.mau[i].t >= giay) return p.mau[i];
    return null;
  }

  function theoDoi(delta) {
    let p = SRA.phanh;
    p.t += Math.min(delta, 50) / 1000;      // trang khựng lại một nhịp: xe trong giả lập cũng khựng theo, đừng tính là hãm
    let vt = SRA.chuyenDong.viTri();
    let cu = mauTruoc(p, CUA_SO_V);
    p.v = cu ? Math.hypot(vt.x - cu.x, vt.y - cu.y) / (p.t - cu.t) : 0;
    let truoc = mauTruoc(p, CUA_SO_A);
    if (truoc) p.giamToc = Math.max(p.giamToc, (truoc.v - p.v) / (p.t - truoc.t));
    p.mau.push({ t: p.t, x: vt.x, y: vt.y, v: p.v });
    while (p.mau.length && p.t - p.mau[0].t > 0.5) p.mau.shift();

    let chay = duocLenh(robot.leftWheel) || duocLenh(robot.rightWheel);
    if (p.dangChay && !chay && p.v > V_TOI_THIEU) {
      p.dangPhanh = true;
      p.tocDoPhanh = p.v;
      p.xP = vt.x; p.yP = vt.y;
    }
    if (chay) p.dangPhanh = false;
    p.dangChay = chay;
    if (p.dangPhanh) {
      p.quangPhanh = Math.hypot(vt.x - p.xP, vt.y - p.yP);
      if (p.v < DUNG) p.dangPhanh = false;
    }
  }

  let renderGoc = w.render;
  w.render = function(delta) {
    if (w.trangThai == 'dang-chay' && delta > 0 && robot.body && robot.leftWheel && robot.rightWheel) theoDoi(delta);
    return renderGoc.apply(this, arguments);
  };

  function so(x) { return (Math.round(x * 10) / 10).toString().replace('.', sraT(',', '.')); }

  if (SRA.soDo) [
    { id: 'tocDoPhanh', ten: sraT('Tốc độ lúc bắt đầu phanh', 'Speed when braking starts'), doc: () => SRA.phanh.tocDoPhanh, donVi: 'cm/s', soLe: 1 },
    { id: 'quangPhanh', ten: sraT('Quãng đường phanh', 'Braking distance'), doc: () => SRA.phanh.quangPhanh, donVi: 'cm', soLe: 1 },
    { id: 'giamToc', ten: sraT('Giảm tốc mạnh nhất', 'Hardest deceleration'), doc: () => SRA.phanh.giamToc, donVi: 'cm/s²', soLe: 0 },
  ].forEach((d) => SRA.soDo.them(Object.assign({ nhom: sraT('Phanh', 'Braking') }, d)));

  SRA.luat.tocDoKhiPhanh = {
    moTa: (dk) => sraT('Lúc bắt đầu phanh, xe chạy ít nhất ' + so(dk.tu) + ' cm/s', 'Going at least ' + so(dk.tu) + ' cm/s when braking starts'),
    kiemTra: function(dk) {
      let v = SRA.phanh.tocDoPhanh;
      if (v == null) return { dat: false, lyDo: sraT('Xe chưa phanh lần nào khi đang chạy (khối "dừng lại").', 'The car never braked while moving (the "stop" block).') };
      let dat = v >= dk.tu;
      return { dat: dat, lyDo: sraT('Lúc bắt đầu phanh, xe chạy ' + so(v) + ' cm/s' + (dat ? '.' : ', cần ít nhất ' + so(dk.tu) + ' cm/s.'),
        'The car was going ' + so(v) + ' cm/s when braking started' + (dat ? '.' : ', needs at least ' + so(dk.tu) + ' cm/s.')) };
    }
  };

  SRA.luat.giamTocToiDa = {
    moTa: (dk) => sraT('Xe không giảm tốc gắt hơn ' + so(dk.cmS2) + ' cm/s²', 'Never decelerate harder than ' + so(dk.cmS2) + ' cm/s²'),
    kiemTra: function(dk) {
      let a = SRA.phanh.giamToc, dat = a <= dk.cmS2;
      return { dat: dat, lyDo: sraT('Lúc hãm mạnh nhất, mỗi giây xe mất ' + Math.round(a) + ' cm/s' + (dat ? '.' : ', chỉ được tối đa ' + so(dk.cmS2) + '.'),
        'At its hardest braking the car lost ' + Math.round(a) + ' cm/s every second' + (dat ? '.' : ', at most ' + so(dk.cmS2) + ' allowed.')) };
    }
  };
})();
