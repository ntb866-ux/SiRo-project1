// Lời giải kiểm tra bài 03-cam-bien-mau/12-kiem-hang-bang-chuyen (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const DO = ['mau', 'GIUA', 'RED'];
const dem = (sauKhiTang) => [['datBien', 'lỗi', 0], ['lapDen', ['>', ['dh'], 20], [['neu', DO, [['tangBien', 'lỗi', 1], ...sauKhiTang]]]],
  ['phai', 90], ['di', ['*', ['bien', 'lỗi'], 22]]];
module.exports = [
  { ten: 'thấy đỏ là cộng, không chờ món đi khỏi', sao: 0, bienThe: [0, 4], mau: dem([]) },
  { ten: 'chờ cố định 0,6 giây (đếm trùng món dài)', sao: 0, bienThe: [0, 3], mau: dem([['nghi', 0.6]]) },
  { ten: 'chờ cố định 2,5 giây (bỏ sót món sau)', sao: 0, bienThe: [2, 3], mau: dem([['nghi', 2.5]]) },
  { ten: 'luôn đi tới ô số 3', sao: 0, bienThe: [1, 2], mau: [['phai', 90], ['di', 66]] },
];
