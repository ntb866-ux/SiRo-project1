// Sân Robot Ảo – khóa mật khẩu cho code mẫu trong bài. Không có mật khẩu thì trang không hiện code mẫu.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Ở đây chỉ có mã băm PBKDF2-SHA256 của mật khẩu. ĐỪNG ghi mật khẩu vào mã nguồn, commit hay tài liệu.
// Đổi mật khẩu: node scripts/code-mau/doi-mat-khau.js (nhập mật khẩu khi được hỏi).
// Khóa này che code mẫu trên trang, không giấu được tệp code-mau/*.json: trang tĩnh, mã nguồn công khai.
(function() {
  const MUOI = '103c0cfa0b2719d06365daf96483acae';
  const BAM = '576dbf4519ad7eb03a265b4789ea9a67a31bf5670cf3b8145b89c9252eff5a44';
  const SO_VONG = 600000;
  const KHOA = 'sanRobotAo.moCodeMau';     // sessionStorage: đóng tab là khóa lại, máy dùng chung không bị để ngỏ

  function hex(b) { return Array.from(new Uint8Array(b)).map((x) => x.toString(16).padStart(2, '0')).join(''); }
  async function bam(matKhau) {
    let khoa = await crypto.subtle.importKey('raw', new TextEncoder().encode(matKhau), 'PBKDF2', false, ['deriveBits']);
    let muoi = new Uint8Array(MUOI.match(/../g).map((x) => parseInt(x, 16)));
    return hex(await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: muoi, iterations: SO_VONG }, khoa, 256));
  }

  let mo = false;
  try { mo = sessionStorage.getItem(KHOA) == BAM; } catch (e) { /* trình duyệt chặn bộ nhớ */ }

  SRA.khoaCodeMau = {
    dangMo: () => mo,
    // Trình duyệt chỉ cho băm trên https hoặc localhost
    dungDuoc: () => !!(window.crypto && crypto.subtle),
    thu: async function(matKhau) {
      mo = await bam(matKhau) == BAM;
      if (mo) try { sessionStorage.setItem(KHOA, BAM); } catch (e) { /* mở trong lần này thôi */ }
      return mo;
    },
    khoa: function() {
      mo = false;
      try { sessionStorage.removeItem(KHOA); } catch (e) { /* bỏ qua */ }
    },
  };
})();
