// Sân Robot Ảo – điều kiện cho cân đòn (bài đòn bẩy).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Dùng trong tệp bài:
//   { "loai": "canThangBang", "vatThe": [0, 1], "saiSo": 1.5 }
//       Lúc kết thúc, đòn của từng cái cân nằm ngang, nghiêng không quá saiSo độ (mặc định 1.5).
//       Cân là vật ghép (compound) có bản lề trục nằm ngang; đòn là phần quay được, chiều dài đòn theo trục x.
//       Mẫu: scripts/san/tao-bai-sang-tao-robotics.py, hàm can_hang.

(function() {
  if (!SRA.luat || SRA.luat.canThangBang) return;

  function ds(dk) { return [].concat(dk.vatThe == null ? 0 : dk.vatThe); }
  function ten(i) {
    let v = (SRA.baiHienTai().vatThe || [])[i] || {};
    return v.ten ? sraT(v.ten, v.tenEn || v.ten) : sraT('cân ' + (i + 1), 'scale ' + (i + 1));
  }
  // Độ nghiêng của đòn: dương là đầu phải cao hơn, tức bên trái nặng hơn
  function nghieng(i) {
    let m = SRA.meshVatTheBai(i);
    if (!m) return null;
    m.computeWorldMatrix(true);
    let x = m.getDirection(BABYLON.Axis.X).normalize();
    return Math.asin(Math.max(-1, Math.min(1, x.x < 0 ? -x.y : x.y))) * 180 / Math.PI;
  }

  SRA.luat.canThangBang = {
    moTa: function(dk) {
      return dk.moTa || sraT('Thăng bằng: ', 'Balanced: ') + ds(dk).map(ten).join(', ');
    },
    kiemTra: function(dk) {
      let saiSo = dk.saiSo == null ? 1.5 : dk.saiSo, lech = [];
      for (let i of ds(dk)) {
        let g = nghieng(i);
        if (g == null) lech.push(ten(i));
        else if (Math.abs(g) > saiSo) {
          lech.push(ten(i) + (g > 0 ? sraT(' (nặng bên trái)', ' (heavy on the left)') : sraT(' (nặng bên phải)', ' (heavy on the right)')));
        }
      }
      return {
        dat: !lech.length,
        lyDo: lech.length ? sraT('Chưa thăng bằng: ', 'Not balanced: ') + lech.join(', ') + '.'
                          : sraT('Đòn cân nằm ngang.', 'The beam is level.')
      };
    }
  };
})();
