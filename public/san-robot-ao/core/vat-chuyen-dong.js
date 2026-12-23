// Sân Robot Ảo – vật thể tự di chuyển (quái vật tuần tra, xe đi trước) và ô đèn giao thông.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài. Mỗi phiên bản sân (bienThe) có thể ghi đè từng trường. "vatThe" là số thứ
// tự trong mảng "vatThe" của bài, đếm từ 0.
//
//   "chuyenDong": [ { "vatThe": 0, "diem": [[0, 50, 50, 270], [3, 50, 50, 270], [4, 0, 50, 270]], "lap": true, "lechPha": 2 } ]
//       Vật thể đi qua các điểm [giây, x, y, góc], giữa hai điểm thì đi đều (góc bỏ trống = giữ góc 0).
//       "lap": true thì hết điểm cuối quay lại điểm đầu. "lechPha": lúc bấm Chạy vật đang ở giây thứ mấy.
//       Vật luôn đặt sát mặt sân. Vật thể ghi "physicsOptions": "fixed" để chặn robot và siêu âm thấy được.
//
//   "chuyenDongTheoXe": true
//       Vật đứng ở điểm đầu cho tới khi robot bắt đầu lăn bánh, rồi mới chạy (bài chạy theo đồ thị).
//
//   "sieuAmThayHop": true
//       Vỏ mô hình (xe hơi, quái vật) cong nên sóng siêu âm dội đi hướng khác và cảm biến không thấy gì. Bật
//       trường này thì siêu âm thấy hộp bao của mọi mô hình trong "vatThe". Vật trong "chuyenDong" luôn như vậy.
//
//   "ketThucSauGiay": 24
//       Lượt chạy tự kết thúc và được chấm sau chừng đó giây, dù chương trình còn chạy (bài bám đuôi).
//
//   "den": [ { "vatThe": [0, 1], "vung": "quaDuong1", "xanhLuc": 5 } ]
//       Các vật thể đó màu đỏ, tới giây "xanhLuc" thì chuyển xanh lá. "xanhLuc": [3, 9] là chọn ngẫu nhiên.
//       Robot vào vùng `vung` khi đèn còn đỏ là vượt đèn đỏ.
//
// Điều kiện chấm thêm:
//   { "loai": "khongVuotDenDo" }
//   { "loai": "giuKhoangCach", "vatThe": 0, "tu": 12, "den": 30, "tuGiay": 3, "phanTram": 90 }
//       Khe hở giữa mũi robot và đuôi vật thể nằm trong khoảng tu…den (cm) ít nhất phanTram % thời gian,
//       tính từ giây tuGiay.
//   { "loai": "baoSatVat", "vatThe": 0, "saiSo": 6, "phanTram": 90 }
//       Tính theo chiều y, tâm robot cách vật thể không quá saiSo (cm) trong ít nhất phanTram % thời gian
//       vật thể đi hết lượt của nó (kể từ lúc robot lăn bánh).
//       "quanh", "quanhEn": tên vật trong lời chấm (mặc định "đồ thị", "the graph").
//   { "loai": "duoiKip", "khe": 12 }
//       Trong lượt chạy có lúc khe hở giữa mũi robot và vật chuyển động đầu tiên không quá `khe` cm.
//   { "loai": "vatTheNhacCao", "vatThe": 0, "cao": 2 }
//       Trong lượt chạy có lúc vật thể được nhấc lên khỏi chỗ cũ ít nhất chừng đó cm.
//       Thêm "toiDa": 7.5 thì nâng cao hơn số đó cũng không đạt.

(function() {
  let w = SRA.world;
  if (!w || w.daGanChuyenDong) return;
  w.daGanChuyenDong = true;

  const MUI_XE = 15.5;          // cm: từ trục bánh tới tấm cản trước của xe
  const DO = '#D92C2C', XANH = '#28A745';
  let dongHo = 0;               // giây: đồng hồ của vật chuyển động (chạy cả khi robot đứng chờ, để quan sát)
  let den = [], vuotDo = [];
  let mauKhe = [];              // [giây, khe hở] ghi mỗi khung hình
  let dem = 0;
  let yDau = null, daLan = false, baoSat = {};     // bài chạy theo đồ thị
  let doCao = {};               // vật thể thứ i: [độ cao lúc đầu, độ cao lớn nhất]

  // Trường của phiên bản sân đang dùng, không có thì lấy của bài
  function truong(ten) {
    let bai = SRA.bai;
    if (!bai) return null;
    let bt = (SRA.soBienThe != null && bai.bienThe) ? bai.bienThe[SRA.soBienThe] : null;
    return bt && bt[ten] !== undefined ? bt[ten] : bai[ten];
  }

  // Vị trí [x, y, góc] của vật ở giây t
  function viTri(c, t) {
    let d = c.diem, cuoi = d[d.length - 1][0];
    t = c.lap ? (t + (c.lechPha || 0)) % cuoi : Math.min(t, cuoi);
    let i = 1;
    while (i < d.length - 1 && d[i][0] < t) i++;
    let a = d[i - 1], b = d[i], p = b[0] > a[0] ? Math.max(0, Math.min(1, (t - a[0]) / (b[0] - a[0]))) : 1;
    let ga = a[3] || 0, gb = b[3] || 0;
    return [a[1] + p * (b[1] - a[1]), a[2] + p * (b[2] - a[2]), ga + p * (gb - ga)];
  }

  // Siêu âm bỏ qua vỏ mô hình, chỉ thấy hộp bao (hộp này cũng là khối va chạm)
  function chiThayHop(m) {
    if (!m || m.sraChiThayHop) return;
    m.sraChiThayHop = true;
    if (!m.getChildMeshes(false).length) return;       // hộp thường: siêu âm thấy sẵn, đừng làm ẩn
    m.visibility = 0.001;       // hộp bao của GEARS ẩn hẳn (0) thì tia của cảm biến bỏ qua
    m.getChildMeshes(false).forEach(function(x) {
      x.ultrasonicDetection = x.laserDetection = 'invisible';
      if (x.material && x.material.metallic != null) x.material.metallic = 0;     // sân không có ảnh môi trường nên kim loại bị tối đen
    });
  }

  function datVat(t) {
    for (let c of (truong('chuyenDong') || [])) {
      let m = SRA.meshVatTheBai(c.vatThe);
      if (!m) continue;
      chiThayHop(m);
      let v = viTri(c, t);
      m.position.set(v[0], m.getBoundingInfo().boundingBox.extendSize.y, v[1]);
      m.rotationQuaternion = BABYLON.Quaternion.FromEulerAngles(0, v[2] * Math.PI / 180, 0);
      m.computeWorldMatrix(true);
    }
  }

  function toMau(d) {
    for (let i of [].concat(d.vatThe)) {
      let m = SRA.meshVatTheBai(i);
      if (!m) continue;
      m.material = babylon.getMaterial(babylon.scene, d.xanh ? XANH : DO);
      if (m.origMaterial) m.origMaterial = m.material;     // cảm biến màu đọc vật liệu gốc này
    }
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    dongHo = 0;
    vuotDo = [];
    mauKhe = [];
    doCao = {};
    yDau = null;
    daLan = false;
    baoSat = {};
    den = (truong('den') || []).map(function(d) {
      let x = d.xanhLuc;
      return { vatThe: d.vatThe, vung: d.vung, luc: Array.isArray(x) ? x[0] + Math.random() * (x[1] - x[0]) : x, xanh: false };
    });
    den.forEach(toMau);
    datVat(0);
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (!SRA.bai) return kq;
    if (SRA.bai.sieuAmThayHop) (SRA.baiHienTai().vatThe || []).forEach((v, i) => { if (v.type == 'model') chiThayHop(SRA.meshVatTheBai(i)); });
    let cd = truong('chuyenDong');
    if (cd) {
      let theoXe = SRA.bai.chuyenDongTheoXe && w.trangThai == 'dang-chay' && robot.body;
      if (theoXe && !daLan) {
        let y = w.viTriRobot().y;
        if (yDau == null) yDau = y;
        daLan = Math.abs(y - yDau) > 0.4;
      }
      if (!SRA.bai.chuyenDongTheoXe || daLan) dongHo += delta / 1000;
      // Trước khi bấm Chạy: vật đi lặp vẫn tuần tra cho học sinh quan sát, vật đi một lượt đứng ở điểm đầu
      if (w.trangThai != 'san-sang' || cd.every((c) => c.lap)) datVat(dongHo); else datVat(0);
    }
    if (w.trangThai != 'dang-chay' || !robot.body) return kq;
    let luot = w.luot, vt = w.viTriRobot(), vung = SRA.baiHienTai().vung || {};

    for (let d of den) {
      if (!d.xanh && luot.t >= d.luc) {
        d.xanh = true;
        toMau(d);
      }
      let v = vung[d.vung];
      if (!d.xanh && v && !vuotDo.includes(d.vung) && SRA.trongVung(v, vt.x, vt.y)) vuotDo.push(d.vung);
    }

    if (daLan) {
      let y = vt.y;
      cd.forEach(function(c) {
        let het = c.diem[c.diem.length - 1][0];
        if (dongHo > het) return;
        (baoSat[c.vatThe] = baoSat[c.vatThe] || []).push([Math.abs(viTri(c, dongHo)[1] - y), delta / 1000 / het]);
      });
    }

    if (cd) {
      let m = SRA.meshVatTheBai(cd[0].vatThe);
      if (m) {
        let kc = Math.hypot(m.position.x - vt.x, m.position.z - vt.y) - MUI_XE - m.getBoundingInfo().boundingBox.extendSize.z;
        mauKhe.push([luot.t, kc, delta]);
        if (++dem % 6 == 0 && SRA.bai.hienKhe && SRA.giaoDien) {
          SRA.giaoDien.hienTrangThai(sraT('Khe hở với xe trước: ', 'Gap to the car ahead: ') + Math.max(0, Math.round(kc)) + ' cm', 'dang-chay');
        }
      }
    }

    for (let s of (SRA.bai.sao || [])) for (let dk of (s.dieuKien || [])) {
      let p = dk.loai == 'vatTheNhacCao' && SRA.viTriVatThe(dk.vatThe);
      if (!p) continue;
      let c = doCao[dk.vatThe] = doCao[dk.vatThe] || [p.z, p.z];
      if (luot.t < 0.8) c[0] = c[1] = Math.min(c[0], p.z);      // vật có bản lề còn rơi xuống chỗ tựa: lấy độ cao thấp nhất làm mốc
      else c[1] = Math.max(c[1], p.z);
    }

    let het = truong('ketThucSauGiay');
    if (het && luot.t >= het) {
      skulpt.hardInterrupt = true;
      simPanel.setRunIcon('run');
      if (robot.leftWheel) robot.leftWheel.stop();
      if (robot.rightWheel) robot.rightWheel.stop();
      w.ketThuc(false);
    }
    return kq;
  };

  SRA.luat.khongVuotDenDo = {
    moTa: function() { return sraT('Không vượt đèn đỏ', 'Do not run a red light'); },
    kiemTra: function() {
      let dat = vuotDo.length == 0;
      return { dat: dat, lyDo: dat ? sraT('Robot không vượt đèn đỏ.', 'The robot never ran a red light.')
        : sraT('Robot đã đi tiếp khi đèn còn đỏ (' + vuotDo.length + ' lần).', 'The robot drove on while the light was red (' + vuotDo.length + ' times).') };
    }
  };

  SRA.luat.giuKhoangCach = {
    moTa: function(dk) {
      return sraT('Giữ khe hở từ ' + dk.tu + ' đến ' + dk.den + ' cm trong ít nhất ' + dk.phanTram + ' % thời gian',
        'Keep the gap between ' + dk.tu + ' and ' + dk.den + ' cm for at least ' + dk.phanTram + ' % of the time');
    },
    kiemTra: function(dk) {
      let ds = mauKhe.filter((m) => m[0] >= (dk.tuGiay || 0));
      let tong = ds.reduce((s, m) => s + m[2], 0);
      let trong = ds.filter((m) => m[1] >= dk.tu && m[1] <= dk.den).reduce((s, m) => s + m[2], 0);
      let pt = tong ? Math.floor(100 * trong / tong) : 0;
      let be = Math.round(Math.min(...ds.map((m) => m[1]), 999)), lon = Math.round(Math.max(...ds.map((m) => m[1]), 0));
      SRA.kheCuoi = { pt: pt, be: be, lon: lon };     // để kiểm thử tự động đọc được
      return { dat: tong > 0 && pt >= dk.phanTram,
        lyDo: sraT('Khe hở nằm trong ' + dk.tu + ' đến ' + dk.den + ' cm ' + pt + ' % thời gian, nhỏ nhất ' + be + ' cm, lớn nhất ' + lon + ' cm.',
          'The gap was within ' + dk.tu + ' to ' + dk.den + ' cm for ' + pt + ' % of the time, smallest ' + be + ' cm, largest ' + lon + ' cm.') };
    }
  };

  SRA.luat.duoiKip = {
    moTa: function(dk) { return dk.moTa || sraT('Đuổi kịp xe trước (khe hở không quá ' + dk.khe + ' cm)', 'Catch the car ahead (gap at most ' + dk.khe + ' cm)'); },
    kiemTra: function(dk) {
      let be = Math.max(0, Math.round(Math.min(...mauKhe.map((m) => m[1]), 999)));
      return { dat: be <= dk.khe, lyDo: sraT('Khe hở nhỏ nhất với xe trước là ' + be + ' cm (cần không quá ' + dk.khe + ' cm).', 'The smallest gap to the car ahead was ' + be + ' cm (needs at most ' + dk.khe + ' cm).') };
    }
  };

  SRA.luat.baoSatVat = {
    moTa: function(dk) {
      return sraT('Bám sát đồ thị (lệch không quá ' + dk.saiSo + ' cm) ít nhất ' + dk.phanTram + ' % thời gian', 'Stay on the graph (within ' + dk.saiSo + ' cm) at least ' + dk.phanTram + ' % of the time');
    },
    kiemTra: function(dk) {
      let ds = baoSat[dk.vatThe] || [];
      let pt = Math.floor(100 * ds.filter((m) => m[0] <= dk.saiSo).reduce((s, m) => s + m[1], 0) + 0.5);
      return { dat: pt >= dk.phanTram, lyDo: sraT('Robot nằm trong khoảng ' + dk.saiSo + ' cm quanh ' + (dk.quanh || 'đồ thị') + ' ' + pt + ' % thời gian (cần ' + dk.phanTram + ' %).', 'The robot was within ' + dk.saiSo + ' cm of ' + (dk.quanhEn || 'the graph') + ' for ' + pt + ' % of the time (needs ' + dk.phanTram + ' %).') };
    }
  };

  SRA.luat.vatTheNhacCao = {
    moTa: function(dk) {
      if (dk.moTa) return dk.moTa;
      return sraT('Nhấc vật lên khỏi sàn ít nhất ' + dk.cao + ' cm', 'Lift the object at least ' + dk.cao + ' cm off the floor') +
        (dk.toiDa ? sraT(', nhiều nhất ' + dk.toiDa + ' cm', ', at most ' + dk.toiDa + ' cm') : '');
    },
    kiemTra: function(dk) {
      let c = doCao[dk.vatThe], cao = c ? Math.round((c[1] - c[0]) * 10) / 10 : 0;
      let can = dk.toiDa ? sraT('cần từ ' + dk.cao + ' đến ' + dk.toiDa + ' cm', 'needs ' + dk.cao + ' to ' + dk.toiDa + ' cm') : sraT('cần ' + dk.cao + ' cm', 'needs ' + dk.cao + ' cm');
      return { dat: cao >= dk.cao && !(dk.toiDa && cao > dk.toiDa),
        lyDo: sraT('Vật được nhấc cao nhất ' + String(cao).replace('.', ',') + ' cm (' + can + ').', 'The object was lifted ' + cao + ' cm at most (' + can + ').') };
    }
  };
})();
