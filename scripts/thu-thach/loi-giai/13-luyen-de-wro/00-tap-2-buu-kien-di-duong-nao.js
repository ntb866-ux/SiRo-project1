const GIO = ['dongCoToi', 'C', 50, 80], HA = ['dongCoToi', 'C', 50, 0];
const DO = [['di', 40], GIO, ['lui', 110]];
const XANH = [['lui', 40], GIO, ['lui', 30]];
const HOI = (a, b) => ['neu', ['mau', 'GIUA', 'RED'], a, b];
module.exports = [
  { ten: 'không hỏi màu, luôn đưa tới ô đỏ', sao: 0, mau: [GIO, ['di', 70], HA, ...DO] },
  { ten: 'hỏi màu ngay lúc xuất phát: bưu kiện đỏ cũng bị kéo về ô xanh', sao: 0, bienThe: [0], mau: [GIO, HOI([['di', 70], HA, ...DO], [['di', 70], HA, ...XANH])] },
  { ten: 'quên giơ lồng, bưu kiện xanh dương bị húc đi', sao: 0, bienThe: [1], mau: [['di', 70], HA, HOI(DO, XANH)] },
  { ten: 'hỏi màu trước khi hạ lồng', sao: 3, mau: [GIO, ['di', 70], HOI([HA, ...DO], [HA, ...XANH])] },
  { ten: 'thả xong không về chỗ xuất phát', sao: 1, mau: [GIO, ['di', 70], HA, HOI(DO.slice(0, 2), XANH.slice(0, 2))] },
];
