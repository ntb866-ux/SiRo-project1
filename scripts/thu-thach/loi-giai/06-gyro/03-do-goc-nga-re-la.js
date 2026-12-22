// Lời giải kiểm tra bài 06-gyro/03-do-goc-nga-re-la (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const DO = [['goc0'], ['di', 40], ['toc', 8], ['xoay', 'PHAI'], ['cho', ['<', ['sang', 'GIUA'], 50]], ['datBien', 'a', ['goc']], ['dung']];
module.exports = [
  { ten: 'chỉ đo mép gần của vạch', sao: 2, mau: [...DO, ['trai', ['goc']], ['di', 55], ['phai', ['bien', 'a']], ['di', 70]] },
  { ten: 'quên quay về hướng cũ', sao: 0, bienThe: [0], mau: [...DO, ['di', 55], ['phai', ['bien', 'a']], ['di', 70]] },
  { ten: 'ghi sẵn 52°', sao: 0, bienThe: [2], mau: [['di', 95], ['phai', 52], ['di', 70]] },
];
