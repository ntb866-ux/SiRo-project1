const mot = (goc) => [['phai', 60], ['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 30], ['phai', 180], ['di', 30],
  ['dongCoToi', 'C', 60, goc], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 30]];
module.exports = [
  { ten: 'viết ba lần, không vòng lặp', sao: 2, mau: [['dongCoToi', 'C', 60, 850], ...mot(420), ...mot(480), ...mot(540)] },
  { ten: 'chỉ dựng tháp 1', sao: 1, mau: [['dongCoToi', 'C', 60, 850], ...mot(420)] },
  { ten: 'quên bật nam châm', sao: 0, mau: [['dongCoToi', 'C', 60, 850], ...mot(420).filter((l) => l[0] != 'dongCo')] },
];
