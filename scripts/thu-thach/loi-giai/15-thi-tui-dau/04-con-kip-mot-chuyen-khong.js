const chuyen = (g) => [['di', 18], ['cho', ['mau', 'GIUA', 'RED']], ['di', 2], ['dongCoToi', 'C', 100, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['phai', g], ['di', 20],
  ['dongCoToi', 'C', 100, 700], ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['trai', g], ['dongCoToi', 'C', 100, 420], ['tangBien', 'góc', 30]];
const g = ['bien', 'góc'];
const dau = [['dongHo0'], ['toc', 100], ['dongCoToi', 'C', 100, 420], ['datBien', 'góc', 120]];
module.exports = [
  { ten: 'lặp 3 lần, gặp người nạp nhanh', sao: 2, bienThe: [0], mau: [...dau, ['lap', 3, chuyen(g)]] },
  { ten: 'lặp 4 lần, gặp người nạp chậm', sao: 1, bienThe: [1], mau: [...dau, ['lap', 4, chuyen(g)]] },
  { ten: 'tính theo chuyến nhanh: đồng hồ > 82, người nạp lúc nhanh lúc chậm', sao: 1, bienThe: [3], mau: [...dau, ['lapDen', ['>', ['dh'], 82], chuyen(g)]] },
];
