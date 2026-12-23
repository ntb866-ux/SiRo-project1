// Sân Robot Ảo – kho code mẫu cho xe lắp mô-đun (xe kéo thả cảm biến).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Mỗi bài có thể có một tệp code-mau/<mã-bài>.json: một cấu hình xe (trường sraXe, xem
// xe/README.md) và một chương trình mẫu viết gọn (xem SRACodeMau.xml bên dưới).
// Robot của bài được thay bằng xe lắp mô-đun lắp theo cấu hình của mẫu.
// Học sinh không thấy chương trình mẫu: trên khung đề bài chỉ hiện các khối cần dùng, để rời
// (khoi-can-dung.js). Mục "Dành cho giáo viên" cuối khung đề bài cần mật khẩu (khoa-code-mau.js), nhập đúng
// mới có nút "Mở code mẫu". ?xe=mau nạp sẵn chương trình mẫu vào vùng khối, cũng chỉ khi đã nhập mật khẩu.
//
// Ở chế độ xe mẫu, bài làm và kết quả lưu riêng (khoá <mã-bài>@xe), không ghi đè bài làm và
// số sao học sinh làm bằng robot của bài.
//
// Phần chuyển chương trình viết gọn ra Blockly XML không cần trình duyệt, dùng chung với
// scripts/code-mau/kiem-tra-code-mau.js.

(function(goc, tao) {
  let m = tao();
  if (typeof module == 'object' && module.exports) module.exports = m;
  else goc.SRACodeMau = m;
})(this, function() {
  'use strict';

  // ---------- Chương trình viết gọn → Blockly XML ----------
  // Lệnh:
  //   ['di', cm] ['lui', cm] ['phai', độ] ['trai', độ]           đi/quay đúng quãng (có con quay sửa)
  //   ['chay'] ['chayLui'] ['xoay', 'PHAI'|'TRAI'] ['dung']       đi/quay mãi, dừng
  //   ['toc', %] ['banh', trái %, phải %] ['quayBanh', trái, phải, 'VONG'|'DO']
  //   ['nghi', giây] ['cho', đk] ['bip'] ['but'] ['nhacBut'] ['goc0']
  //   Xe mecanum: ['ngang', 'PHAI'|'TRAI', cm] đi ngang, ['huong', góc, cm] đi theo hướng (0 tới, 90 phải),
  //   ['chayNgang', 'PHAI'|'TRAI'] đi ngang mãi, ['bonBanh', A %, B %, C %, D %] chạy 4 bánh
  //   ['lap', n, [...]] ['lapMai', [...]] ['lapDen', đk, [...]] ['neu', đk, [...], [...không thì]]
  //   ['datBien', tên, giá trị] ['tangBien', tên, giá trị]
  //   ['dinhNghia', tên, [...], [tham số]] khối tự tạo (viết ở mức ngoài cùng, chỗ nào cũng được), ['goi', tên, giá trị, …] gọi nó.
  //   Tham số dùng trong khối như một biến: ['bien', tên tham số]
  //   ['dongHo0'] đặt lại đồng hồ, ['dsMoi', tên] danh sách trống, ['dsThem', tên, giá trị] thêm vào cuối, ['moi', biến, tên danh sách, [...]] lặp qua từng mục
  //   ['dongCo', cổng, %] chạy động cơ ở cổng (bật nam châm), ['dongCoToi', cổng, %, độ] quay tới góc, ['dungDongCo', cổng]
  //   ['dsChen', tên, giá trị] chèn vào đầu danh sách, ['dsLap', tên, số mục, giá trị] danh sách gồm nhiều mục giống nhau,
  //   ['dsDat', tên, vị trí, giá trị] thay mục ở vị trí đó (mục đầu tiên là số 0)
  //   ['nhayDen', giây] sáng đèn báo trên xe đúng chừng đó giây rồi tắt
  //   ['quat', 1|0] bật, tắt quạt thổi, ['conLan', 'VAO'|'RA'|'DUNG'] con lăn hút vật, ['thaHop', số hộp] máng thả hộp cứu thương
  // Giá trị: số, ['lua'] độ mạnh ngọn lửa, ['vongBanh', 'TRAI'|'PHAI'] số vòng bánh đã lăn, ['sangPhong'] độ sáng phòng (%), ['camera', 'GREEN'|…] vị trí ngang của màu trong ảnh, ['ngauNhien', từ, đến] số nguyên ngẫu nhiên, ['dsLay', tên, vị trí] mục của danh sách, ['kc'] khoảng cách siêu âm, ['cham'] đang chạm, ['nut'] nút trên xe đang được bấm, ['goc'] góc quay,
  //   ['sang', 'GIUA'|'TRAI'|'PHAI'] độ sáng phản xạ, ['mau', vị trí, 'BLACK'|…] thấy màu,
  //   ['dh'] đồng hồ (giây), ['bien', tên], ['<'|'>'|'=', a, b], ['+'|'-'|'*'|'/', a, b], ['va'|'hoac', a, b], ['khong', a]
  function xml(ds) {
    let bien = {};
    const idBien = (ten) => bien[ten] = bien[ten] || 'sraBien' + Object.keys(bien).length;
    const an = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const vBien = (ten) => '<field name="VAR" id="' + idBien(ten) + '">' + an(ten) + '</field>';

    // Ghi sẵn cổng của cảm biến mà khối sẽ đọc (cảm biến gắn sau cùng của loại đó), để khối trong code
    // mẫu hiện rõ "cảm biến … ở cổng …". Robot chưa nạp thì để trống: khối tự lấy cảm biến khi mở.
    function truongCong(nhom) {
      let cb = (typeof sanRobotAo != 'undefined' && sanRobotAo.camBienDaChon) ? sanRobotAo.camBienDaChon(nhom, null) : null;
      return cb ? '<field name="CONG">' + cb.cong + '</field>' : '';
    }

    function giaTri(v) {
      if (typeof v == 'number') return '<shadow type="math_number"><field name="NUM">' + v + '</field></shadow>';
      return khoiGiaTri(v);
    }
    function vao(ten, v) { return '<value name="' + ten + '">' + giaTri(v) + '</value>'; }
    const SO_SANH = { '<': 'LT', '>': 'GT', '=': 'EQ', '<=': 'LTE', '>=': 'GTE', '!=': 'NEQ' };
    const PHEP = { '+': 'ADD', '-': 'MINUS', '*': 'MULTIPLY', '/': 'DIVIDE' };
    function khoiGiaTri(v) {
      if (!Array.isArray(v)) throw new Error('giá trị lạ: ' + JSON.stringify(v));
      switch (v[0]) {
        case 'kc': return '<block type="sra_khoang_cach">' + truongCong('khoangCach') + '</block>';
        case 'cham': return '<block type="sra_dang_cham">' + truongCong('cham') + '</block>';
        case 'nut': return '<block type="sra_nut_bam"></block>';
        case 'goc': return '<block type="sra_goc_quay">' + truongCong('gyro') + '</block>';
        case 'sang': return '<block type="sra_do_sang"><field name="CAM_BIEN">' + (v[1] || 'GIUA') + '</field></block>';
        case 'mau': return '<block type="sra_mau_thay"><field name="CAM_BIEN">' + (v[1] || 'GIUA') + '</field><field name="color">' + v[2] + '</field></block>';
        case 'lua': return '<block type="sra_lua">' + truongCong('lua') + '</block>';
        case 'dh': return '<block type="sra_dong_ho"></block>';
        case 'vongBanh': return '<block type="sra_vong_banh"><field name="BANH">' + v[1] + '</field></block>';
        case 'sangPhong': return '<block type="sra_sang_phong"></block>';
        case 'camera': return '<block type="sra_camera_lech"><field name="MAU">' + v[1] + '</field></block>';
        case 'ngauNhien': return '<block type="math_random_int">' + vao('FROM', v[1]) + vao('TO', v[2]) + '</block>';
        case 'dsLay': return '<block type="lists_getIndex"><mutation statement="false" at="true"></mutation><field name="MODE">GET</field><field name="WHERE">FROM_START</field>' +
          '<value name="VALUE"><block type="variables_get">' + vBien(v[1]) + '</block></value>' + vao('AT', v[2]) + '</block>';
        case 'bien': return '<block type="variables_get">' + vBien(v[1]) + '</block>';
        case 'va': case 'hoac':
          return '<block type="logic_operation"><field name="OP">' + (v[0] == 'va' ? 'AND' : 'OR') + '</field>' +
            '<value name="A">' + khoiGiaTri(v[1]) + '</value><value name="B">' + khoiGiaTri(v[2]) + '</value></block>';
        case 'khong': return '<block type="logic_negate"><value name="BOOL">' + khoiGiaTri(v[1]) + '</value></block>';
      }
      if (SO_SANH[v[0]]) return '<block type="logic_compare"><field name="OP">' + SO_SANH[v[0]] + '</field>' + vao('A', v[1]) + vao('B', v[2]) + '</block>';
      if (PHEP[v[0]]) return '<block type="math_arithmetic"><field name="OP">' + PHEP[v[0]] + '</field>' + vao('A', v[1]) + vao('B', v[2]) + '</block>';
      throw new Error('giá trị lạ: ' + v[0]);
    }
    const thamSo = (ten) => ((ds || []).find((l) => l[0] == 'dinhNghia' && l[1] == ten) || [])[3] || [];
    // Mở thẻ khối (chưa đóng: chuoi() đóng sau khi gắn khối kế tiếp)
    function khoi(l) {
      switch (l[0]) {
        case 'di': return '<block type="sra_di"><field name="HUONG">TOI</field>' + vao('CM', l[1]);
        case 'lui': return '<block type="sra_di"><field name="HUONG">LUI</field>' + vao('CM', l[1]);
        case 'phai': return '<block type="sra_quay"><field name="HUONG">PHAI</field>' + vao('DO', l[1]);
        case 'trai': return '<block type="sra_quay"><field name="HUONG">TRAI</field>' + vao('DO', l[1]);
        case 'chay': return '<block type="sra_chay"><field name="HUONG">TOI</field>';
        case 'chayLui': return '<block type="sra_chay"><field name="HUONG">LUI</field>';
        case 'xoay': return '<block type="sra_xoay"><field name="HUONG">' + (l[1] || 'PHAI') + '</field>';
        case 'dung': return '<block type="sra_dung">';
        case 'toc': return '<block type="sra_dat_toc_do">' + vao('TOC_DO', l[1]);
        case 'banh': return '<block type="sra_chay_banh">' + vao('TRAI', l[1]) + vao('PHAI', l[2]);
        case 'quayBanh': return '<block type="sra_quay_banh"><field name="DON_VI">' + (l[3] || 'VONG') + '</field>' + vao('TRAI', l[1]) + vao('PHAI', l[2]);
        case 'ngang': return '<block type="sra_di_ngang"><field name="HUONG">' + (l[1] || 'PHAI') + '</field>' + vao('CM', l[2]);
        case 'huong': return '<block type="sra_di_huong">' + vao('GOC', l[1]) + vao('CM', l[2]);
        case 'chayNgang': return '<block type="sra_chay_ngang"><field name="HUONG">' + (l[1] || 'PHAI') + '</field>';
        case 'bonBanh': return '<block type="sra_chay_4_banh">' + vao('A', l[1]) + vao('B', l[2]) + vao('C', l[3]) + vao('D', l[4]);
        case 'nghi': return '<block type="sleep"><field name="units">SECONDS</field>' + vao('seconds', l[1]);
        case 'cho': return '<block type="wait_until"><value name="value">' + khoiGiaTri(l[1]) + '</value>';
        case 'bip': return '<block type="beep"><field name="block">BLOCK</field>';
        case 'nhayDen': return '<block type="sra_nhay_den">' + vao('GIAY', l[1]);
        case 'quat': return '<block type="sra_quat"><field name="VIEC">' + (l[1] ? 'BAT' : 'TAT') + '</field>';
        case 'conLan': return '<block type="sra_con_lan"><field name="VIEC">' + l[1] + '</field>';     // VAO, RA, DUNG
        case 'thaHop': return '<block type="sra_tha_hop">' + vao('SO', l[1]);
        case 'but': return '<block type="sra_ha_but">';
        case 'nhacBut': return '<block type="sra_nhac_but">';
        case 'goc0': return '<block type="sra_dat_lai_goc">' + truongCong('gyro');
        case 'lap': return '<block type="controls_repeat_ext">' + vao('TIMES', l[1]) + '<statement name="DO">' + chuoi(l[2]) + '</statement>';
        case 'lapMai': return '<block type="sra_lap_mai"><statement name="DO">' + chuoi(l[1]) + '</statement>';
        case 'lapDen': return '<block type="controls_whileUntil"><field name="MODE">UNTIL</field><value name="BOOL">' + khoiGiaTri(l[1]) + '</value><statement name="DO">' + chuoi(l[2]) + '</statement>';
        case 'neu': return '<block type="controls_if">' + (l[3] ? '<mutation else="1"></mutation>' : '') +
          '<value name="IF0">' + khoiGiaTri(l[1]) + '</value><statement name="DO0">' + chuoi(l[2]) + '</statement>' +
          (l[3] ? '<statement name="ELSE">' + chuoi(l[3]) + '</statement>' : '');
        case 'datBien': return '<block type="variables_set">' + vBien(l[1]) + vao('VALUE', l[2]);
        case 'goi': return '<block type="procedures_callnoreturn"><mutation name="' + an(l[1]) + '">' + thamSo(l[1]).map((t) => '<arg name="' + an(t) + '"></arg>').join('') + '</mutation>' +
          l.slice(2).map((v, i) => vao('ARG' + i, v)).join('');
        case 'dongHo0': return '<block type="sra_dat_lai_dong_ho">';
        case 'dsMoi': return '<block type="variables_set">' + vBien(l[1]) + '<value name="VALUE"><block type="lists_create_with"><mutation items="0"></mutation></block></value>';
        case 'dsThem': return '<block type="lists_setIndex"><mutation at="false"></mutation><field name="MODE">INSERT</field><field name="WHERE">LAST</field>' +
          '<value name="LIST"><block type="variables_get">' + vBien(l[1]) + '</block></value>' + vao('TO', l[2]);
        case 'dsChen': return '<block type="lists_setIndex"><mutation at="false"></mutation><field name="MODE">INSERT</field><field name="WHERE">FIRST</field>' +
          '<value name="LIST"><block type="variables_get">' + vBien(l[1]) + '</block></value>' + vao('TO', l[2]);
        case 'dsLap': return '<block type="variables_set">' + vBien(l[1]) + '<value name="VALUE"><block type="lists_repeat">' + vao('ITEM', l[3]) + vao('NUM', l[2]) + '</block></value>';
        case 'dsDat': return '<block type="lists_setIndex"><mutation at="true"></mutation><field name="MODE">SET</field><field name="WHERE">FROM_START</field>' +
          '<value name="LIST"><block type="variables_get">' + vBien(l[1]) + '</block></value>' + vao('AT', l[2]) + vao('TO', l[3]);
        case 'moi': return '<block type="controls_forEach">' + vBien(l[1]) + '<value name="LIST"><block type="variables_get">' + vBien(l[2]) + '</block></value><statement name="DO">' + chuoi(l[3]) + '</statement>';
        case 'dongCo': return '<block type="run_motor"><field name="port">' + l[1] + '</field><field name="unit">PERCENT</field>' + vao('speed', l[2]);
        case 'dongCoToi': return '<block type="run_motor_to"><field name="port">' + l[1] + '</field><field name="unit">PERCENT</field><field name="block">BLOCK</field>' + vao('speed', l[2]) + vao('degrees', l[3]);
        case 'dungDongCo': return '<block type="stop_motor"><field name="port">' + l[1] + '</field><field name="stop_action">BRAKE</field>';
        case 'tangBien': return '<block type="math_change">' + vBien(l[1]) + vao('DELTA', l[2]);
      }
      throw new Error('lệnh lạ: ' + l[0]);
    }
    function chuoi(ds) {
      if (!ds || !ds.length) return '';
      return khoi(ds[0]) + (ds.length > 1 ? '<next>' + chuoi(ds.slice(1)) + '</next>' : '') + '</block>';
    }
    let than = chuoi((ds || []).filter((l) => l[0] != 'dinhNghia'));
    let khoiRieng = (ds || []).filter((l) => l[0] == 'dinhNghia').map((l, i) =>
      '<block type="procedures_defnoreturn" x="420" y="' + (40 + 320 * i) + '">' +
      (l[3] ? '<mutation>' + l[3].map((t) => '<arg name="' + an(t) + '" varid="' + idBien(t) + '"></arg>').join('') + '</mutation>' : '') + '<field name="NAME">' + an(l[1]) + '</field>' +
      '<statement name="STACK">' + chuoi(l[2]) + '</statement></block>').join('');
    let dsBien = Object.keys(bien).map((t) => '<variable id="' + bien[t] + '">' + an(t) + '</variable>').join('');
    return '<xml xmlns="https://developers.google.com/blockly/xml">' + (dsBien ? '<variables>' + dsBien + '</variables>' : '') + khoiRieng +
      '<block type="when_started" x="60" y="40" deletable="false"><data>Main</data>' + (than ? '<next>' + than + '</next>' : '') + '</block>' + '</xml>';
  }

  // Số khối của chương trình viết gọn (không tính khối "khi bắt đầu" và ô số), để giáo viên đối chiếu
  function demKhoi(ds) {
    let n = 0;
    function gt(v) { if (Array.isArray(v)) { n++; v.slice(1).forEach(gt); } }
    function lenh(l) {
      if (l[0] == 'dinhNghia') return l[2].forEach(lenh);
      n++;
      l.slice(1).forEach(function(x) {
        if (Array.isArray(x) && x.length && Array.isArray(x[0])) x.forEach(lenh);
        else if (Array.isArray(x) && x.length && typeof x[0] == 'string' && x !== l) gt(x);
      });
    }
    (ds || []).forEach(lenh);
    return n;
  }

  return { xml: xml, demKhoi: demKhoi };
});

// ---------- Trong trang bài ----------
// Mọi bài chạy bằng xe lắp mô-đun (xe kiểu mBot): robot ghi trong tệp bài được thay bằng xe lắp theo
// cấu hình của tệp code mẫu.
(function() {
  if (typeof window == 'undefined' || typeof SRA == 'undefined' || !SRA.napBai) return;
  const C = window.SRACodeMau;
  const thamSo = new URLSearchParams(location.search);
  const TEP_XE = 'robots/xe-lap-rap.json';
  // Bài chưa có tệp code mẫu: xe mặc định lắp thêm bút vẽ (giống robot chuẩn cũ có đủ cảm biến và bút)
  const XE_MAC_DINH = { but: true };

  SRA.codeMau = {
    mau: null,                             // nội dung tệp code mẫu của bài (null: bài chưa có)
    dangDung: true,                        // bài chạy bằng xe lắp mô-đun (luôn đúng: robot cũ đã bỏ)
    moCodeMau: thamSo.get('xe') == 'mau' && SRA.khoaCodeMau.dangMo(),  // mở bài với chương trình mẫu trong vùng khối
    xml: function() { return SRA.codeMau.mau ? C.xml(SRA.codeMau.mau.chuongTrinh || []) : null; },
  };
  const CM = SRA.codeMau;

  function an(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  // Đang xem code mẫu thì không ghi chương trình vào bài làm, kẻo người dùng máy sau mở bài ra lại thấy
  const td = SRA.tienDo, luuMaGoc = td.luuMa, docMaGoc = td.docMa;
  let dangXemMau = false;
  td.luuMa = function() { if (!dangXemMau) return luuMaGoc.apply(td, arguments); };
  function batDauXemMau() {
    if (dangXemMau) return;
    dangXemMau = true;
    // GEARS cũng tự lưu vùng khối (trang lập trình tự do mở lại bản này): rời trang thì trả bản cũ về
    const KHOA_GEARS = 'blocklyXML';
    let cu = null;
    try { cu = localStorage.getItem(KHOA_GEARS); } catch (e) { return; }
    window.addEventListener('pagehide', function() {
      if (typeof blockly != 'undefined') blockly.unsaved = false;
      if (cu == null) localStorage.removeItem(KHOA_GEARS); else localStorage.setItem(KHOA_GEARS, cu);
    });
  }
  if (CM.moCodeMau) {
    td.docMa = function(id) {
      if (!CM.mau) return docMaGoc.call(td, id);
      batDauXemMau();
      return CM.xml();
    };
  }

  // Robot của bài → xe lắp mô-đun lắp theo cấu hình của mẫu
  // xe: cấu hình lắp khác thay cho cấu hình của mẫu
  function datXe(data, xe) {
    let mau = CM.mau || {};
    Object.assign(data, JSON.parse(JSON.stringify(mau.robotThem || {})));
    data.sraXe = JSON.parse(JSON.stringify(xe || CM.xeMau()));
    if (typeof SRALinhKien != 'undefined') {
      let banLap = SRALinhKien.lapXe(data.sraXe);
      Object.assign(data, SRALinhKien.moTaRobot(banLap, SRALinhKien.tinhXe(banLap)));
    }
    data.shortDescription = mau.tenXe || data.shortDescription;
    robot.options = data;
    let i = robotTemplates.findIndex((r) => r.name == data.name);
    if (i == -1) robotTemplates.push(JSON.parse(JSON.stringify(data))); else robotTemplates[i] = JSON.parse(JSON.stringify(data));
  }
  SRA.napRobot = function() { return SRA.docJSON(SRA.GOC + TEP_XE).then((d) => datXe(d)); };

  // Chỗ xuất phát và các vùng chấm của bài trước đây đo theo tâm quay của robot chuẩn cũ. Xe lắp
  // mô-đun có mũi dài hơn và đuôi ngắn hơn, nên mẫu có thể dời chúng (trường "lechBai", đơn vị cm):
  //   { "viTriBatDau": [dx, dy], "vung": { "tên vùng": [dx, dy] } }
  // để "mũi chạm tường", "đuôi cách xe sau 3 cm"… vẫn đúng nghĩa với xe này.
  let baiHienTaiGoc = SRA.baiHienTai;
  SRA.baiHienTai = function() {
    let bai = baiHienTaiGoc.apply(this, arguments);
    let lech = CM.mau && CM.mau.lechBai;
    if (!bai || !lech) return bai;
    let kq = Object.assign({}, bai);
    let doi = (p, d) => Object.assign({}, p, { x: (p.x || 0) + (d[0] || 0), y: (p.y || 0) + (d[1] || 0) });
    if (lech.viTriBatDau && kq.viTriBatDau) kq.viTriBatDau = doi(kq.viTriBatDau, lech.viTriBatDau);
    if (lech.vung && kq.vung) {
      kq.vung = Object.assign({}, kq.vung);
      for (let ten in lech.vung) if (kq.vung[ten]) kq.vung[ten] = doi(kq.vung[ten], lech.vung[ten]);
    }
    return kq;
  };

  function dungLai() {
    simPanel.worldOptionsSetting = SRA.dungOptionsSan(SRA.san, SRA.baiHienTai());
    return simPanel.resetSim().then(function() { SRA.datCamera(SRA.kieuCamera || 'toanSan'); });
  }
  // Cấu hình lắp của robot mẫu
  CM.xeMau = function() { return (CM.mau || {}).xe || XE_MAC_DINH; };
  // Thay xe trên sân bằng xe lắp theo cấu hình xe
  CM.lapXe = function(xe) {
    if (typeof skulpt != 'undefined' && skulpt.running) return Promise.resolve();
    if (typeof SRABangLapRap != 'undefined' && SRABangLapRap.dangMo) SRABangLapRap.dong();
    return SRA.docJSON(SRA.GOC + TEP_XE).then((d) => datXe(d, xe)).then(dungLai);
  };
  // Lắp lại robot mẫu (bỏ chỗ đã sửa trên bảng lắp ráp)
  CM.napLaiXe = function() { return CM.lapXe(CM.xeMau()); };
  // Thay cỡ bánh của xe đang dùng, giữ nguyên mọi thứ khác (bài "Bánh to, bánh nhỏ")
  CM.datBanh = function(banh) {
    return CM.lapXe(Object.assign({}, robot.sraBanLap ? robot.sraBanLap.cauHinh : CM.xeMau(), { banh: banh }));
  };
  // Nạp chương trình mẫu vào vùng khối (thay chương trình đang có)
  CM.napCodeMau = function() {
    if (!CM.mau || (typeof skulpt != 'undefined' && skulpt.running)) return;
    if (!dangXemMau) SRA.tienDo.luuMa(SRA.bai.id, blockly.getXmlText());     // giữ bài làm đang dở
    batDauXemMau();
    blockly.workspace.clear();
    blockly.loadXmlText(CM.xml());
    if (typeof filesManager != 'undefined') filesManager.modified = false;
  };
  // Nút "Mở code mẫu": lắp lại đúng xe của mẫu (cảm biến đúng chỗ, đúng cổng) rồi mới nạp chương trình,
  // để khối cảm biến trong code mẫu ghi cổng theo xe vừa lắp, không theo xe học sinh đã sửa.
  CM.napLai = function() {
    if (!CM.mau || (typeof skulpt != 'undefined' && skulpt.running)) return Promise.resolve();
    return CM.napLaiXe().then(function() { CM.napCodeMau(); });
  };

  // Mục "Khối cần dùng". doiCong: { cổng động cơ trên robot mẫu: cổng của thiết bị đó trên xe đang dùng },
  // ví dụ học sinh gắn thêm nam châm dưới gầm thì cánh tay chuyển từ cổng C sang D.
  CM.veKhoiCanDung = function(doiCong) {
    if (!CM.mau) return;
    // Vẽ hình khối bị lỗi thì bài vẫn phải mở được
    try {
      let xml = CM.xml().replace(/(<field name="port">)(\w+)(<\/field>)/g, (ca, a, cong, b) => a + ((doiCong || {})[cong] || cong) + b);
      let khoi = SRA.khoiCanDung.ve(xml);
      $('#sraKhung .sra-khoi-can-dung').remove();
      if (khoi) $('#sraKhung .sra-de').after(khoi);
    } catch (e) { console.error('[Sân Robot Ảo] Khối cần dùng:', e); }
  };

  function veMuc() {
    let mau = CM.mau;
    $('body').addClass('sra-xe-mau');
    let html = '<section class="sra-code-mau dang-dung"><h2>' + sraT('Xe của bạn', 'Your car') + '</h2><div class="sra-xe-mo-ta">';
    if (mau) {
      html += '<p><b>' + sraT('Robot mẫu: ', 'Sample robot: ') + an(mau.tenXe) + '.</b> ' + SRA.giaoDien.vanBan(mau.giaiThichXe).replace(/^<p>|<\/p>$/g, '') + '</p>';
    } else {
      html += '<p>' + sraT('Robot mẫu: xe kiểu mBot với cảm biến mặc định và bút vẽ.', 'Sample robot: mBot-style car with the default sensors and a pen.') + '</p>';
    }
    // .sra-xe-khac: phần nói về xe đã sửa hoặc tự lắp, do chon-xe.js viết
    html += '</div><div class="sra-xe-khac"></div>' +
        '<div class="sra-nut-hang">' +
          '<button type="button" class="sra-nut phu sra-mo-lap-rap">' + sraT('Lắp ráp xe', 'Build car') + '</button>' +
          '<button type="button" class="sra-nut phu sra-doi-xe">' + sraT('Đổi robot', 'Switch robot') + '</button>' +
          '<button type="button" class="sra-nut phu sra-nap-lai-mau">↺ ' + sraT('Về robot mẫu', 'Back to sample robot') + '</button>' +
        '</div>' +
      '</section>';
    let $s = $(html);
    $('#sraKhung .sra-de').after($s);
    $s.on('click', '.sra-nap-lai-mau', function() { CM.napLaiXe(); });
    if (!mau) return;

    CM.veKhoiCanDung();
    veMucGiaoVien();
  }

  // Mục cuối khung đề bài: ô mật khẩu; nhập đúng mới có code mẫu
  function veMucGiaoVien() {
    let mau = CM.mau, K = SRA.khoaCodeMau, mo = K.dangMo();
    let ruot = mo ?
      '<h3>' + sraT('Code mẫu', 'Sample code') + '</h3>' +
      (mau.giaiThichCode ? SRA.giaoDien.vanBan(mau.giaiThichCode) : '') +
      (mau.ghiChu ? '<div class="sra-nho">' + SRA.giaoDien.vanBan(mau.ghiChu) + '</div>' : '') +
      '<p class="sra-nho">' + sraT('"Mở code mẫu" lắp lại robot mẫu rồi hiện chương trình trong vùng khối. Code mẫu không ghi vào bài làm trên máy này: tải lại trang hoặc bấm "Khóa lại" thì bài làm cũ trở về.',
        '"Open sample code" rebuilds the sample robot and shows the program in the coding area. It is not saved over the work on this computer: reload the page or press "Lock again" to get that work back.') + '</p>' +
      '<div class="sra-nut-hang"><button type="button" class="sra-nut phu sra-nap-code-mau">' + sraT('Mở code mẫu', 'Open sample code') + '</button>' +
      '<button type="button" class="sra-nut phu sra-khoa-lai">' + sraT('Khóa lại', 'Lock again') + '</button></div>' :
      '<form class="sra-mat-khau"><label>' + sraT('Mật khẩu', 'Password') + ' <input type="password" autocomplete="off" required></label>' +
      '<button type="submit" class="sra-nut phu">' + sraT('Mở', 'Unlock') + '</button><p class="sra-nho" role="status"></p></form>';
    let $cu = $('#sraKhung .sra-giao-vien');
    let $gv = $('<details class="sra-giao-vien"' + (mo && $cu.length ? ' open' : '') + '><summary>' + sraT('Dành cho giáo viên', 'For teachers') + '</summary>' + ruot + '</details>');
    if ($cu.length) $cu.replaceWith($gv); else $('#sraKhung .sra-than').append($gv);
    // Mục nằm cuối khung: mở ra hoặc có thông báo thì cuộn tới cho thấy hết
    const cuon = () => $gv[0].scrollIntoView({ block: 'end' });
    $gv.on('toggle', function() { if (this.open) { cuon(); $gv.find('input').trigger('focus'); } });
    $gv.on('click', '.sra-nap-code-mau', function() { CM.napLai(); });
    $gv.on('click', '.sra-khoa-lai', function() {
      K.khoa();
      if (typeof blockly != 'undefined') blockly.unsaved = false;
      if (typeof filesManager != 'undefined') filesManager.unsaved = false;
      location.reload();
    });
    $gv.on('submit', 'form', async function(e) {
      e.preventDefault();
      let $bao = $gv.find('[role=status]'), $o = $gv.find('input'), $nut = $gv.find('button');
      if (!K.dungDuoc()) { $bao.text(sraT('Trình duyệt chỉ kiểm tra được mật khẩu khi trang mở bằng https.', 'The password can only be checked when the page is opened over https.')); return; }
      $nut.prop('disabled', true);
      let dung = await K.thu($o.val());
      $nut.prop('disabled', false);
      if (dung) { veMucGiaoVien(); $('#sraKhung .sra-nap-code-mau').trigger('focus'); return; }
      $bao.text(sraT('Mật khẩu chưa đúng.', 'Wrong password.'));
      cuon();
      $o.val('').trigger('focus');
    });
  }

  let napBaiGoc = SRA.napBai;
  SRA.napBai = async function(id) {
    try { CM.mau = await SRA.docJSON(SRA.GOC + 'code-mau/' + id + '.json'); } catch (e) { CM.mau = null; }
    await napBaiGoc.apply(this, arguments);
    veMuc();
  };
})();
