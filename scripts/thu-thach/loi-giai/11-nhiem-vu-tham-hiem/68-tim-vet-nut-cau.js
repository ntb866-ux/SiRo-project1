// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/68-tim-vet-nut-cau (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const tim = (nguong, buoc) => [['lapMai', [['chay'], ['cho', ['<', ['sang', 'GIUA'], nguong]], ['dung'], ['nghi', 2], ['di', buoc || 7]]]];
module.exports = [
  { ten: 'ngưỡng 50, bước ngắn 3 cm: đủ vết nứt nhưng báo nhầm trên cầu nhựa đường', sao: 2, bienThe: [1], mau: tim(50, 3) },
  { ten: 'ngưỡng 5, bỏ sót mọi vết nứt', sao: 0, bienThe: [0], mau: tim(5) },
  { ten: 'chạy thẳng, không bơm keo', sao: 0, bienThe: [0], mau: [['di', 220]] },
];
