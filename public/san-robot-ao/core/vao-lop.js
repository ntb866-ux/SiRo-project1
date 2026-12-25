// Sân Robot Ảo – trang vào lớp: mã lớp, biệt danh, mã PIN. Giáo viên gửi liên kết vao-lop.html?lop=<mã lớp>.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
(function() {
  const $ = function(id) { return document.getElementById(id); };

  SRATrang.dich({
    tieuDe: ['Vào lớp', 'Join your class'],
    gioiThieu: ['Bài làm của bạn được lưu ở lớp, mở máy nào cũng làm tiếp được.', 'Your work is saved to your class, so you can carry on from any computer.'],
    ve: ['← Danh sách bài', '← Lesson list'],
    ma: ['Mã lớp', 'Class code'],
    bietDanh: ['Biệt danh', 'Nickname'],
    ghiChuTen: ['Dùng tên giáo viên nhận ra bạn, đừng ghi đủ họ tên.', 'Use a name your teacher will recognize, not your full name.'],
    pin: ['Mã PIN', 'PIN'],
    ghiChuPin: ['4 đến 6 số. Lần đầu thì tự đặt.', '4 to 6 digits. Make one up the first time.'],
    vao: ['Vào lớp', 'Join'],
    luuGi: ['Lớp lưu những gì', 'What the class saves'],
    moTaLuu: ['Biệt danh, số sao, số lần chạy, câu hỏi củng cố, chương trình và xe bạn lắp ở từng bài. Giáo viên xem được và xóa được.', 'Your nickname, stars, number of runs, quiz results, and the program and car you made for each lesson. Your teacher can see and delete them.'],
    lamBai: ['Làm bài', 'Go to lessons'],
    luuNgay: ['Lưu ngay', 'Save now'],
    roi: ['Rời máy này', 'Leave this device'],
    moTaRoi: ['Dùng máy chung thì bấm "Rời máy này" khi xong: bài của bạn được xóa khỏi máy, còn bản lưu ở lớp vẫn giữ nguyên.', 'On a shared computer, press "Leave this device" when you finish: your work is removed from the computer, and the copy saved to your class stays.'],
  });

  if (!SRAMayChu.bat) {
    $('mau').innerHTML = '';
    $('mau').textContent = sraT('Web chưa nối máy chủ nên chưa vào lớp được. Bài làm vẫn lưu trên máy này.', 'This site is not connected to a server yet. Your work is still saved on this device.');
    return;
  }

  function bao(chu, loi) {
    $('bao').textContent = chu;
    $('bao').className = 'bao' + (loi ? ' loi' : '');
  }

  // nut: [[giá trị, chữ, lớp css]]. Trả về giá trị nút đã bấm, '' nếu đóng bằng Esc.
  function hoi(ten, chu, nut) {
    $('hoiTen').textContent = ten;
    $('hoiChu').textContent = chu;
    $('hoiNut').textContent = '';
    nut.forEach(function(n) {
      let b = document.createElement('button');
      b.value = n[0];
      b.textContent = n[1];
      b.className = 'nut ' + (n[2] || '');
      $('hoiNut').appendChild(b);
    });
    $('hoi').returnValue = '';
    $('hoi').showModal();
    return new Promise(function(xong) {
      $('hoi').addEventListener('close', function() { xong($('hoi').returnValue); }, { once: true });
    });
  }

  function ve() {
    let e = SRADongBo.em(), n = SRADongBo.soCho(), l = SRADongBo.loi();
    let hienMau = !e || e.het;
    $('daVao').hidden = !e;
    $('mau').hidden = !hienMau;
    if (!e) return;
    $('tenEm').textContent = e.bietDanh + ' · ' + e.lop;
    $('luuNgay').hidden = !n || !!e.het;
    let $t = $('trangThai');
    $t.className = '';
    if (e.het) {
      $t.className = 'loi';
      $t.textContent = sraT('Phiên đã hết. Vào lại bên dưới để lưu tiếp' + (n ? ', có ' + n + ' bài đang chờ.' : '.'), 'Your session has ended. Join again below to keep saving' + (n ? '; ' + n + ' lesson(s) are waiting.' : '.'));
      if (!$('bietDanh').value) $('bietDanh').value = e.bietDanh;
    } else if (n) {
      $t.textContent = (l ? l.message + ' ' : '') + sraT('Có ' + n + ' bài chờ gửi lên lớp.', n + ' lesson(s) waiting to be saved to the class.');
    } else {
      $t.textContent = l ? l.message : sraT('Mọi bài đã lưu ở lớp.', 'All your work is saved to the class.');
    }
  }

  async function vao() {
    let o = [['ma', sraT('Bạn chưa ghi mã lớp.', 'Enter the class code.')], ['bietDanh', sraT('Bạn chưa ghi biệt danh.', 'Enter a nickname.')], ['pin', sraT('Bạn chưa ghi mã PIN.', 'Enter a PIN.')]]
      .find(function(x) { return !$(x[0]).value.trim(); });
    if (o) { bao(o[1], true); $(o[0]).focus(); return; }

    let than = { ma: $('ma').value, bietDanh: $('bietDanh').value, pin: $('pin').value.trim() };
    bao(sraT('Đang vào lớp…', 'Joining…'));
    let p;
    try {
      p = await SRAMayChu.goi('POST', '/vao-lop', { than: than });
    } catch (e) {
      if (e.ma != 'chua-co-em') throw e;
      bao('');
      let ten = than.bietDanh.trim();
      if (await hoi(sraT('Lần đầu bạn vào lớp?', 'First time joining?'),
        sraT('Lớp chưa có ai tên "' + ten + '". Nếu trước đây bạn đã vào rồi thì xem lại biệt danh. Tạo mới thì nhớ mã PIN để lần sau vào lại.', 'Nobody in this class is called "' + ten + '" yet. If you have joined before, check your nickname. If you are new, remember your PIN for next time.'),
        [['tao', sraT('Tạo mới', 'I am new'), 'chinh'], ['', sraT('Xem lại biệt danh', 'Check my nickname')]]) != 'tao') { $('bietDanh').focus(); return; }
      p = await SRAMayChu.goi('POST', '/vao-lop', { than: Object.assign({ taoMoi: true }, than) });
    }

    // Bài có sẵn trên máy là của ai?
    let cu = SRADongBo.em(), giu = !!cu && cu.id == p.id;
    let soBai = Object.keys(SRA.tienDo.tatCa()).length;
    if (cu && cu.id != p.id) {
      let n = SRADongBo.soCho();
      if (n && await hoi(sraT('Bài của ' + cu.bietDanh + ' chưa lưu hết', cu.bietDanh + '\'s work is not fully saved'),
        sraT('Máy này còn ' + n + ' bài của ' + cu.bietDanh + ' chưa gửi lên lớp. Vào tiếp thì các bài đó mất.', n + ' lesson(s) by ' + cu.bietDanh + ' have not been sent to the class. If you continue, they will be lost.'),
        [['', sraT('Dừng lại', 'Stop'), 'chinh'], ['xoa', sraT('Vẫn vào', 'Join anyway'), 'nguy-hiem']]) != 'xoa') { huyPhien(p); bao(''); return; }
    } else if (!cu && soBai) {
      let tl = await hoi(sraT('Máy này có ' + soBai + ' bài đã làm', 'This device has work on ' + soBai + ' lesson(s)'),
        sraT('Những bài đó là của bạn thì gửi lên lớp. Của người khác thì xóa khỏi máy để không lẫn vào bài của bạn.', 'If that work is yours, send it to the class. If it is someone else\'s, remove it so it does not mix with yours.'),
        [['giu', sraT('Của tôi, gửi lên lớp', 'Mine, send it'), 'chinh'], ['xoa', sraT('Của người khác, xóa', 'Not mine, remove it'), 'nguy-hiem']]);
      if (!tl) { huyPhien(p); bao(''); return; }
      giu = tl == 'giu';
    }

    if (!SRADongBo.vao(p, giu)) { bao(sraT('Trình duyệt chặn lưu dữ liệu nên không vào lớp được. Thử tắt chế độ ẩn danh.', 'Your browser blocks saving data, so you cannot join. Try leaving private mode.'), true); return; }
    bao(sraT('Đang lấy bài làm của bạn…', 'Getting your work…'));
    await SRADongBo.lay();
    await SRADongBo.gui();
    location.href = 'index.html';
  }
  function huyPhien(p) { SRAMayChu.goi('POST', '/roi', { token: p.token }).catch(function() {}); }

  $('mau').addEventListener('submit', function(ev) {
    ev.preventDefault();
    if ($('nutVao').disabled) return;
    $('nutVao').disabled = true;
    vao().catch(function(e) { bao(e.message, true); }).finally(function() { $('nutVao').disabled = false; ve(); });
  });

  $('luuNgay').addEventListener('click', function() { SRADongBo.gui().catch(function() {}); });

  $('roi').addEventListener('click', async function() {
    let e = SRADongBo.em();
    this.disabled = true;
    try { if (!e.het) await SRADongBo.gui(); } catch (l) {}
    this.disabled = false;
    let n = SRADongBo.soCho();
    if (n && await hoi(sraT('Còn ' + n + ' bài chưa lưu ở lớp', n + ' lesson(s) not saved to the class'),
      sraT('Rời máy bây giờ thì các bài này mất. Kiểm tra mạng, đợi một lúc rồi thử lại.', 'If you leave now, they will be lost. Check the connection, wait a moment and try again.'),
      [['', sraT('Ở lại', 'Stay'), 'chinh'], ['xoa', sraT('Vẫn rời, bỏ các bài này', 'Leave and lose them'), 'nguy-hiem']]) != 'xoa') return;
    SRADongBo.roi();
    $('mau').reset();
    ve();
    bao(sraT('Đã rời máy. Bạn khác có thể vào lớp.', 'You have left this device. Someone else can join now.'));
  });

  $('ma').value = new URLSearchParams(location.search).get('lop') || '';
  SRADongBo.nghe(ve);
  ve();
  if (SRADongBo.em()) SRADongBo.lay().catch(function() {});
  else $($('ma').value ? 'bietDanh' : 'ma').focus();
})();
