// Sân Robot Ảo – nhãn của bài để lọc: lớp, thời lượng, kĩ năng.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Mỗi bài một tệp nhan/<chặng>/<bài>.json: { "lop": 7, "phut": 30, "kiNang": ["lap", "doLine"] }.
// Tệp riêng (không nằm trong tệp bài) vì tệp bài thường do scripts/san/*.py sinh lại.
// Trên GitHub Pages bước deploy gom mọi nhãn vào thu-thach/danh-sach.json; ở máy thì đọc từng tệp.
//
// Dùng chung cho trình duyệt (window.SRANhanBai) và Node (require).
(function(goc, tao) {
  if (typeof module == 'object' && module.exports) module.exports = tao();
  else goc.SRANhanBai = tao();
})(typeof self != 'undefined' ? self : this, function() {
  // Bài vừa sức từ lớp mấy; 10 nghĩa là lớp 10 trở lên
  const LOP = [6, 7, 8, 9, 10];
  // Phút làm bài trên sân; 90 nghĩa là 90 phút trở lên
  const PHUT = [15, 30, 60, 90];
  const NHOM = {
    lapTrinh: ['Lập trình', 'Coding'],
    camBien: ['Cảm biến', 'Sensors'],
    nhiemVu: ['Nhiệm vụ', 'Tasks'],
  };
  const KI_NANG = [
    { ma: 'diQuay', nhom: 'lapTrinh', ten: ['Đi và quay theo số đo', 'Measured moves and turns'] },
    { ma: 'lap', nhom: 'lapTrinh', ten: ['Vòng lặp', 'Loops'] },
    { ma: 'reNhanh', nhom: 'lapTrinh', ten: ['Nếu … thì', 'If … then'] },
    { ma: 'bien', nhom: 'lapTrinh', ten: ['Biến', 'Variables'] },
    { ma: 'khoiRieng', nhom: 'lapTrinh', ten: ['Khối tự tạo', 'My blocks'] },
    { ma: 'danhSach', nhom: 'lapTrinh', ten: ['Danh sách', 'Lists'] },
    { ma: 'cham', nhom: 'camBien', ten: ['Chạm, nút bấm', 'Touch and buttons'] },
    { ma: 'khoangCach', nhom: 'camBien', ten: ['Khoảng cách', 'Distance'] },
    { ma: 'mau', nhom: 'camBien', ten: ['Màu và độ sáng', 'Color and light'] },
    { ma: 'gyro', nhom: 'camBien', ten: ['Con quay (gyro)', 'Gyro'] },
    { ma: 'doLine', nhom: 'nhiemVu', ten: ['Dò line', 'Line following'] },
    { ma: 'meCung', nhom: 'nhiemVu', ten: ['Mê cung', 'Mazes'] },
    { ma: 'mangVat', nhom: 'nhiemVu', ten: ['Nâng, đẩy, chở vật', 'Lift, push, carry'] },
    { ma: 'butVe', nhom: 'nhiemVu', ten: ['Bút vẽ', 'Pen drawing'] },
    { ma: 'mecanum', nhom: 'nhiemVu', ten: ['Xe mecanum', 'Mecanum drive'] },
  ];

  // → danh sách lỗi (rỗng nếu nhãn đúng)
  function kiemTra(n) {
    if (!n || typeof n != 'object') return ['không phải một nhãn'];
    let loi = [];
    if (LOP.indexOf(n.lop) < 0) loi.push('"lop" phải là một trong ' + LOP.join(', '));
    if (PHUT.indexOf(n.phut) < 0) loi.push('"phut" phải là một trong ' + PHUT.join(', '));
    if (!Array.isArray(n.kiNang) || !n.kiNang.length) loi.push('"kiNang" phải có ít nhất một kĩ năng');
    else n.kiNang.forEach(function(k) {
      if (!KI_NANG.some(function(x) { return x.ma == k; })) loi.push('kĩ năng lạ "' + k + '"');
    });
    return loi;
  }

  // Trình duyệt: { mã bài: nhãn }. Bài chưa có nhãn thì không có mặt trong kết quả.
  // danhSach: mục lục từ SRADanhSach.doc(); goc: đường dẫn tới san-robot-ao/, có "/" ở cuối hoặc rỗng
  async function doc(danhSach, goc) {
    if (danhSach.nhan) return danhSach.nhan;
    let ra = {};
    await Promise.all([].concat.apply([], danhSach.chang.map(function(c) { return c.bai; })).map(async function(id) {
      try {
        let r = await fetch(goc + 'nhan/' + id + '.json', { cache: 'no-cache' });
        if (r.ok) ra[id] = await r.json();
      } catch (e) {}
    }));
    return ra;
  }

  // Node: đọc nhãn của các bài từ ổ đĩa
  function docTuODia(thuMucNhan, ids) {
    const fs = require('fs');
    const path = require('path');
    let ra = {};
    ids.forEach(function(id) {
      let tep = path.join(thuMucNhan, id + '.json');
      if (fs.existsSync(tep)) ra[id] = JSON.parse(fs.readFileSync(tep, 'utf8'));
    });
    return ra;
  }

  return { LOP: LOP, PHUT: PHUT, NHOM: NHOM, KI_NANG: KI_NANG, kiemTra: kiemTra, doc: doc, docTuODia: docTuODia };
});
