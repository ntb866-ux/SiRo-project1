// Sân Robot Ảo – nút trên xe bấm được lúc chương trình đang chạy, người giúp dời vật cản, la bàn.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Nút trên xe: khối "nút trên xe đang được bấm?" đọc nút giữa của bộ điều khiển. Trong lúc chạy, học sinh
// bấm nút tròn hiện trên sân (hoặc bấm thẳng vào chiếc xe). Mỗi lần bấm giữ ít nhất 0,3 giây mô phỏng để
// chương trình kịp đọc, giữ chuột lâu hơn thì nút cũng bị nhấn lâu hơn.
//
// Trường thêm trong tệp bài (mỗi phiên bản sân ghi đè "nguoiGiup" được):
//
//   "nutBam": true
//       Luôn hiện nút tròn. Bài không ghi trường này thì nút chỉ hiện khi chương trình có khối đọc nút.
//
//   "nguoiGiup": [0, 1]
//       Số thứ tự các vật thể ("vatThe") mà người đứng cạnh sân sẽ nhấc đi giúp. Bấm nút khi xe ĐANG ĐỨNG
//       YÊN và vật ở trước mũi xe không quá 45 cm (tính từ trục bánh) thì vật gần nhất được nhấc lên và mang đi.
//
//   "laBan": true
//       Con quay đọc hướng tuyệt đối như la bàn: 0° là hướng lên trên của sân (bắc), 90° bên phải (đông),
//       −90° bên trái (tây), dù xe xuất phát theo hướng nào. Khối "đặt lại góc quay về 0" không có tác dụng.
//
// Điều kiện chấm thêm:
//   { "loai": "nguoiGiupDoiHet" }
//       Mọi vật trong "nguoiGiup" đã được người dời đi.
//   { "loai": "soLanBamToiDa", "lan": 4 }
//   { "loai": "moiLanBamMotViec", "viec": ["nangTay", "chay", "dung", "haTay"] }
//       Xe đứng yên tới lần bấm đầu tiên; sau lần bấm thứ k (và trước lần kế tiếp) chỉ làm đúng việc thứ k:
//       nangTay / haTay (cánh tay lên / xuống ít nhất 20°, xe không đi), chay (xe đi ít nhất 10 cm, tay giữ
//       nguyên), dung (xe đứng lại, tay giữ nguyên).
//
// Kiểm thử tự động đặt SRA.nutBam.kichBan để máy bấm hộ, mỗi bước là một lần bấm:
//   [{ "dungYen": 1 }, { "vung": "dich" }, { "giay": 3 }]  xe đứng yên đủ giây kể từ lần bấm trước, xe vào
//   vùng, hoặc đủ giây kể từ lần bấm trước. "lapLai": true ở bước cuối thì làm lại bước đó mãi.

(function() {
  let w = SRA.world;
  if (!w || SRA.nutBam) return;

  const GIU_IT_NHAT = 0.3;      // giây
  const TAM_VOI = 45;           // cm
  const KHOI_NUT = ['sra_nut_bam', 'button_state', 'wait_until_button'];
  const TOC_DO_NHAC = 70, CAO_NHAC = 60;     // cm/giây, cm

  let NB = SRA.nutBam = { kichBan: null, lanBam: [] };
  let dangGiu = false, giu = 0;              // chuột đang giữ nút; số giây còn phải giữ
  let dongHo = 0, tLanTruoc = 0, tDungYen = 0, buoc = 0;
  let daDoi = new Set(), dangNhac = [];
  let doan = [], viTriCu = null;             // số liệu từng đoạn giữa hai lần bấm

  function truong(ten) {
    let bai = SRA.bai;
    if (!bai) return null;
    let bt = (SRA.soBienThe != null && bai.bienThe) ? bai.bienThe[SRA.soBienThe] : null;
    return bt && bt[ten] !== undefined ? bt[ten] : bai[ten];
  }
  let dangChay = () => w.trangThai == 'dang-chay' && robot.body;

  function dungYen() {
    return [robot.leftWheel, robot.rightWheel].every((b) => !b || Math.abs(b.speed) < 5);
  }
  function gocTay() {
    let c = (robot.components || []).find((c) => c.sraLoai == 'tay' || c.sraLoai == 'truot');
    return c ? c.position : 0;
  }

  // ---------- Nút tròn trên sân ----------
  let nut = document.createElement('button');
  nut.type = 'button';
  nut.className = 'sra-nut-tren-xe';
  nut.hidden = true;
  nut.innerHTML = '<span class="mat"></span><span class="chu"></span>';
  nut.querySelector('.chu').textContent = sraT('Bấm nút', 'Press');
  nut.title = sraT('Bấm nút trên xe', 'Press the button on the car');
  let cha = document.getElementById('simPanel');
  if (cha) cha.appendChild(nut);

  function hienNut() {
    let co = !!(SRA.bai && SRA.bai.nutBam);
    if (!co && typeof blockly != 'undefined' && blockly.workspace) co = blockly.workspace.getAllBlocks(false).some((b) => KHOI_NUT.includes(b.type));
    nut.hidden = !co;
    nut.disabled = !dangChay();
  }

  function datTrangThai(nhan) {
    robot.setHubButton('enter', nhan);
    nut.classList.toggle('nhan', nhan);
  }

  // Một lần bấm: ghi lại, nhấn nút, gọi người giúp
  NB.bam = function() {
    if (!dangChay() || giu > 0) return;
    giu = GIU_IT_NHAT;
    datTrangThai(true);
    NB.lanBam.push(dongHo);
    doan.push(doanMoi());
    tLanTruoc = dongHo;
    if (truong('nguoiGiup')) doiVat();
  };
  function doanMoi() {
    let g = gocTay();
    return { di: 0, tayDau: g, tayCuoi: g, tayMin: g, tayMax: g, cuoiDungYen: true };
  }

  nut.addEventListener('pointerdown', function(e) { e.preventDefault(); dangGiu = true; NB.bam(); });
  nut.addEventListener('keydown', function(e) {
    if ((e.key == ' ' || e.key == 'Enter') && !e.repeat) { e.preventDefault(); dangGiu = true; NB.bam(); }
  });
  ['pointerup', 'pointercancel', 'blur', 'keyup'].forEach((s) => window.addEventListener(s, () => { dangGiu = false; }));

  // Bấm thẳng vào chiếc xe trên sân (chạm rồi thả, không kéo) cũng là bấm nút
  let cv = babylon.canvas, xuong = null;
  if (cv) {
    cv.addEventListener('pointerdown', (e) => { xuong = [e.clientX, e.clientY]; });
    cv.addEventListener('pointerup', function(e) {
      if (!xuong || nut.hidden || !dangChay() || Math.hypot(e.clientX - xuong[0], e.clientY - xuong[1]) > 6) return;
      let r = cv.getBoundingClientRect();
      let p = babylon.scene.pick((e.clientX - r.left), (e.clientY - r.top), (m) => m.isVisible && m.isEnabled());
      let v = p && p.hit && p.pickedPoint, xe = robot.body.absolutePosition;
      if (v && Math.hypot(v.x - xe.x, v.z - xe.z) < 14) NB.bam();
    });
  }

  // ---------- Người giúp dời vật cản ----------
  function bao(chu) { if (SRA.giaoDien) SRA.giaoDien.hienTrangThai(chu, 'dang-chay'); }

  function doiVat() {
    let vt = w.viTriRobot(), g = vt.goc * Math.PI / 180, gan = null;
    for (let i of truong('nguoiGiup')) {
      let m = !daDoi.has(i) && SRA.meshVatTheBai(i);
      if (!m) continue;
      let dx = m.position.x - vt.x, dy = m.position.z - vt.y, d = Math.hypot(dx, dy);
      let truoc = dx * Math.sin(g) + dy * Math.cos(g);
      if (d <= TAM_VOI && truoc > 0.7 * d && (!gan || d < gan.d)) gan = { i: i, m: m, d: d };
    }
    if (!gan) return bao(sraT('Người giúp không thấy vật cản nào trước mũi xe.', 'The helper sees no obstacle in front of the car.'));
    if (!dungYen()) return bao(sraT('Xe còn đang chạy nên người giúp chưa dám lại gần. Dừng hẳn rồi hãy nhờ.', 'The car is still moving, so the helper stays away. Stop first, then ask.'));
    daDoi.add(gan.i);
    if (gan.m.physicsImpostor) {
      gan.m.physicsImpostor.dispose();
      gan.m.physicsImpostor = null;
    }
    [gan.m].concat(gan.m.getChildMeshes(false)).forEach((x) => { x.laserDetection = x.ultrasonicDetection = 'invisible'; });
    dangNhac.push({ m: gan.m, con: CAO_NHAC });
    bao(sraT('Cảm ơn! Người giúp đã dời vật cản đi.', 'Thank you! The helper removed the obstacle.'));
  }

  // ---------- La bàn ----------
  function gocTuyetDoi() {
    for (let c of (robot.components || [])) {
      if (c.type != 'GyroSensor' || c.sraLaBan) continue;
      c.sraLaBan = true;
      // robot của GEARS nhớ góc thật và một số bù; xe lắp ráp cộng dồn từ 0 nên phải đặt lại theo hướng của xe
      c.reset = c.yawRotation
        ? function() { [c.yawRotation, c.pitchRotation, c.rollRotation, c.heading].forEach((r) => { r.rotationAdjustment = r.adjustment = 0; }); }
        : function() { c.goc = [0, SRA.hieuGoc(w.viTriRobot().goc, 0), 0]; };
      c.reset();
    }
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    dongHo = tLanTruoc = tDungYen = buoc = giu = 0;
    dangGiu = false;
    daDoi = new Set();
    dangNhac = [];
    viTriCu = null;
    NB.lanBam = [];
    doan = [doanMoi()];
    datTrangThai(false);
    hienNut();
    return kq;
  };

  function mayBam() {
    let kb = NB.kichBan, b = kb && kb[Math.min(buoc, kb.length - 1)];
    if (!b || (buoc >= kb.length && !b.lapLai) || giu > 0) return;
    let v = b.vung && (SRA.baiHienTai().vung || {})[b.vung], vt = w.viTriRobot();
    let toi = b.dungYen != null ? Math.min(tDungYen, dongHo - tLanTruoc) >= b.dungYen
      : v ? SRA.trongVung(v, vt.x, vt.y) : dongHo - tLanTruoc >= b.giay;
    if (toi) { buoc++; NB.bam(); }
  }

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (!SRA.bai) return kq;
    if (SRA.bai.laBan) gocTuyetDoi();
    let giay = delta / 1000;
    if (nut.disabled == !!dangChay()) hienNut();
    dangNhac = dangNhac.filter(function(c) {
      let d = Math.min(TOC_DO_NHAC * giay, c.con);
      c.m.position.y += d;
      c.con -= d;
      if (c.con > 0) return true;
      c.m.setEnabled(false);
      return false;
    });
    if (!dangChay()) {
      if (robot.getHubButtons().enter && nut.classList.contains('nhan')) datTrangThai(false);
      return kq;
    }
    dongHo += giay;
    tDungYen = dungYen() ? tDungYen + giay : 0;
    if (giu > 0) {
      giu = Math.max(0, giu - giay);
      if (giu == 0 && dangGiu) giu = 1e-3;     // chuột còn giữ thì nút còn bị nhấn
      if (giu == 0) datTrangThai(false);
    }
    let vt = w.viTriRobot(), d = doan[doan.length - 1], g = gocTay();
    if (viTriCu) d.di += Math.hypot(vt.x - viTriCu.x, vt.y - viTriCu.y);
    viTriCu = vt;
    d.tayCuoi = g; d.tayMin = Math.min(d.tayMin, g); d.tayMax = Math.max(d.tayMax, g);
    d.cuoiDungYen = tDungYen > 0;
    mayBam();
    return kq;
  };

  if (typeof blockly != 'undefined' && blockly.workspace) blockly.workspace.addChangeListener((e) => { if (!e.isUiEvent) hienNut(); });

  // ---------- Điều kiện chấm ----------
  SRA.TEN_KHOI.sra_nut_bam = sraT('"nút trên xe đang được bấm?"', '"button on the car pressed?"');

  SRA.luat.nguoiGiupDoiHet = {
    moTa: () => sraT('Mọi vật cản đều do người giúp dời đi', 'The helper removed every obstacle'),
    kiemTra: function() {
      let ds = truong('nguoiGiup') || [], n = ds.filter((i) => daDoi.has(i)).length;
      return { dat: n == ds.length, lyDo: sraT('Người giúp đã dời ' + n + '/' + ds.length + ' vật cản.', 'The helper removed ' + n + '/' + ds.length + ' obstacles.') };
    }
  };

  SRA.luat.soLanBamToiDa = {
    moTa: (dk) => sraT('Bấm nút tối đa ' + dk.lan + ' lần', 'Press the button at most ' + dk.lan + ' times'),
    kiemTra: function(dk) {
      let n = NB.lanBam.length;
      return { dat: n <= dk.lan, lyDo: sraT('Nút đã được bấm ' + n + ' lần.', 'The button was pressed ' + n + ' times.') };
    }
  };

  const VIEC = {
    nangTay: { ten: ['nâng tay', 'raise the arm'], dat: (d) => d.tayCuoi - d.tayDau >= 20 && d.di < 3 },
    haTay: { ten: ['hạ tay', 'lower the arm'], dat: (d) => d.tayCuoi - d.tayDau <= -20 && d.di < 3 },
    chay: { ten: ['chạy tới', 'drive forward'], dat: (d) => d.di >= 10 && d.tayMax - d.tayMin < 15 },
    dung: { ten: ['dừng', 'stop'], dat: (d) => d.cuoiDungYen && d.di < 12 && d.tayMax - d.tayMin < 15 },
  };
  let tenViec = (v) => sraT(VIEC[v].ten[0], VIEC[v].ten[1]);
  SRA.luat.moiLanBamMotViec = {
    moTa: (dk) => sraT('Mỗi lần bấm nút, xe làm đúng một việc: ', 'One action per press: ') + dk.viec.map(tenViec).join(', '),
    kiemTra: function(dk) {
      if (doan[0].di > 3 || Math.abs(doan[0].tayCuoi - doan[0].tayDau) > 10) return { dat: false, lyDo: sraT('Xe đã tự làm việc khi chưa ai bấm nút.', 'The car acted before anyone pressed the button.') };
      let n = doan.length - 1;
      for (let i = 0; i < dk.viec.length; i++) {
        if (i >= n) return { dat: false, lyDo: sraT('Nút mới được bấm ' + n + ' lần, cần ' + dk.viec.length + ' lần.', 'The button was pressed ' + n + ' times, needs ' + dk.viec.length + '.') };
        if (!VIEC[dk.viec[i]].dat(doan[i + 1])) return { dat: false, lyDo: sraT('Sau lần bấm thứ ' + (i + 1) + ', xe không làm đúng một việc "' + tenViec(dk.viec[i]) + '".', 'After press ' + (i + 1) + ' the car did not do just one action: "' + tenViec(dk.viec[i]) + '".') };
      }
      return { dat: n == dk.viec.length, lyDo: n == dk.viec.length ? sraT('Mỗi lần bấm, xe làm đúng một việc.', 'One action per press.') : sraT('Nút được bấm ' + n + ' lần, chỉ cần ' + dk.viec.length + ' lần.', 'The button was pressed ' + n + ' times, only ' + dk.viec.length + ' needed.') };
    }
  };
})();
