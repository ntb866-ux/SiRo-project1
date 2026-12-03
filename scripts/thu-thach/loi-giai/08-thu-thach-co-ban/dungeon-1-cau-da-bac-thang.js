// Lời giải kiểm tra bài 08-thu-thach-co-ban/dungeon-1-cau-da-bac-thang (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: 'phải, 50, trái, 50, phải, 50', sao: 3, ma: [['phai', 90], ['di', 50], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50]] },
  { ten: 'đoạn đầu tách 25 + 25 cm (7 khối)', sao: 2, ma: [['phai', 90], ['di', 25], ['di', 25], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50]] },
  { ten: 'quên quay lần đầu, đi thẳng lên: rơi', sao: 0, ma: [['di', 50], ['phai', 90], ['di', 50]] },
  { ten: 'đi 75 cm đoạn đầu: rơi khỏi góc cầu', sao: 0, ma: [['phai', 90], ['di', 75], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50]] },
  { ten: 'thiếu đoạn cuối', sao: 0, ma: [['phai', 90], ['di', 50], ['trai', 90], ['di', 50]] },
];
