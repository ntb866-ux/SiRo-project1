const mot = (p, t) => [[p, 90], ['di', 53], ['dongCoToi', 'C', 50, 0], ['lui', 18], [t, 90], ['di', 68], ['dongCoToi', 'C', 50, 80], ['lui', 68], [t, 90], ['di', 35], [p, 90]];
module.exports = [
  { ten: 'viết hai lần, không vòng lặp', sao: 2, mau: [['dongCoToi', 'C', 50, 80], ['toc', 60], ...mot('phai', 'trai'), ...mot('trai', 'phai')] },
  { ten: 'chỉ làm bên phải', sao: 1, mau: [['dongCoToi', 'C', 50, 80], ['toc', 60], ...mot('phai', 'trai')] },
  { ten: 'quên hạ lồng', sao: 0, mau: [['dongCoToi', 'C', 50, 80], ['toc', 60], ['phai', 90], ['di', 53], ['lui', 18], ['trai', 90], ['di', 68], ['lui', 68]] },
];
