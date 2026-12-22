// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/08-robot-nho-nguoi-giup (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const LAP = (gan, khongThi) => [['lapDen', ['mau', 'GIUA', 'BLUE'], [['neu', ['<', ['kc'], 15], gan, khongThi || [['chay']]]]], ['dung']];
const BAM = [{ dungYen: 1, lapLai: true }];
module.exports = [
  { ten: 'dừng, đợi bấm nút, đi tiếp', sao: 3, mau: LAP([['dung'], ['cho', ['nut']]]), bamNut: BAM },
  { ten: 'chỉ dừng khi gần, không đợi nút', sao: 2, mau: LAP([['dung']]), bamNut: BAM },
  { ten: 'quên khối dừng', sao: 0, bienThe: [0], mau: LAP([['cho', ['nut']]]), bamNut: BAM },
  { ten: 'không ai bấm nút', sao: 0, bienThe: [0], mau: LAP([['dung'], ['cho', ['nut']]]) , bamNut: [] },
];
