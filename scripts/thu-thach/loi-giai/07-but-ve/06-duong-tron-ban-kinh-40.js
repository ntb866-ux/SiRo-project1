// Lời giải kiểm tra bài 07-but-ve/06-duong-tron-ban-kinh-40 (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
module.exports = [
  { ten: '60 và 45', sao: 3, mau: [['but'], ['banh', 60, 45], ['cho', ['>', ['goc'], 357]], ['dung']] },
  { ten: '40 và 30, cùng tỉ số', sao: 3, mau: [['but'], ['banh', 40, 30], ['cho', ['>', ['goc'], 357]], ['dung']] },
  { ten: '60 và 30, tỉ số 2', sao: 0, mau: [['but'], ['banh', 60, 30], ['cho', ['>', ['goc'], 357]], ['dung']] },
  { ten: 'dừng ở nửa vòng', sao: 0, mau: [['but'], ['banh', 60, 45], ['cho', ['>', ['goc'], 180]], ['dung']] },
];
