const len = ['dongCoToi', 'C', 60, 850];
const chuyen = (c, g) => [['di', 23], ['dongCoToi', 'C', 60, c], ['dongCo', 'D', 100], ['nghi', 0.5], len, ['lui', 23],
  ['phai', g], ['di', 50], ['dongCoToi', 'C', 60, 80], ['dungDongCo', 'D'], ['nghi', 0.5], len, ['lui', 50], ['trai', g]];
module.exports = [
  { ten: 'viết bốn chuyến, không vòng lặp', sao: 2, mau: [len, ...chuyen(670, 45), ...chuyen(470, 135), ...chuyen(270, 225), ...chuyen(70, 315)] },
  { ten: 'quên hạ thấp dần: mọi lượt đều hạ tới 670', sao: 1, mau: [len, ...chuyen(670, 45), ...chuyen(670, 135)] },
  { ten: 'quên bật nam châm', sao: 0, mau: [len, ['di', 23], ['dongCoToi', 'C', 60, 670], len, ['lui', 23], ['phai', 45], ['di', 50]] },
];
