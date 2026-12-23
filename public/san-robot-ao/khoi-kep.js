/*
 * Sân Robot Ảo – khối điều khiển kẹp gắp và thanh trượt nâng theo cm.
 * Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. Phát hành theo GPL v3.
 *
 * Nạp ngay sau san-robot-ao/khoi-tin-hieu.js, trước blockly.init(). Tệp này chỉ bọc các hàm của
 * giao-dien.js (định nghĩa khối, bảng khối Cơ bản, sinh mã), không sửa chúng.
 *
 *   sra_mo_kep      "mở kẹp rộng … cm"       → khe hở giữa hai má, 0 đến 7 cm
 *   sra_khep_kep    "khép kẹp"               → khép tới khi chạm vật rồi giữ lực ép
 *   sra_nang_kep    "nâng thanh trượt tới … cm" → độ cao so với chỗ thấp nhất, 0 đến 6 cm
 *
 * Khối chỉ hiện trong nhóm Động cơ khi xe đang lắp cơ cấu tương ứng. Cổng lấy từ chiếc xe đang lắp.
 */
(function() {
  if (typeof sanRobotAo == 'undefined') return;

  i18n.append({
    '#sra-mo_kep#': { en: 'open gripper to %1 cm', vi: 'mở kẹp rộng %1 cm' },
    '#sra-mo_kep_tooltip#': { en: 'Gap between the two jaws, from 0 to 7 cm. Open it at least 1 cm wider than the object', vi: 'Khe hở giữa hai má kẹp, từ 0 đến 7 cm. Nên mở rộng hơn vật ít nhất 1 cm' },
    '#sra-khep_kep#': { en: 'close gripper', vi: 'khép kẹp' },
    '#sra-khep_kep_tooltip#': { en: 'Close until the jaws touch the object, then keep squeezing', vi: 'Khép tới khi hai má chạm vật, rồi tiếp tục ép để giữ vật' },
    '#sra-nang_kep#': { en: 'move lift to %1 cm', vi: 'nâng thanh trượt tới %1 cm' },
    '#sra-nang_kep_tooltip#': { en: 'Height above the lowest position, from 0 to 6 cm. 0 lowers it to the floor', vi: 'Độ cao so với chỗ thấp nhất, từ 0 đến 6 cm. Số 0 là hạ xuống sát sân' },
  });

  const dongCo = (loai) => typeof robot != 'undefined' && robot && (robot.sraTacDong || []).find((t) => t.sraLoai == loai);

  let dinhNghiaGoc = sanRobotAo.dinhNghiaKhoiMoi;
  sanRobotAo.dinhNghiaKhoiMoi = function() {
    const lenh = (ten, args) => ({ type: 'sra_' + ten, message0: '#sra-' + ten + '#', args0: args, inputsInline: true, previousStatement: null, nextStatement: null, style: 'sra_dong_co', tooltip: '#sra-' + ten + '_tooltip#' });
    const cm = [{ type: 'input_value', name: 'CM', check: 'Number' }];
    return dinhNghiaGoc.apply(sanRobotAo, arguments).concat([lenh('mo_kep', cm), lenh('khep_kep', []), lenh('nang_kep', cm)]);
  };

  let toolboxGoc = sanRobotAo.toolboxCoBan;
  sanRobotAo.toolboxCoBan = function(tatCa) {
    let toolbox = toolboxGoc.apply(sanRobotAo, arguments);
    let nhom = toolbox.querySelector('[id="sraDongCo"]');
    if (!nhom) return toolbox;
    const so = (n) => '<value name="CM"><shadow type="math_number"><field name="NUM">' + n + '</field></shadow></value>';
    let xml = (tatCa || dongCo('kep') ? '<block type="sra_mo_kep">' + so(5) + '</block><block type="sra_khep_kep"></block>' : '') +
      (tatCa || dongCo('truot') ? '<block type="sra_nang_kep">' + so(4) + '</block>' : '');
    let doc = (new DOMParser()).parseFromString('<xml>' + xml + '</xml>', 'text/xml');
    for (let b of Array.from(doc.documentElement.children)) nhom.appendChild(toolbox.ownerDocument.importNode(b, true));
    return toolbox;
  };

  function maChung() {
    const mot = (ten, loai, loiNhan) => {
      let d = dongCo(loai);
      return d ? '    ' + ten + ' = LargeMotor(\'' + d.port + '\')\n    ' + ten + '.on_to_position(60, max(0, min(' + Math.floor(d.gocMax) + ', cm * ' + (Math.round(d.doMoiCm * 100) / 100) + ')))\n'
        : '    raise ValueError("' + loiNhan + '")\n';
    };
    return '# San Robot Ao: kep gap va thanh truot, don vi cm\n' +
      'from ev3dev2.motor import LargeMotor\n' +
      'def sra_kep(cm):\n' + mot('m', 'kep', 'Xe chua co kep gap (Lap rap xe > Co cau cong tac > Kep gap)') +
      '\n' +
      'def sra_nang(cm):\n' + mot('m', 'truot', 'Xe chua co thanh truot (Lap rap xe > Co cau cong tac > Thanh truot)') +
      '\n';
  }

  [ev3dev2_generator, pybricks_generator].forEach(function(gen) {
    const cm = (block) => Blockly.Python.valueToCode(block, 'CM', Blockly.Python.ORDER_NONE) || '0';
    Object.assign(gen.generators, {
      sra_mo_kep: (block) => 'sra_kep(' + cm(block) + ')\n',
      sra_khep_kep: () => 'sra_kep(0)\n',
      sra_nang_kep: (block) => 'sra_nang(' + cm(block) + ')\n',
    });
    let genCodeGoc = gen.genCode;
    gen.genCode = function() {
      let code = genCodeGoc.apply(gen, arguments);
      let moc = '# Here is where your code starts';
      return /\bsra_(kep|nang)\(/.test(code) ? code.replace(moc, maChung() + moc) : code;
    };
  });
  Blockly.Python.addReservedWords('sra_kep,sra_nang');
})();
