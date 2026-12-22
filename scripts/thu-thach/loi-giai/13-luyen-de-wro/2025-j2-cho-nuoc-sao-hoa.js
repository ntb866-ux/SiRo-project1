const xa = ['bien', 'xa'];
const mot = (quang) => [['phai', 90], ['datBien', 'xa', quang], ['di', xa], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 590], ['lui', xa],
  ['phai', 90], ['di', 30], ['dongCoToi', 'C', 60, 370], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 590], ['lui', 30]];
const dau = [['dongCoToi', 'C', 60, 590], ['toc', 60]];
module.exports = [
  { ten: 'viết hai lần, không vòng lặp', sao: 2, mau: [...dau, ...mot(['kc']), ...mot(['kc'])] },
  { ten: 'chỉ chở thùng bên phải', sao: 1, mau: [...dau, ...mot(['kc'])] },
  { ten: 'đi quãng cố định, không đo', sao: 0, mau: [...dau, ...mot(50)] },
];
