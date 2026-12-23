// Sân Robot Ảo – khung bàn thi đấu dùng chung cho mọi sân: thành xanh mực, nẹp trắng, bốn góc cam,
// biển tên bài ở cạnh trước và nền ngoài sáng.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Khung chỉ để nhìn: vẽ thêm sau khi sân và xe đã nạp xong, nên tệp sân không phải sửa.
//  - Không có vật lí: xe vẫn chạm vào tường thật của sân (được ốp một lớp mỏng), hoặc rơi khỏi sân treo như cũ.
//  - Cảm biến không thấy khung: mọi tấm đều từ chối tia (laze, siêu âm, mắt dò line) và được tạo sau khi
//    camera của cảm biến đã lập danh sách vật nhìn thấy. Đổi màu khung không làm lệch số đo của bài.
//
// Dấu trên mặt sân cũng vẽ ở đây, giống nhau ở mọi bài và cảm biến cũng không thấy:
//  - xuất phát: khung xanh dương, mũi nhọn chỉ hướng xe (từ viTriBatDau);
//  - đích: khung xanh lá có dải ca rô (vùng của điều kiện dungTrongVung);
//  - vùng cấm: viền sọc đỏ trắng (khongVaoVung);  - ô nút mở cổng: khung vàng có vòng tròn ("cong").
// Vùng ghi "an": true không được đánh dấu, vì ở nhiều bài chỗ đó là đáp án học sinh phải tìm.
// Đích in sẵn trong ảnh nền, ai cũng thấy, thì ghi hình chữ nhật của ô in vào "dauDich" của bài.
//
// Sân có tường: ốp ngoài tường. Sân không tường (sân treo, mặt bàn): đặt sân vào một khay có đáy chìm.

var SRA = window.SRA || {};
window.SRA = SRA;

SRA.khungSan = new function() {
  let self = this;
  const MAU = { nen: '#A2B3C3', thanh: '#1E3A5F', nep: '#F4F6F8', goc: '#F59E0B', day: '#22304A' };
  const DAY_TUONG = 4.5, CAO_TUONG = 7.7;   // cm, như tường của các sân
  const OP = 0.06;                          // cm: lớp ốp nhô ra khỏi mặt tường
  const LE_KHAY = 15;                       // cm: khoảng trống giữa sàn treo và thành khay
  const DAY_KHAY = -30;                     // cm: đáy khay
  this.kichThuoc = null;                    // { x, z, rong, dai, khay } của lòng khung, cm

  function vatLieu(scene, ten, tuSang) {
    let m = new BABYLON.StandardMaterial('sraKhung_' + ten, scene);
    m.diffuseColor = BABYLON.Color3.FromHexString(MAU[ten]);
    m.specularColor = new BABYLON.Color3(0, 0, 0);
    m.emissiveColor = m.diffuseColor.scale(tuSang);
    return m;
  }

  // Tấm chỉ để nhìn: tia của cảm biến, chuột đều đi xuyên qua
  function chiDeNhin(m) {
    m.sraKhung = true;
    m.isPickable = false;
    m.intersects = () => new BABYLON.PickingInfo();
    m.freezeWorldMatrix();
    return m;
  }

  function hop(scene, vl, x, y0, y1, z, rong, dai) {
    let m = BABYLON.MeshBuilder.CreateBox('sraKhung', { width: rong, height: y1 - y0, depth: dai }, scene);
    m.position.set(x, (y0 + y1) / 2, z);
    m.material = vl;
    return chiDeNhin(m);
  }

  // Hình chữ nhật bao các tấm sàn (sân không tường)
  function baoSan(scene) {
    let b = null;
    scene.meshes.forEach(function(m) {
      if (m.name != 'box' && !/^worldBaseObject_/.test(m.id)) return;
      let h = m.getBoundingInfo().boundingBox, a = h.minimumWorld, c = h.maximumWorld;
      if (!m.getTotalVertices() || a.y > -0.5 || c.y > 0.5) return;      // chỉ tính sàn, không tính vật đặt trên sàn
      b = b ? { x0: Math.min(b.x0, a.x), x1: Math.max(b.x1, c.x), z0: Math.min(b.z0, a.z), z1: Math.max(b.z1, c.z) }
        : { x0: a.x, x1: c.x, z0: a.z, z1: c.z };
    });
    return b;
  }

  function bienTen(scene, k) {
    let bai = SRA.bai, chu = sraT(bai.tieuDe, bai.tieuDeEn || bai.tieuDe);
    const PX = 16, CAO = 9;
    let rong = Math.min(k.rong * 0.8, 150);
    let t = new BABYLON.DynamicTexture('sraKhung_bien', { width: Math.round(rong * PX), height: CAO * PX }, scene, true);
    let c = t.getContext(), W = Math.round(rong * PX), H = CAO * PX;
    c.fillStyle = MAU.nep;
    c.fillRect(0, 0, W, H);
    let co = 5.6 * PX;
    const phong = () => { c.font = '700 ' + co + 'px "Be Vietnam Pro", "Segoe UI", Roboto, Arial, sans-serif'; };
    phong();
    let day = c.measureText(chu).width, toiDa = W - 4 * PX;
    if (day > toiDa) { co *= toiDa / day; phong(); }
    c.fillStyle = MAU.thanh;
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    c.fillText(chu, W / 2, H / 2);
    t.update();
    let m = BABYLON.MeshBuilder.CreateGround('sraKhung', { width: rong, height: CAO }, scene);
    let vl = new BABYLON.StandardMaterial('sraKhung_bien', scene);
    vl.emissiveTexture = t;
    vl.disableLighting = true;
    m.material = vl;
    // Biển nghiêng 35° ra phía người xem, mép trên tựa vào mép ngoài của thành
    let nghieng = 35 * Math.PI / 180;
    m.rotation.x = -nghieng;
    m.position.set(k.x, CAO_TUONG - CAO / 2 * Math.sin(nghieng), k.z - k.dai / 2 - DAY_TUONG - 0.4 - CAO / 2 * Math.cos(nghieng));
    chiDeNhin(m);
  }

  // Tấm trong suốt nằm sát mặt sân; ve(c, rong, dai) vẽ theo cm, gốc ở góc trên trái
  function dan(scene, x, y, rong, dai, goc, cao, ve) {
    const PX = Math.min(16, 1600 / Math.max(rong, dai));
    let t = new BABYLON.DynamicTexture('sraKhung_dau', { width: Math.round(rong * PX), height: Math.round(dai * PX) }, scene, true);
    let c = t.getContext();
    c.scale(PX, PX);
    c.lineJoin = 'round';
    ve(c, rong, dai);
    t.hasAlpha = true;
    t.update();
    let m = BABYLON.MeshBuilder.CreateGround('sraKhung', { width: rong, height: dai }, scene);
    let vl = new BABYLON.StandardMaterial('sraKhung_dau', scene);
    vl.emissiveTexture = t;
    vl.opacityTexture = t;
    vl.disableLighting = true;
    m.material = vl;
    m.position.set(x, cao, y);
    m.rotation.y = (goc || 0) * Math.PI / 180;
    chiDeNhin(m);
  }

  function khungBo(c, r, d, mau, nen) {
    c.beginPath();
    c.roundRect(0.7, 0.7, r - 1.4, d - 1.4, 2);
    if (nen) { c.fillStyle = nen; c.fill(); }
    c.strokeStyle = mau;
    c.lineWidth = 1;
    c.stroke();
  }

  function veXuatPhat(c, r, d) {
    c.beginPath();
    c.moveTo(1, 7); c.lineTo(r / 2, 1); c.lineTo(r - 1, 7); c.lineTo(r - 1, d - 1); c.lineTo(1, d - 1);
    c.closePath();
    c.fillStyle = 'rgba(37, 99, 235, 0.14)';
    c.fill();
    c.strokeStyle = '#2563EB';
    c.lineWidth = 1;
    c.stroke();
  }

  function veDich(coChu) {
    return function(c, r, d) {
      khungBo(c, r, d, '#15803D');
      let n = Math.floor((r - 4) / 1.6), o = (r - 4) / n;           // hai hàng ca rô ở mép dưới
      if (d >= 14) for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) {
        c.fillStyle = (i + j) % 2 ? '#FFFFFF' : '#15803D';
        c.fillRect(2 + i * o, d - 2 - (j + 1) * o, o, o);
      }
      if (!coChu || r < 16 || d < 16) return;
      let co = Math.min(6, r / 4.5);
      c.font = '700 ' + co + 'px "Be Vietnam Pro", "Segoe UI", Roboto, Arial, sans-serif';
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      c.fillStyle = '#14532D';
      c.fillText(sraT('ĐÍCH', 'GOAL'), r / 2, d / 2 - 0.5);
    };
  }

  function veCam(c, r, d) {
    c.lineWidth = 1.8;
    c.strokeStyle = '#FFFFFF';
    c.strokeRect(1, 1, r - 2, d - 2);
    c.strokeStyle = '#DC2626';
    c.setLineDash([4, 4]);
    c.strokeRect(1, 1, r - 2, d - 2);
  }

  function veNut(c, r, d) {
    khungBo(c, r, d, '#A16207');
    let b = Math.min(r, d) * 0.24;
    c.beginPath(); c.arc(r / 2, d / 2, b, 0, 2 * Math.PI); c.stroke();
    c.beginPath(); c.arc(r / 2, d / 2, b / 2, 0, 2 * Math.PI); c.fillStyle = '#A16207'; c.fill();
  }

  function dauTrenSan(scene) {
    let bai = SRA.baiHienTai(), vung = bai.vung || {}, daVe = {};
    let bd = Object.assign({ x: 0, y: 0, goc: 0 }, bai.viTriBatDau);
    let ve = function(ten, cao, kieu) {
      let v = vung[ten];
      if (!v || daVe[ten] || v.an || !(v.rong > 0 && v.dai > 0)) return;
      daVe[ten] = true;
      dan(scene, v.x, v.y, v.rong, v.dai, 0, cao, kieu(v));
    };
    let coXe = (v) => Math.abs(bd.x - v.x) < v.rong / 2 && Math.abs(bd.y - v.y) < v.dai / 2;
    let tenVung = (loai) => [].concat(...(bai.mucTieu || []).filter((d) => d.loai == loai).map((d) => d.vung));
    tenVung('dungTrongVung').forEach((ten) => ve(ten, 0.16, (v) => veDich(!coXe(v))));
    if (bai.dauDich) dan(scene, bai.dauDich.x, bai.dauDich.y, bai.dauDich.rong, bai.dauDich.dai, 0, 0.16, veDich(false));
    tenVung('khongVaoVung').forEach((ten) => ve(ten, 0.14, () => veCam));
    (bai.cong || []).forEach((g) => ve(g.vung, 0.14, () => veNut));
    dan(scene, bd.x, bd.y, 24, 25, bd.goc, 0.18, veXuatPhat);
  }

  this.dung = function(scene) {
    self.kichThuoc = null;
    scene.clearColor = BABYLON.Color4.FromColor3(BABYLON.Color3.FromHexString(MAU.nen), 1);
    if (!SRA.bai) return;
    let tuong = scene.meshes.filter((m) => /^wall(Top|Bottom|Left|Right)$/.test(m.id));
    let k, coTuong = tuong.length == 4;
    if (coTuong) {
      let b = tuong.map((m) => m.getBoundingInfo().boundingBox);
      let x1 = Math.max(...b.map((h) => h.maximumWorld.x)), z1 = Math.max(...b.map((h) => h.maximumWorld.z));
      k = { x: 0, z: 0, rong: 2 * (x1 - DAY_TUONG), dai: 2 * (z1 - DAY_TUONG) };
    } else {
      let b = baoSan(scene);
      if (!b) return;
      k = { x: (b.x0 + b.x1) / 2, z: (b.z0 + b.z1) / 2, rong: b.x1 - b.x0 + 2 * LE_KHAY, dai: b.z1 - b.z0 + 2 * LE_KHAY, khay: true };
    }
    self.kichThuoc = k;

    let thanh = vatLieu(scene, 'thanh', 0.25), nep = vatLieu(scene, 'nep', 0.2), goc = vatLieu(scene, 'goc', 0.25);
    let y0 = coTuong ? -10 : DAY_KHAY, T = DAY_TUONG, cx = k.rong / 2 + T / 2, cz = k.dai / 2 + T / 2;
    for (let i of [-1, 1]) {
      hop(scene, thanh, k.x, y0, CAO_TUONG + OP, k.z + i * cz, k.rong + 2 * T, T + 2 * OP);
      hop(scene, thanh, k.x + i * cx, y0, CAO_TUONG + OP, k.z, T + 2 * OP, k.dai);
      hop(scene, nep, k.x, CAO_TUONG, CAO_TUONG + 0.4, k.z + i * cz, k.rong + 2 * T, 1.6);
      hop(scene, nep, k.x + i * cx, CAO_TUONG, CAO_TUONG + 0.4, k.z, 1.6, k.dai + T);
      // Góc cam nhô ra phía ngoài, không lấn vào lòng sân
      for (let j of [-1, 1]) hop(scene, goc, k.x + i * (cx + 0.6), y0 - 0.2, CAO_TUONG + 1, k.z + j * (cz + 0.6), T + 1.4, T + 1.4);
    }
    if (!coTuong) hop(scene, vatLieu(scene, 'day', 0.3), k.x, DAY_KHAY - 1, DAY_KHAY, k.z, k.rong, k.dai);
    bienTen(scene, k);
    dauTrenSan(scene);
  };

  // Sân trong khay: góc nhìn toàn sân lấy trọn cái khay (sân có tường đã được datCamera chừa lề sẵn)
  let datCameraGoc = SRA.datCamera;
  SRA.datCamera = function(kieu) {
    let kq = datCameraGoc.apply(this, arguments), k = self.kichThuoc;
    if (kieu == 'toanSan' && k && k.khay) {
      let tiLe = babylon.canvas.width / babylon.canvas.height || 1;
      babylon.cameraArc.setTarget(new BABYLON.Vector3(k.x, 0, k.z));
      babylon.cameraArc.orthoRadius = Math.max(k.dai / 2 + 14, (k.rong / 2 + 8) / tiLe) * 2.5;
      babylon.zoomOrtho();
    }
    return kq;
  };

  let napGoc = babylon.loadMeshes;
  babylon.loadMeshes = function() {
    return napGoc.apply(this, arguments).then(function(kq) {
      try { self.dung(babylon.scene); } catch (e) { console.warn('[Sân Robot Ảo] Không vẽ được khung sân', e); }
      return kq;
    });
  };
}();
