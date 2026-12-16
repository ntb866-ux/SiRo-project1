// Kiểm tra lệnh di chuyển trên xe 4 bánh (omni, mecanum): khối Cơ bản, khối đi ngang mới, lệnh GEARS
// (tank_drive), chế độ Pybricks, bảng khối và điều khiển bằng phím. Xe 2 bánh phải chạy như cũ.
// Cổng: A sau trái, B sau phải, C trước trái, D trước phải.
// Chạy: node scripts/xe/kiem-tra-lenh-bon-banh.js   (cần web server như các bộ kiểm tra khác, xem chung.js)
const { mo, napXe, BaoCao } = require('./chung.js');

const so = (ten, gt) => '<value name="' + ten + '"><shadow type="math_number"><field name="NUM">' + gt + '</field></shadow></value>';
const khoi = {
  di: (huong, cm) => '<block type="sra_di"><field name="HUONG">' + huong + '</field>' + so('CM', cm),
  quay: (huong, d) => '<block type="sra_quay"><field name="HUONG">' + huong + '</field>' + so('DO', d),
  ngang: (huong, cm) => '<block type="sra_di_ngang"><field name="HUONG">' + huong + '</field>' + so('CM', cm),
  huong: (goc, cm) => '<block type="sra_di_huong">' + so('GOC', goc) + so('CM', cm),
  chay: (huong) => '<block type="sra_chay"><field name="HUONG">' + huong + '</field>',
  chayNgang: (huong) => '<block type="sra_chay_ngang"><field name="HUONG">' + huong + '</field>',
  bon: (a, b, c, d) => '<block type="sra_chay_4_banh">' + so('A', a) + so('B', b) + so('C', c) + so('D', d),
  cho: (giay) => '<block type="sleep"><field name="units">SECONDS</field>' + so('seconds', giay),
  dung: () => '<block type="sra_dung">',
};
// nối các khối thành một chuỗi lệnh
const chuoi = (ds) => {
  let xml = '';
  for (let i = ds.length - 1; i >= 0; i--) xml = ds[i] + (xml ? '<next>' + xml + '</next>' : '') + '</block>';
  return '<xml xmlns="https://developers.google.com/blockly/xml">' + xml.replace('<block ', '<block x="20" y="20" ') + '</xml>';
};

(async () => {
  const { browser, page } = await mo({ viewport: { width: 1000, height: 700 } });
  const bc = new BaoCao();

  // tư thế: vị trí trọng tâm và vectơ mũi xe trên mặt sân
  // Điểm đo: tâm quay khi quay tại chỗ, để lệnh quay không làm điểm đo dời đi. Xe 2 bánh: giữa trục bánh.
  // Mecanum: giữa 4 bánh. Omni: trọng tâm (bánh trượt dọc trục tự do nên xe quay quanh trọng tâm).
  const tuThe = () => page.evaluate(() => {
    const m = robot.body.getWorldMatrix(), f = BABYLON.Vector3.TransformNormal(new BABYLON.Vector3(0, 0, 1), m);
    if (robot.sraBanLap.cauHinh.banh == 'omni') return { x: robot.body.position.x, z: robot.body.position.z, f: [f.x, f.z] };
    const tam = robot.sraKhoiLuong.than.tam, zG = robot.sraBanhPhu && robot.sraBanhPhu.length ? robot.sraBanLap.thongSo.zTruoc / 2 : 0;
    const p = BABYLON.Vector3.TransformCoordinates(new BABYLON.Vector3(-tam[0], 0, zG - tam[2]), m);
    return { x: p.x, z: p.z, f: [f.x, f.z] };
  });
  // độ dời theo hệ xe lúc đầu (tới, sang phải; cm) và góc đã quay (độ, dương: quay phải)
  const doDoi = (a, b) => {
    const dx = b.x - a.x, dz = b.z - a.z, r = [a.f[1], -a.f[0]];
    const goc = -Math.atan2(a.f[0] * b.f[1] - a.f[1] * b.f[0], a.f[0] * b.f[0] + a.f[1] * b.f[1]) * 180 / Math.PI;
    return { toi: dx * a.f[0] + dz * a.f[1], phai: dx * r[0] + dz * r[1], goc: goc };
  };
  const viet = (d) => 'tới ' + d.toi.toFixed(2) + ' cm, phải ' + d.phai.toFixed(2) + ' cm, quay ' + d.goc.toFixed(1) + '°';

  // sinh mã từ khối (ev3dev hoặc Pybricks), thêm dòng Python nếu cần, chạy và chờ xong
  const chayKhoi = async (xml, opt = {}) => {
    return page.evaluate(async ([xml, opt]) => {
      const ws = blockly.workspace;
      ws.clear();
      Blockly.Xml.domToWorkspace(Blockly.utils.xml.textToDom(xml), ws);
      const gen = opt.pybricks ? pybricks_generator : ev3dev2_generator;
      let ma = gen.genCode() + (opt.them || '');
      filesManager.files['main.py'] = ma;
      filesManager.modified = true;
      window._inRa = [];
      if (!window._ghiDaBoc) {
        window._ghiDaBoc = true;
        let ghi = simPanel.consoleWrite, loi = simPanel.consoleWriteErrors;
        simPanel.consoleWrite = function(t) { window._inRa.push(String(t)); return ghi.apply(this, arguments); };
        simPanel.consoleWriteErrors = function(t) { window._inRa.push('LỖI ' + t); return loi.apply(this, arguments); };
      }
      simPanel.runSim();
      return ma;
    }, [xml, opt]);
  };
  const choXong = async () => {
    await page.waitForFunction(() => !skulpt.running, null, { timeout: 60000 }).catch(() => {});
    await page.waitForTimeout(400);
    return page.evaluate(() => window._inRa.join(' '));
  };
  const thu = async (ten, xml, ky, gh, opt) => {
    await napXe(page, opt.xe);
    let a = await tuThe();
    let ma = await chayKhoi(xml, opt);
    let ra = await choXong();
    let d = doDoi(a, await tuThe());
    let dat = Math.abs(d.toi - ky[0]) < gh[0] && Math.abs(d.phai - ky[1]) < gh[0] && Math.abs(d.goc - ky[2]) < gh[1] && !/LỖI/.test(ra);
    bc.dong(dat, ten, viet(d) + (/LỖI/.test(ra) ? ' | ' + ra.slice(0, 160) : ''));
    return { d, ma, ra };
  };

  const PHAN = process.env.SIRO_PHAN || 'mecanum,omni,thuong';   // chạy riêng một phần: SIRO_PHAN=thuong
  // ---------- Mecanum ----------
  const MEC = { xe: { sraXe: { banh: 'mecanum' } } };
  if (PHAN.includes('mecanum')) {
  console.log('=== Xe mecanum (có con quay)');
  let r = await thu('khối "đi tới 30 cm": cả 4 bánh quay, xe đi thẳng', chuoi([khoi.di('TOI', 30)]), [30, 0, 0], [1, 2], MEC);
  bc.dong(/MoveTank4/.test(r.ma) && /front_left_port='outC'/.test(r.ma) && /mecanum=True/.test(r.ma), 'mã sinh ra dùng Drivetrain 4 bánh, mecanum=True');
  await thu('khối "đi ngang sang phải 20 cm"', chuoi([khoi.ngang('PHAI', 20)]), [0, 20, 0], [1, 2], MEC);
  await thu('khối "đi ngang sang trái 20 cm"', chuoi([khoi.ngang('TRAI', 20)]), [0, -20, 0], [1, 2], MEC);
  await thu('khối "đi theo hướng 45° được 20 cm" (chéo lên phải)', chuoi([khoi.huong(45, 20)]), [14.14, 14.14, 0], [1, 2], MEC);
  await thu('khối "đi theo hướng -135° được 20 cm" (chéo lùi trái)', chuoi([khoi.huong(-135, 20)]), [-14.14, -14.14, 0], [1, 2], MEC);
  await thu('khối "quay phải 90 độ"', chuoi([khoi.quay('PHAI', 90)]), [0, 0, 90], [1.5, 2], MEC);
  await thu('khối "quay trái 90 độ" rồi "đi ngang sang phải 15 cm": đi ngang theo hướng mới của xe', chuoi([khoi.quay('TRAI', 90), khoi.ngang('PHAI', 15)]), [15, 0, -90], [1.5, 2.5], MEC);
  r = await thu('khối "đi ngang sang phải mãi" 1 s rồi dừng', chuoi([khoi.chayNgang('PHAI'), khoi.cho(1), khoi.dung()]), [0, 30, 0], [8, 4], MEC);
  bc.dong(r.d.phai > 10 && Math.abs(r.d.toi) < 1.5, '  → đi sang phải, gần như không tiến lùi', viet(r.d));
  r = await thu('khối "đi tới mãi" 1 s rồi dừng', chuoi([khoi.chay('TOI'), khoi.cho(1), khoi.dung()]), [30, 0, 0], [8, 4], MEC);
  r = await thu('khối "chạy bánh A 50 B −50 C −50 D 50" 1 s: đi ngang sang trái', chuoi([khoi.bon(50, -50, -50, 50), khoi.cho(1), khoi.dung()]), [0, -20, 0], [10, 4], MEC);
  bc.dong(r.d.phai < -10 && Math.abs(r.d.toi) < 2, '  → sang trái', viet(r.d));
  // lệnh GEARS: tank_drive phải quay cả bánh trước
  r = await thu('lệnh GEARS tank_drive.on_for_rotations(30, 30, 1): đi 1 vòng bánh (20 cm)', chuoi([khoi.cho(0)]), [20, 0, 0], [1, 3],
    Object.assign({ them: '\ntank_drive.on_for_rotations(30, 30, 1)\n' }, MEC));
  r = await thu('lệnh GEARS steering_drive.on_for_rotations(0, 30, 1)', chuoi([khoi.cho(0)]), [20, 0, 0], [1, 3],
    Object.assign({ them: '\nsteering_drive.on_for_rotations(0, 30, 1)\n' }, MEC));
  // Pybricks
  r = await thu('chế độ Pybricks: "đi tới 20 cm"', chuoi([khoi.di('TOI', 20)]), [20, 0, 0], [1, 2], Object.assign({ pybricks: true }, MEC));
  r = await thu('chế độ Pybricks: "đi ngang sang trái 15 cm"', chuoi([khoi.ngang('TRAI', 15)]), [0, -15, 0], [1, 2], Object.assign({ pybricks: true }, MEC));
  r = await thu('chế độ Pybricks: "chạy bánh trái 40 % bánh phải 40 %" 1 s (left_motor, right_motor kéo cả bánh trước)', chuoi(['<block type="sra_chay_banh">' + so('TRAI', 40) + so('PHAI', 40), khoi.cho(1), khoi.dung()]), [25, 0, 0], [10, 4], Object.assign({ pybricks: true }, MEC));
  // bảng khối
  let bang = await page.evaluate(() => { let t = sanRobotAo.toolboxCoBan(); return ['sra_di_ngang', 'sra_di_huong', 'sra_chay_ngang', 'sra_chay_4_banh'].map((k) => !!t.querySelector('block[type="' + k + '"]')); });
  bc.dong(bang.every((x) => x), 'bảng khối Cơ bản có khối đi ngang, đi theo hướng, đi ngang mãi, chạy 4 bánh', JSON.stringify(bang));
  // phím: Shift + → đi ngang
  await napXe(page, MEC.xe);
  await page.click('.joystick > .icon');
  await page.waitForTimeout(300);
  await page.locator('.icon-virtualJoystick').focus().catch(() => {});
  await page.evaluate(() => simPanel.$joystick[0].focus());
  let a = await tuThe();
  await page.keyboard.down('Shift'); await page.keyboard.down('ArrowRight'); await page.waitForTimeout(1000);
  await page.keyboard.up('ArrowRight'); await page.keyboard.up('Shift');
  await page.waitForTimeout(600);
  let d = doDoi(a, await tuThe());
  bc.dong(d.phai > 5 && Math.abs(d.toi) < 1.5 && Math.abs(d.goc) < 3, 'phím Shift + → : xe mecanum đi ngang sang phải', viet(d));
  a = await tuThe();
  await page.keyboard.down('ArrowUp'); await page.waitForTimeout(800); await page.keyboard.up('ArrowUp');
  await page.waitForTimeout(600);
  d = doDoi(a, await tuThe());
  bc.dong(d.toi > 5 && Math.abs(d.phai) < 1 && Math.abs(d.goc) < 3, 'phím ↑ : cả 4 bánh quay, xe đi thẳng', viet(d));
  await page.click('.joystick > .icon');
  }

  // ---------- Omni ----------
  const OMNI = { xe: { sraXe: { banh: 'omni' } } };
  if (PHAN.includes('omni')) {
  console.log('=== Xe omni (4 bánh thẳng hàng)');
  r = await thu('khối "đi tới 30 cm"', chuoi([khoi.di('TOI', 30)]), [30, 0, 0], [1, 2], OMNI);
  bc.dong(/mecanum=False/.test(r.ma), 'mã sinh ra: Drivetrain 4 bánh, mecanum=False');
  await thu('khối "quay phải 90 độ"', chuoi([khoi.quay('PHAI', 90)]), [0, 0, 90], [2.5, 2], OMNI);
  await thu('khối "đi lùi 20 cm"', chuoi([khoi.di('LUI', 20)]), [-20, 0, 0], [1, 2], OMNI);
  await napXe(page, OMNI.xe);
  await chayKhoi(chuoi([khoi.ngang('PHAI', 20)]));
  let ra = await choXong();
  bc.dong(/khong di ngang duoc/.test(ra), 'khối "đi ngang" trên xe omni: báo lỗi xe không đi ngang được', ra.slice(0, 140));
  bang = await page.evaluate(() => { let t = sanRobotAo.toolboxCoBan(); return ['sra_di_ngang', 'sra_chay_4_banh'].map((k) => !!t.querySelector('block[type="' + k + '"]')); });
  bc.dong(!bang[0] && bang[1], 'bảng khối Cơ bản: không có khối đi ngang, có khối chạy 4 bánh', JSON.stringify(bang));
  }

  // ---------- Xe 2 bánh: như cũ ----------
  if (PHAN.includes('thuong')) {
  console.log('=== Xe 2 bánh (như cũ)');
  r = await thu('khối "đi tới 30 cm"', chuoi([khoi.di('TOI', 30)]), [30, 0, 0], [1, 2], { xe: null });
  bc.dong(!/MoveTank4|front_left_port/.test(r.ma), 'mã sinh ra không đổi (không có MoveTank4)');
  await thu('khối "quay trái 90 độ"', chuoi([khoi.quay('TRAI', 90)]), [0, 0, -90], [2.5, 2], { xe: null });
  bang = await page.evaluate(() => { let t = sanRobotAo.toolboxCoBan(); return ['sra_di_ngang', 'sra_chay_4_banh'].map((k) => !!t.querySelector('block[type="' + k + '"]')); });
  bc.dong(!bang[0] && !bang[1], 'bảng khối Cơ bản không có khối của xe 4 bánh', JSON.stringify(bang));
  }

  await browser.close();
  process.exit(bc.ket());
})();
