// Sân Robot Ảo – chấm tư thế của xe: tập theo huấn luyện viên (hướng xe và góc tay), quay mặt về từng vật.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Điều kiện chấm thêm:
//   { "loai": "chuoiTuThe", "tuThe": [[45, 60], [45, 0]], "saiSo": 10, "giay": 0.3 }
//       Xe lần lượt giữ yên từng tư thế [hướng xe, góc tay] (độ; hướng tính như góc của sân, tay 0 là nằm ngang),
//       mỗi tư thế ít nhất `giay` giây, đúng thứ tự.
//   { "loai": "nhinTungVat", "vatThe": [0, 1, 2], "saiSo": 8, "giay": 0.6 }
//       Xe lần lượt quay mặt về từng vật rồi đứng yên ít nhất `giay` giây, đúng thứ tự.
//       "maxLech": 30 thì tâm xe không được rời chỗ xuất phát quá chừng đó cm.
//
// Trường thêm trong tệp bài:
//   "huanLuyenVien": { "x": 0, "y": 40, "nhip": 1.4 }
//       Dựng một robot huấn luyện viên đứng đối diện (mặt nhìn xuống), làm trước chuỗi tư thế của điều kiện chuoiTuThe,
//       mỗi tư thế `nhip` giây, lặp mãi. Nó là ẢNH TRONG GƯƠNG của xe: xe quay phải thì nó quay trái.
//   Vật thể mô hình ghi "tuSang": 0.4 thì tự sáng thêm chừng đó (0 đến 1), dùng cho mô hình .glb có màu tối.

(function() {
  let w = SRA.world;
  if (!w || w.daGanTuThe) return;
  w.daGanTuThe = true;

  const RAD = Math.PI / 180;
  let tt = {}, thay = null, dongHo = 0, nhun = [], dau = null;

  function dieuKien(loai) {
    let bai = SRA.bai || {};
    return (bai.mucTieu || []).concat(...(bai.sao || []).map((s) => s.dieuKien || [])).filter((dk) => dk.loai == loai);
  }
  function dungYen() { return [robot.leftWheel, robot.rightWheel].every((b) => !b || Math.abs(b.speed) < 6); }
  let tay = () => (robot.sraTacDong || []).find((t) => t.sraLoai == 'tay') || null;

  // ---------- Huấn luyện viên ----------
  function dungThay(h) {
    let s = babylon.scene, goc = new BABYLON.TransformNode('sraThay', s);
    goc.position.set(h.x, 0, h.y);
    let vl = (mau) => babylon.getMaterial(s, mau);
    let hop = function(kt, vt, mau, cha) {
      let m = BABYLON.MeshBuilder.CreateBox('sraThay', { width: kt[0], height: kt[1], depth: kt[2] }, s);
      m.position.set(...vt); m.parent = cha || goc; m.material = vl(mau); m.isPickable = false;
      return m;
    };
    hop([10, 5, 17], [0, 5, 4], '#7C3AED');
    hop([8.6, 1.6, 7], [0, 8.2, 3], '#1F2937');
    for (let x of [-1.9, 1.9]) hop([1.6, 1.6, 0.4], [x, 6.2, 12.7], '#F8FAFC');       // hai mắt ở mũi
    for (let x of [-6, 6]) {
      let b = BABYLON.MeshBuilder.CreateCylinder('sraThay', { diameter: 6.4, height: 1.8 }, s);
      b.rotation.z = Math.PI / 2; b.position.set(x, 3.2, 0); b.parent = goc; b.material = vl('#1F2937'); b.isPickable = false;
    }
    let vai = new BABYLON.TransformNode('sraThayVai', s);
    vai.parent = goc; vai.position.set(0, 7.6, 12.4);
    hop([1.6, 1.2, 9], [0, 0, 4.5], '#F59E0B', vai);
    hop([3, 2, 2], [0, 0, 9.5], '#DC2626', vai);
    return { scene: s, goc: goc, vai: vai, h: 0, t: 0 };
  }
  function dienThay(giay) {
    let h = SRA.bai.huanLuyenVien, dk = dieuKien('chuoiTuThe')[0];
    if (!h || !dk) { thay = null; return; }
    if (!thay || thay.scene != babylon.scene || thay.goc.isDisposed()) thay = dungThay(h);
    dongHo += giay;
    let nhip = h.nhip || 1.4, ds = dk.tuThe, i = Math.floor(dongHo / nhip) % (ds.length + 1);
    let dich = i < ds.length ? ds[i] : [0, 0], buoc = 130 * giay;
    let toi = (a, b) => Math.abs(b - a) <= buoc ? b : a + Math.sign(b - a) * buoc;
    let lech = ((dich[0] + 180) % 360 + 360) % 360 - 180;
    thay.h = toi(thay.h, lech); thay.t = toi(thay.t, dich[1]);
    thay.goc.rotation.y = (180 - thay.h) * RAD;
    thay.vai.rotation.x = -thay.t * RAD;
  }

  // Mô hình .glb nạp xong lúc nào thì làm sáng lúc đó, mỗi vật liệu một lần
  function lamSang() {
    ((SRA.baiHienTai ? SRA.baiHienTai() : SRA.bai) || {}).vatThe?.forEach(function(v, i) {
      let m = v.tuSang && SRA.meshVatTheBai(i);
      if (!m) return;
      m.getChildMeshes().forEach(function(c) {
        let vl = c.material;
        if (!vl || vl.sraTuSang) return;
        vl.sraTuSang = true;
        vl.emissiveTexture = vl.albedoTexture || null;
        vl.emissiveColor = vl.albedoTexture ? new BABYLON.Color3(v.tuSang, v.tuSang, v.tuSang) : (vl.albedoColor || BABYLON.Color3.Gray()).scale(v.tuSang);
      });
    });
  }

  // ---------- Theo dõi lượt chạy ----------
  // Mỗi điều kiện có tiến độ riêng (một bài có thể chấm hai mức chặt lỏng): i động tác đã xong, t giây đang giữ yên
  function moi() { return { rieng: {}, xa: 0 }; }
  function tienDo(dk) { let k = JSON.stringify([dk.tuThe || dk.vatThe, dk.saiSo, dk.giay]); return tt.rieng[k] = tt.rieng[k] || { i: 0, t: 0 }; }
  tt = moi();
  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    tt = moi();
    nhun = [];
    dongHo = 0;
    dau = null;
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (!SRA.bai || !robot.body) return kq;
    let giay = delta / 1000;
    lamSang();
    dienThay(giay);
    nhun = nhun.filter(function(n) {             // bạn vừa được chào thì nhún lên mừng
      n.t += giay;
      n.m.position.y = n.y + (n.t < 0.9 ? Math.abs(Math.sin(n.t / 0.3 * Math.PI)) * 5 : 0);
      return n.t < 0.9;
    });
    if (w.trangThai != 'dang-chay') return kq;
    let dsT = dieuKien('chuoiTuThe'), dsN = dieuKien('nhinTungVat');
    if (!dsT.length && !dsN.length) return kq;
    let vt = w.viTriRobot(), yen = dungYen();
    if (!dau) dau = vt;
    tt.xa = Math.max(tt.xa, Math.hypot(vt.x - dau.x, vt.y - dau.y));
    dsT.forEach(function(dk, thu) {
      let d = tienDo(dk), p = dk.tuThe[d.i], t = tay(), s = dk.saiSo || 10;
      if (!p) return;
      let khop = yen && t && Math.abs(t.speed) < 20 && Math.abs(SRA.hieuGoc(vt.goc, p[0])) <= s && Math.abs(t.position - p[1]) <= s;
      // Giơ tay đứng yên mà không khớp động tác cần làm (cũng không phải động tác vừa xong): tập sai, không tính tiếp
      let q = dk.tuThe[d.i - 1];
      let nhuCu = q && t && Math.abs(SRA.hieuGoc(vt.goc, q[0])) <= s && Math.abs(t.position - q[1]) <= s;
      let gioSai = yen && t && Math.abs(t.speed) < 20 && t.position > 20 && !khop && !nhuCu;
      d.tSai = gioSai ? (d.tSai || 0) + giay : 0;
      if (d.tSai >= (dk.giay || 0.3)) d.sai = true;
      if (d.sai) return;
      d.t = khop ? d.t + giay : 0;
      if (d.t < (dk.giay || 0.3)) return;
      d.i++; d.t = 0;
      if (thu == dsT.length - 1) bao(sraT('Đúng động tác ', 'Move ') + d.i + '/' + dk.tuThe.length + sraT('.', ' done.'));
    });
    dsN.forEach(function(dk, thu) {
      let d = tienDo(dk), i = dk.vatThe[d.i], p = i != null && SRA.viTriVatThe(i);
      if (!p) return;
      let huong = Math.atan2(p.x - vt.x, p.y - vt.y) / RAD;
      d.t = yen && Math.abs(SRA.hieuGoc(vt.goc, huong)) <= (dk.saiSo || 8) ? d.t + giay : 0;
      if (d.t < (dk.giay || 0.6)) return;
      d.i++; d.t = 0;
      if (thu) return;
      let m = SRA.meshVatTheBai(i);
      if (m) nhun.push({ m: m, y: m.position.y, t: 0 });
      bao(sraT('Đã mời ', 'Served ') + d.i + '/' + dk.vatThe.length + '.');
    });
    return kq;
  };
  function bao(chu) { if (SRA.giaoDien) SRA.giaoDien.hienTrangThai(chu, 'dang-chay'); }

  function tenVat(i) {
    let v = ((SRA.baiHienTai() || {}).vatThe || [])[i] || {};
    return v.ten ? sraT(v.ten, v.tenEn || v.ten) : sraT('bạn thứ ' + (i + 1), 'friend ' + (i + 1));
  }

  SRA.luat.chuoiTuThe = {
    moTa: (dk) => dk.moTa || sraT('Làm đúng ' + dk.tuThe.length + ' động tác theo thứ tự', 'Do all ' + dk.tuThe.length + ' moves in order'),
    kiemTra: function(dk) {
      if (!tay()) return { dat: false, lyDo: sraT('Xe chưa có cánh tay ở mũi (menu Robot → Lắp ráp xe).', 'The car has no arm at the front (Robot menu → Build car).') };
      let i = tienDo(dk).i, p = dk.tuThe[i];
      if (!p) return { dat: true, lyDo: sraT('Xe đã làm đúng cả chuỗi động tác.', 'The car did the whole routine.') };
      let sai = tienDo(dk).sai ? sraT(' Xe đã giơ tay sai bên hoặc sai góc ở động tác này.', ' The car raised its arm on the wrong side or at the wrong angle here.') : '';
      let h = SRA.hieuGoc(p[0], 0);
      let huong = Math.abs(h) < 1 ? sraT('nhìn thẳng', 'facing straight') : sraT('quay ' + (h > 0 ? 'phải ' : 'trái ') + Math.abs(h) + '°', 'turned ' + Math.abs(h) + '° ' + (h > 0 ? 'right' : 'left'));
      return { dat: false, lyDo: sraT('Đúng ' + i + '/' + dk.tuThe.length + ' động tác. Động tác thứ ' + (i + 1) + ' cần: ' + huong + ', tay ở ' + p[1] + '°.' + sai,
        i + '/' + dk.tuThe.length + ' moves done. Move ' + (i + 1) + ' needs: ' + huong + ', arm at ' + p[1] + '°.' + sai) };
    }
  };

  SRA.luat.nhinTungVat = {
    moTa: (dk) => dk.moTa || sraT('Quay mặt về từng bạn theo thứ tự', 'Face each friend in order'),
    kiemTra: function(dk) {
      if (dk.maxLech && tt.xa > dk.maxLech) return { dat: false, lyDo: sraT('Xe đã rời khỏi chỗ của mình.', 'The car left its spot.') };
      let i = tienDo(dk).i, n = dk.vatThe.length;
      return { dat: i >= n, lyDo: i >= n ? sraT('Xe đã quay mặt mời đủ các bạn.', 'The car faced every friend.') : sraT('Đã mời ' + i + '/' + n + '. Xe chưa đứng yên nhìn về phía ' + tenVat(dk.vatThe[i]) + '.', 'Served ' + i + '/' + n + '. The car never stood still facing ' + tenVat(dk.vatThe[i]) + '.') };
    }
  };
})();
