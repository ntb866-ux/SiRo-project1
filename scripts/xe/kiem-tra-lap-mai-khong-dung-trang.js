// Vòng lặp không có lệnh chờ (ví dụ "lặp mãi" chỉ chứa "dừng lại") không được làm đứng trang, nút Dừng vẫn phải ăn.
// Chạy: node scripts/xe/kiem-tra-lap-mai-khong-dung-trang.js   (cần máy chủ ở cổng 1337, khoảng 30 giây)
const { mo, BaoCao } = require('./chung.js');
const so = (ten, n) => '<value name="' + ten + '"><shadow type="math_number"><field name="NUM">' + n + '</field></shadow></value>';
// Đợi 2,5 giây trước: sau 2 giây thì giới hạn 5 giây của Skulpt không còn chặn được vòng lặp
const CT = (vong) => '<xml><block type="when_started"><next><block type="sleep"><field name="units">SECONDS</field>' + so('seconds', 2.5) + '<next>' + vong + '</next></block></next></block></xml>';
const VONG = {
  'lặp mãi có "dừng lại"': '<block type="sra_lap_mai"><statement name="DO"><block type="sra_dung"></block></statement></block>',
  'lặp mãi rỗng': '<block type="sra_lap_mai"></block>',
  'lặp lồng nhau 3000 × 3000 lần': '<block type="controls_repeat_ext">' + so('TIMES', 3000) + '<statement name="DO"><block type="controls_repeat_ext">' + so('TIMES', 3000) + '</block></statement></block>',
  'lặp khi đúng, chỉ tính biến': '<block type="controls_whileUntil"><field name="MODE">WHILE</field><value name="BOOL"><block type="logic_boolean"><field name="BOOL">TRUE</field></block></value>'
    + '<statement name="DO"><block type="math_change"><field name="VAR">a</field>' + so('DELTA', 1) + '</block></statement></block>',
};
// Lệnh nhường nhịp chèn vào vòng lặp không được làm sai kết quả: yield, key của sorted, for … else, break, list(…)
const PY = `
def g(n):
    for i in range(n):
        yield i * i
def cham(x):
    for i in range(30000):
        pass
    return -x
d = 0
for i in range(3):
    for j in g(4):
        d += j
    else:
        d += 100
while d > 0:
    d -= 7
    if d < 50:
        break
print(list(g(5)), sorted([1, 3, 2], key=cham), d, max([3, 9, 4], key=lambda v: -v))
`, PY_RA = '[0, 1, 4, 9, 16] [3, 2, 1] 48 3';
const bc = new BaoCao();
const han = (p, ms) => Promise.race([p, new Promise((r, x) => setTimeout(() => x(new Error('trang đứng hình')), ms))]);

(async () => {
  await Promise.all(Object.entries(VONG).map(async ([ten, vong]) => {
    const { browser, page } = await mo();
    try {
      page.on('console', (m) => { if (process.env.XEM) console.log('   ', ten, m.text().slice(0, 300)); });
      await page.evaluate((x) => { sanRobotAo.datCheDo('nang-cao'); blockly.loadXmlText(x); simPanel.runSim(); }, CT(vong));
      await page.waitForTimeout(3500);
      const khung = await han(page.evaluate(() => new Promise((r) => {
        let n = 0, t0 = performance.now(), lau = 0, truoc = t0;
        (function dem() { const t = performance.now(); lau = Math.max(lau, t - truoc); truoc = t; n++; t - t0 < 2000 ? requestAnimationFrame(dem) : r([Math.round(n / 2), Math.round(lau), skulpt.running]); })();
      })), 9000);
      bc.dong(khung[2] && khung[1] < 500, ten + ' · trang vẫn chạy', khung[0] + ' khung/giây, khung lâu nhất ' + khung[1] + ' ms' + (khung[2] ? '' : ', chương trình tự tắt: ' + await page.evaluate(() => $('#console').text().slice(-300))));
      await han(page.evaluate(() => simPanel.stopSim()), 5000);
      const het = await han(page.waitForFunction(() => !skulpt.running, null, { timeout: 4000 }).then(() => true, () => false), 6000);
      bc.dong(het, ten + ' · bấm Dừng thì dừng');
    } catch (e) { bc.dong(false, ten, e.message.split('\n')[0]); }
    await Promise.race([browser.close(), new Promise((r) => setTimeout(r, 3000))]);
  }));
  const { browser, page } = await mo();
  const ra = await page.evaluate(async (ma) => {
    let chu = '', loi = simPanel.consoleWriteErrors, viet = simPanel.consoleWrite;
    simPanel.consoleWriteErrors = (x) => { chu += 'LỖI ' + x; }; simPanel.consoleWrite = (x) => { chu += x; };
    skulpt.runPython(ma);
    for (let i = 0; i < 500 && skulpt.running; i++) await new Promise((r) => setTimeout(r, 20));
    simPanel.consoleWriteErrors = loi; simPanel.consoleWrite = viet;
    return chu.trim();
  }, PY);
  bc.dong(ra == PY_RA, 'chương trình Python có vòng lặp vẫn ra đúng kết quả', ra);
  await browser.close();
  process.exit(bc.ket());
})();
