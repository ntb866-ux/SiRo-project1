// Sân Robot Ảo – nạp khung thử thách khi trang GEARS mở với ?baiTap=<mã-bài>.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
// Không có ?baiTap thì tệp này không làm gì, GEARS chạy như bản gốc.
(function() {
  let id = new URLSearchParams(location.search).get('baiTap');
  if (!id) return;

  // Chỉ cho phép mã bài dạng thu-muc/ten-bai (chữ thường, số, gạch nối)
  if (!/^[a-z0-9-]+(\/[a-z0-9-]+)*$/.test(id)) {
    console.error('[Sân Robot Ảo] Mã bài không hợp lệ:', id);
    return;
  }

  const GOC = 'san-robot-ao/core/';
  const PB = '?v=10';

  let css = document.createElement('link');
  css.rel = 'stylesheet';
  css.href = GOC + 'thu-thach.css' + PB;
  document.head.appendChild(css);
  let css2 = document.createElement('link');
  css2.rel = 'stylesheet';
  css2.href = GOC + 'cam-bien.css' + PB;
  document.head.appendChild(css2);
  document.body.classList.add('sra-che-do');

  // Đóng hộp "What's New" của GEARS (loader chạy ngay sau main.init nên lúc này
  // chỉ có hộp đó đang mở) để học sinh vào thẳng bài.
  if (typeof $ != 'undefined') $('.dialogScreen').find('button.ok').click();

  function napScript(ten) {
    return new Promise(function(xong, loi) {
      let s = document.createElement('script');
      s.src = GOC + ten + PB;
      s.onload = xong;
      s.onerror = loi;
      document.body.appendChild(s);
    });
  }

  function choSanSang() {
    return new Promise(function(xong) {
      (function kiemTra() {
        if (
          typeof babylon != 'undefined' && babylon.scene && babylon.scene.isReady()
          && typeof blockly != 'undefined' && blockly.workspace && blockly.displayedWorkspace
        ) {
          // Đợi thêm để GEARS nạp xong chương trình cũ từ bộ nhớ trước khi ta thay
          setTimeout(xong, 800);
        } else {
          setTimeout(kiemTra, 100);
        }
      })();
    });
  }

  napScript('star-rules.js')
    .then(() => napScript('so-do.js'))
    .then(() => napScript('cam-bien-mau.js'))
    .then(() => napScript('records.js'))
    .then(() => napScript('ket-qua.js'))
    .then(() => napScript('may-chu.js'))
    .then(() => napScript('dong-bo.js'))
    .then(() => napScript('xem-bai-lam.js'))
    .then(() => napScript('giao-dien.js'))
    .then(() => napScript('danh-sach.js'))
    .then(() => napScript('lo-trinh.js'))
    .then(() => napScript('challenge-engine.js'))
    .then(() => napScript('so-do-chuyen-dong.js'))
    .then(() => napScript('cam-bien.js'))
    .then(() => napScript('net-ve.js'))
    .then(() => napScript('xuc-xac.js'))
    .then(() => napScript('vat-li-san.js'))
    .then(() => napScript('dong-nuoc.js'))
    .then(() => napScript('gap-nhau.js'))
    .then(() => napScript('bay-roi.js'))
    .then(() => napScript('khoi-can-dung.js'))
    .then(() => napScript('khoa-code-mau.js'))
    .then(() => napScript('code-mau.js'))
    .then(() => napScript('chon-xe.js'))
    .then(() => napScript('cau-hoi.js'))
    .then(() => napScript('phanh.js'))
    .then(() => napScript('chia-vung.js'))
    .then(() => napScript('dung-lai-trong-vung.js'))
    .then(() => napScript('giu-huong.js'))
    .then(() => napScript('vat-the-day.js'))
    .then(() => napScript('vat-the-con-nguyen.js'))
    .then(() => napScript('can-don-bay.js'))
    .then(() => napScript('kiem-tra-bang-tay.js'))
    .then(() => napScript('cong-va-vat-pham.js'))
    .then(() => napScript('me-cung-ngau-nhien.js'))
    .then(() => napScript('vat-chuyen-dong.js'))
    .then(() => napScript('nut-bam.js'))
    .then(() => napScript('diem-so.js'))
    .then(() => napScript('nap-tui.js'))
    .then(() => napScript('tin-hieu.js'))
    .then(() => napScript('tu-the.js'))
    .then(() => napScript('ngon-lua.js'))
    .then(() => napScript('khung-san.js'))
    .then(choSanSang)
    .then(() => SRA.xemBaiLam ? SRA.xemBaiLam.mo(id) : SRA.napBai(id))
    .catch(function(e) {
      console.error('[Sân Robot Ảo]', e);
      let p = document.createElement('div');
      p.className = 'sra-loi';
      p.textContent = sraT('Không mở được bài "' + id + '". ', 'Could not open lesson "' + id + '". ') + (e && e.message ? e.message : '');
      document.body.appendChild(p);
    });
})();
