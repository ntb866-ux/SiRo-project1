// Sân Robot Ảo – khung bàn thi đấu dùng chung cho mọi sân: thành xanh mực, nẹp trắng, bốn góc cam,
// biển tên bài ở cạnh trước và nền ngoài sáng.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Khung chỉ để nhìn: vẽ thêm sau khi sân và xe đã nạp xong, nên tệp sân không phải sửa.
//  - Không có vật lí: xe vẫn chạm vào tường thật của sân (được ốp một lớp mỏng), hoặc rơi khỏi sân treo như cũ.
//  - Cảm biến không thấy khung: mọi tấm đều từ chối tia (laze, siêu âm, mắt dò line) và được tạo sau khi
//    camera của cảm biến đã lập danh sách vật nhìn thấy. Đổi màu khung không làm lệch số đo của bài.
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
