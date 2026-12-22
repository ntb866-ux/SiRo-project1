// Sân Robot Ảo – dòng nước chảy đẩy xe đi (bài thuyền qua sông).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài (mỗi phiên bản sân trong bienThe ghi đè được):
//   "dongNuoc": [ { "vung": "song", "vx": 9, "vy": 0 } ]
//       Khi điểm giữa hai bánh nằm trong vùng `vung`, cả xe bị mang theo với vận tốc (vx, vy) cm/s
//       (x sang phải, y lên trên). Chỉ có tác dụng trong lúc lượt chạy đang diễn ra.
//   "hienVecto": true
//       Vẽ ba mũi tên trên xe: trắng = vận tốc so với nước, xanh = vận tốc dòng nước, đỏ = vận tốc so với bờ.
//
// Cách làm: mỗi khung hình dời mọi vật thể của xe đi v·Δt, không đặt lực. Bánh lăn trên hệ quy chiếu đang trôi,
// nên số vòng bánh (khối "đi tới … cm") đo quãng đường SO VỚI NƯỚC, còn vị trí trên sân là SO VỚI BỜ.
// Đó đúng là công thức cộng vận tốc: v(xe–bờ) = v(xe–nước) + v(nước–bờ). Hướng xe không bị nước làm quay.
//
// Dòng bảng số đo thêm: tocDoNuoc (tốc độ so với nước), tocDoDong (tốc độ dòng nước), tocDoBo (tốc độ so với bờ).

(function() {
  let w = SRA.world;
  if (!w || w.daGanDongNuoc) return;
  w.daGanDongNuoc = true;

  const TI_LE = 2.2;          // cm mũi tên cho mỗi cm/s
  const CAO = 24;             // cm: mũi tên nằm trên nóc xe
  let truoc = null;           // vị trí xe ở khung hình trước
  let vBo = [0, 0];           // vận tốc so với bờ, đã làm mượt
  let vDong = [0, 0];         // vận tốc dòng nước tại chỗ xe
  let muiTen = null;

  function truong(ten) {
    let bai = SRA.bai;
    if (!bai) return null;
    let bt = (SRA.soBienThe != null && bai.bienThe) ? bai.bienThe[SRA.soBienThe] : null;
    return bt && bt[ten] !== undefined ? bt[ten] : bai[ten];
  }

  function dongTai(x, y) {
    let vung = SRA.baiHienTai().vung || {}, v = [0, 0];
    for (let d of (truong('dongNuoc') || [])) {
      if (vung[d.vung] && SRA.trongVung(vung[d.vung], x, y)) { v[0] += d.vx || 0; v[1] += d.vy || 0; }
    }
    return v;
  }

  // Các vật thể vật lí của xe: vật có khối lượng và không phải đồ vật của sân
  function vatCuaXe() {
    return babylon.scene.getPhysicsEngine().getImpostors().filter(function(i) {
      return i.mass > 0 && !i.parent && !(i.object.id && String(i.object.id).indexOf('worldBaseObject') == 0);
    });
  }

  function taoMuiTen(mau) {
    let s = babylon.scene;
    let vl = new BABYLON.StandardMaterial('sraVecto', s);
    vl.diffuseColor = vl.emissiveColor = BABYLON.Color3.FromHexString(mau);
    vl.disableLighting = true;
    let than = BABYLON.MeshBuilder.CreateBox('sraVecto', { size: 1 }, s);
    let dau = BABYLON.MeshBuilder.CreateCylinder('sraVecto', { diameterTop: 0, diameterBottom: 5, height: 6, tessellation: 16 }, s);
    let goc = new BABYLON.TransformNode('sraVecto', s);
    for (let m of [than, dau]) {
      m.material = vl;
      m.parent = goc;
      m.isPickable = false;
      m.ultrasonicDetection = m.laserDetection = 'invisible';
    }
    dau.rotation.x = Math.PI / 2;
    // Từ điểm (x, y) theo vectơ (dx, dy), tính bằng cm trên sân
    goc.dat = function(x, y, dx, dy, cao) {
      let l = Math.hypot(dx, dy);
      goc.setEnabled(l > 3);
      if (l <= 3) return;
      let than_ = Math.max(0.1, l - 6);
      than.scaling.set(1.6, 0.6, than_);
      than.position.z = than_ / 2;
      dau.position.z = l - 3;
      goc.position.set(x, cao, y);
      goc.rotation.y = Math.atan2(dx, dy);
    };
    return goc;
  }

  function veVecto(vt) {
    if (!muiTen || muiTen.scene !== babylon.scene) {
      muiTen = { scene: babylon.scene, nuoc: taoMuiTen('#FFFFFF'), dong: taoMuiTen('#0B3FA8'), bo: taoMuiTen('#E02424') };
    }
    let hien = w.trangThai == 'dang-chay' && (vDong[0] || vDong[1]);
    let k = hien ? TI_LE : 0;
    let nx = (vBo[0] - vDong[0]) * k, ny = (vBo[1] - vDong[1]) * k;
    muiTen.nuoc.dat(vt.x, vt.y, nx, ny, CAO);
    muiTen.dong.dat(vt.x + nx, vt.y + ny, vDong[0] * k, vDong[1] * k, CAO);
    muiTen.bo.dat(vt.x, vt.y, vBo[0] * k, vBo[1] * k, CAO + 1);
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    truoc = null;
    vBo = [0, 0];
    vDong = [0, 0];
    return startGoc.apply(this, arguments);
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (!SRA.bai || !robot.body || !truong('dongNuoc')) return kq;
    let vt = w.viTriRobot(), dt = delta / 1000;
    if (w.trangThai == 'dang-chay' && dt > 0) {
      if (truoc) {
        vBo[0] += 0.15 * ((vt.x - truoc.x) / dt - vBo[0]);
        vBo[1] += 0.15 * ((vt.y - truoc.y) / dt - vBo[1]);
      }
      truoc = { x: vt.x, y: vt.y };
      vDong = dongTai(vt.x, vt.y);
      if (vDong[0] || vDong[1]) {
        for (let i of vatCuaXe()) {
          i.object.position.x += vDong[0] * dt;
          i.object.position.z += vDong[1] * dt;
        }
      }
    } else {
      vBo = [0, 0];
      vDong = [0, 0];
    }
    if (SRA.bai.hienVecto) veVecto(vt);
    return kq;
  };

  if (SRA.soDo) {
    let nhom = sraT('Dòng nước', 'Current');
    [
      { id: 'tocDoNuoc', ten: sraT('Tốc độ so với nước', 'Speed through water'), doc: () => Math.hypot(vBo[0] - vDong[0], vBo[1] - vDong[1]) },
      { id: 'tocDoDong', ten: sraT('Tốc độ dòng nước', 'Current speed'), doc: () => Math.hypot(vDong[0], vDong[1]) },
      { id: 'tocDoBo', ten: sraT('Tốc độ so với bờ', 'Speed over ground'), doc: () => Math.hypot(vBo[0], vBo[1]) },
    ].forEach((d) => SRA.soDo.them(Object.assign({ donVi: 'cm/s', soLe: 1, nhom: nhom }, d)));
  }
})();
