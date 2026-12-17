// Sân Robot Ảo – điều kiện "giữ hướng thân xe suốt lượt chạy" (bài xe mecanum).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dùng trong tệp bài:
//   { "loai": "giuHuong", "saiSo": 10 }            hướng thân xe lệch khỏi hướng lúc xuất phát tối đa 10°
//   { "loai": "giuHuong", "goc": 0, "saiSo": 10 }  lệch khỏi hướng 0° (mũi xe chỉ lên trên sân)
// Khác "huongCuoi" (chỉ xét lúc kết thúc): điều kiện này xét mọi khung hình trong lượt chạy, nên xe
// quay đi rồi quay về vẫn không đạt. Xe mecanum đi ngang, đi chéo mà thân không quay nên đạt được.
//
// Tệp này bọc startSim/render của SRA.world (không sửa challenge-engine.js), dữ liệu lượt chạy để ở
// SRA.giuHuong: { goc0, lechMax }.

(function() {
  let w = SRA.world;
  if (!w || w.daGanGiuHuong) return;
  w.daGanGiuHuong = true;

  SRA.giuHuong = { goc0: null, lechMax: 0 };

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    SRA.giuHuong = { goc0: null, lechMax: 0 };
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (w.trangThai != 'dang-chay' || !robot.body || !SRA.bai) return kq;
    let gh = SRA.giuHuong;
    let goc = w.viTriRobot().goc;
    if (gh.goc0 == null) gh.goc0 = goc;
    gh.lechMax = Math.max(gh.lechMax, Math.abs(SRA.hieuGoc(goc, gh.goc0)));
    gh.gocMin = Math.min(gh.gocMin == null ? Infinity : gh.gocMin, SRA.hieuGoc(goc, 0));
    gh.gocMax = Math.max(gh.gocMax == null ? -Infinity : gh.gocMax, SRA.hieuGoc(goc, 0));
    return kq;
  };

  // Độ lệch lớn nhất khỏi hướng `goc` (nếu bài ghi) hoặc khỏi hướng lúc xuất phát
  function lechLonNhat(dk) {
    let gh = SRA.giuHuong || {};
    if (typeof dk.goc != 'number') return gh.lechMax || 0;
    if (gh.gocMin == null) return 0;
    return Math.max(Math.abs(SRA.hieuGoc(gh.gocMin, dk.goc)), Math.abs(SRA.hieuGoc(gh.gocMax, dk.goc)));
  }

  SRA.luat.giuHuong = {
    moTa: function(dk) {
      let ss = dk.saiSo || 10;
      return typeof dk.goc == 'number'
        ? sraT('Thân xe luôn quay về hướng ' + dk.goc + '° (lệch tối đa ' + ss + '°) suốt lượt chạy', 'The body always faces ' + dk.goc + '° (at most ' + ss + '° off) during the whole run')
        : sraT('Thân xe không quay quá ' + ss + '° so với lúc xuất phát, suốt lượt chạy', 'The body never turns more than ' + ss + '° from its starting heading');
    },
    kiemTra: function(dk, ctx) {
      let ss = dk.saiSo || 10;
      let lech = lechLonNhat(dk);
      let dat = lech <= ss;
      let so = (x) => (Math.round(x * 10) / 10);
      return {
        dat: dat,
        lyDo: dat
          ? sraT('Thân xe lệch nhiều nhất ' + String(so(lech)).replace('.', ',') + '°, giữ được hướng.', 'The body turned at most ' + so(lech) + '°, heading kept.')
          : sraT('Có lúc thân xe lệch ' + Math.round(lech) + '° (cho phép ' + ss + '°). Xe mecanum đi ngang, đi chéo được mà không cần quay đầu.',
            'At one point the body turned ' + Math.round(lech) + '° (allowed ' + ss + '°). A mecanum car can slide sideways and diagonally without turning.')
      };
    }
  };
})();
