// Lời giải kiểm tra bài 06-gyro/03-tia-sang-gap-guong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const tim = [['toc', 15], ['xoay', 'PHAI'], ['cho', ['mau', 'GIUA', 'RED']], ['dung'], ['toc', 50]];
module.exports = [
  { ten: 'chỉ quay lại một góc i, đi dọc pháp tuyến', sao: 0, bienThe: [0, 1], mau: tim.concat([['trai', ['goc']], ['di', 100]]) },
  { ten: 'đo góc từ mặt gương thay vì từ pháp tuyến', sao: 0, bienThe: [0, 1], mau: tim.concat([['trai', ['*', ['-', 90, ['goc']], 2]], ['di', 100]]) },
  { ten: 'luôn quay trái 90 độ', sao: 0, bienThe: [0, 1], mau: tim.concat([['trai', 90], ['di', 100]]) },
];
