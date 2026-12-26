/*
 * Blocksbot – giao diện khối lệnh dễ nhìn: màu riêng cho từng nhóm, dải nút tròn chọn nhóm,
 * bảng khối luôn mở và cuộn liền một mạch, viền vàng quanh khối đang chạy.
 * Copyright (C) 2026 những người đóng góp cho Blocksbot. Phát hành theo GPL v3.
 *
 * Nạp sau san-robot-ao/khoi-nang-cao.js, trước blockly.init(). Bảng khối (toolbox) vẫn là bảng của
 * giao-dien.js / khoi-nang-cao.js; tệp này chỉ đổi thứ tự nhóm lúc hiện và cách hiện.
 */
(function() {
  if (typeof sanRobotAo == 'undefined') return;
  const sra = sanRobotAo;
  const TI_LE_BANG = 0.75;       // cỡ khối trong bảng khối, không đổi theo mức phóng to vùng lập trình
  const RONG_GHIM = 600;         // px: vùng khối hẹp hơn mức này thì bảng khối chỉ hiện khi bấm vào nhóm
  const RONG_BANG_IT_NHAT = 250;

  // ==========================================================================
  // 1. Màu, phông chữ, cỡ khối
  // ==========================================================================
  // [màu chính, màu phụ, viền]. Chữ trắng trên màu chính đạt tương phản từ 4 : 1 (nhóm Sự kiện dùng chữ đậm).
  Object.assign(sra.MAU, {
    su_kien: ['#FFC526', '#EDB20F', '#D99E00'],
    chuyen_dong: ['#2673DD', '#1F64C4', '#1A58AF'],
    dong_co: ['#5146B8', '#463CA3', '#3B3290'],
    cam_bien: ['#0A7E9C', '#086E89', '#075F76'],
    dieu_khien: ['#C96000', '#B25500', '#9C4A00'],
    phep_toan: ['#27863E', '#207335', '#1B652D'],
    bien: ['#D1440C', '#B93B09', '#A13207'],
    danh_sach: ['#94401F', '#813719', '#6F2E14'],
    am_thanh: ['#A93BAA', '#953296', '#822A83'],
    but_ve: ['#0B8464', '#097457', '#07634B'],
    khoi_cua_toi: ['#CF2F5C', '#B92851', '#A32047'],
    thu_nghiem: ['#6B7280', '#5D6470', '#4F5663'],
    ghi_chu: ['#7A6F5B', '#6B614F', '#5C5343'],
  });

  let themeGoc = sra.taoGiaoDienMau;
  sra.taoGiaoDienMau = function() {
    let theme = themeGoc.apply(sra, arguments);
    theme.fontStyle = { family: 'Quicksand, "Helvetica Neue", Helvetica, Arial, sans-serif', weight: '500', size: 12 };
    theme.setComponentStyle('workspaceBackgroundColour', '#FFFFFF');
    theme.setComponentStyle('flyoutBackgroundColour', '#F1F4F9');
    theme.setComponentStyle('scrollbarColour', '#A9B4C5');
    toMauKhoi(theme.blockStyles);
    return theme;
  };

  // Hình khối Shin chọn: góc bo 2, khối thấp, khấc nối lượn tròn của Zelos.
  // Đổi độ cao thì sửa bốn số đầu, Blockly tự tính lại chỗ nối.
  class HinhKhoi extends Blockly.zelos.ConstantProvider {
    constructor() {
      super();
      this.MIN_BLOCK_HEIGHT = 40;
      this.FIELD_BORDER_RECT_Y_PADDING = 4;
      this.MEDIUM_PADDING = 6;
      this.DUMMY_INPUT_MIN_HEIGHT = this.EMPTY_INLINE_INPUT_HEIGHT = 24;
      this.CORNER_RADIUS = this.FIELD_BORDER_RECT_RADIUS = 2;
      this.TOP_ROW_MIN_HEIGHT = this.BOTTOM_ROW_MIN_HEIGHT = 2;
    }
  }
  sra.boVeKhoi = 'blocksbot';
  Blockly.blockRendering.register(sra.boVeKhoi, class extends Blockly.zelos.Renderer {
    makeConstants_() { return new HinhKhoi(); }
  });

  // Nền chuyển màu, mép dưới nổi, ô số nhạt cùng màu khối, ô chọn đậm. Tô bằng CSS theo lớp tên kiểu mà Blockly
  // gắn cho từng khối, nên khối vẽ trong thẻ đề bài cũng có. Chỉ tô phần Blockly đang để màu chính của nhóm hoặc
  // màu trắng (ô nhập); khối bị tắt, ô chọn màu giữ màu Blockly đặt.
  const MUC = '#17233F';
  function tron(mau, voi, phan) {
    const so = (m) => [1, 3, 5].map((i) => parseInt(m.substr(i, 2), 16)), b = so(voi);
    return '#' + so(mau).map((x, i) => Math.round(x + (b[i] - x) * phan).toString(16).padStart(2, '0')).join('');
  }
  function toMauKhoi(kieu) {
    let css = '', dai = '';
    const NEN = '> .blocklyPath:not(.blocklyPathSelected)', BAT = ':not(.blocklyDisabledPattern)';
    for (let ten in kieu) {
      let mau = (kieu[ten].colourPrimary || '').toLowerCase();
      if (!/^#[0-9a-f]{6}$/.test(mau)) continue;
      let day = tron(mau, '#000000', 0.24), k = '.' + ten;
      dai += `<linearGradient id="sra-nen-${ten}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${tron(mau, '#FFFFFF', 0.16)}"/><stop offset="1" stop-color="${tron(mau, '#000000', 0.05)}"/></linearGradient>`;
      css += `
        ${k}${BAT} ${NEN}[fill="${mau}" i] { fill: url(#sra-nen-${ten}); stroke: ${day}; filter: drop-shadow(0 3px 0 ${day}); }
        ${k}${BAT} ${NEN}[fill="#fff" i], ${k} > .blocklyBlock${BAT} ${NEN}[fill="#fff" i] { fill: ${tron(mau, '#FFFFFF', 0.82)}; stroke: ${day}; }
        ${k}${BAT} > .blocklyField > .blocklyDropdownRect { fill: ${tron(mau, '#000000', 0.22)}; stroke: none; }`;
    }
    css += `
      .blocklyBlock ${NEN}[fill="#fff" i] ~ .blocklyField > .blocklyText { fill: ${MUC} !important; }
      #blocklyDiv .blocklyDisabledPattern > g > .blocklyText { fill: #4A5670 !important; }`;
    document.head.appendChild(document.createElement('style')).textContent = css;
    let giu = document.createElement('div');
    giu.innerHTML = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + dai + '</defs></svg>';
    document.body.appendChild(giu.firstChild);
  }

  // Blockly đo bề rộng chữ lúc vẽ khối, nên phông chữ phải có sẵn trước đó
  let napBang = blockly.loadToolBox;
  blockly.loadToolBox = function() {
    let phong = document.fonts ? Promise.all(['500 16px Quicksand', '600 16px "Be Vietnam Pro"', '700 16px "Be Vietnam Pro"'].map((p) => document.fonts.load(p, 'Chạy động cơ'))) : Promise.resolve();
    return Promise.race([phong.catch(() => {}), new Promise((r) => setTimeout(r, 3000))]).then(() => napBang.apply(blockly, arguments));
  };

  let injectGoc = Blockly.inject;
  Blockly.inject = function(cho, tuyChon) {
    let hien = cho == 'blocklyDiv' || (cho && cho.id == 'blocklyDiv');
    if (hien) {
      tuyChon = Object.assign({}, tuyChon, { grid: { spacing: 28, length: 2, colour: '#DBE1EA', snap: false } });
      tuyChon.zoom = Object.assign({}, tuyChon.zoom, { startScale: 0.8 });
    }
    return injectGoc.call(Blockly, cho, tuyChon);
  };

  // ==========================================================================
  // 2. Dải nút tròn và bảng khối liền mạch
  // ==========================================================================
  // Thứ tự nhóm khi hiện. Cả id của bảng Cơ bản (sra…) lẫn bảng Nâng cao.
  const THU_TU = ['sraChuyenDong', 'Motion', 'sraDongCo', 'Motor', 'sraCamBien', 'Sensors', 'sraDieuKhien', 'Control', 'Logic', 'Loops',
    'sraPhepToan', 'Math', 'Text', 'sraBien', 'Variables', 'Lists', 'sraAmThanh', 'Sound', 'sraButVe', 'Pen',
    'sraKhoiCuaToi', 'Functions', 'Experimental'];
  // Nhóm không có nút riêng: nằm ngay dưới nhóm chính trong bảng khối, vẫn có tiêu đề
  const GOP = { Logic: 'Control', Loops: 'Control', Text: 'Math' };

  function xepNhom(bang) {
    if (!bang || !bang.querySelector) return bang;
    bang = bang.cloneNode(true);
    let nhom = Array.from(bang.children), hang = (c) => { let i = THU_TU.indexOf(c.getAttribute('id')); return i < 0 ? 99 : i; };
    // bảng Cơ bản lặp vài khối ở nhóm Động cơ cho tiện; bảng liền mạch thì khối gốc đã ở ngay trên
    bang.querySelectorAll('category[id="sraDongCo"] > block').forEach((b) => { if (['sra_dung', 'sleep', 'sra_dat_toc_do'].includes(b.getAttribute('type'))) b.remove(); });
    nhom.sort((a, b) => hang(a) - hang(b)).forEach((c) => bang.appendChild(c));
    return bang;
  }

  function ganBang(ws) {
    let tb = ws.getToolbox(), bang = tb.getFlyout(), wsBang = bang.getWorkspace();
    let cho = ws.getInjectionDiv(), moc = [], dangTim = false, canVe = true, giuNhom = null, rongThat = 0;
    const ma = (m) => (m.toolboxItemDef_ || {}).id;          // id ghi trong bảng khối (getId() của Blockly là số tự sinh)
    const laNhom = (m) => m && m.getContents && m.getName && !laTim(m);
    const laTim = (m) => !!m && m.getId() == 'toolbox-search-input';
    const ghim = () => !bang.autoClose;
    const cacNhom = () => tb.getToolboxItems().filter((m) => laNhom(m) && !(m.getDiv() && m.getDiv().dataset.an));
    const nhomChinh = (m) => { let ch = GOP[ma(m)]; return (ch && tb.getToolboxItems().find((x) => ma(x) == ch)) || m; };

    bang.getFlyoutScale = () => TI_LE_BANG;

    // Bảng ghim không lấn quá nửa vùng lập trình: khối dài bị cắt ở mép, đưa chuột vào bảng thì hiện đủ
    let xepLai = bang.reflowInternal_;
    bang.reflowInternal_ = function() {
      if (!ghim()) return xepLai.apply(bang, arguments);
      let layRong = bang.getWidth;
      let toiDa = Math.max(RONG_BANG_IT_NHAT, Math.round(cho.clientWidth * 0.36));
      rongThat = bang.getContents().reduce((r, k) => Math.max(r, k.getElement().getBoundingRectangle().getWidth()), 0) * TI_LE_BANG + 40;
      if (rongThat <= toiDa) return xepLai.apply(bang, arguments);
      // reflowInternal_ gốc sẽ đặt width_ = bề rộng tự nhiên; đặt lại theo mức tối đa
      bang.getWidth = () => toiDa;
      try { xepLai.apply(bang, arguments); } finally { bang.getWidth = layRong; }
      if (bang.width_ != toiDa) { bang.width_ = toiDa; bang.position(); ws.resizeContents(); ws.recordDragTargets(); }
    };
    let svgBang = wsBang.getParentSvg();
    // can: bề rộng cần có (px); 0 là thu về. Đang xòe thì chỉ rộng thêm, để bảng không co giãn theo từng khối
    let rongXoe = 0;
    function xoeRa(can) {
      let toiDa = cho.clientWidth - tb.getWidth();
      rongXoe = can && ghim() && can > bang.getWidth() ? Math.min(Math.max(rongXoe, can), toiDa) : can ? rongXoe : 0;
      svgBang.style.width = rongXoe ? rongXoe + 'px' : '';
      svgBang.classList.toggle('sra-xoe', !!rongXoe);
    }
    // Chỉ xòe khi con trỏ nằm trên khối bị cắt, vừa đủ thấy hết khối đó
    svgBang.addEventListener('pointermove', function(e) {
      if (e.pointerType != 'mouse' || e.buttons || !ghim() || ws.isDragging() || rongThat <= bang.getWidth()) return;
      let y = (e.clientY - svgBang.getBoundingClientRect().top - wsBang.scrollY) / TI_LE_BANG;
      let k = bang.getContents().find(function(c) { let o = c.getElement().getBoundingRectangle(); return y >= o.top && y <= o.bottom; });
      if (k) xoeRa(k.getElement().getBoundingRectangle().right * TI_LE_BANG + 24);
    });
    svgBang.addEventListener('pointerleave', () => xoeRa(0));
    // Kéo khối ra: thu bảng về ngay, nếu không chỗ thả nằm dưới phần bảng xòe và khối bị coi là vứt đi
    let taoKhoi = bang.createBlock;
    bang.createBlock = function() {
      let khoi = taoKhoi.apply(bang, arguments);
      xoeRa(0);
      ws.recordDragTargets();
      return khoi;
    };

    function noiDungNhom(m) {
      let nd = m.getContents();
      if (typeof nd == 'string') { let ham = ws.getToolboxCategoryCallback(nd); nd = ham ? ham(ws) : []; }
      return Blockly.utils.toolbox.convertFlyoutDefToJsonArray(nd);
    }
    function veHet() {
      if (!cho.clientWidth) { canVe = true; return; }       // tab Khối lệnh đang ẩn: vẽ khi mở lại
      canVe = false; dangTim = false;
      let y = bang.isVisible() && moc.length ? -wsBang.scrollY : 0, nhom = cacNhom(), nd = [];
      nhom.forEach(function(m) {
        nd.push({ kind: 'label', text: m.getName(), 'web-class': 'sra-ten-nhom' });
        nd = nd.concat(noiDungNhom(m), { kind: 'sep', gap: 32 });
      });
      bang.show(nd);
      let i = 0;
      moc = [];
      bang.getContents().forEach(function(k) {
        let e = k.getElement();
        if (k.getType() == 'label' && i < nhom.length && e.getSvgRoot().classList.contains('sra-ten-nhom')) moc.push({ m: nhom[i++], y: e.getPosition().y });
      });
      if (wsBang.scrollbar) wsBang.scrollbar.setY(y);
      doiChieu();
    }
    function cuonToi(m) {
      let c = moc.find((x) => x.m == m);
      if (!c || !wsBang.scrollbar) return;
      wsBang.scrollbar.setY(Math.max(0, (c.y - 12) * TI_LE_BANG));
      giuNhom = wsBang.scrollY;       // nhóm cuối bảng không cuộn lên hết được: giữ nút vừa bấm
    }
    function danhDau(m) {
      let cu = tb.getSelectedItem();
      if (cu == m) return;
      if (cu) tb.deselectItem_(cu);
      if (m) tb.selectItem_(cu, m);
    }
    // Đang cuộn tới nhóm nào thì nút của nhóm đó sáng
    function doiChieu() {
      if (dangTim || !bang.isVisible() || !moc.length || laTim(tb.getSelectedItem())) return;
      if (giuNhom !== null && Math.abs(giuNhom - wsBang.scrollY) < 1) return;
      giuNhom = null;
      let y = -wsBang.scrollY / TI_LE_BANG + 40, chon = moc[0].m;
      moc.forEach((c) => { if (c.y <= y) chon = c.m; });
      danhDau(nhomChinh(chon));
    }
    let hen = 0, dichGoc = wsBang.translate;
    wsBang.translate = function() {
      dichGoc.apply(wsBang, arguments);
      if (!hen) hen = requestAnimationFrame(function() { hen = 0; doiChieu(); });
    };

    // Bấm lại nút đang sáng khi bảng ghim: cuộn về đầu nhóm, không đóng bảng
    let boChon = tb.shouldDeselectItem_;
    tb.shouldDeselectItem_ = (cu, moi) => ghim() ? cu !== null && cu !== moi : boChon.call(tb, cu, moi);
    tb.updateFlyout_ = function(cu, moi) {
      if (laTim(moi)) { dangTim = true; moc = []; bang.show(moi.getContents()); bang.scrollToStart(); return; }
      if (!moi || (!ghim() && cu === moi)) {
        if (!ghim()) { bang.hide(); moc = []; } else if (dangTim) veHet();
        return;
      }
      if (dangTim || !bang.isVisible() || !moc.length) veHet();
      cuonToi(moi);
      danhDau(moi);
    };
    tb.refreshSelection = function() {
      let m = tb.getSelectedItem();
      if (laTim(m)) { dangTim = true; moc = []; bang.show(m.getContents()); return; }
      if (ghim() || bang.isVisible()) veHet(); else canVe = true;
    };

    // Nút tròn: màu lấy từ nhóm, tên nằm dưới
    function trangTri() {
      tb.getToolboxItems().forEach(function(m) {
        let o = m.getDiv && m.getDiv();
        if (!o) return;
        if (laTim(m)) {
          o.classList.add('sra-o-tim');
          let vao = o.querySelector('input');
          if (vao) { vao.placeholder = sraT('Tìm', 'Search'); vao.setAttribute('aria-label', sraT('Tìm khối', 'Search blocks')); }
          return;
        }
        if (m.colour_) o.style.setProperty('--sra-mau', m.colour_);
        if (nhomChinh(m) != m) { o.classList.add('sra-gop'); o.setAttribute('aria-hidden', 'true'); }
        if (m.isVisible && !m.isVisible()) o.dataset.an = '1';
      });
    }

    // Đủ chỗ thì ghim bảng khối, hẹp thì bảng chỉ mở khi bấm
    let rongCu = 0;
    function xep() {
      let rong = cho.clientWidth;
      if (!rong || (rong == rongCu && !canVe)) return;
      rongCu = rong;
      let nenGhim = rong >= RONG_GHIM;
      if (nenGhim != ghim()) {
        bang.setAutoClose(!nenGhim);
        cho.classList.toggle('sra-ghim', nenGhim);
        if (!nenGhim) { danhDau(null); bang.hide(); moc = []; }
        canVe = nenGhim;
      }
      if (ghim()) { if (canVe) veHet(); else bang.reflow(); }
      Blockly.svgResize(ws);
    }

    let doiGoc = ws.updateToolbox;
    ws.updateToolbox = function(moi) {
      doiGoc.call(ws, xepNhom(moi));
      moc = []; canVe = true; giuNhom = null;
      trangTri();
      if (ghim()) veHet(); else if (cho.clientWidth) { bang.hide(); xep(); }
    };

    // Thêm, đổi tên, xóa biến hoặc khối tự tạo: bảng đang mở thì vẽ lại nhóm đó
    let khoaCu = null, henVe = 0;
    function khoaTen() {
      return JSON.stringify([blockly.workspace.getVariableMap().getAllVariables().map((v) => v.getName()),
        blockly.workspace.getAllBlocks(false).filter((b) => /^procedures_def/.test(b.type)).map((b) => [b.type, b.getFieldValue('NAME'), b.getVars()])]);
    }
    ws.addChangeListener(function(e) {
      if (e.isUiEvent) return;
      clearTimeout(henVe);
      henVe = setTimeout(function thu() {
        if (ws.isDragging() || Blockly.WidgetDiv.isVisible()) { henVe = setTimeout(thu, 300); return; }
        let k = khoaTen();
        if (k == khoaCu) return;
        khoaCu = k;
        if (!dangTim && (ghim() || bang.isVisible())) veHet(); else canVe = true;
      }, 250);
    });

    if (window.ResizeObserver) new ResizeObserver(() => requestAnimationFrame(xep)).observe(cho);
    bang.setAutoClose(true);
    sra.bangKhoi = { ghim: ghim, ve: veHet, xep: xep, cacMoc: () => moc.map((c) => c.m.getName()) };
    ws.updateToolbox(sra.laCoBan() ? sra.toolboxCoBan() : blockly.toolboxXml.getElementById('toolbox'));
    xep();
  }

  let dangKyGoc = blockly.registerCustomToolboxes;
  blockly.registerCustomToolboxes = function() {
    dangKyGoc.apply(blockly, arguments);
    ganBang(blockly.displayedWorkspace);
  };

  // Mở trang: chương trình bắt đầu ở góc trên bên trái chứ không ở giữa vùng lập trình
  let moTrangGoc = blockly.showPage;
  blockly.showPage = function() {
    let kq = moTrangGoc.apply(blockly, arguments);
    veGoc();
    return kq;
  };
  function veGoc() {
    let ws = blockly.displayedWorkspace, k = ws.getTopBlocks(false).length && ws.getBlocksBoundingBox();
    if (k) ws.scroll(24 - k.left * ws.scale, 24 - k.top * ws.scale);
  }

  // ==========================================================================
  // 3. Viền vàng quanh khối đang chạy
  // ==========================================================================
  // Sinh mã lần hai, chèn một dòng ghi chú có mã khối trước mỗi lệnh. Bỏ các dòng đó đi thì được đúng
  // chương trình đang chạy, nhờ vậy biết dòng nào thuộc khối nào mà không thêm gì vào chương trình thật.
  const DAU = '#@sra@';
  function banDoDong(ma) {
    let gen = Blockly.Python, cu = gen.STATEMENT_PREFIX, bienCu = sra.bienPython, coDau;
    gen.STATEMENT_PREFIX = DAU + '%1\n';
    try { coDau = blockly.generator.genCode(); } catch (e) { return null; } finally { gen.STATEMENT_PREFIX = cu; sra.bienPython = bienCu; }
    let dong = [], chu = [null], ngan = [];        // ngan: các khối đang mở, [mức thụt, mã khối]
    coDau.split('\n').forEach(function(d) {
      let i = d.indexOf(DAU), thut = d.search(/\S/);
      if (i >= 0 && !d.slice(0, i).trim()) {
        while (ngan.length && ngan[ngan.length - 1][0] >= i) ngan.pop();
        ngan.push([i, d.slice(i + DAU.length).trim().replace(/^'|'$/g, '').replace(/\\(.)/g, '$1')]);
        return;
      }
      if (thut >= 0) while (ngan.length && ngan[ngan.length - 1][0] > thut) ngan.pop();
      dong.push(d);
      chu.push(ngan.length && thut >= 0 ? ngan[ngan.length - 1][1] : null);
    });
    return dong.join('\n') == ma ? chu : null;
  }

  let sang = null, treo = null;
  function toSang(id) {
    let khoi = id && blockly.displayedWorkspace.getBlockById(id), g = khoi ? khoi.getSvgRoot() : null;
    if (g == sang) return;
    if (sang) sang.classList.remove('sra-dang-chay');
    if (g) g.classList.add('sra-dang-chay');
    sang = g;
  }
  // Khối ứng với chỗ Skulpt đang dừng chờ: khung trong cùng thuộc chương trình chính (<stdin>) mà có khối.
  // Các hàm phụ như sra_di không có khối riêng, khi đó lấy khối đã gọi hàm.
  function khoiDangChay(s, chu) {
    let kq = null;
    for (; s; s = s.child) if (/<stdin>/.test(s.$filename || '') && chu[s.$lineno]) kq = chu[s.$lineno];
    return kq;
  }
  let ngatGoc = skulpt.interruptHandler;
  skulpt.interruptHandler = function(s) { treo = s; return ngatGoc.apply(skulpt, arguments); };
  let chayGoc = skulpt.runPython;
  skulpt.runPython = function(ma) {
    if (skulpt.running) return chayGoc.apply(skulpt, arguments);
    treo = null;
    let chu = filesManager.modified ? null : banDoDong(ma);
    let kq = chayGoc.apply(skulpt, arguments);
    if (chu) {
      let dem = setInterval(function() {
        if (!skulpt.running) { clearInterval(dem); toSang(null); return; }
        if (treo) toSang(khoiDangChay(treo, chu));
      }, 80);
    }
    return kq;
  };

  // ==========================================================================
  // 4. Kiểu dáng
  // ==========================================================================
  const phong = (ho, dam, tep, vung) => `@font-face { font-family: "${ho}"; font-weight: ${dam}; font-display: swap; src: url(san-robot-ao/phong-chu/${tep}.woff2) format("woff2"); unicode-range: ${vung}; }`;
  const VIET = 'U+0102-0103, U+0110-0111, U+0128-0129, U+0168-0169, U+01A0-01A1, U+01AF-01B0, U+0300-0301, U+0303-0304, U+0308-0309, U+0323, U+0329, U+1EA0-1EF9, U+20AB';
  const LATIN = 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD';
  const css = [['Quicksand', '300 700', 'quicksand'], ['Be Vietnam Pro', 600, 'be-vietnam-pro-600'], ['Be Vietnam Pro', 700, 'be-vietnam-pro-700']]
    .map(([ho, dam, tep]) => phong(ho, dam, tep + '-vietnamese', VIET) + phong(ho, dam, tep + '-latin', LATIN)).join('\n') + `
    #blocklyDiv .blocklyToolbox { width: ${LANG == 'vi' ? 76 : 96}px; padding: 4px 0; background: #fff; border-right: 1px solid #d9dfe9; box-shadow: none; overflow-x: hidden; scrollbar-width: none; font-family: "Be Vietnam Pro", Helvetica, Arial, sans-serif; }
    #blocklyDiv .blocklyToolbox::-webkit-scrollbar { display: none; }
    #blocklyDiv .blocklyToolboxCategoryContainer.sra-gop { display: none !important; }
    #blocklyDiv .blocklyToolboxCategory { height: auto; min-height: 52px; margin: 0; padding: 5px 2px !important; border: 0 !important; display: flex; align-items: center; justify-content: center; }
    #blocklyDiv .blocklyToolboxCategory:not(.blocklyToolboxSelected):hover { background: #f1f4f9 !important; }
    #blocklyDiv .blocklyToolboxCategory.blocklyToolboxSelected { background: #e0ebfb !important; }
    #blocklyDiv .blocklyTreeRowContentContainer, #blocklyDiv .blocklyToolboxCategory > div { display: flex; flex-direction: column; align-items: center; width: 100%; }
    #blocklyDiv .blocklyToolboxCategoryIcon { display: block !important; visibility: visible !important; width: 24px; height: 24px; border-radius: 50%; background: var(--sra-mau) !important; }
    #blocklyDiv .blocklyToolboxCategoryLabel { font: 600 13px/1.2 "Be Vietnam Pro", Helvetica, Arial, sans-serif !important; color: #17233a !important; text-align: center; white-space: normal; padding-top: 3px; }
    #blocklyDiv .blocklyToolboxCategoryGroup, #blocklyDiv .blocklyToolboxCategoryContainer { width: 100%; }
    #blocklyDiv .sra-o-tim input { width: 64px; height: 32px; margin: 0 !important; padding: 0 6px; box-sizing: border-box; border: 1.5px solid #9aa7bb; border-radius: 8px; font: 600 13px "Be Vietnam Pro", Helvetica, Arial, sans-serif; }
    #blocklyDiv { user-select: none; -webkit-user-select: none; }
    #blocklyDiv .blocklyFlyout { background: #f1f4f9; }
    #blocklyDiv .blocklyFlyout.sra-xoe { box-shadow: 6px 0 14px rgba(23, 35, 58, .22); }
    #blocklyDiv .blocklyFlyoutLabelText { font-family: "Be Vietnam Pro", Helvetica, Arial, sans-serif !important; fill: #56627a !important; }
    #blocklyDiv .sra-ten-nhom .blocklyFlyoutLabelText { font-weight: 700 !important; font-size: 20px !important; fill: #17233a !important; }
    #blocklyDiv .blocklyFlyoutButtonBackground { fill: #fff !important; stroke: #1f6fe0; stroke-width: 2; }
    #blocklyDiv .blocklyFlyoutButton .blocklyText { fill: #0d4da8 !important; }
    #blocklyDiv .blocklyFlyoutButtonShadow { display: none; }
    .when_started > .blocklyText, .when_started > g > .blocklyText { fill: #17233F !important; }
    .sra-dang-chay > .blocklyPath { stroke: #ffcf00 !important; stroke-width: 6px !important; }`;
  document.head.appendChild(document.createElement('style')).textContent = css;
})();
