// Sân Robot Ảo – điều kiện cho xe có cánh tay ở mũi: hạ tay kiểm tra từng điểm, không kéo lê tay.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dùng trong tệp bài (vatThe là số thứ tự trong mảng "vatThe" của bài, vật của phiên bản sân nối tiếp sau):
//   { "loai": "kiemTraBangTay", "vatThe": [0, 1, 2], "banKinh": 5, "goc": 10, "giay": 0.8 }
//       Với từng vật: có lúc xe đứng yên, tay hạ (góc tay không quá `goc` độ, 0 là nằm ngang) và đầu tay ở
//       ngay trên vật (cách tâm vật không quá `banKinh` cm theo mặt sân), liên tục ít nhất `giay` giây.
//       Kiểm tra xong thì vật đổi sang màu xanh lá.
//   { "loai": "khongKeoLeTay", "goc": 30 }
//       Lúc xe lăn bánh, tay luôn nâng cao hơn `goc` độ (bỏ qua các lần dưới 0,5 giây).
//
// Tệp này bọc startSim/render của SRA.world (không sửa challenge-engine.js), dữ liệu lượt chạy ở SRA.tayKiemTra.

(function() {
  let w = SRA.world;
  if (!w || w.daGanTayKiemTra) return;
  w.daGanTayKiemTra = true;

  const NGUONG_DUNG = 5;                 // độ/giây, cùng ngưỡng với khung chấm
  const TAM_VOI = 19.2;                  // cm: từ điểm giữa hai bánh tới đầu tay một đoạn lúc nằm ngang (xe/linh-kien.js: CO.tay)
  const MAU_XONG = '#22C55E';
  const LE_TOI_DA = 0.5;                 // giây: sau khối "dừng" bánh còn trôi khoảng 0,25 giây, hạ tay ngay lúc đó không tính là kéo lê

  function moi() { return { lien: {}, max: {}, gan: {}, xong: {}, le: 0, leMax: 0 }; }
  SRA.tayKiemTra = moi();

  function dsDieuKien(loai) {
    let bai = SRA.bai || {};
    return (bai.mucTieu || []).concat(...(bai.sao || []).map((s) => s.dieuKien || [])).filter((dk) => dk.loai == loai);
  }

  // Motor vai của cánh tay, null nếu xe không có cánh tay
  function tay() { return (robot.sraTacDong || []).find((t) => t.sraLoai == 'tay') || null; }

  // Chỗ đầu tay sẽ chạm tới khi hạ nằm ngang (cm, hệ tọa độ sân)
  function choDauTay() {
    let vt = w.viTriRobot(), g = vt.goc * Math.PI / 180;
    return { x: vt.x + TAM_VOI * Math.sin(g), y: vt.y + TAM_VOI * Math.cos(g) };
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    SRA.tayKiemTra = moi();
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (w.trangThai != 'dang-chay' || !robot.body || !SRA.bai) return kq;
    let ds = dsDieuKien('kiemTraBangTay'), le = dsDieuKien('khongKeoLeTay')[0];
    if (!ds.length && !le) return kq;
    let t = tay(), tt = SRA.tayKiemTra, giay = delta / 1000;
    if (!t) return kq;
    let toc = Math.max(Math.abs(robot.leftWheel ? robot.leftWheel.speed : 0), Math.abs(robot.rightWheel ? robot.rightWheel.speed : 0));
    let dungYen = toc < NGUONG_DUNG;
    if (le) {
      tt.le = !dungYen && t.position < (le.goc == null ? 30 : le.goc) ? tt.le + giay : 0;
      tt.leMax = Math.max(tt.leMax, tt.le);
    }
    let d = ds.length && dungYen ? choDauTay() : null;
    for (let dk of ds) for (let i of [].concat(dk.vatThe)) {
      let p = d && SRA.viTriVatThe(i);
      let gan = p && Math.hypot(p.x - d.x, p.y - d.y) <= (dk.banKinh || 5);
      if (gan) tt.gan[i] = true;
      tt.lien[i] = gan && t.position <= (dk.goc == null ? 10 : dk.goc) ? (tt.lien[i] || 0) + giay : 0;
      tt.max[i] = Math.max(tt.max[i] || 0, tt.lien[i]);
      if (!tt.xong[i] && tt.max[i] >= (dk.giay || 0.8)) {
        tt.xong[i] = true;
        let m = SRA.meshVatTheBai(i);
        if (m) babylon.setMaterial(m, babylon.getMaterial(babylon.scene, MAU_XONG));
      }
    }
    return kq;
  };

  function tenVat(i) {
    let bai = SRA.baiHienTai ? SRA.baiHienTai() : SRA.bai;
    let v = (bai.vatThe || [])[i] || {};
    return v.ten ? sraT(v.ten, v.tenEn || v.ten) : sraT('điểm ' + (i + 1), 'point ' + (i + 1));
  }
  const KHONG_TAY = () => ({ dat: false, lyDo: sraT('Xe chưa có cánh tay ở mũi (menu Robot → Lắp ráp xe).', 'The car has no arm at the front (Robot menu → Build car).') });

  SRA.luat.kiemTraBangTay = {
    moTa: function(dk) {
      return dk.moTa || sraT('Hạ tay kiểm tra đủ ' + [].concat(dk.vatThe).length + ' điểm', 'Lower the arm to inspect all ' + [].concat(dk.vatThe).length + ' points');
    },
    kiemTra: function(dk) {
      if (!tay()) return KHONG_TAY();
      let tt = SRA.tayKiemTra, can = dk.giay || 0.8;
      let i = [].concat(dk.vatThe).find((k) => !((tt.max[k] || 0) >= can));
      if (i == null) return { dat: true, lyDo: sraT('Đã hạ tay kiểm tra đủ các điểm.', 'All points inspected.') };
      let ten = tenVat(i), t = tt.max[i] || 0;
      return {
        dat: false,
        lyDo: !tt.gan[i]
          ? sraT('Xe chưa dừng ở chỗ đầu tay với tới ' + ten + '.', 'The car never stopped where the arm can reach ' + ten + '.')
          : t < 0.05
            ? sraT('Xe đã dừng ở ' + ten + ' nhưng chưa hạ tay xuống.', 'The car stopped at ' + ten + ' but did not lower the arm.')
            : sraT('Tay mới đặt trên ' + ten + ' ' + t.toFixed(1).replace('.', ',') + ' giây, chưa đủ lâu.', 'The arm only stayed on ' + ten + ' for ' + t.toFixed(1) + ' s, not long enough.')
      };
    }
  };

  SRA.luat.khongKeoLeTay = {
    moTa: function(dk) { return dk.moTa || sraT('Luôn nâng tay lên trước khi xe chạy', 'Always raise the arm before driving'); },
    kiemTra: function() {
      if (!tay()) return KHONG_TAY();
      let dat = SRA.tayKiemTra.leMax <= LE_TOI_DA;
      return { dat: dat, lyDo: dat ? sraT('Tay luôn nâng lên khi xe chạy.', 'The arm was up whenever the car moved.') : sraT('Có lúc xe chạy mà tay còn hạ thấp.', 'At one point the car drove with the arm down.') };
    }
  };
})();
