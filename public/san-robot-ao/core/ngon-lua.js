// Sân Robot Ảo – ngọn lửa trên sân, thổi tắt lửa, thả hộp cứu thương đúng chỗ.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài (mỗi phiên bản sân bienThe ghi đè được):
//
//   "ngonLua": [ { "x": 0, "y": 40, "cao": 7.5, "nen": true, "manh": 1 } ]
//       Mỗi mục là một ngọn lửa đang cháy ở toạ độ (x, y). cao: độ cao tâm ngọn lửa (mặc định 7,5 cm, vừa tầm quạt
//       gắn cố định); nen: vẽ cây nến dưới ngọn lửa (mặc định có, xe đâm vào được); manh: độ sáng so với nến nhỏ.
//       Bấm Chạy thì mọi ngọn lửa cháy lại từ đầu.
//
// Điều kiện chấm thêm:
//   { "loai": "dapTatLua" }                         mọi ngọn lửa đã tắt (thêm "so": 2 thì chỉ cần 2 ngọn)
//   { "loai": "thaHop", "vung": { "nhaA": 1, "nhaB": 2 } }
//       Mỗi vùng có đúng chừng đó hộp cứu thương của máng thả nằm bên trong, và không có hộp nào rơi ngoài các vùng.
//
// Cách cảm biến lửa, quạt và máng hoạt động: xe/thiet-bi-them.js.

(function() {
  let w = SRA.world;
  if (!w || SRA.ngonLua) return;
  const TB = SRAThietBiThem;
  let ds = [], cu = null, daBao = 0;
  SRA.ngonLua = () => ds;

  function truong(ten) {
    let bai = SRA.bai;
    if (!bai) return null;
    let bt = (SRA.soBienThe != null && bai.bienThe) ? bai.bienThe[SRA.soBienThe] : null;
    return bt && bt[ten] !== undefined ? bt[ten] : bai[ten];
  }

  // Dựng lại khi sân vừa nạp (scene mới) hoặc vừa đổi phiên bản sân
  function dung() {
    let moTa = truong('ngonLua') || [], khoa = JSON.stringify(moTa);
    if (cu && cu.scene === babylon.scene && cu.khoa == khoa) return;
    if (cu && cu.scene === babylon.scene) ds.forEach((l) => l.bo());
    ds = moTa.map((m) => new TB.NgonLua(babylon.scene, { x: m.x, y: m.y, cao: m.cao || 7.5, nen: m.nen !== false, manh: m.manh }));
    cu = { scene: babylon.scene, khoa: khoa };
    daBao = 0;
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    dung();
    ds.forEach((l) => l.thap());
    daBao = 0;
    return kq;
  };

  let renderGoc = w.render;
  w.render = function() {
    let kq = renderGoc.apply(this, arguments);
    if (!SRA.bai || !babylon.scene) return kq;
    dung();
    let tat = ds.filter((l) => !l.chay).length;
    if (tat > daBao && SRA.giaoDien) SRA.giaoDien.hienTrangThai(tat == ds.length ? sraT('Lửa đã tắt.', 'The fire is out.') : sraT('Đã tắt ' + tat + ' trong ' + ds.length + ' ngọn lửa.', tat + ' of ' + ds.length + ' flames are out.'), 'dang-chay');
    daBao = tat;
    return kq;
  };

  SRA.luat.dapTatLua = {
    moTa: (dk) => dk.moTa || (dk.so ? sraT('Thổi tắt ' + dk.so + ' ngọn lửa', 'Blow out ' + dk.so + ' flames') : sraT('Thổi tắt lửa', 'Blow out the fire')),
    kiemTra: function(dk) {
      let tat = ds.filter((l) => !l.chay).length, can = dk.so || ds.length;
      let gan = Math.max.apply(null, [0].concat(ds.map((l) => l.gio)));
      return { dat: ds.length > 0 && tat >= can, lyDo: tat >= can ? sraT('Lửa đã tắt.', 'The fire is out.')
        : sraT('Lửa còn cháy (' + tat + '/' + can + ' ngọn đã tắt).', 'The fire is still burning (' + tat + '/' + can + ' flames out).') + (gan > 5 ? sraT(' Gió tới ngọn lửa chưa đủ mạnh: lại gần hơn hoặc hướng quạt thẳng vào lửa.', ' The wind reaching the flame is too weak: get closer or aim the fan straight at it.') : '') };
    }
  };

  SRA.luat.thaHop = {
    moTa: function(dk) {
      let vung = SRA.baiHienTai().vung || {};
      return dk.moTa || sraT('Thả đúng số hộp cứu thương: ', 'Drop the right number of rescue kits: ') + Object.keys(dk.vung).map((v) => dk.vung[v] + sraT(' hộp ở ', ' at ') + (vung[v] ? sraT(vung[v].ten, vung[v].tenEn || vung[v].ten) : v)).join(', ');
    },
    kiemTra: function(dk) {
      let vung = SRA.baiHienTai().vung || {}, mang = (robot.components || []).find((c) => c.sraLoai == 'mang');
      if (!mang) return { dat: false, lyDo: sraT('Xe chưa gắn máng thả hộp cứu thương.', 'The car has no rescue kit dispenser.') };
      let dem = {}, ngoai = 0, sai = [];
      for (let m of mang.daTha) {
        let v = Object.keys(dk.vung).find((t) => vung[t] && SRA.trongVung(vung[t], m.position.x, m.position.z));
        if (v) dem[v] = (dem[v] || 0) + 1; else ngoai++;
      }
      for (let v in dk.vung) if ((dem[v] || 0) != dk.vung[v]) sai.push(sraT(vung[v].ten + ' có ' + (dem[v] || 0) + ' hộp, cần ' + dk.vung[v], (vung[v].tenEn || vung[v].ten) + ' has ' + (dem[v] || 0) + ' kits, needs ' + dk.vung[v]));
      if (ngoai) sai.push(sraT(ngoai + ' hộp rơi ngoài khu nạn nhân', ngoai + ' kits landed outside the victim areas'));
      return { dat: !sai.length, lyDo: sai.length ? sai.join('; ') + '.' : sraT('Mọi khu đủ hộp cứu thương.', 'Every area has the right number of kits.') };
    }
  };

  Object.assign(SRA.TEN_KHOI, {
    sra_lua: sraT('"độ mạnh ngọn lửa"', '"flame level"'),
    sra_quat: sraT('"bật/tắt quạt thổi"', '"blower fan on/off"'),
    sra_con_lan: sraT('"con lăn"', '"intake rollers"'),
    sra_tha_hop: sraT('"thả … hộp cứu thương"', '"drop … rescue kits"')
  });
})();
