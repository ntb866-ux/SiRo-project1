// Lời giải kiểm tra bài 03-cam-bien-cham-khoang-cach/52-dung-em-truoc-tuong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const TI_LE = (k) => { const v = ['*', ['-', ['kc'], 10], k]; return [['lapDen', ['<', ['kc'], 12], [['banh', v, v]]], ['dung']]; };
const BAT_TAT = (toc, kc) => [['toc', toc], ['chay'], ['cho', ['<', ['kc'], kc]], ['dung']];
module.exports = [
  { ten: 'tỉ lệ K = 2,5', sao: 3, mau: TI_LE(2.5) },
  { ten: 'tỉ lệ K = 2', sao: 3, mau: TI_LE(2) },
  { ten: 'tỉ lệ K = 3', sao: 3, mau: TI_LE(3) },
  { ten: 'tỉ lệ K = 8, hãm gắt', sao: 0, bienThe: [0, 2], mau: TI_LE(8) },
  { ten: 'bật tắt 75 %', sao: 0, bienThe: [0, 2], mau: BAT_TAT(75, 14) },
  { ten: 'bật tắt 50 %', sao: 0, bienThe: [1, 2], mau: BAT_TAT(50, 13) },
  { ten: 'bật tắt 15 %, êm nhưng lâu', sao: 1, bienThe: [1, 2], mau: BAT_TAT(15, 11) },
];
