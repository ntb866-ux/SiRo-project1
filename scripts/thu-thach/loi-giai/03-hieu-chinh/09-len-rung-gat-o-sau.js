module.exports = [
  { ten: "không dùng vòng lặp", sao: 2,
    mau: [["quayBanh", 4.82, 3.03, "VONG"], ["quayBanh", 3.03, 4.82, "VONG"], ["quayBanh", 4.82, 3.03, "VONG"], ["quayBanh", 3.03, 4.82, "VONG"]] },
  { ten: "hai bánh bằng nhau", sao: 0,
    mau: [["lap", 2, [["quayBanh", 4, 4, "VONG"], ["quayBanh", 4, 4, "VONG"]]]] },
  { ten: "đổi nhầm bánh trong với bánh ngoài", sao: 0,
    mau: [["lap", 2, [["quayBanh", 3.03, 4.82, "VONG"], ["quayBanh", 4.82, 3.03, "VONG"]]]] },
];
