// Kiểm tra bảng khối kiểu mới (bang-khoi.js): dải nút tròn, bảng ghim, kéo thả, tìm, biến mới, viền vàng.
// Chạy: node scripts/xe/kiem-tra-bang-khoi.js   (cần máy chủ ở cổng 1337, khoảng 30 giây)
// SIRO_ANH=thư mục để chụp màn hình.
const { mo, BaoCao } = require('./chung.js');
const BAI = '?baiTap=02-vong-lap/01-hinh-vuong-vong-lap&chonXe=0';
const so = (ten, n) => '<value name="' + ten + '"><shadow type="math_number"><field name="NUM">' + n + '</field></shadow></value>';
// Khối "vuông" tự tạo có lệnh đợi, gọi trong vòng lặp cùng khối đi
const CT = '<xml><block type="when_started"><next><block type="controls_repeat_ext">' + so('TIMES', 2) + '<statement name="DO"><block type="sra_di">'
  + '<field name="HUONG">TOI</field>' + so('CM', 10) + '<next><block type="procedures_callnoreturn"><mutation name="nghỉ"></mutation></block></next></block></statement></block></next></block>'
  + '<block type="procedures_defnoreturn" x="0" y="300"><field name="NAME">nghỉ</field><statement name="STACK"><block type="sleep"><field name="units">SECONDS</field>' + so('seconds', 0.6) + '</block></statement></block></xml>';

const bc = new BaoCao();

async function thu(ten, rong, cao, q, ghimMongDoi, lang) {
  const { browser, page } = await mo({ viewport: { width: rong, height: cao }, q });
  page.setDefaultTimeout(8000);
  const dong = (dat, muc, ct) => bc.dong(dat, ten + ' · ' + muc, ct);
  const cho = (ms) => page.waitForTimeout(ms);
  const chup = async (n) => { if (process.env.SIRO_ANH) await page.screenshot({ path: process.env.SIRO_ANH + '/' + ten + '-' + n + '.png' }); };
  try {
    if (lang) {
      await page.evaluate((l) => localStorage.setItem('LANG', l), lang);
      await page.reload();
      await page.waitForFunction(() => window.sanRobotAo && sanRobotAo.bangKhoi && babylon.world && robot.body, null, { timeout: 60000 });
      await cho(1500);
    }
    await page.evaluate(() => { $('.dialogScreen').remove(); $('#navBlocks').click(); sanRobotAo.datCheDo('co-ban'); });
    await cho(500);
    await chup('co-ban');
    const coBan = await page.evaluate(() => sanRobotAo.bangKhoi.cacMoc().length);
    await page.evaluate(() => sanRobotAo.datCheDo('nang-cao'));
    await cho(500);
    const T = lang == 'en' ? { di: 'Motion', cb: 'Sensors' } : { di: 'Di chuyển', cb: 'Cảm biến' };
    const nut = (t) => page.locator('#blocklyDiv .blocklyToolboxCategory', { hasText: new RegExp('^\\s*' + t + '\\s*$') });
    const tt = await page.evaluate(() => ({ ghim: sanRobotAo.bangKhoi.ghim(), moc: sanRobotAo.bangKhoi.cacMoc(),
      nut: [...document.querySelectorAll('#blocklyDiv .blocklyToolboxCategoryContainer')].filter((e) => e.offsetHeight).map((e) => e.textContent) }));
    dong(tt.ghim == ghimMongDoi, ghimMongDoi ? 'đủ rộng thì bảng luôn mở' : 'hẹp thì bảng chỉ mở khi bấm', 'cơ bản ' + coBan + ', nâng cao ' + tt.moc.length + ' nhóm');
    dong(tt.nut.length == 11 || tt.nut.length == 12, 'Điều kiện, Vòng lặp, Chữ gộp nút', tt.nut.join(', '));
    if (lang) { await chup('nang-cao'); return; }

    // bấm nút: tiêu đề nhóm nằm ở đầu bảng
    await nut(T.cb).click(); await cho(300);
    const cach = await page.evaluate((t) => {
      const h = [...document.querySelectorAll('#blocklyDiv .sra-ten-nhom')].find((e) => e.textContent.trim() == t).getBoundingClientRect();
      return h.top - document.querySelector('#blocklyDiv').getBoundingClientRect().top;
    }, T.cb);
    dong(cach >= 0 && cach < 40, 'bấm nút thì cuộn tới nhóm', Math.round(cach) + ' px');
    await chup('cam-bien');

    // kéo khối từ bảng, nối dưới khối bắt đầu
    await nut(T.di).click(); await cho(300);
    const chu = await page.locator('#blocklyDiv .blocklyFlyout .blocklyText', { hasText: 'tới' }).first().boundingBox();
    const dich = await page.evaluate(() => {
      const r = blockly.displayedWorkspace.getTopBlocks().find((b) => b.type == 'when_started').getSvgRoot().getBoundingClientRect();
      return [r.left + 50, r.bottom + 14];
    });
    await page.mouse.move(chu.x + 4, chu.y + 5); await page.mouse.down();
    await page.mouse.move(chu.x + 20, chu.y + 12, { steps: 4 }); await page.mouse.move(dich[0], dich[1], { steps: 10 }); await page.mouse.up();
    await cho(400);
    const noi = await page.evaluate(() => { const b = blockly.workspace.getAllBlocks().find((x) => x.type == 'sra_di'); return b && b.getParent() ? b.getParent().type : null; });
    dong(noi == 'when_started', 'kéo khối từ bảng và nối được', String(noi));

    // biến mới hiện ngay trong bảng
    if (!ghimMongDoi) { await nut('Biến').click(); await cho(300); }
    await page.evaluate(() => blockly.workspace.getVariableMap().createVariable('điểm số')); await page.evaluate(() => blockly.displayedWorkspace.getVariableMap().createVariable('điểm số')).catch(() => {});
    await cho(700);
    dong(await page.evaluate(() => [...document.querySelectorAll('#blocklyDiv .blocklyFlyout .blocklyText')].some((e) => /điểm.số/.test(e.textContent))), 'biến vừa tạo có trong bảng');

    // tìm khối rồi quay về
    if (await page.locator('#blocklyDiv .sra-o-tim input').count()) {
      await page.locator('#blocklyDiv .sra-o-tim').click(); await page.keyboard.type('quay'); await cho(500);
      const n = await page.evaluate(() => blockly.displayedWorkspace.getFlyout().getContents().length);
      await chup('tim');
      await nut(T.cb).click(); await cho(400);
      const m = await page.evaluate(() => blockly.displayedWorkspace.getFlyout().getContents().length);
      dong(n > 0 && n < m, 'tìm khối, rồi bấm nút thì hiện lại cả bảng', n + ' / ' + m);
    }

    // viền vàng khối đang chạy, và chương trình thật không bị thêm gì
    await page.evaluate((x) => { blockly.loadXmlText(x); if ($('#navSim').is(':visible')) $('#navSim').click(); }, CT);
    await cho(300);
    const ma = await page.evaluate(() => { window.maChay = null; const g = skulpt.runPython; skulpt.runPython = function(m) { maChay = m; return g.apply(this, arguments); }; simPanel.runSim(); return blockly.generator.genCode(); });
    const thay = [];
    for (let i = 0; i < 80 && thay.filter((t) => t == 'sleep').length < 2; i++) {
      await cho(80);
      const t = await page.evaluate(() => { const g = document.querySelector('.sra-dang-chay'); return g ? blockly.displayedWorkspace.getBlockById(g.dataset.id).type : ''; });
      if (t && thay[thay.length - 1] != t) thay.push(t);
      if (thay.length == 1 && t) await chup('chay-' + 1);
    }
    dong(thay.join() == 'sra_di,sleep,sra_di,sleep', 'viền vàng theo đúng khối, cả trong khối tự tạo', thay.join(' → '));
    dong(await page.evaluate((m) => maChay == m && !/@sra@/.test(m), ma), 'chương trình chạy đúng mã gốc');
    await page.waitForFunction(() => !skulpt.running, null, { timeout: 15000 });
    await cho(200);
    dong(!(await page.evaluate(() => document.querySelector('.sra-dang-chay'))), 'chạy xong thì hết viền');
  } catch (e) {
    dong(false, 'dừng giữa chừng', e.message.split('\n')[0]);
  } finally { await browser.close(); }
}

(async () => {
  await Promise.all([
    thu('Tự do', 1400, 850, '', true),
    thu('Trong bài', 1400, 800, BAI, true),
    thu('Màn hẹp', 1000, 750, BAI, false),
  ]);
  await thu('Tiếng Anh', 1400, 850, '', true, 'en');
  process.exit(bc.ket());
})();
