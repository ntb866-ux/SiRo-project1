// Sân Robot Ảo – sàn treo và ô sàn sập (bẫy rơi), dùng cho các sân "hầm ngục" lấy từ GEARS.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Sân treo (như các sân hầm ngục của GEARS): mặt sân chỉ là ô xuất phát (ảnh nền nhỏ, ví dụ
// 300 px = ô 30 cm), các ô sàn khác là vật thể hộp. Robot đi ra ngoài các ô thì rơi thật
// (trọng lực của bộ giải vật lí). Đừng dùng "groundType": "none": vật thể (nhất là mô hình .glb)
// nạp xong sau robot, robot rơi trước khi có ô sàn.
//
// Trường thêm trong tệp bài:
//
//   "bayRoi": [ { "vung": "oNut", "vatThe": 0 } ]
//       Lần đầu tâm robot (điểm giữa hai bánh) đi vào vùng `vung`, vật thể thứ `vatThe`
//       trong mảng "vatThe" của bài (đếm từ 0) được cho khối lượng 1 kg nên rơi xuống:
//       ô sàn sập dưới bánh xe. Giống kiểu tương tác "drop" của bộ thử thách GEARS.
//
//   "dayVuc": -15
//       Tâm thân robot thấp hơn mặt sân bao nhiêu cm thì coi là đã rơi xuống vực: dừng
//       chương trình, chấm lượt chạy (chưa đạt vì không tới đích) và báo cho học sinh.
//       Mặc định −15. Bật khi bài có "bayRoi" hoặc "dayVuc".
//
//   "khungNhin": { "x": 0, "y": 60, "rong": 220, "dai": 220 }
//       Góc nhìn toàn sân (camera "toanSan") nhìn vào hình chữ nhật này (cm) thay vì mặt sân.
//       Cần cho sân treo vì mặt sân chỉ là một ô.

var SRA = window.SRA || {};
window.SRA = SRA;

(function() {
  let w = SRA.world;

  // Mesh của vật thể thứ i trong "vatThe" của bài: GEARS đặt id = worldBaseObject_<loại><số thứ tự>,
  // số thứ tự đếm chung mọi vật thể, vật thể của sân đứng trước vật thể của bài.
  SRA.meshVatTheBai = function(i) {
    let bai = SRA.baiHienTai ? SRA.baiHienTai() : SRA.bai;
    let vt = (bai.vatThe || [])[i];
    if (!vt) return null;
    let truoc = ((SRA.san && SRA.san.options && SRA.san.options.objects) || []).concat(bai.vatThe.slice(0, i));
    let dich = khoiChinh(vt, truoc.reduce((n, o) => n + soChiSo(o), 0));
    return babylon.scene.getMeshByID('worldBaseObject_' + dich.loai + dich.so);
  };

  // Vật ghép (compound, hinge) dùng nhiều số thứ tự: chính nó một số, mỗi vật con bên trong thêm số của mình.
  function soChiSo(o) {
    if (o.type != 'compound' && o.type != 'hinge') return 1;
    return (o.objects || []).reduce((n, c) => n + soChiSo(c), 1);
  }

  // Khối đại diện cho vật (để đo vị trí): vật ghép có bản lề thì lấy phần quay được quanh bản lề,
  // không thì lấy khối đầu tiên. so: số thứ tự của vật o.
  function khoiChinh(o, so) {
    if (o.type != 'compound' && o.type != 'hinge') return { loai: o.type, so: so };
    let con = o.objects || [], k = Math.max(0, con.findIndex((c) => c.type == 'hinge'));
    if (!con.length) return { loai: o.type, so: so };
    return khoiChinh(con[k], con.slice(0, k).reduce((n, c) => n + soChiSo(c), so + 1));
  }

  function sanTreo() {
    let bai = SRA.bai;
    return !!(bai && (bai.bayRoi || typeof bai.dayVuc == 'number'));
  }

  // Khung nhìn riêng của bài cho góc nhìn toàn sân
  let datCameraGoc = SRA.datCamera;
  SRA.datCamera = function(kieu) {
    let kq = datCameraGoc.apply(this, arguments);
    let k = SRA.bai && SRA.bai.khungNhin;
    if (kieu == 'toanSan' && k) {
      babylon.cameraArc.setTarget(new BABYLON.Vector3(k.x || 0, 0, k.y || 0));
      let tiLe = babylon.canvas.width / babylon.canvas.height;
      let rong = (k.rong || 200) / Math.max(tiLe, 1e-6);
      let dai = Math.max(k.dai || 200, rong);
      babylon.cameraArc.orthoRadius = dai / 2 * 2.5;
      babylon.zoomOrtho();
    }
    return kq;
  };

  let startGoc = w.startSim;
  w.startSim = function() {
    w.daSap = {};
    w.daRoi = false;
    return startGoc.apply(this, arguments);
  };

  function sap(bay) {
    let m = SRA.meshVatTheBai(bay.vatThe);
    if (!m || !m.physicsImpostor) return;
    // Như GEARS: gán khối lượng, bộ giải dựng lại vật thể động và trọng lực kéo nó xuống
    m.physicsImpostor.mass = 1;
    if (m.physicsImpostor.wakeUp) m.physicsImpostor.wakeUp();
    if (SRA.giaoDien) {
      SRA.giaoDien.hienTrangThai(bay.thongBao || sraT('Rắc! Ô sàn dưới robot sập xuống.', 'Crack! The floor tile under the robot gave way.'), 'canh-bao');
    }
  }

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    let bai = SRA.bai;
    if (w.trangThai != 'dang-chay' || !bai || !robot.body || !sanTreo()) return kq;

    let vt = w.viTriRobot();
    (bai.bayRoi || []).forEach(function(bay, i) {
      if (w.daSap[i]) return;
      let v = (SRA.baiHienTai().vung || {})[bay.vung];
      if (v && SRA.trongVung(v, vt.x, vt.y)) {
        w.daSap[i] = true;
        sap(bay);
      }
    });

    // Rơi xuống vực: dừng chương trình và chấm luôn, không chờ hết giờ
    let day = (typeof bai.dayVuc == 'number') ? bai.dayVuc : -15;
    if (!w.daRoi && robot.body.absolutePosition.y < day) {
      w.daRoi = true;
      skulpt.hardInterrupt = true;
      simPanel.setRunIcon('run');
      w.ketThuc(false);
      if (SRA.giaoDien) {
        SRA.giaoDien.hienTrangThai(sraT('Ối! Robot rơi xuống vực. Bấm ▶ Chạy để thử lại.', 'Oops! The robot fell into the pit. Press ▶ Run to try again.'), 'canh-bao');
      }
    }
    return kq;
  };
})();
