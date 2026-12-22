module.exports = [
  { ten: "chỉ đọc bánh trái: chiều nào cũng lệch", sao: 1,
    mau: [["lapDen", [">", ["vongBanh", "TRAI"], 4], [["neu", ["<", ["sang", "TRAI"], 50], [["banh", 0, 35]], [["neu", ["<", ["sang", "PHAI"], 50], [["banh", 35, 0]], [["banh", 30, 30]]]]]]], ["dung"]] },
  { ten: "chỉ đọc bánh phải", sao: 1,
    mau: [["lapDen", [">", ["vongBanh", "PHAI"], 4], [["neu", ["<", ["sang", "TRAI"], 50], [["banh", 0, 35]], [["neu", ["<", ["sang", "PHAI"], 50], [["banh", 35, 0]], [["banh", 30, 30]]]]]]], ["dung"]] },
  { ten: "tổng 4 thay vì 8", sao: 0,
    mau: [["lapDen", [">", ["+", ["vongBanh", "TRAI"], ["vongBanh", "PHAI"]], 4], [["neu", ["<", ["sang", "TRAI"], 50], [["banh", 0, 35]], [["neu", ["<", ["sang", "PHAI"], 50], [["banh", 35, 0]], [["banh", 30, 30]]]]]]], ["dung"]] },
];
