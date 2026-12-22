// Sân Robot Ảo – ô nút mở cổng và vật phẩm nhặt được (map Dungeon 4 và Loops 5 của GEARS).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài ("vatThe" là số thứ tự trong mảng "vatThe" của bài, đếm từ 0):
//
//   "cong": [ { "vung": "oNut", "vatThe": 0 } ]
//       Lần đầu tâm robot (điểm giữa hai bánh) đi vào vùng `vung`, vật thể đó (cánh cổng) thôi chặn
//       đường và chìm xuống sàn. Thêm "thongBao", "thongBaoEn" để đổi câu báo.
//
//   "vatPham": [ { "vung": "xu1", "vatThe": 0 } ]
//       Vật thể đó xoay tại chỗ; lần đầu tâm robot đi vào vùng `vung` thì nó biến mất (đã nhặt) và
//       khung đề báo số đã nhặt. Vật phẩm phải có "physicsOptions": false để robot đi xuyên qua.
//       Chấm "nhặt đủ" bằng điều kiện quaCacVung với các vùng này.
//
// Tệp này bọc startSim/render của SRA.world (không sửa challenge-engine.js). Mỗi lần đặt lại sân,
// GEARS dựng lại mọi vật thể nên cổng và vật phẩm trở về như cũ.

(function() {
  let w = SRA.world;
  if (!w || w.daGanCong) return;
  w.daGanCong = true;

  const TOC_DO_CHIM = 25;      // cm/giây
  const TOC_DO_XOAY = 1.6;     // rad/giây
  let daMo = {}, daNhat = {}, dangChim = [];

  let startGoc = w.startSim;
  w.startSim = function() {
    daMo = {};
    daNhat = {};
    dangChim = [];
    return startGoc.apply(this, arguments);
  };

  function bao(chu) {
    // 'dang-chay' giữ nút Chạy ở trạng thái "Dừng" vì chương trình vẫn đang chạy
    if (SRA.giaoDien) SRA.giaoDien.hienTrangThai(chu, 'dang-chay');
  }

  function moCong(c) {
    let m = SRA.meshVatTheBai(c.vatThe);
    if (!m) return;
    // Bỏ khối va chạm ngay, phần hình chìm dần
    if (m.physicsImpostor) {
      m.physicsImpostor.dispose();
      m.physicsImpostor = null;
    }
    m.laserDetection = m.ultrasonicDetection = 'invisible';
    dangChim.push({ mesh: m, con: m.getBoundingInfo().boundingBox.extendSizeWorld.y * 2 + 1 });
    bao(sraT(c.thongBao || 'Cạch! Cổng đã mở.', c.thongBaoEn || 'Click! The gate is open.'));
  }

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    let bai = SRA.bai;
    if (!bai || !(bai.cong || bai.vatPham)) return kq;
    let giay = delta / 1000;

    (bai.vatPham || []).forEach(function(v, i) {
      let m = !daNhat[i] && SRA.meshVatTheBai(v.vatThe);
      if (!m) return;
      m.rotate(BABYLON.Axis.Y, TOC_DO_XOAY * giay, BABYLON.Space.WORLD);
      if (!m.sraSang) {
        // Vật liệu kim loại của mô hình cần ảnh môi trường để phản chiếu; sân không có nên nó bị tối
        m.sraSang = true;
        m.getChildMeshes().forEach(function(x) { if (x.material) x.material.metallic = 0; });
      }
    });
    dangChim = dangChim.filter(function(c) {
      let buoc = Math.min(TOC_DO_CHIM * giay, c.con);
      c.mesh.position.y -= buoc;
      c.con -= buoc;
      if (c.con > 0) return true;
      c.mesh.setEnabled(false);
      return false;
    });

    if (w.trangThai != 'dang-chay' || !robot.body) return kq;
    let vung = SRA.baiHienTai().vung || {};
    let vt = w.viTriRobot();
    let trong = (ten) => vung[ten] && SRA.trongVung(vung[ten], vt.x, vt.y);

    (bai.cong || []).forEach(function(c, i) {
      if (daMo[i] || !trong(c.vung)) return;
      daMo[i] = true;
      moCong(c);
    });
    (bai.vatPham || []).forEach(function(v, i) {
      if (daNhat[i] || !trong(v.vung)) return;
      daNhat[i] = true;
      let m = SRA.meshVatTheBai(v.vatThe);
      if (m) m.setEnabled(false);
      let n = Object.keys(daNhat).length + '/' + bai.vatPham.length;
      bao(sraT('Đã nhặt ' + n + '.', 'Collected ' + n + '.'));
    });
    return kq;
  };
})();
