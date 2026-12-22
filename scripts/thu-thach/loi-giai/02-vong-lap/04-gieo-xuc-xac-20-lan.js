// Lời giải kiểm tra bài 02-vong-lap/04-gieo-xuc-xac-20-lan (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const O = ['-', ['bien', 'mat'], 1];
const gieo = (n, den) => ['lap', n, [['datBien', 'mat', ['ngauNhien', 1, den]], ['dsDat', 'dem', O, ['+', ['dsLay', 'dem', O], 1]]]];
const ve = (cao, but) => ['moi', 'n', 'dem', [['but'], ['di', cao], ...(but ? [['nhacBut']] : []), ['lui', cao], ['phai', 90], ['di', 28], ['trai', 90]]];
const N6 = ['*', ['bien', 'n'], 6];
const mat = (i) => 'mat' + i;
const demBien = [1, 2, 3, 4, 5, 6].map((i) => ['datBien', mat(i), 0]);
const neuMat = (i) => i == 6 ? [['tangBien', mat(6), 1]] : [['neu', ['=', ['bien', 'so'], i], [['tangBien', mat(i), 1]], neuMat(i + 1)]];
module.exports = [
  { ten: 'đếm bằng sáu biến', sao: 1, mau: [...demBien, ['lap', 20, [['datBien', 'so', ['ngauNhien', 1, 6]], ...neuMat(1)]],
    ...[1, 2, 3, 4, 5, 6].flatMap((i) => [['but'], ['di', ['*', ['bien', mat(i)], 6]], ['nhacBut'], ['lui', ['*', ['bien', mat(i)], 6]], ['phai', 90], ['di', 28], ['trai', 90]])] },
  { ten: 'gieo 10 lần', sao: 0, mau: [['dsLap', 'dem', 6, 0], gieo(10, 6), ve(N6, true)] },
  { ten: 'cột cao 5 cm mỗi lần', sao: 0, mau: [['dsLap', 'dem', 6, 0], gieo(20, 6), ve(['*', ['bien', 'n'], 5], true)] },
  { ten: 'quên nhấc bút', sao: 0, mau: [['dsLap', 'dem', 6, 0], gieo(20, 6), ve(N6, false)] },
  { ten: 'vẽ sáu cột bằng nhau, không gieo', sao: 0, mau: [['dsLap', 'dem', 6, 3], ve(N6, true)] },
];
