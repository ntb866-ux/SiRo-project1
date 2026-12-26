/*
 * Blocksbot – trang mở đầu: chiếu lần lượt hình robot và cảm biến, đổi tiếng Việt / tiếng Anh.
 * Copyright (C) 2026 những người đóng góp cho Blocksbot. Phát hành theo GPL v3.
 * Thêm robot hay cảm biến: thêm một dòng ở XE hoặc CAM_BIEN và chụp hình bằng scripts/robot/chup-anh-mo-dau.js.
 */
(function() {
  const ANH = 'hinh-anh/mo-dau/';
  // hinh, tên [vi, en], một câu giải thích [vi, en]
  const XE = [
    { hinh: 'xe-do-line', ten: ['Xe dò line', 'Line follower'],
      mo: ['Hai mắt hồng ngoại dưới mũi bám theo vạch đen, siêu âm canh vật ở phía trước.', 'Two infrared eyes under the nose follow the black line while the ultrasonic sensor watches ahead.'] },
    { hinh: 'xe-me-cung', ten: ['Xe chạy mê cung', 'Maze runner'],
      mo: ['Ba cảm biến siêu âm nhìn trước, trái, phải để tìm lối đi.', 'Three ultrasonic sensors look ahead, left and right to find the way.'] },
    { hinh: 'xe-can-cau', ten: ['Xe cần cẩu', 'Crane'],
      mo: ['Cánh tay hai khớp mang nam châm điện, nhấc được vật bằng sắt.', 'A two-joint arm carries an electromagnet that lifts iron objects.'] },
    { hinh: 'xe-camera', ten: ['Xe tìm bóng', 'Ball finder'],
      mo: ['Camera trên cột tìm quả bóng, nam châm ở mũi giữ bóng lại.', 'The camera on the mast finds the ball and the magnet on the nose holds it.'] },
    { hinh: 'xe-mecanum', ten: ['Xe bánh mecanum', 'Mecanum car'],
      mo: ['Bốn bánh gắn con lăn xiên, nên xe đi ngang được mà không cần quay đầu.', 'Four wheels with slanted rollers let the car slide sideways without turning.'] },
  ];
  const CAM_BIEN = [
    { hinh: 'cb-sieu-am', ten: ['Siêu âm', 'Ultrasonic'],
      mo: ['Phát ra tiếng siêu âm rồi chờ nghe tiếng vọng. Tiếng vọng về càng lâu thì vật càng ở xa.', 'It sends out an ultrasonic sound and waits for the echo. The longer the echo takes, the farther the object.'] },
    { hinh: 'cb-laze', ten: ['Laze', 'Laser'],
      mo: ['Chiếu ánh sáng hồng ngoại rồi đo thời gian ánh sáng dội về để tính khoảng cách, xa tới 4 mét.', 'It sends out infrared light and times how long it takes to bounce back, measuring up to 4 meters.'] },
    { hinh: 'cb-do-line', ten: ['Dò line', 'Line'],
      mo: ['Chiếu tia hồng ngoại xuống sân. Nền sáng dội lại nhiều, vạch đen dội lại ít, nhờ vậy xe nhận ra vạch.', 'It shines infrared light on the floor. A bright floor reflects a lot and a black line very little, so the car can spot the line.'] },
    { hinh: 'cb-mau', ten: ['Màu', 'Color'],
      mo: ['Chiếu đèn trắng xuống sân rồi đo lượng ánh sáng đỏ, lục, lam dội lại để biết đó là màu gì.', 'It shines white light on the floor and measures how much red, green and blue bounces back to tell the color.'] },
    { hinh: 'cb-cham', ten: ['Chạm', 'Touch'],
      mo: ['Tấm cản đụng vào vật thì ép công tắc phía sau, mạch điện đóng lại và xe biết mình vừa va chạm.', 'When the bumper hits something it presses the switch behind it. The circuit closes and the car knows it has bumped.'] },
    { hinh: 'cb-gyro', ten: ['Gyro', 'Gyro'],
      mo: ['Đo xe đang quay nhanh hay chậm, rồi cộng dồn theo thời gian để biết xe đã quay bao nhiêu độ.', 'It measures how fast the car is turning and adds that up over time to know how many degrees it has turned.'] },
    { hinh: 'cb-gps', ten: ['GPS', 'GPS'],
      mo: ['Cho biết xe đang đứng ở tọa độ nào trên sân.', 'It tells you the coordinates of the car on the field.'] },
    { hinh: 'cb-camera', ten: ['Camera', 'Camera'],
      mo: ['Nhìn cảnh phía trước xe và tìm vật theo màu, ví dụ một quả bóng.', 'It looks at the scene ahead and finds objects by color, such as a ball.'] },
  ];
  const CHU = {
    chanTrang: 'Blocksbot is based on <a href="https://github.com/QuirkyCort/gears">GEARS</a> (GPL v3) and is not affiliated with VEX Robotics or LEGO. <a href="https://github.com/ntb866-ux/SiRo-project1">Source code</a>',
    tua: ['Blocksbot · Tự lắp robot và lập trình', 'Blocksbot · Build and program a robot'],
  };
  const t = (c) => sraT(c[0], c[1]);
  const DUNG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
  const CHAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';

  // ---------- Trình chiếu ----------
  function Chieu(goc, ds, tuyChon) {
    const san = goc.querySelector('.san'), ten = goc.querySelector('.chu-thich h2, .chu-thich h3'), mo = goc.querySelector('.chu-thich p'), chon = goc.querySelector('.chon');
    const giam = matchMedia('(prefers-reduced-motion: reduce)');
    let i = 0, hen = null, tuChay = !giam.matches, trongKhung = false, dangTro = false;

    const hinh = ds.map(function(d, k) {
      let m = k == 0 && san.querySelector('.hinh');
      if (!m) {
        m = document.createElement('img');
        m.className = 'hinh' + (k == 0 ? ' hien' : '');
        if (tuyChon.cham) m.loading = 'lazy';
        m.decoding = 'async';
        m.src = ANH + d.hinh + '.webp';
        san.appendChild(m);
      }
      return m;
    });
    const nut = ds.map(function(d, k) {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'muc';
      if (tuyChon.hinhNho) {
        const a = document.createElement('img');
        a.src = ANH + d.hinh + '.webp'; a.alt = ''; a.loading = 'lazy'; a.width = a.height = 64;
        b.appendChild(a); b.appendChild(document.createElement('span'));
      }
      b.addEventListener('click', function() { datTuChay(false); den(k); });
      chon.appendChild(b);
      return b;
    });
    const dung = document.createElement('button');
    dung.type = 'button'; dung.className = 'dung';
    dung.addEventListener('click', function() { datTuChay(!tuChay); });
    chon.appendChild(dung);

    function den(k) {
      k = (k + ds.length) % ds.length;
      if (k != i) {
        const cu = hinh[i];
        hinh.forEach((m) => m.classList.remove('ra'));
        cu.classList.remove('hien'); cu.classList.add('ra');
        // đưa hình mới về vị trí vào (không chuyển động) rồi mới cho chạy vào
        hinh[k].style.transition = 'none'; hinh[k].offsetWidth; hinh[k].style.transition = '';
        hinh[k].classList.add('hien');
        i = k;
      }
      veChu(); henGio();
    }
    function veChu() {
      const d = ds[i];
      ten.textContent = t(d.ten); mo.textContent = t(d.mo);
      hinh.forEach((m, k) => { m.alt = k == i ? t(d.ten) : ''; m.setAttribute('aria-hidden', k != i); });
      nut.forEach(function(b, k) {
        b.setAttribute('aria-current', k == i);
        if (tuyChon.hinhNho) b.lastChild.textContent = t(ds[k].ten);
        else { b.setAttribute('aria-label', t(ds[k].ten)); b.title = t(ds[k].ten); }
      });
      goc.setAttribute('aria-label', goc.getAttribute(sraLaTiengViet() ? 'data-ten' : 'data-ten-en'));
      const nhan = tuChay ? sraT('Dừng tự chuyển hình', 'Pause slideshow') : sraT('Tự chuyển hình', 'Play slideshow');
      dung.innerHTML = tuChay ? DUNG : CHAY; dung.title = nhan; dung.setAttribute('aria-label', nhan);
    }
    function datTuChay(b) { tuChay = b; veChu(); henGio(); }
    function henGio() {
      clearTimeout(hen);
      if (tuChay && trongKhung && !dangTro && !document.hidden) hen = setTimeout(() => den(i + 1), tuyChon.giay * 1000);
    }

    // Đang rê chuột hoặc đang đọc bằng bàn phím thì giữ nguyên hình
    goc.addEventListener('pointerenter', (e) => { if (e.pointerType == 'mouse') { dangTro = true; henGio(); } });
    goc.addEventListener('pointerleave', () => { dangTro = false; henGio(); });
    goc.addEventListener('focusin', (e) => { if (e.target.matches(':focus-visible')) { dangTro = true; henGio(); } });
    goc.addEventListener('focusout', () => { dangTro = false; henGio(); });
    document.addEventListener('visibilitychange', henGio);
    new IntersectionObserver(function(v) { trongKhung = v[v.length - 1].isIntersecting; henGio(); }, { threshold: 0.4 }).observe(goc);
    // Vuốt trên màn cảm ứng
    let x0 = null;
    san.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
    san.addEventListener('touchend', function(e) {
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) { datTuChay(false); den(i + (dx < 0 ? 1 : -1)); }
    });
    this.veChu = veChu;
  }

  const chieu = [
    new Chieu(document.getElementById('chieuXe'), XE, { giay: 4.5 }),
    new Chieu(document.getElementById('chieuCamBien'), CAM_BIEN, { giay: 6, hinhNho: true, cham: true }),
  ];

  // ---------- Ngôn ngữ (cùng khoá LANG với các trang khác) ----------
  const cacChu = Array.from(document.querySelectorAll('[data-en]')).map((e) => ({ e: e, vi: e.textContent, en: e.getAttribute('data-en') }));
  const cacHtml = Array.from(document.querySelectorAll('[data-en-html]')).map((e) => ({ e: e, vi: e.innerHTML, en: CHU[e.getAttribute('data-en-html')] }));
  function datNgonNgu() {
    const vi = sraLaTiengViet();
    document.documentElement.lang = vi ? 'vi' : 'en';
    document.title = t(CHU.tua);
    cacChu.forEach((c) => { c.e.textContent = vi ? c.vi : c.en; });
    cacHtml.forEach((c) => { c.e.innerHTML = vi ? c.vi : c.en; });
    document.querySelectorAll('.ngon-ngu button').forEach((b) => b.setAttribute('aria-pressed', b.getAttribute('data-lang') == (vi ? 'vi' : 'en')));
    chieu.forEach((c) => c.veChu());
  }
  document.querySelectorAll('.ngon-ngu button').forEach(function(b) {
    b.addEventListener('click', function() {
      try { localStorage.setItem('LANG', b.getAttribute('data-lang')); } catch (e) {}
      datNgonNgu();
    });
  });
  datNgonNgu();
})();
