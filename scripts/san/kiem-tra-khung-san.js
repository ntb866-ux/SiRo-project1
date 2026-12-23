// Kiểm tra khung bàn dùng chung (core/khung-san.js) trên mọi bài: sân nào cũng có khung, khung không có
// vật lí, tia của cảm biến không bao giờ chạm khung, camera của cảm biến không thấy khung.
// Cần: web server phục vụ thư mục public ở cổng 1337 (cd public && python3 -m http.server 1337), Playwright.
// Chạy: node scripts/san/kiem-tra-khung-san.js [phần mã bài …]
//       SIRO_PHAN=0/3  → chỉ chạy phần thứ 0 trong 3 phần (để chạy song song)
const path = require('path');
const { chromium } = require('playwright');
const URL = process.env.SIRO_URL || 'http://localhost:1337/index.html';
const GOC = path.join(__dirname, '../../public/san-robot-ao');

(async () => {
  const chon = process.argv.slice(2), [phan, soPhan] = (process.env.SIRO_PHAN || '0/1').split('/').map(Number);
  const dm = require(path.join(GOC, 'core/danh-sach.js')).docTuODia(path.join(GOC, 'thu-thach'));
  const ds = [].concat(...dm.chang.map((c) => c.bai)).filter((id) => !chon.length || chon.some((c) => id.includes(c))).filter((_, i) => i % soPhan == phan);
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  let loi = 0;
  for (const id of ds) {
    const ctx = await browser.newContext({ viewport: { width: 320, height: 240 } });
    const page = await ctx.newPage();
    const loiTrang = [];
    page.on('pageerror', (e) => loiTrang.push(e.message));
    page.on('console', (m) => { if (/khung sân/.test(m.text())) loiTrang.push(m.text()); });
    try {
      await page.goto(URL + '?baiTap=' + id + '&xe=mau');
      await page.waitForFunction(() => window.SRA && SRA.daSanSang && robot.body, null, { timeout: 60000 });
      const kq = await page.evaluate(() => {
        const s = babylon.scene, k = s.meshes.filter((m) => m.sraKhung), kt = SRA.khungSan.kichThuoc, sai = [];
        if (k.length < 13 || !kt) return { sai: ['không có khung'] };
        if (k.some((m) => m.physicsImpostor)) sai.push('khung có vật lí');
        (s.customRenderTargets || []).forEach((r) => { if ((r.renderList || []).some((m) => m.sraKhung)) sai.push('camera cảm biến thấy khung'); });
        // Bắn tia từ giữa sân và từ chỗ xe ra mọi phía, ở nhiều độ cao, cả tia chếch xuống
        const p = robot.body.absolutePosition;
        for (const [x, z] of [[kt.x, kt.z], [p.x, p.z]]) for (const y of [2, 7.6, 7.9, 12]) for (let g = 0; g < 360; g += 5) for (const xuong of [0, -0.1, -1]) {
          const h = new BABYLON.Vector3(Math.sin(g * Math.PI / 180), xuong, Math.cos(g * Math.PI / 180)).normalize();
          const ray = new BABYLON.Ray(new BABYLON.Vector3(x, y, z), h, 600);
          if ((s.multiPickWithRay(ray, () => true) || []).some((c) => c.hit && c.pickedMesh.sraKhung)) { sai.push('tia chạm khung'); return { sai, kt }; }
        }
        // Đủ dấu: xuất phát, đích và vùng cấm nhìn thấy được
        const b = SRA.baiHienTai(), v = b.vung || {}, can = new Set();
        b.mucTieu.filter((d) => d.loai == 'dungTrongVung' || d.loai == 'khongVaoVung').forEach((d) => [].concat(d.vung).forEach((t) => { if (v[t] && !v[t].an && v[t].rong > 0) can.add(t); }));
        (b.cong || []).forEach((g) => { if (v[g.vung] && !v[g.vung].an) can.add(g.vung); });
        const dau = k.filter((m) => m.material && m.material.name == 'sraKhung_dau').length;
        const canDau = can.size + 1 + (b.dauDich ? 1 : 0);
        if (dau != canDau) sai.push('có ' + dau + ' dấu, cần ' + canDau);
        // Mọi vật và xe nằm trong lòng khung
        const ngoai = s.meshes.filter((m) => /^worldBaseObject_/.test(m.id) && m.isVisible && m.getTotalVertices()).filter((m) => {
          const c = m.getBoundingInfo().boundingBox.centerWorld;
          return Math.abs(c.x - kt.x) > kt.rong / 2 + 5 || Math.abs(c.z - kt.z) > kt.dai / 2 + 5;
        });
        if (ngoai.length) sai.push(ngoai.length + ' vật nằm ngoài khung');
        return { sai, kt };
      });
      kq.sai.push(...loiTrang);
      if (kq.sai.length) { loi++; console.log('SAI ' + id + ': ' + kq.sai.join('; ') + ' ' + JSON.stringify(kq.kt || null)); }
    } catch (e) { loi++; console.log('SAI ' + id + ': ' + e.message.split('\n')[0]); }
    await ctx.close();
  }
  await browser.close();
  console.log((ds.length - loi) + '/' + ds.length + ' bài đạt');
  process.exit(loi ? 1 : 0);
})();
