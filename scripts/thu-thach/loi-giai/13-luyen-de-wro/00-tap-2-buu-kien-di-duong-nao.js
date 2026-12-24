const GIO = ['dongCoToi', 'C', 50, 80], HA = ['dongCoToi', 'C', 50, 0];
const DO = [['di', 9], HA, ['di', 40], GIO, ['lui', 73]];
const XANH = [['di', 9], HA, ['lui', 33], ['phai', 180], ['di', 38], GIO, ['lui', 38]];
module.exports = [
  { ten: 'không hỏi màu, luôn đưa tới ô đỏ', sao: 0, mau: [GIO, ['di', 24], ...DO] },
  { ten: 'hỏi màu ngay lúc xuất phát: bưu kiện đỏ cũng đi về ô xanh', sao: 0, bienThe: [0], mau: [GIO, ['neu', ['mau', 'GIUA', 'RED'], [['di', 24], ...DO], [['di', 24], ...XANH]]] },
  { ten: 'thả xong không về chỗ xuất phát', sao: 1, mau: [GIO, ['di', 24], ['neu', ['mau', 'GIUA', 'RED'], DO.slice(0, 4), XANH.slice(0, 6)]] },
];
