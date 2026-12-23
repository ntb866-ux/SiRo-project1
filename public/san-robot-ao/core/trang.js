// Sân Robot Ảo – phần dùng chung của trang nộp kết quả và trang tổng hợp lớp: chữ hai thứ tiếng,
// nút đổi ngôn ngữ, tải tệp. Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
window.SRATrang = (function() {
  const en = !sraLaTiengViet();

  // chu: { khoá: ['tiếng Việt', 'English'] } cho các thẻ có data-chu="khoá"; tieuDe là tên trang
  function dich(chu) {
    document.documentElement.lang = en ? 'en' : 'vi';
    document.title = sraT(chu.tieuDe[0], chu.tieuDe[1]) + ' · Sân Robot Ảo';
    document.querySelectorAll('[data-chu]').forEach(function(e) {
      let c = chu[e.getAttribute('data-chu')];
      e.textContent = sraT(c[0], c[1]);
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
  }

  function taiVe(blob, ten) {
    let a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = ten;
    a.click();
    setTimeout(function() { URL.revokeObjectURL(a.href); }, 10000);
  }

  // Tên tệp không dấu, để gửi qua Zalo hay email không bị lỗi chữ
  function tenTep(s) {
    return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D')
      .replace(/[^A-Za-z0-9-]+/g, '-').replace(/^-+|-+$/g, '');
  }

  return { en: en, dich: dich, taiVe: taiVe, tenTep: tenTep };
})();
