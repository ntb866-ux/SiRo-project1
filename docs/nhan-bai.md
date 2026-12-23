# Nhãn để lọc bài

Trang chọn bài lọc được theo lớp, thời gian làm bài và kĩ năng, ở cả hai cách xem. Mỗi bài có một tệp nhãn `public/san-robot-ao/nhan/<chặng>/<bài>.json`:

```json
{"lop":7,"phut":30,"kiNang":["lap","reNhanh","mau","doLine"]}
```

- `lop`: bài vừa sức **từ** lớp mấy (6, 7, 8, 9, hoặc 10 là lớp 10 trở lên).
- `phut`: thời gian làm bài trên sân (15, 30, 60, hoặc 90 là 90 phút trở lên), chưa tính mở đầu và câu hỏi củng cố. Bài 30 phút vừa một tiết 45 phút.
- `kiNang`: các mã trong bảng dưới.

| Mã | Kĩ năng | Mã | Kĩ năng |
|---|---|---|---|
| `diQuay` | Đi và quay theo số đo, không dùng cảm biến | `mau` | Cảm biến màu, độ sáng, camera |
| `lap` | Vòng lặp | `gyro` | Con quay |
| `reNhanh` | Nếu … thì | `doLine` | Dò line |
| `bien` | Biến | `meCung` | Mê cung |
| `khoiRieng` | Khối tự tạo | `mangVat` | Nâng, đẩy, chở vật |
| `danhSach` | Danh sách | `butVe` | Bút vẽ |
| `cham` | Cảm biến chạm, nút bấm | `mecanum` | Xe mecanum |
| `khoangCach` | Cảm biến khoảng cách | | |

## Cách chọn lớp và số phút

Cả hai là ước lượng, chưa đo trên lớp học thật. Dạy thử thấy khác thì sửa thẳng tệp nhãn.

**Lớp** chọn theo kiến thức nặng nhất mà học sinh phải dùng để giải bài, đối chiếu chương trình GDPT 2018:

| Từ lớp | Kiến thức cần | Ví dụ |
|---|---|---|
| 6 | số nguyên, số đo góc, lặp, rẽ nhánh đơn giản | dừng cách tường 20 cm |
| 7 | tốc độ, đồ thị quãng đường–thời gian, tỉ lệ, góc và đường thẳng song song, phản xạ ánh sáng; biến và khối tự tạo | dò line ba mắt, đo tốc độ xe |
| 8 | định lí Pythagore, tam giác đồng dạng, hàm số bậc nhất, đòn bẩy; danh sách, chương trình nhiều phần | đo bề rộng con sông |
| 9 | như lớp 8, nhưng chương trình dài hoặc phải ghép nhiều thuật toán | giao pin theo mức ưu tiên |
| 10 | cộng vận tốc, quãng trượt theo bình phương vận tốc | thuyền qua sông |

**Số phút** suy ra từ code mẫu: số khối, độ lồng nhau, số loại cảm biến, thời gian một lượt chạy. Mốc được chọn cho khớp lộ trình 26 buổi (30 phút làm bài mỗi buổi).

## Thêm nhãn cho bài mới

Viết xong code mẫu thì chạy:

```
node scripts/thu-thach/gan-nhan.js <chặng>/<bài> <lớp> [kĩ năng thêm …]
```

Lệnh này tự suy ra số phút và kĩ năng rồi ghi tệp nhãn. Mở tệp xem lại: việc đẩy vật bằng mũi xe (không dùng động cơ) phải tự thêm `mangVat`. Kiểm tra mọi bài: `node scripts/thu-thach/kiem-tra-nhan.js`. GitHub cũng tự chạy lệnh này trên mỗi pull request có thêm bài.

## Gửi liên kết đã lọc sẵn

Bộ lọc nằm ngay trong địa chỉ trang, nên chép địa chỉ gửi cho học sinh là đủ. Ví dụ bài dò line cho lớp 6 và 7, làm trong 30 phút trở lại: `san-robot-ao/index.html?lop=6,7&phut=15,30&kiNang=doLine`.
