const chuyen = (d) => [['di', 20], ['dongCoToi', 'C', 100, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 100, 500], ['lui', 20], ['trai', 90], ['di', d],
  ['dongCoToi', 'C', 100, 360], ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 500], ['lui', d], ['phai', 90]];
const dau = [['toc', 100], ['dongCoToi', 'C', 100, 500]];
module.exports = [
  { ten: 'viết bốn lần, không vòng lặp', sao: 2, mau: [...dau, ...chuyen(42), ...chuyen(36), ...chuyen(30), ...chuyen(24)] },
  { ten: 'chuyến nào cũng đi 42 cm', sao: 1, mau: [...dau, ['lap', 4, chuyen(42)]] },
  { ten: 'quên bật nam châm', sao: 0, mau: [...dau, ['lap', 4, chuyen(42).filter((l) => l[0] != 'dongCo')]] },
];
