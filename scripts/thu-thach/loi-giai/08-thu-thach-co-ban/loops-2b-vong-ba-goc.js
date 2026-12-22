// Lời giải kiểm tra bài 08-thu-thach-co-ban/loops-2b-vong-ba-goc (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: 'vòng lặp 4 khối', sao: 3, ma: [['lap', 3, [['di', 25], ['phai', 90], ['di', 25]]]] },
  { ten: 'vòng lặp có đoạn lẻ', sao: 2, ma: [['di', 25], ['lap', 2, [['phai', 90], ['di', 50]]], ['phai', 90], ['di', 25]] },
  { ten: 'không dùng vòng lặp', sao: 1, ma: [['di', 25], ['phai', 90], ['di', 50], ['phai', 90], ['di', 50], ['phai', 90], ['di', 25]] },
  { ten: 'lặp thiếu một lần', sao: 0, ma: [['lap', 2, [['di', 25], ['phai', 90], ['di', 25]]]] },
  { ten: 'đi 50 cm ngay từ đầu, rơi', sao: 0, ma: [['lap', 3, [['di', 50], ['phai', 90]]]] },
];
