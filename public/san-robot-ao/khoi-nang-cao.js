/*
 * Sân Robot Ảo – bảng khối Nâng cao, tên thiết bị trên khối động cơ, khối nam châm, khối tự tạo.
 * Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. Phát hành theo GPL v3.
 *
 * Nạp ngay sau san-robot-ao/khoi-kep.js, trước blockly.init(). Tệp này chỉ bọc các hàm của giao-dien.js
 * và blockly.js, không sửa chúng.
 *
 * 1. Ô chọn cổng của khối GEARS chỉ liệt kê cổng thật trên xe và ghi tên thiết bị: "D (nam châm)".
 *    Khối "chạy động cơ" / "dừng động cơ" chọn cổng có nam châm thì đổi chữ thành khối nam châm.
 * 2. Khối sra_nam_cham "nam châm [hút / đẩy / tắt] ở cổng [D]", hiện trong nhóm Động cơ khi xe có nam châm.
 * 3. Bảng Nâng cao: khối sra_ nằm trong đúng nhóm của nó, khối thiết bị chỉ hiện khi xe đang gắn thiết bị.
 * 4. "Khối của tôi": hai loại khối tự tạo có tên và nhãn riêng; sra_lam cho khối giá trị chạy như một lệnh.
 */
(function() {
  if (typeof sanRobotAo == 'undefined') return;
  const sra = sanRobotAo;

  i18n.append({
    '#sra-nam_cham#': { en: 'magnet on port %1: %2', vi: 'nam châm ở cổng %1 : %2' },
    '#sra-nam_cham_tooltip#': { en: 'Electromagnet: current in the coil makes a magnetic field that pulls iron objects. Reverse the current to push magnets away, switch it off to drop the object', vi: 'Nam châm điện: dòng điện chạy trong cuộn dây tạo ra từ trường hút vật bằng sắt. Đảo chiều dòng điện thì đẩy, ngắt dòng điện thì thả vật' },
    '#sra-lam#': { en: 'run %1', vi: 'chạy %1' },
    '#sra-lam_tooltip#': { en: 'Runs a block that gives back a value, and ignores the value', vi: 'Chạy một khối có trả về giá trị như một lệnh bình thường, không dùng tới giá trị đó' },
  });

  // ==========================================================================
  // 1. Tên thiết bị theo cổng
  // ==========================================================================
  const TEN_THIET_BI = {
    namCham: sraT('nam châm', 'magnet'), servo: sraT('servo', 'servo'), tay: sraT('cánh tay', 'arm'),
    truot: sraT('thanh trượt', 'lift'), kep: sraT('kẹp gắp', 'gripper'), sung: sraT('súng bắn bi', 'launcher'),
    quat: sraT('quạt', 'fan'), conLan: sraT('con lăn', 'rollers'), mang: sraT('máng thả hộp', 'dispenser'),
  };
  const LOAI_THEO_KIEU = { MagnetActuator: 'namCham', ArmActuator: 'tay', SwivelActuator: 'servo', LinearActuator: 'truot', PaintballLauncherActuator: 'sung' };
  const CHU_CAI = 'ABCDEFGHIJ'.split('');

  function boPhan(cong) {
    try { return (typeof robot != 'undefined' && robot && robot.getComponentByPort && robot.getComponentByPort(cong)) || null; } catch (e) { return null; }
  }
  // Loại thiết bị ở cổng động cơ: 'namCham', 'tay', … ; 'banh' cho bánh xe; null nếu cổng trống
  sra.loaiDongCo = function(chu) {
    if (chu == 'A' || chu == 'B') return 'banh';
    let c = boPhan('out' + chu);
    if (!c) return null;
    let loai = c.sraLoai || LOAI_THEO_KIEU[c.type];
    return TEN_THIET_BI[loai] ? loai : 'banh';
  };
  function tenDongCo(chu) {
    let loai = sra.loaiDongCo(chu);
    let ten = loai != 'banh' ? TEN_THIET_BI[loai] : {
      A: sraT('bánh trái', 'left wheel'), B: sraT('bánh phải', 'right wheel'),
      C: sraT('bánh trước trái', 'front left wheel'), D: sraT('bánh trước phải', 'front right wheel'),
    }[chu];
    return chu + ' (' + (ten || sraT('trống', 'empty')) + ')';
  }
  const dsCongDongCo = () => CHU_CAI.filter((c) => sra.loaiDongCo(c));
  const dsNamCham = () => dsCongDongCo().filter((c) => sra.loaiDongCo(c) == 'namCham');

  function dsCongCamBien(kieu) {
    let kq = [];
    for (let i = 1; i <= 16; i++) if ((boPhan('in' + i) || {}).type == kieu) kq.push(String(i));
    return kq;
  }

  // Ô chọn cổng. loai: 'dongCo', 'namCham' hoặc kiểu cảm biến của GEARS ('CameraSensor'…).
  // them: lựa chọn ghi thêm ở đầu (khối "đặt lại vị trí" có A + B).
  class TruongCong extends Blockly.FieldDropdown {
    constructor(loai, them) {
      super(function() { return luaChon(loai, them); });
      this.loai = loai; this.them = them || [];
    }
    static fromJson(o) { return new this(o.loai, o.them); }
    // giữ nguyên cổng đã lưu dù xe chưa nạp xong hoặc thiết bị vừa bị tháo
    doClassValidation_(v) { return (typeof v == 'string' && v) ? v : null; }
    getText_() { return chuCong(this.loai, this.them, this.getValue()); }
    doValueUpdate_(v) { super.doValueUpdate_(v); capNhatNhan(this.getSourceBlock()); }
  }
  function chuCong(loai, them, v) {
    let t = (them || []).find((x) => x[1] == v);
    if (t) return t[0];
    if (loai == 'dongCo') return tenDongCo(v);
    if (loai == 'namCham') {
      let ds = dsNamCham();
      return ds.includes(v) ? v : ds.length ? ds[0] : sraT('(xe chưa gắn nam châm)', '(no magnet mounted)');
    }
    let ds = dsCongCamBien(loai);
    if (!ds.length) return sraT('(xe chưa gắn)', '(not mounted)');
    return v == 'AUTO' ? sraT('tự động', 'auto') + ' (' + ds[ds.length - 1] + ')' : ds.includes(v) ? v : v + sraT(' (không còn)', ' (gone)');
  }
  function luaChon(loai, them) {
    let ds = loai == 'dongCo' ? dsCongDongCo() : loai == 'namCham' ? dsNamCham() : ['AUTO'].concat(dsCongCamBien(loai));
    if (!ds.length) ds = ['AUTO'];
    return (them || []).concat(ds.map((v) => [chuCong(loai, them, v), v]));
  }
  Blockly.fieldRegistry.register('field_cong', TruongCong);

  // Chữ của khối động cơ khi cổng đang chọn có nam châm: từng đoạn chữ trong message0, theo thứ tự
  const CHU_NAM_CHAM = {
    run_motor: [sraT('bật nam châm ở cổng', 'turn on magnet on port'), sraT('lực hút', 'pull')],
    run_motor_for: LANG == 'vi' ? ['bật nam châm ở cổng', 'trong', ', lực hút'] : ['turn on magnet on port', 'pull'],
    stop_motor: [sraT('tắt nam châm ở cổng', 'turn off magnet on port'), ''],
  };
  const TIP_NAM_CHAM = {
    run_motor: sraT('Nam châm hút cho đến khi gặp lệnh tắt. 100 % là hút mạnh nhất, số âm là đẩy', 'The magnet pulls until it is turned off. 100 % is the strongest, negative numbers push'),
    run_motor_for: sraT('Nam châm không quay nên chỉ tính thời gian theo giây', 'A magnet does not turn, so only time in seconds makes sense'),
    stop_motor: sraT('Ngắt dòng điện trong cuộn dây, vật đang hút rơi ra', 'Cuts the current in the coil, the object drops'),
  };
  function capNhatNhan(khoi) {
    let chu = khoi && CHU_NAM_CHAM[khoi.type];
    if (!chu || khoi.isDisposed()) return;
    let laNam = sra.loaiDongCo(khoi.getFieldValue('port')) == 'namCham';
    if (khoi.sraTipGoc === undefined) khoi.sraTipGoc = khoi.tooltip;
    khoi.setTooltip(laNam ? TIP_NAM_CHAM[khoi.type] : khoi.sraTipGoc);
    // chữ chỉ để hiển thị: không ghi vào lịch sử hoàn tác
    Blockly.Events.disable();
    try {
      for (let i = 0, f; (f = khoi.getField('SRA_CHU' + i)); i++) {
        if (f.sraGoc === undefined) f.sraGoc = f.getValue();
        f.setValue(laNam && chu[i] !== undefined ? chu[i] : f.sraGoc);
      }
      let hanhDong = khoi.getField('stop_action');
      if (hanhDong && hanhDong.isVisible() == laNam) {
        hanhDong.setVisible(!laNam);
        if (khoi.rendered) khoi.queueRender();
      }
    } finally { Blockly.Events.enable(); }
  }

  const KIEU_CAM_BIEN = {
    color_sensor: 'ColorSensor', ultrasonic_sensor: 'UltrasonicSensor', laser_sensor: 'LaserRangeSensor', gyro_sensor: 'GyroSensor',
    reset_gyro: 'GyroSensor', gps_sensor: 'GPSSensor', touch_state: 'TouchSensor', wait_for_state: 'TouchSensor',
    camera_capture_image: 'CameraSensor', camera_get_rgb: 'CameraSensor', camera_get_hsv: 'CameraSensor', camera_find_blobs: 'CameraSensor',
    lidar_sensor: 'LidarSensor', penDown: 'Pen', penUp: 'Pen', penSetColor: 'Pen', penSetWidth: 'Pen',
  };
  const KHOI_DONG_CO = ['run_motor', 'run_motor_for', 'run_motor_to', 'stop_motor', 'speed', 'position', 'reset_motor', 'set_movement_motors'];

  // Đoạn chữ trong message0 thành ô chữ có tên, để đổi được khi chọn cổng nam châm
  function tachChu(def) {
    let args = [], so = 0;
    let doan = def.message0.split(/(%\d+)/).map((d) => d.trim()).filter((d) => d);
    def.message0 = doan.map(function(d) {
      let m = d.match(/^%(\d+)$/);
      args.push(m ? def.args0[m[1] - 1] : { type: 'field_label', name: 'SRA_CHU' + (so++), text: d });
      return '%' + args.length;
    }).join(' ');
    def.args0 = args;
  }
  // Câu gọn hơn cho khối động cơ của GEARS. Số %n là thứ tự ô trong customBlocks.json, được phép đổi chỗ.
  const CAU_GON = {
    run_motor: 'chạy động cơ %1 tốc độ %2 %3',
    run_motor_for: 'quay động cơ %1 trong %5 %6 , tốc độ %2 %3 %4 %7',
    run_motor_to: 'quay động cơ %1 tới %5 độ, tốc độ %2 %3 %4 %6',
    stop_motor: 'dừng động cơ %1 và %2',
    position: 'vị trí động cơ %1 (độ)',
    speed: 'tốc độ động cơ %1 (độ/giây)',
    reset_motor: 'đặt lại vị trí động cơ %1',
    set_movement_motors: 'dùng động cơ %1 và %2 để chạy',
    move_tank: 'chạy hai bánh: trái %1 phải %2 %3',
    move_tank_for: 'chạy hai bánh: trái %1 phải %2 %3 %4 trong %5 %6',
  };
  function suaKhoiGears(def) {
    if (LANG == 'vi' && CAU_GON[def.type]) Object.assign(def, { message0: CAU_GON[def.type], inputsInline: true });
    let kieu = KIEU_CAM_BIEN[def.type], dongCo = KHOI_DONG_CO.includes(def.type);
    if (LANG == 'vi' && def.type == 'button_state') def.message0 = 'nút %1 trên mạch chủ %2';
    if (LANG == 'vi' && def.type == 'wait_until_button') def.message0 = 'đợi đến khi nút %1 trên mạch chủ %2';
    if (!kieu && !dongCo) return;
    def.args0 = def.args0.map(function(a) {
      if (!/^(port|left_port|right_port)$/.test(a.name)) return a;
      return { type: 'field_cong', name: a.name, loai: kieu || 'dongCo', them: a.options.filter((o) => o[1] == 'BOTH') };
    });
    if (CHU_NAM_CHAM[def.type]) tachChu(def);
  }
  let dinhNghiaBang = Blockly.defineBlocksWithJsonArray;
  Blockly.defineBlocksWithJsonArray = function(ds) {
    ds.forEach(suaKhoiGears);
    return dinhNghiaBang.call(Blockly, ds);
  };

  let dinhNghiaGoc = sra.dinhNghiaKhoiMoi;
  sra.dinhNghiaKhoiMoi = function() {
    return dinhNghiaGoc.apply(sra, arguments).concat([
      {
        type: 'sra_nam_cham', message0: '#sra-nam_cham#', tooltip: '#sra-nam_cham_tooltip#',
        args0: [{ type: 'field_cong', name: 'CONG', loai: 'namCham' },
          { type: 'field_dropdown', name: 'VIEC', options: [[sraT('hút', 'pull'), 'HUT'], [sraT('đẩy', 'push'), 'DAY'], [sraT('tắt', 'off'), 'TAT']] }],
        previousStatement: null, nextStatement: null, style: 'sra_dong_co',
      },
      {
        type: 'sra_lam', message0: '#sra-lam#', tooltip: '#sra-lam_tooltip#', args0: [{ type: 'input_value', name: 'GIA_TRI' }],
        inputsInline: true, previousStatement: null, nextStatement: null, style: 'procedure_blocks',
      },
    ]);
  };

  // ==========================================================================
  // 2. Sinh mã
  // ==========================================================================
  const KHONG_QUAY = 'raise ValueError("Nam cham khong quay duoc: hay chon don vi giay, hoac dung khoi nam cham hut / tat")\n';
  [ev3dev2_generator, pybricks_generator].forEach(function(gen) {
    let ev3 = gen === ev3dev2_generator;
    Object.assign(gen.generators, {
      sra_nam_cham: function(block) {
        let ds = dsNamCham(), cong = block.getFieldValue('CONG');
        if (!ds.includes(cong)) cong = ds[0];
        if (!cong) return 'raise ValueError("Xe chua gan nam cham. Mo Robot > Lap rap xe de gan them.")\n';
        let u = { HUT: 1, DAY: -1, TAT: 0 }[block.getFieldValue('VIEC')];
        return 'motor' + cong + (u ? (ev3 ? '.on(' + 100 * u : '.run(' + 1050 * u) + ')\n' : ev3 ? '.off()\n' : '.stop()\n');
      },
      sra_lam: (block) => (Blockly.Python.valueToCode(block, 'GIA_TRI', Blockly.Python.ORDER_NONE) || 'pass') + '\n',
      // hộp thư trống thì trả về chữ rỗng thay vì báo lỗi
      radio_read_content: (block) => ['(radio.read(\'' + block.getFieldValue('mailbox') + '\') or [\'\'])[0]', Blockly.Python.ORDER_MEMBER],
    });
    // Nam châm không có trục quay: chờ "đủ số vòng" sẽ chờ mãi
    ['run_motor_for', 'run_motor_to'].forEach(function(loai) {
      let goc = gen.generators[loai];
      gen.generators[loai] = function(block) {
        let theoGiay = loai == 'run_motor_for' && /SECONDS$/.test(block.getFieldValue('unit2'));
        return !theoGiay && sra.loaiDongCo(block.getFieldValue('port')) == 'namCham' ? KHONG_QUAY : goc.apply(this, arguments);
      };
    });
    let genCodeGoc = gen.genCode;
    gen.genCode = function() {
      // cổng "tự động" tính lại theo xe đang dùng, không nhớ cổng của xe trước
      ['ColorSensor', 'UltrasonicSensor', 'LaserRangeSensor', 'GyroSensor', 'GPSSensor', 'TouchSensor', 'Pen', 'CameraSensor', 'LidarSensor']
        .forEach(function(k) { gen.autoPorts[k] = dsCongCamBien(k).pop() || '_thieu'; });
      let code = genCodeGoc.apply(gen, arguments);
      // khối vẽ đồ thị dùng được ngay cả khi chưa có khối "mở bảng vẽ"
      if (/\bplotter\./.test(code) && !/\bplotter = /.test(code)) {
        let moc = '# Here is where your code starts';
        code = code.replace(moc, 'import simPython\nplotter = simPython.Plotter(-400, -400, 400, 400)\n\n' + moc);
      }
      return code;
    };
  });

  // Biến chưa đặt giá trị bắt đầu từ 0 (như Scratch), không phải None: "tăng dem thêm 1" chạy được ngay.
  let ketGoc = Blockly.Python.finish;
  Blockly.Python.finish = function() {
    let dn = this.definitions_;
    if (dn && dn.variables) dn.variables = dn.variables.replace(/ = None$/gm, ' = 0');
    // Tên biến của học sinh → tên trong Python, cho bảng theo dõi biến (theo-doi-bien.js)
    let thamSo = {}, ws = blockly.workspace;
    ws.getAllBlocks(false).forEach((b) => { if (/^procedures_def/.test(b.type)) b.getVars().forEach((t) => { thamSo[t] = true; }); });
    sra.bienPython = ws.getVariableMap().getAllVariables().filter((v) => !thamSo[v.getName()])
      .map((v) => ({ ten: v.getName(), py: this.nameDB_.getName(v.getId(), Blockly.VARIABLE_CATEGORY_NAME || 'VARIABLE') }));
    return ketGoc.apply(this, arguments);
  };

  // "thoát khỏi vòng lặp" dùng được trong "lặp mãi"
  let vongLap = Blockly.libraryBlocks && Blockly.libraryBlocks.loops && Blockly.libraryBlocks.loops.loopTypes;
  if (vongLap) vongLap.add('sra_lap_mai');

  // ==========================================================================
  // 3. Bảng khối
  // ==========================================================================
  let coBanGoc = sra.toolboxCoBan;
  sra.toolboxCoBan = function(tatCa) {
    let toolbox = coBanGoc.apply(sra, arguments);
    let nhom = toolbox.querySelector('[id="sraDongCo"]');
    if (nhom && (tatCa || dsNamCham().length)) {
      let bo = (sra.locCoBan || {}).blocks || [];
      let doc = (new DOMParser()).parseFromString('<xml>' + ['HUT', 'TAT'].map((v) => '<block type="sra_nam_cham"><field name="CONG">' + (dsNamCham()[0] || 'C') + '</field><field name="VIEC">' + v + '</field></block>').join('') + '</xml>', 'text/xml');
      if (!bo.includes('sra_nam_cham')) Array.from(doc.documentElement.children).forEach((b) => nhom.appendChild(toolbox.ownerDocument.importNode(b, true)));
    }
    return toolbox;
  };

  // Nhóm của bảng Cơ bản → nhóm của bảng Nâng cao
  const GHEP = { sraChuyenDong: 'Motion', sraDongCo: 'Motor', sraButVe: 'Pen', sraAmThanh: 'Sound', sraCamBien: 'Sensors' };
  // Khối đã có sẵn ở nhóm khác của bảng Nâng cao
  const DA_CO = { Motor: ['sra_dung', 'sra_dat_toc_do', 'sleep'], Sound: ['beep'] };
  // Khối GEARS chỉ hiện khi xe đang gắn thiết bị
  const CAN_CO = { gps_sensor: 'GPSSensor', camera_capture_image: 'CameraSensor', camera_get_rgb: 'CameraSensor', camera_get_hsv: 'CameraSensor', camera_find_blobs: 'CameraSensor', lidar_sensor: 'LidarSensor' };
  let bangGoc = null;      // bảng khối như trong toolbox.xml, trước khi ghép

  sra.chinhToolboxNangCao = function(toolboxXml) {
    let cu = toolboxXml.getElementById('toolbox');
    if (!cu) return;
    if (!bangGoc) bangGoc = cu.cloneNode(true);
    let toolbox = toolboxXml.importNode(bangGoc, true);
    toolbox.querySelectorAll('category').forEach(function(c) {
      let nhom = sra.NHOM_DANH_MUC[c.getAttribute('id')];
      if (nhom) c.setAttribute('colour', sra.MAU[nhom][0]);
    });
    if (LANG == 'vi') toolbox.querySelectorAll('field[name="TEXT"]').forEach((f) => { if (f.textContent == 'Hello world') f.textContent = 'Xin chào'; });

    let loc = sra.locCoBan, khoa = sra.khoaToolbox, coBan;
    sra.locCoBan = null;                  // bộ lọc của bài chỉ áp dụng cho bảng Cơ bản
    try { coBan = sra.toolboxCoBan(false); } finally { sra.locCoBan = loc; sra.khoaToolbox = khoa; }
    for (let id in GHEP) {
      let nhom = toolbox.querySelector('category[id="' + GHEP[id] + '"]'), dau = nhom.firstElementChild, daCo = {};
      coBan.querySelectorAll('[id="' + id + '"] > block').forEach(function(b) {
        let loai = b.getAttribute('type');
        // "đi tới" và "đi lùi" là cùng một khối đổi ô chọn: bảng Nâng cao để một khối
        if (daCo[loai] || (DA_CO[GHEP[id]] || []).includes(loai)) return;
        daCo[loai] = true;
        nhom.insertBefore(toolboxXml.importNode(b, true), dau);
      });
    }
    let thieu = false;
    for (let loai in CAN_CO) {
      if (dsCongCamBien(CAN_CO[loai]).length) continue;
      thieu = true;
      // chuyển sang nhóm ẩn, để mục "Khối cần dùng" và bộ lọc vẫn tìm thấy
      let b = toolbox.querySelector('category[id="Sensors"] > block[type="' + loai + '"]');
      if (b) toolbox.querySelector('category[id="KhoiCu"]').appendChild(b);
    }
    let nhan = toolboxXml.createElementNS(toolbox.namespaceURI, 'label');
    nhan.setAttribute('text', sraT('Gắn thêm thiết bị ở Robot → Lắp ráp xe', 'Mount more devices in Robot → Build car'));
    let nhan2 = nhan.cloneNode(true);
    nhan2.setAttribute('text', sraT('thì khối của thiết bị đó hiện ra ở đây.', 'and their blocks will appear here.'));
    ['Motor'].concat(thieu ? ['Sensors'] : []).forEach(function(id) {
      let nhom = toolbox.querySelector('category[id="' + id + '"]');
      nhom.appendChild(nhan.cloneNode(true)); nhom.appendChild(nhan2.cloneNode(true));
    });
    // Ô tìm khối: blockly.js gỡ nó khỏi bảng gốc sau khi nạp, ganOTimKhoi thêm lại lúc hiện bảng
    if (!cu.querySelector(':scope > search')) toolbox.querySelectorAll(':scope > search').forEach((s) => s.remove());
    cu.replaceChildren(...Array.from(toolbox.childNodes));
  };

  // Đổi bảng khối mà vẫn giữ ô tìm khối ở bảng Nâng cao. blockly.js chỉ nạp ô này
  // một lần vì hai vùng làm việc không thể cùng có nó; đổi bảng trên một vùng thì ô cũ tự gỡ trước.
  function ganOTimKhoi(ws) {
    let doiGoc = ws.updateToolbox;
    ws.updateToolbox = function(bang) {
      if (bang && bang.querySelector && bang.querySelector('category[id="Motion"]') && !bang.querySelector('search')) {
        bang = bang.cloneNode(true);
        let tim = bang.ownerDocument.createElementNS(bang.namespaceURI, 'search');
        tim.setAttribute('name', 'Search');
        bang.appendChild(tim);
      }
      return doiGoc.call(ws, bang);
    };
  }

  // Bộ lọc khối qua đường dẫn (filterBlocksJSON) phải còn nguyên sau khi bảng được dựng lại
  let locGoc = blockly.loadToolboxFilter, locNangCao = null;
  blockly.loadToolboxFilter = function(filter) {
    if (!sra.laCoBan() || !(filter && filter.deny && !filter.allow)) locNangCao = filter;
    return locGoc.apply(blockly, arguments);
  };

  // Đổi xe hoặc gắn, tháo thiết bị: dựng lại bảng khối và vẽ lại chữ trong khối
  function khoaXe() {
    if (typeof robot == 'undefined' || !robot || !robot.components) return '';
    return robot.components.map((c) => c.port + ':' + (c.sraLoai || c.type)).join(',') + '|' + sra.khoiBonBanh().khoa;
  }
  let khoaCu = '', lamMoiGoc = sra.lamMoiCamBien;
  sra.lamMoiCamBien = function() {
    lamMoiGoc.apply(sra, arguments);
    if (!blockly.displayedWorkspace || !blockly.toolboxXml) return;
    Blockly.Workspace.getAll().forEach(function(ws) {
      if (ws.isFlyout || !ws.getAllBlocks) return;
      ws.getAllBlocks(false).forEach(function(b) {
        capNhatNhan(b);
        b.inputList.forEach((vao) => vao.fieldRow.forEach((f) => { if (f instanceof TruongCong) f.forceRerender(); }));
      });
    });
    let khoa = khoaXe();
    if (khoa == khoaCu) return;
    khoaCu = khoa;
    sra.chinhToolboxNangCao(blockly.toolboxXml);
    if (!sra.laCoBan() && locNangCao) locGoc.call(blockly, locNangCao);
    else blockly.displayedWorkspace.updateToolbox(sra.laCoBan() ? sra.toolboxCoBan() : blockly.toolboxXml.getElementById('toolbox'));
  };

  // ==========================================================================
  // 4. Khối của tôi
  // ==========================================================================
  let dangKyGoc = blockly.registerCustomToolboxes;
  blockly.registerCustomToolboxes = function() {
    dangKyGoc.apply(blockly, arguments);
    ganOTimKhoi(blockly.displayedWorkspace);
    let goc = blockly.displayedWorkspace.getToolboxCategoryCallback('PROCEDURE2');
    blockly.displayedWorkspace.registerToolboxCategoryCallback('PROCEDURE2', function() {
      let ds = goc.apply(this, arguments);
      let loai = (...ten) => ds.filter((k) => ten.includes(k.type));
      let nhan = (vi, en) => ({ kind: 'label', text: sraT(vi, en) });
      let goiLenh = loai('procedures_callnoreturn'), goiGiaTri = loai('procedures_callreturn');
      return [nhan('Khối lệnh: ghép được vào chương trình', 'Command block: fits into the program')]
        .concat(loai('procedures_defnoreturn'), goiLenh,
          [nhan('Khối giá trị: tính ra một số để đặt vào ô trống', 'Value block: works out a value for an empty slot')],
          loai('procedures_defreturn', 'procedures_ifreturn'), goiGiaTri,
          // khối giá trị chạy như một lệnh
          goiGiaTri.map((k) => ({ kind: 'block', type: 'sra_lam', inputs: { GIA_TRI: { block: k } } })));
    });
  };

  // ==========================================================================
  // 5. Chữ của Blockly và lời báo lỗi
  // ==========================================================================
  Object.assign(sra.BLOCKLY_MSG_VI, {
    PROCEDURES_DEFNORETURN_TITLE: 'tạo khối lệnh',
    PROCEDURES_DEFRETURN_TITLE: 'tạo khối giá trị',
    PROCEDURES_DEFRETURN_PROCEDURE: 'giá_trị_mới',
    PROCEDURES_IFRETURN_WARNING: 'Khối này chỉ dùng được bên trong một khối tự tạo.',
    CONTROLS_FLOW_STATEMENTS_WARNING: 'Khối này chỉ dùng được bên trong một vòng lặp.',
    CONTROLS_FOREACH_TITLE: 'với mỗi phần tử %1 trong danh sách %2',
    LOGIC_TERNARY_CONDITION: 'nếu', LOGIC_TERNARY_IF_TRUE: 'thì lấy', LOGIC_TERNARY_IF_FALSE: 'không thì lấy',
    MATH_SINGLE_OP_ROOT: 'căn bậc hai',
    MATH_ONLIST_OPERATOR_SUM: 'tổng của danh sách', MATH_ONLIST_OPERATOR_MIN: 'số nhỏ nhất của danh sách',
    MATH_ONLIST_OPERATOR_MAX: 'số lớn nhất của danh sách', MATH_ONLIST_OPERATOR_AVERAGE: 'trung bình cộng của danh sách',
    MATH_ONLIST_OPERATOR_MEDIAN: 'trung vị của danh sách', MATH_ONLIST_OPERATOR_MODE: 'các số gặp nhiều nhất của danh sách',
    MATH_ONLIST_OPERATOR_STD_DEV: 'độ lệch chuẩn của danh sách', MATH_ONLIST_OPERATOR_RANDOM: 'một phần tử ngẫu nhiên của danh sách',
    MATH_MODULO_TITLE: 'số dư của %1 : %2',
    MATH_CONSTRAIN_TITLE: 'giữ %1 trong khoảng từ %2 đến %3',
    MATH_RANDOM_FLOAT_TITLE_RANDOM: 'số ngẫu nhiên từ 0 đến 1',
    TEXT_JOIN_TITLE_CREATEWITH: 'ghép chữ', TEXT_CREATE_JOIN_TITLE_JOIN: 'ghép chữ',
    TEXT_APPEND_TITLE: 'nối vào sau %1 chữ %2',
    TEXT_LENGTH_TITLE: 'số kí tự của %1', TEXT_ISEMPTY_TITLE: '%1 không có chữ nào',
    TEXT_INDEXOF_TITLE: 'trong chữ %1 %2 %3',
    TEXT_INDEXOF_OPERATOR_FIRST: 'vị trí đầu tiên của', TEXT_INDEXOF_OPERATOR_LAST: 'vị trí cuối cùng của',
    TEXT_CHARAT_TITLE: 'trong chữ %1 %2',
    TEXT_CHARAT_FROM_START: 'lấy kí tự số', TEXT_CHARAT_FROM_END: 'lấy kí tự đếm từ cuối, số',
    TEXT_CHARAT_FIRST: 'lấy kí tự đầu tiên', TEXT_CHARAT_LAST: 'lấy kí tự cuối cùng', TEXT_CHARAT_RANDOM: 'lấy kí tự ngẫu nhiên',
    TEXT_GET_SUBSTRING_INPUT_IN_TEXT: 'trong chữ',
    TEXT_GET_SUBSTRING_START_FROM_START: 'lấy từ kí tự số', TEXT_GET_SUBSTRING_START_FROM_END: 'lấy từ kí tự đếm từ cuối, số',
    TEXT_GET_SUBSTRING_START_FIRST: 'lấy từ kí tự đầu tiên',
    TEXT_GET_SUBSTRING_END_FROM_START: 'đến kí tự số', TEXT_GET_SUBSTRING_END_FROM_END: 'đến kí tự đếm từ cuối, số',
    TEXT_GET_SUBSTRING_END_LAST: 'đến kí tự cuối cùng',
    TEXT_TRIM_OPERATOR_BOTH: 'bỏ dấu cách ở hai đầu của', TEXT_TRIM_OPERATOR_LEFT: 'bỏ dấu cách ở đầu của', TEXT_TRIM_OPERATOR_RIGHT: 'bỏ dấu cách ở cuối của',
    TEXT_PRINT_TITLE: 'in ra khung kết quả %1',
    TEXT_PROMPT_TYPE_TEXT: 'hỏi rồi lấy chữ gõ vào, câu hỏi', TEXT_PROMPT_TYPE_NUMBER: 'hỏi rồi lấy số gõ vào, câu hỏi',
    LISTS_INLIST: 'trong danh sách', LISTS_GET_INDEX_INPUT_IN_LIST: 'trong danh sách', LISTS_SET_INDEX_INPUT_IN_LIST: 'trong danh sách',
    LISTS_INDEX_OF_INPUT_IN_LIST: 'trong danh sách', LISTS_GET_SUBLIST_INPUT_IN_LIST: 'trong danh sách',
    LISTS_LENGTH_TITLE: 'số phần tử của %1', LISTS_ISEMPTY_TITLE: '%1 không có phần tử nào',
    LISTS_REPEAT_TITLE: 'tạo danh sách gồm %1 lặp lại %2 lần',
    LISTS_INDEX_OF_FIRST: 'vị trí đầu tiên của', LISTS_INDEX_OF_LAST: 'vị trí cuối cùng của',
    LISTS_GET_INDEX_GET: 'lấy phần tử', LISTS_GET_INDEX_GET_REMOVE: 'lấy rồi xóa phần tử', LISTS_GET_INDEX_REMOVE: 'xóa phần tử',
    LISTS_GET_INDEX_FROM_START: 'số', LISTS_GET_INDEX_FROM_END: 'đếm từ cuối, số', LISTS_GET_INDEX_RANDOM: 'ngẫu nhiên',
    LISTS_SET_INDEX_SET: 'thay phần tử', LISTS_SET_INDEX_INSERT: 'thêm vào chỗ', LISTS_SET_INDEX_INPUT_TO: 'giá trị',
    LISTS_GET_SUBLIST_START_FROM_START: 'lấy từ phần tử số', LISTS_GET_SUBLIST_START_FROM_END: 'lấy từ phần tử đếm từ cuối, số', LISTS_GET_SUBLIST_START_FIRST: 'lấy từ phần tử đầu tiên',
    LISTS_GET_SUBLIST_END_FROM_START: 'đến phần tử số', LISTS_GET_SUBLIST_END_FROM_END: 'đến phần tử đếm từ cuối, số', LISTS_GET_SUBLIST_END_LAST: 'đến phần tử cuối cùng',
    LISTS_SPLIT_LIST_FROM_TEXT: 'danh sách tách từ chữ', LISTS_SPLIT_TEXT_FROM_LIST: 'chữ ghép từ danh sách', LISTS_SPLIT_WITH_DELIMITER: 'ngăn cách bởi',
  });

  sra.CHU_CUNG['Search'] = 'Tìm khối';
  const TEN_CAM_BIEN = {
    color_sensor: 'cảm biến màu', ultrasonic_sensor: 'cảm biến siêu âm', laser_sensor: 'cảm biến laze', gyro_sensor: 'cảm biến gyro',
    gps_sensor: 'GPS', touch_sensor: 'cảm biến chạm', camera_sensor: 'camera', lidar_sensor: 'lidar', pen: 'bút vẽ',
  };
  sra.LOI_PYTHON.unshift(
    [/^NameError: name '(\w+?)_in\w+' is not defined/, (m) => 'Lỗi: xe chưa gắn ' + (TEN_CAM_BIEN[m[1]] || m[1]) + '. Mở Robot → Lắp ráp xe để gắn thêm.'],
    [/^NameError: name 'motor([C-J])' is not defined/, (m) => 'Lỗi: cổng ' + m[1] + ' của xe đang trống. Mở Robot → Lắp ráp xe để gắn thiết bị, hoặc chọn cổng khác trong khối.'],
    [/^TypeError:.*does not support (indexing|item assignment)/, () => 'Lỗi: biến này chưa phải là danh sách. Hãy đặt biến bằng khối "tạo danh sách gồm…" ở đầu chương trình.'],
    [/^IndexError:/, () => 'Lỗi: danh sách (hoặc chữ) không có vị trí này. Vị trí đếm từ 0, nên danh sách 3 phần tử có vị trí 0, 1, 2.']
  );
})();
