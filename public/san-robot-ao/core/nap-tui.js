// Sân Robot Ảo – người nạp túi: đặt từng túi vào vùng nạp trong lúc chương trình đang chạy (chặng "Thi túi đậu").
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài (mỗi phiên bản sân bienThe ghi đè được):
//
//   "napTui": { "vung": "vungNap", "vatThe": [1, 2, 3], "cach": 26 }
//       Các vật thể đó lúc đầu nằm chờ trên giá. Khi vùng nạp không còn vật nào VÀ xe đã lùi ra, trục bánh
//       cách tâm vùng ít nhất `cach` cm (mặc định 26), thì người nạp đặt vật kế tiếp, đúng thứ tự ghi, vào giữa vùng.
//       Vật đang được nam châm giữ phía trên vùng vẫn tính là "vùng chưa trống". Cả vật không ghi trong
//       danh sách (túi có sẵn trong vùng lúc đầu) cũng được xét, miễn là vật đẩy được (có khối lượng).
//       Thêm "cho": 5 (hoặc mảng, mỗi túi một số) thì người nạp chậm tay: chờ thêm chừng đó giây rồi mới đặt.
//       Trong lúc đó xe quay lại đứng chờ ở vùng nạp cũng được: túi được đẩy sát mặt sân vào dưới nam châm.
//
//   "tuiPhaiNha": true
//       Vật còn dính nam châm của xe thì chưa được tính điểm (trường diemSo).
//
// Điều kiện chấm thêm:
//   { "loai": "xongTrongKhoang", "tu": 68, "den": 100 }
//       Xe tự làm xong trong khoảng đó (giây): sớm hơn là bỏ phí thời gian, muộn hơn là quá giờ.

(function() {
  let w = SRA.world;
  if (!w || SRA.napTui) return;

  const THOI_GIAN_DAT = 0.4, CAO_NHAC = 9;      // giây, cm: tay người nạp đưa túi từ giá sang vùng
  let NT = SRA.napTui = { daNap: 0 };
  let tTrong = 0, daLui = false;                // giây: vùng nạp đã trống bao lâu; xe đã lùi ra khỏi vùng chưa
  let dangDat = null;                           // { m, tu, den, t }

  function truong(ten) {
    let bai = SRA.bai;
    if (!bai) return null;
    let bt = (SRA.soBienThe != null && bai.bienThe) ? bai.bienThe[SRA.soBienThe] : null;
    return bt && bt[ten] !== undefined ? bt[ten] : bai[ten];
  }

  function dangDinh(m) {
    return (robot.components || []).some((c) => c && c.vatDangHut && c.vatDangHut().some((v) => v.mesh === m));
  }

  function vungTrong(v) {
    let ds = SRA.baiHienTai().vatThe || [];
    for (let i = 0; i < ds.length; i++) {
      if (!ds[i].physicsOptions || typeof ds[i].physicsOptions != 'object' || !ds[i].physicsOptions.mass) continue;
      let p = SRA.viTriVatThe(i);
      if (p && SRA.trongVung(v, p.x, p.y)) return false;
    }
    return true;
  }

  function datVat(m, x, y, z) {
    m.position.set(x, z, y);
    m.rotationQuaternion = BABYLON.Quaternion.Identity();
    m.computeWorldMatrix(true);
    let imp = m.physicsImpostor;
    if (!imp) return;
    imp.setLinearVelocity(BABYLON.Vector3.Zero());
    imp.setAngularVelocity(BABYLON.Vector3.Zero());
    if (imp.wakeUp) imp.wakeUp();
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    NT.daNap = 0;
    tTrong = 0;
    daLui = false;
    dangDat = null;
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    let nap = truong('napTui');
    if (!nap || w.trangThai != 'dang-chay' || !robot.body) return kq;
    let v = (SRA.baiHienTai().vung || {})[nap.vung];
    if (!v) return kq;

    if (dangDat) {
      let d = dangDat, p = Math.min(1, (d.t += delta / 1000) / THOI_GIAN_DAT);
      datVat(d.m, d.tu.x + p * (v.x - d.tu.x), d.tu.y + p * (v.y - d.tu.y),
        d.sat ? (p < 0.25 ? d.tu.z : d.cao) : d.tu.z + p * (d.cao - d.tu.z) + CAO_NHAC * 4 * p * (1 - p));
      if (p == 1) dangDat = null;
      return kq;
    }
    if (NT.daNap >= nap.vatThe.length) return kq;
    if (!vungTrong(v)) return kq;
    let xe = w.viTriRobot(), gan = Math.hypot(xe.x - v.x, xe.y - v.y) < (nap.cach || 26);
    if (!gan) daLui = true;
    if (!daLui) return kq;
    let cho = Array.isArray(nap.cho) ? nap.cho[NT.daNap] : nap.cho;
    if ((tTrong += delta / 1000) < (cho || 0)) return kq;
    tTrong = 0;
    daLui = false;
    let i = nap.vatThe[NT.daNap++], m = SRA.meshVatTheBai(i);
    if (m) dangDat = { m: m, tu: SRA.viTriVatThe(i), cao: m.getBoundingInfo().boundingBox.extendSize.y + 0.05, t: 0, sat: gan };
    return kq;
  };

  SRA.luat.xongTrongKhoang = {
    moTa: (dk) => dk.moTa || sraT('Làm xong trong khoảng từ giây ' + dk.tu + ' đến giây ' + dk.den, 'Finish between second ' + dk.tu + ' and second ' + dk.den),
    kiemTra: function(dk, ctx) {
      let t = Math.round(ctx.thoiGian * 10) / 10;
      return { dat: t >= dk.tu && t <= dk.den, lyDo: t < dk.tu ? sraT('Xe nghỉ từ giây ' + t + ', còn thừa giờ cho một chuyến nữa.', 'The car stopped at second ' + t + ', with time left for another trip.')
        : t > dk.den ? sraT('Hết giờ mà xe chưa làm xong.', 'Time ran out before the car finished.') : sraT('Xong ở giây ' + t + '.', 'Finished at second ' + t + '.') };
    }
  };

  // Vật còn dính nam châm: coi như không thấy vật khi tính điểm
  let tinhDiemGoc = SRA.tinhDiem;
  SRA.tinhDiem = function() {
    if (!truong('tuiPhaiNha')) return tinhDiemGoc.apply(this, arguments);
    let viTriGoc = SRA.viTriVatThe;
    SRA.viTriVatThe = (i) => dangDinh(SRA.meshVatTheBai(i)) ? null : viTriGoc(i);
    try { return tinhDiemGoc.apply(this, arguments); } finally { SRA.viTriVatThe = viTriGoc; }
  };
})();
