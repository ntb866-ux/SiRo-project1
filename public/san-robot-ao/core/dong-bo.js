// Sân Robot Ảo – học sinh đã vào lớp thì gửi tiến độ, chương trình và xe của từng bài lên máy chủ,
// và lấy về khi mở web ở máy khác. Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Bài làm luôn ghi vào trình duyệt trước (records.js), rồi mã bài nằm trong hàng chờ tới khi máy chủ
// nhận xong. Mất mạng hay máy chủ hết lượt thì hàng chờ còn nguyên, lần sau mở web gửi tiếp.
// Nạp sau records.js, ket-qua.js, may-chu.js.
window.SRADongBo = (function() {
  const KHOA_EM = 'sanRobotAo.lopEm.v1';      // { token, id, bietDanh, lop, tu, sau, het }
  const KHOA_CHO = 'sanRobotAo.choGui.v1';    // { mã bài: lần đổi }
  const MOI_LAN = 10, CO_LON = 500000, NGHI = 20000, NGHI_LAU = 600000;
  const td = SRA.tienDo;

  function doc(khoa) { try { return JSON.parse(localStorage.getItem(khoa)) || null; } catch (e) { return null; } }
  function ghi(khoa, x) {
    try { if (x) localStorage.setItem(khoa, JSON.stringify(x)); else localStorage.removeItem(khoa); return true; } catch (e) { return false; }
  }
  const em = () => SRAMayChu.bat ? doc(KHOA_EM) : null;
  const cho = () => doc(KHOA_CHO) || {};
  const soCho = () => Object.keys(cho()).length;

  let nghe = [], henGio = null, nghi = NGHI, dangGui = null, loiCuoi = null;
  function bao() { nghe.forEach(function(h) { h(); }); }

  // ---------- Gửi ----------

  function hen(ms) {
    clearTimeout(henGio);
    henGio = setTimeout(function() { gui().catch(function() {}); }, ms);
  }

  // Bài vừa đổi: chạy xong một lượt thì gửi sớm, đang xếp khối thì đợi xếp một lúc
  function daDoi(id, sao) {
    let e = em();
    if (!e || !SRAKetQua.laMaBai(id)) return;
    let c = cho();
    c[id] = Date.now() + Math.random();     // khác lần trước, để biết bài có đổi tiếp trong lúc đang gửi không
    ghi(KHOA_CHO, c);
    if (!e.het && !dangGui && nghi == NGHI) hen(sao == 'ket-qua' ? 1500 : NGHI);
    bao();
  }

  function goiBai(id) {
    let xe = td.docXe(id);
    return { id: id, banGhi: td.tatCa()[id] || {}, ma: td.docMa(id) || '', xe: xe };
  }

  // Một lần gửi: tới 10 bài, khoảng 500 KB. Trả về hàng chờ đã nằm trong lần này.
  function mocNhom(c) {
    let nhom = [], co = 0;
    for (let id of Object.keys(c)) {
      let b = goiBai(id), dai = JSON.stringify(b).length;
      if (nhom.length && (co + dai > CO_LON || nhom.length == MOI_LAN)) break;
      nhom.push(b);
      co += dai;
    }
    return nhom;
  }

  function matPhien(e) {
    let x = doc(KHOA_EM);
    if (e.trangThai == 401 && x) { x.het = true; ghi(KHOA_EM, x); }
  }

  // Gửi hết hàng chờ. Ném lỗi nếu chưa gửi được.
  function gui() {
    if (dangGui) return dangGui;
    clearTimeout(henGio);
    dangGui = (async function() {
      for (;;) {
        let e = em(), c = cho();
        if (!e || !Object.keys(c).length) break;
        if (e.het) throw Object.assign(new Error(), { trangThai: 401, ma: 'chua-vao' });
        let nhom = mocNhom(c);
        await SRAMayChu.goi('POST', '/em/bai', { token: e.token, than: { bai: nhom } });
        let nay = cho();
        nhom.forEach(function(b) { if (nay[b.id] === c[b.id]) delete nay[b.id]; });
        ghi(KHOA_CHO, nay);
      }
      loiCuoi = null;
      nghi = NGHI;
    })().catch(function(e) {
      loiCuoi = e;
      matPhien(e);
      if (e.trangThai != 401) { nghi = Math.min(nghi * 2, NGHI_LAU); setTimeout(function() { hen(nghi); }); }
      throw e;
    }).finally(function() { dangGui = null; bao(); });
    return dangGui;
  }

  // ---------- Lấy về ----------

  // Gộp các bài đổi trên máy chủ từ lần lấy trước vào máy này. Trả về số bài đã đổi.
  async function lay() {
    let dem = 0;
    for (;;) {
      let e = em();
      if (!e || e.het) return dem;
      let r;
      try {
        r = await SRAMayChu.goi('GET', '/em/bai?tu=' + (e.tu || 0) + '&sau=' + encodeURIComponent(e.sau || ''), { token: e.token });
      } catch (l) { loiCuoi = l; matPhien(l); bao(); throw l; }
      let c = cho(), sau = em();
      if (!sau || sau.id != e.id) return dem;     // đã rời lớp trong lúc chờ
      let duoc = r.bai.every(function(b) {
        let ghiDuoc = td.nhanVe(b.id, SRAKetQua.gopBanGhi(td.tatCa()[b.id], b.banGhi), c[b.id] ? undefined : { ma: b.ma, xe: b.xe });
        if (ghiDuoc) { dem++; sau.tu = b.capNhat; sau.sau = b.id; }
        return ghiDuoc;
      });
      ghi(KHOA_EM, sau);
      if (!duoc || !r.con) return dem;
    }
  }

  // ---------- Vào và rời lớp ----------

  // phien: kết quả của /vao-lop. giuBaiCu: gửi cả bài đã có trên máy này.
  function vao(phien, giuBaiCu) {
    let cu = doc(KHOA_EM);
    if (!cu || cu.id != phien.id) {
      if (!giuBaiCu) td.xoaTatCa();
      ghi(KHOA_CHO, null);
    }
    let ok = ghi(KHOA_EM, { token: phien.token, id: phien.id, bietDanh: phien.bietDanh, lop: phien.lop });
    if (giuBaiCu) {
      let c = cho();
      Object.keys(td.tatCa()).concat(td.baiCoMa()).forEach(function(id) { if (SRAKetQua.laMaBai(id)) c[id] = c[id] || Date.now(); });
      ghi(KHOA_CHO, c);
    }
    loiCuoi = null;
    nghi = NGHI;
    return ok;
  }

  // Xóa bài trên máy này để bạn khác dùng. Bài đã lưu ở lớp còn nguyên.
  function roi() {
    let e = doc(KHOA_EM);
    clearTimeout(henGio);
    if (e && !e.het) SRAMayChu.goi('POST', '/roi', { token: e.token, roiTrang: true }).catch(function() {});
    ghi(KHOA_EM, null);
    ghi(KHOA_CHO, null);
    td.xoaTatCa();
    bao();
  }

  if (SRAMayChu.bat) {
    td.khiDoi = daDoi;
    if (em() && soCho()) hen(1000);
    window.addEventListener('online', function() { if (em() && soCho()) { nghi = NGHI; hen(1000); } });
    // Đóng trang giữa chừng: gửi vội một lần. Hàng chờ vẫn còn nên hỏng cũng không mất bài.
    window.addEventListener('pagehide', function() {
      let e = em(), c = cho();
      if (!e || e.het || !Object.keys(c).length) return;
      let nhom = mocNhom(c);
      if (JSON.stringify(nhom).length < 30000) SRAMayChu.goi('POST', '/em/bai', { token: e.token, than: { bai: nhom }, roiTrang: true }).catch(function() {});
    });
  }

  return {
    em: em, soCho: soCho, gui: gui, lay: lay, vao: vao, roi: roi,
    loi: function() { return loiCuoi; },
    nghe: function(h) { nghe.push(h); },
  };
})();
