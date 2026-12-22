// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/11-kiem-tra-ba-moi-han (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const NANG = ['dongCoToi', 'C', 50, 60], HA = ['dongCoToi', 'C', 50, 0];
const VACH = [['cho', ['<', ['sang', 'GIUA'], 50]], ['dung']];
const TOI = [['di', 6], ['chay'], ...VACH], LUI = ['lap', 3, [['lui', 6], ['chayLui'], ...VACH]];
module.exports = [
  { ten: 'không tạo khối riêng', sao: 2, bienThe: [0], mau: [NANG, ['lap', 3, [...TOI, HA, ['nghi', 1], NANG]], LUI] },
  { ten: 'quên nâng tay, kéo lê', sao: 1, bienThe: [0], mau: [['lap', 3, [...TOI, HA, ['nghi', 1]]], LUI] },
  { ten: 'dừng mà không hạ tay', sao: 0, bienThe: [0], mau: [NANG, ['lap', 3, [...TOI, ['nghi', 1]]], LUI] },
  { ten: 'đo sẵn quãng đường của phiên bản khác', sao: 0, bienThe: [1], mau: [NANG, ['di', 47], HA, ['nghi', 1], NANG, ['di', 50], HA, ['nghi', 1], NANG, ['di', 60], HA, ['nghi', 1], NANG, ['lui', 157]] },
];
