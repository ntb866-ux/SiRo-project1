// Kiểm tra khóa code mẫu: chưa nhập mật khẩu thì không lối nào ra code mẫu; nhập đúng thì mở; khóa lại thì
// bài làm cũ trở về và code mẫu không còn trong bộ nhớ trình duyệt.
// Chạy: SIRO_MAT_KHAU=… node scripts/code-mau/kiem-tra-mat-khau.js   (cần máy chủ ở cổng 1337)
//       Không có SIRO_MAT_KHAU thì chỉ kiểm tra phần đang khóa.
const { chromium } = require('playwright');
const URL = process.env.SIRO_URL || 'http://localhost:1337/index.html';
const MK = process.env.SIRO_MAT_KHAU, ANH = process.env.SIRO_ANH;
const BAI = '01-di-chuyen/02-re-toi-o-dich';
(async () => {
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  let loi = 0;
  const dong = (ok, ten, them) => { if (!ok) loi++; console.log((ok ? 'ĐẠT ' : 'SAI ') + ten + (ok ? '' : ' ' + JSON.stringify(them))); };
  const page = await (await browser.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  page.on('pageerror', (e) => dong(false, 'lỗi trang: ' + e.message));
  const sanSang = async () => {
    await page.waitForFunction(() => window.SRA && SRA.daSanSang && document.querySelector('.sra-giao-vien'), null, { timeout: 90000 });
    await page.waitForTimeout(1200);
  };
  const khoi = () => page.evaluate(() => blockly.workspace.getAllBlocks(false).filter((b) => !b.isShadow()).map((b) => b.type).join());
  const mo = () => page.click('.sra-giao-vien summary');

  await page.goto(URL + '?baiTap=' + BAI + '&xe=mau&giaoVien=1');
  await sanSang();
  dong(await khoi() == 'when_started', '?xe=mau và ?giaoVien=1 không mở được code mẫu khi chưa nhập mật khẩu', await khoi());
  await page.goto(URL + '?baiTap=' + BAI + '&chonXe=0');
  await sanSang();
  await page.click('.sra-khoi-hang button');
  await page.waitForTimeout(900);
  const baiLam = await khoi();
  await mo();
  await page.fill('.sra-mat-khau input', 'sai');
  await page.press('.sra-mat-khau input', 'Enter');
  await page.waitForFunction(() => $('.sra-mat-khau [role=status]').text(), null, { timeout: 20000 });
  dong(await page.locator('.sra-nap-code-mau').count() == 0, 'mật khẩu sai: không có nút Mở code mẫu');
  if (ANH) await page.screenshot({ path: ANH + '/mk-sai.png' });
  if (MK) {
    await page.fill('.sra-mat-khau input', MK);
    await page.press('.sra-mat-khau input', 'Enter');
    await page.click('.sra-nap-code-mau', { timeout: 20000 });
    await page.waitForFunction(() => blockly.workspace.getAllBlocks(false).filter((b) => /^sra_/.test(b.type)).length == 3, null, { timeout: 30000 });
    dong(true, 'mật khẩu đúng: code mẫu mở ra');
    if (ANH) await page.screenshot({ path: ANH + '/mk-dung.png' });
    await page.waitForTimeout(3000);                    // chờ GEARS tự lưu
    await Promise.all([page.waitForNavigation(), page.click('.sra-khoa-lai')]);
    await sanSang();
    dong(await khoi() == baiLam, 'khóa lại: bài làm cũ trở về', { truoc: baiLam, sau: await khoi() });
    const con = await page.evaluate(() => Object.keys(localStorage).filter((k) => /sra_quay/.test(localStorage[k])));
    dong(!con.length, 'code mẫu không còn trong bộ nhớ trình duyệt', con);
    dong(await page.locator('.sra-mat-khau').count() == 1, 'khóa lại: phải nhập mật khẩu lần nữa');
  }
  await browser.close();
  process.exit(loi ? 1 : 0);
})();
