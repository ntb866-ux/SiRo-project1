// Lời giải kiểm tra bài 08-thu-thach-co-ban/loops-0b-re-trai-ba-lan (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: 'lặp 3 lần { trái 90, đi 50 }', sao: 3, ma: [['lap', 3, [['trai', 90], ['di', 50]]]] },
  { ten: 'không lặp, 6 khối', sao: 1, ma: [['trai', 90], ['di', 50], ['trai', 90], ['di', 50], ['trai', 90], ['di', 50]] },
  { ten: 'đi tắt qua vực', sao: 0, ma: [['phai', 180], ['di', 50]] },
  { ten: 'đi trước quay sau', sao: 0, ma: [['lap', 3, [['di', 50], ['trai', 90]]]] },
];
