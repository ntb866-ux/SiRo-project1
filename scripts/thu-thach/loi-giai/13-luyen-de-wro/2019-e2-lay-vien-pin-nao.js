const dau = [['dongCoToi', 'C', 50, 80], ['toc', 60]];
const ve = [['lui', 28], ['trai', 90], ['di', 135], ['phai', 90], ['di', 45], ['trai', 90], ['di', 45]];
module.exports = [
  { ten: 'lấy pin A, đường dài hơn', sao: 2, mau: [...dau, ['trai', 90], ['di', 28], ['dongCoToi', 'C', 50, 0], ['lui', 28], ['phai', 90],
    ['di', 45], ['phai', 90], ['di', 45], ['trai', 90], ['di', 135], ['trai', 90], ['di', 28], ['dongCoToi', 'C', 50, 80], ...ve] },
  { ten: 'chở pin B tới trạm rồi đứng luôn ở đó', sao: 1, mau: [...dau, ['di', 45], ['phai', 90], ['di', 45], ['trai', 90], ['di', 28], ['dongCoToi', 'C', 50, 0],
    ['di', 107], ['trai', 90], ['di', 28], ['dongCoToi', 'C', 50, 80]] },
  { ten: 'đi thẳng, húc rào chắn', sao: 0, mau: [...dau, ['di', 90]] },
];
