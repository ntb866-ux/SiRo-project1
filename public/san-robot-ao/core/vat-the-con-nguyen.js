// Sân Robot Ảo – điều kiện cho bài kiểu thảm nhiệm vụ (chặng "Luyện đề WRO"): vật không được làm xê dịch
// và tháp xếp chồng.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dùng trong tệp bài (vatThe là số thứ tự trong mảng "vatThe" của bài, vật của phiên bản sân nối tiếp sau):
//   { "loai": "vatTheConNguyen", "vatThe": [4, 5], "saiSo": 1.5 }
//       Lúc kết thúc, mọi vật còn ở chỗ ban đầu (tâm xê dịch không quá saiSo cm, mặc định 1.5) và chưa đổ.
//   { "loai": "thapDung", "vatThe": [0, 1, 2], "saiSo": 1.2 }
//       Lúc kết thúc, các vật chồng lên nhau đúng thứ tự ghi trong mảng (từ dưới lên), còn đứng thẳng,
//       tâm hai tầng kề nhau lệch ngang không quá saiSo cm (mặc định 1.2).
//
// Chỗ ban đầu được ghi ở khung hình đầu tiên của lượt chạy.

(function() {
  let w = SRA.world;
  if (!w || w.daGanVatTheConNguyen) return;
  w.daGanVatTheConNguyen = true;

  const NGHIENG = 20;      // nghiêng quá chừng này độ thì coi là đổ
  let dau = null;          // [{ x, y, z, len }] của từng vật lúc bắt đầu chạy

  function trangThai(i) {
    let p = SRA.viTriVatThe(i), m = SRA.meshVatTheBai(i);
    if (!p || !m) return null;
    m.computeWorldMatrix(true);
    let len = m.getDirection(BABYLON.Axis.Y);
    return { x: p.x, y: p.y, z: p.z, len: len.normalize() };
  }

  let startGoc = w.startSim;
  w.startSim = function() {
    dau = null;
    return startGoc.apply(this, arguments);
  };

  let renderGoc = w.render;
  w.render = function(delta) {
    if (!dau && w.trangThai == 'dang-chay' && robot.body && SRA.bai) {
      dau = (SRA.baiHienTai().vatThe || []).map((v, i) => trangThai(i));
    }
    return renderGoc.apply(this, arguments);
  };

  function ds(dk) { return [].concat(dk.vatThe == null ? 0 : dk.vatThe); }
  function so1(x) { return x.toFixed(1); }
  function ten(i) {
    let v = (SRA.baiHienTai().vatThe || [])[i] || {};
    return v.ten ? sraT(v.ten, v.tenEn || v.ten) : sraT('vật thể ' + (i + 1), 'object ' + (i + 1));
  }
  // Độ nghiêng (độ) của vật so với lúc đầu
  function nghieng(i, nay) {
    let d = dau && dau[i];
    return d ? Math.acos(Math.max(-1, Math.min(1, BABYLON.Vector3.Dot(d.len, nay.len)))) * 180 / Math.PI : 0;
  }

  SRA.luat.vatTheConNguyen = {
    moTa: function(dk) {
      return dk.moTa || sraT('Không làm xê dịch: ', 'Leave in place: ') + ds(dk).map(ten).join(', ');
    },
    kiemTra: function(dk) {
      let saiSo = dk.saiSo == null ? 1.5 : dk.saiSo, hong = [];
      for (let i of ds(dk)) {
        let a = dau && dau[i], b = trangThai(i);
        if (!a || !b) { hong.push(ten(i)); continue; }
        let xa = Math.hypot(a.x - b.x, a.y - b.y);
        if (nghieng(i, b) > NGHIENG) hong.push(ten(i) + sraT(' (bị đổ)', ' (knocked over)'));
        else if (xa > saiSo) hong.push(ten(i) + sraT(' (xê dịch ' + so1(xa) + ' cm)', ' (moved ' + so1(xa) + ' cm)'));
      }
      return {
        dat: !hong.length,
        lyDo: hong.length ? sraT('Đã đụng vào: ', 'Disturbed: ') + hong.join(', ') + '.'
                          : sraT('Các vật cần giữ vẫn ở nguyên chỗ.', 'Everything that must stay is still in place.')
      };
    }
  };

  SRA.luat.thapDung = {
    moTa: function(dk) {
      return dk.moTa || sraT('Xếp chồng ' + ds(dk).length + ' tầng tháp', 'Stack a tower of ' + ds(dk).length + ' levels');
    },
    kiemTra: function(dk) {
      let saiSo = dk.saiSo == null ? 1.2 : dk.saiSo, m = ds(dk), tt = m.map(trangThai);
      for (let k = 0; k < m.length; k++) {
        if (!tt[k]) return { dat: false, lyDo: sraT('Không tìm thấy ', 'Not found: ') + ten(m[k]) + '.' };
        if (nghieng(m[k], tt[k]) > NGHIENG) return { dat: false, lyDo: ten(m[k]) + sraT(' bị đổ.', ' has fallen over.') };
        if (!k) continue;
        let a = tt[k - 1], b = tt[k], lech = Math.hypot(a.x - b.x, a.y - b.y);
        if (b.z - a.z < 0.5 || lech > 5) return { dat: false, lyDo: ten(m[k]) + sraT(' chưa nằm trên ', ' is not on top of ') + ten(m[k - 1]) + '.' };
        if (lech > saiSo) return { dat: false, lyDo: ten(m[k]) + sraT(' lệch ' + so1(lech) + ' cm so với tầng dưới (cho phép ' + saiSo + ').', ' is off-centre by ' + so1(lech) + ' cm (limit ' + saiSo + ').') };
      }
      return { dat: true, lyDo: sraT('Tháp đứng vững, các tầng thẳng hàng.', 'The tower stands with its levels lined up.') };
    }
  };
})();
