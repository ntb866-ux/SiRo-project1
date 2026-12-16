// Kiểm tra xe 4 bánh omni và mecanum: so chuyển động đo được với động học của bánh có con lăn.
//   Mecanum (con lăn 45°, xếp chữ X, R bán kính bánh, lx + ly = nửa khoảng cách hai trục + nửa khoảng cách hai bánh):
//     vTới = R·(ωA + ωB + ωC + ωD)/4,  vPhải = R·(−ωA + ωB + ωC − ωD)/4,  ωQuay = R·(ωA − ωB + ωC − ωD)/(4·(lx + ly))
//   Omni (con lăn 90°, bốn bánh cùng hướng): đi tới như xe thường, quay tại chỗ ωQuay = R·ω/ly, bị đẩy ngang thì trượt.
// Cổng: A sau trái, B sau phải, C trước trái, D trước phải.
// Chạy: node scripts/xe/kiem-tra-banh-con-lan.js   (cần web server như các bộ kiểm tra khác, xem chung.js)
const { mo, napXe, BaoCao } = require('./chung.js');
const RAD = Math.PI / 180;

(async () => {
  const { browser, page } = await mo();
  const bc = new BaoCao();
  const banh = () => '[robot.leftWheel, robot.rightWheel].concat(robot.sraBanhPhu)';
  const chay = (sp) => page.evaluate(([sp, b]) => { eval(b).forEach((m, i) => { m.speed_sp = sp[i]; m.runForever(); }); }, [sp, banh()]);
  const dung = () => page.evaluate((b) => { eval(b).forEach((m) => { m.stop_action = 'hold'; m.stop(); }); }, banh());
  // vận tốc trung bình theo hệ xe lúc đầu: tới, sang phải (cm/s) và tốc độ quay quanh trục đứng (°/s, dương: quay sang phải)
  const doVanToc = async (giay) => {
    const lay = () => page.evaluate(() => {
      const b = robot.body, m = b.getWorldMatrix();
      const f = BABYLON.Vector3.TransformNormal(new BABYLON.Vector3(0, 0, 1), m), r = BABYLON.Vector3.TransformNormal(new BABYLON.Vector3(1, 0, 0), m);
      // tâm hình học của bốn bánh (trên mặt sân), không phụ thuộc trọng tâm lệch
      const tam = robot.sraKhoiLuong.than.tam, zG = robot.sraBanLap.thongSo.zTruoc / 2;
      const p = BABYLON.Vector3.TransformCoordinates(new BABYLON.Vector3(-tam[0], 0, zG - tam[2]), m);
      return { t: robot.sraVatLi.thoiGian, x: p.x, z: p.z, f: [f.x, f.z], r: [r.x, r.z], wy: b.physicsImpostor.getAngularVelocity().y };
    });
    let a = await lay(), goc = 0, n = Math.round(giay / 0.1);
    let truoc = a;
    for (let i = 0; i < n; i++) {
      await page.waitForTimeout(100);
      let b = await lay();
      goc += Math.atan2(truoc.f[0] * b.f[1] - truoc.f[1] * b.f[0], truoc.f[0] * b.f[0] + truoc.f[1] * b.f[1]);
      truoc = b;
    }
    let dt = truoc.t - a.t, dx = truoc.x - a.x, dz = truoc.z - a.z;
    return { toi: (dx * a.f[0] + dz * a.f[1]) / dt, phai: (dx * a.r[0] + dz * a.r[1]) / dt, quay: -goc / RAD / dt };
  };
  const lech = (a, b) => Math.abs(a - b);

  for (const loai of ['mecanum', 'omni']) {
    console.log('=== Xe 4 bánh ' + loai);
    await napXe(page, { sraXe: { banh: loai } });
    const ts = await page.evaluate(() => ({ R: robot.sraBanLap.banh[0].d / 2, lx: robot.sraBanLap.thongSo.zTruoc / 2, ly: robot.sraBanLap.banh[1].tam[0], m: robot.sraKhoiLuong.tong, cong: robot.motorCount }));
    console.log('  ' + ts.m.toFixed(0) + ' g, R = ' + ts.R.toFixed(3) + ' cm, lx = ' + ts.lx + ' cm, ly = ' + ts.ly + ' cm');
    bc.dong(ts.cong >= 4 && await page.evaluate(() => robot.getComponentByPort('outC') === robot.sraBanhPhu[0] && robot.getComponentByPort('outD') === robot.sraBanhPhu[1]), 'bánh trước là động cơ C, D');
    let v = await doVanToc(2);
    // omni: con lăn để thân lắc ngang rất nhẹ khi bốn điểm tựa chia lại tải, nên nới ngưỡng xoay
    bc.dong(Math.hypot(v.toi, v.phai) < 0.02 && Math.abs(v.quay) < (loai == 'omni' ? 0.15 : 0.05), 'đứng yên', 'trôi ' + Math.hypot(v.toi, v.phai).toFixed(3) + ' cm/s, xoay ' + v.quay.toFixed(3) + ' °/s');
    const w = 400, vB = w * RAD * ts.R;
    const thu = async (ten, sp, lt, gh) => {
      await chay(sp); await page.waitForTimeout(800);
      let d = await doVanToc(2);
      await dung(); await page.waitForTimeout(700);
      let dat = lech(d.toi, lt[0]) < gh[0] && lech(d.phai, lt[1]) < gh[0] && lech(d.quay, lt[2]) < gh[1];
      bc.dong(dat, ten, 'tới ' + d.toi.toFixed(2) + ' (lt ' + lt[0].toFixed(2) + '), phải ' + d.phai.toFixed(2) + ' (lt ' + lt[1].toFixed(2) + ') cm/s, quay ' + d.quay.toFixed(1) + ' (lt ' + lt[2].toFixed(1) + ') °/s');
      return d;
    };
    await thu('đi thẳng (bốn bánh tới)', [w, w, w, w], [vB, 0, 0], [0.25, 0.5]);
    if (loai == 'mecanum') {
      const wQ = vB / (ts.lx + ts.ly) / RAD;
      await thu('đi ngang sang phải (A, D lùi; B, C tới)', [-w, w, w, -w], [0, vB, 0], [0.4, 1]);
      await thu('đi ngang sang trái (A, D tới; B, C lùi)', [w, -w, -w, w], [0, -vB, 0], [0.4, 1]);
      await thu('đi chéo lên trái (chỉ A, D tới)', [w, 0, 0, w], [vB / 2, -vB / 2, 0], [0.4, 1]);
      await thu('đi chéo lên phải (chỉ B, C tới)', [0, w, w, 0], [vB / 2, vB / 2, 0], [0.4, 1]);
      await thu('quay tại chỗ sang phải (A, C tới; B, D lùi)', [w, -w, w, -w], [0, 0, wQ], [0.6, 2]);
    } else {
      const wQ = vB / ts.ly / RAD;
      // omni: bánh trượt dọc trục tự do, nên xe quay quanh gần trọng tâm (lệch về đuôi 1,2 cm so với tâm bốn bánh):
      // tâm hình học đi vòng tròn nhỏ khoảng 1,2 cm × ω ≈ 4,7 cm/s, đúng hiện tượng
      await thu('quay tại chỗ sang phải (A, C tới; B, D lùi)', [w, -w, w, -w], [0, 0, wQ], [5, 3]);
    }
    // đẩy ngang 20 cm/s khi mọi bánh đang giữ yên
    await napXe(page, { sraXe: { banh: loai } });
    await page.evaluate(() => {
      const b = robot.body, r = BABYLON.Vector3.TransformNormal(new BABYLON.Vector3(1, 0, 0), b.getWorldMatrix()).scale(20);
      for (const imp of [b.physicsImpostor].concat(robot.sraVatLi.banh.map((x) => x.imp))) imp.setLinearVelocity(imp.getLinearVelocity().add(r));
    });
    let p0 = await page.evaluate(() => [robot.body.position.x, robot.body.position.z]);
    await page.waitForTimeout(1500);
    let p1 = await page.evaluate(() => [robot.body.position.x, robot.body.position.z]);
    let truot = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]);
    // omni: chỉ còn lực cản lăn μ·g ≈ 0,03 · 981 cm/s², nên trượt khoảng v²/(2μg) ≈ 6,8 cm
    if (loai == 'omni') bc.dong(truot > 4 && truot < 10, 'đẩy ngang 20 cm/s: con lăn lăn, xe trượt đi', truot.toFixed(2) + ' cm (lí thuyết khoảng 6,8 cm)');
    else bc.dong(truot < 0.5, 'đẩy ngang 20 cm/s: bánh giữ yên thì mecanum không trôi', truot.toFixed(2) + ' cm');
  }
  await browser.close();
  process.exit(bc.ket());
})();
