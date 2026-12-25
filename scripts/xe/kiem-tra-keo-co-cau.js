// Kiểm tra kéo thả cơ cấu nâng và đầu công tác trong bảng "Lắp ráp xe": thẻ trong khay, thả lên sơ đồ, thả lên xe 3D,
// thay, tháo, hoàn tác, bàn phím, và xe 3D dựng lại đúng cổng.
// Chạy: cd public && python3 -m http.server 1337, rồi: node scripts/xe/kiem-tra-keo-co-cau.js [thư mục ảnh]
// SIRO_PHAN=1 (khay, sơ đồ), 2 (xe 3D, thay, tháo) hoặc 3 (bàn phím, hết ổ): chỉ chạy một phần, để chạy song song.
const path = require('path');
const { mo, napXe, BaoCao } = require('./chung');

(async () => {
  const bc = new BaoCao(), anh = process.argv[2], PHAN = process.env.SIRO_PHAN;
  const coPhan = (n) => !PHAN || PHAN == n;
  const { browser, page } = await mo({ viewport: { width: 1360, height: 820 }, dsf: anh ? 2 : 1 });
  let loiTrang = 0;
  page.on('pageerror', () => loiTrang++);
  const chup = async (ten) => { if (anh) await page.screenshot({ path: path.join(anh, ten + '.png') }); };
  const xong = () => page.evaluate(() => SRABangLapRap.choDungXong());
  const lap = async (sraXe) => {
    await page.evaluate(() => SRABangLapRap.dong());
    await napXe(page, { sraXe });
    await page.evaluate(() => SRABangLapRap.mo());
    await page.waitForSelector('.sra-lr-bang');
    await page.waitForTimeout(500);
  };
  const xem = () => page.evaluate(() => ({
    co: SRABangLapRap.cauHinh.co, sa: SRABangLapRap.cauHinh.sa.length, gam: SRABangLapRap.cauHinh.gam.length, tb: $('.sra-lr-thong-bao').text(), chon: SRABangLapRap.dangChon(),
    cong: robot.components.filter((c) => /^out[C-Z]/.test(c.port)).map((c) => c.port + ':' + c.type).join(' '),
    veCo: $('.sra-lr-mo-dun[data-cho="co"]').attr('data-loai') || '', veDau: $('.sra-lr-mo-dun[data-cho="co:dau"]').attr('data-loai') || '',
    hop: babylon.scene.getMeshByName('sraChoNhan') ? babylon.scene.getMeshByName('sraChoNhan').material.alpha : 0
  }));
  // kéo từ phần tử (hoặc điểm) tới điểm trên màn hình; giua: gọi lúc đang giữ chuột ở đích
  const keo = async (tu, den, giua) => {
    const e = page.locator(tu).first();
    await e.scrollIntoViewIfNeeded();
    await page.waitForTimeout(150);
    const h = await e.boundingBox();
    await page.mouse.move(h.x + h.width / 2, h.y + h.height / 2); await page.mouse.down();
    await page.mouse.move(h.x + h.width / 2 + 9, h.y + h.height / 2 + 9, { steps: 2 });
    const b = await den();
    await page.mouse.move(b[0], b[1], { steps: 6 });
    let g = null;
    if (giua) { g = await xem(); await giua(); }
    await page.mouse.up();
    await xong();
    return Object.assign(await xem(), { giua: g });
  };
  const the = (loai) => '.sra-lr-the[data-loai="' + loai + '"]';
  const soDo = (vung) => async () => { await page.evaluate(() => { $('.sra-lr-cot-so-do')[0].scrollTop = 0; }); return page.evaluate((v) => SRABangLapRap.toaDoManHinh({ vung: v }), vung); };
  const tren3D = () => page.evaluate(() => { let k = SRABangLapRap.khungXe3D(); return [(k.x0 + k.x1) / 2, (k.y0 + k.y1) / 2]; });
  const xa3D = () => page.evaluate(() => { let c = $('#renderCanvas')[0].getBoundingClientRect(); return [c.right - 25, c.top + 90]; });
  const GON = { sa: [{ gia: 'truoc', u: 0 }], duoi: [{ loai: 'doLine', x: -1.5 }, { loai: 'doLine', x: 1.5 }], tren: [{ loai: 'gyro' }] };

  let t;
  if (coPhan(1)) {
  console.log('1. Khay');
  await lap(GON);
  let k = await page.evaluate(() => ({ nhom: $('.sra-lr-nhom-khay button').map((i, e) => e.textContent).get().join('|'), ds: $('.sra-lr-the').map((i, e) => e.getAttribute('data-loai')).get() }));
  bc.dong(k.nhom == 'Cảm biến|Nâng hạ|Đầu công tác' && ['coTay1', 'coTay2', 'coTruot', 'dauKep', 'dauLong', 'dauConLan', 'dauQuat', 'dauSung', 'dauCongTac'].every((l) => k.ds.includes(l)), 'Khay có ba nhóm, đủ thẻ cơ cấu nâng và đầu công tác', k.nhom);
  await page.click('.sra-lr-nhom-khay [data-nhom="coTay1"]');
  await page.waitForTimeout(900);
  let nh = await page.evaluate(() => { let c = $('.sra-lr-cuon-khay')[0].getBoundingClientRect(), t = $('.sra-lr-the[data-loai=coTay1]')[0].getBoundingClientRect(); return { lech: Math.round(t.top - c.top), chon: $('.sra-lr-nhom-khay .chon').text() }; });
  bc.dong(nh.lech >= 0 && nh.lech < 40 && nh.chon == 'Nâng hạ', 'Bấm nút nhóm "Nâng hạ": khay nhảy tới thẻ Cánh tay 1 đoạn', JSON.stringify(nh));

  console.log('2. Thả lên sơ đồ');
  t = await keo(the('coTay1'), soDo('mui'), () => chup('keo-tay-len-so-do'));
  bc.dong(t.giua.veCo == 'coTay1' && t.giua.hop > 0, 'Đang kéo: sơ đồ vẽ thử cánh tay, xe 3D sáng chỗ nhận', t.giua.tb);
  bc.dong(t.co && t.co.loai == 'tay' && t.co.doan == 1 && t.co.dau == null && t.cong == 'outC:ArmActuator' && t.chon == 'co' && t.hop == 0, 'Thả cánh tay 1 đoạn: xe có động cơ C, chưa có đầu', t.tb);
  t = await keo(the('dauKep'), soDo('dauCo'));
  bc.dong(t.co.dau == 'kep' && t.veDau == 'dauKep' && t.cong == 'outC:ArmActuator outD:SwivelActuator' && t.chon == 'co:dau', 'Thả kẹp gắp vào đầu cánh tay: thêm động cơ D', t.tb);
  await chup('tay-va-kep');
  t = await keo(the('dauKep'), soDo('dauCo')).catch(() => null);
  bc.dong(await page.locator(the('dauKep')).isDisabled(), 'Kẹp gắp đã gắn thì thẻ bị khoá');
  t = await keo(the('dauQuat'), soDo('mui'));
  bc.dong(t.co.dau == 'kep' && /cánh tay/.test(t.tb), 'Thả đầu công tác nhầm vào ô cơ cấu: không nhận, có lời giải thích', t.tb);

  }
  if (coPhan(2)) {
  console.log('3. Thả lên xe 3D');
  await lap(GON);
  t = await keo(the('coTruot'), tren3D, () => chup('keo-truot-len-xe-3d'));
  bc.dong(t.giua.hop > 0.5 && t.co && t.co.loai == 'truot', 'Thả thanh trượt lên xe 3D: chỗ nhận sáng rõ rồi lắp vào', t.giua.hop + ' | ' + t.tb);
  t = await keo(the('dauConLan'), tren3D, () => chup('keo-con-lan-len-xe-3d'));
  bc.dong(t.giua.hop > 0.5 && t.co.dau == 'conLan' && /outC:\S+ outD:\S+/.test(t.cong), 'Thả con lăn lên xe 3D: lắp vào đầu thanh trượt', t.cong);
  let hopDung = await page.evaluate(() => babylon.scene.meshes.filter((m) => m.name == 'sraChoNhan').length);
  bc.dong(hopDung == 0, 'Thả xong thì hộp đánh dấu trên xe 3D biến mất');
  t = await keo(the('dauQuat'), xa3D);
  bc.dong(t.co.dau == 'conLan', 'Thả ra sân, xa xe: không lắp gì');

  console.log('4. Thay, tháo, hoàn tác');
  t = await keo(the('coTay2'), soDo('mui'));
  bc.dong(t.co.loai == 'tay' && t.co.doan == 2 && t.co.dau == null && /cất vào khay/.test(t.tb), 'Thay thanh trượt bằng cánh tay 2 đoạn: con lăn không hợp nên về khay, có báo', t.tb);
  t = await keo(the('dauConLan'), soDo('dauCo'));
  bc.dong(t.co.dau == null && /sát sân/.test(t.tb), 'Con lăn không lắp được ở đầu cánh tay, có lí do', t.tb);
  t = await keo(the('dauLong'), tren3D);
  bc.dong(t.co.dau == 'long', 'Lồng lắp được ở đầu cánh tay');
  t = await keo('.sra-lr-mo-dun[data-cho="co:dau"]', xa3D);
  bc.dong(t.co && t.co.loai == 'tay' && t.co.dau == null, 'Kéo lồng ra ngoài: chỉ tháo lồng, cánh tay còn', t.tb);
  t = await keo('.sra-lr-mo-dun[data-cho="co"]', xa3D);
  bc.dong(!t.co && t.cong == '', 'Kéo cánh tay ra ngoài: tháo cơ cấu', t.tb);
  await page.evaluate(() => SRABangLapRap.hoanTac()); t = await xem();
  bc.dong(t.co && t.co.doan == 2, 'Hoàn tác: cánh tay trở lại');
  await page.evaluate(() => SRABangLapRap.lamLai());
  t = await keo(the('dauLong'), soDo('dauCo'));
  bc.dong(!t.co && /cánh tay/.test(t.tb), 'Lồng khi chưa có cánh tay: không nhận, có lời giải thích', t.tb);
  t = await keo(the('dauQuat'), soDo('dauCo'));
  bc.dong(t.co && t.co.loai == 'coDinh' && t.co.dau == 'quat' && t.veCo == 'coCoDinh', 'Quạt khi chưa có cơ cấu: bắt thẳng vào giá cố định ở mũi', t.tb);
  t = await keo(the('namCham'), soDo('dauCo'));
  bc.dong(t.co.dau == 'namCham' && t.gam == 0, 'Thẻ nam châm điện cũng làm đầu công tác được', t.tb);

  }
  if (coPhan(3)) {
  console.log('5. Bàn phím và bấm chọn');
  await lap(GON);
  await page.focus(the('coTay1')); await page.keyboard.press('Enter'); await xong();
  await page.focus(the('dauCongTac')); await page.keyboard.press('Enter'); await xong();
  t = await xem();
  let cam = await page.evaluate(() => robot.components.filter((c) => c.type == 'TouchSensor').length);
  bc.dong(t.co && t.co.dau == 'congTac' && cam == 1, 'Enter trên thẻ: lắp cánh tay rồi công tắc chạm', t.tb);
  bc.dong(await page.locator('.sra-lr-thuoc-tinh .sra-lr-thanh-co').count() == 1, 'Chọn đầu công tác: bảng thông số có thanh thử góc cánh tay');
  await page.focus('.sra-lr-mo-dun[data-cho="co:dau"]'); await page.keyboard.press('ArrowUp'); await page.keyboard.press('Delete'); await xong();
  t = await xem();
  bc.dong(t.co && !t.co.dau, 'Phím Delete tháo đầu công tác, giữ cánh tay', t.tb);
  await page.click(the('dauKep'));
  let p = await soDo('dauCo')(); await page.mouse.click(p[0], p[1]); await xong();
  t = await xem();
  bc.dong(t.co.dau == 'kep', 'Bấm thẻ rồi bấm vào ô: lắp được, không cần kéo', t.tb);

  console.log('6. Hết ổ, tấm cản');
  await lap({ sa: [{ gia: 'truoc', u: 0 }, { gia: 'trai', u: 1.5 }, { gia: 'phai', u: 1.5 }], duoi: [{ loai: 'doLine', x: -1.5 }, { loai: 'doLine', x: 1.5 }], tren: [{ loai: 'gyro' }], but: true });
  t = await keo(the('coTay2'), soDo('mui'));
  bc.dong(!t.co && t.sa == 3 && /cần 2 ổ/.test(t.tb), 'Còn 1 ổ: cánh tay 2 đoạn không lắp được, có nói thiếu ổ, không tự bỏ siêu âm', t.tb);
  await page.click('[data-co-kieu="tay2"]'); await xong(); t = await xem();
  bc.dong(!t.co && t.sa == 3 && /ổ cắm/.test(t.tb), 'Nút chữ cũng báo hết ổ thay vì tự bỏ siêu âm', t.tb);
  await lap({ sa: [], duoi: [{ loai: 'cham', x: 0 }], tren: [] });
  t = await keo(the('coTay1'), tren3D);
  bc.dong(!t.co && /tấm cản/i.test(t.tb), 'Có tấm cản ở mũi: không lắp, có lời giải thích', t.tb);

  }
  bc.dong(loiTrang == 0, 'Không có lỗi trang', String(loiTrang));
  await browser.close();
  process.exit(bc.ket());
})().catch((e) => { console.error(e); process.exit(1); });
