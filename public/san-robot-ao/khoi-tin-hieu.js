/*
 * Sân Robot Ảo – khối đọc vòng bánh, ánh sáng phòng, camera và khối đèn báo.
 * Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. Phát hành theo GPL v3.
 *
 * Nạp ngay sau san-robot-ao/khoi-cam-bien-mau.js, trước blockly.init(). Tệp này chỉ bọc các hàm của
 * giao-dien.js (định nghĩa khối, bảng khối Cơ bản, sinh mã), không sửa chúng.
 *
 *   sra_vong_banh    "số vòng bánh [trái/phải] đã lăn"             → số vòng từ lúc bấm Chạy, lùi thì giảm
 *   sra_sang_phong   "độ sáng phòng (%)"                            → 0..100, mắt sáng có sẵn trên mạch chủ
 *   sra_camera_lech  "vị trí ngang của màu [xanh lá…] trong ảnh"    → −50 mép trái, 0 giữa, 50 mép phải, 100 không thấy
 *   sra_nhay_den     "sáng đèn báo … giây"                          → đèn trên nắp xe, kèm tiếng bíp
 *
 * Số đo do core/tin-hieu.js tính (SRA.docAo), Python đọc qua simPython.sraDoc.
 */
(function() {
  if (typeof sanRobotAo == 'undefined') return;

  i18n.append({
    '#sra-vong_banh#': { en: 'turns rolled by the %1 wheel', vi: 'số vòng bánh %1 đã lăn' },
    '#sra-vong_banh_tooltip#': { en: 'Wheel turns counted by the motor encoder since Run was pressed. Goes down when rolling backwards', vi: 'Bộ đếm trong động cơ đếm số vòng bánh đã quay từ lúc bấm Chạy. Lăn lùi thì số giảm' },
    '#sra-sang_phong#': { en: 'room brightness (%)', vi: 'độ sáng phòng (%)' },
    '#sra-sang_phong_tooltip#': { en: 'Light sensor built into the main board: 0 = dark, 100 = very bright', vi: 'Cảm biến ánh sáng có sẵn trên mạch chủ: 0 là tối đen, 100 là rất sáng' },
    '#sra-camera_lech#': { en: 'camera: sideways position of %1', vi: 'camera: vị trí ngang của màu %1' },
    '#sra-camera_lech_tooltip#': { en: 'Where the middle of this color is in the picture: -50 = left edge, 0 = center, 50 = right edge. 100 = not in the picture', vi: 'Chỗ chính giữa vùng màu này trong ảnh: −50 là mép trái, 0 là chính giữa, 50 là mép phải. 100 nghĩa là không thấy màu này' },
    '#sra-nhay_den#': { en: 'signal lamp on for %1 seconds', vi: 'sáng đèn báo %1 giây' },
    '#sra-nhay_den_tooltip#': { en: 'Turns on the lamp on the car (with a tone), waits, then turns it off', vi: 'Bật đèn trên nắp xe (kèm tiếng bíp), đợi đủ số giây rồi tắt' },
  });

  const MAU = [['#blk-green#', 'GREEN'], ['#blk-red#', 'RED'], ['#blk-blue#', 'BLUE'], ['#blk-yellow#', 'YELLOW']];

  let dinhNghiaGoc = sanRobotAo.dinhNghiaKhoiMoi;
  sanRobotAo.dinhNghiaKhoiMoi = function() {
    return dinhNghiaGoc.apply(sanRobotAo, arguments).concat([
      {
        type: 'sra_vong_banh', message0: '#sra-vong_banh#',
        args0: [{ type: 'field_dropdown', name: 'BANH', options: [[sraT('trái', 'left'), 'TRAI'], [sraT('phải', 'right'), 'PHAI']] }],
        output: 'Number', style: 'sra_cam_bien', tooltip: '#sra-vong_banh_tooltip#',
      },
      { type: 'sra_sang_phong', message0: '#sra-sang_phong#', output: 'Number', style: 'sra_cam_bien', tooltip: '#sra-sang_phong_tooltip#' },
      {
        type: 'sra_camera_lech', message0: '#sra-camera_lech#',
        args0: [{ type: 'field_dropdown', name: 'MAU', options: MAU }],
        output: 'Number', style: 'sra_cam_bien', tooltip: '#sra-camera_lech_tooltip#',
      },
      {
        type: 'sra_nhay_den', message0: '#sra-nhay_den#',
        args0: [{ type: 'input_value', name: 'GIAY', check: 'Number' }],
        inputsInline: true, previousStatement: null, nextStatement: null, style: 'sra_am_thanh', tooltip: '#sra-nhay_den_tooltip#',
      },
    ]);
  };

  function them(toolbox, idNhom, xml) {
    let nhom = toolbox.querySelector('[id="' + idNhom + '"]');
    if (!nhom) return;
    let doc = (new DOMParser()).parseFromString('<xml>' + xml + '</xml>', 'text/xml');
    for (let b of Array.from(doc.documentElement.children)) nhom.appendChild(toolbox.ownerDocument.importNode(b, true));
  }

  let toolboxGoc = sanRobotAo.toolboxCoBan;
  sanRobotAo.toolboxCoBan = function(tatCa) {
    let toolbox = toolboxGoc.apply(sanRobotAo, arguments);
    let coCamera = typeof robot != 'undefined' && robot && (robot.components || []).some((c) => c.type == 'CameraSensor');
    them(toolbox, 'sraCamBien', '<block type="sra_vong_banh"></block><block type="sra_sang_phong"></block>' +
      (tatCa || coCamera ? '<block type="sra_camera_lech"></block>' : ''));
    them(toolbox, 'sraAmThanh', '<block type="sra_nhay_den"><value name="GIAY"><shadow type="math_number"><field name="NUM">0.4</field></shadow></value></block>');
    return toolbox;
  };

  // Số đo đọc qua sra_doc_sang (khoi-cam-bien-mau.js) để "đi tới mãi" vẫn được con quay giữ hướng trong lúc
  // chương trình chờ, y như khi chờ cảm biến màu. SraAo đóng vai cảm biến: ev3dev đọc thuộc tính, pybricks gọi hàm.
  const doc = (ten, thamSo) => ['sra_doc_sang(SraAo(\'' + ten + '\', \'' + (thamSo || '') + '\'))', Blockly.Python.ORDER_FUNCTION_CALL];
  const MA_CHUNG =
    '# San Robot Ao: vong banh, anh sang phong, camera, den bao\n' +
    'import simPython\n' +
    'import time\n' +
    'class SraAo:\n' +
    '    def __init__(self, ten, tham_so):\n' +
    '        self.ten = ten\n' +
    '        self.tham_so = tham_so\n' +
    '    def reflection(self):\n' +
    '        time.sleep(0.001)\n' +
    '        return simPython.sraDoc(self.ten, self.tham_so)\n' +
    '    @property\n' +
    '    def reflected_light_intensity(self):\n' +
    '        return self.reflection()\n' +
    '\n' +
    'def sra_nhay_den(giay):\n' +
    '    simPython.sraDoc("den", 1)\n' +
    '    time.sleep(max(0, giay))\n' +
    '    simPython.sraDoc("den", 0)\n' +
    '\n';

  [ev3dev2_generator, pybricks_generator].forEach(function(gen) {
    Object.assign(gen.generators, {
      sra_vong_banh: (block) => doc('vongBanh', block.getFieldValue('BANH')),
      sra_sang_phong: () => doc('sangPhong'),
      sra_camera_lech: (block) => doc('cameraLech', block.getFieldValue('MAU')),
      sra_nhay_den: (block) => 'sra_nhay_den(' + (Blockly.Python.valueToCode(block, 'GIAY', Blockly.Python.ORDER_NONE) || '0') + ')\n',
    });
    let genCodeGoc = gen.genCode;
    gen.genCode = function() {
      let code = genCodeGoc.apply(gen, arguments);
      let moc = '# Here is where your code starts';
      return /\b(SraAo|sra_nhay_den)\(/.test(code) ? code.replace(moc, MA_CHUNG + moc) : code;
    };
  });
  Blockly.Python.addReservedWords('SraAo,sra_nhay_den,simPython');
})();
