module.exports = [
  { ten: "không để ý đèn, chạy suốt", sao: 1, bienThe: [1],
    mau: [["lapMai", [["neu", ["<", ["kc"], 20], [["phai", 90]], [["chay"]]]]]] },
  { ten: "chỉ xem đèn một lần lúc đầu", sao: 2, bienThe: [0],
    mau: [["cho", ["<", ["sangPhong"], 50]], ["lapMai", [["neu", ["<", ["kc"], 20], [["phai", 90]], [["chay"]]]]]] },
  { ten: "làm ngược: sáng mới chạy", sao: 0, bienThe: [2],
    mau: [["lapMai", [["neu", [">", ["sangPhong"], 50], [["neu", ["<", ["kc"], 20], [["phai", 90]], [["chay"]]]], [["dung"]]]]]] },
];
