// Sân Robot Ảo – vòng bánh, ánh sáng phòng, camera tìm màu, đèn báo (mã Morse), công tắc ở đầu cánh tay.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// SRA.docAo(tên, tham số): số đo mà các khối của khoi-tin-hieu.js đọc lúc chạy.
//
// Trường thêm trong tệp bài (mỗi phiên bản sân ghi đè được):
//   "denPhong": [[0, 8], [20, 27]]
//       Các khoảng giây đèn phòng SÁNG, tính từ lúc bấm Chạy; ngoài các khoảng đó phòng tối. Cả sân sáng tối theo.
//
// Điều kiện chấm thêm:
//   { "loai": "nghiKhiDenSang", "giay": 1.5 }
//       Bánh xe không lăn liên tục quá `giay` giây trong lúc đèn phòng sáng (chừa thời gian làm nốt việc dở).
//   { "loai": "tinMorse", "tin": "SOS" }
//       Các lần khối "sáng đèn báo" ghép lại đọc ra đúng tin này. Đơn vị là nháy ngắn nhất; dài từ 2 đơn vị là "tè",
//       nghỉ từ 2 đơn vị là hết một chữ. Nghỉ dưới nửa đơn vị thì hai nháy dính làm một, như mắt người thấy.
//   { "loai": "nhipMorse" }
//       Đúng nhịp chuẩn: tè dài gấp 3 tích, nghỉ trong chữ 1 đơn vị, nghỉ giữa hai chữ 3 đơn vị (sai số khoảng 25 %).
//   { "loai": "batDenBangTay", "vatThe": [0, 1, 2] }
//       Công tắc ở đầu cánh tay đã nhấn vào từng vật. Vật được nhấn thì sáng lên màu vàng.
//   { "loai": "khongEpCongTac", "giay": 0.6 }
//       Khi công tắc đã bị nhấn, động cơ tay không đẩy lên tiếp quá `giay` giây.

(function() {
  let w = SRA.world;
  if (!w || SRA.docAo) return;

  function truong(ten) {
    let bai = SRA.bai;
    if (!bai) return null;
    let bt = (SRA.soBienThe != null && bai.bienThe) ? bai.bienThe[SRA.soBienThe] : null;
    return bt && bt[ten] !== undefined ? bt[ten] : bai[ten];
  }
  let dangChay = () => w.trangThai == 'dang-chay' && robot.body;
  function dungBai(loai) {
    let bai = SRA.bai || {};
    return (bai.mucTieu || []).concat(...(bai.sao || []).map((s) => s.dieuKien || [])).filter((dk) => dk.loai == loai);
  }

  // ---------- Vòng bánh ----------
  let banh0 = [0, 0];
  function vongBanh(ben) {
    let i = ben == 'PHAI' ? 1 : 0, b = i ? robot.rightWheel : robot.leftWheel;
    return b ? (b.position - banh0[i]) / 360 : 0;
  }
  SRA.soDo.them({ id: 'vongTrai', ten: sraT('Bánh trái đã lăn', 'Left wheel turns'), doc: () => vongBanh('TRAI'), donVi: sraT('vòng', 'turns'), soLe: 2, nhom: sraT('Động cơ', 'Motors') });
  SRA.soDo.them({ id: 'vongPhai', ten: sraT('Bánh phải đã lăn', 'Right wheel turns'), doc: () => vongBanh('PHAI'), donVi: sraT('vòng', 'turns'), soLe: 2, nhom: sraT('Động cơ', 'Motors') });

  // ---------- Ánh sáng phòng ----------
  const SANG = 86, TOI = 5, DOI_DEN = 0.15;      // %, %, giây để đèn sáng hẳn hoặc tắt hẳn
  let mucSang = 1, denGoc = null, dongHo = 0, lanKhiSang = 0, lanKhiSangMax = 0;
  function denDangSang() {
    let ds = truong('denPhong');
    return !ds || w.trangThai != 'dang-chay' || ds.some((k) => dongHo >= k[0] && dongHo < k[1]);
  }
  function chinhDen(giay) {
    let co = !!truong('denPhong');
    if (!co && !denGoc) return;
    let dich = denDangSang() ? 1 : 0;
    mucSang = dich > mucSang ? Math.min(dich, mucSang + giay / DOI_DEN) : Math.max(dich, mucSang - giay / DOI_DEN);
    if (!denGoc || denGoc.scene != babylon.scene) denGoc = { scene: babylon.scene, ds: babylon.scene.lights.map((l) => [l, l.intensity]) };
    denGoc.ds.forEach((d) => { d[0].intensity = d[1] * (0.22 + 0.78 * mucSang); });
  }
  let sangPhong = () => Math.round(TOI + (SANG - TOI) * mucSang + (Math.random() - 0.5) * 4);
  SRA.soDo.them({ id: 'sangPhong', ten: sraT('Độ sáng phòng', 'Room brightness'), doc: sangPhong, donVi: '%', soLe: 0, nhom: sraT('Cảm biến', 'Sensors') });

  // ---------- Camera tìm màu ----------
  // Khoảng sắc độ (độ trên vòng màu) của từng màu. Bỏ qua điểm nhạt hoặc quá tối.
  const SAC = { GREEN: [85, 165], RED: [345, 375], BLUE: [195, 255], YELLOW: [42, 68] };
  const KHONG_THAY = 100;
  let anhCuoi = { luc: -1 };
  function cameraLech(mau) {
    let cam = (robot.components || []).find((c) => c.type == 'CameraSensor'), sac = SAC[mau];
    if (!cam || !sac) return KHONG_THAY;
    let bay = performance.now();
    if (anhCuoi.cam == cam && anhCuoi.mau == mau && bay - anhCuoi.luc < 30) return anhCuoi.gt;
    cam.captureImage();
    let n = cam.options.sensorResolution, tong = 0, dem = 0;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      let [r, g, b] = cam.rgbArray[y][x], mx = Math.max(r, g, b), d = mx - Math.min(r, g, b);
      if (mx < 45 || d < 0.45 * mx) continue;
      let h = 60 * (mx == r ? (g - b) / d : mx == g ? (b - r) / d + 2 : (r - g) / d + 4);
      if (h < 0) h += 360;
      if ((h >= sac[0] && h <= sac[1]) || (h + 360 >= sac[0] && h + 360 <= sac[1])) { tong += x; dem++; }
    }
    let gt = dem < 8 ? KHONG_THAY : Math.round((tong / dem / (n - 1) * 100 - 50) * 10) / 10;
    anhCuoi = { luc: bay, cam: cam, mau: mau, gt: gt };
    return gt;
  }
  ['GREEN', 'RED'].forEach(function(m, i) {
    SRA.soDo.them({ id: i ? 'cameraDo' : 'cameraXanhLa', ten: i ? sraT('Màu đỏ trong ảnh', 'Red in the picture') : sraT('Màu xanh lá trong ảnh', 'Green in the picture'),
      doc: function() { let v = cameraLech(m); return v == KHONG_THAY ? sraT('không thấy', 'not seen') : v; }, soLe: 0, nhom: sraT('Cảm biến', 'Sensors') });
  });

  // ---------- Đèn báo ----------
  const CHU = { '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E', '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J', '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O', '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T', '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y', '--..': 'Z' };
  let nhay = [], bongDen = null, tieng = null;       // nhay: [lúc bật, lúc tắt] giây theo đồng hồ của trình duyệt
  function docMorse() {
    let ds = nhay.filter((n) => n[1] != null).map((n) => n.slice());
    if (!ds.length) return { tin: '', kiHieu: '', donVi: 0, ds: [] };
    let u = Math.min(...ds.map((n) => n[1] - n[0]).filter((x) => x > 0.03), 9);
    let gop = [ds[0]];
    for (let n of ds.slice(1)) {
      let cuoi = gop[gop.length - 1];
      if (n[0] - cuoi[1] < 0.5 * u) cuoi[1] = n[1]; else gop.push(n);
    }
    u = Math.min(...gop.map((n) => n[1] - n[0]));
    let chu = [''];
    gop.forEach(function(n, i) {
      if (i && n[0] - gop[i - 1][1] >= 2 * u) chu.push('');
      chu[chu.length - 1] += n[1] - n[0] >= 2 * u ? '-' : '.';
    });
    return { tin: chu.map((c) => CHU[c] || '?').join(''), kiHieu: chu.join(' ').replace(/\./g, '•').replace(/-/g, '−'), donVi: u, ds: gop };
  }
  function vatDen() {
    if (!bongDen || bongDen.sceneCu != babylon.scene || bongDen.isDisposed()) {
      bongDen = BABYLON.MeshBuilder.CreateSphere('sraDenBao', { diameter: 3 }, babylon.scene);
      bongDen.sceneCu = babylon.scene;
      bongDen.isPickable = false; bongDen.sraXe = true;
      let m = bongDen.material = new BABYLON.StandardMaterial('sraDenBao', babylon.scene);
      m.disableLighting = true;
    }
    return bongDen;
  }
  function veDen(sang) {
    if (!dungBai('tinMorse').length && !sang && !bongDen) return;
    if (!robot.body) return;
    let b = vatDen(), p = robot.body.absolutePosition;
    b.position.set(p.x, 13, p.z);
    b.material.emissiveColor = sang ? new BABYLON.Color3(1, 0.93, 0.35) : new BABYLON.Color3(0.32, 0.33, 0.36);
    b.scaling.setAll(sang ? 1.9 : 1);
  }
  function keu(bat) {
    try {
      if (bat) {
        let ctx = keu.ctx = keu.ctx || new (window.AudioContext || window.webkitAudioContext)();
        let am = ctx.createGain();
        am.gain.value = 0.15; am.connect(ctx.destination);
        tieng = ctx.createOscillator();
        tieng.frequency.value = 700; tieng.connect(am); tieng.start();
      } else if (tieng) { tieng.stop(); tieng = null; }
    } catch (e) { tieng = null; }
  }
  let denSang = false;
  function den(bat) {
    let t = performance.now() / 1000;
    if (bat && !denSang) nhay.push([t, null]);
    else if (!bat && denSang) nhay[nhay.length - 1][1] = t;
    if (bat != denSang) keu(bat);
    denSang = bat;
    if (!bat && SRA.giaoDien) SRA.giaoDien.hienTrangThai(sraT('Đèn báo: ', 'Lamp: ') + docMorse().kiHieu, 'dang-chay');
    return 0;
  }
  SRA.morse = docMorse;

  // ---------- Đọc từ Python ----------
  SRA.docAo = function(ten, thamSo) {
    if (ten == 'vongBanh') return Math.round(vongBanh(thamSo) * 1000) / 1000;
    if (ten == 'sangPhong') return sangPhong();
    if (ten == 'cameraLech') return cameraLech(thamSo);
    if (ten == 'den') return den(!!Number(thamSo));
    return 0;
  };

  // ---------- Công tắc ở đầu cánh tay ----------
  let daBat = new Set(), ep = 0, epMax = 0;
  function xetCongTac(giay) {
    let ct = (robot.components || []).find((c) => c.type == 'TouchSensor' && 'vatCham' in c);
    let tay = (robot.sraTacDong || []).find((t) => t.sraLoai == 'tay');
    if (!ct || !tay) return;
    ep = ct.pressed && tay._speed_sp > 0 ? ep + giay : 0;
    epMax = Math.max(epMax, ep);
    if (!ct.vatCham) return;
    for (let dk of dungBai('batDenBangTay')) for (let i of [].concat(dk.vatThe)) {
      let m = !daBat.has(i) && SRA.meshVatTheBai(i);
      if (m !== ct.vatCham) continue;
      daBat.add(i);
      babylon.setMaterial(m, babylon.getMaterial(babylon.scene, '#FDE047'));
      if (SRA.giaoDien) SRA.giaoDien.hienTrangThai(sraT('Tách! Đèn ' + daBat.size + ' đã sáng.', 'Click! Light ' + daBat.size + ' is on.'), 'dang-chay');
    }
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    banh0 = [robot.leftWheel, robot.rightWheel].map((b) => b ? b.position : 0);
    dongHo = lanKhiSang = lanKhiSangMax = ep = epMax = 0;
    nhay = [];
    if (denSang) keu(false);
    denSang = false;
    daBat = new Set();
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (!SRA.bai) return kq;
    let giay = delta / 1000;
    if (dangChay()) dongHo += giay;
    chinhDen(giay);
    if (!dangChay() && denSang) { keu(false); denSang = false; }
    veDen(denSang);
    if (!dangChay()) {
      if (w.trangThai == 'san-sang') banh0 = [robot.leftWheel, robot.rightWheel].map((b) => b ? b.position : 0);
      return kq;
    }
    let lan = [robot.leftWheel, robot.rightWheel].some((b) => b && Math.abs(b.speed) > 20);
    lanKhiSang = truong('denPhong') && denDangSang() && lan ? lanKhiSang + giay : 0;
    lanKhiSangMax = Math.max(lanKhiSangMax, lanKhiSang);
    xetCongTac(giay);
    return kq;
  };

  // ---------- Điều kiện chấm ----------
  Object.assign(SRA.TEN_KHOI, {
    sra_vong_banh: sraT('"số vòng bánh đã lăn"', '"wheel turns"'), sra_sang_phong: sraT('"độ sáng phòng"', '"room brightness"'),
    sra_camera_lech: sraT('"camera: vị trí ngang của màu"', '"camera: sideways position"'), sra_nhay_den: sraT('"sáng đèn báo"', '"signal lamp"'),
  });
  let so1 = (x) => sraT(x.toFixed(1).replace('.', ','), x.toFixed(1));

  SRA.luat.nghiKhiDenSang = {
    moTa: (dk) => dk.moTa || sraT('Đứng yên khi đèn phòng sáng', 'Stand still while the room light is on'),
    kiemTra: function(dk) {
      let dat = lanKhiSangMax <= (dk.giay || 1.5);
      return { dat: dat, lyDo: dat ? sraT('Xe nghỉ mỗi khi đèn sáng.', 'The car rested whenever the light was on.') : sraT('Có lúc đèn đang sáng mà xe vẫn chạy ' + so1(lanKhiSangMax) + ' giây.', 'The car kept driving for ' + so1(lanKhiSangMax) + ' s while the light was on.') };
    }
  };

  SRA.luat.tinMorse = {
    moTa: (dk) => dk.moTa || sraT('Đèn báo phát đúng tin ', 'The lamp sends ') + dk.tin,
    kiemTra: function(dk) {
      let m = docMorse();
      if (!m.ds.length) return { dat: false, lyDo: sraT('Đèn báo chưa sáng lần nào.', 'The lamp never lit up.') };
      let dat = m.tin == dk.tin;
      return { dat: dat, lyDo: sraT('Người ở xa đọc được: ', 'From afar people read: ') + m.tin + '  (' + m.kiHieu + ').' };
    }
  };

  SRA.luat.nhipMorse = {
    moTa: (dk) => dk.moTa || sraT('Đúng nhịp: tè dài gấp 3 tích, nghỉ giữa hai chữ gấp 3 nghỉ trong chữ', 'Right rhythm: dash = 3 dots, letter gap = 3 dots'),
    kiemTra: function() {
      let m = docMorse(), u = m.donVi, sai = null;
      if (m.ds.length < 2) return { dat: false, lyDo: sraT('Chưa đủ tín hiệu để đo nhịp.', 'Not enough signals to measure the rhythm.') };
      m.ds.forEach(function(n, i) {
        let d = (n[1] - n[0]) / u, g = i ? (n[0] - m.ds[i - 1][1]) / u : 1;
        if (d >= 1.5 && (d < 2.3 || d > 3.8)) sai = sai || sraT('Một nháy dài bằng ' + so1(d) + ' nháy ngắn, cần khoảng 3.', 'One dash lasted ' + so1(d) + ' dots, should be about 3.');
        if (g < 0.6 || (g > 1.6 && g < 2.3) || g > 3.8) sai = sai || sraT('Một khoảng nghỉ dài ' + so1(g) + ' đơn vị, cần 1 (trong chữ) hoặc 3 (giữa hai chữ).', 'One gap lasted ' + so1(g) + ' units, should be 1 (inside a letter) or 3 (between letters).');
      });
      return { dat: !sai, lyDo: sai || sraT('Nhịp đúng chuẩn, một đơn vị là ' + so1(u) + ' giây.', 'Good rhythm, one unit is ' + so1(u) + ' s.') };
    }
  };

  SRA.luat.batDenBangTay = {
    moTa: (dk) => dk.moTa || sraT('Bật đủ ' + [].concat(dk.vatThe).length + ' đèn bằng công tắc ở đầu tay', 'Switch on all ' + [].concat(dk.vatThe).length + ' lights with the arm'),
    kiemTra: function(dk) {
      let ds = [].concat(dk.vatThe), n = ds.filter((i) => daBat.has(i)).length;
      return { dat: n == ds.length, lyDo: sraT('Đã bật ' + n + '/' + ds.length + ' đèn.', n + '/' + ds.length + ' lights are on.') };
    }
  };

  SRA.luat.khongEpCongTac = {
    moTa: (dk) => dk.moTa || sraT('Chạm công tắc thì tay dừng ngay, không đẩy tiếp', 'The arm stops as soon as the switch is pressed'),
    kiemTra: function(dk) {
      let dat = epMax <= (dk.giay || 0.6);
      return { dat: dat, lyDo: dat ? sraT('Tay dừng ngay khi công tắc bị nhấn.', 'The arm stopped as soon as the switch was pressed.') : sraT('Công tắc đã bị nhấn mà động cơ tay còn đẩy thêm ' + so1(epMax) + ' giây.', 'The motor kept pushing for ' + so1(epMax) + ' s after the switch was pressed.') };
    }
  };
})();
