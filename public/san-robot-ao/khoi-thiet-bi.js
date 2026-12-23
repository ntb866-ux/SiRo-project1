/*
 * Sân Robot Ảo – khối cho cảm biến lửa, quạt thổi, con lăn hút vật, máng thả hộp cứu thương.
 * Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. Phát hành theo GPL v3.
 *
 * Nạp ngay sau san-robot-ao/khoi-tin-hieu.js, trước blockly.init(). Khối chỉ hiện trong bảng khối Cơ bản khi xe
 * đang gắn thiết bị tương ứng (bảng khối Nâng cao thì luôn có).
 *
 *   sra_lua       "độ mạnh ngọn lửa đo bởi [cảm biến lửa ở cổng 3]"   → 0 không thấy lửa … 100 rất gần
 *   sra_quat      "[bật/tắt] quạt thổi"
 *   sra_con_lan   "con lăn [hút vật vào / đẩy vật ra / đứng yên]"
 *   sra_tha_hop   "thả … hộp cứu thương"                               → đợi thả xong mới chạy khối kế tiếp
 *
 * Phần giả lập ở san-robot-ao/xe/thiet-bi-them.js (SRAThietBiThem.doc), Python gọi qua simPython.sraDoc.
 */
(function() {
  if (typeof sanRobotAo == 'undefined') return;

  i18n.append({
    '#sra-lua#': { en: 'flame level (0–100) read by %1', vi: 'độ mạnh ngọn lửa (0–100) đo bởi %1' },
    '#sra-lua_tooltip#': { en: 'Infrared light from a flame in front of the sensor. 0 = no flame. Twice as close gives four times the level; 100 at about 20 cm', vi: 'Ánh sáng hồng ngoại từ ngọn lửa phía trước cảm biến. 0 là không thấy lửa. Lại gần gấp đôi thì số tăng gấp bốn; cách khoảng 20 cm thì được 100' },
    '#sra-quat#': { en: 'turn %1 the blower fan', vi: '%1 quạt thổi' },
    '#sra-quat_tooltip#': { en: 'The fan blows ahead of the car. The wind gets weaker with distance, so come close to blow out a flame', vi: 'Quạt thổi gió về phía trước xe. Càng xa gió càng yếu nên phải lại gần mới thổi tắt được lửa' },
    '#sra-con_lan#': { en: 'intake rollers: %1', vi: 'con lăn: %1' },
    '#sra-con_lan_tooltip#': { en: 'Two soft rollers spin in opposite directions and pull an object in by friction. When they stop, they keep holding it', vi: 'Hai con lăn mềm quay ngược chiều nhau, dùng ma sát kéo vật vào. Khi đứng yên, hai con lăn vẫn kẹp giữ vật' },
    '#sra-tha_hop#': { en: 'drop %1 rescue kits', vi: 'thả %1 hộp cứu thương' },
    '#sra-tha_hop_tooltip#': { en: 'Drops kits from the dispenser onto the field, one after another. The dispenser holds 4 kits', vi: 'Thả từng hộp từ máng xuống sân. Máng chứa 4 hộp' },
  });

  let dinhNghiaGoc = sanRobotAo.dinhNghiaKhoiMoi;
  sanRobotAo.dinhNghiaKhoiMoi = function() {
    const lenh = { inputsInline: true, previousStatement: null, nextStatement: null, style: 'sra_dong_co' };
    return dinhNghiaGoc.apply(sanRobotAo, arguments).concat([
      { type: 'sra_lua', message0: '#sra-lua#', args0: [{ type: 'field_cam_bien', name: 'CONG', nhom: 'lua' }], output: 'Number', style: 'sra_cam_bien', tooltip: '#sra-lua_tooltip#' },
      Object.assign({ type: 'sra_quat', message0: '#sra-quat#', tooltip: '#sra-quat_tooltip#',
        args0: [{ type: 'field_dropdown', name: 'VIEC', options: [[sraT('bật', 'on'), 'BAT'], [sraT('tắt', 'off'), 'TAT']] }] }, lenh),
      Object.assign({ type: 'sra_con_lan', message0: '#sra-con_lan#', tooltip: '#sra-con_lan_tooltip#',
        args0: [{ type: 'field_dropdown', name: 'VIEC', options: [[sraT('hút vật vào', 'pull in'), 'VAO'], [sraT('đẩy vật ra', 'push out'), 'RA'], [sraT('đứng yên', 'stop'), 'DUNG']] }] }, lenh),
      Object.assign({ type: 'sra_tha_hop', message0: '#sra-tha_hop#', tooltip: '#sra-tha_hop_tooltip#', args0: [{ type: 'input_value', name: 'SO', check: 'Number' }] }, lenh),
    ]);
  };

  function them(toolbox, idNhom, xml) {
    let nhom = xml && toolbox.querySelector('[id="' + idNhom + '"]');
    if (!nhom) return;
    let doc = (new DOMParser()).parseFromString('<xml>' + xml + '</xml>', 'text/xml');
    for (let b of Array.from(doc.documentElement.children)) nhom.appendChild(toolbox.ownerDocument.importNode(b, true));
  }

  let toolboxGoc = sanRobotAo.toolboxCoBan;
  sanRobotAo.toolboxCoBan = function(tatCa) {
    let toolbox = toolboxGoc.apply(sanRobotAo, arguments);
    let co = (loai) => tatCa || (typeof robot != 'undefined' && robot && (robot.components || []).some((c) => c.sraLoai == loai));
    them(toolbox, 'sraCamBien', co('lua') ? '<block type="sra_lua"></block>' : '');
    them(toolbox, 'sraDongCo',
      (co('quat') ? '<block type="sra_quat"></block><block type="sra_quat"><field name="VIEC">TAT</field></block>' : '') +
      (co('conLan') ? '<block type="sra_con_lan"></block><block type="sra_con_lan"><field name="VIEC">RA</field></block><block type="sra_con_lan"><field name="VIEC">DUNG</field></block>' : '') +
      (co('mang') ? '<block type="sra_tha_hop"><value name="SO"><shadow type="math_number"><field name="NUM">1</field></shadow></value></block>' : ''));
    return toolbox;
  };

  const MA_CHUNG =
    '# San Robot Ao: quat thoi, con lan, mang tha hop\n' +
    'import simPython\n' +
    'import time\n' +
    'def sra_lenh(ten, tham_so, thieu):\n' +
    '    if not simPython.sraDoc(ten, tham_so):\n' +
    '        raise Exception("Xe chua gan " + thieu + ". Mo bang Lap rap xe de gan them.")\n' +
    '\n' +
    'def sra_quat(cong_suat):\n' +
    '    sra_lenh("quat", cong_suat, "quat thoi")\n' +
    '\n' +
    'def sra_con_lan(cong_suat):\n' +
    '    sra_lenh("conLan", cong_suat, "con lan hut vat")\n' +
    '\n' +
    'def sra_tha_hop(so):\n' +
    '    sra_lenh("thaHop", so, "mang tha hop")\n' +
    '    while simPython.sraDoc("dangThaHop", 0):\n' +
    '        time.sleep(0.02)\n' +
    '    time.sleep(0.3)\n' +
    '\n';

  [ev3dev2_generator, pybricks_generator].forEach(function(gen) {
    Object.assign(gen.generators, {
      sra_lua: function(block) {
        let cb = sanRobotAo.camBienDaChon('lua', block.getFieldValue('CONG'));
        return [cb ? 'sra_doc_sang(SraAo(\'lua\', \'' + cb.cong + '\'))' : sanRobotAo.thieuCamBien('lua'), Blockly.Python.ORDER_FUNCTION_CALL];
      },
      sra_quat: (block) => 'sra_quat(' + (block.getFieldValue('VIEC') == 'BAT' ? 1 : 0) + ')\n',
      sra_con_lan: (block) => 'sra_con_lan(' + { VAO: 1, RA: -1, DUNG: 0 }[block.getFieldValue('VIEC')] + ')\n',
      sra_tha_hop: (block) => 'sra_tha_hop(' + (Blockly.Python.valueToCode(block, 'SO', Blockly.Python.ORDER_NONE) || '0') + ')\n',
    });
    let genCodeGoc = gen.genCode;
    gen.genCode = function() {
      let code = genCodeGoc.apply(gen, arguments);
      let moc = '# Here is where your code starts';
      return /\bsra_(quat|con_lan|tha_hop)\(/.test(code) ? code.replace(moc, MA_CHUNG + moc) : code;
    };
  });
  Blockly.Python.addReservedWords('sra_lenh,sra_quat,sra_con_lan,sra_tha_hop');
})();
