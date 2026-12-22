// Chương trình mẫu nhưng chỉ xếp hai xe đầu hàng
const ct = JSON.parse(JSON.stringify(require('../../../../public/san-robot-ao/code-mau/13-luyen-de-wro/2021-j1-xep-xe-vao-bai.json').chuongTrinh));
ct.find((l) => l[0] == 'lap')[1] = 2;
module.exports = [
  { ten: 'chỉ xếp hai xe đầu hàng', sao: 1, mau: ct },
];
