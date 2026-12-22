const B = (t) => ['bien', t], C = (g) => ['dongCoToi', 'C', 60, g];
const toi = (t) => [['phai', 90], ['di', ['*', 30, ['-', B(t), B('ô')]]], ['trai', 90], ['datBien', 'ô', B(t)], ['di', 30]];
const bai = (ds) => [['toc', 70], C(850), ['datBien', 'ô', 0], ...ds.map(([a, b]) => ['goi', 'chuyển', a, b]),
  ['dinhNghia', 'chuyển', [...toi('từ'), C(360), ['dongCo', 'D', 100], C(850), ['lui', 30], ...toi('đến'), C(360), ['dungDongCo', 'D'], ['nghi', 0.5], C(850), ['lui', 30]], ['từ', 'đến']]];
module.exports = [
  { ten: 'đổi từng cặp, sáu lần chuyển', sao: 2, mau: bai([[0, 2], [3, 0], [2, 3], [1, 2], [4, 1], [2, 4]]) },
  { ten: 'mới đổi được một cặp', sao: 1, mau: bai([[0, 2], [3, 0], [2, 3]]) },
  { ten: 'đưa khối đỏ ra ô tạm rồi dừng', sao: 0, mau: bai([[0, 2]]) },
];
