// Chương trình mẫu nhưng dừng sau viên pin đầu tiên (biến "pin" chỉ được tới 1)
const goc = JSON.stringify(require('../../../../public/san-robot-ao/code-mau/13-luyen-de-wro/2021-j2-giao-pin-xe-dien.json').chuongTrinh);
module.exports = [
  { ten: 'chỉ giao một viên pin cho xe điện', sao: 1, mau: JSON.parse(goc.replace('["<",["bien","pin"],4]', '["<",["bien","pin"],2]')) },
  { ten: 'chỉ đi khảo sát', sao: 0, mau: [['dongCoToi', 'C', 50, 80], ['toc', 70], ['lap', 6, [['di', 25]]]] },
];
