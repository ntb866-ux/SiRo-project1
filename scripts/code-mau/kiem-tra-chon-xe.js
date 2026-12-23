// Kiểm tra phần chọn robot lúc vào bài (core/chon-xe.js) và việc robot mẫu sửa được hết trong bảng Lắp ráp xe.
//   1. Mỗi kiểu robot mẫu của mọi bài: tháo từng thiết bị rồi gắn lại đúng chỗ cũ bằng bảng lắp ráp,
//      đổi bánh, sơn rồi trả lại; xe phải về đúng cấu hình ban đầu (không phần nào bị khoá hay bị mất).
//   2. Trên trình duyệt: robot mẫu, sửa robot mẫu, tự lắp, tải lại trang, đổi cổng khối, chỗ xuất phát.
// Chạy: node scripts/code-mau/kiem-tra-chon-xe.js [1|2]   (chỉ chạy phần 1 hoặc 2; cần máy chủ ở cổng 1337; SIRO_ANH=<thư mục> để lưu ảnh)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const URL = process.env.SIRO_URL || 'http://localhost:1337/index.html';
const GOC = path.join(__dirname, '../../public/san-robot-ao/code-mau');
const ANH = process.env.SIRO_ANH;
let loi = 0;
const dong = (dat, ten, them) => { if (!dat) loi++; console.log((dat ? 'ĐẠT ' : 'SAI ') + ten + (dat || them == null ? '' : ': ' + JSON.stringify(them))); };

function tep(d) { return fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => e.isDirectory() ? tep(path.join(d, e.name)) : e.name.endsWith('.json') ? [path.join(d, e.name)] : []); }

async function moBai(browser, ctx, id, them) {
  const page = await ctx.newPage();
  page.on('pageerror', (e) => dong(false, 'lỗi trang ' + id, e.message));
  await page.goto(URL + '?baiTap=' + id + (them || ''));
  await page.waitForFunction(() => window.SRA && SRA.daSanSang && document.querySelector('.sra-code-mau'), null, { timeout: 90000 });
  return page;
}
const chup = async (page, ten) => { if (ANH) { fs.mkdirSync(ANH, { recursive: true }); await page.waitForTimeout(800); await page.screenshot({ path: path.join(ANH, ten + '.png') }); } };

async function phan1(browser) {
  const theoXe = {};
  tep(GOC).forEach((f) => {
    const xe = JSON.parse(fs.readFileSync(f, 'utf8')).xe || {}, id = path.relative(GOC, f).replace('.json', '');
    const khoa = JSON.stringify(Object.assign({}, xe, { son: null }));
    (theoXe[khoa] = theoXe[khoa] || { id, xe, soBai: 0 }).soBai++;
  });
  const ds = Object.values(theoXe), SO_TRANG = 3;
  const kq = await Promise.all(Array.from({ length: SO_TRANG }, (_, i) => thaoGanHet(browser, ds.filter((x, j) => j % SO_TRANG == i))));
  const sai = [].concat(...kq.map((k) => k.sai));
  sai.forEach((s) => dong(false, s[0] + ' ' + s[1], s[2]));
  dong(!sai.length, 'tháo, gắn lại, đổi bánh, sơn: ' + kq.reduce((a, k) => a + k.soThietBi, 0) + ' lượt trên ' + ds.length + ' kiểu robot mẫu của ' + ds.reduce((a, b) => a + b.soBai, 0) + ' bài');
}

async function thaoGanHet(browser, ds) {
  const page = await moBai(browser, await browser.newContext({ viewport: { width: 1366, height: 768 } }), '01-di-chuyen/01-tien-toi-o-dich', '&chonXe=0');
  const kq = await page.evaluate(async (ds) => {
    const L = SRALinhKien, B = SRABangLapRap, J = JSON.stringify;
    simPanel.resetSim = () => Promise.resolve();                  // chỉ kiểm tra cấu hình, không dựng lại xe 3D
    babylon.engine.stopRenderLoop();
    const henGio = window.setTimeout;                              // bảng chờ 0,12 giây trước khi dựng xe: không cần chờ thật
    window.setTimeout = (f, t, ...x) => henGio.call(window, f, (t || 0) / 20, ...x);
    const bam = async (sel) => { let n = $('.sra-lr-bang ' + sel)[0]; if (!n || n.disabled) throw new Error('không bấm được ' + sel); n.click(); await B.choDungXong(); };
    const sai = [];
    let soThietBi = 0;
    for (const { id, xe } of ds) {
      const goc = L.chuanHoaCauHinh(xe), g0 = J(goc);
      robot.options.sraXe = goc;
      await B.mo();
      const thu = async (ten, viec) => {
        soThietBi++;
        try { await viec(); } catch (e) { sai.push([id, ten, e.message]); }
        if (J(B.cauHinh) != g0) { sai.push([id, ten, 'không về như cũ: ' + J(B.cauHinh)]); B.cauHinh = L.chuanHoaCauHinh(goc); }
      };
      const thaoGan = async (loai, khoa, diem, sau) => {
        await B.dat(loai, khoa, 'khay');
        if (J(B.cauHinh) == g0) throw new Error('không tháo được');
        let k = await B.dat(loai, 'khay', diem, 0.05);
        if (!k || !k.c) throw new Error('không gắn lại được: ' + (k && k.loi));
        if (sau) await sau();
      };
      for (const m of goc.sa) await thu(m.loai, () => thaoGan(m.loai, 'sa:' + m.gia, { vung: 'gia:' + m.gia, u: m.u }, async () => {
        if (m.goc) await B.xoay(m.goc, 'sa:' + m.gia);
        await B.cao(m.cao, 'sa:' + m.gia);
      }));
      for (let i = 0; i < goc.duoi.length; i++) await thu(goc.duoi[i].loai, () => thaoGan(goc.duoi[i].loai, 'duoi:' + i, { vung: 'duoi', x: goc.duoi[i].x }));
      for (let i = 0; i < goc.gam.length; i++) await thu(goc.gam[i].loai + ' gầm', () => thaoGan(goc.gam[i].loai, 'gam:' + i, { vung: 'gam', x: goc.gam[i].x, z: goc.gam[i].z }));
      for (let i = 0; i < goc.tren.length; i++) {
        const m = goc.tren[i];
        await thu(m.loai, () => thaoGan(m.loai, 'tren:' + i, { vung: 'nap', x: m.x, z: m.z }, async () => {
          if (m.loai != 'servo') return;
          B.chon('tren:' + B.cauHinh.tren.findIndex((n) => n.loai == 'servo'));
          if (m.tay != 'don') await bam('[data-servo-tay="' + m.tay + '"]');
          for (let k = 0; k < m.gan.length; k++) if (m.gan[k]) await bam('[data-servo-gan="' + k + '"][data-loai-gan="' + m.gan[k] + '"]');
        }));
      }
      if (goc.but) await thu('bút', () => thaoGan('but', 'but', { vung: 'tam', x: 0, z: 0 }));
      B.chon(null);
      if (goc.co) await thu('cơ cấu ' + goc.co.loai + ' ' + goc.co.dau, async () => {
        await B.dat('co', 'co', 'khay');
        if (B.cauHinh.co) throw new Error('không tháo được');
        const kieu = goc.co.loai == 'tay' ? 'tay' + goc.co.doan : goc.co.loai;
        await bam('[data-co-kieu="' + kieu + '"]');
        await bam('[data-co-dau="' + (goc.co.dau || '') + '"]');
        if (goc.co.mau) await bam('[data-co-mau="1"]');
        // siêu âm ở mũi tự nâng lên khi lắp cơ cấu; trả về độ cao cũ
        const t = goc.sa.find((m) => m.gia == 'truoc');
        if (t) await B.cao(t.cao, 'sa:truoc');
        B.chon(null);
      });
      B.chon(null);
      await thu('bánh', async () => {
        await bam('[data-banh="' + (goc.banh == 'nho' ? 'to' : 'nho') + '"]');
        if (J(B.cauHinh) == g0) throw new Error('không đổi được bánh');
        await B.hoanTac();
      });
      await thu('sơn', async () => { await bam('[data-son-phan="khung"][data-son-mau="#d81b60"]'); await B.hoanTac(); });
      B.dong();
    }
    return { sai, soThietBi };
  }, ds);
  await page.close();
  return kq;
}

const xeNao = (page) => page.evaluate(() => ({ tt: SRA.chonXe.trangThai(), tb: SRABangLapRap.dsThietBi(robot.sraBanLap.cauHinh).map((t) => t.ten + (t.cong ? ':' + t.cong : '')),
  khung: $('#sraKhung .sra-code-mau').text(), hop: $('.sra-hop-chon-xe').length }));
const choXe = (page, tt) => page.waitForFunction((t) => SRA.chonXe.trangThai() == t, tt, { timeout: 30000 }).then(() => page.waitForTimeout(700));

async function phan2(browser) {
  const id = '14-sang-tao-robotics/05-kho-hang-thong-minh';
  const ctx = await browser.newContext({ viewport: { width: 1366, height: 768 } });
  let page = await moBai(browser, ctx, id);
  await page.waitForSelector('.sra-hop-chon-xe');
  await chup(page, '1-hop-chon');
  dong(await page.locator('.sra-cx-tiep').count() == 0, 'lần đầu vào bài: chưa có xe lần trước');
  dong(await page.evaluate(() => $('.sra-cx-the img')[0].src.length > 5000), 'có ảnh chụp robot mẫu');
  await page.click('[data-xe=mau]');
  let k = await xeNao(page);
  dong(k.tt == 'mau' && !k.hop, 'chọn robot mẫu', k);

  // Mở Lắp ráp xe từ robot mẫu: lắp thêm hoặc lắp từ đầu, đổi qua lại không mất xe
  await page.click('.sra-mo-lap-rap');
  await page.waitForSelector('.sra-lr-bang');
  await page.waitForTimeout(800);
  await chup(page, '7-lap-them');
  const soTb = () => page.evaluate(() => [SRABangLapRap.dsThietBi(SRABangLapRap.cauHinh).length, $('[data-kieu].chon').attr('data-kieu'), $('.sra-lr-mac-dinh').is(':visible')]);
  const doi = async (kieu) => { await page.click('[data-kieu=' + kieu + ']'); await page.evaluate(() => SRABangLapRap.choDungXong()); return soTb(); };
  const dau = await soTb();
  await page.evaluate(() => SRABangLapRap.dat('sieuAm', 'khay', { vung: 'gia:trai', u: 0 }));
  const them = await soTb(), trong = await doi('tu');
  await page.waitForTimeout(500);
  await chup(page, '8-lap-tu-dau');
  await page.evaluate(() => SRABangLapRap.dat('sieuAm', 'khay', { vung: 'gia:truoc', u: 0 }));
  const veMau = await doi('mau'), veTu = await doi('tu');
  dong(dau[1] == 'mau' && dau[2] && them[0] == dau[0] + 1, 'mở Lắp ráp xe: lắp thêm vào robot mẫu', [dau, them]);
  dong(trong[0] == 0 && trong[1] == 'tu' && !trong[2], 'lắp robot từ đầu: xe trống', trong);
  dong(veMau[0] == them[0] && veTu[0] == 1, 'đổi qua lại: xe của mỗi bên còn nguyên', [veMau, veTu]);
  await doi('mau');
  await page.click('.sra-lr-mac-dinh');
  await page.evaluate(() => SRABangLapRap.choDungXong());
  await page.click('.sra-lr-dong');
  await choXe(page, 'mau');

  // Sửa robot mẫu: thay gyro bằng servo, cánh tay từ cổng C sang D, khối cần dùng phải đổi theo
  await page.click('.sra-mo-lap-rap');
  await page.waitForSelector('.sra-lr-bang');
  await page.evaluate(() => SRABangLapRap.dat('gyro', 'tren:0', 'khay'));
  await page.evaluate(() => SRABangLapRap.dat('servo', 'khay', { vung: 'nap', x: 0, z: 4.5 }));
  await chup(page, '2-sua-robot-mau');
  await page.click('.sra-lr-dong');
  await choXe(page, 'sua');
  dong(await page.evaluate(() => babylon.cameraMode == 'orthoTop' && babylon.cameraArc.orthoRight - babylon.cameraArc.orthoLeft > 200), 'đóng bảng: nhìn lại toàn sân');
  k = await xeNao(page);
  const congKhoi = await page.evaluate(() => $('.sra-khoi-hang button').get().map((b) => b.title).filter((t) => /cổng/.test(t)));
  dong(k.tb.some((t) => /Cánh tay.*:D/.test(t)) && /chưa có: Gyro/.test(k.khung), 'sửa robot mẫu: tay sang cổng D, báo thiếu gyro', k);
  dong(congKhoi.some((t) => /cổng D/.test(t)) && !congKhoi.some((t) => /cổng C/.test(t)), 'khối cần dùng đổi cổng theo xe', congKhoi);
  await page.locator('.sra-code-mau').scrollIntoViewIfNeeded();
  await chup(page, '3-muc-xe-cua-ban');
  const daSua = k.tb;
  await page.close();

  page = await moBai(browser, ctx, id);
  await page.waitForSelector('.sra-hop-chon-xe');
  await chup(page, '4-xe-lan-truoc');
  dong(await page.evaluate(() => $('.sra-hop-chon-xe .chinh').attr('data-xe')) == 'luu', 'vào lại bài: đề nghị xe lần trước');
  await page.click('[data-xe=luu]');
  await choXe(page, 'sua');
  k = await xeNao(page);
  dong(JSON.stringify(k.tb) == JSON.stringify(daSua), 'xe lần trước còn nguyên', k);
  await page.click('.sra-nap-lai-mau');
  await choXe(page, 'mau');
  dong(await page.evaluate(() => !$('.sra-nap-lai-mau').is(':visible')), 'về robot mẫu');

  // Tự lắp: bảng mở sẵn, xe trống, chạy được
  await page.click('.sra-doi-xe');
  await page.click('[data-xe=tu]');
  await page.waitForSelector('.sra-lr-bang');
  await choXe(page, 'tu');
  k = await xeNao(page);
  dong(!k.tb.length, 'tự lắp: bắt đầu từ xe trống', k.tb);
  await page.evaluate(() => SRABangLapRap.dat('sieuAm', 'khay', { vung: 'gia:truoc', u: 0 }));
  await chup(page, '5-tu-lap');
  // đổi sang bánh mecanum: tâm quay dời, xe vẫn đứng đúng chỗ xuất phát
  await page.click('.sra-lr-ve-xe');
  await page.click('[data-banh=mecanum]');
  await page.evaluate(() => SRABangLapRap.choDungXong());
  await page.waitForTimeout(1500);
  const vt = await page.evaluate(() => [SRA.world.viTriRobot(), SRA.baiHienTai().viTriBatDau]);
  dong(Math.hypot(vt[0].x - vt[1].x, vt[0].y - vt[1].y) < 0.6, 'xe mecanum đứng đúng ô xuất phát', vt);
  await page.click('.sra-nut-chay');
  await page.waitForFunction(() => SRA.world.trangThai != 'san-sang', null, { timeout: 30000 });
  dong(await page.evaluate(() => !SRABangLapRap.dangMo && ['dang-chay', 'xong'].includes(SRA.world.trangThai)), 'bấm Chạy lúc đang lắp: đóng bảng rồi chạy, lượt được chấm');
  await page.close();

  // Bài khác không dính xe đã sửa; Esc giữ robot mẫu; màn hẹp
  const p2 = await moBai(browser, ctx, '03-cam-bien-cham-khoang-cach/02-dung-cach-tuong-20cm');
  await p2.waitForSelector('.sra-hop-chon-xe');
  dong(await p2.locator('.sra-cx-tiep').count() == 0, 'xe lưu riêng từng bài');
  await p2.setViewportSize({ width: 390, height: 780 });
  await chup(p2, '6-man-hep');
  dong(await p2.evaluate(() => { let h = $('.sra-hop-chon-xe')[0]; return h.scrollWidth <= h.clientWidth && h.getBoundingClientRect().right <= innerWidth; }), 'màn hẹp không tràn ngang');
  await p2.keyboard.press('Escape');
  k = await xeNao(p2);
  dong(k.tt == 'mau' && !k.hop, 'Esc: giữ robot mẫu', k);
  await p2.close();
  for (const them of ['&xe=mau', '&chonXe=0']) {
    const p = await moBai(browser, ctx, '01-di-chuyen/01-tien-toi-o-dich', them);
    dong(await p.locator('.sra-hop-chon-xe').count() == 0, 'không hỏi khi có ' + them);
    await p.close();
  }
  dong(await ctx.newPage().then(async (p) => { await p.goto(URL + '?baiTap=01-di-chuyen/01-tien-toi-o-dich&chonXe=0'); await p.waitForFunction(() => window.SRA && SRA.tienDo); return p.evaluate(() => { SRA.tienDo.xoaTatCa(); return localStorage.getItem('sanRobotAo.xeBai.v1') == null && localStorage.getItem('sanRobotAo.xeLapRap') == null; }); }), 'xóa bài làm thì xóa cả xe; bản lắp ngoài bài không bị ghi đè');
}

(async () => {
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const phan = process.argv[2];
  if (phan != '2') await phan1(browser);
  if (phan != '1') await phan2(browser);
  await browser.close();
  console.log(loi ? loi + ' mục sai.' : 'Tất cả đạt.');
  process.exit(loi ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
