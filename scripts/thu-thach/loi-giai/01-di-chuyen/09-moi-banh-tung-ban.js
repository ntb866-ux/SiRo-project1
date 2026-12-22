module.exports = [
  { ten: "không dùng vòng lặp", sao: 2,
    mau: [["phai", 72], ["bip"], ["nghi", 1], ["phai", 72], ["bip"], ["nghi", 1], ["phai", 72], ["bip"], ["nghi", 1], ["phai", 72], ["bip"], ["nghi", 1], ["phai", 72], ["bip"], ["nghi", 1]] },
  { ten: "quay 60 độ (chia nhầm cho 6)", sao: 0,
    mau: [["lap", 5, [["phai", 60], ["bip"], ["nghi", 1]]]] },
  { ten: "quay không nghỉ", sao: 0,
    mau: [["lap", 5, [["phai", 72]]]] },
  { ten: "quay trái", sao: 0,
    mau: [["lap", 5, [["trai", 72], ["bip"], ["nghi", 1]]]] },
];
