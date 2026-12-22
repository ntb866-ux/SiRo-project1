const B = (t) => ['bien', t];
const xet = [['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'số', 0]], [['neu', ['mau', 'GIUA', 'YELLOW'], [['datBien', 'số', 1]],
  [['neu', ['mau', 'GIUA', 'GREEN'], [['datBien', 'số', 2]], [['datBien', 'số', 3]]]]]]]];
const toi = ['dinhNghia', 'tới cột', [['phai', 90], ['di', ['*', 40, ['-', B('n'), B('ô')]]], ['trai', 90], ['datBien', 'ô', B('n')]], ['n']];
const bai = (tinh) => [['dongCoToi', 'C', 50, 80], ['toc', 70], ['datBien', 'ô', 0], ['datBien', 'cột', 1], ['di', 24], ['goi', 'đọc số'], ['datBien', 'khóa', B('số')], ['lui', 24],
  ['lap', 3, [['goi', 'tới cột', B('cột')], ['di', 24], ['goi', 'đọc số'], ['di', 9], ['dongCoToi', 'C', 50, 0], ['lui', 33], ...tinh,
    ['goi', 'tới cột', B('hộp')], ['phai', 180], ['di', 36], ['dongCoToi', 'C', 50, 80], ['lui', 36], ['phai', 180], ['tangBien', 'cột', 1]]],
  ['dinhNghia', 'đọc số', xet], toi];
module.exports = [
  { ten: 'bỏ qua khóa, đi theo màu', sao: 0, mau: bai([['datBien', 'hộp', B('số')]]) },
];
