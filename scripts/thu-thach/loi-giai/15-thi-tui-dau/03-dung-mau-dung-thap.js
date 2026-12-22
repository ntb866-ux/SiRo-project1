const chuyen = (goc, cao) => [['di', 20], ['dongCoToi', 'C', 100, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['phai', goc], ['di', 20],
  ['dongCoToi', 'C', 100, cao], ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['trai', goc], ['dongCoToi', 'C', 100, 420]];
const dau = [['toc', 100], ['dongCoToi', 'C', 100, 420]];
module.exports = [
  { ten: 'đoán thứ tự đỏ, vàng, xanh mà gặp vàng, xanh, đỏ', sao: 0, bienThe: [3], mau: [...dau, ...chuyen(120, 700), ...chuyen(180, 815), ...chuyen(240, 700)] },
  { ten: 'hỏi màu khi còn ở xa', sao: 1, bienThe: [0], mau: [...dau, ['lap', 3, [['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'góc', 120], ['datBien', 'cao', 700]],
    [['neu', ['mau', 'GIUA', 'BLUE'], [['datBien', 'góc', 240], ['datBien', 'cao', 700]], [['datBien', 'góc', 180], ['datBien', 'cao', 815]]]]],
    ...chuyen(['bien', 'góc'], ['bien', 'cao'])]]] },
];
