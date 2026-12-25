// Blocksbot – trang chọn bài: đọc mục lục (core/danh-sach.js) và từng tệp bài,
// hiện các chặng, số sao đã đạt và khóa bài nếu chặng yêu cầu làm theo thứ tự.
// Copyright (C) 2026 những người đóng góp cho Blocksbot. GPL v3.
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
    baiHoc: ['Bài học', 'Lessons'],
    tieuDe: ['Chọn bài', 'Choose a lesson'],
    gioiThieu: ['Chọn một bài để bắt đầu. Mỗi bài có 3 sao, tiến độ được lưu ngay trên máy này.', 'Choose a lesson to start. Each lesson has 3 stars, and your progress is saved on this device.'],
    theoChang: ['Theo chặng', 'By stage'],
    theoBuoi: ['Theo buổi học', 'By session'],
    dangTai: ['Đang tải danh sách bài…', 'Loading lessons…'],
    nopBai: ['Nộp kết quả', 'Submit results'],
    lopHoc: ['Kết quả cả lớp', 'Class results'],
    xoa: ['Xóa tiến độ trên máy này', 'Clear progress on this device'],
    tuDo: ['Lập trình tự do', 'Free programming'],
    chuThich: ['Tiến độ chỉ lưu trong trình duyệt này. Đổi máy, dùng chế độ ẩn danh hoặc xóa dữ liệu trình duyệt thì tiến độ sẽ mất. ' +
      'Blocksbot dựa trên <a href="https://github.com/QuirkyCort/gears" target="_blank" rel="noopener">GEARS</a> (GPL v3), không liên kết với VEX Robotics hay LEGO.',
      'Progress is saved only in this browser. Switching devices, using a private window or clearing browser data will lose it. ' +
      'Blocksbot is based on <a href="https://github.com/QuirkyCort/gears" target="_blank" rel="noopener">GEARS</a> (GPL v3) and is not affiliated with VEX Robotics or LEGO.'],
  };
  const chu = (k) => sraT(CHU[k][0], CHU[k][1]);
  const en = !sraLaTiengViet();
  document.documentElement.lang = en ? 'en' : 'vi';
  document.title = chu('tieuDe') + ' · Blocksbot';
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

  // ---------- Mục lục bên trái, thẻ làm tiếp ----------

  const NHOM = [['coBan', 'Cơ bản', 'Basics'], ['camBien', 'Cảm biến', 'Sensors'], ['thuThach', 'Thử thách', 'Challenges'], ['luyenThi', 'Luyện thi', 'Competition practice']];
  let mucLuc = '';

  function dongMucLuc(neo, ten, co, tren) {
    return '<a href="#' + neo + '"' + (co == tren ? ' class="xong"' : '') + '>' + an(ten) + '<span>' + co + '/' + tren + '</span></a>';
  }

  // Trong mục lục bỏ số chặng: "Chặng 1 · Di chuyển" thành "Di chuyển"
  function tenGon(c) { return (en && c.tenEn || c.ten).replace(/^[^·]*·\s*/, ''); }

  function mucLucTheoChang(danhSach, saoChang) {
    return NHOM.map(function(n) {
      let dong = danhSach.chang.map(function(c, i) {
        return (c.nhom || 'thuThach') == n[0] ? dongMucLuc('chang-' + c.id, tenGon(c), saoChang[i], c.bai.length * 3) : '';
      }).join('');
      return dong && '<h2>' + sraT(n[1], n[2]) + '</h2>' + dong;
    }).join('');
  }

  // Tô mục đang xem khi cuộn
  function doiChieuMucLuc() {
    let $m = document.getElementById('mucLuc'), chon = null;
    let cac = Array.from($m.querySelectorAll('a')).filter(function(a) {
      let e = document.getElementById(a.hash.slice(1));
      return e && !e.hidden;
    });
    cac.forEach(function(a) { if (!chon || document.getElementById(a.hash.slice(1)).getBoundingClientRect().top < 140) chon = a; });
    if (!chon || chon.classList.contains('dang-o')) return;
    $m.querySelectorAll('.dang-o').forEach(function(a) { a.classList.remove('dang-o'); a.removeAttribute('aria-current'); });
    chon.classList.add('dang-o');
    chon.setAttribute('aria-current', 'true');
    // chỉ cuộn trong mục lục, không kéo cả trang
    if ($m.scrollWidth > $m.clientWidth) $m.scrollLeft = chon.offsetLeft - $m.offsetLeft - 16;
    else if (chon.offsetTop < $m.scrollTop || chon.offsetTop > $m.scrollTop + $m.clientHeight - 60) $m.scrollTop = chon.offsetTop - $m.clientHeight / 2;
  }
  let hen = 0;
  window.addEventListener('scroll', function() {
    if (!hen) hen = requestAnimationFrame(function() { hen = 0; doiChieuMucLuc(); });
  }, { passive: true });

  // Bài vừa làm gần nhất; đã đủ 3 sao thì bài kế tiếp. Chưa làm bài nào thì bài đầu tiên.
  function veLamTiep(ids, bai, tienDo) {
    let gan = ids.filter(function(id) { return bai[id] && tienDo[id] && tienDo[id].capNhat; })
      .sort(function(a, b) { return tienDo[a].capNhat < tienDo[b].capNhat ? 1 : -1; })[0];
    let id = gan || ids[0];
    if (gan && tienDo[gan].sao == 3) id = ids.slice(ids.indexOf(gan) + 1).find(function(i) { return bai[i] && (tienDo[i] || {}).sao != 3; }) || gan;
    let $l = document.getElementById('lamTiep'), d = bai[id], td = tienDo[id] || {};
    if (!d) return;
    $l.innerHTML = '<img src="anh-bai/' + an(id) + '.jpg" alt="" width="480" height="270">' +
      '<div class="noi"><p class="nho">' + (!gan ? sraT('Bắt đầu từ đây', 'Start here') : id == gan ? sraT('Đang làm dở', 'In progress') : sraT('Bài tiếp theo của bạn', 'Your next lesson')) + '</p>' +
      '<h2>' + an(en && d.tieuDeEn || d.tieuDe) + '</h2>' + SRALocBai.dongNhan(id) + '<div>' + sao(td.sao || 0) + '</div>' +
      '<a class="nut-vang" href="../index.html?baiTap=' + encodeURIComponent(id) + '">' + (id == gan ? sraT('Làm tiếp', 'Continue') : sraT('Vào bài', 'Open lesson')) + '</a></div>';
    $l.hidden = false;
  }

  function veTheoBuoi(lt, bai, tienDo) {
    let soBuoi = 0;
    let html = '<p class="mo-ta dau-lo-trinh">' + an(en && lt.moTaEn || lt.moTa) + '</p>';
    lt.chuong.forEach(function(c) {
      html += '<section class="chang"><div class="dau-chang"><h2>' + an(en && c.tenEn || c.ten) + '</h2></div>';
      mucLuc += '<h2>' + an(en && c.tenEn || c.ten) + '</h2>';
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
        mucLuc += dongMucLuc('buoi-' + soBuoi, soBuoi + '. ' + (en && b.tenEn || b.ten), xong, b.bai.length);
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
    let tongSao = 0, toiDa = 0, saoCacChang = [];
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
      saoCacChang.push(saoChang);
      html +=
        '<section class="chang" id="chang-' + an(c.id) + '">' +
          '<div class="dau-chang"><h2>' + an(en && c.tenEn || c.ten) + '</h2><span class="dem">' + saoChang + ' / ' + (c.bai.length * 3) + ' ★</span></div>' +
          (c.moTa ? '<p class="mo-ta">' + an(en && c.moTaEn || c.moTa) + '</p>' : '') +
          '<div class="luoi">' + the + '</div>' +
        '</section>';
    });
    mucLuc = xem == 'buoi' ? '' : mucLucTheoChang(danhSach, saoCacChang);
    if (xem == 'buoi') {
      try {
        html = veTheoBuoi(await SRALoTrinh.doc(''), bai, tienDo);
      } catch (e) {
        html = '<p class="loi">' + sraT('Không tải được lộ trình: ', 'Could not load the course: ') + an(e.message) + '</p>';
        coBai = false;
      }
    }
    $ds.innerHTML = html;
    document.getElementById('mucLuc').innerHTML = mucLuc;
    veLamTiep(ids, bai, tienDo);
    if (coBai) SRALocBai.apDung(document.getElementById('locBai'), $ds);
    // Mở kèm #buoi-5: các buổi vừa mới dựng xong nên phải tự cuộn tới
    let neo = /^#(buoi|chang)-[\w.-]+$/.test(location.hash) && document.getElementById(location.hash.slice(1));
    if (neo) neo.scrollIntoView();
    doiChieuMucLuc();
    document.getElementById('tongKet').innerHTML = tongSao + ' / ' + toiDa;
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
      document.querySelector('[data-chu="chuThich"]').firstChild.textContent = sraT('Bài làm được lưu ở lớp và trên trình duyệt này. Blocksbot dựa trên ', 'Your work is saved to your class and in this browser. Blocksbot is based on ');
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
