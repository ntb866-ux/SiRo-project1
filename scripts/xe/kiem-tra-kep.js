// Kiểm tra kẹp gắp song song: gắp vật 2–6 cm trên thanh trượt, giữ khi nâng và chạy xe, thả ra, vật quá nặng thì tuột.
// Chạy: node scripts/xe/kiem-tra-kep.js [thư-mục-lưu-ảnh]
const path = require('path');
const { mo, napXe, BaoCao } = require('./chung.js');
const bc = new BaoCao(), anh = process.argv[2];
const PHAN = process.env.SIRO_PHAN || '123';       // chỉ chạy vài phần, ví dụ SIRO_PHAN=2
const XE = (co) => ({ sraXe: { sa: [], duoi: [], tren: [], co: Object.assign({ dau: 'kep' }, co) } });

// Một lượt gắp; thời gian tính theo đồng hồ vật lí nên máy chậm cũng cho cùng kết quả
const luotGap = (page, c) => page.evaluate(async (c) => {
  const vl = robot.sraVatLi, V3 = BABYLON.Vector3, K = SRALinhKien.CO.kep;
  const cho = async (s, f) => { let a = vl.thoiGian, w = Date.now(); while (vl.thoiGian - a < s && Date.now() - w < 40000) { if (f && f()) return; await new Promise((r) => setTimeout(r, 10)); } };
  const kep = robot.sraTacDong.find((x) => x.sraLoai == 'kep'), nang = robot.sraTacDong.find((x) => x.sraLoai == 'truot');
  const ha = robot.sraVatNut.hamTrai.nut, hb = robot.sraVatNut.hamPhai.nut;
  // điểm giữa hai má kẹp, trong hệ của hàm (gốc nút là trọng tâm hàm)
  const giua = () => { let m = (n, id) => { n.computeWorldMatrix(true); let v = vl.vatPhu[id], me = robot.sraBanLap.vatPhu.find((x) => x.id == id), pad = me.khoi.find((k) => k.vl == 'cao_su'); let tam = robot.sraKhoiLuong.vatPhu[id].tam;
    return V3.TransformCoordinates(new V3(pad.vt[0] - tam[0], pad.vt[1] - tam[1], pad.vt[2] - tam[2]), n.getWorldMatrix()); }; return m(ha, 'hamTrai').add(m(hb, 'hamPhai')).scale(0.5); };
  if (nang) nang.quayToi(0);
  kep.quayToi(kep.gocMax); await cho(1.2);
  let moCm = kep.position / kep.doMoiCm, g = giua(), cao = c.cao || c.w;
  let m = c.tru ? BABYLON.MeshBuilder.CreateCylinder('vatThu', { diameter: c.w, height: cao, tessellation: 32 }, babylon.scene) : BABYLON.MeshBuilder.CreateBox('vatThu', { width: c.w, height: cao, depth: c.sau || c.w }, babylon.scene);
  m.position = new V3(g.x, cao / 2 + 0.02, g.z).add(hb.position.subtract(ha.position).normalize().scale(c.lech || 0));
  m.rotationQuaternion = robot.body.absoluteRotationQuaternion.clone();       // vật đặt thẳng theo xe
  m.physicsImpostor = new BABYLON.PhysicsImpostor(m, c.tru ? BABYLON.PhysicsImpostor.CylinderImpostor : BABYLON.PhysicsImpostor.BoxImpostor, { mass: c.m, friction: c.mu == null ? 0.5 : c.mu }, babylon.scene);
  await cho(0.3); kep.quayToi(0, 360); await cho(1.5);
  let rong = kep.position / kep.doMoiCm, tt = kep.state, giu = vl.kep[0].giu.length, F = vl.kep[0].F / 981;
  let d0 = m.position.y - giua().y, y0 = m.position.y, dai0 = V3.Distance(m.position, giua());
  if (nang) { nang.quayToi(nang.gocMax); await cho(1.5); }
  let yCao = m.position.y;
  robot.leftWheel.speed_sp = -500; robot.rightWheel.speed_sp = -500; robot.leftWheel.runForever(); robot.rightWheel.runForever(); await cho(1);
  robot.leftWheel.speed_sp = 400; robot.rightWheel.speed_sp = -400; await cho(1);
  robot.leftWheel.stop(); robot.rightWheel.stop();
  if (c.dungKep) kep.stop();
  await cho(c.t || 2);
  let truot = Math.max(Math.abs(m.position.y - giua().y - d0), Math.abs(V3.Distance(m.position, giua()) - dai0));
  let con = vl.kep[0].giu.length; window._vat = m;
  if (c.chup) return { truot };
  kep.quayToi(kep.gocMax); await cho(1.2);
  let yTha = m.position.y;
  m.physicsImpostor.dispose(); m.dispose(); await cho(0.2);
  return { moCm, rong, tt, giu, F, nang: yCao - y0, truot, con, yTha, day: cao / 2 };
}, c);

(async () => {
  const { browser, page } = await mo(anh ? { viewport: { width: 1000, height: 700 }, dsf: 2 } : {});
  if (PHAN.includes('1')) {
  console.log('1. Gắp trên thanh trượt');
  await napXe(page, XE({ loai: 'truot' }));
  const cac = [{ ten: 'hộp 2 cm, 10 g', w: 2, m: 10 }, { ten: 'hộp 3 cm, 20 g', w: 3, m: 20 }, { ten: 'hộp 4 cm, 60 g, lệch tâm 0,5 cm', w: 4, m: 60, lech: 0.5 },
    { ten: 'hộp 6 cm, 100 g', w: 6, m: 100 }, { ten: 'trụ tròn Ø 4 cm, 40 g', w: 4, m: 40, tru: true }, { ten: 'hộp 3 cm, 20 g, ra lệnh dừng kẹp lúc đang giữ', w: 3, m: 20, dungKep: true }];
  const chi = (process.env.SIRO_VAT || '').split(',').filter(Boolean).map(Number);      // chỉ thử vài vật, ví dụ SIRO_VAT=0,1
  for (const c of cac.filter((x, i) => !chi.length || chi.includes(i))) {
    const k = await luotGap(page, c);
    bc.dong(k.giu == 1 && k.con == 1 && k.truot < 0.2 && k.nang > 4.5 && Math.abs(k.rong - c.w) < 0.25 && k.tt == 'holding', 'Gắp, nâng, lùi, quay xe rồi chờ: ' + c.ten,
      'độ mở ' + k.rong.toFixed(2) + ' cm, ép ' + k.F.toFixed(0) + ' gf, nâng ' + k.nang.toFixed(1) + ' cm, trôi ' + (k.truot * 10).toFixed(2) + ' mm');
    bc.dong(k.yTha < k.day + 0.3 || c.w > 5, '  mở kẹp thì vật rơi xuống sân', k.yTha.toFixed(1) + ' cm; mở hết ' + k.moCm.toFixed(2) + ' cm');
  }
  const tron = await luotGap(page, { w: 3, m: 60, mu: 0.02 });
  bc.dong(tron.giu == 0 && tron.nang < 1, 'Vật quá trơn (2·μ·F nhỏ hơn trọng lượng) thì không nhấc được', 'nâng ' + tron.nang.toFixed(1) + ' cm');
  }

  if (PHAN.includes('2')) {
  console.log('2. Chương trình từ khối lệnh');
  await napXe(page, XE({ loai: 'truot' }));
  const khoi = await page.evaluate(() => {
    let tb = sanRobotAo.toolboxCoBan(), co = ['sra_mo_kep', 'sra_khep_kep', 'sra_nang_kep'].map((t) => !!tb.querySelector('block[type="' + t + '"]'));
    let ws = blockly.workspace; ws.clear();
    let so = (n) => '<value name="CM"><shadow type="math_number"><field name="NUM">' + n + '</field></shadow></value>';
    let xml = '<xml><block type="when_started"><statement name="NEXT"></statement><next><block type="sra_mo_kep">' + so(5) + '<next><block type="sra_khep_kep"><next><block type="sra_nang_kep">' + so(4) + '</block></next></block></next></block></next></block></xml>';
    try { Blockly.Xml.domToWorkspace(new DOMParser().parseFromString(xml, 'text/xml').documentElement, ws); } catch (e) { return { co, loi: e.message }; }
    return { co, code: ev3dev2_generator.genCode(), code2: pybricks_generator.genCode() };
  });
  bc.dong(khoi.co.every((x) => x), 'Ba khối "mở kẹp", "khép kẹp", "nâng thanh trượt" có trong nhóm Động cơ', khoi.loi);
  const ma = (khoi.code || '');
  bc.dong(/sra_kep\(5\)\s+sra_kep\(0\)\s+sra_nang\(4\)/.test(ma) && /def sra_kep/.test(ma) && /def sra_kep/.test(khoi.code2 || ''), 'Sinh mã Python', ma.slice(-120).replace(/\s+/g, ' '));
  await page.evaluate((ma) => {
    let b = BABYLON.MeshBuilder.CreateBox('vatThu', { size: 3 }, babylon.scene), n = robot.body.getAbsolutePosition(), q = robot.body.absoluteRotationQuaternion;
    let v = new BABYLON.Vector3(0, 0, 19.0 - robot.sraKhoiLuong.than.tam[2]).rotateByQuaternionToRef(q, new BABYLON.Vector3());
    b.position = new BABYLON.Vector3(n.x + v.x, 1.52, n.z + v.z); b.rotationQuaternion = q.clone();
    b.physicsImpostor = new BABYLON.PhysicsImpostor(b, BABYLON.PhysicsImpostor.BoxImpostor, { mass: 20, friction: 0.5 }, babylon.scene); window._vat = b;
    window._inRa = []; let loi = simPanel.consoleWriteErrors, ghi = simPanel.consoleWrite;
    simPanel.consoleWriteErrors = function(t) { window._inRa.push('LỖI ' + t); return loi.apply(this, arguments); };
    simPanel.consoleWrite = function(t) { window._inRa.push(String(t)); return ghi.apply(this, arguments); };
    filesManager.files['main.py'] = ma + '\nprint("xong")\n'; filesManager.modified = true; simPanel.runSim();
  }, ma);
  await page.waitForFunction(() => window._inRa.join('').match(/xong|LỖI/), null, { timeout: 40000 }).catch(() => {});
  await page.waitForTimeout(1500);
  const cuoi = await page.evaluate(() => ({ ra: window._inRa.join(' ').trim().slice(0, 300), y: window._vat.position.y, kep: robot.sraTacDong.map((t) => t.port + ' ' + (t.position / t.doMoiCm).toFixed(2)).join(', ') }));
  bc.dong(/xong/.test(cuoi.ra) && !/LỖI/.test(cuoi.ra) && Math.abs(cuoi.y - 5.5) < 0.4, 'Chạy chương trình: khép không bị chờ mãi, khối 3 cm lên cao 4 cm và còn trong kẹp khi hết chương trình', JSON.stringify(cuoi));
  }

  if (PHAN.includes('3')) {
  console.log('3. Lắp ở giá cố định và cánh tay');
  await napXe(page, XE({ loai: 'coDinh' }));
  const cd = await luotGap(page, { w: 3, m: 20 });
  bc.dong(cd.giu == 1 && cd.truot < 0.2, 'Giá cố định: kẹp hộp 3 cm rồi lùi và quay xe', 'trôi ' + (cd.truot * 10).toFixed(2) + ' mm');
  await napXe(page, XE({ loai: 'tay' }));
  const t = await page.evaluate(async () => { const vl = robot.sraVatLi, tay = robot.sraTacDong.find((x) => x.sraLoai == 'tay'); tay.quayToi(45); let a = vl.thoiGian; while (vl.thoiGian - a < 2) await new Promise((r) => setTimeout(r, 20)); return [tay.position, tay.gocMin, tay.gocMax]; });
  bc.dong(Math.abs(t[0] - 45) < 3, 'Cánh tay mang kẹp nâng tới 45°', t.map((x) => x.toFixed(1)).join(', ') + ' (góc, giới hạn dưới, trên)');
  }
  if (anh) {
    await napXe(page, XE({ loai: 'truot' }));
    await luotGap(page, { w: 3, m: 20, chup: true, t: 0.3 });
    await page.evaluate(() => { let c = babylon.scene.activeCamera, p = robot.body.getAbsolutePosition(); if (c.radius) { c.lockedTarget = null; c.setTarget(new BABYLON.Vector3(p.x, 7, p.z)); c.radius = 45; c.beta = 1.15; let r = robot.body.rotationQuaternion.toEulerAngles().y; c.alpha = Math.PI / 2 - r - 0.8; } });
    await page.waitForTimeout(800);
    await page.screenshot({ path: path.join(anh, 'kep-song-song.png') });
  }
  await browser.close();
  process.exit(bc.ket());
})();
