const mot = (p, t, goc, xa) => [[p, goc], ['di', xa - 17], ['dongCoToi', 'C', 50, 0], ['lui', xa - 21], ['dongCoToi', 'C', 50, 80], ['lui', 4], [t, goc]];
const dau = [['dongCoToi', 'C', 50, 80], ['toc', 60]];
module.exports = [
  { ten: 'viết ba lần, không khối tự tạo', sao: 2, mau: [...dau, ...mot('phai', 'trai', 40, 70), ...mot('phai', 'trai', 120, 55), ...mot('trai', 'phai', 90, 80)] },
  { ten: 'chỉ lấy mảnh 1', sao: 1, mau: [...dau, ...mot('phai', 'trai', 40, 70)] },
  { ten: 'quên hạ lồng', sao: 0, mau: [...dau, ...mot('phai', 'trai', 40, 70).filter((l) => l[3] !== 0)] },
];
