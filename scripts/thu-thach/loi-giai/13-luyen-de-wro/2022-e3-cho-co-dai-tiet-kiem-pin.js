// tới(nơi): đi dọc lối giữa; chở(cỏ, thùng): lấy một cây rồi thả vào cột thùng
const B = (t) => ['bien', t];
const khoi = [
  ['dinhNghia', 'chở', [['goi', 'tới', B('cỏ')], ['di', 19], ['dongCoToi', 'C', 50, 0], ['lui', 19], ['goi', 'tới', B('thùng')], ['phai', 180], ['di', 19], ['dongCoToi', 'C', 50, 80], ['lui', 19], ['phai', 180]], ['cỏ', 'thùng']],
  ['dinhNghia', 'tới', [['phai', 90], ['di', ['-', B('nơi'), B('x')]], ['trai', 90], ['datBien', 'x', B('nơi')]], ['nơi']],
];
const cho = (...ds) => [['dongCoToi', 'C', 50, 80], ['toc', 70], ['datBien', 'x', -60], ...ds.map(([a, b]) => ['goi', 'chở', a, b]), ...khoi];
module.exports = [
  { ten: 'cả ba vào thùng gần: 27 điểm', sao: 1, mau: cho([-90, -72], [-30, -60], [30, -48]) },
  { ten: 'chở B trước rồi mới A: 33 điểm nhưng hết pin', sao: 2, mau: cho([-30, 81], [-90, -60], [30, 93]) },
  { ten: 'B vào thùng gần, A và C vào thùng xa: hơn 600 cm', sao: 2, mau: cho([-30, -60], [-90, 81], [30, 93]) },
  { ten: 'chỉ chở một cây', sao: 0, mau: cho([-90, -60]) },
];
