// Lời giải sai của bài 09-do-line-nang-cao/cho-thung-theo-vach (đọc bởi scripts/thu-thach/kiem-tra-bai.js).
// Lời giải đúng là code mẫu. Bài cần xe có lồng, nên chạy với xe mẫu:
//   SIRO_ROBOT='co-ban&xe=mau' node scripts/thu-thach/kiem-tra-bai.js 09-do-line-nang-cao/cho-thung-theo-vach
const T = ['<', ['sang', 'TRAI'], 50], P = ['<', ['sang', 'PHAI'], 50];
const DO_LINE = ['lapDen', ['va', T, P], [['neu', T, [['banh', -10, 45]], [['neu', P, [['banh', 45, -10]], [['banh', 40, 40]]]]]]];
module.exports = [
  { ten: 'quên hạ lồng, thùng văng ở khúc cua', sao: 0, mau: [['dongCoToi', 'C', 50, 80], ['di', 40], DO_LINE, ['dung'], ['lui', 25]] },
  { ten: 'quên giơ lồng, lùi kéo thùng ra khỏi ô', sao: 0, mau: [['dongCoToi', 'C', 50, 80], ['di', 40], ['dongCoToi', 'C', 50, 0], DO_LINE, ['dung'], ['lui', 25]] },
  { ten: 'thả thùng nhưng không lùi ra', sao: 2, mau: [['dongCoToi', 'C', 50, 80], ['di', 40], ['dongCoToi', 'C', 50, 0], DO_LINE, ['dung'], ['dongCoToi', 'C', 50, 80]] },
];
