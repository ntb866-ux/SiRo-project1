// Lời giải kiểm tra bài 03-cam-bien-cham-khoang-cach/07-huong-trong-nhat (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const TIM = ['lap', 4, [['neu', ['>', ['kc'], ['bien', 'xaNhat']], [['datBien', 'xaNhat', ['kc']], ['datBien', 'huong', ['goc']]]], ['phai', 90]]];
module.exports = [
  { ten: 'nhớ số lớn nhất', sao: 3, mau: [['datBien', 'xaNhat', 0], ['datBien', 'huong', 0], TIM, ['phai', ['bien', 'huong']], ['di', ['-', ['bien', 'xaNhat'], 10]]] },
  { ten: 'ngưỡng cố định 50 cm, sai ở phòng phía nào cũng xa', sao: 0, bienThe: [1], mau: [['lapDen', ['>', ['kc'], 50], [['phai', 90]]], ['chay'], ['cho', ['<', ['kc'], 10]], ['dung']] },
];
