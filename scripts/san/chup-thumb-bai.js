// Chụp ảnh thẻ của bài (480 × 270): xe trong code mẫu của bài đứng ở tiền cảnh, phía sau là sân của bài.
// Ảnh ghi vào public/san-robot-ao/anh-bai/<mã bài>.jpg; trang chọn bài tự lấy ảnh theo mã bài.
// Cần: web server phục vụ thư mục public ở cổng 1337 (cd public && python3 -m http.server 1337), Playwright, Python có Pillow.
// Chạy: node scripts/san/chup-thumb-bai.js [phần mã bài …]      (không ghi tên: chụp hết)
//       SIRO_THU_MUC_ANH=thu-muc  → lưu ra chỗ khác để xem thử
//       SIRO_THU=1                → mỗi bài chụp 4 kiểu máy (KIEU) để chọn: <mã bài>.0.jpg … .3.jpg
//       SIRO_SONG_SONG=3          → số trình duyệt chạy cùng lúc
//
// Máy quay tự đặt sau lưng xe, nhìn về phía điểm "nhin", nên bài nào cũng chụp được mà không cần khai báo.
// Muốn chỉnh thì thêm một dòng vào tệp riêng trong scripts/san/goc-chup/<tên>.json (để các PR thêm bài không xung đột):
//   bai: mã bài; ban: phiên bản sân; xe: { x, y, goc } chỗ đặt xe (mặc định chỗ xuất phát);
//   nhin: [x, y] cm, chỗ máy hướng tới (mặc định: giữa sân); kieu: 0–3, một kiểu trong KIEU;
//   lech: máy lệch khỏi trục xe → nhin bao nhiêu độ; cao: góc máy nhìn xuống (độ); xa: máy cách xe (cm);
//   cho: chờ thêm mấy giây cho vật chuyển động đi tới.
//   Ghi đủ a, b, r và nhin thì máy đứng cố định: a góc phương vị, b góc từ đỉnh (độ), r khoảng cách (cm).
const path = require('path');
const fs = require('fs');
const os = require('os');
const { execFileSync } = require('child_process');
const { mo } = require('../xe/chung.js');

const GOC = path.join(__dirname, '../../public/san-robot-ao');
const THU_MUC = process.env.SIRO_THU_MUC_ANH || path.join(GOC, 'anh-bai');
const KIEU = [
  { lech: 28, cao: 32, xa: 72 },
  { lech: -28, cao: 32, xa: 72 },
  { lech: 28, cao: 46, xa: 105 },
  { lech: -28, cao: 46, xa: 105 },
];

function docDanhSach() {
  const khai = {}, thu = path.join(__dirname, 'goc-chup');
  for (const tep of fs.readdirSync(thu).sort())
    for (const d of JSON.parse(fs.readFileSync(path.join(thu, tep), 'utf8'))) khai[d.bai] = d;
  const ds = [], goc = path.join(GOC, 'thu-thach');
  for (const chang of fs.readdirSync(goc).sort()) {
    if (!fs.statSync(path.join(goc, chang)).isDirectory()) continue;
    for (const tep of fs.readdirSync(path.join(goc, chang)).sort()) {
      if (!tep.endsWith('.json') || tep == 'chang.json') continue;
      const bai = chang + '/' + tep.slice(0, -5);
      ds.push(khai[bai] || { bai });
    }
  }
  return ds;
}

async function chup(s, tam) {
  const { browser, page } = await mo({ q: '?baiTap=' + s.bai + '&xe=mau&chonXe=0' });
  try {
    await page.waitForFunction(() => window.SRA && SRA.daSanSang, null, { timeout: 90000 });
    const may = process.env.SIRO_THU ? KIEU : [Object.assign({}, KIEU[s.kieu || 0], s)];
    const anh = await page.evaluate(async ({ s, may }) => {
      const cho = (ms) => new Promise((r) => setTimeout(r, ms));
      const DO = Math.PI / 180, V = BABYLON.Vector3;
      let tia = $('.sra-bat-tia input:checked');
      if (tia.length) tia.click();                  // ảnh không cần tia đo của cảm biến
      SRA.bienTheCoDinh = s.ban == null ? 0 : s.ban;
      SRA.chonBienThe();
      const bai = Object.assign({}, SRA.baiHienTai());
      if (s.xe) bai.viTriBatDau = s.xe;
      simPanel.worldOptionsSetting = SRA.dungOptionsSan(SRA.san, bai);
      await simPanel.resetSim();
      const t0 = Date.now();
      while (!(robot.sraVatLi && robot.sraVatLi.thoiGian > 0.8) && Date.now() - t0 < 20000) await cho(100);
      await cho(800 + 1000 * (s.cho || 0));

      const scene = babylon.scene;
      // Biển tên bài bị cắt ngang khung hình và lặp lại tên trên thẻ
      scene.meshes.forEach((m) => { if (m.material && m.material.name == 'sraKhung_bien') m.isVisible = false; });
      // Bỏ vệt sáng của đèn trên mặt sân: nó che mất nét vẽ mẫu và màu của các ô
      scene.lights.forEach((d) => { d.specular = BABYLON.Color3.Black(); });
      scene.materials.forEach((v) => { if (v.isFrozen) v.unfreeze(); });
      const xe = robot.body.getAbsolutePosition().clone();
      const k = SRA.khungSan.kichThuoc || { x: 0, z: 0 };
      const nhin = s.nhin ? new V(s.nhin[0], 0, s.nhin[1]) : new V(k.x, 0, k.z);
      let huong = Math.atan2(nhin.z - xe.z, nhin.x - xe.x);
      // Xe đứng ngay chỗ cần nhìn: nhìn theo hướng mũi xe
      if (Math.hypot(nhin.x - xe.x, nhin.z - xe.z) < 12) huong = (90 - (bai.viTriBatDau && bai.viTriBatDau.goc || 0)) * DO;

      const FOV = 0.8, TI_LE = 16 / 9, ra = [];
      for (const m of may) {
        let cam;
        if (m.a != null) cam = new BABYLON.ArcRotateCamera('mayChup', m.a * DO, m.b * DO, m.r, nhin, scene);
        else {
          const h = huong + m.lech * DO, c = m.cao * DO;
          const vt = new V(xe.x - m.xa * Math.cos(c) * Math.cos(h), xe.y + m.xa * Math.sin(c), xe.z - m.xa * Math.cos(c) * Math.sin(h));
          // Xoay máy để xe nằm lệch sang một bên và ở phần dưới khung hình, chừa chỗ cho sân
          const ngang = Math.atan(0.36 * Math.tan(FOV / 2) * TI_LE) / Math.cos(c) * Math.sign(m.lech || 1), doc = Math.atan(0.3 * Math.tan(FOV / 2));
          const h2 = h - ngang, c2 = c - doc;
          cam = new BABYLON.FreeCamera('mayChup', vt, scene);
          cam.setTarget(vt.add(new V(Math.cos(c2) * Math.cos(h2), -Math.sin(c2), Math.cos(c2) * Math.sin(h2))));
        }
        cam.fov = FOV; cam.minZ = 1; cam.maxZ = 10000;
        await cho(100);
        ra.push(await new Promise((r) => BABYLON.Tools.CreateScreenshotUsingRenderTarget(babylon.engine, cam, { width: 960, height: 540 }, r, 'image/png', 4, true)));
        cam.dispose();
      }
      return ra;
    }, { s, may });
    anh.forEach((du, i) => {
      const goc = path.join(tam, s.bai.replace('/', '_') + i + '.png');
      fs.writeFileSync(goc, Buffer.from(du.split(',')[1], 'base64'));
      const ra = path.join(THU_MUC, s.bai + (anh.length > 1 ? '.' + i : '') + '.jpg');
      fs.mkdirSync(path.dirname(ra), { recursive: true });
      execFileSync('python3', ['-c', 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").resize((480, 270), Image.LANCZOS).save(sys.argv[2], quality=86, progressive=True)', goc, ra]);
    });
  } finally {
    await browser.close();
  }
}

(async () => {
  const chon = process.argv.slice(2);
  const viec = docDanhSach().filter((s) => !chon.length || chon.some((c) => s.bai.includes(c)));
  const tam = fs.mkdtempSync(path.join(os.tmpdir(), 'thumb-'));
  const loi = [];
  let xong = 0;
  const tong = viec.length;
  async function tho() {
    for (let s; (s = viec.shift());) {
      try {
        await chup(s, tam).catch(() => chup(s, tam));   // máy bận có thể hết giờ chờ: thử lại một lần
        console.log(++xong + '/' + tong, s.bai);
      } catch (e) {
        loi.push(s.bai);
        console.log('LỖI', s.bai, e.message.split('\n')[0]);
      }
    }
  }
  await Promise.all(Array.from({ length: +process.env.SIRO_SONG_SONG || 3 }, tho));
  if (loi.length) { console.log(loi.length + ' bài chưa chụp được:', loi.join(' ')); process.exit(1); }
})();
