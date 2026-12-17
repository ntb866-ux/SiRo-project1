// Lời giải kiểm tra bài 10-xe-mecanum/02-di-cheo-qua-hanh-lang (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: 'một khối đi theo hướng 45°', sao: 3, ma: [['huong', 45, 247.5]] },
  { ten: 'hai khối chéo nối tiếp', sao: 3, ma: [['huong', 45, 123.7], ['huong', 45, 123.8]] },
  { ten: 'bậc thang bậc 12,5 cm: vẫn chạm vách, kẹt, hết giờ', sao: 0, ma: [['lap', 14, [['di', 12.5], ['ngang', 'PHAI', 12.5]]]] },
  { ten: 'bậc thang bậc 25 cm: bậc to quá, chạm vách', sao: 1, ma: [['lap', 7, [['di', 25], ['ngang', 'PHAI', 25]]]] },
  { ten: 'kiểu xe 2 bánh: quay 45°, đi, quay lại (thân xe quay)', sao: 1, ma: [['phai', 45], ['di', 247.5], ['trai', 45]] },
  { ten: 'đi thẳng lên rồi đi ngang: đâm vách, bị vách đẩy lệch mà vẫn tới đích', sao: 2, ma: [['di', 175], ['ngang', 'PHAI', 175]] },
];
