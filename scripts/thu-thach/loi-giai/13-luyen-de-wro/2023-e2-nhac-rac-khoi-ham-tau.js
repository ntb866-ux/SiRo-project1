const lay = [['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 30]];
const dat = [['di', 15], ['dongCoToi', 'C', 60, 360], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 15]];
const mot = [...lay, ['phai', 90], ['di', 30], ['phai', 90], ['di', 45], ['phai', 90], ...dat];
const sang = [['phai', 90], ['di', 45], ['phai', 90], ['di', 30], ['trai', 90]];
// Đi thẳng xuống húc hàng rào thì nam châm đè lên rào và kẹt tới hết giờ (0 sao); không ghi ở đây vì chạy quá lâu.
module.exports = [
  { ten: 'viết hai lần, không vòng lặp', sao: 2, mau: [['dongCoToi', 'C', 60, 850], ['toc', 60], ...mot, ...sang, ...mot] },
  { ten: 'chỉ làm tàu xanh lá', sao: 1, mau: [['dongCoToi', 'C', 60, 850], ['toc', 60], ...mot] },
  { ten: 'kéo lê, không nâng lên', sao: 0, mau: [['dongCoToi', 'C', 60, 850], ['toc', 60], ['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['lui', 30]] },
];
