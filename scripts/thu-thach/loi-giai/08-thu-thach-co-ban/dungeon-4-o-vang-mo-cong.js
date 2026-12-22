// Lời giải kiểm tra bài 08-thu-thach-co-ban/dungeon-4-o-vang-mo-cong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const TOI_NUT = [['phai', 90], ['di', 50], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50]];
module.exports = [
  { ten: 'đi lùi về', sao: 3, ma: [...TOI_NUT, ['lui', 125]] },
  { ten: 'quay đầu rồi về', sao: 2, ma: [...TOI_NUT, ['phai', 180], ['di', 125]] },
  { ten: 'không mở cổng, bị chặn', sao: 0, ma: [['phai', 90], ['di', 50], ['trai', 90], ['di', 50], ['trai', 90], ['di', 75]] },
  { ten: 'dừng ở ô vàng', sao: 0, ma: TOI_NUT },
];
