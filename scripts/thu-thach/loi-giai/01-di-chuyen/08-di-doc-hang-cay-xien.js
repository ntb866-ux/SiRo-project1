// Lời giải kiểm tra bài 01-di-chuyen/08-di-doc-hang-cay-xien (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const U = [['di', 140], ['phai', 90], ['di', 50], ['phai', 90], ['di', 140]];
module.exports = [
  { ten: 'không dùng vòng lặp', sao: 2, ma: [...U, ['trai', 150], ...U] },
  { ten: 'quay đúng 30° (lấy nhầm góc của hàng cây)', sao: 0, ma: [...U, ['trai', 30], ...U] },
  { ten: 'quay 180°, coi hàng 2 thẳng đứng', sao: 0, ma: [...U, ['trai', 180], ...U] },
];
