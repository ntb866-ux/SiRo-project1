// Sân Robot Ảo – địa chỉ máy chủ và cách gọi. Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// DIA_CHI trống thì web chạy như khi chưa có máy chủ: mọi thứ lưu trên máy, không hiện phần vào lớp.
// Chuyển máy chủ sang chỗ khác thì chỉ sửa dòng này. Mã máy chủ: server/, hướng dẫn: docs/may-chu.md.
window.SRAMayChu = (function() {
  let DIA_CHI = 'https://san-robot-ao.ntb866.workers.dev';

  // Thử trên máy của người viết mã: localStorage['sanRobotAo.mayChu'] = 'http://localhost:8787'
  if (/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) {
    try { DIA_CHI = localStorage.getItem('sanRobotAo.mayChu') || DIA_CHI; } catch (e) {}
  }

  const LOI = {
    'khong-co-lop': ['Không có lớp nào dùng mã này. Kiểm tra lại mã lớp.', 'No class uses this code. Check the class code.'],
    'thieu-ten': ['Chưa ghi tên.', 'The name is missing.'],
    'sai-dang-pin': ['Mã PIN gồm 4 đến 6 chữ số.', 'The PIN is 4 to 6 digits.'],
    'sai-pin': ['Mã PIN chưa đúng. Nếu quên, nhờ giáo viên đặt lại. Nếu bạn chưa vào lớp lần nào thì biệt danh này đã có người dùng, hãy chọn biệt danh khác.', 'Wrong PIN. If you forgot it, ask your teacher to reset it. If you have never joined before, someone else already uses this nickname, so pick another one.'],
    'thu-qua-nhieu': ['Nhập sai nhiều lần quá. Đợi ít phút rồi thử lại.', 'Too many wrong attempts. Wait a few minutes, then try again.'],
    'lop-da-khoa': ['Lớp này không nhận thêm bạn mới. Nhờ giáo viên mở lại.', 'This class is closed to new students. Ask your teacher to open it.'],
    'lop-day': ['Lớp đã đủ người.', 'The class is full.'],
    'trung-ten': ['Tên này đã có rồi.', 'This name is already used.'],
    'sai-mat-khau': ['Mật khẩu chưa đúng.', 'Wrong password.'],
    'chua-vao': ['Phiên đã hết hạn, bạn vào lại nhé.', 'Your session has ended. Please sign in again.'],
    'khong-co': ['Không tìm thấy, có thể đã bị xóa.', 'Not found. It may have been deleted.'],
    'het-luot': ['Máy chủ đã hết lượt miễn phí hôm nay, 7 giờ sáng mai chạy lại. Bài làm vẫn được giữ trên máy này.', 'The server has used up today\'s free quota and will be back at 7 a.m. Vietnam time. Your work is still kept on this device.'],
    'mat-mang': ['Không nối được tới máy chủ. Kiểm tra mạng rồi thử lại.', 'Could not reach the server. Check the connection and try again.'],
  };

  // Lỗi ném ra có .ma là một khóa của LOI (hoặc mã khác) và .trangThai là mã HTTP (0: mất mạng)
  function loi(ma, trangThai) {
    let c = LOI[ma];
    let e = new Error(c ? sraT(c[0], c[1]) : sraT('Máy chủ báo lỗi (' + ma + ').', 'Server error (' + ma + ').'));
    e.ma = ma;
    e.trangThai = trangThai;
    return e;
  }

  async function goi(phuong, duong, them) {
    them = them || {};
    let r, d;
    let hen = new AbortController(), dongHo = setTimeout(function() { hen.abort(); }, 20000);
    try {
      r = await fetch(DIA_CHI + '/api' + duong, {
        method: phuong,
        headers: them.token ? { authorization: 'Bearer ' + them.token } : {},
        body: them.than ? JSON.stringify(them.than) : undefined,
        keepalive: !!them.roiTrang,
        signal: hen.signal,
      });
      d = await r.json();
    } catch (e) {
      throw loi('mat-mang', 0);
    } finally {
      clearTimeout(dongHo);
    }
    if (!r.ok) throw loi(d.loi || String(r.status), r.status);
    return d;
  }

  return { bat: !!DIA_CHI, goi: goi };
})();
