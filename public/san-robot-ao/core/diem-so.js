// Sân Robot Ảo – tính điểm theo vật nằm trong vùng (bài sân thi robot: đẩy bóng sang sân bạn, bàn gom hàng).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài (mỗi phiên bản sân bienThe ghi đè được):
//   "diemSo": [ { "vatThe": [0, 1], "vung": "kho", "diem": 2 }, { "vatThe": 2, "vung": "kho", "diem": 5 } ]
//       Mỗi vật có tâm nằm trong vùng thì được chừng đó điểm (số âm là bị trừ). Trong lượt chạy, khung đề
//       bài hiện tổng điểm. "vatThe" là số thứ tự trong mảng "vatThe" của bài, vật của phiên bản sân nối sau.
//       Thêm "ngoai": true thì tính ngược lại: vật nằm NGOÀI vùng mới được điểm (bài quét dọn).
//
// Điều kiện chấm:
//   { "loai": "diemToiThieu", "diem": 8 }
//       Lúc kết thúc, tổng điểm ít nhất bằng chừng đó.

(function() {
  let w = SRA.world;
  if (!w || w.daGanDiemSo) return;
  w.daGanDiemSo = true;

  let diemDaHien = null;

  SRA.tinhDiem = function() {
    let bai = SRA.baiHienTai();
    let bt = (SRA.soBienThe != null && SRA.bai.bienThe) ? SRA.bai.bienThe[SRA.soBienThe] : null;
    let tong = 0;
    for (let d of ((bt && bt.diemSo) || SRA.bai.diemSo || [])) {
      let v = (bai.vung || {})[d.vung];
      for (let i of [].concat(d.vatThe)) {
        let p = v && SRA.viTriVatThe(i);
        if (p && SRA.trongVung(v, p.x, p.y) != !!d.ngoai) tong += d.diem;
      }
    }
    return tong;
  };

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    diemDaHien = null;
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (w.trangThai != 'dang-chay' || !robot.body || !SRA.bai || !SRA.bai.diemSo) return kq;
    let d = SRA.tinhDiem();
    if (d !== diemDaHien && SRA.giaoDien) {
      diemDaHien = d;
      SRA.giaoDien.hienTrangThai(sraT('Điểm: ', 'Score: ') + d, 'dang-chay');
    }
    return kq;
  };

  SRA.luat.diemToiThieu = {
    moTa: function(dk) { return dk.moTa || sraT('Được ít nhất ' + dk.diem + ' điểm', 'Score at least ' + dk.diem + ' points'); },
    kiemTra: function(dk) {
      let d = SRA.tinhDiem();
      return { dat: d >= dk.diem, lyDo: sraT('Được ' + d + ' điểm (cần ' + dk.diem + ').', 'Scored ' + d + ' points (needs ' + dk.diem + ').') };
    }
  };
})();
