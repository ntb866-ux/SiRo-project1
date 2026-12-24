// Kiểm tra web nối máy chủ, bằng trình duyệt thật: giáo viên tạo lớp, học sinh vào lớp, chạy một bài, mất mạng,
// đổi sang máy khác làm tiếp, giáo viên mở bài làm. Tự mở web và máy chủ bản Node.
// Cần Playwright và Node 22.13 trở lên. Chạy: node scripts/may-chu/kiem-tra-trinh-duyet.js [thư mục lưu ảnh]
const assert = require('assert');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), http = require('http'), os = require('os'), path = require('path');
const { chromium } = require('playwright');

const GOC = path.join(__dirname, '../..'), ANH = process.argv[2];
const WEB = 'http://localhost:18337', API = 'http://localhost:18787';
const BAI = '01-di-chuyen/01-tien-toi-o-dich';
const LOAI = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.wasm': 'application/wasm', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml' };

const web = http.createServer(function(q, r) {
  let tep = path.join(GOC, 'public', path.normalize(decodeURIComponent(q.url.split('?')[0])));
  fs.readFile(tep, function(e, d) {
    if (e) { r.writeHead(404).end(); return; }
    r.writeHead(200, { 'content-type': LOAI[path.extname(tep)] || 'application/octet-stream' }).end(d);
  });
});

(async function() {
  execFileSync('node', ['scripts/thu-thach/tao-danh-sach.js', '--ghi'], { cwd: GOC });
  await new Promise((x) => web.listen(18337, x));
  let duLieu = fs.mkdtempSync(path.join(os.tmpdir(), 'sra-'));
  let api = spawn('node', ['src/may-chu-node.js'], { cwd: path.join(GOC, 'server'), stdio: ['ignore', 'ignore', 'inherit'],
    env: { ...process.env, MAT_KHAU_GIAO_VIEN: 'mat-khau-de-thu', KHOA_BI_MAT: '0'.repeat(40), NGUON_CHO_PHEP: WEB, CONG: '18787', DU_LIEU: duLieu } });
  let tb = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  let hongTrang = [];

  // Mỗi "máy" là một hồ sơ trình duyệt riêng
  async function may(rong) {
    let c = await tb.newContext({ viewport: { width: rong || 1280, height: 800 }, deviceScaleFactor: ANH ? 2 : 1 });
    await c.addInitScript((a) => localStorage.setItem('sanRobotAo.mayChu', a), API);
    let p = await c.newPage();
    p.setDefaultTimeout(60000);
    p.on('pageerror', (e) => hongTrang.push(p.url() + ': ' + e.message));
    p.on('dialog', (d) => d.accept());
    return p;
  }
  const mo = (p, duong) => p.goto(WEB + '/' + duong);
  const chup = (p, ten) => ANH && p.screenshot({ path: path.join(ANH, ten + '.png') });
  const moBai = async (p, them) => {
    await mo(p, 'index.html?baiTap=' + BAI + (them || '&chonXe=0'));
    await p.waitForFunction(() => window.SRA && SRA.daSanSang);
  };
  async function vaoLop(p, ten, taoMoi) {
    await p.fill('#bietDanh', ten);
    await p.fill('#pin', '2468');
    await p.click('#nutVao');
    if (taoMoi) await p.click('#hoiNut button[value=tao]');
  }

  try {
    // Giáo viên tạo lớp
    let gv = await may();
    await mo(gv, 'san-robot-ao/lop-hoc.html');
    await gv.fill('#gvMatKhau', 'mat-khau-de-thu');
    await gv.click('#mayChu form button');
    await gv.fill('#gvTenLop', '6A1');
    await gv.click('[data-viec=tao] button');
    let ma = await gv.textContent('.ds-lop code');
    await chup(gv, 'giao-vien-tao-lop');

    // Học sinh vào lớp, chạy đạt một bài
    let a = await may();
    await mo(a, 'san-robot-ao/index.html');
    assert.equal(await a.textContent('#vaoLop'), 'Vào lớp');
    await mo(a, 'san-robot-ao/vao-lop.html?lop=' + ma);
    await chup(a, 'hoc-sinh-vao-lop');
    await vaoLop(a, 'Sóc Nâu', true);
    await a.waitForURL('**/index.html');
    await moBai(a);
    await a.evaluate(() => blockly.loadXmlText(SRA.codeMau.xml()));
    await a.waitForTimeout(800);
    await a.evaluate(() => SRA.chay());
    await a.waitForFunction(() => SRA.ketQuaCuoi, null, { timeout: 120000 });
    let sao = await a.evaluate((id) => SRA.tienDo.bai(id).sao, BAI);
    assert.ok(sao > 0, 'code mẫu phải đạt');
    await a.waitForFunction(() => SRADongBo.soCho() == 0);

    // Máy chủ mất: bài nằm trong hàng chờ, có mạng lại thì gửi
    await a.route(API + '/**', (r) => r.abort());
    await a.evaluate((id) => SRA.tienDo.ghiGoiY(id, 2), BAI);
    await a.waitForFunction(() => SRADongBo.loi() && SRADongBo.loi().ma == 'mat-mang');
    assert.equal(await a.evaluate(() => SRADongBo.soCho()), 1);
    await a.unroute(API + '/**');
    await mo(a, 'san-robot-ao/index.html');
    await a.waitForFunction(() => /đã lưu/.test(document.getElementById('vaoLop').textContent));
    await chup(a, 'trang-chon-bai-da-luu');

    // Máy khác đang có bài của người chưa vào lớp: chọn xóa thì chỉ còn bài của em
    let b = await may();
    await mo(b, 'san-robot-ao/vao-lop.html?lop=' + ma);
    await b.evaluate(() => { SRA.tienDo.ghiGoiY('01-di-chuyen/03-do-xe', 1); });
    await vaoLop(b, 'sóc nâu');
    await b.click('#hoiNut button[value=xoa]');
    await b.waitForURL('**/index.html');
    let coO = await b.evaluate((id) => ({ td: SRA.tienDo.tatCa(), ma: SRA.tienDo.docMa(id) }), BAI);
    assert.deepEqual(Object.keys(coO.td), [BAI]);
    assert.equal(coO.td[BAI].sao, sao);
    assert.equal(coO.td[BAI].goiYDaXem, 2);
    assert.match(coO.ma, /sra_di/);

    // Rời máy: sạch bài, trên lớp còn nguyên
    await mo(b, 'san-robot-ao/vao-lop.html');
    await chup(b, 'hoc-sinh-da-vao');
    await b.click('#roi');
    await b.waitForFunction(() => !SRADongBo.em());
    assert.deepEqual(await b.evaluate(() => [Object.keys(SRA.tienDo.tatCa()).length, SRA.tienDo.baiCoMa().length]), [0, 0]);

    // Giáo viên lấy kết quả, mở bài làm; bài làm của chính giáo viên trên máy không đổi
    await gv.click('[data-viec=lay]');
    await gv.waitForSelector('#bang [data-em]');
    assert.equal(await gv.textContent('#bang [data-em]'), 'Sóc Nâu');
    await chup(gv, 'giao-vien-bang-lop');
    await gv.click('#bang [data-em]');
    let link = await gv.getAttribute('#chiTiet a.lien-ket', 'href');
    await chup(gv, 'giao-vien-mot-em');
    let truoc = await gv.evaluate(() => JSON.stringify(Object.entries(localStorage).sort()));
    await mo(gv, link.replace('../', ''));
    await gv.waitForSelector('.sra-xem-bai-lam');
    assert.match(await gv.textContent('.sra-xem-bai-lam'), /Sóc Nâu · 6A1/);
    assert.match(await gv.evaluate(() => blockly.getXmlText()), /sra_di/);
    await gv.waitForTimeout(1000);
    await chup(gv, 'giao-vien-mo-bai-lam');
    await gv.evaluate(() => { blockly.workspace.newBlock('sra_dung'); });
    await gv.waitForTimeout(1500);
    await mo(gv, 'san-robot-ao/lop-hoc.html');
    let sau = await gv.evaluate(() => JSON.stringify(Object.entries(localStorage).sort()));
    let khac = (x) => JSON.parse(x).filter((k) => /^sanRobotAo\.(ma|tienDo|xeBai)|^blocklyXML/.test(k[0]));
    assert.deepEqual(khac(sau), khac(truoc));

    // Xóa em thì bảng trống
    await gv.click('#bang [data-em]');
    await gv.click('#ctXoa');
    await gv.waitForSelector('#vungBang', { state: 'hidden' });

    assert.deepEqual(hongTrang, []);

    // Chưa khai báo máy chủ: web như cũ
    let c = await tb.newContext(), cu = await c.newPage(), goiRa = [];
    cu.on('request', (q) => { if (!q.url().startsWith(WEB)) goiRa.push(q.url()); });
    if (/let DIA_CHI = '';/.test(fs.readFileSync(path.join(GOC, 'public/san-robot-ao/core/may-chu.js'), 'utf8'))) {
      await mo(cu, 'san-robot-ao/index.html');
      await cu.waitForSelector('#danhSach a.the');
      assert.ok(await cu.isHidden('#vaoLop') && await cu.isVisible('#nopBai') && await cu.isVisible('#nutXoa'));
      await moBai(cu);
      assert.deepEqual(goiRa, []);
    }
    console.log('Đạt: vào lớp, lưu, mất mạng, đổi máy, rời máy, giáo viên xem bài làm.');
  } finally {
    await tb.close();
    api.kill();
    web.close();
    web.closeAllConnections();
    fs.rmSync(duLieu, { recursive: true, force: true });
  }
})().catch(function(e) { console.error(e); process.exit(1); });
