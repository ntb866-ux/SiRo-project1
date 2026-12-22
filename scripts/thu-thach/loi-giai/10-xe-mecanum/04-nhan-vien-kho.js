// Lời giải kiểm tra bài 10-xe-mecanum/04-nhan-vien-kho (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const TOI_KE = [['chay'], ['cho', ['<', ['kc'], 12]], ['dung']];
const TIM_O = [['chayNgang', 'PHAI'], ['cho', ['>', ['kc'], 25]], ['dung']];
module.exports = [
  { ten: 'tới kệ, đi ngang tìm ô trống, vào giữa ô', sao: 3, mau: [...TOI_KE, ...TIM_O, ['ngang', 'PHAI', 11], ['di', 22]] },
  { ten: 'thấy ô trống là tiến vào ngay (vướng vách kệ)', sao: 0, bienThe: [0], mau: [...TOI_KE, ...TIM_O, ['di', 22]] },
  { ten: 'đi ngang quãng đo sẵn (ô trống đã đổi chỗ)', sao: 0, bienThe: [1], mau: [...TOI_KE, ['ngang', 'PHAI', 90], ['di', 22]] },
  { ten: 'kiểu xe 2 bánh, quãng đo sẵn trúng ô trống', sao: 1, bienThe: [0], mau: [['di', 30], ['phai', 90], ['di', 90], ['trai', 90], ['di', 24]] },
];
