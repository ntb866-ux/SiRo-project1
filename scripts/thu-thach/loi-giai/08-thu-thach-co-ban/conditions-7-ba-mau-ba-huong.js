// Lời giải kiểm tra bài 08-thu-thach-co-ban/conditions-7-ba-mau-ba-huong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const DI = ['di', 25];
module.exports = [
  { ten: 'hai khối nếu', sao: 3, ma: [['neu', ['mau', 'GIUA', 'RED'], [['trai', 90]]], ['neu', ['mau', 'GIUA', 'GREEN'], [['phai', 90]]], DI] },
  { ten: 'hỏi cả ba màu, mỗi nhánh một khối đi', sao: 2, ma: [
    ['neu', ['mau', 'GIUA', 'RED'], [['trai', 90], DI], [['neu', ['mau', 'GIUA', 'GREEN'], [['phai', 90], DI], [['neu', ['mau', 'GIUA', 'YELLOW'], [DI]]]]]]] },
  { ten: 'đoán đi thẳng, không nhìn màu', sao: 0, ma: [DI] },
  { ten: 'nhầm trái với phải', sao: 0, bienThe: [0, 1], ma: [['neu', ['mau', 'GIUA', 'RED'], [['phai', 90]]], ['neu', ['mau', 'GIUA', 'GREEN'], [['trai', 90]]], DI] },
];
