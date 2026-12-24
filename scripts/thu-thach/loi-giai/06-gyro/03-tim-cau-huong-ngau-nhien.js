// Lời giải kiểm tra bài 06-gyro/03-tim-cau-huong-ngau-nhien (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: 'dừng ngay khi vừa thấy tường', sao: 0, bienThe: [1, 4], mau: [['toc', 15], ['xoay', 'PHAI'], ['cho', ['<', ['kc'], 150]], ['dung'], ['di', 90]] },
  // Quay nhanh thì quán tính đưa mũi xe trôi vào giữa tường: tới được đích nhưng chưa ngắm bằng con quay
  { ten: 'quay nhanh, dừng ngay khi thấy tường, không dùng con quay', sao: 0, mau: [['toc', 50], ['xoay', 'PHAI'], ['cho', ['<', ['kc'], 150]], ['dung'], ['di', 90]] },
];
