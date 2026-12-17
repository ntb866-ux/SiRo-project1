// Lời giải kiểm tra bài 10-xe-mecanum/03-vong-quanh-san-khau (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const C = 84.85;   // cạnh hình vuông đứng trên đỉnh, nối 4 mốc cách tâm 60 cm
module.exports = [
  { ten: 'vòng lặp 4 lần, biến hướng giảm 90', sao: 3, ma: [['datBien', 'h', 45], ['lap', 4, [['huong', ['bien', 'h'], C], ['tangBien', 'h', -90]]]] },
  { ten: 'bốn khối đi theo hướng, không lặp', sao: 2, ma: [['huong', 45, C], ['huong', -45, C], ['huong', -135, C], ['huong', 135, C]] },
  { ten: 'hình vuông bằng đi ngang, đi tới, đi lùi (không lặp)', sao: 2, ma: [['ngang', 'PHAI', 60], ['di', 120], ['ngang', 'TRAI', 120], ['lui', 120], ['ngang', 'PHAI', 60]] },
  { ten: 'kiểu xe 2 bánh: quay rồi đi (ống kính quay theo)', sao: 1, ma: [['phai', 45], ['lap', 4, [['di', C], ['trai', 90]]], ['phai', 315]] },
  { ten: 'đi sai chiều (Tây trước)', sao: 0, ma: [['huong', -45, C], ['huong', 45, C], ['huong', 135, C], ['huong', -135, C]] },
];
