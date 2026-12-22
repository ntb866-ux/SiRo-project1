// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/09-xe-don-duong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const DAY = (re, ve) => [[re, 90], ['di', 25], [ve, 90], ['di', 22], [ve, 90], ['di', 45], ['lui', 20], [re, 90]];
module.exports = [
  { ten: 'đọc màu rồi đẩy sang đúng bên', sao: 3, mau: [['lap', 3, [['di', 28], ['neu', ['mau', 'GIUA', 'GREEN'], DAY('trai', 'phai'), DAY('phai', 'trai')]]], ['di', 40]] },
  { ten: 'đẩy hết sang phải', sao: 0, bienThe: [0], mau: [['lap', 3, [['di', 28]].concat(DAY('trai', 'phai'))], ['di', 40]] },
  { ten: 'nhầm bên', sao: 0, bienThe: [0], mau: [['lap', 3, [['di', 28], ['neu', ['mau', 'GIUA', 'GREEN'], DAY('phai', 'trai'), DAY('trai', 'phai')]]], ['di', 40]] },
];
