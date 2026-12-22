// Lời giải kiểm tra bài 03-cam-bien-mau/12-do-be-rong-con-song (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const do_ = (dau) => [['datBien', 'd', dau], ['lapDen', ['mau', 'GIUA', 'BLACK'], [['di', 1], ['tangBien', 'd', 1]]], ['lui', ['-', ['bien', 'd'], dau]], ['phai', 90]];
module.exports = [
  { ten: 'quên cộng 15 cm từ mép nước tới xe', sao: 0, bienThe: [0, 1], mau: do_(0).concat([['di', ['*', ['bien', 'd'], 3]]]) },
  { ten: 'quên nhân 3, báo luôn cạnh tam giác nhỏ', sao: 0, bienThe: [0, 1], mau: do_(15).concat([['di', ['bien', 'd']]]) },
  { ten: 'luôn báo 81 cm', sao: 0, bienThe: [1], mau: [['phai', 90], ['di', 81]] },
];
