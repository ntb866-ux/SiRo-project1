// Lời giải kiểm tra bài 10-xe-mecanum/05-vong-ra-sau-bong (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const SUT = [['toc', 100], ['chay'], ['cho', ['<', ['sang', 'GIUA'], 30]], ['dung'], ['nghi', 5]];
module.exports = [
  { ten: 'đo, đi chữ U ra sau bóng, sút', sao: 3,
    mau: [['datBien', 'cách', ['kc']], ['ngang', 'PHAI', 22], ['lui', ['+', ['bien', 'cách'], 34]], ['ngang', 'TRAI', 22], ...SUT] },
  { ten: 'lùi thẳng (đẩy bóng ra xa gôn)', sao: 0, bienThe: [0], mau: [['lui', 60], ...SUT] },
  { ten: 'lùi quãng cố định, trúng bản 0 (không dùng siêu âm)', sao: 2, bienThe: [0], mau: [['ngang', 'PHAI', 22], ['lui', 56], ['ngang', 'TRAI', 22], ...SUT] },
  { ten: 'quên cộng thân xe và bóng (chỉ lùi bằng số đo)', sao: 0, bienThe: [0],
    mau: [['datBien', 'cách', ['kc']], ['ngang', 'PHAI', 22], ['lui', ['bien', 'cách']], ['ngang', 'TRAI', 22], ...SUT] },
  { ten: 'kiểu xe 2 bánh, quay đầu đi vòng', sao: 1, bienThe: [0],
    mau: [['phai', 90], ['di', 25], ['phai', 90], ['di', 60], ['phai', 90], ['di', 25], ['phai', 90], ...SUT] },
];
