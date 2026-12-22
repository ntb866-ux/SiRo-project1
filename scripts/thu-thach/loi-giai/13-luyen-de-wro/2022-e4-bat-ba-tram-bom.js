const day = [['di', 28], ['lui', 28], ['phai', 90], ['di', 40], ['trai', 90]];
module.exports = [
  { ten: 'đẩy thấp, trụ chỉ trượt', sao: 0, mau: [['lap', 3, day]] },
  { ten: 'viết ba lần, không vòng lặp', sao: 2, mau: [['dongCoToi', 'C', 60, 850], ...day, ...day, ...day] },
  { ten: 'chỉ lật trụ 1', sao: 1, mau: [['dongCoToi', 'C', 60, 850], ['di', 28], ['lui', 28]] },
];
