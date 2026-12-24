// Sân Robot Ảo – giáo viên mở bài làm của một học sinh: ?baiTap=<mã bài>&baiLam=<mã số của em>.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
// Chương trình và xe lấy từ máy chủ, chạy thử và sửa thoải mái: không ghi vào máy này, không gửi lên máy chủ.
(function() {
  const em = new URLSearchParams(location.search).get('baiLam');
  if (!em || !SRAMayChu.bat) return;

  // GEARS tự lưu vùng khối và danh sách tệp Python: rời trang thì trả bản cũ về
  function giuBanCu() {
    const KHOA = ['blocklyXML', 'gearsPythonCode', 'gearsPythonModified'];
    let cu;
    try { cu = KHOA.map(function(k) { return localStorage.getItem(k); }); } catch (e) { return; }
    window.addEventListener('pagehide', function() {
      if (typeof blockly != 'undefined') blockly.unsaved = false;
      if (typeof filesManager != 'undefined') filesManager.unsaved = false;
      KHOA.forEach(function(k, i) { if (cu[i] === null) localStorage.removeItem(k); else localStorage.setItem(k, cu[i]); });
    });
  }

  SRA.xemBaiLam = {
    mo: async function(id) {
      let token = null;
      try { token = localStorage.getItem('sanRobotAo.gv.v1'); } catch (e) {}
      if (!token) throw new Error(sraT('Bạn cần đăng nhập ở trang kết quả cả lớp trước.', 'Sign in on the class results page first.'));
      let b = await SRAMayChu.goi('GET', '/gv/em/' + encodeURIComponent(em) + '/bai?bai=' + encodeURIComponent(id), { token: token });
      giuBanCu();
      SRA.tienDo.xemTam(b.ma ? { [id]: b.ma } : {}, { [id]: b.banGhi });
      await SRA.napBai(id);
      if (b.xe && b.xe.dung && b.xe.xe) await SRA.codeMau.lapXe(SRALinhKien.chuanHoaCauHinh(b.xe.xe));

      let $bang = $('<div class="sra-xem-bai-lam" role="status"></div>');
      $('<b></b>').text(sraT('Bài làm của ', 'Work by ') + b.bietDanh + ' · ' + b.lop).appendTo($bang);
      $('<span></span>').text(sraT('Lưu lúc ', 'Saved ') + new Date(b.capNhat).toLocaleString(sraLaTiengViet() ? 'vi-VN' : 'en-GB', { dateStyle: 'short', timeStyle: 'short' }) + '. ' +
        sraT('Bạn chạy thử hay sửa đều không đổi bài của em.', 'Running or editing here does not change the student\'s work.')).appendTo($bang);
      $('#sraKhung .sra-de').before($bang);
    },
  };
})();
