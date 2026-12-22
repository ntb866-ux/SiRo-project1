// Sân Robot Ảo – điều kiện cho vật thể đẩy được và vòng tròn thi đấu (bài sân thi robot: võ đài sumo,
// thảm nhiệm vụ).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Vật thể đẩy được: trong "vatThe" của bài (hoặc của phiên bản sân), ghi physicsOptions là một đối tượng có
// khối lượng, ví dụ { "mass": 400, "friction": 0.5 } (khối lượng theo đơn vị của bộ giải GEARS, xe lắp mô-đun
// nặng 549). Vật có khối lượng không tính là "tường" khi chấm chạm tường.
//
// Dùng trong tệp bài (vatThe là số thứ tự trong mảng "vatThe" của bài, vật của phiên bản sân nối tiếp sau;
// ghi một số hoặc một mảng số):
//   { "loai": "vatTheRaKhoiVong", "vatThe": 0, "tam": [0, 0], "banKinh": 60 }
//       Lúc kết thúc, tâm vật thể cách tâm vòng xa hơn bán kính (bị đẩy ra khỏi võ đài).
//   { "loai": "vatTheTrongVung", "vatThe": [0, 1], "vung": "khoDo" }
//       Lúc kết thúc, tâm mọi vật thể trong danh sách nằm trong vùng chữ nhật.
//   { "loai": "oTrongVong", "tam": [0, 0], "banKinh": 60 }
//       Suốt lượt chạy (mọi khung hình), vị trí xe (điểm giữa hai bánh) không ra khỏi vòng tròn.
//
// Tệp này bọc startSim/render của SRA.world (không sửa challenge-engine.js), vết xe lưu ở SRA.vetXe.

(function() {
  let w = SRA.world;
  if (!w || w.daGanVatTheDay) return;
  w.daGanVatTheDay = true;

  SRA.vetXe = [];

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    SRA.vetXe = [];
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (w.trangThai != 'dang-chay' || !robot.body || !SRA.bai) return kq;
    let vt = w.viTriRobot();
    SRA.vetXe.push([vt.x, vt.y]);
    return kq;
  };

  // Tâm vật thể thứ i (cm, hệ tọa độ sân), null nếu không tìm thấy
  SRA.viTriVatThe = function(i) {
    let m = SRA.meshVatTheBai && SRA.meshVatTheBai(i);
    if (!m) return null;
    let p = m.getAbsolutePosition ? m.getAbsolutePosition() : m.position;
    return { x: p.x, y: p.z, z: p.y };
  };

  function dsVatThe(dk) { return [].concat(dk.vatThe == null ? 0 : dk.vatThe); }
  function tam(dk) { return dk.tam || [0, 0]; }
  function kc(a, t) { return Math.hypot(a.x - t[0], a.y - t[1]); }
  function so(x) { return String(Math.round(x)); }
  function tenVat(dk, i) {
    let bai = SRA.baiHienTai ? SRA.baiHienTai() : SRA.bai;
    let v = (bai.vatThe || [])[i] || {};
    return v.ten ? sraT(v.ten, v.tenEn || v.ten) : sraT('vật thể ' + (i + 1), 'object ' + (i + 1));
  }

  SRA.luat.vatTheRaKhoiVong = {
    moTa: function(dk) {
      return dk.moTa || sraT('Đẩy vật ra khỏi vòng tròn bán kính ' + dk.banKinh + ' cm', 'Push the object out of the ' + dk.banKinh + ' cm circle');
    },
    kiemTra: function(dk) {
      let con = [];
      for (let i of dsVatThe(dk)) {
        let p = SRA.viTriVatThe(i);
        if (!p) return { dat: false, lyDo: sraT('Không tìm thấy vật thể ' + i + ' của bài.', 'Lesson object ' + i + ' not found.') };
        if (kc(p, tam(dk)) <= dk.banKinh) con.push(tenVat(dk, i) + sraT(' (cách tâm ' + so(kc(p, tam(dk))) + ' cm)', ' (' + so(kc(p, tam(dk))) + ' cm from the centre)'));
      }
      let dat = !con.length;
      return {
        dat: dat,
        lyDo: dat ? sraT('Đã đẩy ra khỏi vòng (bán kính ' + dk.banKinh + ' cm).', 'Pushed out of the circle (radius ' + dk.banKinh + ' cm).')
                  : sraT('Còn trong vòng: ', 'Still inside the circle: ') + con.join(', ') + '.'
      };
    }
  };

  SRA.luat.vatTheTrongVung = {
    moTa: function(dk, bai) {
      return dk.moTa || sraT('Đưa vật vào ', 'Bring the object into ') + SRA.tenVung({ vung: bai.vung || {} }, dk.vung);
    },
    kiemTra: function(dk, ctx) {
      let v = ctx.vung[dk.vung];
      if (!v) return { dat: false, lyDo: sraT('Bài chưa khai báo vùng "', 'The lesson has no zone "') + dk.vung + '".' };
      let ngoai = [];
      for (let i of dsVatThe(dk)) {
        let p = SRA.viTriVatThe(i);
        if (!p || !SRA.trongVung(v, p.x, p.y)) ngoai.push(tenVat(dk, i));
      }
      let dat = !ngoai.length;
      return {
        dat: dat,
        lyDo: dat ? sraT('Đã nằm trong ', 'Inside ') + SRA.tenVung(ctx, dk.vung) + '.'
                  : sraT('Chưa nằm trong ' + SRA.tenVung(ctx, dk.vung) + ': ', 'Not inside ' + SRA.tenVung(ctx, dk.vung) + ': ') + ngoai.join(', ') + '.'
      };
    }
  };

  SRA.luat.oTrongVong = {
    moTa: function(dk) {
      return dk.moTa || sraT('Xe không ra khỏi vòng tròn bán kính ' + dk.banKinh + ' cm', 'The car never leaves the ' + dk.banKinh + ' cm circle');
    },
    kiemTra: function(dk) {
      let xa = 0;
      for (let p of (SRA.vetXe || [])) xa = Math.max(xa, Math.hypot(p[0] - tam(dk)[0], p[1] - tam(dk)[1]));
      let dat = xa <= dk.banKinh;
      return {
        dat: dat,
        lyDo: dat ? sraT('Xe luôn ở trong vòng (xa tâm nhất ' + so(xa) + ' cm).', 'The car stayed inside (at most ' + so(xa) + ' cm from the centre).')
                  : sraT('Có lúc xe cách tâm ' + so(xa) + ' cm, ra khỏi vòng bán kính ' + dk.banKinh + ' cm.', 'At one point the car was ' + so(xa) + ' cm from the centre, outside the ' + dk.banKinh + ' cm circle.')
      };
    }
  };
})();
