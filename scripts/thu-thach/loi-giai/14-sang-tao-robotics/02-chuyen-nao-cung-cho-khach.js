// Bài có 5 phiên bản sân, code mẫu đã chạy cả 5 (kiem-tra-code-mau.js). Ở đây ghi hai cách chưa đủ 3 sao.
const GIO = ['dongCoToi', 'C', 50, 80], HA = ['dongCoToi', 'C', 50, 0], B = (t) => ['bien', t];
const doc = ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'đích', 0]], [['neu', ['mau', 'GIUA', 'GREEN'], [['datBien', 'đích', 1]],
  [['neu', ['mau', 'GIUA', 'BLUE'], [['datBien', 'đích', 2]], [['datBien', 'đích', 3]]]]]]];
module.exports = [
  { ten: 'chỉ chở một khách', sao: 0, bienThe: [0], mau: [GIO, ['toc', 70], ['di', 28], HA, ['lui', 28], ['phai', 180], ['di', 28], GIO, ['lui', 28]] },
  { ten: 'làm lần lượt từng cột, có chạy không tải', sao: 2, bienThe: [2], mau: [GIO, ['toc', 70], ['datBien', 'ô', 0],
    ['lap', 4, [['di', 21], doc, ['di', 7], HA, ['lui', 28], ['phai', 90], ['di', ['*', 40, ['-', B('đích'), B('ô')]]], ['phai', 90], ['di', 28], GIO, ['lui', 28],
      ['tangBien', 'ô', 1], ['phai', 90], ['di', ['*', 40, ['-', B('đích'), B('ô')]]], ['phai', 90]]]] },
];
