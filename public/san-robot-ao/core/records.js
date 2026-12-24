// Sân Robot Ảo – lưu tiến độ và chương trình của học sinh trong trình duyệt.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dữ liệu nằm trên máy đang dùng (localStorage). Học sinh đã vào lớp thì dong-bo.js gửi thêm một bản
// lên máy chủ; chưa vào lớp mà đổi máy hoặc xóa dữ liệu trình duyệt thì mất. Mọi thao tác đều bọc try/catch để trang vẫn chạy
// khi trình duyệt chặn bộ nhớ (chế độ ẩn danh).

var SRA = window.SRA || {};
window.SRA = SRA;

SRA.tienDo = new function() {
  const KHOA = 'sanRobotAo.tienDo.v1';
  const KHOA_MA = 'sanRobotAo.ma.v1.';
  const KHOA_XE = 'sanRobotAo.xeBai.v1';      // xe học sinh sửa hoặc tự lắp ở từng bài (chon-xe.js)
  let self = this;

  this.khiDoi = null;       // hàm(mã bài, 'ket-qua' | 'ma') gọi sau mỗi lần bài đổi, dong-bo.js đặt
  let tam = null;           // giáo viên xem bài làm của học sinh: mọi thứ chỉ nằm trong biến này

  function daDoi(id, sao) { if (self.khiDoi && !tam) self.khiDoi(id, sao); }

  function doc() {
    if (tam) return JSON.parse(JSON.stringify(tam.tienDo));
    try {
      return JSON.parse(localStorage.getItem(KHOA)) || {};
    } catch (e) {
      return {};
    }
  }

  function ghi(duLieu) {
    if (tam) { tam.tienDo = duLieu; return true; }
    try {
      localStorage.setItem(KHOA, JSON.stringify(duLieu));
      return true;
    } catch (e) {
      return false;
    }
  }

  // Toàn bộ tiến độ: { idBai: {...} }
  this.tatCa = doc;

  // Tiến độ một bài
  this.bai = function(id) {
    return doc()[id] || { sao: 0, saoDat: [false, false, false], soLanChay: 0, goiYDaXem: 0 };
  };

  function capNhat(id, ham) {
    let duLieu = doc();
    let ban = duLieu[id] || { sao: 0, saoDat: [false, false, false], soLanChay: 0, goiYDaXem: 0 };
    ham(ban);
    ban.capNhat = new Date().toISOString();
    duLieu[id] = ban;
    ghi(duLieu);
    daDoi(id, 'ket-qua');
    return ban;
  }

  // Ghi một lượt chạy. Giữ kết quả tốt nhất: số sao cao nhất, từng sao đã từng đạt,
  // thời gian ngắn nhất và số khối ít nhất trong các lượt hoàn thành.
  // Chưa xếp khối nào mà bấm Chạy thì không tính vào số lần chạy (số này mở khóa gợi ý).
  // soKhoi là null khi viết Python: vẫn tính.
  this.ghiLuotChay = function(id, kq) {
    return capNhat(id, function(ban) {
      if (kq.soKhoi !== 0) ban.soLanChay = (ban.soLanChay || 0) + 1;
      if (!kq.hoanThanh) return;
      ban.saoDat = (ban.saoDat || [false, false, false]).map((d, i) => d || !!kq.saoDat[i]);
      ban.sao = Math.max(ban.sao || 0, kq.sao);
      if (typeof ban.thoiGianTotNhat != 'number' || kq.thoiGian < ban.thoiGianTotNhat) {
        ban.thoiGianTotNhat = kq.thoiGian;
      }
      if (kq.soKhoi !== null && (typeof ban.soKhoiItNhat != 'number' || kq.soKhoi < ban.soKhoiItNhat)) {
        ban.soKhoiItNhat = kq.soKhoi;
      }
    });
  };

  // Ghi thêm dữ liệu riêng của một loại bài vào bản ghi tiến độ (vd. robotDaXong của G5)
  this.ghiThem = function(id, ham) {
    return capNhat(id, ham);
  };

  this.ghiGoiY = function(id, soGoiY) {
    return capNhat(id, function(ban) {
      ban.goiYDaXem = Math.max(ban.goiYDaXem || 0, soGoiY);
    });
  };

  this.xoaBai = function(id) {
    let duLieu = doc();
    delete duLieu[id];
    ghi(duLieu);
    try { localStorage.removeItem(KHOA_MA + id); } catch (e) {}
  };

  this.xoaTatCa = function() {
    ghi({});
    try {
      Object.keys(localStorage)
        .filter(k => k.indexOf(KHOA_MA) == 0)
        .forEach(k => localStorage.removeItem(k));
      localStorage.removeItem(KHOA_XE);
    } catch (e) {}
  };

  // Chương trình khối (XML) của từng bài, để quay lại bài vẫn còn bài làm
  this.luuMa = function(id, xml) {
    if (tam) { tam.ma[id] = xml; return; }
    let cu = self.docMa(id);
    if (cu === xml) return;
    try { localStorage.setItem(KHOA_MA + id, xml); } catch (e) {}
    // Vừa mở bài, vùng khối mới có khối "khi bắt đầu": chưa phải bài làm
    if (cu !== null || (xml.match(/<block/g) || []).length > 1) daDoi(id, 'ma');
  };

  this.docMa = function(id) {
    if (tam) return id in tam.ma ? tam.ma[id] : null;
    try { return localStorage.getItem(KHOA_MA + id); } catch (e) { return null; }
  };

  // Các bài có chương trình đã lưu
  this.baiCoMa = function() {
    try {
      return Object.keys(localStorage).filter(k => k.indexOf(KHOA_MA) == 0).map(k => k.slice(KHOA_MA.length));
    } catch (e) { return []; }
  };

  // Xe của một bài, { kieu, xe, dung, nho } như chon-xe.js ghi, hoặc null
  function docCacXe() { try { return JSON.parse(localStorage.getItem(KHOA_XE)) || {}; } catch (e) { return {}; } }
  this.docXe = function(id) { return docCacXe()[id] || null; };

  // Nhận bài từ máy chủ về máy này. lam: { ma, xe }, bỏ trống thì giữ chương trình và xe đang có.
  this.nhanVe = function(id, banGhi, lam) {
    try {
      if (lam) {
        if (lam.ma) localStorage.setItem(KHOA_MA + id, lam.ma);
        let xe = docCacXe();
        if (lam.xe) xe[id] = lam.xe; else delete xe[id];
        localStorage.setItem(KHOA_XE, JSON.stringify(xe));
      }
    } catch (e) { return false; }
    let duLieu = doc();
    duLieu[id] = banGhi;
    return ghi(duLieu);
  };

  // Từ giờ không đọc và không ghi vào máy này nữa. ma: { mã bài: chương trình }, tienDo: { mã bài: bản ghi }
  this.xemTam = function(ma, tienDo) { tam = { ma: ma, tienDo: tienDo }; };
};
