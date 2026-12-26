// Chụp hình robot và cảm biến nền trong suốt cho trang mở đầu (public/mo-dau.html).
// Hình lấy từ chính mô hình 3D của xe (san-robot-ao/xe/), nên sửa linh kiện thì chạy lại tệp này.
// Ảnh lưu ở public/hinh-anh/mo-dau/: xe-*.webp (đủ khung 1600 × 1000, cùng một máy quay với san.webp), cb-*.webp (vuông 720).
// Cần: web server phục vụ thư mục public ở cổng 1337 (cd public && python3 -m http.server 1337), Playwright, Python có Pillow và numpy.
// Chạy: node scripts/robot/chup-anh-mo-dau.js [tên …]      (không ghi tên: chụp hết; đổi máy quay thì chụp lại hết, 'san' trước)
const path = require('path');
const fs = require('fs');
const os = require('os');
const { execFileSync } = require('child_process');
const { mo } = require('../xe/chung.js');

const THU_MUC = process.env.SIRO_THU_MUC_ANH || path.join(__dirname, '../../public/hinh-anh/mo-dau');

// mau: tên robot mẫu lấy cấu hình; sua: trường sraXe ghi đè; tay: góc nâng cánh tay (độ); z: dời xe dọc thân cho nằm giữa sân
const XE = [
  { ten: 'xe-do-line', mau: 'siro_xeLapRap', sua: { son: { khung: '#1565c0' } }, z: -4 },
  { ten: 'xe-me-cung', mau: 'maze', sua: { son: { khung: '#2e7d32' } }, z: -4 },
  { ten: 'xe-can-cau', mau: 'crane', sua: { son: { khung: '#f9a825' } }, tay: 35, z: -9 },
  { ten: 'xe-camera', mau: 'WROSport', sua: { son: { khung: '#6a1b9a' } }, z: -4 },
  { ten: 'xe-mecanum', mau: 'siro_xeLapRap', sua: { banh: 'mecanum', son: { khung: '#c62828' } }, z: -4 },
];
// xe: cấu hình lắp có cảm biến đó; giu: id chi tiết được giữ lại; a, b: góc máy quay (độ)
const CAM_BIEN = [
  { ten: 'cb-sieu-am', xe: { sa: [{ gia: 'truoc', loai: 'sieuAm', u: 0, goc: 0 }] }, giu: '^sieuAm' },
  { ten: 'cb-laze', xe: { sa: [{ gia: 'truoc', loai: 'laze', u: 0, goc: 0 }] }, giu: '^sieuAm' },
  { ten: 'cb-do-line', xe: { duoi: [{ loai: 'doLine', x: 0 }] }, giu: '^doLine', b: 118 },
  { ten: 'cb-mau', xe: { duoi: [{ loai: 'mau', x: 0 }] }, giu: '^mau', b: 118 },
  { ten: 'cb-cham', xe: { duoi: [{ loai: 'cham', x: 0 }] }, giu: '^(cham|giaCham)$', canGat: true, a: 62, b: 46 },
  { ten: 'cb-gyro', xe: { tren: [{ loai: 'gyro', x: 0, z: 4 }] }, giu: '^gyro', b: 50 },
  { ten: 'cb-gps', xe: { tren: [{ loai: 'gps', x: 0, z: 4 }] }, giu: '^gps', b: 54 },
  { ten: 'cb-camera', xe: { sa: [{ gia: 'truoc', loai: 'camera', u: 0, goc: 0 }] }, giu: '^sieuAm' },
];

// Khử răng cưa bằng cách thu nhỏ; ảnh dựng có màu đã nhân alpha nên phải chia lại, nếu không viền sẽ bị đen.
const PY = `
import sys, json
import numpy as np
from PIL import Image, ImageFilter
v = json.loads(sys.argv[1])
def doc(t, co):
    return np.asarray(Image.open(t).convert('RGBA').resize(co, Image.BOX)).astype(np.float32) / 255
if v['kieu'] == 'cb':
    h = Image.open(v['hinh']).convert('RGBA'); x0, y0, x1, y1 = h.getchannel('A').getbbox()
    c = int(max(x1 - x0, y1 - y0) * 1.06); mx, my = (x0 + x1) // 2, (y0 + y1) // 2
    h = h.crop((mx - c // 2, my - c // 2, mx - c // 2 + c, my - c // 2 + c)).resize((720, 720), Image.BOX)
    a = np.asarray(h).astype(np.float32) / 255
else:
    a = doc(v['hinh'], (1600, 1000))
    if v.get('bong'):
        b = Image.fromarray((doc(v['bong'], (1600, 1000))[..., 3] * 255).astype(np.uint8))
        b = np.maximum(np.asarray(b.filter(ImageFilter.GaussianBlur(5))) * .3, np.asarray(b.filter(ImageFilter.GaussianBlur(20))) * .34).astype(np.float32) / 255
        b = b * (doc(v['san'], (1600, 1000))[..., 3] > .99)      # bóng chỉ rơi trên mặt sân, không tràn ra ngoài mép
        mau = np.array([.05, .12, .26], np.float32)
        a[..., :3] += mau * (b * (1 - a[..., 3]))[..., None]
        a[..., 3] += b * (1 - a[..., 3])
al = a[..., 3:4]
a[..., :3] = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-4), 0)
Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(v['ra'], quality=88, method=6)
`;

(async () => {
  const chon = process.argv.slice(2), can = (t) => !chon.length || chon.includes(t);
  const { browser, page } = await mo({ viewport: { width: 600, height: 450 } });
  const tam = fs.mkdtempSync(path.join(os.tmpdir(), 'mo-dau-'));
  const luu = (ten, url) => { const t = path.join(tam, ten + '.png'); fs.writeFileSync(t, Buffer.from(url.split(',')[1], 'base64')); return t; };
  const xuat = (v) => { execFileSync('python3', ['-c', PY, JSON.stringify(v)]); console.log(path.basename(v.ra), Math.round(fs.statSync(v.ra).size / 1024) + ' KB'); };
  fs.mkdirSync(THU_MUC, { recursive: true });

  await page.evaluate(() => {
    // Chụp chỉ các lưới trong ds, nền trong suốt, đèn riêng sáng hơn đèn của sân
    window.chupRieng = async (ds, cam, co) => {
      const s = babylon.scene, B = BABYLON, hien = new Set(ds);
      const cu = s.meshes.map((m) => [m, m.isVisible]); s.meshes.forEach((m) => { m.isVisible = hien.has(m); });
      const den = s.lights.map((l) => [l, l.isEnabled()]); s.lights.forEach((l) => l.setEnabled(false));
      const d1 = new B.HemisphericLight('d1', new B.Vector3(0, 1, 0), s); d1.intensity = 0.75; d1.groundColor = new B.Color3(.5, .53, .6);
      const d2 = new B.DirectionalLight('d2', cam.getForwardRay().direction.add(new B.Vector3(0, -.9, 0)).normalize(), s); d2.intensity = 0.65;
      const nen = s.clearColor; s.clearColor = new B.Color4(0, 0, 0, 0);
      const url = await new Promise((r) => B.Tools.CreateScreenshotUsingRenderTarget(babylon.engine, cam, co, r, 'image/png', 4, false));
      s.clearColor = nen; d1.dispose(); d2.dispose();
      den.forEach(([l, b]) => l.setEnabled(b)); cu.forEach(([m, b]) => { m.isVisible = b; });
      return url;
    };
    window.mayQuay = (a, b, r, dich, fov) => {
      const c = new BABYLON.ArcRotateCamera('mayMoDau', a * Math.PI / 180, b * Math.PI / 180, r, dich, babylon.scene);
      c.fov = fov; c.minZ = 1; c.maxZ = 2000; c.computeWorldMatrix(true); return c;
    };
    window.mayXe = () => mayQuay(52, 66, 78, new BABYLON.Vector3(0, 1.2, 0), 0.36);
  });

  if (can('san')) {
    const url = await page.evaluate(async () => {
      const B = BABYLON, s = babylon.scene, ds = [];
      const phang = (ten, mau) => { const m = new B.StandardMaterial(ten, s); m.disableLighting = true; m.emissiveColor = B.Color3.FromHexString(mau); return m; };
      const tam = (x, y, z, w, h, d, vl) => { const m = B.MeshBuilder.CreateBox('san', { width: w, height: h, depth: d }, s); m.position.set(x, y, z); m.material = vl; ds.push(m); };
      const R = 14.5;
      tam(0, -.45, 0, 2 * R, .8, 2 * R, phang('nen', '#E3EDFC'));
      tam(0, -.7, 0, 2 * R + .02, .5, 2 * R + .02, phang('vien', '#9DBFEE'));
      for (let i = -14; i <= 14; i += 1) {
        const dam = i % 5 == 0, w = dam ? .13 : .05, vl = dam ? phang('l1', '#8DB4EA') : phang('l2', '#BDD4F4');
        tam(i, -.03 + (dam ? .01 : 0), 0, w, .02, 2 * R, vl); tam(0, -.03 + (dam ? .01 : 0), i, 2 * R, .02, w, vl);
      }
      const c = mayXe(), u = await chupRieng(ds, c, { width: 3200, height: 2000 });
      c.dispose(); ds.forEach((m) => m.dispose()); return u;
    });
    xuat({ kieu: 'xe', hinh: luu('san', url), ra: path.join(THU_MUC, 'san.webp') });
  }

  for (const s of XE) {
    if (!can(s.ten)) continue;
    const kq = await page.evaluate(async (s) => {
      const B = BABYLON, cho = (ms) => new Promise((r) => setTimeout(r, ms));
      const t = JSON.parse(JSON.stringify(robotTemplates.find((x) => x.name == s.mau)));
      t.sraXe = Object.assign({}, t.sraXe, s.sua);
      await main.loadRobot(JSON.stringify(t));
      const t0 = Date.now();
      while (!(robot.sraVatLi && robot.sraVatLi.thoiGian > 0.8) && Date.now() - t0 < 30000) await cho(100);
      if (s.tay) { const tay = (robot.sraTacDong || []).find((x) => x.sraLoai == 'tay'); tay.quayToi(s.tay); await cho(5000); }
      // Sao lưới ra khỏi xe đang chạy vật lí, đưa về gốc sân, mũi xe về +z
      const goc = robot.body, dao = B.Matrix.Invert(B.Matrix.Compose(B.Vector3.One(), goc.absoluteRotationQuaternion, goc.getAbsolutePosition()));
      const cao = robot.sraKhoiLuong.than.tam, dua = dao.multiply(B.Matrix.Translation(cao[0], cao[1], cao[2] + s.z));
      const den = new B.StandardMaterial('bong', babylon.scene); den.disableLighting = true; den.emissiveColor = B.Color3.Black(); den.backFaceCulling = false;
      const xe = [], bong = [];
      robot.sraLuoi.forEach((m) => {
        m.computeWorldMatrix(true);
        const w = m.getWorldMatrix().multiply(dua);
        const c = m.clone('sao', null); c.parent = null; c.makeGeometryUnique(); c.position.setAll(0); c.rotationQuaternion = null; c.rotation.setAll(0); c.scaling.setAll(1);
        c.bakeTransformIntoVertices(w); xe.push(c);
        const b = c.clone('bong', null); b.scaling.y = .0005; b.material = den; bong.push(b);
      });
      const cam = mayXe(), co = { width: 3200, height: 2000 };
      const u1 = await chupRieng(xe, cam, co), u2 = await chupRieng(bong, cam, co);
      cam.dispose(); xe.concat(bong).forEach((m) => m.dispose());
      return [u1, u2];
    }, s);
    xuat({ kieu: 'xe', hinh: luu(s.ten, kq[0]), bong: luu(s.ten + '-bong', kq[1]), san: path.join(THU_MUC, 'san.webp'), ra: path.join(THU_MUC, s.ten + '.webp') });
  }

  for (const s of CAM_BIEN) {
    if (!can(s.ten)) continue;
    const url = await page.evaluate(async (s) => {
      const B = BABYLON, sc = babylon.scene;
      const trong = { sa: [], duoi: [], gam: [], tren: [], but: false };
      const x = SRALinhKien.lapXe(Object.assign(trong, s.xe)), re = new RegExp(s.giu);
      SRALinhKien.tinhXe(x);      // chuẩn hoá các khối trước khi dựng hình
      const goc = new B.TransformNode('gocCb', sc);
      const ct = x.than.filter((c) => re.test(c.id));
      if (!ct.length) throw new Error(s.ten + ': không thấy chi tiết ' + s.giu + ' trong ' + x.than.map((c) => c.id));
      let ds = SRAXeDungHinh.dungVat(sc, 'cb', ct, [0, 0, 0], goc, { doBong: false });
      if (s.canGat) ds = ds.concat(SRAXeDungHinh.dungVat(sc, 'cb', [x.canGat], x.canGat.tam.map((v) => -v), goc, { doBong: false }));
      let nho = new B.Vector3(1e9, 1e9, 1e9), lon = nho.scale(-1);
      ds.forEach((m) => { m.computeWorldMatrix(true); const b = m.getBoundingInfo().boundingBox; nho = B.Vector3.Minimize(nho, b.minimumWorld); lon = B.Vector3.Maximize(lon, b.maximumWorld); });
      const cam = mayQuay(s.a || 58, s.b || 62, lon.subtract(nho).length() * 3.4, nho.add(lon).scale(.5), 0.36);
      cam.minZ = .1;
      const u = await chupRieng(ds, cam, { width: 2400, height: 2400 });
      cam.dispose(); ds.forEach((m) => m.dispose()); goc.dispose(); return u;
    }, s);
    xuat({ kieu: 'cb', hinh: luu(s.ten, url), ra: path.join(THU_MUC, s.ten + '.webp') });
  }
  await browser.close();
  fs.rmSync(tam, { recursive: true });
})();
