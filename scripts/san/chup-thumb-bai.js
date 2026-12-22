// Chụp ảnh nhỏ của bài: xe lắp mô-đun kiểu mBot (đúng xe trong code mẫu của bài) đứng trên sân của bài.
// Ảnh ghi vào đường dẫn "anhBai" của tệp bài (320 × 320), trang chọn bài hiện ảnh này.
// Cần: web server phục vụ thư mục public ở cổng 1337 (cd public && python3 -m http.server 1337), Playwright, Python có Pillow.
// Chạy: node scripts/san/chup-thumb-bai.js [phần mã bài …]      (không ghi tên: chụp hết)
//       SIRO_THU_MUC_ANH=thu-muc  → lưu ra chỗ khác để xem thử
const path = require('path');
const fs = require('fs');
const os = require('os');
const { execFileSync } = require('child_process');
const { mo } = require('../xe/chung.js');

const GOC = path.join(__dirname, '../../public/san-robot-ao');
const CHANG = '08-thu-thach-co-ban/', THI = '12-san-thi-robot/';

// t: điểm nhìn [x, y] cm; a: góc phương vị, b: góc từ đỉnh (độ); r: khoảng cách (cm);
// xe: chỗ đặt xe (mặc định chỗ xuất phát); ban: phiên bản sân; cho: chờ thêm mấy giây cho vật chuyển động đi tới
const ANH = [
  { bai: CHANG + 'maze-perfect-me-cung-ngau-nhien', ban: 20, a: -100, b: 30, r: 285, t: [8, -6] },
  { bai: CHANG + 'conditions-7-ba-mau-ba-huong', ban: 2, a: -65, b: 42, r: 88, t: [2, 7] },
  { bai: CHANG + 'loops-2b-vong-ba-goc', a: -115, b: 38, r: 128, t: [27, -2] },
  { bai: CHANG + 'loops-5-nhat-ba-dong-xu', a: -115, b: 44, r: 130, t: [27, 26] },
  { bai: CHANG + 'dungeon-4-o-vang-mo-cong', a: -55, b: 46, r: 178, t: [45, 28], xe: { x: 75, y: 50, goc: 270 } },
  { bai: CHANG + 'loops-5b-hinh-so-8', a: -115, b: 44, r: 165, t: [2, -2] },
  { bai: CHANG + 'dungeon-3-quai-vat-tuan-tra', a: -60, b: 50, r: 150, t: [14, 42] },
  { bai: '03-cam-bien-mau/09-den-giao-thong', a: -70, b: 48, r: 135, t: [4, -40], xe: { x: 0, y: -62, goc: 0 } },
  { bai: '07-but-ve/05-xoan-oc-vuong', a: -90, b: 25, r: 150, t: [5, 0] },
  { bai: '07-but-ve/06-duong-tron-ban-kinh-40', a: -90, b: 30, r: 135, t: [-3, 0] },
  { bai: '02-vong-lap/02-khoi-tu-tao-tua-bin-gio', a: -90, b: 28, r: 205, t: [2, 2] },
  { bai: '03-cam-bien-cham-khoang-cach/07-huong-trong-nhat', ban: 0, a: -110, b: 38, r: 190, t: [6, 0] },
  { bai: '03-cam-bien-cham-khoang-cach/08-xe-bam-duoi', a: -55, b: 58, r: 95, t: [0, -112] },
  { bai: '03-cam-bien-cham-khoang-cach/09-khe-do-du-dai', ban: 0, a: -145, b: 48, r: 130, t: [18, -72] },
  { bai: CHANG + 'forklift-0-xe-nang-nam-cham', a: -50, b: 52, r: 75, t: [4, 46], xe: { x: 0, y: 32, goc: 0 } },
  { bai: THI + '06-vong-quanh-ba-cot', a: -75, b: 40, r: 230, t: [0, -8], xe: { x: -34, y: -14, goc: 315 } },
  { bai: THI + '07-me-cung-vach', ban: 0, a: -100, b: 30, r: 235, t: [0, -6], xe: { x: 0, y: -80, goc: 0 } },
  { bai: THI + '08-xe-tu-lai', ban: 0, a: -120, b: 40, r: 300, t: [-15, -5], xe: { x: -100, y: -40, goc: 0 } },
  { bai: THI + '09-mat-ban', ban: 0, a: -70, b: 50, r: 265, t: [12, 0], xe: { x: 43, y: 0, goc: 90 } },
  { bai: THI + '10-gom-lon', ban: 0, a: -80, b: 40, r: 245, t: [-5, 5], xe: { x: -58, y: -46, goc: 0 } },
  { bai: THI + '11-duong-dua-hai-vach', a: -100, b: 32, r: 290, t: [0, -8], xe: { x: -60, y: -20, goc: 0 } },
  { bai: THI + '12-chua-chay', ban: 0, a: -95, b: 30, r: 290, t: [0, -8], xe: { x: 0, y: -35, goc: 270 } },
  { bai: THI + '13-cuu-nan-nhan', ban: 0, a: -75, b: 45, r: 150, t: [0, -20], xe: { x: 0, y: -58, goc: 0 } },
  { bai: THI + '14-doc-bap-benh', ban: 1, a: -120, b: 48, r: 330, t: [-25, 0], xe: { x: -120, y: -100, goc: 0 } },
  { bai: THI + '15-da-bong', ban: 0, a: -75, b: 45, r: 230, t: [0, 5], xe: { x: 0, y: -74, goc: 0 } },
];

(async () => {
  // Bài mới: ghi góc chụp vào tệp riêng scripts/san/goc-chup/<tên>.json (mảng các dòng như ANH),
  // đừng thêm vào ANH, để các PR thêm bài không xung đột nhau.
  const THU = path.join(__dirname, 'goc-chup');
  for (const tep of fs.readdirSync(THU).sort()) ANH.push(...JSON.parse(fs.readFileSync(path.join(THU, tep), 'utf8')));
  const chon = process.argv.slice(2);
  const tam = fs.mkdtempSync(path.join(os.tmpdir(), 'thumb-'));
  for (const s of ANH) {
    if (chon.length && !chon.some((c) => s.bai.includes(c))) continue;
    const { browser, page } = await mo({ q: '?baiTap=' + s.bai + '&xe=mau' });
    await page.waitForFunction(() => window.SRA && SRA.daSanSang, null, { timeout: 90000 });
    const du = await page.evaluate(async (s) => {
      const cho = (ms) => new Promise((r) => setTimeout(r, ms));
      $('.sra-bat-tia input:checked').click();      // ảnh nhỏ không cần tia đo của cảm biến
      SRA.bienTheCoDinh = s.ban == null ? null : s.ban;
      SRA.chonBienThe();
      const bai = Object.assign({}, SRA.baiHienTai());
      if (s.xe) bai.viTriBatDau = s.xe;
      simPanel.worldOptionsSetting = SRA.dungOptionsSan(SRA.san, bai);
      await simPanel.resetSim();
      const t0 = Date.now();
      while (!(robot.sraVatLi && robot.sraVatLi.thoiGian > 0.8) && Date.now() - t0 < 20000) await cho(100);
      await cho(800 + 1000 * (s.cho || 0));
      const cam = new BABYLON.ArcRotateCamera('mayChup', s.a * Math.PI / 180, s.b * Math.PI / 180, s.r,
        new BABYLON.Vector3(s.t[0], 0, s.t[1]), babylon.scene);
      cam.fov = 0.8; cam.minZ = 1; cam.maxZ = 10000;
      await cho(200);
      return new Promise((r) => BABYLON.Tools.CreateScreenshotUsingRenderTarget(babylon.engine, cam, { width: 640, height: 640 }, r, 'image/png', 4, true));
    }, s);
    await browser.close();
    const anhBai = JSON.parse(fs.readFileSync(path.join(GOC, 'thu-thach', s.bai + '.json'), 'utf8')).anhBai;
    const goc = path.join(tam, 'goc.png');
    fs.writeFileSync(goc, Buffer.from(du.split(',')[1], 'base64'));
    const ra = process.env.SIRO_THU_MUC_ANH ? path.join(process.env.SIRO_THU_MUC_ANH, path.basename(s.bai) + '.png') : path.join(GOC, anhBai);
    execFileSync('python3', ['-c', 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").resize((320, 320), Image.LANCZOS).save(sys.argv[2])', goc, ra]);
    console.log(s.bai, '→', ra);
  }
})();
