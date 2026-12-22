// Bài có 4 phiên bản sân: chỉ ghi lời giải sai, kết quả giống nhau ở mọi phiên bản.
const sang = [['phai', 90], ['di', 30], ['trai', 90]];
module.exports = [
  { ten: 'cắt cả hoa, không hỏi cảm biến', sao: 1, mau: [['dongCoToi', 'C', 60, 500], ['lap', 5, [['di', 27], ['lui', 27], ...sang]]] },
  { ten: 'quên nâng lưỡi, chỉ húc vào gốc', sao: 0, mau: [['lap', 5, [['neu', ['<', ['kc'], 40], [['di', 24], ['lui', 24]]], ...sang]]] },
];
