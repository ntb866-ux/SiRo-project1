// Lời giải kiểm tra bài 11-nhiem-vu-tham-hiem/07-xe-thang-nghe-nut-bam (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const KHUNG = (cho) => [['goi', 'đợi bấm'], ['dongCoToi', 'C', 50, 60], ['goi', 'đợi bấm'], ['chay'], ['goi', 'đợi bấm'], ['dung'],
  ['goi', 'đợi bấm'], ['dongCoToi', 'C', 50, 0], ['dinhNghia', 'đợi bấm', cho]];
const BAM = [{ dungYen: 1 }, { dungYen: 1.5 }, { vung: 'den' }, { dungYen: 1 }];
module.exports = [
  { ten: 'đợi thả rồi đợi bấm', sao: 3, mau: KHUNG([['cho', ['khong', ['nut']]], ['cho', ['nut']]]), bamNut: BAM },
  { ten: 'quên đợi thả nút: một lần bấm tính hai lần', sao: 2, mau: KHUNG([['cho', ['nut']]]), bamNut: BAM },
  { ten: 'người bấm dừng quá sớm', sao: 0, mau: KHUNG([['cho', ['khong', ['nut']]], ['cho', ['nut']]]), bamNut: [{ dungYen: 1 }, { dungYen: 1.5 }, { giay: 1 }, { dungYen: 1 }] },
];
