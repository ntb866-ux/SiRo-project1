// Sân Robot Ảo – xe lắp mô-đun: cảm biến lửa, quạt thổi, con lăn hút vật, máng thả hộp cứu thương.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Phần 1 là hình dạng của bốn thiết bị, linh-kien.js gọi khi lắp xe (chạy được cả trong node). Phần 2 là cách
// chúng hoạt động trong giả lập, chỉ dùng trong trình duyệt. Nguyên lí và số liệu:
//
//   Cảm biến lửa   Phototransistor hồng ngoại 760–1100 nm, góc nhìn 60°. Ngọn lửa phát sáng đều mọi hướng nên cường độ
//                  giảm theo bình phương khoảng cách: mức = 100·(d0/d)², cách d0 = 20 cm thì chạm mức 100 (bão hoà).
//                  Lệch khỏi trục góc θ thì nhân cos²(1,5·θ): lệch 30° còn một nửa, lệch 60° là không thấy.
//                  Vật chắn giữa cảm biến và ngọn lửa thì mức về 0. Hai ngọn lửa thì cộng lại.
//   Quạt           Luồng khí của cánh quạt Ø D = 5 cm: gió giữ nguyên tốc độ v0 trong khoảng 5·D, sau đó yếu dần tỉ lệ
//                  nghịch với khoảng cách; ngang luồng thì giảm theo đường cong hình chuông, luồng loe ra dần. Gió tới
//                  ngọn lửa mạnh hơn V_TAT liên tục T_TAT giây thì lửa tắt (hai số này là số giả định cho nến nhỏ).
//   Con lăn        Hai con lăn mút xốp Ø 3,2 cm trục đứng, quay ngược chiều, treo trên tay lò xo. Vật chen vào khe thì hai tay
//                  dạt ra, lò xo ép lại F = F0 + k·x, mặt con lăn kéo vật bằng ma sát tối đa μ·F tới khi vật tựa vào cữ chặn phía sau.
//                  Con lăn đứng yên thì vật bị kẹp giữ lại, nhấc lên theo thanh trượt được.
//   Máng thả       Ống đứng chứa 4 hộp 1,5 × 1,5 × 1,5 cm (3 g). Trục cấp hộp quay mỗi 90° thì cho một hộp rơi xuống sân.
(function(goc, tao) {
  if (typeof module == 'object' && module.exports) module.exports = tao(require('./hinh-khoi.js'));
  else goc.SRAThietBiThem = tao(goc.SRAHinhKhoi);
})(typeof self != 'undefined' ? self : this, function(H) {
  'use strict';
  const V = H.V, Q = H.Q, PI = Math.PI, RAD = PI / 180;
  const T = typeof sraT == 'function' ? sraT : (vi) => vi;

  const LUA = { d0: 20, tamXa: 200, heSoGoc: 1.5, nhieu: 0.02 };
  const QUAT = { d: 5.0, v0: 250, loi: 5, vTat: 150, tTat: 0.4, nghieng: 10, tam: [0, 2.0, 1.6], tocDo: 6000 };
  const CON_LAN = { d: 3.2, cao: 2.4, x: 2.5, y: -1.0, z: 3.4, chan: 1.7, moToiDa: 1.7, k: 120 * 981, kTay: 40 * 981, lucDau: 10 * 981, mu: 1.1, tocDo: 1050 };
  const MANG = { hop: 1.5, khoiLuong: 3, so: 4, zOng: 3.05, yDay: 2.0, buoc: 90, tocDo: 600 };
  const CAO_SA = { quat: 9.2, conLan: 7.3 };
  const TEN = T({ quat: 'Quạt thổi', conLan: 'Con lăn hút vật', lua: 'Cảm biến lửa', mang: 'Máng thả hộp' },
    { quat: 'Blower fan', conLan: 'Intake rollers', lua: 'Flame sensor', mang: 'Kit dispenser' });

  // ======================================================================
  // Phần 1. Hình dạng
  // ======================================================================
  // Mô-đun trên giá: g.ra(p) đổi điểm từ hệ mô-đun (x ngang, y lên, z ra ngoài, gốc giữa mặt giá) sang hệ xe;
  // g.ySan: độ cao mặt sân trong hệ mô-đun
  const GIA = {
    lua: function(h, g) {
      return { ten: T('Cảm biến lửa', 'Flame sensor'), khoiLuong: 5, vt: g.ra([0, 0, 1.52]), khoi: [
        h.hop([2.6, 2.0, 0.4], g.ra([0, 0, 0.2]), 'nhua_den', { vat: 0.05, xoay: g.xoay }),
        h.hop([1.6, 1.6, 0.16], g.ra([0, 0, 0.48]), 'do', { vat: 0.03, xoay: g.xoay }),
        h.tru(0.5, 0.95, 'z', g.ra([0, 0, 1.035]), 'kinh_den', { xoay: g.xoay })
      ], trangTri: [{ k: 'nhan', kt: [1.0, 0.35], vt: g.ra([0, 0.58, 0.565]), phap: g.huong, len: [0, 1, 0], ve: 'chu', chu: 'IR' }] };
    },
    mang: function(h, g) {
      let M = MANG, y0 = g.ySan + M.yDay, cao = Math.max(M.so * M.hop + 0.3, -0.4 - y0), y = y0 + cao / 2, r = M.hop / 2 + 0.1, z = M.zOng;
      let tam = (kt, p, vl) => h.hop(kt, g.ra(p), vl, { xoay: g.xoay });
      let khoi = [
        tam([3.0, 2.2, 0.3], [0, 0, 0.15], 'nhom'),
        tam([0.8, 0.6, z - r - 0.45], [0, -0.7, 0.3 + (z - r - 0.45) / 2], 'nhom'),            // thanh đỡ ống
        tam([2 * r + 0.3, cao, 0.15], [0, y, z - r - 0.075], 'nhua_trong'), tam([2 * r + 0.3, cao, 0.15], [0, y, z + r + 0.075], 'nhua_trong'),
        tam([0.15, cao, 2 * r], [-r - 0.075, y, z], 'nhua_trong'), tam([0.15, cao, 2 * r], [r + 0.075, y, z], 'nhua_trong'),
        tam([1.2, 1.2, 2.0], [r + 0.75, y0 + 0.9, z], 'nhua_xanh_duong')                        // servo cấp hộp ở chân ống
      ];
      return { ten: T('Máng thả hộp cứu thương', 'Rescue kit dispenser'), khoiLuong: 24, khoi: khoi, trangTri: [], vt: g.ra([0, y0, z]) };
    }
  };

  // Đầu công tác trong "hệ đầu" (xem dauCongTac ở linh-kien.js). diem(tuyet): các điểm cần khi chạy, đổi sang hệ xe
  const DAU = {
    quat: function(h) {
      let D = QUAT, xoay = [-D.nghieng, 0, 0], q = Q.truc([1, 0, 0], -D.nghieng), ra = (p) => V.cong(D.tam, Q.quay(q, p));
      let khung = [h.hop([2.4, 1.0, 0.2], [0, -0.5, 0.1], 'nhom'), h.hop([2.4, 0.2, 2.6], [0, -0.1, 1.5], 'nhom')];
      let o = h.oRJ25([-3.6, 0.55, 1.2], 'len');
      return { ham: [], khoiLuong: h.klKhoi(khung, h.nhom) + 16, khoi: khung.concat([
        h.hop([2.9, 0.2, 1.4], [-2.6, -0.1, 1.2], 'nhom'), o.khoi,
        h.tru(D.d + 0.5, 1.4, 'z', ra([0, 0, 0]), 'nhua_den', { xoay: xoay, dTrong: D.d + 0.1 }),
        h.tru(1.3, 1.3, 'z', ra([0, 0, -0.05]), 'nhua_xam', { xoay: xoay, trong: true })
      ]), trangTri: o.trangTri,
        diem: (tuyet) => ({ vt: tuyet(D.tam), huong: Q.quay(q, [0, 0, 1]), xoay: q }) };
    },
    conLan: function(h) {
      let C = CON_LAN, zC = C.z - C.chan, o = h.oRJ25([0, 1.5, 0.95], 'len');
      // tai bắt, thanh ngang mang hai tay lò xo, cữ chặn (vật tựa vào đây thì tâm vật nằm giữa hai con lăn)
      let khung = [h.hop([2.4, 1.0, 0.2], [0, -0.5, 0.1], 'nhom'), h.hop([6.4, 0.5, 1.5], [0, 0.35, 0.75], 'nhom'),
        h.hop([1.4, 2.3, zC - 0.2], [0, C.y - 0.05, 0.2 + (zC - 0.2) / 2], 'nhua_den')];
      return { ham: [], khoiLuong: h.klKhoi(khung, h.nhom) + 26, khoi: khung.concat([o.khoi]), trangTri: o.trangTri,
        diem: (tuyet) => ({ vt: tuyet([0, C.y, C.z]), truc: [-1, 1].map((s) => tuyet([s * C.x, C.y, C.z])) }) };
    }
  };

  // ======================================================================
  // Phần 2. Hoạt động trong giả lập
  // ======================================================================
  const bVec = (p) => new BABYLON.Vector3(p[0], p[1], p[2]);
  function mau(scene, hex, phat, trong) {
    let ten = 'sraTB_' + hex + (phat ? 'p' : '') + (trong || ''), m = scene.getMaterialByID(ten);
    if (m) return m;
    m = new BABYLON.StandardMaterial(ten, scene);
    m.diffuseColor = BABYLON.Color3.FromHexString(hex);
    m.specularColor = new BABYLON.Color3(0.15, 0.15, 0.15);
    if (phat) { m.emissiveColor = BABYLON.Color3.FromHexString(hex); m.disableLighting = true; }
    if (trong) m.alpha = trong;
    return m;
  }

  // ---------- Ngọn lửa trên sân ----------
  // Mọi ngọn lửa đang có trong một sân (scene) nằm ở scene.sraNgonLua. Cảm biến lửa đọc danh sách này, quạt thổi tắt chúng.
  const dsLua = (scene) => (scene.sraNgonLua || []).filter((l) => !l.hong);
  // vt: { x, y: toạ độ sân, cao: độ cao tâm ngọn lửa }, nen: true thì vẽ luôn cây nến dưới ngọn lửa, manh: độ sáng (1 = nến nhỏ)
  function NgonLua(scene, vt) {
    let l = this;
    this.chay = true; this.manh = vt.manh || 1; this.gio = 0; this.biThoi = 0; this.tatLuc = null; this.vt = vt;
    this.p = [vt.x, vt.cao, vt.y];
    this.goc = new BABYLON.TransformNode('sraNgonLua', scene);
    this.goc.position = bVec([vt.x, vt.cao - 1.2, vt.y]);
    this.luoi = [[2.0, 4.2, '#f97316', 0.9], [1.1, 2.6, '#fde047', null]].map(function(c, i) {
      let m = BABYLON.MeshBuilder.CreateLathe('sraNgonLua', { shape: [0, 0.12, 0.3, 0.55, 0.8, 1].map((t) => new BABYLON.Vector3(c[0] / 2 * Math.sin(PI * Math.pow(t, 0.7)), c[1] * t, 0)), tessellation: 14 }, scene);
      m.parent = l.goc; m.position.y = i * 0.1; m.material = mau(scene, c[2], true, c[3]); m.isPickable = false; m.sraLua = true;
      return m;
    });
    if (vt.nen) {
      let h = vt.cao - 1.4, n = this.nen = BABYLON.MeshBuilder.CreateCylinder('sraNen', { diameter: 3, height: h, tessellation: 24 }, scene);
      n.position = bVec([vt.x, h / 2, vt.y]); n.material = mau(scene, '#f5f0e1');
      n.physicsImpostor = new BABYLON.PhysicsImpostor(n, BABYLON.PhysicsImpostor.CylinderImpostor, { mass: 0, friction: 0.6, restitution: 0.1 }, scene);
    }
    let t = Math.random() * 9;
    this.buoc = function(giay, gio) {
      l.gio = gio ? V.dai(gio) : 0;
      if (l.chay) {
        l.biThoi = l.gio > QUAT.vTat ? l.biThoi + giay : Math.max(0, l.biThoi - giay);
        if (l.biThoi >= QUAT.tTat) l.tat();
      }
      t += giay;
      // lửa bập bùng, ngả theo chiều gió
      let n = Math.min(1, l.gio / QUAT.vTat), k = 1 + 0.08 * Math.sin(t * 17) + 0.05 * Math.sin(t * 29);
      l.goc.scaling.set(1 - 0.25 * n, k * (1 - 0.35 * n), 1 - 0.25 * n);
      l.goc.rotation.x = gio && l.gio > 5 ? gio[2] / l.gio * n * 1.0 : 0;
      l.goc.rotation.z = gio && l.gio > 5 ? -gio[0] / l.gio * n * 1.0 : 0;
    };
    this.tat = function() { l.chay = false; l.tatLuc = Date.now(); l.luoi.forEach((m) => m.setEnabled(false)); };
    this.thap = function() { l.chay = true; l.biThoi = 0; l.tatLuc = null; l.luoi.forEach((m) => m.setEnabled(true)); };
    this.bo = function() { l.hong = true; l.luoi.forEach((m) => m.dispose()); if (l.nen) { l.nen.physicsImpostor.dispose(); l.nen.dispose(); } l.goc.dispose(); };
    scene.sraNgonLua = dsLua(scene).concat([this]);
    if (!scene.sraNgonLuaBuoc) {
      scene.sraNgonLuaBuoc = true;
      scene.onBeforeRenderObservable.add(function() {
        let giay = Math.min(0.1, scene.getEngine().getDeltaTime() / 1000), quat = scene.sraQuat || [];
        for (let x of dsLua(scene)) {
          let g = [0, 0, 0];
          for (let q of quat) g = V.cong(g, q.gioTai(x.p, x));
          x.buoc(giay, g);
        }
      });
    }
  }

  // Tia từ p tới q có bị vật nào của sân chắn không. Bỏ qua chính chiếc xe và phần sát điểm q (thân nến ngay dưới ngọn lửa)
  function biChan(scene, p, q) {
    let d = V.tru(q, p), dai = V.dai(d);
    if (dai < 4) return false;
    let ray = new BABYLON.Ray(bVec(p), bVec(V.nhan(d, 1 / dai)), dai - 3.5);
    let hit = scene.pickWithRay(ray, (m) => m.isPickable !== false && !m.sraXe && m.isEnabled() && m.isVisible && m.visibility > 0, true);
    return !!(hit && hit.hit);
  }

  // Vật mang thiết bị: đổi điểm, hướng cho theo hệ xe lúc lắp ra toạ độ sân lúc này
  function Mang(r, vat) {
    let v = vat && vat != 'than' && r.sraVatNut[vat], nut = this.nut = v ? v.nut : r.body, tam = this.tam = v ? v.tam : r.sraKhoiLuong.than.tam;
    let q = () => { let a = nut.rotationQuaternion; return [a.x, a.y, a.z, a.w]; };
    this.q = q;
    this.huong = (n) => Q.quay(q(), n);
    this.diem = (p) => V.cong([nut.position.x, nut.position.y, nut.position.z], Q.quay(q(), V.tru(p, tam)));
    this.rieng = (p) => V.tru(p, tam);
  }

  function CamBienLua(cb, r, scene) {
    let self = this, kh = new Mang(r, cb.vat);
    this.type = 'FlameSensor'; this.sraLoai = 'lua'; this.sraXe = true;
    this.position = bVec(cb.vt);
    this.body = new BABYLON.TransformNode('sraCamBienLua', scene);
    this.body.parent = kh.nut; this.body.position = bVec(kh.rieng(cb.vt)); this.body.component = this;
    let tho = () => {
      let p = kh.diem(cb.vt), n = kh.huong(cb.huong), tong = 0;
      for (let l of dsLua(scene)) {
        if (!l.chay) continue;
        let d = V.tru(l.p, p), dai = V.dai(d);
        if (dai > LUA.tamXa) continue;
        let goc = Math.acos(Math.max(-1, Math.min(1, V.cham(d, n) / dai))) * LUA.heSoGoc;
        if (goc >= PI / 2 || biChan(scene, p, l.p)) continue;
        tong += l.manh * 100 * Math.pow(LUA.d0 / dai, 2) * Math.pow(Math.cos(goc), 2);
      }
      return tong;
    };
    // mức sáng hồng ngoại 0–100; không có lửa thì 0
    this.getFlame = function() {
      let v = tho() * (1 + LUA.nhieu * (2 * Math.random() - 1));
      return Math.round(Math.max(0, Math.min(100, v)) * 10) / 10;
    };
    this.doTho = tho;
    this.reset = function() {};
  }

  // Motor nhẹ không kéo khớp vật lí nào: tốc độ tiến dần tới tốc độ lệnh. Cùng giao diện motor của GEARS
  // (LargeMotor(OUTPUT_X) trong Python, khối "chạy động cơ"). u: phần tốc độ tối đa đang quay, −1…1.
  function MotorNhe(td, loai, w0, tre) {
    let b = this;
    this.type = 'MagnetActuator';            // để bộ sinh mã Python và bảng cảm biến của GEARS nhận ra một động cơ phụ
    this.options = { maxPower: 1 };
    this.sraXe = true; this.sraLoai = loai; this.port = td.cong; this.components = [];
    this.modes = { STOP: 1, RUN: 2, RUN_TO_POS: 3, RUN_TIL_TIME: 4 };
    this.states = { RUNNING: 'running', RAMPING: 'ramping', HOLDING: 'holding', OVERLOADED: 'overloaded', STATE_STALLED: 'stalled', NONE: '' };
    this.mode = this.modes.STOP; this.state = ''; this.stop_action = 'hold';
    this.speed_sp = 0; this._speed_sp = 0; this.time_sp = 0; this.time_target = 0; this.speed = 0;
    this.position = 0; this.position_sp = 0; this.position_target = 0; this.positionAdjustment = 0;
    this.goc = 0; this.power = 0;
    let dat = (m) => () => { b.mode = m; b.state = b.states.RUNNING; };
    this.runForever = dat(2); this.runToPosition = dat(3); this.runTimed = dat(4);
    this.stop = function() { b.mode = b.modes.STOP; b.state = b.states.HOLDING; };
    this.reset = function() { b.stop(); b.position = 0; b.position_target = 0; };
    this.render = function(delta) {
      let giay = Math.min(0.1, delta / 1000), dich = 0, lenh = Number(b.speed_sp) || 0;
      if (b.mode == 4 && Date.now() > b.time_target) b.stop();
      if (b.mode == 2 || b.mode == 4) dich = lenh / 1050 * w0;
      else if (b.mode == 3) {
        let con = b.position_target - b.position, toc = Math.min(Math.abs(lenh) / 1050 * w0, Math.abs(con) / Math.max(giay, 0.01));
        if (Math.abs(con) < 0.5) { b.speed = 0; b.stop(); } else { b.speed = Math.sign(con) * toc; dich = b.speed; }
      }
      dich = Math.max(-w0, Math.min(w0, dich));
      b.speed += (dich - b.speed) * (1 - Math.exp(-giay / tre));
      if (Math.abs(b.speed) < 1e-3 * w0) b.speed = 0;
      b.goc += b.speed * giay; b.position += b.speed * giay;
      b.power = b.speed / w0;
      if (b.sauRender) b.sauRender(giay);
    };
    this.bat = function(u) { b.speed_sp = 1050 * (u == null ? 1 : u); b.runForever(); };
    this.tat = function() { b.stop(); };
  }

  function QuatXe(td, r, scene) {
    MotorNhe.call(this, td, 'quat', QUAT.tocDo, 0.25);
    let b = this, kh = new Mang(r, td.vat), D = QUAT;
    // cánh quạt: chỉ để nhìn, quay theo motor
    let canh = new BABYLON.TransformNode('sraCanhQuat', scene);
    canh.parent = kh.nut; canh.position = bVec(kh.rieng(V.cong(td.vt, V.nhan(td.huong, 0.8))));      // ngay trước mặt vỏ quạt
    for (let i = 0; i < 4; i++) {
      let la = BABYLON.MeshBuilder.CreateBox('sraCanhQuat', { width: D.d / 2 - 0.5, height: 1.2, depth: 0.05 }, scene);
      la.material = mau(scene, '#f59e0b'); la.isPickable = false; la.sraXe = true;
      let g = new BABYLON.TransformNode('sraCanhQuat', scene); g.parent = canh; g.rotation.z = i * PI / 2;
      la.parent = g; la.position.x = D.d / 4 + 0.2; la.rotation.x = 0.12;
    }
    let num = BABYLON.MeshBuilder.CreateCylinder('sraCanhQuat', { diameter: 1.4, height: 0.25, tessellation: 24 }, scene);
    num.parent = canh; num.rotation.x = PI / 2; num.material = mau(scene, '#b45309'); num.isPickable = false; num.sraXe = true;
    let q0 = new BABYLON.Quaternion(td.xoay[0], td.xoay[1], td.xoay[2], td.xoay[3]);
    // vệt gió: vài sợi mảnh chạy dọc luồng khi quạt quay
    let soi = [0, 1, 2, 3, 4].map(function(i) {
      let m = BABYLON.MeshBuilder.CreateBox('sraSoiGio', { width: 0.12, height: 0.12, depth: 3.5 }, scene);
      m.material = mau(scene, '#7dd3fc', true, 0.55); m.isPickable = false; m.sraXe = true; m.setEnabled(false);
      return { m: m, pha: i / 5, a: i * 2.4, r: i ? 1.5 : 0 };
    });
    let tGio = 0;
    this.sauRender = function(giay) {
      canh.rotationQuaternion = q0.multiply(BABYLON.Quaternion.RotationAxis(BABYLON.Axis.Z, (b.goc % 360) * RAD));
      let co = b.power > 0.1; tGio += giay * Math.max(0, b.power);
      if (co) { var p = kh.diem(td.vt), n = kh.huong(td.huong), ngang = V.donVi(V.co([0, 1, 0], n)), len = V.co(n, ngang); }
      for (let s of soi) {
        s.m.setEnabled(co);
        if (!co) continue;
        let x = 2 + 28 * ((tGio * 1.6 + s.pha) % 1), loe = s.r * (1 + x / 25);
        let v = V.cong(V.cong(p, V.nhan(n, x)), V.cong(V.nhan(ngang, loe * Math.cos(s.a)), V.nhan(len, loe * Math.sin(s.a))));
        s.m.position = bVec(v); s.m.lookAt(bVec(V.cong(v, n)));
      }
    };
    // Vận tốc gió (cm/s, véctơ) tại điểm q trên sân
    this.gioTai = function(q) {
      if (b.power <= 0.02) return [0, 0, 0];
      let p = kh.diem(td.vt), n = kh.huong(td.huong), d = V.tru(q, p), x = V.cham(d, n);
      if (x <= 0) return [0, 0, 0];
      let rr = V.dai(V.tru(d, V.nhan(n, x))), rong = D.d / 2 + 0.1 * x;
      let v = D.v0 * b.power * Math.min(1, D.loi * D.d / x) * Math.exp(-Math.pow(rr / rong, 2));
      if (v < 5 || biChan(scene, p, q)) return [0, 0, 0];
      return V.nhan(n, v);
    };
    scene.sraQuat = [this];                  // mỗi sân một xe, mỗi xe một quạt
  }

  // ---------- Con lăn hút vật ----------
  function ConLanXe(td, r, scene) {
    MotorNhe.call(this, td, 'conLan', CON_LAN.tocDo, 0.08);
    let b = this, kh = new Mang(r, td.vat), C = CON_LAN, R = C.d / 2;
    let than = r.sraVatLi.than.physicsBody, me = td.vat == 'than' ? { body: than } : r.sraVatLi.vatPhu[td.vat];
    let klMe = td.vat == 'than' ? r.sraKhoiLuong.than.m : r.sraKhoiLuong.vatPhu[td.vat].m;
    // hình con lăn: trụ mút xốp có gân, lõi, tay lò xo phía trên; dạt ra khi có vật ép
    let lan = td.truc.map(function(p, i) {
      let g = new BABYLON.TransformNode('sraConLan', scene); g.parent = kh.nut; g.position = bVec(kh.rieng(p));
      let quay = new BABYLON.TransformNode('sraConLan', scene); quay.parent = g;
      let them = (m, hex, cha) => { m.parent = cha; m.material = mau(scene, hex); m.isPickable = false; m.sraXe = true; return m; };
      them(BABYLON.MeshBuilder.CreateCylinder('sraConLan', { diameter: C.d - 0.2, height: C.cao, tessellation: 28 }, scene), '#0f766e', quay);
      for (let k = 0; k < 10; k++) {
        let m = them(BABYLON.MeshBuilder.CreateBox('sraConLan', { width: 0.25, height: C.cao, depth: 0.3 }, scene), k ? '#14b8a6' : '#fde047', quay);
        m.position.set((R - 0.1) * Math.cos(k * PI / 5), 0, (R - 0.1) * Math.sin(k * PI / 5)); m.rotation.y = -k * PI / 5;
      }
      them(BABYLON.MeshBuilder.CreateCylinder('sraConLan', { diameter: 0.5, height: C.cao + 0.8, tessellation: 12 }, scene), '#a9adb3', g);
      let tay = them(BABYLON.MeshBuilder.CreateBox('sraConLan', { width: 0.6, height: 0.2, depth: R + 0.9 }, scene), '#b9c0c7', g);
      tay.position.set((i ? 1 : -1) * 0.3, C.cao / 2 + 0.3, -(R + 0.9) / 2 + 0.2);
      return { p0: p, ben: i ? 1 : -1, nut: g, quay: quay, mo: 0, luc: 0 };      // mo: tay đang dạt ra (cm), luc: lực vật đẩy tay ra
    });
    let vat = [], lanQuet = -1, bien = new Map();      // bien: độ biến dạng trượt của mút xốp ở từng chỗ chạm
    this.vatDangGiu = [];                    // các vật đang bị hai con lăn ép
    const bv = (v) => new Ammo.btVector3(v[0], v[1], v[2]);
    const doc = (v) => [v.x(), v.y(), v.z()];
    // Điểm trên vật gần điểm a nhất. Hộp, trụ, cầu tính đúng hình; vật khác lấy theo hộp bao
    function ganNhat(m, pB, qB, a) {
      let e = m.getBoundingInfo().boundingBox.extendSize, sc = m.scaling, h = [e.x * Math.abs(sc.x), e.y * Math.abs(sc.y), e.z * Math.abs(sc.z)];
      let l = Q.quay(Q.lienHop(qB), V.tru(a, pB)), kieu = m.physicsImpostor.type, g;
      if (kieu == BABYLON.PhysicsImpostor.SphereImpostor) { let d = V.dai(l); g = d > h[0] ? V.nhan(l, h[0] / d) : l; }
      else if (kieu == BABYLON.PhysicsImpostor.CylinderImpostor) {
        let d = Math.hypot(l[0], l[2]), k = d > h[0] ? h[0] / d : 1;
        g = [l[0] * k, Math.max(-h[1], Math.min(h[1], l[1])), l[2] * k];
      } else g = l.map((x, i) => Math.max(-h[i], Math.min(h[i], x)));
      return V.cong(pB, Q.quay(qB, g));
    }
    // Chạy trước các motor: motor thanh trượt đặt xung lực bù trọng lượng ngay trong hàm của nó, đọc vận tốc sau đó sẽ sai
    r.sraVatLi.truocBuoc.unshift(function(h) {
      let t = r.sraVatLi.thoiGian;
      if (t - lanQuet > 0.25 || t < lanQuet) {
        lanQuet = t;
        vat = scene.meshes.filter((m) => !m.sraXe && m.physicsImpostor && m.physicsImpostor.physicsBody && m.physicsImpostor.mass > 0 && !m.parent);
      }
      let giu = new Set(), bienMoi = new Map();
      // Vị trí con lăn phải lấy từ bộ vật lí: hình vẽ (kh) chỉ cập nhật mỗi khung hình một lần, chậm hơn nhiều bước tính
      let tfM = me.body.getWorldTransform(), qm = tfM.getRotation(), qMe = [qm.x(), qm.y(), qm.z(), qm.w()], pMe = doc(tfM.getOrigin());
      let huongMe = (n) => Q.quay(qMe, n), diemMe = (p) => V.cong(pMe, huongMe(V.tru(p, kh.tam))), truc = huongMe([0, 1, 0]);
      // tay lò xo: dạt ra khi vật đẩy mạnh hơn lò xo, khép lại khi không còn vật (tay nhẹ, chuyển động bị cản nhớt)
      for (let x of lan) {
        x.mo = Math.max(0, Math.min(C.moToiDa, x.mo + (x.luc - C.lucDau - C.kTay * x.mo) / (2.5 * (C.k + C.kTay))));
        x.luc = 0;
      }
      let tamDau = diemMe(td.vt);
      for (let m of vat) {
        if (m.isDisposed() || !m.physicsImpostor || !m.physicsImpostor.physicsBody) continue;
        let body = m.physicsImpostor.physicsBody, tf = body.getWorldTransform(), pB = doc(tf.getOrigin());
        if (V.dai(V.tru(pB, tamDau)) > 15) continue;
        let qr = tf.getRotation(), qB = [qr.x(), qr.y(), qr.z(), qr.w()], kl = m.physicsImpostor.mass, cham = [];
        for (let x of lan) {
          let ra = huongMe([x.ben, 0, 0]), tamLan = V.cong(diemMe(x.p0), V.nhan(ra, x.mo));
          for (let y of [-0.9, 0, 0.9]) {
            let a = V.cong(tamLan, V.nhan(truc, y)), q = ganNhat(m, pB, qB, a), d = V.tru(q, a);
            d = V.tru(d, V.nhan(truc, V.cham(d, truc)));
            let dai = V.dai(d), lun = R - dai;
            if (lun <= 0 || Math.abs(V.cham(V.tru(q, a), truc)) > 0.5) continue;
            let n = dai > 1e-3 ? V.nhan(d, 1 / dai) : V.nhan(ra, -1);
            cham.push({ x: x, q: q, n: n, ra: ra, lun: lun, khoa: m.uniqueId + ':' + x.ben + ':' + y });
          }
        }
        if (!cham.length) continue;
        giu.add(m);
        body.activate();
        let vB = doc(body.getLinearVelocity()), wB = doc(body.getAngularVelocity()), vM = doc(me.body.getLinearVelocity()), wM = doc(me.body.getAngularVelocity());
        // phần khối lượng mỗi chỗ chạm được phép chỉnh trong một bước (giữ cho phép tính ổn định với vật nhẹ)
        let mr = kl * klMe / (kl + klMe) / cham.length, mo = 0.3 * mr, kN = Math.min(C.k / 3, 0.5 * mr / (h * h)), kT = 0.15 * mr / (h * h);
        for (let c of cham) {
          // N = k·x của lò xo, cộng phần tắt dần theo tốc độ nén
          let vVat = V.cong(vB, V.co(wB, V.tru(c.q, pB))), vMe = V.cong(vM, V.co(wM, V.tru(c.q, pMe)));
          let vn = V.cham(V.tru(vVat, vMe), c.n);
          let N = Math.max(0, kN * c.lun - mo * vn / h);
          // mặt con lăn: trái quay thuận, phải quay ngược (nhìn từ trên) thì hai mặt trong cùng chạy vào phía xe
          let w = -c.x.ben * b.speed * RAD, vMat = V.cong(vMe, V.co(V.nhan(truc, w), V.nhan(c.n, R)));
          let tr = V.tru(vMat, vVat); tr = V.tru(tr, V.nhan(c.n, V.cham(tr, c.n)));
          // ma sát nghỉ: mút xốp bị kéo lệch như lò xo cho tới khi lực đạt μN thì mới trượt
          let s = V.cong(bien.get(c.khoa) || [0, 0, 0], V.nhan(tr, h)); s = V.tru(s, V.nhan(c.n, V.cham(s, c.n)));
          let F = V.cong(V.nhan(s, kT), V.nhan(tr, mo / h)), lon = V.dai(F), gh = C.mu * kN * c.lun;
          if (lon > gh) { F = V.nhan(F, gh / lon); let ds = V.dai(s); if (ds * kT > gh) s = V.nhan(s, gh / (ds * kT)); }
          bienMoi.set(c.khoa, s);
          F = V.cong(F, V.nhan(c.n, N));
          c.x.luc += Math.max(0, -V.cham(c.n, c.ra) * kN * c.lun);
          // phản lực: phần dọc trục nâng đè lên xe trượt, phần còn lại ray truyền thẳng vào thân xe
          let doc2 = me.body === than ? [0, 0, 0] : V.nhan(truc, -V.cham(F, truc)), ngang = V.tru(V.nhan(F, -1), doc2);
          let f = bv(F), rel = bv(V.tru(c.q, pB)), f2 = bv(ngang), rel2 = bv(V.tru(c.q, doc(than.getWorldTransform().getOrigin())));
          body.applyForce(f, rel); than.applyForce(f2, rel2);
          if (me.body !== than) { let f3 = bv(doc2); me.body.applyCentralForce(f3); Ammo.destroy(f3); }
          [f, rel, f2, rel2].forEach((v) => Ammo.destroy(v));
        }
      }
      bien = bienMoi;
      b.vatDangGiu = Array.from(giu);
    });
    this.sauRender = function(giay) {
      for (let x of lan) {
        x.nut.position = bVec(V.cong(kh.rieng(x.p0), [x.ben * x.mo, 0, 0]));
        x.quay.rotation.y = -x.ben * (b.goc % 360) * RAD;
      }
    };
  }

  // ---------- Máng thả hộp ----------
  function MangXe(td, r, scene) {
    MotorNhe.call(this, td, 'mang', MANG.tocDo, 0.05);
    let b = this, kh = new Mang(r, 'than'), M = MANG, q0 = td.xoay;
    const HOP_MAU = '#ef4444';
    let taoHop = function(ten, laXe) {
      let m = BABYLON.MeshBuilder.CreateBox(ten, { size: M.hop }, scene);
      m.material = mau(scene, '#f8fafc');
      // dấu thập đỏ ôm quanh hộp
      for (let kt of [[0.42, 1.0], [1.0, 0.42]]) for (let mat of [[0, 0, 1], [0, 1, 0], [1, 0, 0]]) {
        let d = [0, 1, 2].map((i) => mat[i] ? M.hop + 0.03 : 0), k = d.map((x) => x > 0 ? x : null), ds = kt.slice();
        let [w, hh, dd] = k.map((x) => x || ds.shift());
        let c = BABYLON.MeshBuilder.CreateBox(ten + 'Dau', { width: w, height: hh, depth: dd }, scene);
        c.parent = m; c.material = mau(scene, HOP_MAU); c.isPickable = false; c.sraXe = laXe;
      }
      m.sraXe = laXe;
      return m;
    };
    let trong = [];
    for (let i = 0; i < M.so; i++) { let m = taoHop('sraHopTrongMang', true); m.isPickable = false; m.parent = kh.nut; m.rotationQuaternion = new BABYLON.Quaternion(q0[0], q0[1], q0[2], q0[3]); trong.push(m); }
    let datCho = (i, tren) => { trong[i].position = bVec(V.cong(kh.rieng(td.vt), [0, 0.15 + M.hop * (i - trong.length + b.conLai + 0.5) + tren, 0])); };
    let yTren = 0;
    this.conLai = M.so; this.daTha = [];
    let gocDaTha = 0;
    this.thaMot = function() {
      if (!b.conLai) return false;
      b.conLai--;
      trong.shift().dispose(); yTren = M.hop;
      let q = Q.nhan(kh.q(), q0), p = V.cong(kh.diem(td.vt), kh.huong([0, -M.hop / 2 - 0.1, 0]));
      // xe đứng yên mà thả nhiều hộp thì hộp sau nằm chồng lên hộp trước, cao quá thì còn đứng trong ống
      let chong = b.daTha.filter((h) => !h.isDisposed() && Math.hypot(h.position.x - p[0], h.position.z - p[2]) < 0.75 * M.hop).map((h) => h.position.y + M.hop + 0.02);
      p[1] = Math.max.apply(null, [p[1]].concat(chong));
      let m = taoHop('sraHopCuuThuong', false);
      m.position = bVec(p); m.rotationQuaternion = new BABYLON.Quaternion(q[0], q[1], q[2], q[3]);
      m.physicsImpostor = new BABYLON.PhysicsImpostor(m, BABYLON.PhysicsImpostor.BoxImpostor, { mass: M.khoiLuong, friction: 0.8, restitution: 0 }, scene);
      let v = r.body.physicsImpostor.getLinearVelocity();
      if (v) m.physicsImpostor.setLinearVelocity(v.clone());
      if (babylon.shadowGenerator && babylon.shadowGenerator.addShadowCaster) try { babylon.shadowGenerator.addShadowCaster(m); } catch (e) {}
      b.daTha.push(m);
      return true;
    };
    this.napLai = function() { while (trong.length) trong.pop().dispose(); };
    // Trục cấp hộp chỉ tính chiều tới: cứ thêm 90° thì một hộp rơi (hết hộp thì quay không)
    this.sauRender = function(giay) {
      while (b.goc - gocDaTha >= M.buoc - 1) { gocDaTha += M.buoc; b.thaMot(); }
      if (b.goc < gocDaTha - M.buoc) gocDaTha = b.goc;
      yTren = Math.max(0, yTren - giay * 12);
      trong.forEach((m, i) => datCho(i, yTren));
    };
    // Thả n hộp: quay trục cấp thêm n × 90°
    this.tha = function(n) { b.speed_sp = 1050; b.position_target = Math.round(b.position / M.buoc) * M.buoc + n * M.buoc; b.runToPosition(); };
  }

  function taoDongCo(td, r, scene) {
    if (td.loai == 'quat') return new QuatXe(td, r, scene);
    if (td.loai == 'conLan') return new ConLanXe(td, r, scene);
    if (td.loai == 'mang') return new MangXe(td, r, scene);
    return null;
  }

  // Số đo và lệnh cho khối lệnh (khoi-thiet-bi.js) và Python (simPython.sraDoc). Trả về undefined nếu không phải của tệp này.
  function doc(ten, thamSo) {
    let tim = (loai) => typeof robot != 'undefined' && (robot.components || []).filter((c) => c.sraLoai == loai);
    if (ten == 'lua') {
      let ds = tim('lua'), c = ds.find((x) => x.port == 'in' + thamSo) || ds[0];
      return c ? c.getFlame() : 0;
    }
    if (ten == 'quat' || ten == 'conLan') {
      let c = tim(ten)[0], u = Number(thamSo) || 0;
      if (c) { if (u) c.bat(u); else c.tat(); }
      return c ? 1 : 0;
    }
    if (ten == 'thaHop') { let c = tim('mang')[0]; if (c) c.tha(Math.max(0, Math.round(Number(thamSo) || 0))); return c ? 1 : 0; }
    if (ten == 'dangThaHop') { let c = tim('mang')[0]; return c && c.mode == c.modes.RUN_TO_POS ? 1 : 0; }
    return undefined;
  }

  return { GIA: GIA, DAU: DAU, CAO_SA: CAO_SA, TEN: TEN, LUA: LUA, QUAT: QUAT, CON_LAN: CON_LAN, MANG: MANG,
    NgonLua: NgonLua, dsLua: dsLua, CamBienLua: CamBienLua, taoDongCo: taoDongCo, doc: doc };
});
