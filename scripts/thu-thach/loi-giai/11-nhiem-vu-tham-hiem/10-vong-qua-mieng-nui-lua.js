// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/10-vong-qua-mieng-nui-lua (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const HAM = ['dinhNghia', 'quay tới hướng', [['phai', ['-', ['bien', 'hướng'], ['goc']]]], ['hướng']];
const TOI = (h) => ['goi', 'quay tới hướng', h];
module.exports = [
  { ten: 'khối quay tới hướng', sao: 3, mau: [TOI(-45), ['di', 70], TOI(45), ['di', 140], TOI(-45), ['di', 70], TOI(0), HAM] },
  { ten: 'không quay về bắc lúc cuối', sao: 1, mau: [TOI(-45), ['di', 70], TOI(45), ['di', 140], TOI(-45), ['di', 70], HAM] },
  { ten: 'dùng góc tương đối', sao: 0, mau: [['trai', 45], ['di', 70], ['phai', 90], ['di', 140], ['trai', 90], ['di', 70]] },
  { ten: 'đặt lại góc về 0 rồi mới quay (la bàn không đặt lại được)', sao: 3, mau: [['goc0'], TOI(-45), ['di', 70], TOI(45), ['di', 140], TOI(-45), ['di', 70], TOI(0), HAM] },
];
