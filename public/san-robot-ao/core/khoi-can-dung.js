// Sân Robot Ảo – mục "Khối cần dùng" trên khung đề bài: các khối di chuyển, cảm biến và thiết bị mà bài
// cần, để rời từng khối với số mặc định (không phải lời giải). Học sinh kéo khối sang vùng lập trình,
// hoặc bấm vào khối để thêm.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Danh sách lấy tự động từ chương trình mẫu của bài (code-mau/<mã-bài>.json) nên bài mới không phải khai báo
// gì thêm. Khối điều khiển, phép toán, biến không nêu ra: học sinh tự nghĩ cách ghép.
(function() {
  // Màu khối (style) → nhóm trong mục. Khối kiểu khác (điều khiển, biến…) thì bỏ qua.
  const NHOM = [
    { ten: ['Di chuyển', 'Movement'], style: ['sra_chuyen_dong'] },
    { ten: ['Cảm biến', 'Sensors'], style: ['sra_cam_bien'] },
    { ten: ['Thiết bị trên xe', 'Devices on the car'], style: ['sra_dong_co', 'sra_but_ve', 'sra_am_thanh'] },
  ];
  // Khối chạy bánh xe nằm ở nhóm Động cơ của bảng khối, nhưng với học sinh đó là khối di chuyển
  const LA_DI_CHUYEN = ['sra_quay_banh', 'sra_chay_banh', 'sra_chay_4_banh'];
  // Cùng loại khối nhưng khác các ô này thì hiện thành hai khối (đi tới / đi lùi, động cơ cổng C / cổng D)
  const O_PHAN_BIET = ['HUONG', 'VIEC', 'port'];
  const TI_LE = 0.72;
  const RONG_TOI_DA = 285;      // px, bề rộng của khung đề bài

  function oCua(khoi, ten) {
    return Array.from(khoi.children).find((c) => c.tagName == 'field' && c.getAttribute('name') == ten);
  }

  // Khối lấy từ bảng khối (có sẵn số mặc định), ô phân biệt đặt theo chương trình mẫu
  function taoXml(khoiMau, cacBang) {
    let loai = khoiMau.getAttribute('type'), goc = null;
    for (let bang of cacBang) goc = goc || bang.querySelector('category > block[type="' + loai + '"]');
    let xml = goc ? goc.cloneNode(true) : Blockly.utils.xml.createElement('block');
    xml.setAttribute('type', loai);
    O_PHAN_BIET.forEach(function(ten) {
      let o = oCua(khoiMau, ten);
      if (!o) return;
      let cu = oCua(xml, ten);
      if (!cu) {
        cu = xml.ownerDocument.createElementNS(xml.namespaceURI, 'field');
        cu.setAttribute('name', ten);
        xml.insertBefore(cu, xml.firstChild);
      }
      cu.textContent = o.textContent;
    });
    return xml;
  }

  // "Chạy động cơ cổng D" mà cổng D của xe là nam châm thì nêu khối nam châm (hút / đẩy / tắt)
  function doiNamCham(k) {
    let loai = k.getAttribute('type'), cong = (oCua(k, 'port') || {}).textContent;
    if (loai != 'run_motor' && loai != 'stop_motor' || sanRobotAo.loaiDongCo(cong) != 'namCham') return k;
    let so = k.querySelector('value[name="speed"] field[name="NUM"]');
    let viec = loai == 'stop_motor' || (so && Number(so.textContent) == 0) ? 'TAT' : so && Number(so.textContent) < 0 ? 'DAY' : 'HUT';
    return Blockly.utils.xml.textToDom('<xml><block type="sra_nam_cham"><field name="CONG">' + cong + '</field><field name="VIEC">' + viec + '</field></block></xml>').firstElementChild;
  }

  // Các khối của chương trình, mỗi khối một lần, theo thứ tự gặp
  function dsKhoi(chuoiXml) {
    let cacBang = [sanRobotAo.toolboxCoBan(true), blockly.toolboxXml];
    let daCo = {}, ds = [];
    Blockly.utils.xml.textToDom(chuoiXml).querySelectorAll('block').forEach(function(k) {
      k = doiNamCham(k);
      let khoa = [k.getAttribute('type')].concat(O_PHAN_BIET.map((t) => (oCua(k, t) || {}).textContent || '')).join('|');
      if (daCo[khoa]) return;
      daCo[khoa] = true;
      ds.push(taoXml(k, cacBang));
    });
    return ds;
  }

  // Khối cảm biến có tên dài thì hình thu nhỏ khó đọc: hình bỏ phần "ở cổng N". Khối thật vẫn ghi đủ.
  function boSoCong(khoi, ws) {
    khoi.inputList.forEach((vao) => vao.fieldRow.forEach(function(o) {
      let ngan = o.getText().replace(/ (ở cổng|on port) \d+$/, '');
      if (ngan == o.getText()) return;
      o.getText_ = () => ngan;
      o.forceRerender();
    }));
    Blockly.renderManagement.triggerQueuedRenders(ws);
  }

  // Vẽ khối trong vùng lập trình rồi chép hình ra, xong bỏ khối đi. Không báo sự kiện nào nên chương trình
  // của học sinh và lịch sử hoàn tác giữ nguyên.
  function veHinh(xml) {
    let ws = blockly.displayedWorkspace, khoi;
    Blockly.Events.disable();
    try {
      khoi = Blockly.Xml.domToBlock(xml, ws);
      Blockly.renderManagement.triggerQueuedRenders(ws);
      let chu = khoi.toString();
      if (khoi.getHeightWidth().width * TI_LE > RONG_TOI_DA) boSoCong(khoi, ws);
      let g = khoi.getSvgRoot().cloneNode(true);
      g.removeAttribute('transform');
      g.querySelectorAll('[tabindex]').forEach((e) => e.removeAttribute('tabindex'));
      [g].concat(Array.from(g.querySelectorAll('[id]'))).forEach((e) => e.removeAttribute('id'));
      let kt = khoi.getHeightWidth();
      return { g: g, rong: kt.width, cao: kt.height, style: khoi.getStyleName(), chu: chu, coDau: !!khoi.outputConnection };
    } finally {
      if (khoi) khoi.dispose(false);
      Blockly.Events.enable();
    }
  }

  function taoSvg(h) {
    const NS = 'http://www.w3.org/2000/svg';
    let svg = document.createElementNS(NS, 'svg');
    let ngang = h.rong + 4, doc = h.cao + (h.coDau ? 4 : 10);        // chừa mấu nối dưới khối lệnh
    svg.setAttribute('viewBox', '-2 -2 ' + ngang + ' ' + doc);
    svg.setAttribute('width', ngang * TI_LE);
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('class', 'blocklySvg');
    svg.appendChild(h.g);
    return svg;
  }

  // ---------- Đưa khối sang vùng lập trình ----------
  function diemTrongVung(x, y) {
    let ws = blockly.displayedWorkspace;
    return Blockly.utils.svgMath.screenToWsCoordinates(ws, new Blockly.utils.Coordinate(x, y));
  }
  // Phần nhìn thấy của vùng khối, không tính bảng khối bên trái
  function khungVung() {
    let ws = blockly.displayedWorkspace, r = ws.getInjectionDiv().getBoundingClientRect();
    let bang = ws.getMetricsManager().getAbsoluteMetrics().left;
    return { trai: r.left + bang, phai: r.right, tren: r.top, duoi: r.bottom };
  }
  function trongKhung(k, e) { return e.clientX > k.trai && e.clientX < k.phai && e.clientY > k.tren && e.clientY < k.duoi; }

  // p: chỗ đặt góc trên trái của khối, tọa độ vùng khối
  function them(xml, p) {
    let ws = blockly.displayedWorkspace;
    Blockly.Events.setGroup(true);
    try {
      let khoi = Blockly.Xml.domToBlock(xml, ws);
      Blockly.renderManagement.triggerQueuedRenders(ws);
      khoi.moveTo(p);
      return khoi;
    } finally { Blockly.Events.setGroup(false); }
  }

  function moTabKhoi() {
    if (!$('#navBlocks').hasClass('active')) $('#navBlocks').click();
  }

  // Bấm: khối nằm ngay dưới các khối đang có, không đè lên khối nào
  function themBangBam(xml) {
    moTabKhoi();
    let ws = blockly.displayedWorkspace, k = khungVung();
    let p = ws.getTopBlocks().length ? ws.getBlocksBoundingBox() : null;
    let khoi = them(xml, p ? new Blockly.utils.Coordinate(p.left, p.bottom + 24) : diemTrongVung(k.trai + 40, k.tren + 40));
    ws.scrollBoundsIntoView(khoi.getBoundingRectangle());
    Blockly.common.setSelected(khoi);
  }

  // Kéo: hình khối bay theo con trỏ; vào tới vùng lập trình thì thành khối thật và Blockly kéo tiếp,
  // nên khối hút vào chỗ nối như khi kéo từ bảng khối.
  function ganKeo(nut, xml) {
    let vuaKeo = false;
    nut.addEventListener('click', function() {
      if (vuaKeo) { vuaKeo = false; return; }
      themBangBam(xml);
    });
    nut.addEventListener('pointerdown', function(e) {
      if (e.button) return;
      vuaKeo = false;
      let x0 = e.clientX, y0 = e.clientY, r = nut.querySelector('svg').getBoundingClientRect(), bong = null;
      function thoi() {
        if (bong) bong.remove();
        document.removeEventListener('pointermove', di, true);
        document.removeEventListener('pointerup', tha, true);
        document.removeEventListener('pointercancel', thoi, true);
      }
      function tha() {
        thoi();
        setTimeout(function() { vuaKeo = false; }, 0);        // thả ngoài nút thì không có sự kiện click
      }
      function di(ev) {
        if (ev.pointerId != e.pointerId) return;
        if (!bong) {
          if (Math.hypot(ev.clientX - x0, ev.clientY - y0) < 6) return;
          moTabKhoi();
          vuaKeo = true;
          bong = document.createElement('div');
          bong.className = nut.parentNode.className + ' sra-khoi-bay';
          bong.appendChild(nut.querySelector('svg').cloneNode(true));
          document.body.appendChild(bong);
        }
        ev.preventDefault();
        bong.style.left = (r.left + ev.clientX - x0) + 'px';
        bong.style.top = (r.top + ev.clientY - y0) + 'px';
        if (!trongKhung(khungVung(), ev)) return;
        thoi();
        let tiLe = blockly.displayedWorkspace.getAbsoluteScale() / TI_LE;
        let khoi = them(xml, diemTrongVung(ev.clientX - (x0 - r.left) * tiLe, ev.clientY - (y0 - r.top) * tiLe));
        khoi.getSvgRoot().querySelector('.blocklyPath').dispatchEvent(new PointerEvent('pointerdown', {
          bubbles: true, cancelable: true, pointerId: ev.pointerId, pointerType: ev.pointerType, isPrimary: ev.isPrimary,
          clientX: ev.clientX, clientY: ev.clientY, button: 0, buttons: 1,
        }));
      }
      document.addEventListener('pointermove', di, true);
      document.addEventListener('pointerup', tha, true);
      document.addEventListener('pointercancel', thoi, true);
    });
  }

  SRA.khoiCanDung = {
    // Danh sách khối của một chương trình: [{ nhom, loai, chu }], cho mục trên khung và bộ kiểm tra
    ve: function(chuoiXml) {
      let ws = blockly.displayedWorkspace;
      let lop = 'sra-khoi-hang ' + ws.getRenderer().getClassName() + ' ' + ws.getTheme().getClassName();
      let muc = document.createElement('section');
      muc.className = 'sra-khoi-can-dung';
      muc.innerHTML = '<h2>' + sraT('Khối cần dùng', 'Blocks you need') + '</h2>' +
        '<p class="sra-nho">' + sraT('Kéo khối sang vùng lập trình, hoặc bấm vào khối để thêm. Số trong khối là số mặc định, bạn tự sửa cho đúng bài.',
          'Drag a block to the coding area, or click it to add it. The numbers are defaults: change them to fit the lesson.') + '</p>';
      let khoi = dsKhoi(chuoiXml).map(function(xml) { return { xml: xml, hinh: veHinh(xml) }; });
      NHOM.forEach(function(n, i) {
        let ds = khoi.filter(function(k) {
          let diChuyen = LA_DI_CHUYEN.includes(k.xml.getAttribute('type'));
          return diChuyen ? i == 0 : n.style.includes(k.hinh.style);
        });
        if (!ds.length) return;
        let h = document.createElement('h3');
        h.textContent = sraT(n.ten[0], n.ten[1]);
        let hang = document.createElement('div');
        hang.className = lop;
        ds.forEach(function(k) {
          let nut = document.createElement('button');
          nut.type = 'button';
          nut.setAttribute('data-khoi', k.xml.getAttribute('type'));
          nut.setAttribute('aria-label', sraT('Thêm khối: ', 'Add block: ') + k.hinh.chu);
          nut.title = k.hinh.chu;
          nut.appendChild(taoSvg(k.hinh));
          ganKeo(nut, k.xml);
          hang.appendChild(nut);
        });
        muc.appendChild(h);
        muc.appendChild(hang);
      });
      return muc.querySelector('button') ? muc : null;
    },
  };
})();
