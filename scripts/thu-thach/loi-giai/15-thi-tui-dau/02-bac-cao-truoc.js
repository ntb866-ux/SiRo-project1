const chuyen = (n) => [['di', 20], ['dongCoToi', 'C', 100, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['phai', 60 + 40 * n], ['di', 20],
  ['dongCoToi', 'C', 100, 355 + 115 * n], ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['trai', 60 + 40 * n]];
const dau = [['toc', 100], ['dongCoToi', 'C', 100, 500]];
module.exports = [
  { ten: 'viết ba lần, không vòng lặp', sao: 2, mau: [...dau, ...chuyen(4), ...chuyen(3), ...chuyen(2)] },
  { ten: 'từ thấp lên cao: 3 + 6 + 12, hết giờ', sao: 1, mau: [...dau, ...chuyen(1), ...chuyen(2), ...chuyen(3), ...chuyen(4)] },
  { ten: 'quên dừng nam châm', sao: 0, mau: [...dau, ...chuyen(4).filter((l) => l[0] != 'dungDongCo')] },
];
