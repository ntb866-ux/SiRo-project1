// Kiểm tra mục "Khối cần dùng": bài nào cũng có khối di chuyển hoặc cảm biến, học sinh không thấy code mẫu,
// vẽ mục không đụng tới chương trình đang có; bấm và kéo thì khối sang vùng lập trình.
// Chạy: node scripts/code-mau/kiem-tra-khoi-can-dung.js [phần mã bài …]   (cần máy chủ ở cổng 1337)
//       Không ghi mã bài: mở thật vài bài tiêu biểu, và tính danh sách khối cho mọi bài trong cùng một trang.
//       SIRO_ANH=thu-muc → chụp ảnh từng bài
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const URL = process.env.SIRO_URL || 'http://localhost:1337/index.html';
const GOC = path.join(__dirname, '../../public/san-robot-ao');
const ANH = process.env.SIRO_ANH;
const chon = process.argv.slice(2).length ? process.argv.slice(2)
  : ['01-di-chuyen/02-re-toi-o-dich', '03-cam-bien-mau/05-do-line-3-cam-bien', '03-cam-bien-cham-khoang-cach/02-dung-cach-tuong-20cm'];

(async () => {
  const cacBai = [].concat(...require(path.join(GOC, 'core/danh-sach.js')).docTuODia(path.join(GOC, 'thu-thach')).chang.map((c) => c.bai))
    .filter((id) => chon.some((c) => id.includes(c)));
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  if (ANH) fs.mkdirSync(ANH, { recursive: true });
  let loi = 0;
  for (const id of cacBai) {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 } });
    const page = await ctx.newPage();
    const sai = [];
    page.on('pageerror', (e) => sai.push('lỗi trang: ' + e.message));
    page.on('console', (m) => { if (m.type() == 'error' && /Khối cần dùng/.test(m.text())) sai.push(m.text()); });
    await page.goto(URL + '?baiTap=' + id + '&chonXe=0');
    await page.waitForFunction(() => window.SRA && SRA.daSanSang && document.querySelector('.sra-code-mau'), null, { timeout: 90000 });
    await page.evaluate(() => { $('.dialogScreen').remove(); });
    await page.waitForTimeout(700);
    const soBien = await page.evaluate(() => [blockly.workspace, blockly.displayedWorkspace].map((w) => w.getAllVariables().length));
    if (soBien[0] != soBien[1]) sai.push('vẽ mục để sót biến: ' + soBien);
    const demKhoi = () => page.evaluate(() => [blockly.workspace, blockly.displayedWorkspace].map((w) => w.getAllBlocks(false).filter((b) => !b.isShadow()).length));
    const nhom = await page.evaluate(() => $('.sra-khoi-can-dung h3').get().map((h) => h.textContent + ': ' +
      $(h).next().find('button').get().map((b) => b.getAttribute('aria-label').replace(/^[^:]*: /, '')).join(' | ')));
    if (!nhom.some((n) => /^(Di chuyển|Cảm biến)/.test(n))) sai.push('không có khối di chuyển hay cảm biến');
    if (await page.locator('.sra-nap-code-mau').count()) sai.push('học sinh vẫn thấy code mẫu');
    if (/code mẫu|chương trình mẫu/i.test(await page.evaluate(() => $('#sraKhung').text()))) sai.push('khung đề bài còn nhắc code mẫu');
    const [a0, h0] = await demKhoi();
    if (a0 != h0) sai.push('vùng ẩn và vùng hiện lệch nhau: ' + a0 + ' / ' + h0);
    const nut = page.locator('.sra-khoi-hang button').first();
    if (await nut.count()) {
      if (ANH) await page.screenshot({ path: path.join(ANH, id.replace(/\//g, '_') + '.png') });
      await nut.click();
      await page.waitForTimeout(300);
      let [a, h] = await demKhoi();
      if (a != a0 + 1 || h != h0 + 1) sai.push('bấm khối: ' + a0 + ' → ' + a + ' / ' + h);

      // Kéo khối lệnh đầu tiên thả ngay dưới khối cuối của chương trình: phải nối vào
      const keo = page.locator('.sra-khoi-hang button[data-khoi^="sra_d"]').first();
      if (await keo.count()) {
        await keo.scrollIntoViewIfNeeded();
        const tu = await keo.boundingBox();
        const toi = await page.evaluate(() => {
          let b = blockly.displayedWorkspace.getTopBlocks().find((k) => k.type == 'when_started').lastConnectionInStack(true).getSourceBlock();
          let r = b.pathObject.svgPath.getBoundingClientRect();
          return { id: b.id, x: r.left, y: r.bottom };
        });
        await page.mouse.move(tu.x + 12, tu.y + 14);
        await page.mouse.down();
        await page.mouse.move(tu.x + 60, tu.y + 20, { steps: 4 });
        await page.mouse.move(toi.x + 14, toi.y + 18, { steps: 25 });
        await page.mouse.up();
        await page.waitForTimeout(400);
        const noi = await page.evaluate((t) => [blockly.displayedWorkspace, blockly.workspace].map((w) => {
          let k = w.getBlockById(t).getNextBlock(); return k && k.type;
        }), toi.id);
        [a, h] = await demKhoi();
        if (!noi[0] || noi[0] != noi[1] || a != a0 + 2 || h != h0 + 2) sai.push('kéo khối không nối vào chương trình: ' + noi + ' ' + a + ' / ' + h);
        if (await page.locator('.sra-khoi-bay').count()) sai.push('hình khối bay còn sót');
      }
      if (ANH) await page.screenshot({ path: path.join(ANH, id.replace(/\//g, '_') + '-sau-keo.png') });
    }
    if (sai.length) loi++;
    console.log((sai.length ? 'SAI ' : 'ĐẠT ') + id + '\n  ' + nhom.join('\n  ') + sai.map((s) => '\n  !! ' + s).join(''));
    await ctx.close();
  }
  if (!process.argv[2]) {
    const page = await browser.newPage();
    await page.goto(URL + '?baiTap=' + cacBai[0] + '&chonXe=0');
    await page.waitForFunction(() => window.SRA && SRA.daSanSang && document.querySelector('.sra-code-mau'), null, { timeout: 90000 });
    const moi = [].concat(...require(path.join(GOC, 'core/danh-sach.js')).docTuODia(path.join(GOC, 'thu-thach')).chang.map((c) => c.bai));
    const kq = await page.evaluate(async (ids) => {
      let ra = [];
      for (const id of ids) {
        try {
          let mau = await SRA.docJSON(SRA.GOC + 'code-mau/' + id + '.json');
          let muc = SRA.khoiCanDung.ve(SRACodeMau.xml(mau.chuongTrinh));
          let nut = muc ? Array.from(muc.querySelectorAll('button')) : [];
          let rong = nut.filter((b) => !(b.querySelector('svg').getAttribute('width') > 20)).length;
          let nhom = muc ? Array.from(muc.querySelectorAll('h3')).map((h) => h.textContent) : [];
          ra.push([id, nut.length, rong ? 'hình khối rỗng' : (nhom.includes('Di chuyển') || nhom.includes('Cảm biến')) ? '' : 'không có khối di chuyển hay cảm biến',
            nut.map((b) => b.getAttribute('data-khoi'))]);
        } catch (e) { ra.push([id, 0, e.message, []]); }
      }
      return ra;
    }, moi);
    const sai = kq.filter((k) => k[2]);
    loi += sai.length;
    sai.forEach((k) => console.log('SAI ' + k[0] + ': ' + k[2]));
    console.log('Danh sách khối của ' + kq.length + ' bài: ' + (kq.length - sai.length) + ' đạt; nhiều nhất ' + Math.max(...kq.map((k) => k[1])) +
      ' khối (' + kq.reduce((a, b) => b[1] > a[1] ? b : a)[0] + '); các loại: ' + [...new Set([].concat(...kq.map((k) => k[3])))].join(', '));
  }
  await browser.close();
  console.log(loi ? loi + ' lỗi.' : 'Tất cả ' + cacBai.length + ' bài mở thật đều đạt.');
  process.exit(loi ? 1 : 0);
})();
