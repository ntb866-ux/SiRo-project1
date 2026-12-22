// Sân Robot Ảo – lộ trình theo buổi học: đọc lo-trinh/chinh.json, tìm buổi và bài kế tiếp.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Lộ trình chỉ trỏ tới mã bài có sẵn trong thu-thach/, không chép nội dung bài. Đổi thứ tự hay
// thêm buổi thì sửa lo-trinh/chinh.json; số buổi được đánh tự động theo thứ tự trong tệp.
// Kiểm tra: node scripts/thu-thach/kiem-tra-lo-trinh.js
//
// Dùng chung cho trang chọn bài và trang làm bài (mở với &loTrinh=1).
window.SRALoTrinh = (function() {
  let dang = {};

  // goc: đường dẫn tới thư mục san-robot-ao, có "/" ở cuối (hoặc chuỗi rỗng)
  function doc(goc) {
    if (!dang[goc]) {
      dang[goc] = fetch(goc + 'lo-trinh/chinh.json', { cache: 'no-cache' }).then(function(r) {
        if (!r.ok) throw new Error('lo-trinh/chinh.json (' + r.status + ')');
        return r.json();
      });
    }
    return dang[goc];
  }

  // Mọi bài theo thứ tự học: [{ id, soBuoi, buoi, chuong, lamThem }]
  function phang(lt) {
    let ra = [], so = 0;
    lt.chuong.forEach(function(c) {
      c.buoi.forEach(function(b) {
        so++;
        b.bai.forEach(function(id) { ra.push({ id: id, soBuoi: so, buoi: b, chuong: c, lamThem: false }); });
        (b.lamThem || []).forEach(function(id) { ra.push({ id: id, soBuoi: so, buoi: b, chuong: c, lamThem: true }); });
      });
    });
    return ra;
  }

  return { doc: doc, phang: phang };
})();
