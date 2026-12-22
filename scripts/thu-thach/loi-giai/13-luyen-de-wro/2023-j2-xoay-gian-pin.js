const day = (cm) => [['di', cm], ['lui', cm]], sang = [['phai', 90], ['di', 50], ['trai', 90]];
module.exports = [
  { ten: 'viết ba lần, không vòng lặp', sao: 2, mau: [['toc', 40], ...day(34), ...sang, ...day(38), ...sang, ...day(42)] },
  { ten: 'đẩy cả ba giàn cùng 8 cm', sao: 1, mau: [['toc', 40], ['lap', 3, [...day(34), ...sang]]] },
  { ten: 'chỉ chạm cần, không đẩy thêm', sao: 0, mau: [['toc', 40], ...day(26)] },
];
