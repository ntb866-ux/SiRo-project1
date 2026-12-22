const GIAO = (q) => [['di', q], ['lui', q], ['phai', 90], ['di', 45], ['trai', 90]];
module.exports = [
  { ten: 'ba chậu cùng một quãng 40', sao: 0, ma: [['toc', 60], ['lap', 3, GIAO(40)]] },
  { ten: 'giao đủ ba chậu, quên đóng cửa', sao: 1, ma: [['toc', 60]].concat(GIAO(40), GIAO(60), GIAO(89)) },
];
