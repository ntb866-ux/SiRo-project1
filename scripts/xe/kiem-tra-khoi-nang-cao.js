// Kiểm tra bảng khối Nâng cao, khối nam châm, khối tự tạo và bảng theo dõi biến.
// Chạy: node scripts/xe/kiem-tra-khoi-nang-cao.js   (cần máy chủ ở cổng 1337, khoảng 40 giây)
const { mo, BaoCao } = require('./chung.js');

const so = (ten, n) => '<value name="' + ten + '"><shadow type="math_number"><field name="NUM">' + n + '</field></shadow></value>';
const CT = (trong) => '<xml><block type="when_started" x="260" y="40"><next>' + trong + '</next></block></xml>';

(async () => {
  const bc = new BaoCao();
  const { browser, page } = await mo({ viewport: { width: 1300, height: 900 } });
  await page.evaluate(() => {
    sanRobotAo.datCheDo('nang-cao'); $('#navBlocks').click();
    window.doi = (ms) => new Promise((r) => setTimeout(r, ms));
    // Chạy mã Python, trả về [lỗi, chữ in ra]; quá `ms` thì dừng
    window.chayMa = async function(code, ms) {
      let loi = '', ra = '', g = simPanel.consoleWriteErrors, w = simPanel.consoleWrite;
      simPanel.consoleWriteErrors = (x) => { loi += x; }; simPanel.consoleWrite = (x) => { ra += x; };
      skulpt.runPython(code);
      let t0 = Date.now();
      while (skulpt.running && Date.now() - t0 < ms) await doi(10);
      if (skulpt.running) { skulpt.hardInterrupt = true; while (skulpt.running) await doi(10); }
      simPanel.consoleWriteErrors = g; simPanel.consoleWrite = w;
      return [loi, ra.trim()];
    };
  });

  // 1. Mọi khối trong bảng: không trùng, sinh được mã, chạy không lỗi trên xe mặc định
  const kq = await page.evaluate(async () => {
    const T = (x) => Blockly.utils.xml.textToDom('<xml>' + x + '</xml>').firstElementChild, ws = blockly.workspace;
    // chờ sự kiện bên ngoài, vòng lặp vô tận, hoặc chỉ đúng khi nằm trong vòng lặp / khi xe có bút
    const BO_QUA = /^(wait_|text_prompt|exit|sra_lap_mai|controls_whileUntil|controls_flow|sra_(ha|nhac|mau|net)_but|penSetColor)/;
    let dem = {}, loi = [], n = 0;
    for (const x of blockly.toolboxXml.querySelectorAll('category:not([hidden]) > block')) {
      const loai = x.getAttribute('type'), src = new XMLSerializer().serializeToString(x);
      dem[loai] = (dem[loai] || 0) + 1; n++;
      ws.clear();
      let dau = Blockly.Xml.domToBlock(T('<block type="when_started"/>'), ws);
      if (/"VAR">ds</.test(src) && loai != 'variables_set') {
        let d = Blockly.Xml.domToBlock(T(new XMLSerializer().serializeToString(blockly.toolboxXml.querySelector('[id="Lists"] > block[type="variables_set"]'))), ws);
        dau.nextConnection.connect(d.previousConnection); dau = d;
      }
      let k = Blockly.Xml.domToBlock(T(src), ws);
      if (k.outputConnection) { let i = Blockly.Xml.domToBlock(T('<block type="text_print"/>'), ws); i.getInput('TEXT').connection.connect(k.outputConnection); k = i; }
      dau.nextConnection.connect(k.previousConnection);
      for (const gen of [ev3dev2_generator, pybricks_generator]) {
        gen.load();
        let code;
        try { code = gen.genCode(); } catch (e) { loi.push(loai + ' (sinh mã): ' + e.message); continue; }
        if (BO_QUA.test(loai) || gen !== ev3dev2_generator) continue;
        let [l] = await chayMa(code, 400);
        if (l) loi.push(loai + ': ' + l);
      }
    }
    ev3dev2_generator.load(); ws.clear();
    return { n, loi, trung: Object.keys(dem).filter((k) => dem[k] > 1), lapMai: !!blockly.toolboxXml.querySelector('[id="Loops"] > block[type="sra_lap_mai"]') };
  });
  bc.dong(!kq.loi.length, kq.n + ' khối ở bảng Nâng cao sinh mã và chạy được', kq.loi.join(' ; '));
  // cố ý có hai bản: nếu / nếu-không thì, danh sách trống / ba phần tử, thêm vào cuối / thay phần tử
  const trung = kq.trung.filter((k) => !['controls_if', 'lists_create_with', 'lists_setIndex'].includes(k));
  bc.dong(!trung.length, 'không có khối lặp lại', trung.join(', '));
  bc.dong(kq.lapMai, 'nhóm Vòng lặp có "lặp mãi"');

  // 2. Biến: giá trị đổi trong lúc chạy; "thoát khỏi vòng lặp" dùng được trong "lặp mãi"
  const bien = await page.evaluate(async (xml) => {
    blockly.loadXmlText(xml); await doi(400); simPanel.runSim();
    let ds = [];
    for (let i = 0; i < 12 && (skulpt.running || !i); i++) { await doi(250); ds.push($('#sraBien dd').text()); }
    let kq = { ds, hien: !$('#sraBien').prop('hidden'), ten: $('#sraBien dt').text(), dangChay: skulpt.running };
    if (skulpt.running) simPanel.stopSim();
    return kq;
  }, CT('<block type="sra_lap_mai"><statement name="DO"><block type="math_change"><field name="VAR">biến đếm</field>' + so('DELTA', 1) + '<next><block type="sleep"><field name="units">SECONDS</field>' + so('seconds', 0.1) +
    '<next><block type="controls_if"><value name="IF0"><block type="logic_compare"><field name="OP">GTE</field><value name="A"><block type="variables_get"><field name="VAR">biến đếm</field></block></value>' + so('B', 12) + '</block></value><statement name="DO0"><block type="controls_flow_statements"><field name="FLOW">BREAK</field></block></statement></block></next></block></next></block></statement></block>'));
  bc.dong(bien.hien && bien.ten == 'biến đếm' && new Set(bien.ds).size > 3 && bien.ds.pop() == '12' && !bien.dangChay, 'bảng biến đổi theo lúc chạy', bien.ds.join(' '));

  // 3. Khối tự tạo: khối giá trị chạy được như lệnh
  const tuTao = await page.evaluate(async (xml) => {
    blockly.loadXmlText(xml); await doi(400);
    let the = blockly.displayedWorkspace.getToolboxCategoryCallback('PROCEDURE2')(blockly.displayedWorkspace);
    return { the: the.map((k) => k.type || k.kind), ra: await chayMa(ev3dev2_generator.genCode(), 3000) };
  }, '<xml><block type="when_started"><next><block type="sra_lam"><value name="GIA_TRI"><block type="procedures_callreturn"><mutation name="do_xa"></mutation></block></value></block></next></block>' +
    '<block type="procedures_defreturn"><field name="NAME">do_xa</field><statement name="STACK"><block type="text_print">' + '<value name="TEXT"><shadow type="text"><field name="TEXT">ok</field></shadow></value></block></statement>' + so('RETURN', 5) + '</block></xml>');
  bc.dong(tuTao.the.includes('sra_lam') && !tuTao.ra[0] && tuTao.ra[1] == 'ok', 'khối giá trị tự tạo ghép được vào chương trình', JSON.stringify(tuTao));

  // 4. Nam châm ở cổng D (cổng C là thanh trượt)
  await page.evaluate(async (xml) => {
    let j = JSON.parse(JSON.stringify(robot.options));
    j.sraXe = Object.assign({}, j.sraXe, { sa: [], duoi: [], co: { loai: 'truot', dau: 'namCham' } });
    blockly.loadXmlText(xml); await doi(300);
    $('#navSim').click();           // tab khối đang mở thì sân không chạy, xe không dựng xong
    main.loadRobot(JSON.stringify(j));
  }, CT('<block type="run_motor"><field name="port">D</field>' + so('speed', 100) + '<next><block type="stop_motor"><field name="port">D</field><next><block type="run_motor"><field name="port">C</field>' + so('speed', 20) + '</block></next></block></next></block>'));
  await page.waitForFunction(() => robot.getComponentByPort('outD') && robot.sraVatLi && robot.sraVatLi.thoiGian > 0.3, null, { timeout: 30000 });
  await page.waitForTimeout(800);
  const nc = await page.evaluate(async (dau) => {
    $('#navBlocks').click(); await doi(300);
    let chu = blockly.displayedWorkspace.getAllBlocks().filter((b) => /motor/.test(b.type)).map((b) => b.toString());
    let luc = [];
    $('#navSim').click(); await doi(200);
    for (const v of ['HUT', 'TAT', 'DAY']) for (const gen of [ev3dev2_generator, pybricks_generator]) {
      gen.load();
      blockly.loadXmlText(dau.replace('VIEC_', v)); await doi(250);
      let [l] = await chayMa(gen.genCode(), 3000); await doi(250);
      luc.push(l || robot.getComponentByPort('outD').power);
    }
    ev3dev2_generator.load();
    let bang = (t) => !!t.querySelector('block[type="sra_nam_cham"]');
    return { chu, luc, nangCao: bang(blockly.toolboxXml.querySelector('[id="Motor"]')), coBan: bang(sanRobotAo.toolboxCoBan()), tim: $('.blocklyToolbox input, .blocklyToolboxDiv input').length };
  }, CT('<block type="sra_nam_cham"><field name="CONG">D</field><field name="VIEC">VIEC_</field></block>'));
  bc.dong(/^bật nam châm.*D \(nam châm\).*lực hút/.test(nc.chu[0]) && /^tắt nam châm/.test(nc.chu[1]) && /^chạy động cơ.*C \(thanh trượt\)/.test(nc.chu[2]), 'khối động cơ cổng D hiện là nam châm', nc.chu.join(' | '));
  bc.dong(nc.luc.join() == '1,1,0,0,-1,-1', 'nam châm hút / tắt / đẩy (ev3dev, pybricks)', nc.luc.join());
  bc.dong(nc.nangCao && nc.coBan, 'khối nam châm có ở bảng Cơ bản và Nâng cao');
  bc.dong(nc.tim == 1, 'ô tìm khối còn sau khi đổi xe', String(nc.tim));
  if (process.env.SIRO_ANH) {
    const cb = async (ten, nhom) => {
      await page.evaluate((n) => { let t = blockly.displayedWorkspace.getToolbox(); $('#navBlocks').click(); t.clearSelection(); t.selectItemByPosition(t.getToolboxItems().findIndex((x) => x.getName && x.getName() == n)); }, nhom);
      await page.waitForTimeout(400); await page.screenshot({ path: process.env.SIRO_ANH + '/' + ten + '.png' });
    };
    await cb('chuyen-dong', 'Chuyển động'); await cb('dong-co', 'Động cơ'); await cb('danh-sach', 'Danh sách'); await cb('khoi-cua-toi', 'Khối của tôi');
  }
  await browser.close();
  process.exit(bc.ket());
})();
