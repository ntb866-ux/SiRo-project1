// Blocksbot – bộ lọc trên trang chọn bài: lớp, thời lượng, kĩ năng (nhãn ở core/nhan-bai.js).
// Copyright (C) 2026 những người đóng góp cho Blocksbot. GPL v3.
//
// Chọn nhiều lớp hoặc nhiều thời lượng: bài khớp một trong số đó. Chọn nhiều kĩ năng: bài phải có đủ.
// Bộ lọc ghi vào địa chỉ trang (?lop=6,7&phut=15&kiNang=doLine) để gửi liên kết cho học sinh, và nhớ
// trong tab đang mở để từ trong bài quay lại danh sách không mất.
//
// Chỉ ẩn/hiện các thẻ đã vẽ: thẻ bài có data-bai="<mã bài>", mục .buoi và .chang hết thẻ thì ẩn theo.
window.SRALocBai = (function() {
  const KHOA = 'sanRobotAo.locBai';
  const NHOM = ['lop', 'phut', 'kiNang'];
  const hopLe = {
    lop: SRANhanBai.LOP.map(String),
    phut: SRANhanBai.PHUT.map(String),
    kiNang: SRANhanBai.KI_NANG.map(function(k) { return k.ma; }),
  };
  let nhan = {};
  let chon = docBoLoc();
  let $hop = null, $ds = null;

  function docBoLoc() {
    let ts = new URLSearchParams(location.search);
    if (!NHOM.some(function(n) { return ts.has(n); })) {
      try { ts = new URLSearchParams(sessionStorage.getItem(KHOA) || ''); } catch (e) {}
    }
    let ra = {};
    NHOM.forEach(function(n) {
      let v = (ts.get(n) || '').split(',');
      ra[n] = hopLe[n].filter(function(x) { return v.indexOf(x) >= 0; });
    });
    return ra;
  }

  function ghiBoLoc() {
    let url = new URLSearchParams(location.search), rieng = new URLSearchParams();
    NHOM.forEach(function(n) {
      url.delete(n);
      if (chon[n].length) { url.set(n, chon[n].join(',')); rieng.set(n, chon[n].join(',')); }
    });
    let q = url.toString().replace(/%2C/g, ',');
    history.replaceState(null, '', location.pathname + (q ? '?' + q : '') + location.hash);
    try { sessionStorage.setItem(KHOA, rieng.toString()); } catch (e) {}
  }

  function dangLoc() { return NHOM.some(function(n) { return chon[n].length; }); }

  function khop(n, c) {
    if (!n) return !NHOM.some(function(k) { return c[k].length; });   // bài chưa gắn nhãn chỉ hiện khi không lọc
    return (!c.lop.length || c.lop.indexOf(String(n.lop)) >= 0) &&
      (!c.phut.length || c.phut.indexOf(String(n.phut)) >= 0) &&
      c.kiNang.every(function(k) { return n.kiNang.indexOf(k) >= 0; });
  }

  // ---------- Chữ ----------

  function chuLop(l) { return l == 10 ? sraT('Lớp 10 trở lên', 'Grade 10+') : sraT('Lớp ', 'Grade ') + l; }
  function chuPhut(p) { return p == 90 ? sraT('90 phút trở lên', '90+ min') : p + sraT(' phút', ' min'); }

  // Dòng nhãn trên thẻ bài
  function dongNhan(id) {
    let n = nhan[id];
    return n ? '<div class="phu nhan-bai">' + (n.lop == 10 ? chuLop(10) : sraT('Từ lớp ', 'From grade ') + n.lop) + ' · <span>' + chuPhut(n.phut) + '</span></div>' : '';
  }

  // ---------- Khung lọc ----------

  function nut(nhom, ma, chu) {
    return '<button type="button" data-nhom="' + nhom + '" data-ma="' + ma + '">' + chu + ' <span class="so-bai"></span></button>';
  }
  function hang(ten, cacNut) {
    return '<div class="hang-loc" role="group" aria-label="' + ten + '"><div class="ten-loc">' + ten + '</div><div class="cac-nut">' + cacNut + '</div></div>';
  }

  function veKhung() {
    let html = hang(sraT('Vừa sức từ', 'Suitable from'), SRANhanBai.LOP.map(function(l) { return nut('lop', l, chuLop(l)); }).join('')) +
      hang(sraT('Thời gian làm bài', 'Working time'), SRANhanBai.PHUT.map(function(p) { return nut('phut', p, chuPhut(p)); }).join(''));
    Object.keys(SRANhanBai.NHOM).forEach(function(g) {
      let t = SRANhanBai.NHOM[g];
      html += hang(sraT(t[0], t[1]), SRANhanBai.KI_NANG.filter(function(k) { return k.nhom == g; })
        .map(function(k) { return nut('kiNang', k.ma, sraT(k.ten[0], k.ten[1])); }).join(''));
    });
    $hop.innerHTML =
      '<div class="dau-loc"><button type="button" class="mo-loc" aria-expanded="false" aria-controls="ruotLoc">' + sraT('Lọc bài', 'Filter lessons') + '</button>' +
      '<span class="ket-qua" role="status"></span>' +
      '<button type="button" class="bo-loc" hidden>' + sraT('Bỏ lọc', 'Clear filters') + '</button></div>' +
      '<div id="ruotLoc" hidden>' + html +
      '<p class="nho">' + sraT('Lớp và thời gian là ước lượng. Chọn nhiều kĩ năng thì chỉ hiện bài có đủ các kĩ năng đó.',
        'Grades and times are estimates. Choosing several skills shows only lessons that use all of them.') + '</p></div>';
    $hop.hidden = false;

    $hop.addEventListener('click', function(e) {
      let b = e.target.closest('button');
      if (!b) return;
      if (b.classList.contains('mo-loc')) return moKhung(b.getAttribute('aria-expanded') != 'true');
      if (b.classList.contains('bo-loc')) {
        NHOM.forEach(function(n) { chon[n] = []; });
        $hop.querySelector('.mo-loc').focus();
      } else {
        let n = b.getAttribute('data-nhom'), ma = b.getAttribute('data-ma'), i = chon[n].indexOf(ma);
        if (i >= 0) chon[n].splice(i, 1);
        else chon[n].push(ma);
      }
      ghiBoLoc();
      loc();
    });
    // Thu gọn để thấy ngay danh sách; đang có bộ lọc (từ liên kết hoặc lần trước) thì mở sẵn trên máy tính
    moKhung(dangLoc() && window.matchMedia('(min-width: 760px)').matches);
  }

  function moKhung(mo) {
    $hop.querySelector('.mo-loc').setAttribute('aria-expanded', mo);
    $hop.querySelector('#ruotLoc').hidden = !mo;
  }

  // ---------- Lọc ----------

  function loc() {
    let the = Array.from($ds.querySelectorAll('[data-bai]'));
    let cacNhan = the.map(function(t) { return nhan[t.getAttribute('data-bai')]; });
    let hien = 0;
    the.forEach(function(t, i) {
      let co = khop(cacNhan[i], chon);
      t.hidden = !co;
      if (co) hien++;
    });
    ['.buoi', '.chang'].forEach(function(s) {
      $ds.querySelectorAll(s).forEach(function(m) { m.hidden = dangLoc() && !m.querySelector('[data-bai]:not([hidden])'); });
    });

    // Số bên cạnh mỗi nút: bấm nút đó thì còn bao nhiêu bài
    $hop.querySelectorAll('[data-nhom]').forEach(function(b) {
      let n = b.getAttribute('data-nhom'), ma = b.getAttribute('data-ma');
      let bat = chon[n].indexOf(ma) >= 0;
      let thu = Object.assign({}, chon);
      thu[n] = n == 'kiNang' ? chon[n].concat(ma) : [ma];
      let so = cacNhan.filter(function(x) { return khop(x, thu); }).length;
      b.querySelector('.so-bai').textContent = so;
      b.classList.toggle('dang-chon', bat);
      b.setAttribute('aria-pressed', bat);
      b.disabled = !bat && !so;
    });
    $hop.querySelector('.bo-loc').hidden = !dangLoc();
    $hop.querySelector('.ket-qua').textContent = !dangLoc() ? the.length + sraT(' bài', ' lessons')
      : hien ? sraT('Hiện ' + hien + ' trong ' + the.length + ' bài', 'Showing ' + hien + ' of ' + the.length + ' lessons')
      : sraT('Không có bài nào khớp. Bỏ bớt một lựa chọn.', 'No lessons match. Remove a choice.');
  }

  // Đọc nhãn, gọi trước khi vẽ thẻ
  async function doc(danhSach) { nhan = await SRANhanBai.doc(danhSach, ''); }

  // Gọi sau mỗi lần vẽ lại danh sách
  function apDung(hop, ds) {
    $ds = ds;
    if (!$hop) { $hop = hop; veKhung(); }
    ghiBoLoc();
    loc();
  }

  return { doc: doc, apDung: apDung, dongNhan: dongNhan };
})();
