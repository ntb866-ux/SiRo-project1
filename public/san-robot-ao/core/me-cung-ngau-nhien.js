// Sân Robot Ảo – mê cung ngẫu nhiên có mã số (map "Maze: Perfect" của GEARS).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Trường thêm trong tệp bài:
//   "meCung": { "cot": 5, "hang": 5, "o": 40, "soBan": 100, "dayTuong": 3, "caoTuong": 10, "mauTuong": "#7A8A9A" }
// Khung tự dựng "bienThe" gồm `soBan` mê cung; mỗi lần bấm Chạy chọn ngẫu nhiên một bản. Mã số
// 1…soBan quyết định hoàn toàn mê cung (cùng mã thì mọi máy ra cùng một mê cung). Thêm ?meCung=37 vào
// địa chỉ trang thì luôn dùng mê cung số 37, để cả lớp cùng giải một mê cung.
//
// Mê cung "hoàn hảo": giữa hai ô bất kì có đúng một đường đi, không có vòng lặp, không có ô bị bịt kín
// (đồ thị các ô là một cây khung, số lối thông = số ô − 1). Dựng bằng cách đi ngẫu nhiên rồi quay lui.
// Sân phẳng phải rộng đúng cot × o, dài đúng hang × o (cm), gốc tọa độ ở tâm. Ô (c, r): c đếm từ trái,
// r đếm từ dưới lên. Tường bao là tường của sân.

(function() {
  // Bộ sinh số ngẫu nhiên mulberry32, cùng loại GEARS dùng: cùng hạt giống ra cùng dãy số
  function ngauNhien(hat) {
    let a = Math.imul(hat, 0xC2B2AE35) >>> 0;
    return function() {
      a = (a + 0x6D2B79F5) >>> 0;
      let t = Math.imul(a ^ (a >>> 15), a | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Lối thông của mê cung số `so`: phai[r][c] ô (c, r) thông sang (c+1, r); tren[r][c] thông lên (c, r+1)
  SRA.dungMeCung = function(mc, so) {
    let rnd = ngauNhien(so);
    let bang = () => Array.from({ length: mc.hang }, () => Array(mc.cot).fill(false));
    let phai = bang(), tren = bang(), daToi = bang();
    let ngan = [[0, 0]];
    daToi[0][0] = true;
    while (ngan.length) {
      let [c, r] = ngan[ngan.length - 1];
      let ke = [[c + 1, r], [c - 1, r], [c, r + 1], [c, r - 1]]
        .filter(([x, y]) => x >= 0 && x < mc.cot && y >= 0 && y < mc.hang && !daToi[y][x]);
      if (!ke.length) { ngan.pop(); continue; }
      let [x, y] = ke[Math.floor(rnd() * ke.length)];
      daToi[y][x] = true;
      if (y == r) phai[r][Math.min(c, x)] = true; else tren[Math.min(r, y)][c] = true;
      ngan.push([x, y]);
    }
    return { phai: phai, tren: tren };
  };

  // Tường trong, gộp các đoạn thẳng hàng liền nhau thành một khối
  function dungTuong(mc, loi) {
    let day = mc.dayTuong || 3, cao = mc.caoTuong || 10;
    let x0 = -mc.cot * mc.o / 2, y0 = -mc.hang * mc.o / 2;
    let vat = [];
    function hop(x, y, rong, dai) {
      vat.push({
        type: 'box', position: [x, y, cao / 2], size: [rong, dai, cao], color: mc.mauTuong || '#7A8A9A',
        physicsOptions: 'fixed', castShadows: false, receiveShadows: false
      });
    }
    // Các đoạn [đầu, cuối) liên tiếp có tường trên một đường dài n ô
    function doan(n, coTuong, ghi) {
      for (let i = 0; i < n; i++) {
        if (!coTuong(i)) continue;
        let dau = i;
        while (i < n && coTuong(i)) i++;
        ghi(dau, i);
      }
    }
    for (let c = 0; c < mc.cot - 1; c++) {
      doan(mc.hang, (r) => !loi.phai[r][c], (a, b) =>
        hop(x0 + mc.o * (c + 1), y0 + mc.o * (a + b) / 2, day, mc.o * (b - a) + day));
    }
    for (let r = 0; r < mc.hang - 1; r++) {
      doan(mc.cot, (c) => !loi.tren[r][c], (a, b) =>
        hop(x0 + mc.o * (a + b) / 2, y0 + mc.o * (r + 1), mc.o * (b - a) + day, day));
    }
    return vat;
  }

  // Mã số cố định trên địa chỉ trang (?meCung=37), null nếu không có hoặc không hợp lệ
  function maCoDinh(soBan) {
    let so = parseInt(new URLSearchParams(location.search).get('meCung'), 10);
    return so >= 1 && so <= soBan ? so : null;
  }

  let chonGoc = SRA.chonBienThe;
  SRA.chonBienThe = function() {
    let bai = SRA.bai, mc = bai && bai.meCung;
    if (!mc) return chonGoc.apply(this, arguments);
    let soBan = mc.soBan || 100;
    if (!bai.bienThe) {
      bai.bienThe = Array.from({ length: soBan }, (_, i) => ({
        ten: sraT('mê cung số ', 'maze no. ') + (i + 1),
        vatThe: dungTuong(mc, SRA.dungMeCung(mc, i + 1))
      }));
    }
    let so = maCoDinh(soBan);
    if (so && SRA.bienTheCoDinh == null) SRA.soBienThe = so - 1;
    else chonGoc.apply(this, arguments);
  };
})();
