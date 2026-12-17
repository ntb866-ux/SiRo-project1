// Lời giải kiểm tra bài 10-xe-mecanum/01-do-ngang-vao-khe-hep (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: 'đi tới rồi đi ngang vào khe', sao: 3, ma: [['di', 78.3], ['ngang', 'PHAI', 51]] },
  { ten: 'đi ngang trước rồi mới đi tới (vướng xe đỏ)', sao: 0, ma: [['ngang', 'PHAI', 51], ['di', 78.3]] },
  { ten: 'quay phải, tiến đầu vào khe (đỗ ngang thân)', sao: 2, ma: [['di', 78.3], ['phai', 90], ['di', 48]] },
  { ten: 'quay đầu vào khe 48 cm rồi quay lại (góc xe quét trúng xe đỗ)', sao: 1, ma: [['di', 78.3], ['phai', 90], ['di', 48], ['trai', 90]] },
  { ten: 'quay đầu vào khe 51 cm rồi quay lại (chạm lề, đỗ thẳng)', sao: 2, ma: [['di', 78.3], ['phai', 90], ['di', 51], ['trai', 90]] },
  { ten: 'đi ngang chưa tới (dừng ngoài khe)', sao: 0, ma: [['di', 78.3], ['ngang', 'PHAI', 30]] },
  { ten: 'đỗ trong khe nhưng lệch, xa lề', sao: 2, ma: [['di', 75], ['ngang', 'PHAI', 47]] },
];
