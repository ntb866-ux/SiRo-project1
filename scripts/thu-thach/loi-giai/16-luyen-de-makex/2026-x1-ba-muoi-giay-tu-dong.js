const QUANG = [65, 25, 50, 30, 85, 20];
// ds: thứ tự các vệ tinh (0 vàng, 1 xanh lá, 2 đỏ, 3 xanh dương, 4 tím, 5 cam); cái cuối không cần lùi về
const di = (ds) => ds.flatMap((i, k) => {
  const q = ((i - (k ? ds[k - 1] : 0)) * 60 + 540) % 360 - 180;
  return [...(q > 0 ? [['phai', q]] : q < 0 ? [['trai', -q]] : []), ['di', QUANG[i]], ...(k < ds.length - 1 ? [['lui', QUANG[i]]] : [])];
});
module.exports = [
  { ten: 'gần trước: cam, xanh lá, xanh dương, vàng', sao: 1, mau: di([5, 1, 3, 0]) },
  { ten: 'nhiều điểm trước: vàng, tím, xanh lá', sao: 2, mau: di([0, 4, 1]) },
  { ten: 'xanh lá, xanh dương, vàng để cuối', sao: 3, mau: di([1, 3, 0]) },
  { ten: 'theo vòng: vàng, xanh lá, đỏ', sao: 2, mau: di([0, 1, 2]) },
  { ten: 'chỉ làm vệ tinh cam', sao: 0, mau: di([5]) },
];
