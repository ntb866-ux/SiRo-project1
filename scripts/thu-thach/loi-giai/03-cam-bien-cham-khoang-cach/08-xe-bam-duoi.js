// Lời giải kiểm tra bài 03-cam-bien-cham-khoang-cach/08-xe-bam-duoi (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const LAI = (k) => ['*', ['-', ['kc'], 20], k];
module.exports = [
  { ten: 'tỉ lệ K = 4', sao: 3, mau: [['lapMai', [['banh', LAI(4), LAI(4)]]]] },
  { ten: 'tốc độ cố định 50 %, đâm vào xe trước', sao: 0, bienThe: [0], mau: [['banh', 50, 50], ['nghi', 30]] },
  { ten: 'tốc độ cố định 15 %, tụt lại', sao: 0, bienThe: [0], mau: [['banh', 15, 15], ['nghi', 30]] },
  { ten: 'đứng yên', sao: 0, bienThe: [0], mau: [['dung']] },
];
