// Lời giải kiểm tra bài 03-cam-bien-mau/12-nho-duong-quay-ve (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const doc = (them) => [['di', 40], ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'goc', -90]],
  [['neu', ['mau', 'GIUA', 'GREEN'], [['datBien', 'goc', 90]], [['datBien', 'goc', 0]]]]], [them, 'duong', ['bien', 'goc']], ['phai', ['bien', 'goc']]];
const chuyen = (them, quay) => [['dsMoi', 'duong'], ['lap', 4, doc(them)], ['di', 40], ['phai', 180], ['di', 40],
  ['moi', 'buoc', 'duong', [[quay, ['bien', 'buoc']], ['di', 40]]]];
module.exports = [
  { ten: 'nhớ nhưng không đảo thứ tự', sao: 0, bienThe: [0, 2], mau: chuyen('dsThem', 'trai') },
  { ten: 'đảo thứ tự nhưng quên đổi chiều quay', sao: 0, bienThe: [0, 2], mau: chuyen('dsChen', 'phai') },
  { ten: 'tới kho báu rồi đứng lại', sao: 0, bienThe: [0], mau: chuyen('dsChen', 'trai').slice(0, 3) },
  { ten: 'đọc lại thẻ lúc về (thẻ đã mất)', sao: 0, bienThe: [0], mau: [['dsMoi', 'duong'], ['lap', 4, doc('dsThem')], ['di', 40], ['phai', 180], ['di', 40],
    ['lap', 4, [['neu', ['mau', 'GIUA', 'RED'], [['phai', 90]], [['neu', ['mau', 'GIUA', 'GREEN'], [['trai', 90]]]]], ['di', 40]]]] },
];
