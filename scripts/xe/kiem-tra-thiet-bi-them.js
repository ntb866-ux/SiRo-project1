// Kiểm tra cảm biến lửa, quạt, con lăn, máng thả hộp (xe/thiet-bi-them.js) và cỡ bánh to, nhỏ.
// Chạy: node scripts/xe/kiem-tra-thiet-bi-them.js        (SIRO_PHAN=2 để chỉ chạy phần 2)
const { mo, napXe, BaoCao } = require('./chung.js');
const bc = new BaoCao(), PHAN = process.env.SIRO_PHAN || '1234';

// Hàm dùng trong trang; thời gian tính theo đồng hồ vật lí nên máy chậm cũng cho cùng kết quả
const nap = (page) => page.evaluate(() => {
  const V = SRAHinhKhoi.V, Q = SRAHinhKhoi.Q, so = (b) => [b.x, b.y, b.z];
  window.KT = {
    cho: async (s) => { let vl = robot.sraVatLi, a = vl.thoiGian, w = Date.now(); while (vl.thoiGian - a < s && Date.now() - w < 40000) await new Promise((r) => setTimeout(r, 10)); },
    tim: (loai) => robot.components.find((c) => c.sraLoai == loai),
    // điểm trong hệ trục xe → sân, và ngược lại
    ra: (p) => { let q = robot.body.rotationQuaternion; return V.cong(so(robot.body.position), Q.quay([q.x, q.y, q.z, q.w], V.tru(p, robot.sraKhoiLuong.than.tam))); },
    vao: (p) => { let q = robot.body.rotationQuaternion; return V.cong(Q.quay([-q.x, -q.y, -q.z, q.w], V.tru(so(p), so(robot.body.position))), robot.sraKhoiLuong.than.tam); },
    chay: async (toc, t) => { let b = [robot.leftWheel, robot.rightWheel]; b.forEach((w) => { w.speed_sp = toc; w.runForever(); }); await KT.cho(t); b.forEach((w) => w.stop()); await KT.cho(0.4); },
  };
});
const lap = async (page, xe) => { await napXe(page, { sraXe: Object.assign({ duoi: [], sa: [], tren: [] }, xe) }); await nap(page); };

(async () => {
  const { browser, page } = await mo({ viewport: { width: 640, height: 480 } });

  if (PHAN.includes('1')) {
    console.log('1. Cảm biến lửa và quạt');
    await lap(page, { sa: [{ gia: 'truoc', loai: 'lua' }], co: { loai: 'coDinh', dau: 'quat' } });
    const k = await page.evaluate(async () => {
      const lua = KT.tim('lua'), quat = KT.tim('quat'), ra = { khong: lua.getFlame(), doc: {} };
      const dat = (x, z) => { let p = KT.ra([x, 0, z]); return new SRAThietBiThem.NgonLua(babylon.scene, { x: p[0], y: p[2], cao: 7.5, nen: true }); };
      for (const z of [80, 60, 45, 35]) { let n = dat(0, z); await KT.cho(0.2); ra.doc[z] = lua.getFlame(); n.bo(); }
      let sau = dat(0, -40); await KT.cho(0.2); ra.sau = lua.getFlame(); sau.bo();
      let xa = dat(0, 80); quat.bat(); await KT.cho(3); ra.xaConChay = xa.chay; xa.bo();
      let gan = dat(0, 35); await KT.cho(2); ra.ganConChay = gan.chay; quat.tat(); gan.bo();
      return ra;
    });
    const d = k.doc;
    bc.dong(k.khong == 0 && k.sau == 0, 'Không có lửa, hoặc lửa ở sau lưng xe, thì số đo là 0', k.khong + ', ' + k.sau);
    bc.dong(d[80] > 3 && d[80] < d[60] && d[60] < d[45] && d[45] < d[35] && d[35] < 100, 'Càng gần nến số đo càng lớn', JSON.stringify(d));
    // cảm biến ở mũi, trước trục bánh z0: d80/d45 = ((45 − z0)/(80 − z0))²
    const can = Math.sqrt(d[45] / d[80]), z0 = (can * 45 - 80) / (can - 1);
    bc.dong(z0 > 5 && z0 < 16, 'Số đo tỉ lệ nghịch với bình phương khoảng cách tính từ mắt cảm biến', 'suy ra mắt cảm biến cách trục bánh ' + z0.toFixed(1) + ' cm');
    bc.dong(k.xaConChay && !k.ganConChay, 'Quạt tắt được nến cách tâm xe 35 cm, không tắt được nến cách 80 cm');
  }

  if (PHAN.includes('2')) {
    console.log('2. Con lăn hút vật');
    for (const loai of ['coDinh', 'truot']) {
      await lap(page, { co: { loai, dau: 'conLan' } });
      const cac = [{ ten: 'hộp 2,2 cm, 10 g', a: 2.2, m: 10 }, { ten: 'hộp 3 cm lệch 0,8 cm và xoay 29°', a: 3, m: 20, lech: 0.8, xoay: 0.5 }, { ten: 'hộp 3,5 cm, 40 g', a: 3.5, m: 40 }];
      for (const v of loai == 'coDinh' ? cac : [cac[1], { ten: 'cầu Ø 4 cm, 10 g', a: 4, m: 10, cau: true }]) {
        const k = await page.evaluate(async (v) => {
          const s = babylon.scene, I = BABYLON.PhysicsImpostor, lan = KT.tim('conLan'), nang = KT.tim('truot'), ra = {};
          let m = v.cau ? BABYLON.MeshBuilder.CreateSphere('vatThu', { diameter: v.a }, s) : BABYLON.MeshBuilder.CreateBox('vatThu', { size: v.a }, s), p = KT.ra([v.lech || 0, 0, 22]);
          m.position.set(p[0], v.a / 2 + 0.05, p[2]); m.rotation.y = v.xoay || 0;
          m.physicsImpostor = new I(m, v.cau ? I.SphereImpostor : I.BoxImpostor, { mass: v.m, friction: 0.5, restitution: 0.1 }, s);
          await KT.cho(0.5);
          lan.bat(1); await KT.chay(250, 2); await KT.cho(0.5); ra.hut = KT.vao(m.position); lan.tat();
          await KT.chay(-400, 1.5); ra.giu = KT.vao(m.position);
          if (nang) { let y = m.position.y; nang.quayToi(5 * nang.doMoiCm); await KT.cho(2.5); ra.nang = m.position.y - y; nang.quayToi(0); await KT.cho(2.5); }
          lan.bat(-1); await KT.cho(1.2); lan.tat(); ra.nha = KT.vao(m.position);
          m.physicsImpostor.dispose(); m.dispose(); await KT.cho(0.2);
          return ra;
        }, v);
        const troi = Math.hypot(k.giu[0] - k.hut[0], k.giu[2] - k.hut[2]);
        bc.dong(Math.abs(k.hut[0]) < 1 && k.hut[2] < 19 && troi < 0.6 && k.nha[2] > k.giu[2] + 2 && (k.nang == null || Math.abs(k.nang - 5) < 0.5),
          (loai == 'truot' ? 'Thanh trượt' : 'Giá cố định') + ': hút, giữ khi xe lùi, nhả: ' + v.ten,
          'giữ ở z ' + k.giu[2].toFixed(1) + ' cm, trôi ' + troi.toFixed(2) + ' cm, nhả tới z ' + k.nha[2].toFixed(1) + (k.nang == null ? '' : ', nâng ' + k.nang.toFixed(1) + ' cm'));
      }
    }
  }

  if (PHAN.includes('3')) {
    console.log('3. Máng thả hộp');
    for (const [gia, dau] of [['phai', 1], ['trai', -1]]) {
      await lap(page, { sa: [{ gia, loai: 'mang' }] });
      const k = await page.evaluate(async () => {
        const m = KT.tim('mang'), dau = m.conLai; m.tha(2); await KT.cho(2); let mot = m.daTha.length, con = m.conLai;
        m.tha(5); await KT.cho(4); return { dau, mot, con, het: m.daTha.length, conHet: m.conLai, vt: m.daTha.map((h) => KT.vao(h.position)) };
      });
      bc.dong(k.dau == 4 && k.mot == 2 && k.con == 2 && k.het == 4 && k.conHet == 0, 'Giá ' + (gia == 'phai' ? 'phải' : 'trái') + ': thả 2 hộp thì ra đúng 2, thả tiếp 5 thì hết máng', JSON.stringify([k.dau, k.mot, k.con, k.het, k.conHet]));
      bc.dong(k.vt.every((v) => v[0] * dau > 4 && v[0] * dau < 25 && v[1] > 0 && v[1] < 8), '  hộp nằm trên sân, đúng bên hông xe', k.vt.map((v) => v.map((x) => x.toFixed(1)).join('/')).join('  '));
    }
  }

  if (PHAN.includes('4')) {
    console.log('4. Cỡ bánh');
    for (const banh of ['nho', 'thuong', 'to']) {
      await lap(page, { banh });
      const k = await page.evaluate(async () => {
        let p = robot.body.position.clone(), b = [robot.leftWheel, robot.rightWheel], c = b.map((w) => w.position);
        b.forEach((w) => { w.speed_sp = 360; w.runForever(); }); await KT.cho(2); b.forEach((w) => w.stop()); await KT.cho(0.6);
        return { s: BABYLON.Vector3.Distance(p, robot.body.position), vong: b.reduce((t, w, i) => t + w.position - c[i], 0) / 720, C: SRALinhKien.chuViBanh(robot.sraBanLap.cauHinh) };
      });
      bc.dong(Math.abs(k.s / k.vong / k.C - 1) < 0.02, 'Bánh ' + banh + ': mỗi vòng đi được đúng một chu vi', (k.s / k.vong).toFixed(2) + ' cm, chu vi ' + k.C.toFixed(2) + ' cm');
    }
  }
  await browser.close();
  process.exit(bc.ket());
})();
