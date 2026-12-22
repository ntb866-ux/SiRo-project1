// Lời giải kiểm tra bài 06-gyro/04-tong-goc-ngoai-da-giac (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const den = (goc) => [['goc0'], ['lapDen', ['>', ['goc'], goc], [['neu', ['<', ['sang', 'GIUA'], 50], [['banh', 10, 35]], [['banh', 35, 0]]]]], ['dung']];
module.exports = [
  { ten: 'dừng ở 180° (nhầm với tổng góc trong tam giác)', sao: 0, bienThe: [1], mau: den(180) },
  { ten: 'dừng ở 270° khi hình là lục giác', sao: 0, bienThe: [3], mau: den(270) },
  { ten: 'đi hai vòng', sao: 0, bienThe: [1], mau: den(710) },
  { ten: 'quay tại chỗ một vòng', sao: 0, bienThe: [0], mau: [['goc0'], ['phai', 360]] },
];
