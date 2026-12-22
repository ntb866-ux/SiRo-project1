// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/67-quet-sieu-am-ve-ban-do-phong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const quet = (dai) => [['but'], ['lap', 8, [['datBien', 'd', dai], ['di', ['bien', 'd']], ['lui', ['bien', 'd']], ['phai', 45]]]];
module.exports = [
  { ten: 'quên bù 14 cm, bản đồ méo', sao: 2, bienThe: [1], mau: quet(['/', ['kc'], 2]) },
  { ten: 'quên nhớ số đo: lùi theo số đo mới', sao: 0, bienThe: [0], mau: [['but'], ['lap', 8, [['di', ['/', ['+', ['kc'], 14], 2]], ['lui', ['/', ['+', ['kc'], 14], 2]], ['phai', 45]]]] },
  { ten: 'tia nào cũng 38 cm, không đo', sao: 0, bienThe: [0], mau: quet(38) },
];
