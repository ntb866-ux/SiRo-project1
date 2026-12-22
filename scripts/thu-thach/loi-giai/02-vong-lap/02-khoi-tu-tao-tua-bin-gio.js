// Lời giải kiểm tra bài 02-vong-lap/02-khoi-tu-tao-tua-bin-gio (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const TUA_BIN = [['but'], ['lap', 3, [['di', 25], ['lui', 25], ['phai', 120]]], ['nhacBut']];
module.exports = [
  { ten: 'khối tự tạo gọi ba lần', sao: 3, mau: [['goi', 'tua-bin'], ['di', 75], ['goi', 'tua-bin'], ['phai', 90], ['di', 100], ['goi', 'tua-bin'], ['dinhNghia', 'tua-bin', TUA_BIN]] },
  { ten: 'chép lại ba lần, không tạo khối', sao: 1, mau: [...TUA_BIN, ['di', 75], ...TUA_BIN, ['phai', 90], ['di', 100], ...TUA_BIN] },
  { ten: 'quên nhấc bút', sao: 0, mau: [['goi', 'tua-bin'], ['di', 75], ['goi', 'tua-bin'], ['phai', 90], ['di', 100], ['goi', 'tua-bin'], ['dinhNghia', 'tua-bin', TUA_BIN.slice(0, 2)]] },
];
