// Lời giải kiểm tra bài 08-thu-thach-co-ban/forklift-0-xe-nang-nam-cham (đọc bởi scripts/thu-thach/kiem-tra-bai.js)
const LAM = (ha, len) => [['dongCoToi', 'C', 50, 720], ['di', 60], ['dongCoToi', 'C', 30, ha], ['dongCo', 'D', 100], ['dongCoToi', 'C', 30, len],
  ['lui', 45], ['phai', 90], ['di', 40], ['dongCoToi', 'C', 30, 360], ['dungDongCo', 'D']];
module.exports = [
  { ten: 'hạ sát, hút, nâng, chở, hạ, nhả', sao: 3, mau: LAM(360, 720) },
  { ten: 'bật nam châm khi còn cách 2,5 cm', sao: 0, mau: LAM(720, 720) },
  { ten: 'quên bật nam châm', sao: 0, mau: LAM(360, 720).filter((l) => l[0] != 'dongCo') },
];
