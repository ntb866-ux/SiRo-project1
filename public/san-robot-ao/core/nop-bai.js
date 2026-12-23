// Sân Robot Ảo – trang nộp kết quả: học sinh ghi tên, lớp rồi tải tệp hoặc chép mã để gửi giáo viên.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
// Trang không gửi gì lên mạng. Tên và lớp được nhớ trên máy để lần sau khỏi gõ lại.
(function() {
  const KHOA = 'sanRobotAo.hocSinh.v1';
  const $ = function(id) { return document.getElementById(id); };

  SRATrang.dich({
    tieuDe: ['Nộp kết quả', 'Submit results'],
    gioiThieu: ['Tải kết quả của bạn về rồi gửi cho giáo viên.', 'Save your results, then send them to your teacher.'],
    ve: ['← Danh sách bài', '← Lesson list'],
    ten: ['Họ và tên', 'Full name'],
    ghiChuTen: ['Lần nào cũng ghi giống nhau. Lớp có bạn trùng tên thì thêm số thứ tự vào sau tên.', 'Write it the same way every time. If a classmate has the same name, add your roll number after it.'],
    lop: ['Lớp', 'Class'],
    ketQua: ['Kết quả trên máy này', 'Results on this device'],
    cachNop: ['Chọn một cách nộp', 'Choose how to submit'],
    taiTep: ['Tải tệp kết quả', 'Download results file'],
    moTaTep: ['Rồi gửi tệp này qua Zalo, email hoặc Google Classroom.', 'Then send the file by chat, email or Google Classroom.'],
    chepMa: ['Chép mã kết quả', 'Copy results code'],
    moTaMa: ['Rồi dán vào Google Form hoặc tin nhắn. Phải dán đủ cả mã.', 'Then paste it into a Google Form or a message. Paste the whole code.'],
    nhanMa: ['Mã kết quả', 'Results code'],
    nhoMay: ['Kết quả gồm mọi bài đã làm trên trình duyệt này. Nếu trước bạn có người khác dùng máy, kết quả của họ cũng nằm trong đó.', 'Results include every lesson done in this browser. If someone else used this device before you, their results are included too.'],
  });

  let tienDo = SRA.tienDo.tatCa();
  let tom = SRAKetQua.tong(tienDo, Object.keys(tienDo));

  function ve() {
    $('tomTat').innerHTML = [
      [tom.dat, sraT('bài đạt', tom.dat == 1 ? 'lesson passed' : 'lessons passed')],
      [tom.sao, sraT('sao', tom.sao == 1 ? 'star' : 'stars')],
      [tom.cau ? tom.dung + ' / ' + tom.cau : '–', sraT('câu hỏi đúng ngay lần đầu', 'questions right on the first try')],
    ].map(function(x) { return '<div class="o-so"><b>' + x[0] + '</b><span>' + x[1] + '</span></div>'; }).join('');
    if (!tom.daLam) {
      bao(sraT('Máy này chưa có kết quả nào. Làm ít nhất một bài rồi quay lại đây.', 'There are no results on this device yet. Do at least one lesson, then come back.'), true);
      $('taiTep').disabled = $('chepMa').disabled = true;
    }
  }

  function bao(chu, loi) {
    $('bao').textContent = chu;
    $('bao').className = 'bao' + (loi ? ' loi' : '');
  }

  // Gói kết quả, hoặc null (đã báo và đưa con trỏ tới ô thiếu)
  function goi() {
    let o = ['ten', 'lop'].map($).find(function(e) { return !e.value.trim(); });
    if (o) {
      bao(o.id == 'ten' ? sraT('Bạn chưa ghi họ và tên.', 'Enter your full name.') : sraT('Bạn chưa ghi lớp.', 'Enter your class.'), true);
      o.focus();
      return null;
    }
    let g = SRAKetQua.tao($('ten').value, $('lop').value, SRA.tienDo.tatCa());
    try { localStorage.setItem(KHOA, JSON.stringify({ ten: g.ten, lop: g.lop })); } catch (e) {}
    return g;
  }

  $('taiTep').addEventListener('click', function() {
    let g = goi();
    if (!g) return;
    let ten = SRATrang.tenTep([g.lop, g.ten, g.ngay.slice(0, 10)].join(' ')) + '.json';
    SRATrang.taiVe(new Blob([JSON.stringify(g, null, 1)], { type: 'application/json' }), ten);
    bao(sraT('Đã tải tệp ' + ten + '. Giờ gửi tệp này cho giáo viên.', 'Downloaded ' + ten + '. Now send this file to your teacher.'));
  });

  $('chepMa').addEventListener('click', async function() {
    let g = goi();
    if (!g) return;
    let ma = await SRAKetQua.sangMa(g);
    $('ma').value = ma;
    $('khungMa').hidden = false;
    try {
      await navigator.clipboard.writeText(ma);
      bao(sraT('Đã chép mã. Giờ dán vào chỗ giáo viên yêu cầu.', 'Code copied. Now paste it where your teacher asked.'));
    } catch (e) {
      $('ma').focus();
      $('ma').select();
      bao(sraT('Trình duyệt không cho chép tự động. Mã đã được chọn sẵn ở ô bên dưới, bạn chép bằng tay nhé.', 'Your browser blocked automatic copying. The code is selected in the box below; copy it by hand.'), true);
    }
  });

  try {
    let hs = JSON.parse(localStorage.getItem(KHOA)) || {};
    $('ten').value = hs.ten || '';
    $('lop').value = hs.lop || '';
  } catch (e) {}
  ve();
})();
