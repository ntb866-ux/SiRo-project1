// Lời giải kiểm tra bài 03-cam-bien-cham-khoang-cach/51-quang-duong-phanh (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const PHANH = (toc, kc) => [['toc', toc], ['chay'], ['cho', ['<', ['kc'], kc]], ['dung']];
module.exports = [
  { ten: '75 %, phanh ở 38 cm', sao: 3, mau: PHANH(75, 38) },
  { ten: '75 %, phanh ở 36 cm (20 + 16)', sao: 3, mau: PHANH(75, 36) },
  { ten: 'chạy chậm 30 %, không cần tính', sao: 1, bienThe: [0, 1], mau: PHANH(30, 22) },
  { ten: '75 % nhưng tính thiếu quãng phanh (12 cm)', sao: 2, bienThe: [0, 2], mau: PHANH(75, 32) },
  { ten: '75 %, phanh đúng lúc còn 20 cm', sao: 0, bienThe: [0, 3], mau: PHANH(75, 20) },
  { ten: 'bước đo ở 20 %', sao: 0, bienThe: [0], mau: PHANH(20, 60) },
  { ten: 'bước đo ở 40 %', sao: 0, bienThe: [0], mau: PHANH(40, 60) },
  { ten: 'bước đo ở 60 %', sao: 0, bienThe: [0], mau: PHANH(60, 60) },
];
