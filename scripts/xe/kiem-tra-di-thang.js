// Kiểm tra xe đi thẳng: hai bánh nhận cùng một tốc độ thì xe giữ hướng, dù không có con quay, lắp lệch tải
// hay chạy bằng lệnh nào. Bài hiệu chỉnh động cơ và robot có motor yếu vẫn lệch như cũ.
// Cách làm nằm ở public/san-robot-ao/dong-co.js (mục 3).
// Chạy: node scripts/xe/kiem-tra-di-thang.js   (cần web server như các bộ kiểm tra khác, xem chung.js)
//       SIRO_XE=omni node …   chỉ thử các xe có tên chứa chữ này
//       SIRO_TAT=1 node …   tắt phần giữ thẳng để xem độ lệch vốn có của xe
const { mo, napXe, BaoCao } = require('./chung.js');
const SRACodeMau = require('../../public/san-robot-ao/core/code-mau.js');
const TAT = !!process.env.SIRO_TAT;

const TRONG = { sa: [], duoi: [], gam: [], tren: [] };
const GYRO = [{ loai: 'gyro', x: -3, z: 3.95 }];
const XE = {
  'có con quay': { ...TRONG, tren: GYRO },
  'không con quay': TRONG,
  'lắp lệch bên phải': { ...TRONG, duoi: [{ loai: 'cham', x: 3 }], tren: [{ loai: 'gyro', x: 3, z: 3.95 }] },
  'omni không con quay': { ...TRONG, banh: 'omni' },
  'mecanum không con quay': { ...TRONG, banh: 'mecanum' },
};
const chay = (v) => [['toc', v], ['chay'], ['nghi', 3], ['dung']];
const BANH2 = [
  ['chạy tới 50 %, 3 giây', chay(50)],
  ['chạy tới 100 %, 3 giây', chay(100)],
  ['chạy lùi 50 %, 3 giây', [['chayLui'], ['nghi', 3], ['dung']]],
  ['hai bánh 50 %, 3 giây', [['banh', 50, 50], ['nghi', 3], ['dung']]],
  ['hai bánh 100 %, 3 giây', [['banh', 100, 100], ['nghi', 3], ['dung']]],
  ['quay hai bánh 5 vòng', [['quayBanh', 5, 5]]],
  ['đi tới 100 cm', [['di', 100]]],
];
const LENH = {
  'mecanum không con quay': [BANH2[0], BANH2[3], ['đi ngang mãi 3 giây', [['chayNgang', 'PHAI'], ['nghi', 3], ['dung']]], ['đi ngang 60 cm', [['ngang', 'PHAI', 60]]]],
  'omni không con quay': [BANH2[0], BANH2[3], BANH2[6]],
};

(async () => {
  const { browser, page } = await mo();
  const bc = new BaoCao();
  const huong = () => page.evaluate(() => {
    const f = BABYLON.Vector3.TransformNormal(new BABYLON.Vector3(0, 0, 1), robot.body.getWorldMatrix());
    return [Math.atan2(f.x, f.z) * 180 / Math.PI, robot.body.position.x, robot.body.position.z];
  });
  if (TAT) await page.evaluate(() => { sraDongCo.giuThang = () => false; });
  // Chạy một chương trình, trả về [độ lệch lớn nhất lúc đang chạy, độ lệch sau khi phanh (độ, dương: sang phải), quãng đường (cm)]
  const thu = async (ds) => {
    const a = await huong();
    await page.evaluate((xml) => {
      blockly.workspace.clear();
      Blockly.Xml.domToWorkspace(Blockly.utils.xml.textToDom(xml), blockly.workspace);
      filesManager.files['main.py'] = ev3dev2_generator.genCode();
      filesManager.modified = true;
      window._goc = [];
      clearInterval(window._ghiGoc);
      window._ghiGoc = setInterval(() => {
        const f = BABYLON.Vector3.TransformNormal(new BABYLON.Vector3(0, 0, 1), robot.body.getWorldMatrix());
        _goc.push([Math.atan2(f.x, f.z) * 180 / Math.PI, robot.leftWheel.mode != robot.leftWheel.modes.STOP]);
      }, 20);
      simPanel.runSim();
    }, SRACodeMau.xml(ds));
    await page.waitForFunction(() => skulpt.running, null, { timeout: 10000 }).catch(() => {});
    await page.waitForFunction(() => !skulpt.running, null, { timeout: 90000 });
    await page.waitForTimeout(500);
    const b = await huong(), goc = await page.evaluate(() => _goc);
    const lech = (g) => ((g - a[0] + 540) % 360) - 180;
    return [Math.max(...goc.filter((g) => g[1]).map((g) => Math.abs(lech(g[0])))), lech(b[0]), Math.hypot(b[1] - a[1], b[2] - a[2])];
  };
  const viet = (r) => 'lúc chạy lệch nhiều nhất ' + r[0].toFixed(1) + '°, sau khi phanh ' + r[1].toFixed(1) + '°, đi ' + r[2].toFixed(0) + ' cm';

  for (const ten in XE) {
    if (process.env.SIRO_XE && !ten.includes(process.env.SIRO_XE)) continue;
    console.log('=== Xe ' + ten);
    for (const [tenLenh, ds] of (LENH[ten] || BANH2)) {
      await napXe(page, { sraXe: XE[ten] });
      const r = await thu(ds);
      // Lúc bật motor đột ngột và lúc phanh gấp thì bánh trượt nên xe có thể xoay vài độ, đó không phải lỗi giữ thẳng
      bc.dong(r[2] > 30 && r[0] < 2 && Math.abs(r[1]) < 4, tenLenh, viet(r));
    }
  }
  if (process.env.SIRO_XE && process.env.SIRO_XE != 'khac') { await browser.close(); process.exit(bc.ket()); }
  console.log('=== Không được đụng tới');
  await napXe(page, { sraXe: TRONG });
  let r = await thu([['banh', 40, 50], ['nghi', 2], ['dung']]);
  bc.dong(r[1] < -20, 'bánh trái 40 %, phải 50 %: vẫn cong sang trái', viet(r));
  await napXe(page, { sraXe: TRONG, sraMotorYeu: { banh: 'phai', phanTram: 8 } });
  r = await thu([['banh', 50, 50], ['nghi', 3], ['dung']]);
  bc.dong(r[1] > 10, 'robot có motor phải yếu 8 %: vẫn lệch phải', viet(r));
  await browser.close();
  process.exit(bc.ket());
})();
