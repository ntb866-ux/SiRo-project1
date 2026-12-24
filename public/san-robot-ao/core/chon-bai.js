// Sân Robot Ảo – trang chọn bài: đọc mục lục (core/danh-sach.js) và từng tệp bài,
// hiện các chặng, số sao đã đạt và khóa bài nếu chặng yêu cầu làm theo thứ tự.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Giáo viên mở mọi bài bị khóa bằng cách thêm ?moKhoa=1 vào địa chỉ trang.
// Hai cách xem: theo chặng (mục lục) và theo buổi học (lo-trinh/chinh.json). Gửi học sinh liên kết
// ?xem=buoi để mở thẳng các buổi; cách xem chọn lần cuối được nhớ trên máy.
// Giáo viên mở ?giaoVien=1 một lần thì mỗi buổi có thêm liên kết "Phiếu dạy" trên máy đó
// (phiếu có sẵn lời giải nên học sinh không thấy); ?giaoVien=0 để tắt.
// Lọc theo lớp, thời lượng, kĩ năng: core/loc-bai.js.

(function() {
  const moKhoaTatCa = new URLSearchParams(location.search).get('moKhoa') == '1';

  const KHOA_XEM = 'sanRobotAo.cachXem';
  let xem = new URLSearchParams(location.search).get('xem');
  if (xem != 'buoi' && xem != 'chang') {
    try { xem = localStorage.getItem(KHOA_XEM); } catch (e) {}
    if (xem != 'buoi') xem = 'chang';
  }

  const KHOA_GIAO_VIEN = 'sanRobotAo.giaoVien';
  let giaoVien = new URLSearchParams(location.search).get('giaoVien');
  try {
    if (giaoVien == '1') localStorage.setItem(KHOA_GIAO_VIEN, '1');
    else if (giaoVien == '0') localStorage.removeItem(KHOA_GIAO_VIEN);
    else giaoVien = localStorage.getItem(KHOA_GIAO_VIEN);
  } catch (e) {}
  giaoVien = giaoVien == '1';

  // Chữ cố định của trang theo ngôn ngữ (cùng khoá LANG với trang chính)
  const CHU = {
    tieuDe: ['Chọn bài', 'Choose a lesson'],
    gioiThieu: ['Chọn một bài để bắt đầu. Mỗi bài có 3 sao, tiến độ được lưu ngay trên máy này.', 'Choose a lesson to start. Each lesson has 3 stars, and your progress is saved on this device.'],
    theoChang: ['Theo chặng', 'By stage'],
    theoBuoi: ['Theo buổi học', 'By session'],
    dangTai: ['Đang tải danh sách bài…', 'Loading lessons…'],
    nopBai: ['Nộp kết quả', 'Submit results'],
    lopHoc: ['Giáo viên: tổng hợp kết quả lớp', 'Teachers: class results'],
    xoa: ['Xóa tiến độ trên máy này', 'Clear progress on this device'],
    tuDo: ['Lập trình tự do', 'Free programming'],
    chuThich: ['Tiến độ chỉ lưu trong trình duyệt này. Đổi máy, dùng chế độ ẩn danh hoặc xóa dữ liệu trình duyệt thì tiến độ sẽ mất. ' +
      'Sân Robot Ảo dựa trên <a href="https://github.com/QuirkyCort/gears" target="_blank" rel="noopener">GEARS</a> (GPL v3), không liên kết với VEX Robotics hay LEGO.',
      'Progress is saved only in this browser. Switching devices, using a private window or clearing browser data will lose it. ' +
      'Sân Robot Ảo is based on <a href="https://github.com/QuirkyCort/gears" target="_blank" rel="noopener">GEARS</a> (GPL v3) and is not affiliated with VEX Robotics or LEGO.'],
  };
  const chu = (k) => sraT(CHU[k][0], CHU[k][1]);
  const en = !sraLaTiengViet();
  document.documentElement.lang = en ? 'en' : 'vi';
  document.title = chu('tieuDe') + ' · Sân Robot Ảo';
  document.querySelectorAll('[data-chu]').forEach(function(e) {
    if (e.getAttribute('data-chu') == 'chuThich') e.innerHTML = chu('chuThich');
    else e.textContent = chu(e.getAttribute('data-chu'));
  });
  document.querySelectorAll('.ngon-ngu button').forEach(function(b) {
    let dang = b.getAttribute('data-lang') == (en ? 'en' : 'vi');
    b.classList.toggle('dang-chon', dang);
    b.setAttribute('aria-pressed', dang);
    b.addEventListener('click', function() {
      try { localStorage.setItem('LANG', b.getAttribute('data-lang')); } catch (e) {}
      location.reload();
    });
  });

  function an(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function sao(n) {
    let h = '';
    for (let i = 0; i < 3; i++) h += '<span class="sao' + (i < n ? ' dat' : '') + '">' + (i < n ? '★' : '☆') + '</span>';
    return '<span class="hang-sao" aria-label="' + sraT(n + ' trên 3 sao', n + ' of 3 stars') + '">' + h + '</span>';
  }

  function docJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(r => {
      if (!r.ok) throw new Error(url + ' (' + r.status + ')');
      return r.json();
    });
  }

  // Bài chưa có ảnh thẻ (scripts/san/chup-thumb-bai.js): dùng tạm anhBai của tệp bài, không có nữa thì để khung trống
  document.getElementById('danhSach').addEventListener('error', function(e) {
    let anh = e.target, duPhong = anh.getAttribute && anh.getAttribute('data-du-phong');
    if (anh.tagName != 'IMG') return;
    anh.removeAttribute('data-du-phong');
    if (duPhong) anh.src = duPhong;
    else anh.remove();
  }, true);

  // Nội dung thẻ của một bài: ảnh, số thứ tự, tên, sao; khoa = true thì chưa mở được
  function ruotThe(so, id, d, td, khoa) {
    let ch = td.cauHoi;
    return '<div class="khung-anh"><img src="anh-bai/' + an(id) + '.jpg" data-du-phong="' + an(d.anhBai) + '" alt="" width="480" height="270" loading="lazy">' +
      '<div class="so">' + so + '</div></div>' +
      '<div class="chu"><div class="ten">' + an(en && d.tieuDeEn || d.tieuDe) + '</div>' + SRALocBai.dongNhan(id) +
      (khoa ? '<div class="phu">🔒 ' + sraT('Đạt ít nhất 1 sao ở bài trước để mở', 'Earn at least 1 star in the previous lesson to unlock') + '</div>'
            : '<div class="phu">' + sao(td.sao || 0) + (td.soLanChay ? ' · ' + td.soLanChay + sraT(' lần chạy', td.soLanChay == 1 ? ' run' : ' runs') : '') + '</div>' +
              (ch ? '<div class="phu">' + sraT('Câu hỏi: đúng ', 'Questions: ') + ch.dung + ' / ' + ch.tong + '</div>' : '')) +
      '</div>';
  }

  function theLoi(so, id) {
    return '<div class="the loi-bai" data-bai="' + an(id) + '"><div class="so">' + so + '</div><div><b>' + an(id) + '</b><br>' + sraT('Không đọc được tệp bài.', 'Could not read the lesson file.') + '</div></div>';
  }

  function veTheoBuoi(lt, bai, tienDo) {
    let soBuoi = 0;
    let html = '<p class="mo-ta dau-lo-trinh">' + an(en && lt.moTaEn || lt.moTa) + '</p>';
    lt.chuong.forEach(function(c) {
      html += '<section class="chang"><div class="dau-chang"><h2>' + an(en && c.tenEn || c.ten) + '</h2></div>';
      c.buoi.forEach(function(b) {
        soBuoi++;
        let the = '', xong = 0, so = 0;
        let them = function(id, lamThem) {
          so++;
          let d = bai[id], td = tienDo[id] || {};
          if (!d) { the += theLoi(so, id); return; }
          if (!lamThem && td.sao) xong++;
          the += '<a class="the' + (td.sao == 3 ? ' du-sao' : '') + '" data-bai="' + an(id) + '" href="../index.html?baiTap=' + encodeURIComponent(id) + '&amp;loTrinh=1">' +
            ruotThe(so, id, d, td, false).replace('<div class="ten">', (lamThem ? '<div class="nhan-them">' + sraT('Làm thêm', 'Extra') + '</div>' : '') + '<div class="ten">') + '</a>';
        };
        b.bai.forEach(function(id) { them(id, false); });
        (b.lamThem || []).forEach(function(id) { them(id, true); });
        html += '<div class="buoi" id="buoi-' + soBuoi + '"><div class="dau-chang"><h3>' + sraT('Buổi ', 'Session ') + soBuoi + ' · ' + an(en && b.tenEn || b.ten) + '</h3>' +
          '<span class="xong-buoi">' + xong + ' / ' + b.bai.length + sraT(' bài đạt', ' passed') + '</span>' +
          (giaoVien ? '<a class="phieu-day" href="phieu-day.html?buoi=' + soBuoi + '">' + sraT('Phiếu dạy', 'Teaching sheet (Vietnamese)') + '</a>' : '') + '</div>' +
          '<p class="mo-ta">' + an(b.mucTieu) + '</p><div class="luoi">' + the + '</div></div>';
      });
      html += '</section>';
    });
    if (lt.nguon) html += '<p class="nguon">' + an(en && lt.nguon.tenEn || lt.nguon.ten) + (lt.nguon.link ? ' <a href="' + an(lt.nguon.link) + '" target="_blank" rel="noopener">' + sraT('Xem khóa gốc', 'See the original course') + '</a>' : '') + '</p>';
    return html;
  }

  function veNutXem() {
    document.querySelectorAll('#cachXem button').forEach(function(b) {
      let dang = b.getAttribute('data-xem') == xem;
      b.classList.toggle('dang-chon', dang);
      b.setAttribute('aria-pressed', dang);
    });
  }

  async function ve() {
    let $ds = document.getElementById('danhSach');
    let danhSach;
    try {
      danhSach = await SRADanhSach.doc('thu-thach/');
    } catch (e) {
      $ds.innerHTML = '<p class="loi">' + sraT('Không tải được danh sách bài: ', 'Could not load the lesson list: ') + an(e.message) + '</p>';
      return;
    }

    // Đọc tiêu đề các bài song song
    let ids = [];
    danhSach.chang.forEach(c => c.bai.forEach(b => ids.push(b)));
    let bai = {};
    await Promise.all(ids.map(id =>
      docJSON('thu-thach/' + id + '.json')
        .then(d => { bai[id] = d; })
        .catch(() => { bai[id] = null; })
    ).concat(SRALocBai.doc(danhSach)));

    let tienDo = SRA.tienDo.tatCa();
    let tongSao = 0, toiDa = 0;
    let html = '', coBai = true;
    danhSach.chang.forEach(function(c, ci) {
      let saoChang = 0;
      let the = '';
      c.bai.forEach(function(id, bi) {
        let d = bai[id];
        let td = tienDo[id] || {};
        let n = td.sao || 0;
        saoChang += n; tongSao += n; toiDa += 3;
        let truoc = bi > 0 ? (tienDo[c.bai[bi - 1]] || {}).sao || 0 : 1;
        let khoa = c.moKhoaTuanTu && !moKhoaTatCa && truoc < 1;
        if (!d) {
          the += theLoi(bi + 1, id);
          return;
        }
        let lop = 'the' + (khoa ? ' khoa' : '') + (n == 3 ? ' du-sao' : '');
        let noiDung = ruotThe(bi + 1, id, d, td, khoa);
        if (khoa) the += '<div class="' + lop + '" data-bai="' + an(id) + '">' + noiDung + '</div>';
        else the += '<a class="' + lop + '" data-bai="' + an(id) + '" href="../index.html?baiTap=' + encodeURIComponent(id) + '">' + noiDung + '</a>';
      });
      html +=
        '<section class="chang">' +
          '<div class="dau-chang"><h2>' + an(en && c.tenEn || c.ten) + '</h2><span class="dem">' + saoChang + ' / ' + (c.bai.length * 3) + ' ★</span></div>' +
          (c.moTa ? '<p class="mo-ta">' + an(en && c.moTaEn || c.moTa) + '</p>' : '') +
          '<div class="luoi">' + the + '</div>' +
        '</section>';
    });
    if (xem == 'buoi') {
      try {
        html = veTheoBuoi(await SRALoTrinh.doc(''), bai, tienDo);
      } catch (e) {
        html = '<p class="loi">' + sraT('Không tải được lộ trình: ', 'Could not load the course: ') + an(e.message) + '</p>';
        coBai = false;
      }
    }
    $ds.innerHTML = html;
    if (coBai) SRALocBai.apDung(document.getElementById('locBai'), $ds);
    // Mở kèm #buoi-5: các buổi vừa mới dựng xong nên phải tự cuộn tới
    let neo = /^#buoi-\d+$/.test(location.hash) && document.getElementById(location.hash.slice(1));
    if (neo) neo.scrollIntoView();
    document.getElementById('tongKet').innerHTML = '<span class="to">' + tongSao + '</span> / ' + toiDa + ' ★';
  }

  document.querySelectorAll('#cachXem button').forEach(function(b) {
    b.addEventListener('click', function() {
      if (xem == b.getAttribute('data-xem')) return;
      xem = b.getAttribute('data-xem');
      try { localStorage.setItem(KHOA_XEM, xem); } catch (e) {}
      let ts = new URLSearchParams(location.search);
      ts.set('xem', xem);
      history.replaceState(null, '', '?' + ts);
      veNutXem();
      ve();
    });
  });
  veNutXem();

  // Đã nối máy chủ: nút vào lớp, hoặc tên em và tình trạng lưu
  function veLop() {
    let em = SRADongBo.em(), cho = SRADongBo.soCho(), $l = document.getElementById('vaoLop');
    $l.hidden = false;
    $l.classList.toggle('nguy-hiem', !!(em && em.het));
    $l.textContent = !em ? sraT('Vào lớp', 'Join your class') : em.bietDanh + ' · ' + em.lop + ' · ' +
      (em.het ? sraT('cần vào lại lớp', 'join again') : cho ? sraT(cho + ' bài chờ lưu', cho + ' waiting to save') : sraT('đã lưu', 'saved'));
    // Đã vào lớp thì khỏi nộp tay; muốn dọn máy thì dùng "Rời máy này" ở trang vào lớp, có kiểm tra bài chưa lưu
    document.getElementById('nopBai').hidden = !!em;
    document.getElementById('nutXoa').hidden = !!em;
    if (em) {
      document.querySelector('[data-chu="gioiThieu"]').textContent = sraT('Chọn một bài để bắt đầu. Mỗi bài có 3 sao, bài làm được lưu ở lớp của bạn.', 'Choose a lesson to start. Each lesson has 3 stars, and your work is saved to your class.');
      document.querySelector('[data-chu="chuThich"]').firstChild.textContent = sraT('Bài làm được lưu ở lớp và trên trình duyệt này. Sân Robot Ảo dựa trên ', 'Your work is saved to your class and in this browser. Sân Robot Ảo is based on ');
    }
  }
  if (SRAMayChu.bat) {
    SRADongBo.nghe(veLop);
    veLop();
    if (SRADongBo.em()) SRADongBo.lay().then(function(n) { if (n) ve(); }).catch(function() {});
  }

  document.getElementById('nutXoa').addEventListener('click', function() {
    if (confirm(sraT('Xóa toàn bộ sao và bài làm đã lưu trên máy này? Không thể hoàn tác.', 'Delete all stars and saved work on this device? This cannot be undone.'))) {
      SRA.tienDo.xoaTatCa();
      ve();
    }
  });

  ve();
})();
