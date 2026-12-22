// Lời giải kiểm tra bài 03-cam-bien-cham-khoang-cach/09-khe-do-du-dai (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const DO = (nguong) => [['datBien', 'khe', 0],
  ['lapDen', ['>=', ['bien', 'khe'], nguong], [['di', 5], ['neu', ['>', ['kc'], 30], [['tangBien', 'khe', 5]], [['datBien', 'khe', 0]]]]]];
module.exports = [
  { ten: 'đo khe 25 cm', sao: 3, mau: [...DO(25), ['lui', 4], ['phai', 90], ['di', 30]] },
  { ten: 'thấy trống là vào (ngưỡng 5), kẹt ở khe hẹp', sao: 0, bienThe: [0, 1], mau: [...DO(5), ['phai', 90], ['di', 30]] },
];
