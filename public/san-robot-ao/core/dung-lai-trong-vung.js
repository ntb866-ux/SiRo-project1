// Sân Robot Ảo – điều kiện "dừng lại trong từng vùng đủ N giây" (bài Sleep, Maze của GEARS).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dùng trong tệp bài:
//   { "loai": "dungLaiTrongCacVung", "vung": ["o1", "o2"], "giay": 1, "theoThuTu": false }
// Đạt khi, với từng vùng trong danh sách, có một lúc robot ĐỨNG YÊN liên tục ít nhất `giay`
// giây (mặc định 1) mà tâm quay nằm trong vùng. `theoThuTu: true` thì thứ tự các vùng
// "dừng đủ" phải đúng thứ tự danh sách.
// Trong lúc chạy, vùng có trong điều kiện này đổi màu: vàng khi robot vào, xanh khi đã dừng đủ.
//
// Tệp này bọc startSim/render của SRA.world (không sửa challenge-engine.js) và thêm
// SRA.luat.dungLaiTrongCacVung. Dữ liệu lượt chạy để ở SRA.dungLai.

(function() {
  let w = SRA.world;
  if (!w || w.daGanDungLai) return;
  w.daGanDungLai = true;

  // Robot coi là đứng yên khi cả hai bánh quay chậm hơn ngưỡng này (độ/giây),
  // cùng ngưỡng với khung chấm (challenge-engine.js)
  const NGUONG_DUNG = 5;
  const MAU_VAO = 'ffff0070';
  const MAU_XONG = '00ff0070';

  SRA.dungLai = { tDung: {}, tDungMax: {}, daDu: new Set(), thuTu: [], mesh: {}, mauVao: new Set() };

  // Tên các vùng mà bài này dùng trong điều kiện dừng lại (để tô màu)
  function vungTheoDoi() {
    let bai = SRA.bai || {};
    let ds = new Set();
    let them = function(dk) {
      if (dk && dk.loai == 'dungLaiTrongCacVung') [].concat(dk.vung || []).forEach(v => ds.add(v));
    };
    (bai.mucTieu || []).forEach(them);
    (bai.sao || []).forEach(s => (s.dieuKien || []).forEach(them));
    return ds;
  }

  // Tìm tấm vùng do dungOptionsSan vẽ: vật thể mỏng ở tâm (x, y) của vùng
  function timMesh(v) {
    for (let m of babylon.scene.meshes) {
      if (!m.id || m.id.indexOf('worldBaseObject') != 0) continue;
      let p = m.absolutePosition;
      if (Math.abs(p.x - v.x) < 0.01 && Math.abs(p.z - v.y) < 0.01 && p.y < 0.5) return m;
    }
    return null;
  }

  function toMau(ten, mau) {
    let m = SRA.dungLai.mesh[ten];
    if (m && babylon.getMaterial) babylon.setMaterial(m, babylon.getMaterial(babylon.scene, mau));
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    let kq = startGoc.apply(this, arguments);
    let dl = { tDung: {}, tDungMax: {}, daDu: new Set(), thuTu: [], mesh: {}, mauVao: new Set() };
    SRA.dungLai = dl;
    let vung = (SRA.baiHienTai && SRA.baiHienTai().vung) || {};
    for (let ten of vungTheoDoi()) {
      if (vung[ten] && !vung[ten].an) dl.mesh[ten] = timMesh(vung[ten]);
    }
    return kq;
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    let kq = renderGoc.apply(this, arguments);
    if (w.trangThai != 'dang-chay' || !robot.body || !SRA.bai) return kq;
    let dl = SRA.dungLai;
    let vung = SRA.baiHienTai().vung || {};
    let vt = w.viTriRobot();
    let l = robot.leftWheel ? Math.abs(robot.leftWheel.speed) : 0;
    let r = robot.rightWheel ? Math.abs(robot.rightWheel.speed) : 0;
    let dungYen = l < NGUONG_DUNG && r < NGUONG_DUNG;
    for (let ten in vung) {
      if (!SRA.trongVung(vung[ten], vt.x, vt.y)) { dl.tDung[ten] = 0; continue; }
      if (!dl.mauVao.has(ten) && !dl.daDu.has(ten)) { dl.mauVao.add(ten); toMau(ten, MAU_VAO); }
      if (dl.daDu.has(ten)) continue;
      dl.tDung[ten] = dungYen ? (dl.tDung[ten] || 0) + delta / 1000 : 0;
      // lần dừng lâu nhất ở mỗi vùng, để chấm các điều kiện có số giây khác nhau
      dl.tDungMax[ten] = Math.max(dl.tDungMax[ten] || 0, dl.tDung[ten]);
      // tô xanh khi đã đủ số giây của điều kiện chặt nhất nhắc tới vùng này
      let can = SRA.giayDungLaiCan(ten);
      if (dl.tDung[ten] >= can) {
        dl.daDu.add(ten);
        dl.thuTu.push(ten);
        toMau(ten, MAU_XONG);
      }
    }
    return kq;
  };

  // Số giây phải dừng ở vùng `ten`: lớn nhất trong các điều kiện có nhắc tới vùng đó
  SRA.giayDungLaiCan = function(ten) {
    let bai = SRA.bai || {};
    let can = 0;
    let xet = function(dk) {
      if (dk && dk.loai == 'dungLaiTrongCacVung' && [].concat(dk.vung || []).includes(ten)) {
        can = Math.max(can, typeof dk.giay == 'number' ? dk.giay : 1);
      }
    };
    (bai.mucTieu || []).forEach(xet);
    (bai.sao || []).forEach(s => (s.dieuKien || []).forEach(xet));
    return can || 1;
  };

  SRA.luat.dungLaiTrongCacVung = {
    moTa: function(dk) {
      let giay = typeof dk.giay == 'number' ? dk.giay : 1;
      let ten = [].concat(dk.vung || []).map(v => SRA.tenVung({ vung: (SRA.baiHienTai().vung || {}) }, v));
      return sraT('Dừng lại ít nhất ' + giay + ' giây trong ' + (ten.length > 1 ? 'từng ô: ' : '') + ten.join(', ') + (dk.theoThuTu ? ' (đúng thứ tự)' : ''),
        'Stop for at least ' + giay + ' s in ' + (ten.length > 1 ? 'each box: ' : '') + ten.join(', ') + (dk.theoThuTu ? ' (in order)' : ''));
    },
    kiemTra: function(dk, ctx) {
      let dl = SRA.dungLai || {};
      let giay = typeof dk.giay == 'number' ? dk.giay : 1;
      let ds = [].concat(dk.vung || []);
      let max = dl.tDungMax || {};
      let thieu = ds.filter(v => !((max[v] || 0) >= giay));
      if (thieu.length) {
        let v = thieu[0];
        let t = max[v] || 0;
        let daVao = ctx.daVao && ctx.daVao.has(v);
        return {
          dat: false,
          lyDo: !daVao
            ? sraT('Robot chưa vào ' + SRA.tenVung(ctx, v) + '.', 'The robot never entered ' + SRA.tenVung(ctx, v) + '.')
            : sraT('Robot vào ' + SRA.tenVung(ctx, v) + ' nhưng chỉ đứng yên ' + t.toFixed(1).replace('.', ',') + ' giây, cần ' + giay + ' giây. Thử thêm khối "đợi … giây".',
              'The robot entered ' + SRA.tenVung(ctx, v) + ' but only stood still for ' + t.toFixed(1) + ' s, needs ' + giay + ' s. Try a "wait … seconds" block.')
        };
      }
      if (dk.theoThuTu) {
        let thuTu = (dl.thuTu || []).filter(v => ds.includes(v));
        if (thuTu.join('|') != ds.join('|')) {
          return { dat: false, lyDo: sraT('Robot dừng ở các ô chưa đúng thứ tự.', 'The robot stopped in the boxes in the wrong order.') };
        }
      }
      return { dat: true, lyDo: sraT('Robot đã dừng đủ ' + giay + ' giây trong từng ô.', 'The robot stopped for ' + giay + ' s in every box.') };
    }
  };
})();
