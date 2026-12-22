// Sân Robot Ảo – điều kiện "hai xe gặp nhau": lúc robot dừng thì vật chuyển động đang ở ngang robot.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dùng trong tệp bài có "chuyenDong" (core/vat-chuyen-dong.js), vật chạy dọc theo trục y ở làn bên cạnh:
//   { "loai": "gapNhau", "vatThe": 0, "saiSo": 10 }
//       Ở khung hình cuối cùng mà bánh robot còn quay, tâm robot và tâm vật lệch nhau theo y không quá saiSo (cm).
// Vật vẫn chạy tiếp sau khi robot dừng, nên phải ghi lại độ lệch đúng lúc dừng chứ không đo lúc chấm.

(function() {
  let w = SRA.world;
  if (!w || w.daGanGapNhau) return;
  w.daGanGapNhau = true;

  let lech = {};      // vật thể thứ i: độ lệch y (vật trừ robot) lúc bánh còn quay lần cuối

  function dsDieuKien() {
    let bai = SRA.bai;
    return (bai.mucTieu || []).concat(...(bai.sao || []).map((s) => s.dieuKien || [])).filter((d) => d.loai == 'gapNhau');
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    lech = {};
    return startGoc.apply(this, arguments);
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (w.trangThai != 'dang-chay' || !SRA.bai || !robot.body || !robot.leftWheel || !robot.rightWheel) return kq;
    if (Math.abs(robot.leftWheel.speed) < 5 && Math.abs(robot.rightWheel.speed) < 5) return kq;
    for (let dk of dsDieuKien()) {
      let m = SRA.meshVatTheBai(dk.vatThe);
      if (m) lech[dk.vatThe] = m.position.z - w.viTriRobot().y;
    }
    return kq;
  };

  SRA.luat.gapNhau = {
    moTa: function(dk) {
      return sraT('Dừng đúng lúc hai xe ngang nhau (lệch không quá ' + dk.saiSo + ' cm)', 'Stop just as the two cars are side by side (within ' + dk.saiSo + ' cm)');
    },
    kiemTra: function(dk) {
      let l = lech[dk.vatThe];
      if (l == null) return { dat: false, lyDo: sraT('Robot chưa chạy nên chưa gặp xe kia.', 'The robot has not moved, so it never met the other car.') };
      let cm = Math.round(Math.abs(l));
      if (Math.abs(l) <= dk.saiSo) return { dat: true, lyDo: sraT('Lúc robot dừng, hai xe chỉ lệch nhau ' + cm + ' cm.', 'When the robot stopped, the cars were only ' + cm + ' cm apart.') };
      return { dat: false, lyDo: l > 0
        ? sraT('Robot dừng quá sớm: xe kia còn cách ' + cm + ' cm ở phía trước (cần không quá ' + dk.saiSo + ' cm).', 'The robot stopped too early: the other car was still ' + cm + ' cm ahead (needs ' + dk.saiSo + ' cm or less).')
        : sraT('Robot dừng quá muộn: xe kia đã đi qua ' + cm + ' cm (cần không quá ' + dk.saiSo + ' cm).', 'The robot stopped too late: the other car had already passed by ' + cm + ' cm (needs ' + dk.saiSo + ' cm or less).') };
    }
  };
})();
