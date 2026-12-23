// Sân Robot Ảo – xe lắp mô-đun: vật lí (Bullet/Ammo qua Babylon).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Khác với robot gốc của GEARS, xe này dùng số đo thật:
//   - Đơn vị cm, gam, giây; trọng lực 981 cm/s² (GEARS đặt 98,1 cho cả sân, nên ở đây
//     từng vật thể của xe được gán trọng lực riêng).
//   - Hitbox của thân là tổ hợp (btCompoundShape) các khối đặc của TỪNG chi tiết,
//     không rút gọn thành hộp bao.
//   - Khối lượng, trọng tâm và mô-men quán tính tính từ các chi tiết (linh-kien.js).
//   - Bánh, bi tự do, tấm cản là các vật thể riêng nối với thân bằng khớp.
//   - Motor DC có đường đặc tính mô-men – tốc độ, điều khiển tốc độ bằng encoder.
//   - Mỗi khung hình chia thành nhiều bước vật lí nhỏ (1/240 giây) để vật nhẹ nối với
//     vật nặng không bị rung, và để bộ điều khiển motor chạy đủ nhanh.
var SRAXeVatLi = (function() {
  'use strict';
  const H = SRAHinhKhoi, V = H.V, Q = H.Q;
  const G = 981;                 // cm/s²
  const BUOC = 1 / 240;          // giây mỗi bước vật lí
  const BUOC_TOI_DA = 30;        // dưới 8 khung hình/giây thì giả lập chậm lại thay vì mất ổn định
  // Số vòng lặp của bộ giải ràng buộc (mặc định Bullet: 10). Thân nặng tì lên bánh nhẹ qua khớp nên bộ giải
  // hội tụ chậm; phần dư chưa hội tụ làm xe đang đứng yên vẫn trôi ngang. Đo trong 6 giây: 10 vòng trôi 1,4 mm,
  // 30 vòng 0,4 mm, 120 vòng 0,03 mm. Xe chỉ có vài ràng buộc nên 120 vòng không làm chậm đáng kể.
  const SO_LAN_GIAI = 120;
  const LE_LOI = 0.01;           // lề va chạm của khối lồi (cm)
  const RAD = Math.PI / 180;

  function bv(v) { return new Ammo.btVector3(v[0], v[1], v[2]); }
  function plugin(scene) { return scene.getPhysicsEngine().getPhysicsPlugin(); }

  // ---------- Hình va chạm ----------
  // Với Bullet, hình trụ là "trụ nhỏ hơn + lề": mép trụ được bo tròn đúng bằng lề. Khối trụ có trường bo
  // (lốp xe mặt cắt tròn) dùng lề bằng bán kính bo; các trụ khác dùng lề nhỏ 0,4 mm.
  function leTru(k) { return k.bo ? Math.min(k.bo, k.h / 2 - 0.01, k.d / 2 - 0.01) : Math.min(0.04, Math.min(k.d, k.h) / 4); }

  // Một khối đặc → hình Bullet tương ứng (đặt tại gốc, chưa quay)
  function hinhKhoi(k, rac) {
    let hinh;
    if (k.k == 'hop') {
      let v = bv([k.kt[0] / 2, k.kt[1] / 2, k.kt[2] / 2]); hinh = new Ammo.btBoxShape(v); Ammo.destroy(v);
      // hộp mỏng (dây, tôn): lề mặc định 0,04 lớn hơn nửa bề dày, phải thu nhỏ lề
      hinh.setMargin(Math.min(0.04, Math.min(k.kt[0], k.kt[1], k.kt[2]) / 4));
    } else if (k.k == 'tru') {
      let v = bv([k.d / 2, k.h / 2, k.d / 2]); hinh = new Ammo.btCylinderShape(v); Ammo.destroy(v);
      hinh.setMargin(leTru(k));
    } else if (k.k == 'cau') {
      hinh = new Ammo.btSphereShape(k.d / 2);
    } else if (k.k == 'lang') {
      hinh = new Ammo.btConvexHullShape();
      // Bullet cộng lề ra ngoài khối lồi, nên lùi các đỉnh vào trong đúng bằng lề
      let tam = [0, 0, 0];
      k.dinh.forEach((p) => { tam = V.cong(tam, V.nhan(p, 1 / k.dinh.length)); });
      k.dinh.forEach(function(p, i) {
        let d = V.tru(p, tam), l = V.dai(d);
        let q = V.cong(tam, V.nhan(d, Math.max(0, l - LE_LOI) / (l || 1)));
        let v = bv(q); hinh.addPoint(v, i == k.dinh.length - 1); Ammo.destroy(v);
      });
      hinh.setMargin(LE_LOI);
    } else throw new Error('Khối lạ: ' + k.k);
    rac.push(hinh);
    return hinh;
  }

  // Nhiều khối (trong cùng một hệ trục) → hình ghép, gốc toạ độ dời về điểm goc (trọng tâm)
  function hinhGhep(dsKhoi, goc) {
    let rac = [], ghep = new Ammo.btCompoundShape(true);
    let tf = new Ammo.btTransform();
    for (let k of dsKhoi) {
      if (k.trong) continue;     // khối nằm hẳn trong khối khác: không cần hình va chạm riêng
      let hinh = hinhKhoi(k, rac);
      let p = V.tru(k.vt, goc);
      tf.setIdentity();
      let o = bv(p), q = new Ammo.btQuaternion(k.q[0], k.q[1], k.q[2], k.q[3]);
      tf.setOrigin(o); tf.setRotation(q);
      ghep.addChildShape(tf, hinh);
      Ammo.destroy(o); Ammo.destroy(q);
    }
    Ammo.destroy(tf);
    return { hinh: ghep, rac: rac };
  }

  // Hình đơn: vật thể chỉ có một khối va chạm đặt đúng trọng tâm (bánh xe, viên bi) thì dùng thẳng hình đó,
  // không bọc trong hình ghép. Lí do: với hình ghép, Bullet (bản trong Ammo) thử hộp bao của từng khối con
  // mà không cộng khoảng dung sai tiếp xúc; vật đang tựa đúng lên mặt sân (khoảng hở bằng 0) thỉnh thoảng
  // mất tiếp xúc trong một bước rồi rơi g·h² ≈ 0,017 cm. Đo được ở viên bi: rung 0,16 mm mỗi 1,1 cm lăn.
  // Hình đơn đi qua đường va chạm lồi–lồi của Bullet, có dung sai tiếp xúc, nên không bị như vậy.
  function hinhVat(dsKhoi, goc) {
    let ds = dsKhoi.filter((k) => !k.trong);
    let k = ds[0];
    if (ds.length == 1 && V.dai(V.tru(k.vt, goc)) < 1e-9) {
      if (k.k == 'cau') return { hinh: new Ammo.btSphereShape(k.d / 2), rac: [] };
      if (k.k == 'tru' && !k.xoay) {
        let r = k.d / 2, n = k.h / 2;
        let v = bv(k.truc == 'x' ? [n, r, r] : k.truc == 'z' ? [r, r, n] : [r, n, r]);
        let hinh = k.truc == 'x' ? new Ammo.btCylinderShapeX(v) : k.truc == 'z' ? new Ammo.btCylinderShapeZ(v) : new Ammo.btCylinderShape(v);
        Ammo.destroy(v);
        hinh.setMargin(leTru(k));
        return { hinh: hinh, rac: [] };
      }
    }
    return hinhGhep(dsKhoi, goc);
  }

  // ---------- Vật thể ----------
  // mesh: nút gốc (không có parent) đã đặt đúng vị trí và hướng; I: [Ixx, Iyy, Izz] quanh trọng tâm
  function taoVat(scene, mesh, ghep, m, I, maSat, nay) {
    let pl = plugin(scene);
    pl.onCreateCustomShape = function() { return ghep.hinh; };
    let imp = new BABYLON.PhysicsImpostor(mesh, BABYLON.PhysicsImpostor.CustomImpostor,
      { mass: m, friction: maSat, restitution: nay == null ? 0.1 : nay }, scene);
    pl.onCreateCustomShape = null;
    mesh.physicsImpostor = imp;
    let body = imp.physicsBody;
    let v = bv(I); body.setMassProps(m, v); body.updateInertiaTensor(); Ammo.destroy(v);
    let g = bv([0, -G, 0]); body.setGravity(g); Ammo.destroy(g);
    body.setDamping(0, 0);
    body.setActivationState(4);          // không cho "ngủ": motor và cảm biến cần vật thể luôn hoạt động
    imp._pluginData.toDispose = imp._pluginData.toDispose.concat(ghep.rac);
    return imp;
  }

  function docQuay(body) {
    let r = body.getWorldTransform().getRotation();
    return [r.x(), r.y(), r.z(), r.w()];
  }
  function viTriVat(body) {
    let o = body.getWorldTransform().getOrigin();
    return [o.x(), o.y(), o.z()];
  }
  function docVanToc(body) {
    let v = body.getLinearVelocity();
    return [v.x(), v.y(), v.z()];
  }
  // Vận tốc của điểm p (toạ độ sân) gắn với vật thể
  function vanTocDiem(body, com, p) {
    return V.cong(docVanToc(body), V.co(docVanTocGoc(body), V.tru(p, viTriVat(body))));
  }
  function docVanTocGoc(body) {
    let w = body.getAngularVelocity();
    return [w.x(), w.y(), w.z()];
  }

  // ---------- Motor DC có encoder ----------
  // Đặc tính tại trục ra:  mô-men = momenKet × (u − ω / ω0),  u ∈ [−1, 1] là độ rộng xung PWM.
  // Thực hiện bằng motor của khớp bản lề: tốc độ đích u·ω0, xung lực tối đa mỗi bước bằng
  // mô-men theo đặc tính × thời gian bước. Khi tải nặng, bánh quay chậm lại đúng theo đường đặc tính;
  // khi kẹt, mô-men đạt cực đại momenKet.
  function DongCo(ts, khop, dau) {
    let self = this;
    this.ts = ts;
    this.w0 = ts.tocDoKhongTai * RAD;        // rad/s
    this.goc = 0;                            // rad, góc bánh so với thân (encoder)
    this.omega = 0;                          // rad/s
    this.u = 0;                              // PWM đang cấp
    this.momen = 0;                          // g·cm²/s², mô-men motor đang tạo (ước lượng theo đặc tính)
    this.cheDo = 'tha';                      // 'tocDo' | 'giu' | 'phanh' | 'tha'
    this.dich = 0;                           // rad/s (chế độ tocDo) hoặc rad (chế độ giu)
    this.tich = 0;                           // phần tích phân của bộ điều khiển tốc độ
    this.heSo = 1;                           // motor yếu/mạnh hơn danh định (1 = chuẩn)
    // Quay tới góc đích (chế độ tocDo): đặt gocDung (rad) thì bộ điều khiển tự giảm tốc theo
    // v = √(2·a·quãng còn lại) rồi giữ đúng góc đó, như bộ điều khiển motor có encoder.
    this.gocDung = null;
    this.giaTocHam = 1500 * RAD;             // rad/s²
    this.vungGiu = 3 * RAD;                  // còn cách đích ít hơn thế này thì chuyển sang giữ vị trí

    this.buoc = function(h, omega) {
      self.omega = omega;
      self.goc += omega * h;
      let w0 = self.w0 * self.heSo, Ts = ts.momenKet * self.heSo, Tf = ts.momenMaSat;
      let u = 0, capDien = true;
      let cheDo = self.cheDo, dich = self.dich;
      // lệnh hỏng (NaN): dừng hãm thay vì để NaN làm hướng mô-men ngược và xung lực vô nghĩa
      if (!isFinite(dich)) { cheDo = 'giu'; dich = self.goc; self.dich = dich; self.cheDo = 'giu'; }
      if (!isFinite(self.tich)) self.tich = 0;
      if (cheDo == 'tocDo' && self.gocDung != null) {
        let con = self.gocDung - self.goc, xa = Math.abs(con);
        if (xa < self.vungGiu) { cheDo = 'giu'; dich = self.gocDung; }
        else { let v = Math.min(Math.abs(dich), Math.sqrt(2 * self.giaTocHam * xa)); dich = con >= 0 ? v : -v; }
      }
      if (cheDo == 'tocDo') {
        // PI theo tốc độ đo từ encoder, cộng phần bù thẳng (PWM ứng với tốc độ không tải)
        let e = (dich - omega) / w0;
        let thu = dich / w0 + 4 * e + self.tich;
        // chống tích luỹ quá mức: khi PWM đã kịch thì không cộng dồn thêm theo chiều đó
        if (Math.abs(thu) < 1 || thu * e < 0) self.tich = Math.max(-0.6, Math.min(0.6, self.tich + 40 * e * h));
        u = dich / w0 + 4 * e + self.tich;
      } else if (cheDo == 'giu') {
        u = 12 * (dich - self.goc) - 0.4 * omega;
        self.tich = 0;
      } else {
        capDien = false; self.tich = 0;
      }
      u = Math.max(-1, Math.min(1, u));
      self.u = capDien ? u : 0;
      let dichKhop, xungMax;
      if (capDien) {
        let T = Ts * (u - omega / w0);
        self.momen = T;
        dichKhop = (T >= 0 ? 1 : -1) * 4 * self.w0;     // kéo về phía mô-men; giới hạn thật là xung lực
        xungMax = Math.abs(T) * h;
      } else if (self.cheDo == 'phanh') {
        // chập hai cực motor: sức phản điện động hãm tỉ lệ với tốc độ, cộng ma sát hộp số
        self.momen = -Ts * omega / w0;
        dichKhop = 0; xungMax = (Math.abs(self.momen) + Tf) * h;
      } else {
        self.momen = 0;
        dichKhop = 0; xungMax = Tf * h;                // thả trôi: chỉ còn ma sát hộp số
      }
      khop.enableAngularMotor(true, dau * dichKhop, xungMax);
    };
  }

  // ---------- Bánh có con lăn (omni, mecanum) ----------
  // Con lăn quay tự do quanh trục của nó, nên tại điểm chạm, mặt sân chỉ đẩy được bánh theo phương trục con lăn d
  // (ma sát Coulomb, |F| ≤ μN). Theo phương vuông góc e (con lăn lăn đi) chỉ còn lực cản lăn rất nhỏ của ổ con lăn.
  //   d = cosγ·a + chieu·sinγ·(a × u), chiếu lên mặt tiếp xúc; a: trục bánh, u: từ tâm bánh tới điểm chạm,
  //   γ: góc giữa trục con lăn và trục bánh (mecanum 45°, omni 90°).
  // Bullet không cho đặt phương ma sát riêng ở từng điểm chạm (Ammo không lộ m_lateralFrictionDir1), còn ma sát
  // dị hướng của Bullet tính theo hệ trục quay theo bánh, nên chỉ đúng với omni. Vì vậy hình va chạm của bánh để
  // ma sát 0 (Bullet chỉ lo lực pháp tuyến), còn ma sát con lăn và motor bánh được giải ở đây, trước mỗi bước:
  //   - Xe coi như một vật rắn (thân + các bánh, khối lượng M, quán tính I quanh trọng tâm chung) cộng thêm mỗi
  //     bánh một bậc tự do quay quanh trục (quán tính J gồm cả rôto quy về trục bánh).
  //   - Lặp kiểu Gauss–Seidel (như bộ giải của Bullet): motor kéo tốc độ quay tương đối của bánh về tốc độ đích,
  //     xung lực tối đa theo đặc tính motor; ma sát kéo vận tốc trượt tại điểm chạm theo d về 0, tối đa μ·N·h, với
  //     N·h là xung lực pháp tuyến Bullet vừa tính ở bước trước.
  //   - Cuối cùng chia xung lực cho từng vật thể sao cho cả xe nhận đúng thay đổi vận tốc chung (không để khớp
  //     bản lề phải kéo bánh theo thân, tránh trễ một bước).
  function GiaiConLan(world, xe, banLap, kl) {
    const M3 = H.M;
    const SO_VONG = 12;
    let than = xe.than.physicsBody, tamThan = kl.than.tam;
    let ds = [{ body: than, m: kl.than.m, I: [kl.than.I[0][0], kl.than.I[1][1], kl.than.I[2][2]], tam: tamThan }];
    xe.banh.forEach((b) => ds.push({ body: b.body, m: b.m, I: b.I, tam: b.moTa.tam, banh: b }));
    // trọng tâm chung (hệ xe) và tenxơ quán tính quanh nó
    let Mt = 0, P = [0, 0, 0];
    ds.forEach((v) => { Mt += v.m; P = V.cong(P, V.nhan(v.tam, v.m)); });
    P = V.nhan(P, 1 / Mt);
    let IA = M3.cheo(0, 0, 0);
    ds.forEach((v) => { IA = M3.cong(IA, M3.cong(M3.cheo(v.I[0], v.I[1], v.I[2]), M3.songSong(v.m, V.tru(v.tam, P)))); });
    let IAn = nghich3(IA);
    let conTro = new Map();
    ds.forEach((v) => conTro.set(Ammo.getPointer(v.body), v));
    let cuaXe = (ptr) => conTro.has(ptr) || [xe.bi, xe.canGat, xe.servo].some((imp) => imp && Ammo.getPointer(imp.physicsBody) == ptr) ||
      Object.keys(xe.vatPhu || {}).some((k) => Ammo.getPointer(xe.vatPhu[k].body) == ptr);
    const nhanM = (A, v) => [A[0][0] * v[0] + A[0][1] * v[1] + A[0][2] * v[2], A[1][0] * v[0] + A[1][1] * v[1] + A[1][2] * v[2], A[2][0] * v[0] + A[2][1] * v[1] + A[2][2] * v[2]];
    this.diemCham = [];            // để kiểm tra và vẽ: [{ banh, p, n, d, N }]

    this.giai = function(h) {
      let qT = docQuay(than), qN = Q.lienHop(qT);
      let IAnW = (v) => Q.quay(qT, nhanM(IAn, Q.quay(qN, v)));            // I⁻¹ của cả xe, trong hệ sân
      let pT = viTriVat(than), Pw = V.cong(pT, Q.quay(qT, V.tru(P, tamThan)));
      let wT = docVanTocGoc(than);
      // trạng thái từng bánh
      let banh = xe.banh.map(function(b) {
        let a = Q.quay(qT, b.truc), c = viTriVat(b.body), w = docVanTocGoc(b.body);
        return { b: b, a: a, c: c, v: docVanToc(b.body), w: w, s: V.cham(V.tru(w, wT), a), dS: 0, Pm: 0 };
      });
      // điểm chạm của bánh có con lăn, lấy từ các cặp va chạm Bullet vừa tìm
      let cham = [];
      let disp = world.getDispatcher(), soCap = disp.getNumManifolds();
      for (let k = 0; k < soCap; k++) {
        let mf = disp.getManifoldByIndexInternal(k);
        let p0 = Ammo.getPointer(mf.getBody0()), p1 = Ammo.getPointer(mf.getBody1());
        let v0 = conTro.get(p0), v1 = conTro.get(p1);
        let vB = v0 && v0.banh && v0.banh.moTa.conLan ? v0 : v1 && v1.banh && v1.banh.moTa.conLan ? v1 : null;
        if (!vB) continue;
        let laA = vB === v0, ptrKhac = laA ? p1 : p0;
        if (cuaXe(ptrKhac)) continue;
        let khac = Ammo.castObject(laA ? mf.getBody1() : mf.getBody0(), Ammo.btRigidBody);
        let dong = !khac.isStaticOrKinematicObject();
        let st = banh[xe.banh.indexOf(vB.banh)], cl = vB.banh.moTa.conLan;
        for (let j = 0, nc = mf.getNumContacts(); j < nc; j++) {
          let cp = mf.getContactPoint(j);
          if (cp.getDistance() > 0.02) continue;
          let pw = laA ? cp.getPositionWorldOnA() : cp.getPositionWorldOnB(), nB = cp.get_m_normalWorldOnB();
          let p = [pw.x(), pw.y(), pw.z()], n = laA ? [nB.x(), nB.y(), nB.z()] : [-nB.x(), -nB.y(), -nB.z()];
          let N = Math.max(0, cp.getAppliedImpulse());
          let r = V.tru(p, st.c), u = V.tru(r, V.nhan(st.a, V.cham(r, st.a)));
          if (V.dai(u) < 1e-6) continue;
          u = V.donVi(u);
          let g = cl.goc * RAD;
          let d = V.cong(V.nhan(st.a, Math.cos(g)), V.nhan(V.co(st.a, u), cl.chieu * Math.sin(g)));
          d = V.tru(d, V.nhan(n, V.cham(d, n)));
          if (V.dai(d) < 1e-6) continue;
          d = V.donVi(d);
          let e = V.donVi(V.co(n, d));
          let vKhac = [0, 0, 0], tamKhac = null;
          if (dong) {
            let o = khac.getWorldTransform().getOrigin(); tamKhac = [o.x(), o.y(), o.z()];
            let lv = khac.getLinearVelocity(), av = khac.getAngularVelocity();
            vKhac = V.cong([lv.x(), lv.y(), lv.z()], V.co([av.x(), av.y(), av.z()], V.tru(p, tamKhac)));
          }
          // vận tốc thật của điểm trên bánh tại chỗ chạm (so với vật kia)
          let v0c = V.tru(V.cong(st.v, V.co(st.w, r)), vKhac);
          let rP = V.tru(p, Pw);
          let mot = function(huong, mu) {
            let rx = V.co(rP, huong), tau = V.cham(st.a, V.co(r, huong));
            return { u: huong, rx: rx, tau: tau, mu: mu, J: 0,
              K: 1 / (1 / Mt + V.cham(rx, IAnW(rx)) + tau * tau / st.b.J) };
          };
          cham.push({ st: st, p: p, n: n, rP: rP, r: r, v0: v0c, N: N, khac: dong ? khac : null, tamKhac: tamKhac,
            d: mot(d, cl.maSat), e: mot(e, cl.maSatLan) });
        }
      }
      // Gauss–Seidel trên vận tốc thay đổi của cả xe: dV, dW và dS (tốc độ quay tương đối) của từng bánh
      let dV = [0, 0, 0], dW = [0, 0, 0];
      let moTor = banh.filter((st) => st.b.motor);
      // motor đẩy bánh và thân ngược chiều nhau: tốc độ quay tương đối đổi λ/J, cả xe nhận mô-men phản −λ·a
      for (let vong = 0; vong < SO_VONG; vong++) {
        for (let st of moTor) {
          let m = st.b.motor;
          let lam = st.b.J * (m.wDich - (st.s + st.dS));
          let cu = st.Pm; st.Pm = Math.max(-m.xungMax, Math.min(m.xungMax, cu + lam)); lam = st.Pm - cu;
          if (!lam) continue;
          st.dS += lam / st.b.J;
          dW = V.cong(dW, IAnW(V.nhan(st.a, -lam)));
        }
        for (let c of cham) for (let rb of [c.d, c.e]) {
          let vc = V.cong(V.cong(c.v0, dV), V.co(dW, c.rP));
          vc = V.cong(vc, V.nhan(V.co(c.st.a, c.r), c.st.dS));
          let lam = -V.cham(vc, rb.u) * rb.K;
          let gh = rb.mu * c.N, cu = rb.J;
          rb.J = Math.max(-gh, Math.min(gh, cu + lam)); lam = rb.J - cu;
          if (!lam) continue;
          dV = V.cong(dV, V.nhan(rb.u, lam / Mt));
          dW = V.cong(dW, IAnW(V.nhan(rb.rx, lam)));
          c.st.dS += lam * rb.tau / c.st.b.J;
        }
      }
      // chia thay đổi vận tốc cho từng vật thể: mỗi vật nhận m·(dV + dW × r) và I·dW (cộng phần quay của bánh)
      ds.forEach(function(v) {
        let body = v.body, q = docQuay(body), c = viTriVat(body);
        let lin = V.nhan(V.cong(dV, V.co(dW, V.tru(c, Pw))), v.m);
        let l = Q.quay(Q.lienHop(q), dW);
        let ang = Q.quay(q, [v.I[0] * l[0], v.I[1] * l[1], v.I[2] * l[2]]);
        if (v.banh) { let st = banh[xe.banh.indexOf(v.banh)]; ang = V.cong(ang, V.nhan(st.a, st.b.J * st.dS)); }
        body.activate();
        let a1 = bv(lin); body.applyCentralImpulse(a1); Ammo.destroy(a1);
        let a2 = bv(ang); body.applyTorqueImpulse(a2); Ammo.destroy(a2);
      });
      // phản lực lên vật động mà bánh đang đè hoặc đẩy
      let ghi = [];
      for (let c of cham) {
        let J = V.cong(V.nhan(c.d.u, c.d.J), V.nhan(c.e.u, c.e.J));
        if (c.khac) {
          let a1 = bv(V.nhan(J, -1)), a2 = bv(V.tru(c.p, c.tamKhac));
          c.khac.activate(); c.khac.applyImpulse(a1, a2); Ammo.destroy(a1); Ammo.destroy(a2);
        }
        ghi.push({ banh: xe.banh.indexOf(c.st.b), p: c.p, n: c.n, d: c.d.u, N: c.N / h, Fd: c.d.J / h, Fe: c.e.J / h });
      }
      this.diemCham = ghi;
    };
  }
  function nghich3(A) {
    let [a, b, c] = A[0], [d, e, f] = A[1], [g, hh, i] = A[2];
    let C = [[e * i - f * hh, -(b * i - c * hh), b * f - c * e], [-(d * i - f * g), a * i - c * g, -(a * f - c * d)], [d * hh - e * g, -(a * hh - b * g), a * e - b * d]];
    let det = a * C[0][0] + b * C[1][0] + c * C[2][0];
    return C.map((h) => h.map((x) => x / det));
  }

  // ---------- Xe ----------
  // banLap, kl: từ SRALinhKien.lapXe / tinhXe.  nut: { than, banh: [mesh], bi, canGat } các nút gốc đã đặt chỗ.
  function Xe(scene, banLap, kl, nut) {
    let self = this;
    let pl = plugin(scene), world = pl.world;
    this.scene = scene;
    this.khop = [];
    this.dongCo = [];
    this.banh = [];
    this.thoiGian = 0;
    this.truocBuoc = [];     // hàm (h) gọi trước mỗi bước vật lí nhỏ
    this.sauBuoc = [];

    let giai = world.getSolverInfo();
    giai.set_m_numIterations(SO_LAN_GIAI);
    // Sửa lún bằng xung "tách riêng" (chỉ dời vị trí, không cộng vào vận tốc) cho mọi tiếp xúc, kể cả lún rất nông;
    // mặc định Bullet đẩy vật lún nông ra bằng vận tốc thật, tức là bơm thêm năng lượng vào xe đang đứng yên.
    giai.set_m_splitImpulse(1);
    giai.set_m_splitImpulsePenetrationThreshold(1);

    // Thân: tổ hợp mọi khối của mọi chi tiết gắn cứng vào khung
    let dsKhoi = [];
    banLap.than.forEach((ct) => { dsKhoi = dsKhoi.concat(ct.khoi); });
    let I = kl.than.I;
    this.than = taoVat(scene, nut.than, hinhGhep(dsKhoi, kl.than.tam), kl.than.m, [I[0][0], I[1][1], I[2][2]], 0.4, 0.2);
    let thanBody = this.than.physicsBody;

    function themKhop(k) {
      world.addConstraint(k, true);       // true: hai vật nối khớp không va chạm với nhau
      self.khop.push(k);
      return k;
    }

    // Bánh: khớp bản lề quanh trục x của xe
    banLap.banh.forEach(function(b, i) {
      let klb = kl.banh[i];
      let Ib = [klb.I[0][0] + klb.quanTinhRoto, klb.I[1][1], klb.I[2][2]];
      let imp = taoVat(scene, nut.banh[i], hinhVat(b.khoi, [0, 0, 0]), klb.m, Ib, b.maSat, 0.1);
      let pA = bv(V.tru(b.tam, kl.than.tam)), pB = bv([0, 0, 0]), aA = bv(b.truc), aB = bv(b.truc);
      let khop = themKhop(new Ammo.btHingeConstraint(thanBody, imp.physicsBody, pA, pB, aA, aB, true));
      [pA, pB, aA, aB].forEach((x) => Ammo.destroy(x));
      let ghi = { imp: imp, body: imp.physicsBody, khop: khop, truc: b.truc, moTa: b, J: Ib[0], I: Ib, m: klb.m };
      // Bánh có con lăn: motor không chạy bằng motor khớp của Bullet mà cùng bộ giải ma sát con lăn bên dưới
      // (giaiConLan), để lực motor và lực ma sát được giải cùng nhau trong mỗi bước như Bullet vẫn làm với bánh thường.
      if (b.conLan) {
        ghi.motor = { wDich: 0, xungMax: 0 };
        ghi.dongCo = new DongCo(b.dongCo, { enableAngularMotor: function(bat, w, x) { ghi.motor.wDich = w; ghi.motor.xungMax = bat ? x : 0; } }, 1);
      } else ghi.dongCo = new DongCo(b.dongCo, khop, 1);
      self.dongCo.push(ghi.dongCo);
      self.banh.push(ghi);
    });
    let banhConLan = self.banh.filter((b) => b.moTa.conLan);
    if (banhConLan.length) self.conLan = new GiaiConLan(world, self, banLap, kl);

    // Bi tự do: quả cầu thép lăn tự do, giữ trong vỏ bằng khớp cầu
    if (banLap.bi && nut.bi) {
      let ghep = hinhVat([H.chuanHoa({ k: 'cau', d: banLap.bi.d })], [0, 0, 0]);
      this.bi = taoVat(scene, nut.bi, ghep, kl.bi.m, [kl.bi.I, kl.bi.I, kl.bi.I], banLap.bi.maSat, 0.1);
      let pA = bv(V.tru(banLap.bi.tam, kl.than.tam)), pB = bv([0, 0, 0]);
      themKhop(new Ammo.btPoint2PointConstraint(thanBody, this.bi.physicsBody, pA, pB));
      Ammo.destroy(pA); Ammo.destroy(pB);
    }

    // Tấm cản: bản lề có giới hạn góc và lò xo
    if (banLap.canGat && nut.canGat) {
      let cg = banLap.canGat, klc = kl.canGat;
      let Ic = klc.I;
      this.canGat = taoVat(scene, nut.canGat, hinhGhep(cg.khoi, klc.tam), klc.m, [Ic[0][0], Ic[1][1], Ic[2][2]], 0.4, 0.1);
      let pA = bv(V.tru(cg.tam, kl.than.tam)), pB = bv(V.nhan(klc.tam, -1)), aA = bv(cg.truc), aB = bv(cg.truc);
      let khop = themKhop(new Ammo.btHingeConstraint(thanBody, this.canGat.physicsBody, pA, pB, aA, aB, true));
      [pA, pB, aA, aB].forEach((x) => Ammo.destroy(x));
      this.khopCanGat = khop;
      this.gocCanGat = -cg.gocNghi;
      this.truocBuoc.push(function(h) {
        // lò xo của công tắc ép tấm cản ra phía trước (mô-men gần như không đổi trong hành trình ngắn)
        khop.enableAngularMotor(true, self.dauCanGat * 8, cg.lucLoXo * cg.tayDon * h);
      });
    }

    // Servo: tay quay và cảm biến trên đó là một vật thể, nối với thân bằng bản lề quanh trục servo.
    // Motor của khớp chạy theo đặc tính SG90 qua bộ điều khiển giữ góc như motor bánh (DongCo).
    if (banLap.servo && nut.servo) {
      let sv = banLap.servo, kls = kl.servo, Is = kls.I;
      // quán tính rôto motor quy về trục ra (nhân tỉ số truyền bình phương) cộng theo phương trục servo:
      // tay quay rất nhẹ nên chính rôto quyết định servo tăng tốc nhanh chậm ra sao
      let J = sv.dongCo.quanTinhRoto * sv.dongCo.tiSoTruyen * sv.dongCo.tiSoTruyen, a = sv.truc;
      this.servo = taoVat(scene, nut.servo, hinhGhep(sv.khoi, kls.tam), kls.m,
        [Is[0][0] + J * a[0] * a[0], Is[1][1] + J * a[1] * a[1], Is[2][2] + J * a[2] * a[2]], 0.4, 0.1);
      let pA = bv(V.tru(sv.tam, kl.than.tam)), pB = bv(V.nhan(kls.tam, -1)), aA = bv(sv.truc), aB = bv(sv.truc);
      let khop = themKhop(new Ammo.btHingeConstraint(thanBody, this.servo.physicsBody, pA, pB, aA, aB, true));
      [pA, pB, aA, aB].forEach((x) => Ammo.destroy(x));
      this.khopServo = khop;
      this.dongCoServo = new DongCo(sv.dongCo, khop, 1);
      let body = this.servo.physicsBody, dc = this.dongCoServo;
      this.truocBuoc.push(function(h) {
        let qThan = docQuay(thanBody), truc = Q.quay(qThan, sv.truc);
        dc.buoc(h, V.cham(V.tru(docVanTocGoc(body), docVanTocGoc(thanBody)), truc));
      });
    }

    // Cơ cấu công tác: đoạn tay (bản lề có motor N20), xe trượt (khớp trượt, motor N20 qua bánh răng – thanh răng),
    // hai hàm kẹp (khớp trượt, servo SG90 chia mô-men cho hai hàm qua bánh răng và hai thanh răng). Mỗi vật nối với vật mang nó.
    this.vatPhu = {};
    (banLap.vatPhu || []).forEach(function(v) {
      let k = kl.vatPhu[v.id], I = k.I, a = v.truc;
      let me = v.me == 'than' ? { body: thanBody, com: kl.than.tam } : self.vatPhu[v.me];
      let com = V.cong(v.tam, k.tam);
      // quán tính rôto quy về trục khớp (bản lề): như servo, rôto quyết định khớp tăng tốc nhanh chậm
      let J = v.kieu == 'banLe' && v.dongCo ? v.dongCo.quanTinhRoto * v.dongCo.tiSoTruyen * v.dongCo.tiSoTruyen : 0;
      let imp = taoVat(scene, nut.vatPhu[v.id], hinhGhep(v.khoi, k.tam), k.m,
        [I[0][0] + J * a[0] * a[0], I[1][1] + J * a[1] * a[1], I[2][2] + J * a[2] * a[2]], v.kep ? 0.9 : 0.4, 0.05);
      let body = imp.physicsBody;
      let ghi = { id: v.id, imp: imp, body: body, com: com, moTa: v, me: me };
      self.vatPhu[v.id] = ghi;
      if (v.kieu == 'banLe') {
        let pA = bv(V.tru(v.tam, me.com)), pB = bv(V.nhan(k.tam, -1)), aA = bv(a), aB = bv(a);
        let khop = themKhop(new Ammo.btHingeConstraint(me.body, body, pA, pB, aA, aB, true));
        [pA, pB, aA, aB].forEach((x) => Ammo.destroy(x));
        ghi.khop = khop;
        if (v.gioiHan) {
          let lo = v.gioiHan[0] * RAD, hi = v.gioiHan[1] * RAD;
          // góc bản lề của Bullet cùng chiều quay dương quanh trục khớp (xem tấm cản bên dưới)
          khop.setLimit(lo, hi, 0.9, 0.3, 1.0);
        }
        if (v.dongCo) {
          let dc = new DongCo(v.dongCo, khop, 1);
          ghi.dongCo = dc;
          self.truocBuoc.push(function(h) {
            let truc = Q.quay(docQuay(me.body), a);
            dc.buoc(h, V.cham(V.tru(docVanTocGoc(body), docVanTocGoc(me.body)), truc));
          });
        }
      } else {
        // khớp trượt dọc trục a (trục x của hai khung khớp), không xoay
        let qK = Q.tuTruc(a, Math.abs(a[1]) > 0.9 ? [-1, 0, 0] : [0, 1, 0], V.co(a, Math.abs(a[1]) > 0.9 ? [-1, 0, 0] : [0, 1, 0]));
        let khung = function(p) {
          let t = new Ammo.btTransform(); t.setIdentity();
          let o = bv(p); t.setOrigin(o); Ammo.destroy(o);
          let r = new Ammo.btQuaternion(qK[0], qK[1], qK[2], qK[3]); t.setRotation(r); Ammo.destroy(r);
          return t;
        };
        let fA = khung(V.tru(v.tam, me.com)), fB = khung(V.nhan(k.tam, -1));
        let khop = themKhop(new Ammo.btSliderConstraint(me.body, body, fA, fB, true));
        Ammo.destroy(fA); Ammo.destroy(fB);
        // Ray chỉ giữ xe trượt đi thẳng; hai đầu hành trình do khối dưới tự chặn (giới hạn của Bullet đặt rộng)
        khop.setLowerLinLimit(-100); khop.setUpperLinLimit(100);
        khop.setLowerAngLimit(0); khop.setUpperAngLimit(0);
        ghi.khop = khop;
        // Motor qua bánh răng bán kính r: DongCo làm việc với góc bánh răng (θ = x / r); "motor của khớp" ở đây là
        // xung lực đặt trực tiếp lên hai vật theo trục trượt, tối đa bằng mô-men × thời gian bước ÷ r.
        // Bánh răng ảo mang quán tính rôto quy về trục ra (Ip). Mỗi bước: motor tác dụng lên bánh răng ảo như motor
        // khớp của Bullet (tốc độ đích, xung lực tối đa), rồi nối bánh răng với xe trượt bằng xung lực ràng buộc v = r·ω
        // (khối lượng hiệu dụng 1/(1/m + r²/Ip)); phản lực lên vật mang ray. Trọng lượng xe trượt truyền ngược về motor.
        let r = v.banKinh, m = k.m, Ip = v.dongCo.quanTinhRoto * v.dongCo.tiSoTruyen * v.dongCo.tiSoTruyen;
        let mHd = 1 / (1 / m + r * r / Ip), dA = V.tru(v.tam, me.com), dB = V.nhan(k.tam, -1);
        let wP = 0, xP = 0, S0 = v.gioiHan[0], S1 = v.gioiHan[1], hBuoc = 1 / 240;
        const vTruot = (truc) => V.cham(V.tru(docVanToc(body), vanTocDiem(me.body, me.com, viTriVat(body))), truc);
        const doDoi = (qA, truc) => V.cham(V.tru(V.cong(viTriVat(body), Q.quay(docQuay(body), dB)), V.cong(viTriVat(me.body), Q.quay(qA, dA))), truc);
        let khopGia = {
          enableAngularMotor: function(bat, wDich, xungMax) {
            let xm = Math.max(-xungMax, Math.min(xungMax, Ip * (wDich - wP)));
            wP += xm / Ip;
            let qA = docQuay(me.body), truc = Q.quay(qA, a);
            let vt = vTruot(truc), x = doDoi(qA, truc), P;
            // vị trí bánh răng (quy ra cm) kéo xe trượt theo: bù trọng lực trong bước tới và phần lệch còn lại
            let vd = r * wP + Math.max(-5, Math.min(5, 0.3 * (xP - x) / hBuoc)), chan = false;
            let bu = (m + (ghi.taiKep || 0)) * 981 * hBuoc * truc[1];         // taiKep: gam vật đang nằm trong kẹp
            // hai đầu ray: chặn cứng (va chạm không nảy), kéo xe trượt về nếu lỡ vượt
            if (x <= S0 && vd <= 0) { vd = Math.min(0.5 * (S0 - x) / hBuoc, 20); chan = true; }
            else if (x >= S1 && vd >= 0) { vd = Math.max(0.5 * (S1 - x) / hBuoc, -20); chan = true; }
            if (chan) { wP = 0; xP = x; P = m * (vd - vt) + bu; }
            else { let Pr = mHd * (vd - vt); wP -= Pr * r / Ip; P = Pr + bu; wP -= bu * r / Ip; }
            if (Math.abs(P) < 1e-9) return;
            body.activate();
            let xung = bv(V.nhan(truc, P)); body.applyCentralImpulse(xung); Ammo.destroy(xung);
            let nguoc = bv(V.nhan(truc, -P)), rel = bv(V.tru(viTriVat(body), viTriVat(me.body)));
            me.body.applyImpulse(nguoc, rel); Ammo.destroy(nguoc); Ammo.destroy(rel);
          }
        };
        // Hàm kẹp: khối lượng rất nhỏ so với quán tính rôto, và phải ép được vào vật. Nối bánh răng ảo như trên thì lúc
        // bị vật chặn, hàm chỉ ép được vài chục gam còn rôto ảo vẫn quay. Ở đây rôto đi cứng theo hàm (ω đo từ hàm thật):
        // chạy tự do thì đặt đúng vận tốc rôto cho phép; bị chặn thì tăng dần lực ép, tối đa bằng lực của servo và
        // EP_TOI_DA (lớn hơn nữa thì hàm nhẹ sẽ nảy). Hai hàm chung một bánh răng: hàm đi trước chờ hàm kia.
        const EP_TOI_DA = 160;                 // cm/s mỗi bước, nhân khối lượng hàm (5 g): khoảng 200 gam lực
        let ep = 0, vLenh = 0, W0 = v.dongCo.tocDoKhongTai * RAD;
        let khopHam = {
          enableAngularMotor: function(bat, wDich, xungMax) {
            let qA = docQuay(me.body), truc = Q.quay(qA, a), vt = vTruot(truc), x = ghi.viTri, w = vt / r;
            let chieu = wDich > w ? 1 : -1, xm = chieu * Math.min(xungMax, Ip * Math.abs(wDich - w));
            let biChan = xungMax > 1 && (vLenh - vt) * chieu > 0.5 * Math.abs(vLenh) && Math.abs(vt) < 5;
            if (ghi.dangGiu && chieu < 0) ep = Math.min(10 * m, xungMax / r);       // vật đã được dẫn theo kẹp: chỉ cần áp nhẹ cho êm
            else ep = biChan ? Math.min(ep + 10 * m, xungMax / r, EP_TOI_DA * m) : 0;
            vLenh = r * Math.max(-W0, Math.min(W0, w + xm / Ip));
            let kia = Object.keys(self.vatPhu).map((i) => self.vatPhu[i]).find((g) => g !== ghi && g.moTa.kep);
            if (kia && kia.viTri != null && chieu * (x - kia.viTri) > 0.03) { vLenh = 0; ep = 0; }
            if (x <= S0 && vLenh <= 0) { vLenh = Math.min(0.5 * (S0 - x) / hBuoc, 20); ep = 0; }
            else if (x >= S1 && vLenh >= 0) { vLenh = Math.max(0.5 * (S1 - x) / hBuoc, -20); ep = 0; }
            let P = m * (vLenh - vt) + chieu * ep + m * 981 * hBuoc * truc[1];
            if (Math.abs(P) < 1e-9) return;
            body.activate();
            let xung = bv(V.nhan(truc, P)); body.applyCentralImpulse(xung); Ammo.destroy(xung);
            let nguoc = bv(V.nhan(truc, -P)), rel = bv(V.tru(viTriVat(body), viTriVat(me.body)));
            me.body.applyImpulse(nguoc, rel); Ammo.destroy(nguoc); Ammo.destroy(rel);
          }
        };
        let dc = new DongCo(v.dongCo, v.kep ? khopHam : khopGia, 1);
        ghi.dongCo = dc;
        if (v.kep) self.truocBuoc.push(function(h) {
          let qA = docQuay(me.body), truc = Q.quay(qA, a), w = vTruot(truc) / r;
          hBuoc = h; ghi.viTri = doDoi(qA, truc);
          dc.goc = ghi.viTri / r - w * h;
          dc.buoc(h, w);
        });
        else self.truocBuoc.push(function(h) {
          let qA = docQuay(me.body), truc = Q.quay(qA, a);
          hBuoc = h;
          // encoder đọc theo vị trí thật của xe trượt
          let x = doDoi(qA, truc);
          dc.goc = x / r - wP * h;
          xP = Math.max(S0, Math.min(S1, xP + r * wP * h));
          dc.buoc(h, wP);
        });
      }
    });

    this.kep = [];
    // Kẹp gắp: hàm phải chạy theo lệnh của hàm trái (chung một bánh răng), mỗi hàm tự đo vị trí của mình
    (banLap.tacDong || []).forEach(function(td) {
      if (td.loai != 'kep') return;
      let trai = self.vatPhu[td.vat[0]].dongCo, phai = self.vatPhu[td.vat[1]].dongCo;
      self.truocBuoc.unshift(function() {
        phai.cheDo = trai.cheDo; phai.dich = trai.dich; phai.gocDung = trai.gocDung; phai.heSo = trai.heSo;
      });
      td.dongCo = trai;
      self.kep.push({ moTa: td, ham: td.vat.map((id) => self.vatPhu[id]), me: self.vatPhu[td.vat[0]].me, giu: [], F: 0 });
    });

    // Nam châm điện: lực hút lên vật nhiễm từ (mesh.isMagnetic), phản lực lên vật mang nam châm
    this.namCham = [];
    (banLap.tacDong || []).forEach(function(td) {
      if (td.loai != 'namCham') return;
      let me = td.vat == 'than' ? { body: thanBody, com: kl.than.tam } : self.vatPhu[td.vat];
      self.namCham.push({ moTa: td, me: me, u: 0, vatHut: [] });
    });
    let NC = SRALinhKien.NAM_CHAM, vatTu = [], lanQuet = -1;
    function quetVatTu() {
      vatTu = scene.meshes.filter((m) => m.isMagnetic && m.physicsImpostor && m.physicsImpostor.physicsBody && m.physicsImpostor.mass > 0);
    }
    // Ma sát ở mặt nam châm. Lực giữ ở trên chỉ vừa đủ treo vật, nên bộ giải gần như không có phản lực để sinh
    // ma sát và vật treo trượt khỏi nam châm khi xe tăng tốc. Nam châm thật ép vật bằng cả lực hút Fh, mặt tiếp
    // xúc chịu được lực trượt tới μ·Fh và mômen tới khoảng μ·Fh·r, mặt vật tự xoay cho áp phẳng vào mặt hút. Phản lực đặt lại lên vật mang nam châm.
    const MU_NC = 0.3, R_NC = 1;
    function maSatMatHut(nc, m, b, pB, q, n, Fh, h) {
      let kl = m.physicsImpostor.mass, e = m.getBoundingInfo().boundingBox.extendSize;
      let wB = docVanTocGoc(b), r = V.tru(q, pB);
      let vB = V.cong(docVanToc(b), V.co(wB, r));
      let dv = V.tru(vanTocDiem(nc.me.body, nc.me.com, q), vB);
      let vt = V.tru(dv, V.nhan(n, V.cham(dv, n)));                        // phần trượt trong mặt hút
      let F = V.nhan(vt, 0.25 * kl / h), lon = V.dai(F), toiDa = MU_NC * Fh;
      if (lon > toiDa) F = V.nhan(F, toiDa / lon);
      let I = kl * (e.x * e.x + e.y * e.y + e.z * e.z) * 2 / 9;             // quán tính trung bình của khối hộp
      let qB = docQuay(b), mat = [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map((t) => Q.quay(qB, t))
        .reduce((a, t) => Math.abs(V.cham(t, n)) > Math.abs(V.cham(a, n)) ? t : a);
      if (V.cham(mat, n) > 0) mat = V.nhan(mat, -1);                        // mặt vật đang áp vào nam châm, hướng ra ngoài
      let M = V.cong(V.nhan(V.tru(docVanTocGoc(nc.me.body), wB), 0.25 * I / h), V.nhan(V.co(mat, V.nhan(n, -1)), 900 * I)), Ml = V.dai(M), Mt = toiDa * R_NC;
      if (Ml > Mt) M = V.nhan(M, Mt / Ml);
      let f = bv(F), rel = bv(r), mo = bv(M);
      b.applyForce(f, rel); b.applyTorque(mo);
      let fn = bv(V.nhan(F, -1)), reln = bv(V.tru(q, viTriVat(nc.me.body))), mn = bv(V.nhan(M, -1));
      nc.me.body.applyForce(fn, reln); nc.me.body.applyTorque(mn);
      [f, rel, mo, fn, reln, mn].forEach((x) => Ammo.destroy(x));
    }
    // Vật thép nhẹ đã áp phẳng vào mặt hút thì dính chặt (lực hút lớn gấp nhiều lần trọng lượng). Để bộ giải tự
    // cân lực hút với phản lực tiếp xúc thì vật rung, trôi ngang và nghiêng tới 25°. Vì vậy từ lúc áp phẳng, vật
    // được dẫn theo đúng chỗ của nó so với nam châm bằng cách đặt vận tốc trước mỗi bước con. Bị vật khác chặn
    // lại quá LECH_BUNG cm, hoặc ngắt điện, thì hết dính và trở về mô hình lực.
    const LECH_BUNG = 0.4, TREO_TOI_DA = 0.1;              // cm; phần lực giữ được dùng để treo vật
    function danTheo(nc, m, b, pMe, qMe, h, lech) {
      let g = nc.dinh, qd = Q.lienHop(qMe), pB = viTriVat(b), qB = docQuay(b);
      if (!g || g.mesh !== m) {
        nc.dinh = { mesh: m, p: Q.quay(qd, V.tru(pB, pMe)), q: Q.nhan(qd, qB) };
        return true;
      }
      let dp = V.tru(V.cong(pMe, Q.quay(qMe, g.p)), pB);
      if ((lech == null ? V.dai(dp) : lech) > LECH_BUNG) { nc.dinh = null; return false; }
      let dq = Q.nhan(Q.nhan(qMe, g.q), Q.lienHop(qB)), dau = dq[3] < 0 ? -2 : 2;
      let v = bv(V.nhan(dp, 1 / h)), w = bv([dq[0] * dau / h, dq[1] * dau / h, dq[2] * dau / h]);
      b.activate(); b.setLinearVelocity(v); b.setAngularVelocity(w);
      let kl = m.physicsImpostor.mass, f = bv([0, kl * 981, 0]), fn = bv([0, -kl * 981, 0]), o = bv([0, 0, 0]);
      let rel = bv(V.tru(pB, pMe));
      b.applyForce(f, o); nc.me.body.applyForce(fn, rel);
      [v, w, f, fn, o, rel].forEach((x) => Ammo.destroy(x));
      return true;
    }
    // Mặt vật có đang áp phẳng vào mặt hút không (n: hướng hút)
    function apPhang(b, n) {
      let qB = docQuay(b);
      return [[1, 0, 0], [0, 1, 0], [0, 0, 1]].some((t) => Math.abs(V.cham(Q.quay(qB, t), n)) > 0.998);
    }
    // Vật bị kẹp: để bộ giải tự cân ma sát ở hai má thì vật trôi dần rồi rơi sau khoảng 1 giây dù servo ép hết sức
    // (ma sát của Bullet chỉ kéo vận tốc trượt về 0, không kéo vật về chỗ cũ). Kẹp thật giữ được khi 2·μ·F ≥ trọng
    // lượng, F là lực ép của mỗi má. Vì vậy vật đang bị cả hai má ép mà đủ điều kiện đó thì được dẫn theo kẹp như
    // vật dính nam châm; không đủ (vật nặng, trơn, servo không ép) thì để Bullet cho nó tuột.
    const DU_KEP = 1.2;                                     // ma sát phải dư chừng này so với trọng lượng
    let vatTheoBody = new Map();
    function luoiCua(body) {
      let ptr = Ammo.getPointer(body), m = vatTheoBody.get(ptr);
      if (m && m.physicsImpostor && m.physicsImpostor.physicsBody === body && !m.isDisposed()) return m;
      m = scene.meshes.find((x) => x.physicsImpostor && x.physicsImpostor.physicsBody && Ammo.getPointer(x.physicsImpostor.physicsBody) == ptr);
      if (m) vatTheoBody.set(ptr, m);
      return m;
    }
    // Các vật động đang bị cả hai má ép (pháp tuyến chạm gần song song với phương kẹp n)
    function vatGiuaMa(kp, n) {
      let dsPtr = kp.ham.map((v) => Ammo.getPointer(v.body)), ds = new Map();
      let disp = world.getDispatcher(), soCap = disp.getNumManifolds();
      for (let i = 0; i < soCap; i++) {
        let mf = disp.getManifoldByIndexInternal(i);
        if (!mf.getNumContacts()) continue;
        let p0 = Ammo.getPointer(mf.getBody0()), p1 = Ammo.getPointer(mf.getBody1());
        let h0 = dsPtr.indexOf(p0), h1 = dsPtr.indexOf(p1);
        if ((h0 < 0) == (h1 < 0)) continue;
        let b = Ammo.castObject(h0 >= 0 ? mf.getBody1() : mf.getBody0(), Ammo.btRigidBody);
        if (b.isStaticOrKinematicObject()) continue;
        for (let j = 0; j < mf.getNumContacts(); j++) {
          let cp = mf.getContactPoint(j), nB = cp.get_m_normalWorldOnB();
          if (cp.getDistance() > 0.03 || Math.abs(V.cham([nB.x(), nB.y(), nB.z()], n)) < 0.9) continue;
          let p = Ammo.getPointer(b), x = ds.get(p) || { b: b, ben: [false, false] };
          x.ben[h0 >= 0 ? h0 : h1] = true; ds.set(p, x);
          break;
        }
      }
      return Array.from(ds.values()).filter((x) => x.ben[0] && x.ben[1]).map((x) => luoiCua(x.b)).filter((m) => m && !m.sraXe && m.physicsImpostor.mass > 0);
    }
    if (this.kep.length) this.truocBuoc.push(function(h) {
      for (let kp of self.kep) {
        let dc = kp.ham.map((v) => v.dongCo), r = kp.ham[0].moTa.banKinh;
        // lực ép của mỗi má (dyn), lấy trung bình trượt 20 ms: xe quay nhanh thì có bước hàm bị hất, mô-men đọc ra bằng 0
        kp.F += (Math.max(0, Math.min(-dc[0].momen, -dc[1].momen)) / r - kp.F) * Math.min(1, h / 0.02);
        let mo = dc[0].goc + dc[1].goc;
        // chỗ của vật mang kẹp ở cuối bước này: xe quay nhanh thì kẹp ở xa đi tới 0,5 cm mỗi bước, dẫn theo chỗ cũ sẽ trễ
        const buocToi = (p, q, body) => { let w = docVanTocGoc(body); return [V.cong(p, V.nhan(docVanToc(body), h)), Q.nhan(Q.truc(V.dai(w) > 1e-9 ? w : [0, 1, 0], V.dai(w) * h / RAD), q)]; };
        kp.ham.forEach((v) => { v.dangGiu = false; });
        if (kp.F < 981) { kp.giu = []; kp.me.taiKep = 0; continue; }
        let qMe = docQuay(kp.me.body), pMe = viTriVat(kp.me.body), [pToi, qToi] = buocToi(pMe, qMe, kp.me.body);
        // hàm đang chạy thì chưa kẹp xong: chỉ dò vật khi hai hàm đã bị chặn lại
        if (Math.abs(dc[0].omega) < 0.5 && Math.abs(dc[1].omega) < 0.5) {
          for (let m of vatGiuaMa(kp, Q.quay(qMe, kp.ham[1].moTa.truc))) {
            if (!kp.giu.some((g) => g.mesh === m)) kp.giu.push({ mesh: m, me: kp.me, dinh: null, mo: mo });
          }
        }
        kp.giu = kp.giu.filter(function(g) {
          let m = g.mesh, imp = m.physicsImpostor;
          if (m.isDisposed() || !imp || !imp.physicsBody || Math.abs(mo - g.mo) * r > 0.15) return false;
          let mu = kp.ham[0].imp.friction * imp.friction;                             // Bullet nhân hai hệ số ma sát
          if (2 * mu * kp.F < DU_KEP * imp.mass * 981) return false;
          if (!g.dinh) return danTheo(g, m, imp.physicsBody, pMe, qMe, h);
          // độ lệch để biết vật bị giật ra thì so với chỗ kẹp hiện giờ, không tính quãng xe sắp đi trong bước này
          let lech = V.dai(V.tru(V.cong(pMe, Q.quay(qMe, g.dinh.p)), viTriVat(imp.physicsBody)));
          return danTheo(g, m, imp.physicsBody, pToi, qToi, h, lech);
        });
        if (kp.giu.length) kp.ham.forEach((v) => { v.dangGiu = true; });
        kp.me.taiKep = kp.giu.reduce((t, g) => t + (g.dinh ? g.mesh.physicsImpostor.mass : 0), 0);
      }
    });
    if (this.namCham.length) this.truocBuoc.push(function(h) {
      if (self.thoiGian - lanQuet > 0.25) { quetVatTu(); lanQuet = self.thoiGian; }
      for (let nc of self.namCham) {
        nc.vatHut = [];
        if (!nc.u) { nc.dinh = null; continue; }
        let qMe = docQuay(nc.me.body), pMe = viTriVat(nc.me.body);
        let mat = V.cong(pMe, Q.quay(qMe, V.tru(nc.moTa.vt, nc.me.com))), n = Q.quay(qMe, nc.moTa.huong);
        let F0 = nc.u * nc.u * NC.lucGiu;
        for (let m of vatTu) {
          let b = m.physicsImpostor.physicsBody;
          let pB = viTriVat(b), qB = docQuay(b);
          // điểm gần mặt hút nhất trên hộp bao của vật (trong hệ riêng của vật)
          let e = m.getBoundingInfo().boundingBox.extendSize, sc = m.scaling || { x: 1, y: 1, z: 1 };
          let he = [e.x * Math.abs(sc.x), e.y * Math.abs(sc.y), e.z * Math.abs(sc.z)];
          let l = Q.quay(Q.lienHop(qB), V.tru(mat, pB));
          let gan = [0, 1, 2].map((i) => Math.max(-he[i], Math.min(he[i], l[i])));
          let q = V.cong(pB, Q.quay(qB, gan));
          let dv = V.tru(mat, q), d = V.dai(dv);
          if (d > NC.tamXa || V.cham(V.nhan(dv, -1), n) < -0.3) continue;      // xa quá, hoặc vật ở sau mặt hút
          let F = F0 * Math.pow(NC.a / (NC.a + d), 4);
          let daDinh = nc.dinh && nc.dinh.mesh === m;
          if ((daDinh || (!nc.dinh && d < 0.12 && apPhang(b, n))) && m.physicsImpostor.mass * 981 < TREO_TOI_DA * F0 && danTheo(nc, m, b, pMe, qMe, h)) {
            nc.vatHut.push({ mesh: m, d: d, F: m.physicsImpostor.mass * 981 });
            continue;
          }
          let huong = d > 0.05 ? V.nhan(dv, 1 / d) : V.nhan(n, -1);
          // Lực từ tăng rất nhanh khi khe hở nhỏ: trong một bước con không cho vật lao quá nửa khe hở còn lại
          // (không thì vật đâm vào mặt nam châm rồi bị bật ra). Áp sát thì lực chỉ vừa đủ giữ, tối đa bằng lực giữ thật.
          let vDen = V.cham(V.tru(docVanToc(b), vanTocDiem(nc.me.body, nc.me.com, q)), huong);
          F = Math.max(0, Math.min(F, m.physicsImpostor.mass * (0.5 * d / h - vDen) / h + m.physicsImpostor.mass * 981));
          let f = bv(V.nhan(huong, F)), rel = bv(V.tru(q, pB));
          b.activate(); b.applyForce(f, rel); Ammo.destroy(f); Ammo.destroy(rel);
          let fn = bv(V.nhan(huong, -F)), reln = bv(V.tru(mat, pMe));
          nc.me.body.applyForce(fn, reln); Ammo.destroy(fn); Ammo.destroy(reln);
          if (d < 0.3) maSatMatHut(nc, m, b, pB, q, n, F0 * Math.pow(NC.a / (NC.a + d), 4), h);
          nc.vatHut.push({ mesh: m, d: d, F: F });
        }
      }
    });

    // Chiều dương của góc bản lề theo quy ước của Bullet (đã đo: tấm cản bung ra là góc âm)
    this.dauCanGat = -1;

    // --- Bước vật lí chia nhỏ ---
    function buocNho(h) {
      let qThan = docQuay(thanBody), wThan = docVanTocGoc(thanBody);
      for (let b of self.banh) {
        let truc = Q.quay(qThan, b.truc);
        let w = docVanTocGoc(b.body);
        b.dongCo.buoc(h, V.cham(V.tru(w, wThan), truc));
      }
      for (let f of self.truocBuoc) f(h);
      if (self.conLan) self.conLan.giai(h);
      world.stepSimulation(h, 0);
      self.thoiGian += h;
      for (let f of self.sauBuoc) f(h);
    }

    let buocGoc = pl.executeStep.bind(pl);
    pl.executeStep = function(delta, impostors) {
      if (self.daHuy) return buocGoc(delta, impostors);
      for (let imp of impostors) {
        if (imp.soft) continue;
        imp.beforeStep();
        // Vật động của sân (khối, bóng, vật nhiễm từ) rơi với trọng lực thật như xe: GEARS đặt 98,1 cho cả sân
        if (!imp._sraG && imp.physicsBody && !imp.object.sraXe) {
          imp._sraG = true;
          if (imp.mass > 0) { let g = bv([0, -G, 0]); imp.physicsBody.setGravity(g); Ammo.destroy(g); }
        }
      }
      let n = Math.max(1, Math.min(BUOC_TOI_DA, Math.round(delta / BUOC)));
      let h = Math.min(delta / n, 1.5 * BUOC);
      for (let i = 0; i < n; i++) buocNho(h);
      for (let imp of impostors) {
        if (imp.soft) { pl._afterSoftStep(imp); continue; }
        imp.afterStep();
        if (imp._onPhysicsCollideCallbacks.length > 0 && pl._isImpostorInContact(imp)) {
          for (let cb of imp._onPhysicsCollideCallbacks) for (let khac of cb.otherImpostors) {
            if ((imp.physicsBody.isActive() || khac.physicsBody.isActive()) && pl._isImpostorPairInContact(imp, khac)) {
              imp.onCollide({ body: khac.physicsBody, point: pl._tmpContactPoint });
              khac.onCollide({ body: imp.physicsBody, point: pl._tmpContactPoint });
            }
          }
        }
      }
    };

    // Góc tấm cản (độ; 0 = ép sát, −gocNghi = bung hết), đọc từ hướng của hai vật thể
    this.docGocCanGat = function() {
      if (!self.canGat) return null;
      let q = Q.nhan(Q.lienHop(docQuay(thanBody)), docQuay(self.canGat.physicsBody));
      return 2 * Math.atan2(q[0], q[3]) / RAD;
    };

    // Gỡ khớp trước khi Babylon gỡ vật thể (khớp trỏ tới vật thể đã xoá sẽ làm hỏng bộ giải)
    this.huy = function() {
      if (self.daHuy) return;
      self.daHuy = true;
      try { for (let k of self.khop) { world.removeConstraint(k); Ammo.destroy(k); } } catch (e) {}
      self.khop = [];
    };
    [this.than, this.bi, this.canGat, this.servo].concat(this.banh.map((b) => b.imp), Object.keys(this.vatPhu).map((k) => self.vatPhu[k].imp)).forEach(function(imp) {
      if (!imp) return;
      let huyGoc = imp.dispose.bind(imp);
      imp.dispose = function() { self.huy(); return huyGoc(); };
    });
    scene.onDisposeObservable.add(function() { self.huy(); });

    // Giới hạn hành trình của tấm cản: từ ép sát (0) tới bung hết (gocNghi)
    this.datGioiHanCanGat = function(dau) {
      if (!self.khopCanGat) return;
      self.dauCanGat = dau;
      let g = banLap.canGat.gocNghi * RAD;
      if (dau < 0) self.khopCanGat.setLimit(-g, 0, 0.9, 0.3, 1.0);
      else self.khopCanGat.setLimit(0, g, 0.9, 0.3, 1.0);
    };
  }

  return { G: G, BUOC: BUOC, DAU_CAN_GAT: -1, Xe: Xe, DongCo: DongCo, hinhGhep: hinhGhep, hinhVat: hinhVat, hinhKhoi: hinhKhoi, docQuay: docQuay };
})();
