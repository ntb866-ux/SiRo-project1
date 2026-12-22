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
// Mê cung "có vòng kín" (map "Maze: Imperfect"): thêm "loiThem": 5 (đập thêm 5 bức tường trong), "batDau": [2, 2],
// "loiRa": [4, 4] (ô xuất phát, ô đích; robot nhìn lên trên). Khung chỉ nhận mê cung mà quy tắc bàn tay phải đi vòng
// mãi không ra, còn thuật toán Pledge (cộng góc quay) ra được sau không quá "soBuoc" ô (mặc định 30).
//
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
    if (!mc.loiThem) return dungCay(mc, ngauNhien(so));
    // Thử lần lượt nhiều mê cung từ cùng một mã số tới khi có cái đủ điều kiện (luôn ra cùng kết quả)
    let rnd = ngauNhien(so), loi;
    for (let i = 0; i < 2000; i++) {
      loi = dapTuong(mc, dungCay(mc, rnd), rnd);
      let b = diThu(mc, loi, true);
      if (!diThu(mc, loi, false) && b && b <= (mc.soBuoc || 30)) break;
    }
    return loi;
  };

  // Mở thêm mc.loiThem lối qua tường trong
  function dapTuong(mc, loi, rnd) {
    let kin = [];
    for (let r = 0; r < mc.hang; r++) for (let c = 0; c < mc.cot; c++) {
      if (c < mc.cot - 1 && !loi.phai[r][c]) kin.push([loi.phai, r, c]);
      if (r < mc.hang - 1 && !loi.tren[r][c]) kin.push([loi.tren, r, c]);
    }
    for (let i = 0; i < mc.loiThem && kin.length; i++) {
      let [bang, r, c] = kin.splice(Math.floor(rnd() * kin.length), 1)[0];
      bang[r][c] = true;
    }
    return loi;
  }

  // Đi thử trên lưới ô: men tường phải, hoặc Pledge (chỉ thử bên phải khi tổng góc quay khác 0).
  // Trả về số ô đã đi khi tới lối ra, 0 nếu không ra được.
  function diThu(mc, loi, pledge) {
    const DX = [0, 1, 0, -1], DY = [1, 0, -1, 0];
    let [c, r] = mc.batDau || [0, 0], [cx, rx] = mc.loiRa || [mc.cot - 1, mc.hang - 1];
    let h = 0, tong = 0;
    let trong = () => h == 0 ? r < mc.hang - 1 && loi.tren[r][c] : h == 1 ? c < mc.cot - 1 && loi.phai[r][c]
      : h == 2 ? r > 0 && loi.tren[r - 1][c] : c > 0 && loi.phai[r][c - 1];
    for (let buoc = 1; buoc <= 4 * mc.cot * mc.hang; buoc++) {
      if (!pledge || tong != 0) { h = (h + 1) % 4; tong++; }
      while (!trong()) { h = (h + 3) % 4; tong--; }
      c += DX[h];
      r += DY[h];
      if (c == cx && r == rx) return buoc;
    }
    return 0;
  }

  // Mê cung hoàn hảo: cây khung của lưới ô
  function dungCay(mc, rnd) {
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
  }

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
