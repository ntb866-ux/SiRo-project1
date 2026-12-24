// Sân Robot Ảo – đóng gói kết quả của một học sinh để nộp, đọc lại và gộp ở trang tổng hợp cả lớp.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Học sinh không vào lớp trên máy chủ thì tải tệp .json hoặc chép mã rồi tự nộp cho giáo viên.
// Mã nộp là chính nội dung tệp đó, nén rồi viết bằng chữ cái và số (SRA1z.… nén, SRA1u.… không nén),
// nên dán được vào Google Form, Zalo hay ô bảng tính.
//
// Kết quả nằm trên máy học sinh nên người biết sửa tệp vẫn sửa được: dùng để theo dõi, không để chấm điểm.
//
// Dùng chung cho trình duyệt (window.SRAKetQua) và Node (require).
(function(goc, tao) {
  if (typeof module == 'object' && module.exports) module.exports = tao();
  else goc.SRAKetQua = tao();
})(typeof self != 'undefined' ? self : this, function() {
  const UNG = 'san-robot-ao';
  const RE_MA = /SRA1[zu]\.[A-Za-z0-9_-]+/g;
  const RE_ID = /^[0-9a-z][0-9a-z._-]*\/[0-9a-z][0-9a-z._-]*$/i;
  const TOI_DA_BYTE = 2000000;   // tệp lớn hơn mức này không phải do trang nộp tạo ra

  // ---------- Làm sạch dữ liệu (tệp nộp có thể hỏng hoặc bị sửa tay) ----------

  function chuoi(x, dai) {
    return (typeof x == 'string' ? x : '').normalize('NFC').replace(/\s+/g, ' ').trim().slice(0, dai);
  }
  function so(x, max) {
    return typeof x == 'number' && isFinite(x) && x >= 0 ? Math.min(x, max) : null;
  }
  function nguyen(x, max) {
    let n = so(x, max);
    return n === null ? 0 : Math.floor(n);
  }
  function ngay(x) {
    let t = typeof x == 'string' ? Date.parse(x) : NaN;
    return isNaN(t) ? null : new Date(t).toISOString();
  }

  // Bản ghi một bài, chỉ giữ các trường giáo viên cần
  function sachBai(b) {
    if (!b || typeof b != 'object') return null;
    let ra = { sao: nguyen(b.sao, 3), soLanChay: nguyen(b.soLanChay, 99999), goiYDaXem: nguyen(b.goiYDaXem, 99) };
    let tg = so(b.thoiGianTotNhat, 99999), sk = so(b.soKhoiItNhat, 99999);
    if (tg !== null) ra.thoiGianTotNhat = Math.round(tg * 10) / 10;
    if (sk !== null) ra.soKhoiItNhat = Math.floor(sk);
    if (b.cauHoi && nguyen(b.cauHoi.tong, 99) > 0) {
      let tong = nguyen(b.cauHoi.tong, 99);
      ra.cauHoi = { dung: nguyen(b.cauHoi.dung, tong), tong: tong, lan: nguyen(b.cauHoi.lan, 9999) };
    }
    let luc = ngay(b.capNhat);
    if (luc) ra.capNhat = luc;
    return ra;
  }

  function sachTienDo(td) {
    let ra = {};
    Object.keys(td && typeof td == 'object' ? td : {}).forEach(function(id) {
      if (!RE_ID.test(id)) return;
      let b = sachBai(td[id]);
      if (b) ra[id] = b;
    });
    return ra;
  }

  // ---------- Đóng gói (trang nộp bài) ----------

  function tao(ten, lop, tienDo) {
    return { ung: UNG, phienBan: 2, ten: chuoi(ten, 80), lop: chuoi(lop, 20), ngay: new Date().toISOString(), tienDo: sachTienDo(tienDo) };
  }

  // Đọc nội dung tệp hoặc mã đã giải nén. tenDuPhong: dùng khi tệp kiểu cũ không ghi tên.
  function doc(json, tenDuPhong) {
    let d;
    try { d = JSON.parse(json); } catch (e) { throw new Error('khong-doc-duoc'); }
    if (!d || d.ung != UNG || !d.tienDo) throw new Error('khong-phai-ket-qua');
    let ten = chuoi(d.ten, 80) || chuoi(tenDuPhong, 80);
    if (!ten) throw new Error('thieu-ten');
    return { ten: ten, lop: chuoi(d.lop, 20), ngay: ngay(d.ngay) || new Date(0).toISOString(), tienDo: sachTienDo(d.tienDo) };
  }

  // ---------- Mã nộp ----------

  function sangChu(byte) {
    let s = '';
    for (let i = 0; i < byte.length; i += 8192) s += String.fromCharCode.apply(null, byte.subarray(i, i + 8192));
    return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function sangByte(chu) {
    let s = atob(chu.replace(/-/g, '+').replace(/_/g, '/'));
    let ra = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) ra[i] = s.charCodeAt(i);
    return ra;
  }

  async function quaDong(byte, dong) {
    let doc = new Blob([byte]).stream().pipeThrough(dong).getReader();
    let manh = [], tong = 0;
    for (;;) {
      let k = await doc.read();
      if (k.done) break;
      tong += k.value.length;
      if (tong > TOI_DA_BYTE) { doc.cancel().catch(function() {}); throw new Error('qua-lon'); }
      manh.push(k.value);
    }
    let ra = new Uint8Array(tong), vt = 0;
    manh.forEach(function(m) { ra.set(m, vt); vt += m.length; });
    return ra;
  }

  async function sangMa(goi) {
    let byte = new TextEncoder().encode(JSON.stringify(goi));
    // Trình duyệt cũ không nén được: mã dài hơn nhưng vẫn đọc được
    if (typeof CompressionStream == 'undefined') return 'SRA1u.' + sangChu(byte);
    return 'SRA1z.' + sangChu(await quaDong(byte, new CompressionStream('deflate')));
  }

  // Mọi mã có trong một đoạn văn bản (một mã, nhiều dòng, hay cả cột bảng tính)
  function timMa(vanBan) {
    return Array.from(new Set(String(vanBan).match(RE_MA) || []));
  }

  async function docMa(ma) {
    let chu;
    try {
      let byte = sangByte(ma.slice(6));
      if (ma[4] == 'z') byte = await quaDong(byte, new DecompressionStream('deflate'));
      chu = new TextDecoder().decode(byte);
    } catch (e) {
      throw new Error('ma-thieu');   // chép thiếu một đoạn: giải nén hoặc giải mã hỏng
    }
    return doc(chu);
  }

  // ---------- Gộp nhiều lần nộp ----------

  // Cùng tên và cùng lớp là một học sinh; không phân biệt hoa thường, dấu cách và dấu chấm trong tên lớp
  function khoa(ten, lop) {
    return chuoi(lop, 20).toLowerCase().replace(/[^\p{L}\p{N}]/gu, '') + '|' + chuoi(ten, 80).toLowerCase();
  }

  function lonHon(a, b) { return !a ? b : !b ? a : a > b ? a : b; }
  function nhoHon(a, b) { return a === undefined ? b : b === undefined ? a : Math.min(a, b); }

  // Kết quả tốt nhất của hai bản ghi, để nộp lại hay nộp từ hai máy đều không mất sao
  function gopBai(a, b) {
    if (!a || !b) return a || b;
    let ra = {
      sao: Math.max(a.sao, b.sao),
      soLanChay: Math.max(a.soLanChay, b.soLanChay),
      goiYDaXem: Math.max(a.goiYDaXem, b.goiYDaXem),
    };
    let tg = nhoHon(a.thoiGianTotNhat, b.thoiGianTotNhat), sk = nhoHon(a.soKhoiItNhat, b.soKhoiItNhat);
    if (tg !== undefined) ra.thoiGianTotNhat = tg;
    if (sk !== undefined) ra.soKhoiItNhat = sk;
    let ca = a.cauHoi, cb = b.cauHoi;
    if (ca || cb) ra.cauHoi = !ca ? cb : !cb ? ca : cb.dung / cb.tong > ca.dung / ca.tong ? cb : ca;
    let luc = lonHon(a.capNhat, b.capNhat);
    if (luc) ra.capNhat = luc;
    return ra;
  }

  // Gộp hai bản ghi tiến độ đầy đủ của một em (máy này và máy chủ). Khác gopBai: giữ cả các trường
  // chỉ trang bài dùng (từng sao đã đạt, robot đã xong). Máy chủ và trình duyệt dùng chung hàm này.
  function gopBanGhi(a, b) {
    let sa = sachBai(a) || sachBai({}), sb = sachBai(b) || sachBai({});
    let ra = gopBai(sa, sb);
    let sao = function(x, i) { return !!(x && Array.isArray(x.saoDat) && x.saoDat[i] === true); };
    ra.saoDat = [0, 1, 2].map(function(i) { return sao(a, i) || sao(b, i); });
    let xong = [a, b].reduce(function(ds, x) { return ds.concat(x && Array.isArray(x.robotDaXong) ? x.robotDaXong : []); }, [])
      .filter(function(x) { return typeof x == 'number' || typeof x == 'string' && x.length <= 40; });
    if (xong.length) ra.robotDaXong = Array.from(new Set(xong)).slice(0, 50);
    return ra;
  }

  function laMaBai(id) { return typeof id == 'string' && id.length <= 120 && RE_ID.test(id); }

  // lop: { <khóa>: { ten, lop, cacLanNop: [ngày], tienDo } }. Sửa tại chỗ.
  // Trả về 'moi' | 'capNhat' | 'daCo' (đúng lần nộp này đã có rồi).
  function them(lopHoc, goi) {
    let k = khoa(goi.ten, goi.lop);
    let cu = lopHoc[k];
    let cacLan = goi.cacLanNop || [goi.ngay];
    if (!cu) {
      lopHoc[k] = { ten: goi.ten, lop: goi.lop, cacLanNop: cacLan.slice().sort(), tienDo: goi.tienDo };
      return 'moi';
    }
    if (cacLan.every(function(n) { return cu.cacLanNop.indexOf(n) >= 0; })) return 'daCo';
    Object.keys(goi.tienDo).forEach(function(id) { cu.tienDo[id] = gopBai(cu.tienDo[id], goi.tienDo[id]); });
    cu.cacLanNop = Array.from(new Set(cu.cacLanNop.concat(cacLan))).sort();
    return 'capNhat';
  }

  // Tổng của một học sinh trên một danh sách bài
  function tong(tienDo, ids) {
    let ra = { dat: 0, sao: 0, dung: 0, cau: 0, daLam: 0 };
    ids.forEach(function(id) {
      let b = tienDo[id];
      if (!b) return;
      ra.daLam++;
      if (b.sao) ra.dat++;
      ra.sao += b.sao;
      if (b.cauHoi) { ra.dung += b.cauHoi.dung; ra.cau += b.cauHoi.tong; }
    });
    return ra;
  }

  // Xếp theo lớp rồi theo tên gọi (chữ cuối, bỏ qua số thứ tự ghi kèm), như sổ điểm
  function soSanhTen(a, b) {
    let goi = function(t) { return t.replace(/[\s\d().-]+$/, '').split(' ').pop(); };
    return a.lop.localeCompare(b.lop, 'vi', { numeric: true }) ||
      goi(a.ten).localeCompare(goi(b.ten), 'vi') || a.ten.localeCompare(b.ten, 'vi');
  }

  return { gopBanGhi: gopBanGhi, laMaBai: laMaBai, sachBai: sachBai, tao: tao, doc: doc, sangMa: sangMa, timMa: timMa, docMa: docMa, khoa: khoa, them: them, tong: tong, soSanhTen: soSanhTen };
});
