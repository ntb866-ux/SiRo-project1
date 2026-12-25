# Kho code mẫu cho xe lắp mô-đun

Tệp này sinh tự động bằng `node scripts/code-mau/tao-tai-lieu.js` từ các tệp `public/san-robot-ao/code-mau/<mã-bài>.json`. Đừng sửa tay tệp này. PR thêm bài cũng đừng commit tệp này: sau khi gộp vào master, GitHub Actions tự chạy lại lệnh và commit (tránh xung đột giữa các PR chạy song song).

## Dùng trong lớp

Mọi bài chạy bằng xe lắp mô-đun (kiểu mBot); robot cũ của GEARS đã bỏ. Robot mẫu của mỗi bài lắp theo cách ghi bên dưới. Dưới đề bài có mục **Xe của bạn** giải thích vì sao lắp như vậy.

- Học sinh không thấy code mẫu. Khung đề bài có mục **Khối cần dùng**: các khối di chuyển, cảm biến, thiết bị, điều khiển (đợi, lặp, nếu) và biến lấy tự động từ chương trình mẫu, để rời với số mặc định; kéo hoặc bấm để đưa sang vùng khối. Kiểm tra: `node scripts/code-mau/kiem-tra-khoi-can-dung.js`.
- Cuối khung đề bài có mục **Dành cho giáo viên**: nhập đúng mật khẩu thì xem được code mẫu, nhớ tới khi đóng tab hoặc bấm **Khóa lại**. Đổi mật khẩu: `node scripts/code-mau/doi-mat-khau.js`; đừng ghi mật khẩu vào kho mã. Khóa chỉ che trên trang, các tệp `code-mau/*.json` vẫn công khai. Nút **Mở code mẫu** trong mục đó lắp lại xe đúng như xe của mẫu (cảm biến đúng chỗ, đúng cổng; bỏ chỗ đã sửa trên bảng lắp ráp) rồi nạp chương trình mẫu vào vùng khối (không ghi đè bài làm đã lưu). Kiểm tra: `node scripts/code-mau/kiem-tra-nut-code-mau.js`.
- Vào bài, học sinh chọn **Robot mẫu** hoặc **Tự lắp robot** (xe trống, mở luôn bảng Lắp ráp xe). Robot mẫu sửa được hết: tháo, dời, thêm cảm biến và thiết bị, đổi bánh, cơ cấu ở mũi, màu sơn. Trong bảng Lắp ráp xe có hai lựa chọn **Lắp thêm vào robot mẫu** và **Lắp robot từ đầu**, đổi qua lại không mất xe đang lắp. Xe đã sửa hoặc tự lắp lưu riêng cho từng bài trên máy đó; lần sau vào bài có thêm lựa chọn **Dùng tiếp xe này**. Đổi lại lúc nào cũng được ở mục **Xe của bạn**: nút **Lắp ráp xe**, **Đổi robot**, **Về robot mẫu**. Thêm `&chonXe=0` vào địa chỉ bài thì vào thẳng bằng robot mẫu, không hỏi. Kiểm tra: `node scripts/code-mau/kiem-tra-chon-xe.js`.
- Học sinh dùng xe khác robot mẫu thì mục **Xe của bạn** nêu thiết bị còn thiếu so với robot mẫu, và mục **Khối cần dùng** đổi cổng động cơ theo xe đang dùng.

Mở thẳng bài kèm chương trình mẫu (để chiếu trên lớp): nhập mật khẩu ở một bài rồi, trong cùng tab đó, thêm `&xe=mau` vào địa chỉ bài, ví dụ `index.html?baiTap=03-cam-bien-mau/01-dung-o-vach&xe=mau`.

## Kiểm tra

```bash
cd public && python3 -m http.server 1337 &
node scripts/code-mau/kiem-tra-code-mau.js            # mọi bài
node scripts/code-mau/kiem-tra-code-mau.js cam-bien-mau   # một nhóm bài
```

Mỗi tệp ghi số sao mong đợi (`sao`); lệnh chạy code mẫu trên mọi phiên bản sân và báo sai nếu số sao khác.

## Định dạng tệp

| Trường | Nghĩa |
|---|---|
| `tenXe` | Tên ngắn của cách lắp xe |
| `giaiThichXe` | Vì sao gắn cảm biến ở những chỗ đó |
| `xe` | Cấu hình lắp ráp, cùng định dạng trường `sraXe` (xem `public/san-robot-ao/xe/README.md`) |
| `robotThem` | (tuỳ chọn) Trường thêm vào tệp robot, ví dụ `sraMotorYeu` |
| `chuongTrinh` | Chương trình viết gọn, xem chú thích đầu `public/san-robot-ao/core/code-mau.js` |
| `giaiThichCode` | Chương trình làm gì |
| `sao` | Số sao code mẫu đạt được trên mọi phiên bản sân (mảng nếu số sao thay đổi giữa các lượt) |
| `ghiChu` | (tuỳ chọn) Giới hạn của xe trong bài này |

## Chặng 1 · Di chuyển

### Tiến tới ô đích

`01-di-chuyen/01-tien-toi-o-dich` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 1 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    đi tới 100 cm
```

Ô đích cách 100 cm phía trước: một khối "đi tới 100 cm".

### Rẽ tới ô đích

`01-di-chuyen/02-re-toi-o-dich` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    đi tới 100 cm
    quay phải 90 độ
    đi tới 100 cm
```

Đi lên 100 cm, quay phải 90°, đi tiếp 100 cm. Đi lên trước để tránh hồ nước.

### Đỗ xe vào bãi

`01-di-chuyen/03-do-xe-vao-bai` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    đi tới 75 cm
    quay trái 90 độ
    đi lùi 85 cm
```

Đi tới ngang cửa bãi, quay trái để đầu xe hướng ra cửa, rồi lùi vào bãi.

### Đi qua 3 điểm theo thứ tự

`01-di-chuyen/04-qua-ba-diem` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    đi tới 75 cm
    quay phải 90 độ
    đi tới 75 cm
    đi lùi 125 cm
```

Tiến tới điểm 1, rẽ phải tới điểm 2, rồi lùi thẳng về điểm 3 thay vì quay đầu.

### Mời bánh từng bạn

`01-di-chuyen/09-moi-banh-tung-ban` · sân `san-choi-tron` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 5 lần
        quay phải 72 độ
        bíp
        chờ 1 giây
```

Năm bạn cách đều nên lần nào cũng quay 360 : 5 = 72°. Ba việc quay, bíp, đợi lặp lại y hệt cho từng bạn.

### Vẽ hình vuông

`01-di-chuyen/05-ve-hinh-vuong` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm qua lỗ giữa tấm đáy, ngay dưới điểm giữa trục hai bánh. Đó là tâm quay của xe: khi xe quay tại chỗ, ngòi bút đứng yên nên các góc của hình vẽ nhọn, không bị vẽ thành cung tròn. Con quay (gyro) trên nắp mạch chủ giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc. Tháo hết cảm biến khác cho xe nhẹ.

```
khi bắt đầu
    hạ bút
    lặp lại 4 lần
        đi tới 75 cm
        quay phải 90 độ
```

Hạ bút rồi lặp 4 lần: đi 75 cm, quay phải 90°. Xe vẽ đúng hình vuông và về ô xuất phát.

### Đưa báo theo đường ngắn nhất

`01-di-chuyen/06-dua-bao-duong-ngan-nhat` · sân `pho-dua-bao` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    quay trái 90 độ
    đi tới 80 cm
    đi lùi 80 cm
    quay phải 90 độ
    đi tới 80 cm
    lặp lại 2 lần
        quay phải 90 độ
        đi tới 40 cm
        quay trái 90 độ
        đi tới 40 cm
```

Ghé nhà lẻ loi ở góc dưới trái trước, lùi về (khỏi phải quay đầu), rồi đi lên qua hai nhà. Hai nhà cuối nằm chéo như bậc thang nên lặp lại 2 lần "phải 40, lên 40". Tổng cộng 400 cm.

### Tàu về cảng theo đường thẳng

`01-di-chuyen/07-tau-ve-cang-canh-huyen` · sân `bien-hai-dang` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    đi tới 100 cm
    quay phải 90 độ
    đi tới 75 cm
    quay phải 127 độ
    đi tới 125 cm
```

Hai cạnh góc vuông là 100 và 75 cm nên cạnh huyền dài 125 cm. Góc trong tại phao thứ hai khoảng 53°, góc cần quay là 180° − 53° = 127°.

### Đi dọc hàng cây xiên

`01-di-chuyen/08-di-doc-hang-cay-xien` · sân `vuon-cay-hang-xien` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 2 lần
        đi tới 140 cm
        quay phải 90 độ
        đi tới 50 cm
        quay phải 90 độ
        đi tới 140 cm
        quay trái 150 độ
```

Mỗi vòng lặp đi một hình chữ U quanh một hàng cây. Cuối chữ U thứ nhất robot nhìn xuống dưới, quay trái 180° − 30° = 150° thì hướng của nó song song với hàng 2. Lần quay cuối cùng ở nhà kho là thừa nhưng không ảnh hưởng, đổi lại chương trình chỉ còn 7 khối.

## Chặng 2 · Vòng lặp và biến

### Hình vuông bằng vòng lặp

`02-vong-lap/01-hinh-vuong-vong-lap` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    lặp lại 4 lần
        đi tới 100 cm
        quay phải 90 độ
```

Vòng lặp 4 lần, mỗi lần đi 100 cm rồi quay phải 90°: 3 khối thay cho 8 khối.

### Ba tua-bin gió

`02-vong-lap/02-khoi-tu-tao-tua-bin-gio` · sân `canh-dong-gio` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm ngay dưới điểm giữa trục hai bánh, là tâm quay của xe, nên khi quay tại chỗ ngòi bút đứng yên và góc của hình vẽ nhọn. Con quay trên nắp mạch chủ giúp đi thẳng, quay đúng góc.

```
khi bắt đầu
    tua-bin
    đi tới 75 cm
    tua-bin
    quay phải 90 độ
    đi tới 100 cm
    tua-bin
    định nghĩa khối tua-bin
        hạ bút
        lặp lại 3 lần
            đi tới 25 cm
            đi lùi 25 cm
            quay phải 120 độ
        nhấc bút
```

Khối "tua-bin" hạ bút, vẽ 3 cánh rồi nhấc bút, trả xe về đúng trục và đúng hướng cũ. Chương trình chính chỉ lo đi từ chỗ này sang chỗ kia và gọi khối đó ba lần.

### Tìm ba lỗi của xe tưới hoa

`02-vong-lap/03-go-loi-xe-tuoi-hoa` · sân `vuon-hoa` · code mẫu đạt **3 sao** · 6 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 3 lần
        quay phải 45 độ
        đi tới 36 cm
        quay trái 90 độ
        đi tới 36 cm
        quay phải 45 độ
```

Mỗi vòng lặp đi một chữ V nằm ngang: quay phải 45°, đi 36 cm tới luống hoa bên phải, quay trái 90°, đi 36 cm tới luống bên trái, rồi quay phải 45° để nhìn lại lên trên. Lặp 3 lần là đủ sáu luống.

### Gieo xúc xắc 20 lần

`02-vong-lap/04-gieo-xuc-xac-20-lan` · sân `bieu-do-xuc-xac` · code mẫu đạt **3 sao** · 23 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm ngay dưới điểm giữa trục hai bánh, là tâm quay của xe, nên khi quay tại chỗ ngòi bút đứng yên và góc của hình vẽ nhọn. Con quay trên nắp mạch chủ giúp đi thẳng, quay đúng góc.

```
khi bắt đầu
    đặt dem = danh sách 6 mục, mục nào cũng là 0
    lặp lại 20 lần
        đặt mat = số ngẫu nhiên từ 1 đến 6
        đặt mục số (mat - 1) của danh sách dem = (mục số (mat - 1) của danh sách dem + 1)
    với mỗi n trong danh sách dem
        hạ bút
        đi tới (n * 6) cm
        nhấc bút
        đi lùi (n * 6) cm
        quay phải 90 độ
        đi tới 28 cm
        quay trái 90 độ
```

Danh sách "dem" có sáu ô, lúc đầu đều là 0. Mỗi lần gieo, ô của mặt vừa ra được cộng 1. Danh sách đánh số từ 0 nên ô của mặt 1 là ô số 0, vì vậy có phép trừ 1. Gieo xong, robot lấy từng ô ra, vẽ một cột cao 6 cm cho mỗi lần đếm, rồi lùi về chân cột và sang cột kế tiếp.

## Chặng 2 · Hiệu chỉnh động cơ

### Một vòng bánh đi bao xa?

`03-hieu-chinh/01-chu-vi-banh` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 1 khối

**Xe: Xe trần (không cảm biến).** không gắn cảm biến.

Bài hiệu chỉnh động cơ chỉ cần hai motor và bộ đếm vòng (encoder) trong motor, nên tháo hết cảm biến. Không có con quay thì xe đi đúng như bánh quay, sai ở đâu thấy ngay ở đó.

```
khi bắt đầu
    quay bánh trái 4,5 bánh phải 4,5 vòng
```

Bánh xe đường kính 6,37 cm nên chu vi 20 cm. 90 cm ÷ 20 cm = 4,5 vòng.

### Quay đúng một góc vuông

`03-hieu-chinh/02-quay-goc-vuong` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 2 khối

**Xe: Xe trần (không cảm biến).** không gắn cảm biến.

Bài hiệu chỉnh động cơ chỉ cần hai motor và bộ đếm vòng (encoder) trong motor, nên tháo hết cảm biến. Không có con quay thì xe đi đúng như bánh quay, sai ở đâu thấy ngay ở đó.

```
khi bắt đầu
    quay bánh trái 161 bánh phải -161 độ
    quay bánh trái 3 bánh phải 3 vòng
```

Quay tại chỗ: mỗi bánh lăn trên vòng tròn đường kính bằng khoảng cách hai bánh (11,4 cm). Thân quay 90° thì mỗi bánh lăn 90 × 11,4 ÷ 6,37 ≈ 161° quanh trục của nó. Sau đó đi 3 vòng = 60 cm.

### Bánh to, bánh nhỏ

`03-hieu-chinh/03-banh-to-banh-nho` · sân `luoi-toa-do` · code mẫu đạt **2 sao** · 1 khối

**Xe: Xe trần, bánh to (không cảm biến).** bánh to.

Bài hiệu chỉnh động cơ chỉ cần hai motor và bộ đếm vòng (encoder) trong motor, nên tháo hết cảm biến. Không có con quay thì xe đi đúng như bánh quay, sai ở đâu thấy ngay ở đó.

```
khi bắt đầu
    quay bánh trái 2 bánh phải 2 vòng
```

Bánh to có chu vi 30 cm: 60 cm ÷ 30 cm = **2 vòng**. Đổi sang bánh nhỏ, chu vi 15 cm: 60 cm ÷ 15 cm = **4 vòng**.

> Chương trình mẫu dành cho bánh to. Muốn đủ 3 sao, bấm "Xe bánh nhỏ", sửa số vòng thành 4 rồi chạy lại.

### Xe bị lệch: bù cho motor yếu

`03-hieu-chinh/04-bu-motor-lech` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe trần, motor phải yếu 8 %.** không gắn cảm biến.

Bài hiệu chỉnh động cơ chỉ cần hai motor và bộ đếm vòng (encoder) trong motor, nên tháo hết cảm biến. Không có con quay thì xe đi đúng như bánh quay, sai ở đâu thấy ngay ở đó. Motor bên phải được cho yếu đi 8 % giống robot của bài.

```
khi bắt đầu
    chạy bánh trái 50 % bánh phải 54,3 %
    chờ 3,5 giây
    dừng lại
```

Motor phải yếu 8 % nên cho bánh phải nhiều điện hơn: 50 ÷ 0,92 ≈ 54,3 %. Hai bánh quay đều thì xe đi thẳng.

### Đi 1 mét trong đúng 4 giây

`03-hieu-chinh/05-mot-met-bon-giay` · sân `luoi-toa-do` · code mẫu đạt **1 đến 3 sao** · 3 khối

**Xe: Xe trần (không cảm biến).** không gắn cảm biến.

Bài hiệu chỉnh động cơ chỉ cần hai motor và bộ đếm vòng (encoder) trong motor, nên tháo hết cảm biến. Không có con quay thì xe đi đúng như bánh quay, sai ở đâu thấy ngay ở đó.

```
khi bắt đầu
    chạy bánh trái 45,5 % bánh phải 45,5 %
    chờ 3,72 giây
    dừng lại
```

Cần 25 cm/s. Chạy thử đo tốc độ rồi chỉnh phần trăm và thời gian: bánh còn quay thêm chừng 0,3 giây sau lệnh dừng, nên chờ khoảng 3,7 giây thì tổng thời gian bánh chạy gần 4 giây, và tăng tốc độ lên khoảng 45,5 % cho đủ 100 cm.

> Sao 2 và sao 3 đòi thời gian chạy đúng tới 0,05 giây, mà lệnh "chờ" đếm theo đồng hồ máy tính: máy chậm hay bận thì mỗi lượt lệch vài phần trăm giây. Code mẫu luôn hoàn thành nhiệm vụ, còn số sao thay đổi giữa các lượt (đo được từ 1 đến 3 sao). Đây cũng là một bài học: hẹn giờ không chính xác bằng đếm vòng bánh.

### Chạy theo đồ thị

`03-hieu-chinh/06-chay-theo-do-thi` · sân `do-thi-quang-duong` · code mẫu đạt **3 sao** · 9 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần hai động cơ chạy đúng tốc độ trong đúng thời gian. Con quay trên nắp để xem bảng số đo, chương trình không dùng tới.

```
khi bắt đầu
    chạy bánh trái 26 % bánh phải 26 %
    chờ 4 giây
    dừng lại
    chờ 3 giây
    chạy bánh trái 34 % bánh phải 34 %
    chờ 2 giây
    chạy bánh trái -26 % bánh phải -26 %
    chờ 4 giây
    dừng lại
```

Mỗi đoạn của đồ thị thành một cặp "chạy bánh, chờ". Số phần trăm là vận tốc của đoạn đó chia cho 0,58, số giây chờ là bề ngang của đoạn trên trục thời gian.

### Hai xe gặp nhau

`03-hieu-chinh/07-hai-xe-gap-nhau` · sân `duong-hai-xe` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    chạy bánh trái 17 % bánh phải 17 %
    chờ 8 giây
    dừng lại
```

Taxi cần 8 giây để tới trạm. Robot đi 80 cm trong 8 giây thì tốc độ là 10 cm/s, chia cho 0,58 được khoảng 17 %. Chạy đều 17 % trong 8 giây rồi dừng.

### Thuyền qua sông có dòng chảy

`03-hieu-chinh/08-thuyen-qua-song` · sân `song-co-dong-chay` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    đặt tốc độ 26 %
    quay trái 37 độ
    đi tới 160 cm
```

Chếch mũi 37° ngược dòng thì phần vận tốc 15 × sin 37° = 9 cm/s vừa khử dòng nước, còn 15 × cos 37° = 12 cm/s đưa thuyền thẳng sang bờ kia. Đi 150 cm so với nước để qua sông, thêm 10 cm ở hai đầu bến.

### Len rừng gạt ổ sâu

`03-hieu-chinh/09-len-rung-gat-o-sau` · sân `rung-len-loi` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 2 lần
        quay bánh trái 4,82 bánh phải 3,03 vòng
        quay bánh trái 3,03 bánh phải 4,82 vòng
```

Khối thứ nhất vòng bên trái một cây: bánh trái ở ngoài nên lăn 4,82 vòng, bánh phải 3,03 vòng. Khối thứ hai đổi vai hai bánh để vòng bên phải cây kế tiếp. Bốn cây là hai lần lặp.

## Chặng 2 · Bút vẽ và đa giác

### Vẽ tam giác đều

`07-but-ve/01-tam-giac-deu` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm qua lỗ giữa tấm đáy, ngay dưới điểm giữa trục hai bánh. Đó là tâm quay của xe: khi xe quay tại chỗ, ngòi bút đứng yên nên các góc của hình vẽ nhọn, không bị vẽ thành cung tròn. Con quay (gyro) trên nắp mạch chủ giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc. Tháo hết cảm biến khác cho xe nhẹ.

```
khi bắt đầu
    hạ bút
    lặp lại 3 lần
        đi tới 100 cm
        quay phải 120 độ
```

Hạ bút rồi lặp 3 lần: đi 100 cm, quay phải 120°. Xe phải quay góc ngoài 120° (180° − 60°), không phải góc trong 60° của tam giác đều.

### Vẽ lục giác đều (tổ ong)

`07-but-ve/02-luc-giac-deu` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm qua lỗ giữa tấm đáy, ngay dưới điểm giữa trục hai bánh. Đó là tâm quay của xe: khi xe quay tại chỗ, ngòi bút đứng yên nên các góc của hình vẽ nhọn, không bị vẽ thành cung tròn. Con quay (gyro) trên nắp mạch chủ giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc. Tháo hết cảm biến khác cho xe nhẹ.

```
khi bắt đầu
    hạ bút
    lặp lại 6 lần
        đi tới 50 cm
        quay phải 60 độ
```

Hạ bút rồi lặp 6 lần: đi 50 cm, quay phải 60°. Tổng các góc quay là 6 × 60° = 360°: xe quay đúng một vòng là khép hình.

### Vẽ ngôi sao năm cánh

`07-but-ve/03-ngoi-sao-5-canh` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm qua lỗ giữa tấm đáy, ngay dưới điểm giữa trục hai bánh. Đó là tâm quay của xe: khi xe quay tại chỗ, ngòi bút đứng yên nên các góc của hình vẽ nhọn, không bị vẽ thành cung tròn. Con quay (gyro) trên nắp mạch chủ giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc. Tháo hết cảm biến khác cho xe nhẹ.

```
khi bắt đầu
    hạ bút
    lặp lại 5 lần
        đi tới 100 cm
        quay phải 144 độ
```

Hạ bút rồi lặp 5 lần: đi 100 cm, quay phải 144°. Tổng góc quay 5 × 144° = 720°: xe quay hai vòng mới khép được ngôi sao.

### Vẽ ngôi nhà theo hình mẫu

`07-but-ve/04-ve-ngoi-nha-theo-mau` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm qua lỗ giữa tấm đáy, ngay dưới điểm giữa trục hai bánh. Đó là tâm quay của xe: khi xe quay tại chỗ, ngòi bút đứng yên nên các góc của hình vẽ nhọn, không bị vẽ thành cung tròn. Con quay (gyro) trên nắp mạch chủ giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc. Tháo hết cảm biến khác cho xe nhẹ.

```
khi bắt đầu
    hạ bút
    đi tới 75 cm
    quay phải 30 độ
    đi tới 75 cm
    quay phải 120 độ
    đi tới 75 cm
    quay phải 30 độ
    đi tới 75 cm
    quay phải 90 độ
    đi tới 75 cm
    quay phải 90 độ
```

Hạ bút, đi lên tường trái, quay 30° vẽ mái trái, quay 120° vẽ mái phải, quay 30° đi xuống tường phải, quay 90° vẽ nền, quay 90° về hướng xuất phát.

### Vẽ xoắn ốc vuông

`07-but-ve/05-xoan-oc-vuong` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm ngay dưới điểm giữa trục hai bánh, là tâm quay của xe, nên khi quay tại chỗ ngòi bút đứng yên và góc của hình vẽ nhọn. Con quay trên nắp mạch chủ giúp đi thẳng, quay đúng góc.

```
khi bắt đầu
    hạ bút
    đặt canh = 10
    lặp lại 10 lần
        đi tới canh cm
        quay phải 90 độ
        thay đổi canh thêm 10
```

Biến "canh" giữ độ dài của cạnh sắp vẽ. Mỗi vòng lặp đi đúng độ dài đó, quay phải 90° rồi tăng biến thêm 10 cho cạnh sau.

### Vẽ đường tròn bán kính 40 cm

`07-but-ve/06-duong-tron-ban-kinh-40` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 6 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm ngay dưới điểm giữa trục hai bánh, là tâm quay của xe, nên khi quay tại chỗ ngòi bút đứng yên và góc của hình vẽ nhọn. Con quay trên nắp mạch chủ giúp đi thẳng, quay đúng góc.

```
khi bắt đầu
    hạ bút
    chạy bánh trái 60 % bánh phải 45 %
    chờ đến khi (góc quay > 357)
    dừng lại
```

Hai bánh chạy 60 % và 45 %, tỉ số 4 : 3 bằng tỉ số bán kính hai vết bánh, nên tâm xe đi trên đường tròn bán kính 40 cm. Con quay báo thân xe quay gần đủ 360° thì dừng.

### Một khối vẽ mọi đa giác

`07-but-ve/07-khoi-ve-da-giac` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 14 khối

**Xe: Xe vẽ: bút ở tâm quay và con quay.** con quay trên nắp.

Bút vẽ cắm ngay dưới điểm giữa trục hai bánh, là tâm quay của xe, nên khi quay tại chỗ ngòi bút đứng yên và góc của hình vẽ nhọn. Con quay trên nắp mạch chủ giúp đi thẳng, quay đúng góc.

```
khi bắt đầu
    đa giác (3; 40)
    đi tới 60 cm
    đa giác (4; 30)
    đi tới 60 cm
    đa giác (6; 24)
    định nghĩa khối đa giác (n, canh)
        hạ bút
        lặp lại n lần
            đi tới canh cm
            quay trái (360 / n) độ
        nhấc bút
```

Khối "đa giác" nhận số cạnh n và độ dài cạnh, lặp n lần "đi một cạnh, quay trái 360 : n độ". Chương trình chính gọi khối đó ba lần với ba cặp số, giữa hai lần gọi đi 60 cm khi bút đã nhấc.

## Chặng 3 · Cảm biến chạm và khoảng cách

### Chạm tường thì dừng

`03-cam-bien-cham-khoang-cach/01-cham-tuong-thi-dung` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe có tấm cản trước.** công tắc chạm dưới mũi (x = 0 cm); con quay trên nắp.

Công tắc chạm gắn giữa thanh dưới mũi, ngay sau tấm cản: tường ép tấm cản thì công tắc đóng. Thêm con quay để xe chạy thẳng tới tường.

```
khi bắt đầu
    đi tới mãi
    chờ đến khi đang chạm
    dừng lại
    bíp
```

Chạy mãi, chờ đến khi cảm biến chạm bị nhấn, dừng lại rồi kêu bíp.

> Vùng "sát tường" của bài đo theo tâm quay của robot của bài, mũi robot đó cách trục bánh khoảng 8 cm. Tấm cản của xe lắp mô-đun cách trục bánh 15,5 cm, nên khi chạy bằng xe này vùng chấm được dời lùi 7,5 cm: vẫn là "mũi xe chạm tường".

### Dừng cách tường 20 cm

`03-cam-bien-cham-khoang-cach/02-dung-cach-tuong-20cm` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 6 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm HC-SR04 trên giá phía mũi, nhìn thẳng ra trước. Không cần công tắc chạm vì xe không được đụng tường.

```
khi bắt đầu
    đặt tốc độ 30 %
    đi tới mãi
    chờ đến khi (khoảng cách < 20,5)
    dừng lại
```

Đi chậm (30 %) để quãng trôi khi phanh ngắn, chờ khoảng cách nhỏ hơn 20,5 cm thì dừng.

### Đỗ xe giữa hai xe

`03-cam-bien-cham-khoang-cach/03-do-xe-giua-hai-xe` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi đo khe trống tới xe đỗ phía trước.

```
khi bắt đầu
    đi tới ((khoảng cách - 3) / 2) cm
```

Khe trước còn kc cm, đi một nửa khe (trừ phần hở phía sau) là xe nằm giữa hai xe.

> Robot của bài có đuôi dài (12 cm sau trục bánh), xe lắp mô-đun đuôi ngắn (4 cm) mà mũi dài. Khi chạy bằng xe này, chỗ xuất phát được dời để đuôi xe vẫn cách xe đỏ 3 cm, và vùng chấm được dời theo để "đỗ chính giữa" vẫn đúng nghĩa.

### Đi men theo tường

`03-cam-bien-cham-khoang-cach/04-men-theo-tuong` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi. Mỗi cạnh phòng, xe chạy tới khi gần tường phía trước rồi quay phải.

```
khi bắt đầu
    lặp lại 4 lần
        đi tới mãi
        chờ đến khi (khoảng cách < 20)
        dừng lại
        quay phải 90 độ
```

Lặp 4 lần: chạy, chờ khoảng cách nhỏ hơn 20 cm, dừng, quay phải 90°.

### Thoát mê cung nhỏ

`03-cam-bien-cham-khoang-cach/05-thoat-me-cung-nho` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi. Quay xe để "nhìn" sang phải, sang trái: một cảm biến dùng cho cả ba hướng.

```
khi bắt đầu
    lặp mãi
        quay phải 90 độ
        lặp đến khi (khoảng cách > 30)
            quay trái 90 độ
        đi tới 50 cm
```

Quy tắc bàn tay phải: mỗi ô, quay phải trước; còn tường trước mặt thì quay trái cho tới khi trống; đi 50 cm sang ô kế.

### Mê cung nhiều lối

`03-cam-bien-cham-khoang-cach/06-me-cung-nhieu-loi` · sân `me-cung-nhieu-loi` · code mẫu đạt **2 sao** · 7 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi. Quay xe để "nhìn" sang phải, sang trái: một cảm biến dùng cho cả ba hướng.

```
khi bắt đầu
    lặp mãi
        quay phải 90 độ
        lặp đến khi (khoảng cách > 25)
            quay trái 90 độ
        đi tới 40 cm
```

Quy tắc bàn tay phải: mỗi ô, quay phải trước; còn tường trước mặt thì quay trái cho tới khi trống; đi 40 cm sang ô kế. Tới được lối ra (2 sao) nhưng đi cả các ngõ cụt nên chưa phải đường ngắn nhất.

### Tìm hướng trống nhất

`03-cam-bien-cham-khoang-cach/07-huong-trong-nhat` · sân `phong-khoi` · code mẫu đạt **3 sao** · 17 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi, xe quay tại chỗ để nhìn bốn phía. Con quay trên nắp vừa giúp quay đúng 90°, vừa cho biết góc của phía đang nhìn.

```
khi bắt đầu
    đặt xaNhat = 0
    đặt huong = 0
    lặp lại 4 lần
        nếu (khoảng cách > xaNhat) thì
            đặt xaNhat = khoảng cách
            đặt huong = góc quay
        quay phải 90 độ
    quay phải huong độ
    đi tới (xaNhat - 10) cm
```

Mỗi phía: nếu số đo lớn hơn số lớn nhất đã nhớ thì nhớ số mới và góc của phía đó. Quay đủ 4 lần, xe về hướng cũ, quay tới góc đã nhớ rồi đi gần hết khoảng cách đã đo, chừa lại 10 cm.

### Xe bám đuôi giữ khoảng cách

`03-cam-bien-cham-khoang-cach/08-xe-bam-duoi` · sân `duong-cao-toc` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi nhìn vào đuôi xe trước. Con quay trên nắp cho biết xe đang lệch hướng bao nhiêu độ để tự chỉnh thẳng lại.

```
khi bắt đầu
    lặp mãi
        chạy bánh trái (((khoảng cách - 20) * 4) - góc quay) % bánh phải (((khoảng cách - 20) * 4) + góc quay) %
```

Mỗi vòng lặp đọc khoảng cách, lấy phần dư so với 20 cm nhân 4 làm tốc độ (%) cho cả hai bánh. Xa thì nhanh, gần thì chậm, gần quá thì số âm nên xe lùi. Phần trừ và cộng góc quay giữ xe chạy thẳng: xe lệch sang phải thì bánh trái chậm lại, bánh phải nhanh lên.

### Tìm khe đỗ đủ rộng

`03-cam-bien-cham-khoang-cach/09-khe-do-du-dai` · sân `bai-xe-doc` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe siêu âm bên hông.** siêu âm trên giá phải; con quay trên nắp.

Một siêu âm trên giá bên phải, nhìn vuông góc với đường chạy để quét dãy xe đỗ. Con quay trên nắp giữ xe chạy song song dãy xe và quay vào khe đúng 90°.

```
khi bắt đầu
    đặt khe = 0
    lặp đến khi (khe >= 25)
        đi tới 5 cm
        nếu (khoảng cách > 30) thì
            thay đổi khe thêm 5
        không thì
            đặt khe = 0
    đi lùi 4 cm
    quay phải 90 độ
    đi tới 30 cm
```

Đi từng bước 5 cm. Bên hông trống thì cộng 5 vào biến "khe", gặp xe thì đặt lại về 0. Đủ 25 cm trống liên tục là khe rộng: lùi 4 cm về giữa khe, quay phải rồi tiến vào.

### Dừng đúng giữa phòng

`03-cam-bien-cham-khoang-cach/10-dung-giua-phong` · sân `phong-trong` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi, xe quay tại chỗ để đo hai phía đối nhau. Con quay trên nắp giúp quay đúng 180° và 90°.

```
khi bắt đầu
    lặp lại 2 lần
        đặt a = khoảng cách
        quay phải 180 độ
        đi tới ((khoảng cách - a) / 2) cm
        quay phải 90 độ
```

Đo vách trước và nhớ vào biến a, quay lưng lại đo vách sau, rồi đi một nửa phần chênh lệch: số âm thì xe lùi. Quay 90° và làm lại cho chiều kia của phòng.

### Đo tốc độ xe đang chạy

`03-cam-bien-cham-khoang-cach/11-sung-ban-toc-do` · sân `tram-do-toc-do` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi nhìn vào đuôi xe đua. Con quay trên nắp giúp quay đúng 90° để đi dọc cây thước.

```
khi bắt đầu
    đặt d1 = khoảng cách
    chờ 2 giây
    đặt v = ((khoảng cách - d1) / 2)
    quay phải 90 độ
    đi tới (v * 6) cm
```

Đo hai lần cách nhau 2 giây, lấy phần tăng thêm chia 2 ra tốc độ. Trên thước mỗi cm/s dài 6 cm nên đi v × 6 cm.

### Đo chu kì con lắc

`03-cam-bien-cham-khoang-cach/12-do-chu-ki-con-lac` · sân `san-con-lac` · code mẫu đạt **3 sao** · 17 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi, nhìn thẳng vào điểm giữa của con lắc. Con quay trên nắp giúp quay đúng 90° để đi dọc cây thước.

```
khi bắt đầu
    chờ đến khi (khoảng cách < 60)
    đặt lại đồng hồ về 0
    lặp lại 2 lần
        chờ đến khi (khoảng cách > 60)
        chờ đến khi (khoảng cách < 60)
    đặt T = đồng hồ (giây)
    quay phải 90 độ
    đi tới (T * 20) cm
```

Bấm giờ khi quả nặng vừa tới trước mắt. Đợi nó đi khỏi rồi quay lại hai lần, tức là trở lại đúng chỗ và đúng chiều ban đầu. Số giây lúc đó là chu kì, nhân 20 ra số cm trên thước.

### Quãng đường phanh

`03-cam-bien-cham-khoang-cach/51-quang-duong-phanh` · sân `duong-dong-bang` · code mẫu đạt **3 sao** · 6 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi nhìn thẳng vào rào chắn. Con quay trên nắp giữ xe chạy thẳng lúc tăng tốc trên băng.

```
khi bắt đầu
    đặt tốc độ 75 %
    đi tới mãi
    chờ đến khi (khoảng cách < 38)
    dừng lại
```

Xe chạy 75 % (khoảng 43 cm/s) và ra lệnh dừng khi còn cách rào 38 cm. Xe trượt thêm khoảng 16 cm trên băng rồi đứng lại cách rào khoảng 20 cm.

### Bưng phở: dừng thật êm

`03-cam-bien-cham-khoang-cach/52-dung-em-truoc-tuong` · sân `quan-pho` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi nhìn thẳng vào quầy và đo khoảng cách liên tục. Con quay trên nắp để xem xe có lệch hướng không.

```
khi bắt đầu
    lặp đến khi (khoảng cách < 12)
        chạy bánh trái ((khoảng cách - 10) * 2,5) % bánh phải ((khoảng cách - 10) * 2,5) %
    dừng lại
```

Mỗi vòng lặp đọc khoảng cách, trừ 10 rồi nhân 2,5 làm tốc độ cho hai bánh. Ở xa, kết quả vượt 100 nên xe chạy hết tốc độ. Từ khoảng 40 cm trở vào, xe chậm dần. Còn 12 cm thì tốc độ chỉ khoảng 5 %, dừng lại rất nhẹ.

### Đi tuần quanh kho

`03-cam-bien-cham-khoang-cach/54-di-tuan-quanh-kho` · sân `kho-hang-dem` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe tuần tra có siêu âm.** siêu âm trên giá mũi; con quay trên nắp.

Siêu âm ở mũi canh phía trước. Con quay giữ đường tuần tra vuông vức qua nhiều vòng.

```
khi bắt đầu
    đặt bước = 0
    lặp đến khi (khoảng cách < 25)
        nếu (bước = 6) thì
            quay phải 90 độ
            đặt bước = 0
        đi tới 15 cm
        thay đổi bước thêm 1
```

Mỗi lần lặp đi một bước 15 cm. Đủ sáu bước là hết cạnh 90 cm thì quay phải và đếm lại. Trước mỗi bước, vòng lặp hỏi siêu âm một lần, thấy vật gần hơn 25 cm thì thoát ra và xe đứng yên.

### Vườn cây có vật cản

`03-cam-bien-cham-khoang-cach/53-vuon-cay-co-vat-can` · sân `vuon-cay-hang-xien` · code mẫu đạt **3 sao** · 24 khối

**Xe: Xe vườn cây có siêu âm.** siêu âm trên giá mũi; con quay trên nắp.

Siêu âm ở mũi nhìn dọc lối đi để thấy thùng hàng. Con quay giữ cho mỗi lần quay đúng 90°, vì đường vòng tránh có bốn lần quay.

```
khi bắt đầu
    lặp lại 2 lần
        đi dọc lối
        quay phải 90 độ
        đi tới 50 cm
        quay phải 90 độ
        đi dọc lối
        quay trái 150 độ
    định nghĩa khối đi dọc lối
        đặt bước = 0
        lặp đến khi (bước > 6)
            nếu (khoảng cách < 25) thì
                quay trái 90 độ
                đi tới 20 cm
                quay phải 90 độ
                đi tới 60 cm
                quay phải 90 độ
                đi tới 20 cm
                quay trái 90 độ
                thay đổi bước thêm 3
            không thì
                đi tới 20 cm
                thay đổi bước thêm 1
```

Khối "đi dọc lối" đi bảy bước 20 cm. Trước mỗi bước nó đo khoảng cách. Thấy thùng gần hơn 25 cm thì đi vòng ba cạnh hình chữ nhật và tính là 3 bước. Chương trình chính là đường đi quanh hai hàng cây như bài trước.

## Chặng 4 · Cảm biến màu

### Dừng ở vạch đen

`03-cam-bien-mau/01-dung-o-vach` · sân `mot-vach` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe một mắt dưới gầm.** mắt dò line dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một mắt dò line TCRT5000 dưới gầm, nằm đúng giữa hai bánh. Mắt thấy vạch là tâm xe đang ở trên vạch, nên dừng ngay là đúng chỗ (mắt dưới mũi thì xe dừng sớm 12 cm).

```
khi bắt đầu
    đi tới mãi
    chờ đến khi (độ sáng giữa < 50)
    dừng lại
```

Chạy mãi, chờ đến khi độ sáng phản xạ nhỏ hơn 50 (vạch đen), dừng.

### Đếm vạch, dừng ở vạch số 4

`03-cam-bien-mau/02-dem-vach` · sân `nhieu-vach` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe một mắt dưới gầm.** mắt dò line dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một mắt dò line dưới gầm, giữa hai bánh: đếm tới vạch 4 thì tâm xe đang trên vạch 4.

```
khi bắt đầu
    đặt số vạch = 0
    đi tới mãi
    lặp đến khi (số vạch = 4)
        chờ đến khi (độ sáng giữa > 50)
        chờ đến khi (độ sáng giữa < 50)
        thay đổi số vạch thêm 1
    dừng lại
```

Biến đếm số vạch. Mỗi vạch: chờ ra nền trắng rồi chờ gặp đen, cộng 1. Đủ 4 thì dừng.

### Qua hai ngã tư có đèn

`03-cam-bien-mau/09-den-giao-thong` · sân `pho-hai-den` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên ô đèn khi xe dừng ở giữa ô. Con quay trên nắp giúp xe đi thẳng giữa làn đường.

```
khi bắt đầu
    đi tới 40 cm
    lặp lại 2 lần
        chờ đến khi mắt giữa thấy GREEN
        đi tới 70 cm
```

Đi 40 cm tới ô đèn thứ nhất. Sau đó hai lần: chờ tới khi ô dưới xe thành màu xanh lá rồi đi 70 cm. Lần thứ nhất đưa xe qua ngã tư tới ô đèn thứ hai, lần thứ hai đưa xe tới điểm đến.

### Phân loại màu: đỏ rẽ trái, xanh rẽ phải

`03-cam-bien-mau/03-phan-loai-mau` · sân `o-mau` · code mẫu đạt **3 sao** · 16 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu TCS34725 dưới gầm, giữa hai bánh, để khi đọc biển màu thì tâm xe đang ở giữa ô. Cảm biến có đèn LED trắng chiếu xuống sân và chip đo riêng ba kênh đỏ, lục, lam qua kính lọc màu, nên nhận ra được màu thật của ô (khác mắt dò line TCRT5000 chỉ đo ánh sáng hồng ngoại hắt lại). Con quay trên nắp giúp quay đúng 90°.

```
khi bắt đầu
    lặp lại 2 lần
        đi tới mãi
        chờ đến khi (mắt giữa thấy RED hoặc mắt giữa thấy GREEN)
        đi tới 7 cm
        nếu mắt giữa thấy RED thì
            quay trái 90 độ
        không thì
            quay phải 90 độ
        đi tới 15 cm
    đi tới mãi
    chờ đến khi mắt giữa thấy YELLOW
    đi tới 7 cm
```

Lặp 2 lần: chạy tới khi cảm biến thấy màu đỏ hoặc xanh lá (gặp ô màu), đi thêm 7 cm vào giữa ô (xe còn trôi thêm vài cm sau lệnh "đi mãi"); thấy đỏ thì quay trái, không thì (ô xanh) quay phải; đi 15 cm ra khỏi ô. Sau hai biển báo: chạy tới khi thấy vàng, đi thêm 7 cm vào giữa ô vàng.

### Dò đường bằng 1 cảm biến

`03-cam-bien-mau/04-do-line-1-cam-bien` · sân `duong-cong` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe một mắt dưới mũi và con quay.** mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Một mắt dò line giữa thanh dưới mũi: mắt nằm trước trục bánh 12 cm nên xe "nhìn trước" đường và rẽ kịp. TCRT5000 không nhận ra màu xanh của ô đích, nên dùng thêm con quay: đường này chỉ có khúc cua cuối cùng làm xe quay về hướng trái (góc âm).

```
khi bắt đầu
    đặt lại góc quay
    lặp đến khi (góc quay < -80)
        nếu (độ sáng giữa < 50) thì
            chạy bánh trái 30 % bánh phải 60 %
        không thì
            chạy bánh trái 60 % bánh phải 30 %
    đi tới 30 cm
    dừng lại
```

Bám mép trái của đường: mắt thấy đen thì bánh phải nhanh hơn (lái sang trái), thấy trắng thì bánh trái nhanh hơn (lái sang phải). Lặp đến khi con quay báo xe đã quay trái quá 80° (khúc cua cuối), rồi đi thẳng 30 cm vào ô đích. Chênh lệch 30/60 % đủ để bám các khúc cua mà vẫn nhanh: lái gắt hơn (15/60) thì mắt đặt xa trục bánh văng khỏi đường.

### Dò đường cua gắt bằng 3 cảm biến

`03-cam-bien-mau/05-do-line-3-cam-bien` · sân `cua-gat` · code mẫu đạt **3 sao** · 23 khối

**Xe: Xe ba mắt dưới gầm.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh chỉ 4 cm (không đặt dưới mũi). Ở góc vuông xe phải quay tại chỗ; mắt càng xa trục bánh thì khi quay càng quét ngang nhanh, lướt qua đường rộng 2 cm mà chương trình không kịp đọc. Đặt gần trục, mắt quét chậm và bắt được đường.

```
khi bắt đầu
    lặp đến khi (độ sáng trái < 75) và (độ sáng phải < 75) và (độ sáng giữa > 30)
        nếu (độ sáng trái < 50) thì
            chạy bánh trái -15 % bánh phải 30 %
        không thì
            nếu (độ sáng phải < 50) thì
                chạy bánh trái 30 % bánh phải -15 %
            không thì
                nếu (độ sáng giữa < 50) thì
                    chạy bánh trái 30 % bánh phải 30 %
    đi tới 21 cm
    dừng lại
```

Mắt trái thấy đen thì quay trái tại chỗ, mắt phải thấy đen thì quay phải, chỉ mắt giữa thấy đen thì đi thẳng. Cả ba mắt đều thấy trắng thì giữ nguyên lệnh trước (đang quay thì quay tiếp cho tới khi bắt lại đường), nên khối "nếu" cuối không có nhánh "không thì". Ô đích xanh lá hắt hồng ngoại khoảng 57 (nền trắng 90, đường đen 11): khi hai mắt ngoài cùng dưới 75 mà mắt giữa trên 30 thì xe đã vào ô đích (ở góc vuông luôn có một mắt ngoài còn thấy trắng), đi thêm 21 cm cho tâm xe vào giữa ô.

### Ngã ba chữ T: rẽ phải

`03-cam-bien-mau/06-nga-ba-chu-t` · sân `nga-ba` · code mẫu đạt **3 sao** · 39 khối

**Xe: Xe ba mắt dưới gầm.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm (giống xe ở bài dò đường cua gắt). Ngã rẽ có thanh ngang đối xứng nên khi thanh ngang chạy qua gầm xe thì mắt trái và mắt phải cùng thấy đen: đó là dấu hiệu "đang ở ngã rẽ". Thấy dấu hiệu xong xe đi thêm 4 cm để trục bánh vào giữa ngã rẽ rồi mới quay.

```
khi bắt đầu
    lặp đến khi (độ sáng trái < 65) và (độ sáng phải < 65)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                nếu (độ sáng giữa < 65) thì
                    chạy bánh trái 20 % bánh phải 20 %
    đi tới 4 cm
    quay phải 90 độ
    lặp đến khi (độ sáng trái < 65) và (độ sáng phải < 65)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                nếu (độ sáng giữa < 65) thì
                    chạy bánh trái 20 % bánh phải 20 %
    dừng lại
```

Hai vòng lặp bám vạch giống hệt nhau, mỗi vòng dừng khi hai mắt ngoài cùng thấy đen (gặp thanh ngang). Vòng đầu dừng ở ngã ba: xe đi 4 cm cho trục bánh tới giữa ngã ba rồi quay phải 90°. Vòng sau dừng ở vạch đích. Ngưỡng 65 thay vì 50 vì mắt nằm đúng mép vạch đọc khoảng 60: ngưỡng 50 để lọt những chỗ cả ba mắt cùng thấy "trắng" dù vạch còn nằm giữa hai mắt.

### Ngã tư: đếm ngã rẽ

`03-cam-bien-mau/07-nga-tu-dem-nga-re` · sân `nga-tu` · code mẫu đạt **3 sao** · 33 khối

**Xe: Xe ba mắt dưới gầm.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm (giống xe ở bài dò đường cua gắt). Ngã rẽ có thanh ngang đối xứng nên khi thanh ngang chạy qua gầm xe thì mắt trái và mắt phải cùng thấy đen: đó là dấu hiệu "đang ở ngã rẽ". Thấy dấu hiệu xong xe đi thêm 4 cm để trục bánh vào giữa ngã rẽ rồi mới quay.

```
khi bắt đầu
    đặt đếm = 0
    lặp đến khi (đếm = 3)
        nếu (độ sáng trái < 65) và (độ sáng phải < 65) thì
            thay đổi đếm thêm 1
            nếu (đếm = 1) thì
                đi tới 6 cm
            không thì
                nếu (đếm = 2) thì
                    đi tới 4 cm
                    quay phải 90 độ
        không thì
            nếu (độ sáng trái < 65) thì
                chạy bánh trái -12 % bánh phải 25 %
            không thì
                nếu (độ sáng phải < 65) thì
                    chạy bánh trái 25 % bánh phải -12 %
                không thì
                    nếu (độ sáng giữa < 65) thì
                        chạy bánh trái 20 % bánh phải 20 %
    dừng lại
```

Biến "đếm" ghi số thanh ngang đã gặp. Mỗi lần hai mắt ngoài cùng thấy đen: tăng đếm. Ngã tư 1 (đếm = 1) thì đi thẳng 6 cm cho gầm xe qua khỏi thanh ngang, ngã tư 2 (đếm = 2) thì đi 4 cm cho trục bánh vào giữa rồi quay phải 90°, vạch đích (đếm = 3) thì vòng lặp kết thúc và xe dừng. Ngoài thanh ngang thì bám vạch như bài 6.

### Lưới phố: lộ trình 5 ngã tư

`03-cam-bien-mau/08-luoi-pho-nhieu-nga-re` · sân `luoi-pho` · code mẫu đạt **3 sao** · 47 khối

**Xe: Xe ba mắt dưới gầm.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm (giống xe ở bài dò đường cua gắt). Ngã rẽ có thanh ngang đối xứng nên khi thanh ngang chạy qua gầm xe thì mắt trái và mắt phải cùng thấy đen: đó là dấu hiệu "đang ở ngã rẽ". Thấy dấu hiệu xong xe đi thêm 4 cm để trục bánh vào giữa ngã rẽ rồi mới quay.

```
khi bắt đầu
    đặt đếm = 0
    lặp đến khi (đếm = 6)
        nếu (độ sáng trái < 65) và (độ sáng phải < 65) thì
            thay đổi đếm thêm 1
            nếu (đếm = 1) thì
                đi tới 6 cm
            không thì
                nếu (đếm = 2) thì
                    đi tới 4 cm
                    quay phải 90 độ
                không thì
                    nếu (đếm = 3) thì
                        đi tới 6 cm
                    không thì
                        nếu (đếm = 4) thì
                            đi tới 4 cm
                            quay trái 90 độ
                        không thì
                            nếu (đếm = 5) thì
                                đi tới 4 cm
                                quay phải 90 độ
        không thì
            nếu (độ sáng trái < 65) thì
                chạy bánh trái -12 % bánh phải 25 %
            không thì
                nếu (độ sáng phải < 65) thì
                    chạy bánh trái 25 % bánh phải -12 %
                không thì
                    nếu (độ sáng giữa < 65) thì
                        chạy bánh trái 20 % bánh phải 20 %
    dừng lại
```

Biến "đếm" cho biết đang ở thanh ngang thứ mấy; chuỗi "nếu đếm = …" là bảng lộ trình: 1 thẳng, 2 phải, 3 thẳng, 4 trái, 5 phải. Thanh ngang thứ 6 là vạch đích: vòng lặp kết thúc, xe dừng. Đi thẳng = đi 6 cm (qua khỏi thanh ngang), rẽ = đi 4 cm cho trục bánh vào giữa ngã tư rồi quay 90°.

### Số nhà viết bằng nhị phân

`03-cam-bien-mau/10-so-nha-nhi-phan` · sân `pho-nhi-phan` · code mẫu đạt **3 sao** · 14 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên ô mật mã khi xe dừng ở giữa ô. Con quay trên nắp giúp xe đi thẳng và quay đúng 90°.

```
khi bắt đầu
    đặt so = 0
    lặp lại 3 lần
        đi tới 25 cm
        đặt so = (so * 2)
        nếu mắt giữa thấy BLACK thì
            thay đổi so thêm 1
    đi tới 27 cm
    quay phải 90 độ
    đi tới (so * 25) cm
```

Biến "so" bắt đầu bằng 0. Mỗi ô: nhân "so" với 2, gặp ô đen thì cộng thêm 1. Đọc xong ba ô, "so" là số nhà. Các nhà cách nhau 25 cm nên đi so × 25 cm là tới.

### Đọc thẻ lệnh rồi mới đi

`03-cam-bien-mau/11-the-lenh-mau` · sân `ban-the-lenh` · code mẫu đạt **3 sao** · 15 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên thẻ khi xe dừng ở giữa thẻ. Con quay trên nắp giúp xe quay đúng góc.

```
khi bắt đầu
    đặt lenh = danh sách trống
    lặp lại 4 lần
        đi tới 18 cm
        nếu mắt giữa thấy RED thì
            thêm -90 vào cuối danh sách lenh
        không thì
            nếu mắt giữa thấy GREEN thì
                thêm 90 vào cuối danh sách lenh
            không thì
                thêm 0 vào cuối danh sách lenh
    đi tới 36 cm
    với mỗi buoc trong danh sách lenh
        quay phải buoc độ
        đi tới 30 cm
```

Giai đoạn đọc: mỗi thẻ đổi thành một góc quay (đỏ −90, xanh 90, vàng 0) và thêm vào cuối danh sách. Giai đoạn làm: lấy từng góc trong danh sách ra, quay góc đó rồi đi 30 cm.

### Đo bề rộng con sông

`03-cam-bien-mau/12-do-be-rong-con-song` · sân `bo-song` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe mắt màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu dưới gầm, đúng giữa hai bánh, nên quãng đường xe đi cũng là quãng đường mắt đi. Con quay trên nắp giúp xe đi thẳng và quay đúng 90°.

```
khi bắt đầu
    đặt d = 15
    lặp đến khi mắt giữa thấy BLACK
        đi tới 1 cm
        thay đổi d thêm 1
    đi lùi (d - 15) cm
    quay phải 90 độ
    đi tới (d * 3) cm
```

Biến d là khoảng cách từ mép nước, lúc đầu là 15. Đi từng bước 1 cm và cộng vào d cho tới khi gặp bóng cọc. Lùi về chỗ cũ, quay phải rồi đi d × 3 cm dọc cây thước, vì tam giác trên sông lớn gấp 3 lần tam giác trên bờ.

### Nhớ đường quay về

`03-cam-bien-mau/12-nho-duong-quay-ve` · sân `rung-the-mau` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên thẻ khi xe dừng ở ngã tư. Con quay trên nắp giúp xe quay đúng góc, vì cả chuyến có chín lần quay và sai số cộng dồn.

```
khi bắt đầu
    đặt duong = danh sách trống
    lặp lại 4 lần
        đi tới 40 cm
        nếu mắt giữa thấy RED thì
            đặt goc = -90
        không thì
            nếu mắt giữa thấy GREEN thì
                đặt goc = 90
            không thì
                đặt goc = 0
        chèn goc vào đầu danh sách duong
        quay phải goc độ
    đi tới 40 cm
    quay phải 180 độ
    đi tới 40 cm
    với mỗi buoc trong danh sách duong
        quay trái buoc độ
        đi tới 40 cm
```

Lúc đi: ở mỗi ngã tư, đổi màu thành góc quay, chèn góc đó vào đầu danh sách rồi mới quay. Lúc về: quay đầu, đi 40 cm về ngã tư gần nhất, rồi lấy từng góc trong danh sách ra và quay theo chiều ngược lại.

### Kiểm hàng trên băng chuyền

`03-cam-bien-mau/12-kiem-hang-bang-chuyen` · sân `xuong-kiem-hang` · code mẫu đạt **3 sao** · 14 khối

**Xe: Xe kiểm hàng có cảm biến màu nhìn xa.** cảm biến màu nhìn xa trên giá mũi; con quay trên nắp.

Cảm biến màu nhìn xa trên giá phía mũi, nhìn thẳng ra băng chuyền để đọc màu món hàng cách khoảng 10 cm. Con quay trên nắp giúp quay đúng 90° để đi dọc hàng ô số.

```
khi bắt đầu
    đặt lỗi = 0
    lặp đến khi (đồng hồ (giây) > 20)
        nếu mắt giữa thấy RED thì
            thay đổi lỗi thêm 1
            chờ đến khi không mắt giữa thấy RED
    quay phải 90 độ
    đi tới (lỗi * 22) cm
```

Trong 20 giây, robot hỏi liên tục "có thấy đỏ không". Thấy đỏ thì cộng 1 rồi chờ món đó đi khỏi mới hỏi tiếp, nên mỗi món lỗi chỉ được đếm một lần dù dài hay ngắn. Mỗi ô số cách nhau 22 cm nên đi lỗi × 22 cm.

## Chặng 7 · Dò line nâng cao

### Vạch đứt: qua các khoảng hở

`09-do-line-nang-cao/gaps1-vach-dut` · sân `gears-gaps1` · code mẫu đạt **3 sao** · 24 khối

**Xe: Xe ba mắt dưới gầm.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm (giống xe ở các bài ngã rẽ). Mắt giữa thường nằm trên vạch; mắt trái hay phải thấy đen nghĩa là vạch lệch sang bên đó. Ba mắt cùng thấy trắng là đang ở khoảng hở; hai mắt ngoài cùng thấy đen là vạch đích.

```
khi bắt đầu
    đặt trái = độ sáng trái
    đặt phải = độ sáng phải
    lặp đến khi (trái < 65) và (phải < 65)
        nếu (trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
        đặt trái = độ sáng trái
        đặt phải = độ sáng phải
    dừng lại
```

Vòng lặp bám vạch chạy cho đến khi hai mắt ngoài cùng thấy đen (vạch đích). Mắt trái thấy đen thì quay trái, mắt phải thấy đen thì quay phải, còn lại (mắt giữa trên vạch, HOẶC cả ba mắt trắng ở khoảng hở) thì đi thẳng 20 %. Nhánh "không thì" cuối cùng chính là cách xử lí mất vạch: xe giữ hướng đang đi để lướt qua khoảng hở thay vì giữ lệnh quay cũ. Hai biến "trái", "phải" giữ số đo của hai mắt ngoài: mỗi vòng chỉ đọc cảm biến một lần, vòng lặp nhanh gấp đôi nên xe ít lắc, tới khoảng hở hướng xe vẫn gần trùng hướng vạch. (Mắt giữa không cần đọc: mắt giữa đen hay trắng thì xe cũng đi thẳng.)

### Vạch đứt 2: vượt khoảng trống dài

`09-do-line-nang-cao/gaps2-vach-dut-2` · sân `gears-gaps2` · code mẫu đạt **3 sao** · 47 khối

**Xe: Xe ba mắt dưới gầm và con quay.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm như các bài dò line trước. Thêm con quay (gyro) trên nóc làm la bàn để giữ hướng khi đi qua khoảng trống không có vạch.

```
khi bắt đầu
    đặt lại góc quay
    đặt huong = 0
    đặt goc_da_re = 0
    lặp đến khi (goc_da_re = 12)
        đặt trai = độ sáng trái
        đặt phai = độ sáng phải
        đặt lech = (góc quay - huong)
        nếu (trai < 50) thì
            đi tới 4 cm
            quay trái 90 độ
            thay đổi huong thêm -90
            thay đổi goc_da_re thêm 1
        nếu (phai < 50) thì
            đi tới 4 cm
            quay phải 90 độ
            thay đổi huong thêm 90
            thay đổi goc_da_re thêm 1
        chạy bánh trái (10 - (1 * (lech + (0,2 * (phai - trai))))) % bánh phải (10 + (1 * (lech + (0,2 * (phai - trai))))) %
    đi tới 2 cm
    dừng lại
```

Biến huong là hướng chuẩn (bội của 90°). Mỗi vòng lặp đọc ba cảm biến đúng một lần vào biến: độ sáng trái, độ sáng phải và lech = góc quay − huong. Mắt bên nào dưới 50 là đang nằm trên thanh ngang của góc vuông: xe đi 4 cm, quay 90° về bên đó, đổi huong ±90° và đếm góc. Ngoài góc vuông, xe lái tỉ lệ: s = lech + 0,2 × (phai − trai), bánh trái 10 − s, bánh phải 10 + s. Phần gyro giữ đúng hướng chuẩn, phần hai mắt bên kéo xe về giữa vạch; ở khoảng trống hai mắt cùng trắng nên xe chỉ giữ hướng và đi thẳng tới mảnh sau. Rẽ đủ 12 góc thì đi thêm 2 cm vào ô đích và dừng.

### Vòng qua một khối

`09-do-line-nang-cao/mot-vat-can` · sân `mot-vat-can` · code mẫu đạt **3 sao** · 19 khối

**Xe: Xe ba mắt gầm và siêu âm.** siêu âm trên giá mũi; mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Cùng chiếc xe của bài Dò line qua vật cản 1: siêu âm trên giá trước để thấy khối, mắt dò line dưới gầm (trước trục bánh 4 cm) để tìm lại đường, con quay để quay đúng 90°.

```
khi bắt đầu
    đặt tốc độ 40 %
    đi tới mãi
    chờ đến khi (khoảng cách < 10)
    dừng lại
    quay phải 90 độ
    đi tới 25 cm
    quay trái 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đặt tốc độ 25 %
    đi tới mãi
    chờ đến khi (độ sáng giữa < 65)
    dừng lại
    đi tới 4 cm
    quay phải 90 độ
```

Xe chạy tới khi siêu âm đo dưới 10 cm thì dừng, vòng theo ba cạnh hình chữ nhật (ra 25 cm, dọc 50 cm, rồi quay vào). Cạnh cuối không đo bằng cm mà chạy chậm tới khi mắt giữa thấy đen. Đi thêm 4 cm cho trục bánh nằm trên đường rồi mới quay phải 90°.

### Dò line qua vật cản 1

`09-do-line-nang-cao/obstacles1-vong-qua-vat-can` · sân `gears-obstacles1` · code mẫu đạt **3 sao** · 40 khối

**Xe: Xe ba mắt gầm và siêu âm.** siêu âm trên giá mũi; mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm (cách nhau 3 cm, trước trục bánh 4 cm) để bám đường, cộng một cảm biến siêu âm gắn trên giá phía trước để thấy vật cản. Con quay giúp các lần quay 90° khi vòng qua vật cản được chính xác.

```
khi bắt đầu
    lặp đến khi (độ sáng trái < 65) và (độ sáng phải < 65)
        nếu (khoảng cách < 8) thì
            dừng lại
            chờ 0,3 giây
            đặt tốc độ 50 %
            quay phải 90 độ
            đi tới 30 cm
            quay trái 90 độ
            đi tới 53 cm
            quay trái 90 độ
            đặt tốc độ 30 %
            đi tới mãi
            chờ đến khi (độ sáng giữa < 65)
            đi tới 4 cm
            chạy bánh trái 20 % bánh phải -20 %
            chờ đến khi (độ sáng giữa < 65)
        không thì
            nếu (độ sáng trái < 65) thì
                chạy bánh trái -15 % bánh phải 22 %
            không thì
                nếu (độ sáng phải < 65) thì
                    chạy bánh trái 22 % bánh phải -15 %
                không thì
                    nếu (độ sáng giữa < 65) thì
                        chạy bánh trái 16 % bánh phải 16 %
    dừng lại
```

Một vòng lặp chạy tới vạch đích (hai mắt ngoài cùng thấy đen). Mỗi lượt lặp hỏi siêu âm trước: vật cản gần hơn 8 cm thì xe vòng qua theo 3 cạnh hình chữ nhật (phải 90°, đi 30 cm, trái 90°, đi 53 cm, trái 90°), chạy chậm sang ngang tới khi mắt giữa thấy đen, đi 4 cm cho trục bánh lên đường rồi xoay phải tới khi mắt giữa thấy đen lần nữa (không quay đúng 90° vì xe có thể dừng lệch đường 1–2 cm, khi đó cả ba mắt đều nằm ngoài vạch và xe đứng yên). Không có vật cản thì bám vạch bằng ba mắt như bài Ngã ba chữ T. Vật cản thứ hai dùng lại đúng đoạn lệnh đó.

### Vật cản và lối bị chặn

`09-do-line-nang-cao/obstacles2-vat-can-loi-bi-chan` · sân `gears-obstacles2` · code mẫu đạt **3 sao** · 152 khối

**Xe: Xe ba mắt dò line và siêu âm.** siêu âm trên giá mũi; mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm, cách nhau 3 cm, trước trục bánh 4 cm (như xe ở bài ngã rẽ) để bám vạch. Cảm biến siêu âm gắn ở giá mũi, nhìn thẳng phía trước để phát hiện vật cản và khối chặn. Con quay giúp các lệnh quay 90° chính xác.

```
khi bắt đầu
    đặt lại góc quay
    chờ 0,5 giây
    lặp đến khi (khoảng cách < 12)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    dừng lại
    đặt tốc độ 15 %
    nếu (góc quay > 1) thì
        quay trái mãi
        chờ đến khi (góc quay < 1)
        dừng lại
    nếu (góc quay < -1) thì
        quay phải mãi
        chờ đến khi (góc quay > -1)
        dừng lại
    đặt lại góc quay
    đặt tốc độ 50 %
    quay phải 90 độ
    nếu (khoảng cách > 24) thì
        đi tới 25 cm
        quay trái 90 độ
        đi tới 60 cm
        quay trái 90 độ
        đặt tốc độ 20 %
        đi tới mãi
        chờ đến khi (độ sáng giữa < 65)
        dừng lại
        quay phải 90 độ
        đặt tốc độ 50 %
    không thì
        quay trái 180 độ
        đi tới 25 cm
        quay phải 90 độ
        đi tới 60 cm
        quay phải 90 độ
        đặt tốc độ 20 %
        đi tới mãi
        chờ đến khi (độ sáng giữa < 65)
        dừng lại
        quay trái 90 độ
        đặt tốc độ 50 %
    lặp lại 2 lần
        lặp đến khi (khoảng cách < 12)
            nếu (độ sáng trái < 65) thì
                chạy bánh trái -12 % bánh phải 25 %
            không thì
                nếu (độ sáng phải < 65) thì
                    chạy bánh trái 25 % bánh phải -12 %
                không thì
                    chạy bánh trái 20 % bánh phải 20 %
        dừng lại
        đặt tốc độ 15 %
        nếu (góc quay > 1) thì
            quay trái mãi
            chờ đến khi (góc quay < 1)
            dừng lại
        nếu (góc quay < -1) thì
            quay phải mãi
            chờ đến khi (góc quay > -1)
            dừng lại
        đặt lại góc quay
        đặt tốc độ 50 %
        đi lùi mãi
        chờ đến khi (khoảng cách > 16)
        dừng lại
        quay phải 90 độ
        đi tới 25 cm
        quay trái 90 độ
        nếu (khoảng cách > 50) thì
            đi tới 60 cm
            quay trái 90 độ
            đặt tốc độ 20 %
            đi tới mãi
            chờ đến khi (độ sáng giữa < 65)
            dừng lại
            quay phải 90 độ
            đặt tốc độ 50 %
        không thì
            quay trái 90 độ
            đặt tốc độ 20 %
            đi tới mãi
            chờ đến khi (độ sáng giữa < 65)
            đặt tốc độ 50 %
            đi tới 25 cm
            quay phải 90 độ
            đi tới 60 cm
            quay phải 90 độ
            đặt tốc độ 20 %
            đi tới mãi
            chờ đến khi (độ sáng giữa < 65)
            dừng lại
            quay trái 90 độ
            đặt tốc độ 50 %
    lặp đến khi (độ sáng trái < 65) và (độ sáng phải < 65)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    dừng lại
```

Mỗi vật cản: bám vạch tới khi siêu âm đo dưới 12 cm thì dừng, xoay chậm tới khi con quay chỉ về 0 rồi đặt lại góc quay về 0 (vật cản 2 nằm ngay sau khúc lượn nên lúc dừng mũi xe có thể lệch 10–20°; thẳng lại thì các lần quay 90° sau mới đúng hướng). Vật cản 1: quay phải đo, dưới 24 cm là khối chặn ở ngay cạnh nên quay sang trái; trống thì đi ngang 25 cm sang phải. Vật cản 2, 3 (vòng lặp 2 lần): lùi tới khi cách vật cản hơn 16 cm (đứng xa ra để lúc quay mặt lên bên cạnh không quệt khối chặn), đi ngang 25 cm sang phải, quay mặt lên đo: dưới 50 cm là khối chặn nằm ngang hoặc sau vật cản, nên quay trái chạy sang bên kia, lấy vạch làm mốc: băng qua vạch thì đi thêm 25 cm (chỗ xe dừng trước vật cản 2 lệch theo khúc lượn, đi đúng 50 cm thì có khi sát tường). Đứng đúng phía rồi, xe đi dọc 60 cm qua hẳn vật cản, quay về phía đường, chạy chậm (20 %) tới khi mắt giữa thấy vạch thì dừng rồi quay lên; không đi thêm vì ở vật cản 3 khối chặn bên kia vạch chỉ cách vạch 19 cm mà mũi xe dài 13,6 cm. Khối "đợi đến khi" đọc cảm biến liên tục; nếu đặt "đi tới mãi" trong vòng lặp thì mỗi lần lặp khối này tốn 0,3 giây tăng tốc nên có thể lướt qua vạch. Sau 3 vật cản, bám vạch tới khi hai mắt ngoài cùng thấy đen (vạch đích) thì dừng.

### Vật cản và mép sàn

`09-do-line-nang-cao/obstacles3-vat-can-va-mep-san` · sân `gears-obstacles3` · code mẫu đạt **3 sao** · 122 khối

**Xe: Xe ba mắt dưới mũi và siêu âm.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = -2 cm); mắt dò line dưới mũi (x = 0 cm); mắt dò line dưới mũi (x = 2 cm); con quay trên nắp.

Ba mắt dò line trên thanh dưới mũi, cách nhau 2 cm (vạch rộng 2 cm luôn nằm dưới ít nhất một mắt), trước trục bánh 12 cm. Mắt dưới mũi đi trước bi tự do (bi ở trước trục 10,5 cm): xe thấy mép sàn trước khi bi rơi ra ngoài. Mắt dưới gầm nằm sau bi nên khi nó thấy mép sàn thì bi đã hẫng, xe chúi mũi xuống. Siêu âm trên giá phía mũi, nhìn thẳng trước, thấy hộp chắn đường từ xa. Con quay giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc khi vòng qua hộp.

```
khi bắt đầu
    đặt bên = 1
    đặt hết đường = 0
    lặp đến khi (hết đường = 1)
        nếu (khoảng cách < 15) thì
            dừng lại
            đi lùi 10 cm
            đặt xong = 0
            lặp đến khi (xong = 1)
                nếu (bên = 1) thì
                    quay phải 90 độ
                không thì
                    quay trái 90 độ
                đi tới 25 cm
                nếu (bên = 1) thì
                    quay trái 90 độ
                không thì
                    quay phải 90 độ
                đặt d = 0
                lặp đến khi ((d > 69) hoặc ((độ sáng trái < 65) hoặc ((độ sáng giữa < 65) hoặc (độ sáng phải < 65))))
                    đi tới 2 cm
                    thay đổi d thêm 2
                nếu (d > 69) thì
                    đặt xong = 1
                không thì
                    đi lùi d cm
                    nếu (bên = 1) thì
                        quay trái 90 độ
                    không thì
                        quay phải 90 độ
                    đi tới 25 cm
                    nếu (bên = 1) thì
                        quay phải 90 độ
                    không thì
                        quay trái 90 độ
                    đặt bên = (bên * -1)
            nếu (bên = 1) thì
                quay trái 90 độ
            không thì
                quay phải 90 độ
            lặp đến khi (độ sáng giữa < 65)
                chạy bánh trái 20 % bánh phải 20 %
            đi tới 12 cm
            nếu (bên = 1) thì
                quay phải 90 độ
            không thì
                quay trái 90 độ
            dừng lại
            chờ 0,3 giây
        không thì
            nếu (độ sáng trái > 65) và (độ sáng giữa > 65) và (độ sáng phải > 65) thì
                dừng lại
                quay phải 15 độ
                chờ 0,2 giây
                nếu (độ sáng trái > 65) và (độ sáng giữa > 65) và (độ sáng phải > 65) thì
                    quay trái 30 độ
                    chờ 0,2 giây
                    nếu (độ sáng trái > 65) và (độ sáng giữa > 65) và (độ sáng phải > 65) thì
                        quay phải 15 độ
                        đặt hết đường = 1
            không thì
                nếu (độ sáng trái < 65) thì
                    chạy bánh trái -12 % bánh phải 25 %
                không thì
                    nếu (độ sáng phải < 65) thì
                        chạy bánh trái 25 % bánh phải -12 %
                    không thì
                        chạy bánh trái 20 % bánh phải 20 %
    đi tới 6 cm
    dừng lại
```

Vòng lặp chính bám vạch bằng ba mắt cho tới khi cả ba mắt cùng thấy sáng (hết đường). Siêu âm đo dưới 15 cm thì vòng qua hộp hình chữ U, thử bên phải trước: đi ngang 25 cm, rồi đi thẳng từng đoạn 2 cm tới 60 cm. Đang đi mà có mắt thấy tối thì đó là mép sàn (chỗ này không có vạch): lùi về, sang bên kia (biến **bên** đổi dấu) rồi thử lại. Qua hộp rồi thì quay về phía đường, chạy tới khi mắt giữa thấy vạch, đi thêm 12 cm cho trục bánh nằm trên vạch và quay lại hướng cũ. Cả ba mắt cùng sáng thì xe ngoái phải 15°, trái 30° tìm vạch; không thấy mới là hết đường, đi thêm 6 cm vào sâu trong ô vàng rồi dừng.

### Obstacles 4: dò line vượt vật cản

`09-do-line-nang-cao/obstacles4-vuot-vat-can` · sân `gears-obstacles4` · code mẫu đạt **3 sao** · 136 khối

**Xe: Xe ba mắt dò line và siêu âm mũi.** siêu âm trên giá mũi; mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm (cách nhau 3 cm, trước trục bánh 4 cm) để bám vạch và nhận ra lúc cắt ngang đường đen; một siêu âm trên giá mũi để thấy vật cản phía trước và đo khoảng cách tới tường; con quay để các lệnh quay 90° chính xác.

```
khi bắt đầu
    lặp đến khi (khoảng cách < 8)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    quay trái 90 độ
    đi tới 32 cm
    quay phải 90 độ
    chạy bánh trái 20 % bánh phải 20 %
    chờ đến khi ((độ sáng trái < 65) hoặc ((độ sáng giữa < 65) hoặc (độ sáng phải < 65)))
    đi tới 4 cm
    quay trái 90 độ
    lặp đến khi (khoảng cách < 8)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    quay phải 90 độ
    đi tới 32 cm
    quay trái 90 độ
    chạy bánh trái 20 % bánh phải 20 %
    chờ đến khi ((độ sáng trái < 65) hoặc ((độ sáng giữa < 65) hoặc (độ sáng phải < 65)))
    đi tới 4 cm
    quay phải 90 độ
    lặp đến khi (khoảng cách < 8)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    quay trái 90 độ
    chạy bánh trái -20 % bánh phải -20 %
    chờ đến khi (khoảng cách > 79)
    quay phải 90 độ
    chạy bánh trái 20 % bánh phải 20 %
    chờ đến khi (khoảng cách < 34)
    quay phải 180 độ
    chạy bánh trái 20 % bánh phải 20 %
    chờ đến khi (khoảng cách < 8)
    quay trái 90 độ
    đi tới 32 cm
    quay phải 90 độ
    chạy bánh trái 20 % bánh phải 20 %
    chờ đến khi ((độ sáng trái < 65) hoặc ((độ sáng giữa < 65) hoặc (độ sáng phải < 65)))
    đi tới 4 cm
    quay trái 90 độ
    lặp đến khi (khoảng cách < 8)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    quay trái 90 độ
    đi tới 32 cm
    quay phải 90 độ
    chạy bánh trái 20 % bánh phải 20 %
    chờ đến khi ((độ sáng trái < 65) hoặc ((độ sáng giữa < 65) hoặc (độ sáng phải < 65)))
    đi tới 4 cm
    quay trái 90 độ
    lặp đến khi (khoảng cách < 12)
        nếu (độ sáng trái < 65) thì
            chạy bánh trái -12 % bánh phải 25 %
        không thì
            nếu (độ sáng phải < 65) thì
                chạy bánh trái 25 % bánh phải -12 %
            không thì
                chạy bánh trái 20 % bánh phải 20 %
    dừng lại
```

Chương trình đi qua 5 góc theo thứ tự. Ở mỗi góc: bám vạch cho đến khi siêu âm đọc dưới 8 cm (khối ở ngay trước mũi), rồi vòng qua khối về phía đường đi tiếp: quay 90°, đi 32 cm, quay ngược 90°, chạy tới khi một mắt thấy đen, đi 4 cm, quay 90° để nằm lại dọc đường. Góc C khác các góc còn lại: đoạn chéo sau C dẫn thẳng vào góc khối D, mà siêu âm không nghe được tiếng vọng từ mặt nghiêng 45°. Vì vậy xe không bám đoạn chéo: tới khối C, xe quay mặt về tường trái và chạy lùi tới khi siêu âm đọc trên 79 cm (xe đứng ngay trên khối D), quay mặt lên chạy tới khi cách tường trên 34 cm (chỗ đủ rộng để quay đầu mà mũi xe không quét vào khối D), quay 180° rồi chạy tới khối D: lúc này mặt trên của khối vuông góc với tia đo. Sau góc E, xe bám vạch đi lên tới khi cách tường trên 12 cm thì dừng trong ô đích.

### Chở thùng theo vạch

`09-do-line-nang-cao/cho-thung-theo-vach` · sân `xuong-cho-thung` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe chở thùng: lồng trên cánh tay, hai mắt dò line.** mắt dò line dưới gầm (x = -3, z = 7 cm); mắt dò line dưới gầm (x = 3, z = 7 cm); con quay trên nắp.

Cánh tay ở mũi mang lồng, động cơ cổng C nâng hạ. Hai mắt dò line dưới gầm nằm hai bên vạch, cách nhau 6 cm, nên vạch 3 cm lọt giữa hai mắt khi xe đi đúng.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi tới 40 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    lặp đến khi (độ sáng trái < 50) và (độ sáng phải < 50)
        nếu (độ sáng trái < 50) thì
            chạy bánh trái -10 % bánh phải 45 %
        không thì
            nếu (độ sáng phải < 50) thì
                chạy bánh trái 45 % bánh phải -10 %
            không thì
                chạy bánh trái 40 % bánh phải 40 %
    dừng lại
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 25 cm
```

Ba phần nối nhau. Lấy hàng: giơ lồng, đi 40 cm, hạ lồng trùm thùng. Chở: mắt nào thấy đen thì lái về phía đó, tới khi cả hai mắt cùng thấy đen (vạch ngang). Thả: dừng, giơ lồng, lùi 25 cm.

### Dò line đúng bốn vòng bánh

`09-do-line-nang-cao/do-line-bon-vong-banh` · sân `duong-chay-tron` · code mẫu đạt **3 sao** · 15 khối

**Xe: Xe dò line hai mắt.** mắt dò line dưới gầm (x = -3, z = 7 cm); mắt dò line dưới gầm (x = 3, z = 7 cm); con quay trên nắp.

Hai mắt dò line dưới gầm nằm hai bên vạch, cách nhau 6 cm, nên vạch 3 cm lọt giữa hai mắt khi xe đi đúng. Bộ đếm vòng có sẵn trong động cơ.

```
khi bắt đầu
    lặp đến khi ((số vòng bánh trái đã lăn + số vòng bánh phải đã lăn) > 8)
        nếu (độ sáng trái < 50) thì
            chạy bánh trái 0 % bánh phải 35 %
        không thì
            nếu (độ sáng phải < 50) thì
                chạy bánh trái 35 % bánh phải 0 %
            không thì
                chạy bánh trái 30 % bánh phải 30 %
    dừng lại
```

Mắt nào thấy đen thì lái về phía đó. Vòng lặp dừng khi tổng số vòng của hai bánh vượt 8, tức là trung bình mỗi bánh 4 vòng, bằng 80 cm của điểm giữa xe.

## Chặng 5 · Con quay (gyro)

### Quay đúng 90° trên sân băng

`06-gyro/01-quay-90-do-tren-san-bang` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    đặt lại góc quay
    đặt tốc độ 40 %
    quay phải mãi
    chờ đến khi (góc quay > 45)
    đặt tốc độ 10 %
    quay phải mãi
    chờ đến khi (góc quay > 87)
    dừng lại
```

Đặt góc về 0, quay nhanh tới 45°, rồi quay chậm tới 87° và dừng: quay chậm thì quán tính nhỏ, xe dừng gần đúng 90° trên sân trơn.

### Giữ hướng khi bị đẩy lệch

`06-gyro/02-giu-huong-khi-bi-day` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe siêu âm mũi và con quay.** siêu âm trên giá mũi; con quay trên nắp.

Con quay để biết xe bị đẩy lệch bao nhiêu, siêu âm phía mũi để dừng trước tường đích.

```
khi bắt đầu
    đặt lại góc quay
    lặp đến khi (khoảng cách < 20)
        chạy bánh trái (40 - (2 * góc quay)) % bánh phải (40 + (2 * góc quay)) %
    dừng lại
```

Lái tỉ lệ: lặp đến khi tường còn dưới 20 cm, mỗi vòng cho bánh trái chạy 40 − 2 × góc %, bánh phải 40 + 2 × góc %. Xe lệch phải (góc dương) thì bánh phải nhanh hơn, xe lái về trái; lệch càng nhiều lái càng mạnh, về đúng hướng thì hai bánh bằng nhau.

### Tìm cây cầu bị giấu hướng

`06-gyro/03-tim-cau-huong-ngau-nhien` · sân `gears-gyro-random` · code mẫu đạt **3 sao** · 17 khối

**Xe: Xe siêu âm mũi và con quay.** siêu âm trên giá mũi; con quay trên nắp.

Siêu âm trên giá phía mũi quét tìm tường, con quay trên nắp đo góc lúc bắt đầu thấy và lúc hết thấy tường.

```
khi bắt đầu
    đặt tốc độ 15 %
    quay phải mãi
    chờ đến khi (khoảng cách < 150)
    đặt a = góc quay
    chờ đến khi (khoảng cách > 150)
    dừng lại
    quay trái ((góc quay - a) / 2) độ
    đi tới 90 cm
```

Xe quay chậm sang phải, ghi góc a khi vừa thấy tường và dừng khi vừa hết thấy. Quay ngược lại nửa góc quét thì mũi xe chỉ đúng tâm tường, rồi xe đi 90 cm trên cầu.

### Tia sáng gặp gương

`06-gyro/03-tia-sang-gap-guong` · sân `ban-quang-hoc` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe mắt màu dưới mũi.** mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Một cảm biến màu dưới mũi xe quét thành vòng cung khi xe quay tại chỗ, nên bắt gặp tia đỏ. Con quay trên nắp đo góc đã quay.

```
khi bắt đầu
    đặt tốc độ 15 %
    quay phải mãi
    chờ đến khi mắt giữa thấy RED
    dừng lại
    đặt tốc độ 50 %
    quay trái (góc quay * 2) độ
    đi tới 100 cm
```

Quay phải thật chậm từ pháp tuyến tới tia đỏ: góc đã quay là góc tới i. Quay trái 2 × i, nghĩa là về pháp tuyến rồi thêm đúng một góc i nữa sang phía bên kia, rồi đi 100 cm.

### Đo góc của ngã rẽ lạ

`06-gyro/03-do-goc-nga-re-la` · sân `nga-re-la` · code mẫu đạt **3 sao** · 24 khối

**Xe: Xe một mắt dưới mũi và con quay.** mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Mắt dò line dưới mũi nằm trước tâm quay 12 cm, nên khi xe quay tại chỗ, mắt quét một cung tròn và cắt qua vạch đen. Con quay trên nắp cho biết lúc đó xe đã quay bao nhiêu độ.

```
khi bắt đầu
    đặt lại góc quay
    đi tới 40 cm
    đặt tốc độ 8 %
    quay phải mãi
    chờ đến khi (độ sáng giữa < 50)
    đặt a = góc quay
    chờ đến khi (độ sáng giữa > 50)
    đặt b = góc quay
    dừng lại
    quay trái góc quay độ
    đi tới 55 cm
    quay phải ((a + b) / 2) độ
    đi tới 70 cm
```

Xe quay chậm và ghi hai góc: a lúc mắt vừa chạm vạch đen, b lúc mắt vừa rời vạch. Trung bình cộng của a và b là góc của chính giữa vạch. Xe quay trái đúng bằng góc quay hiện tại để nhìn lại dọc đường vàng, đi tới ngã rẽ thứ hai rồi quay góc vừa đo.

### Đi hết một vòng đa giác

`06-gyro/04-tong-goc-ngoai-da-giac` · sân `vong-da-giac` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe một mắt dưới gầm và con quay.** mắt dò line dưới gầm (x = 0, z = 5 cm); con quay trên nắp.

Một mắt dò line dưới gầm, trước trục bánh 5 cm, để bám mép vạch. Mắt gần trục bánh thì xe bẻ góc sát đỉnh hơn mắt ở mũi. Con quay trên nắp để cộng dồn góc đã quay.

```
khi bắt đầu
    đặt lại góc quay
    lặp đến khi (góc quay > 350)
        nếu (độ sáng giữa < 50) thì
            chạy bánh trái 10 % bánh phải 35 %
        không thì
            chạy bánh trái 35 % bánh phải 0 %
    dừng lại
```

Xe bám mép trái của vạch: thấy đen thì lái trái, thấy trắng thì lái phải. Ở đỉnh, mắt ra khỏi vạch nên xe quay phải tới khi gặp cạnh kế tiếp. Vòng lặp dừng khi con quay báo thân xe đã quay hơn 350°, tức là đã qua đủ các đỉnh, dù hình có mấy cạnh.

## Chặng 6 · Thử thách cơ bản

### Tiến vào ô xanh

`08-thu-thach-co-ban/basic-1-tien-vao-o-xanh` · sân `gears-basic-1` · code mẫu đạt **3 sao** · 1 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" dùng con quay để tự sửa hướng, nên xe đi thẳng vào giữa ô.

```
khi bắt đầu
    đi tới 25 cm
```

Robot đứng giữa một ô, ô xanh là ô ngay phía trước, cách 25 cm: một khối "đi tới 25 cm".

### Dừng chân ở bốn ô

`08-thu-thach-co-ban/sleep-1-dung-chan-bon-o` · sân `gears-sleep-1` · code mẫu đạt **3 sao** · 9 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    đi tới 25 cm
    chờ 1 giây
    đi tới 25 cm
    chờ 1 giây
    quay phải 90 độ
    đi tới 25 cm
    chờ 1 giây
    đi tới 25 cm
    chờ 1 giây
```

Mỗi lần tới một ô thì đợi 1 giây cho robot đứng yên trong ô rồi mới đi tiếp. Tới ô 2 thì quay phải 90 độ để đi sang ô 3 và ô 4.

### Mê cung 1: ghé hai ô xanh

`08-thu-thach-co-ban/maze-1-ghe-hai-o-xanh` · sân `gears-maze-1` · code mẫu đạt **3 sao** · 8 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    quay phải 90 độ
    đi tới 50 cm
    chờ 1 giây
    quay trái 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 50 cm
    chờ 1 giây
```

Rẽ phải sang ô B1 và nghỉ 1 giây, rồi đi vòng lên ô B2 và rẽ trái vào ô A2 để tránh bức tường, nghỉ thêm 1 giây.

### Mê cung ngẫu nhiên

`08-thu-thach-co-ban/maze-perfect-me-cung-ngau-nhien` · sân `gears-maze-perfect` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi. Quay xe để "nhìn" sang phải, sang trái: một cảm biến dùng cho cả ba hướng. Con quay trên nắp giữ cho mỗi lần quay đúng 90°.

```
khi bắt đầu
    lặp mãi
        quay phải 90 độ
        lặp đến khi (khoảng cách > 25)
            quay trái 90 độ
        đi tới 40 cm
```

Quy tắc bàn tay phải: ở mỗi ô quay phải trước; còn tường trước mặt thì quay trái cho tới khi trống; rồi đi 40 cm sang ô kế. Cùng một chương trình ra được cả 100 mê cung.

### Mê cung có vòng kín

`08-thu-thach-co-ban/maze-imperfect-me-cung-vong-kin` · sân `gears-maze-imperfect` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi, quay xe để nhìn từng hướng. Con quay trên nắp giữ cho mỗi lần quay đúng 90°, nên biến đếm góc khớp với hướng thật của xe.

```
khi bắt đầu
    đặt t = 0
    lặp mãi
        nếu (t != 0) thì
            quay phải 90 độ
            thay đổi t thêm 90
        lặp đến khi (khoảng cách > 25)
            quay trái 90 độ
            thay đổi t thêm -90
        đi tới 40 cm
```

Biến t nhớ tổng góc đã quay. Khi t bằng 0 xe cứ đi thẳng theo hướng ban đầu. Khi t khác 0 xe men theo tường bên phải. Nhờ rời tường đúng lúc t về 0, xe không bị kẹt trong vòng kín.

### Hầm ngục đầu tiên

`08-thu-thach-co-ban/dungeon-0-ham-nguc-dau-tien` · sân `gears-dungeon-0` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng giữa tấm đá và quay đúng góc vuông.

```
khi bắt đầu
    đi tới 50 cm
    quay trái 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 25 cm
```

Lên 2 tấm (50 cm), quay trái, sang trái 2 tấm (50 cm), quay trái, xuống 1 tấm (25 cm) là tới cửa ra. Robot quay tại tâm tấm đá nên không bị hụt chân.

### Hầm ngục: cầu đá bậc thang

`08-thu-thach-co-ban/dungeon-1-cau-da-bac-thang` · sân `gears-dungeon-1` · code mẫu đạt **3 sao** · 6 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc, không trượt khỏi cầu.

```
khi bắt đầu
    quay phải 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 50 cm
    quay phải 90 độ
    đi tới 50 cm
```

Quay phải để nhìn dọc cầu, đi 2 phiến (50 cm); quay trái để nhìn lên, đi 2 phiến; quay phải lần nữa, đi 2 phiến tới phiến đá xanh. 6 khối, mỗi khối là một bước.

### Hầm ngục: tránh ô nứt

`08-thu-thach-co-ban/dungeon-2-o-nut-bi-sap` · sân `gears-dungeon-2` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    quay phải 90 độ
    đi tới 25 cm
    quay phải 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 50 cm
    quay phải 90 độ
    đi tới 50 cm
```

Xe đi 25 cm sang phải rồi rẽ xuống đường vòng, qua ba cạnh dài 50 cm bao quanh ô nứt, trở lại hành lang ở phía bên kia và đi 50 cm tới ô xanh.

### Lách qua quái vật tuần tra

`08-thu-thach-co-ban/dungeon-3-quai-vat-tuan-tra` · sân `gears-dungeon-3` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi nhìn thẳng ra trước. Từ ô xuất phát, nó thấy quái vật khi quái vật đứng giữa đường. Con quay trên nắp giúp xe đi thẳng.

```
khi bắt đầu
    chờ đến khi (khoảng cách < 40)
    chờ đến khi (khoảng cách > 40)
    đi tới 100 cm
```

Chờ tới khi thấy quái vật chắn trước mặt, rồi chờ tới khi nó vừa đi khỏi. Lúc đó đường còn trống khoảng 5 giây, đủ để đi hết 100 cm.

### Hầm ngục: ô vàng mở cổng

`08-thu-thach-co-ban/dungeon-4-o-vang-mo-cong` · sân `gears-dungeon-4` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    quay phải 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 50 cm
    quay phải 90 độ
    đi tới 50 cm
    đi lùi 125 cm
```

Ba lần quay và đi 50 cm đưa xe tới ô vàng, cổng mở. Từ đó xe đi lùi 125 cm dọc hành lang, qua chỗ cổng, tới ô xanh mà không cần quay đầu.

### Hầm ngục ba cạm bẫy

`08-thu-thach-co-ban/dungeon-5-ba-cam-bay` · sân `gears-dungeon-5` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Siêu âm trên giá phía mũi nhìn dọc hành lang để biết quái vật có đang chắn không. Con quay trên nắp giúp xe đi thẳng và quay đúng 90° trên đường hẹp.

```
khi bắt đầu
    đi tới 25 cm
    quay phải 90 độ
    đi tới 75 cm
    quay trái 90 độ
    đi tới 25 cm
    quay phải 90 độ
    đi tới 25 cm
    đi lùi 50 cm
    quay trái 90 độ
    đi tới 25 cm
    quay trái 90 độ
    chờ đến khi (khoảng cách < 25)
    chờ đến khi (khoảng cách > 25)
    đi tới 75 cm
```

Bảy khối đầu đưa xe vòng qua ô nứt tới ô vàng, cổng mở. Xe lùi 50 cm qua cổng, rẽ lên hành lang trên. Ở đó xe chờ quái vật lao xuống rồi chờ nó vừa đi khỏi, sau đó chạy thẳng 75 cm tới ô xanh.

### Lối đi lơ lửng hình chữ C

`08-thu-thach-co-ban/loops-0b-re-trai-ba-lan` · sân `gears-loops-0b` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.

```
khi bắt đầu
    lặp lại 3 lần
        quay trái 90 độ
        đi tới 50 cm
```

Vòng lặp 3 lần, mỗi lần quay trái 90° rồi đi 50 cm: robot đi vòng chữ C qua sang trái, xuống dưới, sang phải và dừng ở ô đích. 3 khối thay cho 6 khối.

### Leo bậc thang

`08-thu-thach-co-ban/loops-1-leo-bac-thang` · sân `gears-loops-1` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho xe nhẹ.

```
khi bắt đầu
    lặp lại 3 lần
        quay trái 90 độ
        đi tới 25 cm
        quay phải 90 độ
        đi tới 25 cm
```

Một bậc = quay trái 90°, đi 25 cm, quay phải 90°, đi 25 cm; sau mỗi bậc xe lại nhìn lên trên nên lặp 3 lần là lên đủ 3 bậc. Tổng 5 khối.

### Vòng qua ba góc

`08-thu-thach-co-ban/loops-2b-vong-ba-goc` · sân `gears-loops-2b` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới 25 cm
        quay phải 90 độ
        đi tới 25 cm
```

Mỗi góc là đi 25 cm, quay phải 90°, đi 25 cm. Có ba góc giống nhau nên lặp 3 lần. Hai lần đi 25 cm liền nhau của hai vòng lặp ghép thành đoạn 50 cm.

### Nhặt ba đồng xu

`08-thu-thach-co-ban/loops-5-nhat-ba-dong-xu` · sân `gears-loops-5` · code mẫu đạt **3 sao** · 3 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 4 lần
        đi tới 50 cm
        quay phải 90 độ
```

Mỗi cạnh là đi 50 cm rồi quay phải 90°. Lặp 4 lần thì xe đi hết vòng vuông, qua cả ba đồng xu và về đúng ô xuất phát, đúng hướng ban đầu.

### Sáu đồng xu trên hình số 8

`08-thu-thach-co-ban/loops-5b-hinh-so-8` · sân `gears-loops-5b` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 2 lần
        lặp lại 4 lần
            đi tới 50 cm
            quay phải 90 độ
        quay phải 180 độ
```

Vòng lặp trong đi hết một hình vuông. Vòng lặp ngoài làm việc đó hai lần, giữa hai lần quay 180° để hình vuông thứ hai nằm ở phía đối diện.

### Leo bậc thang rồi đi một vòng

`08-thu-thach-co-ban/loops-6-bac-thang-va-vong-vuong` · sân `gears-loops-6` · code mẫu đạt **3 sao** · 9 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới 25 cm
        quay phải 90 độ
        đi tới 25 cm
        quay trái 90 độ
    đi tới 25 cm
    lặp lại 4 lần
        đi tới 50 cm
        quay phải 90 độ
```

Vòng lặp đầu leo ba bậc thang. Xe đi thêm 25 cm tới góc của vòng vuông, rồi vòng lặp thứ hai đi hết bốn cạnh 50 cm và trở về đúng ô lam.

### Hai khung vuông khác cỡ

`08-thu-thach-co-ban/loops-7-hai-khung-vuong` · sân `gears-loops-7` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới 100 cm
        quay trái 90 độ
    quay phải 90 độ
    lặp lại 3 lần
        đi tới 50 cm
        quay phải 90 độ
```

Vòng lặp đầu đi ba cạnh 100 cm và rẽ trái. Lần rẽ cuối bị thừa nên có một khối quay phải bù lại. Vòng lặp sau đi ba cạnh 50 cm và rẽ phải, kết thúc trên ô xanh.

### Nhìn màu rồi chọn đường

`08-thu-thach-co-ban/conditions-1-re-theo-mau` · sân `gears-conditions-1` · code mẫu đạt **3 sao** · 4 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu TCS34725 dưới gầm, ngay giữa hai bánh, để lúc xuất phát cảm biến nằm đúng giữa ô xanh (nếu có). Cảm biến có đèn LED trắng chiếu xuống sân và đo riêng ba kênh đỏ, lục, lam nên nhận ra màu xanh lá. Con quay trên nắp giúp quay đúng 90°.

```
khi bắt đầu
    nếu mắt giữa thấy GREEN thì
        quay phải 90 độ
    đi tới 25 cm
```

Nếu cảm biến giữa thấy xanh lá (ô đích ở bên phải) thì quay phải 90°; không thấy thì giữ hướng. Sau đó đi tới 25 cm vào giữa ô đích. Hai đường chỉ khác nhau ở cú rẽ nên chỉ cần một khối "nếu" không có "không thì".

### Đỏ sang trái, xanh sang phải

`08-thu-thach-co-ban/conditions-2-do-trai-xanh-phai` · sân `gears-basic-1` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu TCS34725 dưới gầm, giữa hai bánh: xe đứng ở tâm sân là cảm biến nằm ngay trên ô màu, đọc được màu mà không cần nhích xe. Cảm biến có đèn LED trắng và đo riêng ba kênh đỏ, lục, lam nên phân biệt được đỏ với xanh lá (mắt dò line hồng ngoại không làm được). Con quay trên nắp giúp quay đúng 90°.

```
khi bắt đầu
    nếu mắt giữa thấy RED thì
        quay trái 90 độ
    không thì
        quay phải 90 độ
    đi tới 25 cm
```

Nếu cảm biến thấy đỏ thì quay trái 90°, không thì (ô xanh) quay phải 90°; sau đó đi tới 25 cm vào giữa ô xanh. Bước đi chung cho hai nhánh nên viết một lần sau khối nếu.

### Ba màu, ba hướng

`08-thu-thach-co-ban/conditions-7-ba-mau-ba-huong` · sân `gears-conditions-7` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một cảm biến màu TCS34725 dưới gầm, giữa hai bánh, nằm ngay trên ô màu khi xe đứng ở tâm sân. Cảm biến đo riêng ba kênh đỏ, lục, lam nên phân biệt được cả màu vàng. Con quay trên nắp giúp quay đúng 90°.

```
khi bắt đầu
    nếu mắt giữa thấy RED thì
        quay trái 90 độ
    nếu mắt giữa thấy GREEN thì
        quay phải 90 độ
    đi tới 25 cm
```

Thấy đỏ thì quay trái 90°, thấy xanh lá thì quay phải 90°, thấy vàng thì cả hai khối nếu đều bỏ qua nên xe giữ hướng thẳng. Sau đó đi tới 25 cm.

### Màu chỉ hướng, gặp ô lam thì dừng

`08-thu-thach-co-ban/conditions-9b-mau-chi-huong-lam-thi-dung` · sân `gears-luoi-200` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Cảm biến màu nằm dưới gầm, ngay giữa hai bánh, nên đọc được ô màu lúc xuất phát và biết đúng lúc tâm xe tới mép ô lam. Con quay trên nắp giúp quay đúng 90°.

```
khi bắt đầu
    nếu mắt giữa thấy RED thì
        quay trái 90 độ
    nếu mắt giữa thấy GREEN thì
        quay phải 90 độ
    đi tới mãi
    chờ đến khi mắt giữa thấy BLUE
    dừng lại
    đi tới 10 cm
```

Hai khối nếu chọn hướng theo màu dưới xe. Xe chạy cho tới khi cảm biến thấy ô lam thì dừng, lúc đó tâm xe vừa qua mép ô, nên đi thêm 10 cm để đứng giữa ô.

### Ba ô màu liên tiếp

`08-thu-thach-co-ban/conditions-12-ba-o-mau-lien-tiep` · sân `gears-luoi-200` · code mẫu đạt **3 sao** · 8 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Cảm biến màu dưới gầm, giữa hai bánh, nên khi xe đứng giữa ô thì cảm biến cũng nằm giữa ô. Xe quay tại chỗ, cảm biến vẫn ở trên ô màu.

```
khi bắt đầu
    lặp lại 3 lần
        nếu mắt giữa thấy RED thì
            quay trái 90 độ
        nếu mắt giữa thấy GREEN thì
            quay phải 90 độ
        đi tới 25 cm
```

Mỗi lượt lặp xe đọc màu của ô đang đứng, quay theo luật rồi đi 25 cm sang ô kế. Ba lượt là qua hết ba ô màu và tới ô lam.

### Hầm ngục: bỏ qua chi tiết thừa

`08-thu-thach-co-ban/abstraction-1-ham-nguc-bo-chi-tiet-thua` · sân `gears-abstraction-1` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng giữa các ô sàn hẹp 30 cm và quay đúng 90°.

```
khi bắt đầu
    đi tới 30 cm
    quay trái 90 độ
    đi tới 60 cm
    quay phải 90 độ
    đi tới 60 cm
```

Vẽ lại hầm ngục thành lưới ô, bỏ qua quái vật, cổng và đèn: lên 1 ô (30 cm), rẽ trái, sang 2 ô (60 cm) để vòng qua ô nứt, rẽ phải, lên 2 ô (60 cm) vào hộp xanh. Năm khối, đường ngắn nhất.

### Hầm ngục: đích và nút đổi chỗ

`08-thu-thach-co-ban/abstraction-5-dich-doi-cho` · sân `gears-abstraction-5` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe một cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Cảm biến màu dưới gầm đọc ô màu ở ngã ba để biết cửa ra ở phía nào. Con quay giúp xe đi thẳng trên các phiến đá hẹp.

```
khi bắt đầu
    quay phải 90 độ
    đi tới 50 cm
    quay trái 90 độ
    đi tới 75 cm
    quay trái 90 độ
    đi tới 75 cm
    nếu mắt giữa thấy GREEN thì
        quay phải 90 độ
    không thì
        quay trái 90 độ
    đi tới 25 cm
```

Xe đi hết cột bên phải nên chắc chắn giẫm lên ô vàng, dù ô đó ở trên hay ở dưới. Qua cổng tới ô màu, xe hỏi màu một lần để rẽ lên hay rẽ xuống, rồi đi 25 cm.

### Xe nâng nam châm

`08-thu-thach-co-ban/forklift-0-xe-nang-nam-cham` · sân `ben-cang` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe nâng có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi xe mang nam châm điện. Động cơ cổng C quay bánh răng đưa nam châm lên xuống, cổng D cấp điện cho nam châm. Con quay trên nắp giúp đi thẳng và quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 720 độ, tốc độ 50 %
    đi tới 60 cm
    quay động cơ C tới 360 độ, tốc độ 30 %
    chạy động cơ D ở 100 %
    quay động cơ C tới 720 độ, tốc độ 30 %
    đi lùi 45 cm
    quay phải 90 độ
    đi tới 40 cm
    quay động cơ C tới 360 độ, tốc độ 30 %
    dừng động cơ D
```

Giơ nam châm lên, đi 60 cm cho nó tới ngay trên thùng, hạ xuống, bật nam châm rồi nâng thùng lên. Lùi, quay phải, đi 40 cm tới kho, hạ xuống và ngắt nam châm.

### Đặt thùng hàng lên bệ

`08-thu-thach-co-ban/forklift-1-dat-thung-len-be` · sân `ben-cang` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe nâng có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi xe mang nam châm điện, nâng cao tối đa 6 cm. Động cơ cổng C đưa nam châm lên xuống, cổng D cấp điện cho nam châm. Con quay trên nắp giúp đi thẳng và quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 720 độ, tốc độ 50 %
    đi tới 60 cm
    quay động cơ C tới 360 độ, tốc độ 30 %
    chạy động cơ D ở 100 %
    quay động cơ C tới 850 độ, tốc độ 30 %
    đi lùi 45 cm
    quay phải 90 độ
    đi tới 40 cm
    quay động cơ C tới 720 độ, tốc độ 30 %
    dừng động cơ D
    quay động cơ C tới 850 độ, tốc độ 30 %
    đi lùi 40 cm
```

Xe hút thùng rồi nâng lên cao nhất để đáy thùng vượt mặt bệ. Tới bệ, xe hạ tới 720° cho thùng vừa chạm bệ, ngắt nam châm, nâng nam châm lên rồi lùi về ô xanh.

## Chặng 8 · Xe bánh mecanum

### Đỗ ngang vào khe hẹp

`10-xe-mecanum/01-do-ngang-vao-khe-hep` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 2 khối

**Xe: Xe bánh mecanum có con quay.** con quay trên nắp.

Bốn bánh mecanum, mỗi bánh một motor (A sau trái, B sau phải, C trước trái, D trước phải), con quay trên nắp mạch chủ. Con quay giúp khối "đi ngang", "đi theo hướng" giữ thân xe không bị xoay.

```
khi bắt đầu
    đi tới 78,3 cm
    đi ngang sang phải 51 cm
```

Đi thẳng lên ngang hàng với khe, rồi đi ngang sang phải vào khe. Thân xe không quay lần nào.

### Đi chéo qua hành lang

`10-xe-mecanum/02-di-cheo-qua-hanh-lang` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 1 khối

**Xe: Xe bánh mecanum có con quay.** con quay trên nắp.

Bốn bánh mecanum, mỗi bánh một motor (A sau trái, B sau phải, C trước trái, D trước phải), con quay trên nắp mạch chủ. Con quay giúp khối "đi ngang", "đi theo hướng" giữ thân xe không bị xoay.

```
khi bắt đầu
    đi theo hướng 45 ° được 247,5 cm
```

Một khối đi theo hướng 45° (chéo lên bên phải) được 7 đường chéo ô. Chỉ bánh A và D quay, thân xe giữ hướng nhờ con quay.

### Xe quay phim vòng quanh sân khấu

`10-xe-mecanum/03-vong-quanh-san-khau` · sân `luoi-toa-do` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe bánh mecanum có con quay.** con quay trên nắp.

Bốn bánh mecanum, mỗi bánh một motor (A sau trái, B sau phải, C trước trái, D trước phải), con quay trên nắp mạch chủ. Con quay giúp khối "đi ngang", "đi theo hướng" giữ thân xe không bị xoay.

```
khi bắt đầu
    đặt hướng = 67,5
    lặp lại 8 lần
        đi theo hướng hướng ° được 45,9 cm
        thay đổi hướng thêm -45
```

Đi một hình bát giác quanh sân khấu: 8 đoạn bằng nhau, sau mỗi đoạn hướng đi giảm 45° (quay ngược chiều kim đồng hồ). Thân xe không quay, chỉ hướng đi đổi.

### Nhân viên kho: tìm ô kệ trống

`10-xe-mecanum/04-nhan-vien-kho` · sân `kho-hang` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe kho hàng: bánh mecanum, siêu âm ở mũi.** siêu âm trên giá mũi; con quay trên nắp.

Bốn bánh mecanum để đi ngang dọc kệ. Siêu âm trên giá mũi luôn nhìn vào kệ. Con quay giữ thân xe không bị xoay.

```
khi bắt đầu
    đi tới mãi
    chờ đến khi (khoảng cách < 12)
    dừng lại
    đi ngang sang phải mãi
    chờ đến khi (khoảng cách > 25)
    dừng lại
    đi ngang sang phải 11 cm
    đi tới 22 cm
```

Tới gần kệ thì dừng, đi ngang sang phải tới khi khoảng cách tăng vọt là gặp ô trống. Đi ngang thêm một đoạn cho vào giữa ô rồi tiến vào.

### Vòng ra sau bóng, mắt không rời gôn

`10-xe-mecanum/05-vong-ra-sau-bong` · sân `san-bong` · code mẫu đạt **3 sao** · 14 khối

**Xe: Cầu thủ mecanum: siêu âm ở đuôi, mắt dò line ở mũi.** siêu âm trên giá đuôi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Bốn bánh mecanum để đi vòng mà không quay thân. Siêu âm ở giá đuôi đo khoảng cách tới bóng phía sau. Mắt dò line ở mũi thấy vạch sút. Con quay giữ hướng.

```
khi bắt đầu
    đặt cách = khoảng cách
    đi ngang sang phải 22 cm
    đi lùi (cách + 34) cm
    đi ngang sang trái 22 cm
    đặt tốc độ 100 %
    đi tới mãi
    chờ đến khi (độ sáng giữa < 30)
    dừng lại
    chờ 5 giây
```

Đo khoảng cách tới bóng và nhớ vào biến, đi hình chữ U ra sau bóng (hai đoạn ngang bằng nhau), rồi tăng tốc đẩy bóng và dừng ở vạch đen cho bóng tự lăn vào gôn.

## Chặng 9 · Nhiệm vụ thám hiểm và cứu hộ

### Xe thang nghe nút bấm

`11-nhiem-vu-tham-hiem/07-xe-thang-nghe-nut-bam` · sân `pho-den-duong` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe thang.** con quay trên nắp.

Cánh tay một đốt làm thang, motor ở cổng C. Con quay giữ cho xe chạy thẳng. Nút bấm có sẵn trên bộ điều khiển.

```
khi bắt đầu
    đợi bấm
    quay động cơ C tới 60 độ, tốc độ 50 %
    đợi bấm
    đi tới mãi
    đợi bấm
    dừng lại
    đợi bấm
    quay động cơ C tới 0 độ, tốc độ 50 %
    định nghĩa khối đợi bấm
        chờ đến khi không nút trên xe đang được bấm
        chờ đến khi nút trên xe đang được bấm
```

Khối "đợi bấm" chờ nút thả ra rồi mới chờ bấm, nên mỗi lần bấm chỉ được tính một lần. Bốn việc xen giữa bốn lần đợi.

### Robot hút bụi

`11-nhiem-vu-tham-hiem/04-robot-hut-bui` · sân `phong-khach` · code mẫu đạt **3 sao** · 17 khối

**Xe: Robot hút bụi có tấm cản.** công tắc chạm dưới mũi (x = 0 cm); con quay trên nắp.

Công tắc chạm có tấm cản dưới mũi xe, con quay để quay đúng 90° ở cuối mỗi làn.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới mãi
        chờ đến khi đang chạm
        dừng lại
        đi lùi 5 cm
        quay phải 90 độ
        đi tới 25 cm
        quay phải 90 độ
        đi tới mãi
        chờ đến khi đang chạm
        dừng lại
        đi lùi 5 cm
        quay trái 90 độ
        đi tới 25 cm
        quay trái 90 độ
```

Lặp 3 lần: đi lên tới khi đâm ghế, lùi, sang làn phải; đi xuống tới khi đâm tường, lùi, sang làn phải.

### Khảo sát tòa nhà sập

`11-nhiem-vu-tham-hiem/05-khao-sat-toa-nha-sap` · sân `khu-pho-dong-dat` · code mẫu đạt **3 sao** · 8 khối

**Xe: Xe khảo sát có siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi đo khoảng cách tới tường, con quay để quay đúng 90°.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới mãi
        chờ đến khi (khoảng cách < 10)
        dừng lại
        chờ 2 giây
        quay phải 90 độ
```

Lặp 3 lần: chạy tới khi siêu âm đo dưới 10 cm, dừng, đứng 2 giây chụp ảnh, quay phải nhìn sang tòa kế tiếp.

### Robot nhờ người giúp

`11-nhiem-vu-tham-hiem/08-robot-nho-nguoi-giup` · sân `hanh-lang-benh-vien` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe mang thuốc.** siêu âm trên giá mũi; cảm biến màu dưới gầm (x = 0, z = 4 cm); con quay trên nắp.

Siêu âm ở mũi để thấy thùng, cảm biến màu dưới gầm để thấy tấm thảm xanh dương, con quay giữ hướng.

```
khi bắt đầu
    lặp đến khi mắt giữa thấy BLUE
        nếu (khoảng cách < 15) thì
            dừng lại
            chờ đến khi nút trên xe đang được bấm
        không thì
            đi tới mãi
    dừng lại
```

Vòng lặp hỏi liên tục: đã tới thảm xanh chưa, trước mặt có vật gì gần không. Có thì dừng và đợi người bấm nút, không thì chạy tiếp.

### Thu mẫu băng trên sao Hỏa

`11-nhiem-vu-tham-hiem/01-thu-mau-bang-sao-hoa` · sân `sao-hoa` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe tự hành một mắt dưới gầm.** mắt dò line dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một mắt dò line dưới gầm, đúng giữa hai bánh: thấy băng là tâm xe đang trên băng, dừng ngay là xe đứng giữa mảng băng. Con quay giúp xe đi thẳng.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới mãi
        chờ đến khi (độ sáng giữa < 40)
        chờ đến khi (độ sáng giữa > 60)
        dừng lại
        chờ 2 giây
```

Lặp 3 lần: chạy tới, chờ ra khỏi chỗ sáng (lần đầu xe đang trên đất nên qua ngay), chờ gặp băng, dừng và khoan 2 giây.

### Xe dọn đường sau bão

`11-nhiem-vu-tham-hiem/09-xe-don-duong` · sân `duong-sau-bao` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe dọn đường.** cảm biến màu nhìn xa trên giá mũi; con quay trên nắp.

Cảm biến màu nhìn ra trước mũi để đọc màu thùng, con quay để quay đúng 90°.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới 28 cm
        nếu mắt giữa thấy GREEN thì
            quay trái 90 độ
            đi tới 25 cm
            quay phải 90 độ
            đi tới 22 cm
            quay phải 90 độ
            đi tới 45 cm
            đi lùi 20 cm
            quay trái 90 độ
        không thì
            quay phải 90 độ
            đi tới 25 cm
            quay trái 90 độ
            đi tới 22 cm
            quay trái 90 độ
            đi tới 45 cm
            đi lùi 20 cm
            quay phải 90 độ
    đi tới 40 cm
```

Mỗi vòng lặp dọn một thùng: tới sát, đọc màu, vòng sang phía đối diện rồi đẩy ngang. Lùi 20 cm là về giữa đường, đúng chỗ thùng vừa đứng, nên vòng sau lặp lại y hệt.

### Đường vòng sau sạt lở

`11-nhiem-vu-tham-hiem/02-duong-vong-sau-sat-lo` · sân `duong-sat-lo` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe cứu trợ có siêu âm mũi.** siêu âm trên giá mũi; con quay trên nắp.

Một siêu âm trên giá phía mũi nhìn thẳng về trước, con quay để đi thẳng và quay đúng 90°.

```
khi bắt đầu
    đi tới 25 cm
    lặp lại 2 lần
        nếu (khoảng cách < 40) thì
            quay phải 90 độ
            đi tới 50 cm
            quay trái 90 độ
            đi tới 65 cm
            quay trái 90 độ
            đi tới 50 cm
            quay phải 90 độ
        không thì
            đi tới 65 cm
```

Tới ngã rẽ 1, lặp 2 lần: phía trước gần hơn 40 cm (đất đá chắn) thì đi đường vòng sang phải rồi về đường chính ở ngã rẽ kế tiếp, không thì đi thẳng 65 cm.

### Vòng qua hai miệng núi lửa

`11-nhiem-vu-tham-hiem/10-vong-qua-mieng-nui-lua` · sân `cao-nguyen-nui-lua` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe khảo sát có la bàn.** con quay trên nắp.

Trong bài này con quay (gyro) trên nắp xe đọc hướng tuyệt đối như la bàn, 0 là hướng bắc.

```
khi bắt đầu
    quay tới hướng (-45)
    đi tới 70 cm
    quay tới hướng (45)
    đi tới 140 cm
    quay tới hướng (-45)
    đi tới 70 cm
    quay tới hướng (0)
    định nghĩa khối quay tới hướng (hướng)
        quay phải (hướng - góc quay) độ
```

Khối "quay tới hướng" lấy hướng muốn tới trừ hướng la bàn đang đọc, rồi quay đúng phần chênh đó. Nhờ vậy lúc đầu xe nhìn đi đâu cũng được.

### Một vòng đường đua

`11-nhiem-vu-tham-hiem/06-mot-vong-duong-dua` · sân `duong-dua-vong` · code mẫu đạt **3 sao** · 16 khối

**Xe: Xe đua ba mắt dò line.** mắt dò line dưới gầm (x = -3, z = 4 cm); mắt dò line dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 4 cm); con quay trên nắp.

Ba mắt dò line dưới gầm cách nhau 3 cm (trái, giữa, phải), cách điểm giữa hai bánh 4 cm về phía mũi.

```
khi bắt đầu
    lặp đến khi (độ sáng trái < 50) và (độ sáng phải < 50)
        nếu (độ sáng trái < 50) thì
            chạy bánh trái -15 % bánh phải 30 %
        không thì
            nếu (độ sáng phải < 50) thì
                chạy bánh trái 30 % bánh phải -15 %
            không thì
                chạy bánh trái 30 % bánh phải 30 %
    dừng lại
```

Dò line bật/tắt bằng hai mắt ngoài; khi cả hai mắt ngoài cùng thấy đen (vạch xuất phát) thì thoát vòng lặp và dừng.

### Thám hiểm hang ngầm

`11-nhiem-vu-tham-hiem/03-tham-hiem-hang-ngam` · sân `hang-ngam` · code mẫu đạt **3 sao** · 22 khối

**Xe: Xe thám hiểm: siêu âm, mắt gầm, bút vẽ.** siêu âm trên giá mũi; mắt dò line dưới gầm (x = 0, z = 4 cm); con quay trên nắp.

Siêu âm trên giá mũi để thấy vách đá, một mắt dò line dưới gầm giữa hai bánh để thấy ba lô, bút vẽ để vẽ bản đồ, con quay để quay đúng góc.

```
khi bắt đầu
    hạ bút
    đi tới 50 cm
    chờ 2 giây
    lặp đến khi (độ sáng giữa > 60)
        đi tới mãi
        chờ đến khi ((khoảng cách < 12) hoặc (độ sáng giữa > 60))
        dừng lại
        nếu (độ sáng giữa < 60) thì
            quay phải 90 độ
            nếu (khoảng cách < 30) thì
                quay trái 180 độ
```

Hạ bút, vào cửa hầm và đứng 2 giây thả trạm. Rồi lặp cho tới khi thấy ba lô: chạy tới khi vách gần hoặc thấy ba lô, dừng; chưa thấy ba lô thì quay phải, bên phải cũng là vách thì quay sang trái.

### Kiểm tra ba mối hàn bằng cánh tay

`11-nhiem-vu-tham-hiem/11-kiem-tra-ba-moi-han` · sân `duong-ong-dan-khi` · code mẫu đạt **3 sao** · 19 khối

**Xe: Xe kiểm tra ống có cánh tay đo.** mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Cánh tay một đoạn ở mũi, động cơ cổng C nâng hạ, đầu tay mang nam châm điện làm đầu đo. Mắt dò line dưới mũi thấy vạch đen. Con quay giữ xe chạy thẳng cả lúc tới lẫn lúc lùi.

```
khi bắt đầu
    quay động cơ C tới 60 độ, tốc độ 50 %
    lặp lại 3 lần
        đi tới 6 cm
        đi tới mãi
        chờ đến khi (độ sáng giữa < 50)
        dừng lại
        kiểm tra
    lặp lại 3 lần
        đi lùi 6 cm
        đi lùi mãi
        chờ đến khi (độ sáng giữa < 50)
        dừng lại
    định nghĩa khối kiểm tra
        quay động cơ C tới 0 độ, tốc độ 50 %
        chờ 1 giây
        quay động cơ C tới 60 độ, tốc độ 50 %
```

Nâng tay trước khi chạy. Ba lần: ra khỏi vạch cũ, chạy tới vạch kế, dừng, gọi khối "kiểm tra" (hạ tay, đợi 1 giây, nâng tay). Rồi chạy lùi qua ba vạch là về đúng vạch xuất phát.

### Quét siêu âm vẽ bản đồ phòng

`11-nhiem-vu-tham-hiem/67-quet-sieu-am-ve-ban-do-phong` · sân `phong-kin-tam-vach` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe quét: siêu âm mũi và bút vẽ.** siêu âm trên giá mũi; con quay trên nắp.

Mắt siêu âm trên giá phía mũi nhìn thẳng ra trước. Bút vẽ cắm ngay dưới tâm quay, nên khi xe quay tại chỗ ngòi bút đứng yên và tám tia cùng xuất phát từ một điểm. Con quay trên nắp giúp quay đúng 45°.

```
khi bắt đầu
    hạ bút
    lặp lại 8 lần
        đặt d = ((khoảng cách + 14) / 2)
        đi tới d cm
        đi lùi d cm
        quay phải 45 độ
```

Ở mỗi hướng, xe đo khoảng cách, cộng 14 cm để tính từ tâm xe, chia 2 theo tỉ lệ bản đồ rồi cất vào biến d. Đi tới d và lùi d vẽ xong một tia và về lại tâm. Tám lần quay 45° là đủ một vòng.

### Tìm vết nứt trên ba cây cầu

`11-nhiem-vu-tham-hiem/68-tim-vet-nut-cau` · sân `ba-cay-cau` · code mẫu đạt **3 sao** · 8 khối

**Xe: Xe soi mặt cầu.** mắt dò line dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Một mắt dò line dưới gầm, giữa hai bánh, nên khi mắt thấy vết nứt thì tâm xe đang ở ngay trên vết nứt. Con quay trên nắp giúp xe đi thẳng giữa hai lan can.

```
khi bắt đầu
    lặp mãi
        đi tới mãi
        chờ đến khi (độ sáng giữa < 25)
        dừng lại
        chờ 2 giây
        đi tới 7 cm
```

Xe chạy tới khi độ sáng xuống dưới ngưỡng, dừng 2 giây để bơm keo, đi thêm 7 cm cho ra khỏi vết nứt rồi tìm tiếp. Vòng lặp mãi tự kết thúc khi xe vào trạm kĩ thuật, nên không cần biết trước có mấy vết nứt.

### Tay dò công tắc trên cao

`11-nhiem-vu-tham-hiem/12-tay-do-cong-tac-tren-cao` · sân `nha-may-den` · code mẫu đạt **3 sao** · 9 khối

**Xe: Xe có công tắc ở đầu cánh tay.** con quay trên nắp.

Cánh tay một đoạn ở mũi, động cơ cổng C nâng hạ. Đầu tay bắt công tắc hành trình, con lăn nhô lên trên nên bị nhấn khi tay đụng vật từ dưới lên. Con quay giữ cho xe quay đúng 90°.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới 45 cm
        quay phải 90 độ
        chạy động cơ C ở 30 %
        chờ đến khi đang chạm
        dừng động cơ C
        quay động cơ C tới 0 độ, tốc độ 50 %
        quay trái 90 độ
```

Ba hộp cách đều nên lặp ba lần. Phần hay nhất là ba khối giữa: cho tay chạy lên, đợi công tắc bị nhấn, dừng tay. Tay dừng ở góc nào là do hộp treo cao hay thấp, chương trình không cần biết.

### Tập thể dục qua gương

`11-nhiem-vu-tham-hiem/13-tap-the-duc-qua-guong` · sân `phong-tap-guong` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe tập thể dục.** con quay trên nắp.

Cánh tay một đoạn, động cơ cổng C. Con quay để quay đúng góc qua nhiều động tác.

```
khi bắt đầu
    lặp lại 2 lần
        quay phải 45 độ
        vươn tay
        quay trái 90 độ
        vươn tay
        quay phải 45 độ
    định nghĩa khối vươn tay
        quay động cơ C tới 60 độ, tốc độ 50 %
        chờ 0,5 giây
        quay động cơ C tới 0 độ, tốc độ 50 %
        chờ 0,5 giây
```

Huấn luyện viên quay trái theo người nó, nên robot quay phải. Khối "vươn tay" dùng cho cả hai bên. Ba góc quay +45, −90, +45 cộng lại bằng 0 nên hết một lượt robot lại nhìn thẳng.

### Giao hàng lên ba bệ

`11-nhiem-vu-tham-hiem/14-giao-hang-ba-be` · sân `kho-ba-be` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe nâng có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện, nâng cao tối đa 6 cm. Động cơ C đưa nam châm lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 90° và 180°.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    giao hàng (430)
    đi tới 50 cm
    giao hàng (510)
    đi tới 50 cm
    giao hàng (590)
    đi tới 50 cm
    định nghĩa khối giao hàng (độ)
        quay trái 90 độ
        đi tới 20 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 20 cm
        quay phải 180 độ
        đi tới 20 cm
        quay động cơ C tới độ độ, tốc độ 60 %
        dừng động cơ D
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 20 cm
        quay trái 90 độ
```

Khối "giao hàng" lấy thùng bên trái, quay nửa vòng, đặt lên bệ bên phải rồi về giữa lối. Tham số "độ" là góc của động cơ C khi thùng vừa chạm mặt bệ. Chương trình chính chỉ còn gọi khối ba lần với ba số.

### Mang thuốc qua mê cung

`11-nhiem-vu-tham-hiem/15-mang-thuoc-qua-me-cung` · sân `me-cung-benh-vien` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe nâng có nam châm điện.** con quay trên nắp.

Thanh trượt mang nam châm điện ở mũi. Nhấc hộp lên khỏi sàn thì hộp không cọ sàn và không bị văng khi quay. Con quay giúp đi giữa hành lang.

```
khi bắt đầu
    quay động cơ C tới 600 độ, tốc độ 60 %
    đi tới 30 cm
    quay động cơ C tới 360 độ, tốc độ 60 %
    chạy động cơ D ở 100 %
    quay động cơ C tới 600 độ, tốc độ 60 %
    đi lùi 30 cm
    quay phải 90 độ
    đi tới 135 cm
    quay trái 90 độ
    đi tới 120 cm
    quay động cơ C tới 360 độ, tốc độ 60 %
    dừng động cơ D
    quay động cơ C tới 600 độ, tốc độ 60 %
```

Lấy hộp thuốc rồi lùi về ô xuất phát, đi dọc hành lang dưới ba ô, rẽ lên ba ô nữa. Đoạn cuối bớt 15 cm vì hộp thuốc nằm trước trục bánh 15 cm.

### Camera tìm ô đỗ trống

`11-nhiem-vu-tham-hiem/16-camera-tim-o-do` · sân `bai-xe-co-bien` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe có camera bên hông.** siêu âm trên giá mũi; camera trên giá trái; con quay trên nắp.

Camera OV2640 gắn bên hông trái, ngay trên trục bánh, nên khi biển ở giữa ảnh thì trục bánh cũng ngang tâm ô. Siêu âm ở mũi đo khoảng cách tới tường cuối ô. Con quay giữ xe chạy thẳng.

```
khi bắt đầu
    đặt tốc độ 30 %
    đi tới mãi
    chờ đến khi (vị trí màu GREEN trong ảnh camera < 2)
    dừng lại
    quay trái 90 độ
    đi tới mãi
    chờ đến khi (khoảng cách < 13)
    dừng lại
```

Biển xanh hiện ở mép phải của ảnh rồi trôi dần vào giữa. Số đo xuống dưới 2 thì xe đứng ngang ô trống. Quay trái, chạy vào tới khi siêu âm báo còn 13 cm.

### Hút bụi ban đêm

`11-nhiem-vu-tham-hiem/17-hut-bui-ban-dem` · sân `phong-ngu` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe hút bụi.** siêu âm trên giá mũi; con quay trên nắp.

Siêu âm ở mũi để thấy tường. Cảm biến ánh sáng có sẵn trên mạch chủ. Con quay giữ xe chạy song song với tường.

```
khi bắt đầu
    lặp mãi
        nếu (độ sáng phòng < 50) thì
            nếu (khoảng cách < 20) thì
                quay phải 90 độ
            không thì
                đi tới mãi
        không thì
            dừng lại
```

Câu hỏi ngoài cùng là đèn: sáng thì dừng. Tối thì mới hỏi tới tường: gần tường thì quay phải, không thì chạy tới. Vòng lặp mãi hỏi lại hai câu này nhiều lần mỗi giây.

### Đèn hiệu Morse

`11-nhiem-vu-tham-hiem/18-den-hieu-morse` · sân `bien-dem` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe có đèn báo.** con quay trên nắp.

Con quay giúp đi thẳng ra mỏm đất. Đèn báo nằm trên nắp mạch chủ, sáng kèm tiếng bíp.

```
khi bắt đầu
    đi tới 60 cm
    phát chữ (0,4)
    chờ 0,8 giây
    phát chữ (1,2)
    chờ 0,8 giây
    phát chữ (0,4)
    định nghĩa khối phát chữ (dài)
        lặp lại 3 lần
            sáng đèn báo dài giây
            chờ 0,4 giây
```

Khối "phát chữ" phát ba nháy, tham số "dài" cho biết mỗi nháy sáng bao lâu: 0,4 giây là chữ S, 1,2 giây là chữ O. Giữa hai chữ chờ thêm 0,8 giây để đủ 3 đơn vị.

## Chặng 10 · Sân thi robot

### Dò line cứu hộ: dấu xanh ở ngã tư

`12-san-thi-robot/01-do-line-cuu-ho` · sân `do-line-cuu-ho` · code mẫu đạt **3 sao** · 29 khối

**Xe: Xe dò line cứu hộ: 2 mắt dò line, 2 cảm biến màu.** mắt dò line dưới mũi (x = -2 cm); mắt dò line dưới mũi (x = 2 cm); cảm biến màu dưới gầm (x = -3,5, z = 9 cm); cảm biến màu dưới gầm (x = 3,5, z = 9 cm); con quay trên nắp.

Hai mắt dò line TCRT5000 dưới mũi cách nhau 4 cm, kẹp vạch 2 cm ở giữa. Hai cảm biến màu TCS34725 dưới gầm, cách giữa 3,5 cm về hai bên và lùi sau mắt dò line 3,35 cm: lúc hai mắt dò line cùng gặp vạch ngang của ngã tư thì hai cảm biến màu nằm đúng trên chỗ đặt dấu xanh.

```
khi bắt đầu
    lặp đến khi (mắt cổng 7 thấy RED hoặc mắt cổng 8 thấy RED)
        nếu (độ sáng trái < 50) và (độ sáng phải < 50) thì
            nếu mắt cổng 7 thấy GREEN thì
                đi tới 12 cm
                quay trái 90 độ
            không thì
                nếu mắt cổng 8 thấy GREEN thì
                    đi tới 12 cm
                    quay phải 90 độ
                không thì
                    đi tới 10 cm
        không thì
            nếu (độ sáng trái < 50) thì
                chạy bánh trái -12 % bánh phải 25 %
            không thì
                nếu (độ sáng phải < 50) thì
                    chạy bánh trái 25 % bánh phải -12 %
                không thì
                    chạy bánh trái 20 % bánh phải 20 %
    dừng lại
```

Dò line hai mắt kẹp vạch. Hai mắt cùng thấy đen là gặp ngã tư: đọc ngay hai cảm biến màu, bên nào thấy xanh lá thì đi tới giữa ngã tư rồi quay về bên đó, không có dấu thì đi thẳng qua. Thấy đỏ thì thoát vòng lặp và dừng.

### Mê cung cứu hộ

`12-san-thi-robot/02-me-cung-cuu-ho` · sân `me-cung-cuu-ho` · code mẫu đạt **3 sao** · 22 khối

**Xe: Xe cứu hộ: siêu âm mũi, cảm biến màu dưới mũi.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Siêu âm trên giá phía mũi để thấy tường. Cảm biến màu TCS34725 giữa thanh dưới mũi nhìn mặt sàn trước bánh xe: đi nửa ô là nó đã nhìn sang ô kế tiếp, nên thấy ô hố trước khi bánh xe tới. Con quay để quay đúng 90°.

```
khi bắt đầu
    đặt bo_qua_phai = 0
    lặp đến khi mắt giữa thấy GREEN
        nếu (bo_qua_phai = 0) thì
            quay phải 90 độ
        đặt bo_qua_phai = 0
        lặp đến khi (khoảng cách > 25)
            quay trái 90 độ
        đi tới 15 cm
        nếu mắt giữa thấy BLACK thì
            đi lùi 15 cm
            quay trái 90 độ
            đặt bo_qua_phai = 1
        không thì
            đi tới 25 cm
            nếu mắt giữa thấy BLUE thì
                chờ 5 giây
```

Bàn tay phải theo từng ô: thử rẽ phải, bị chặn thì quay trái tới khi phía trước thông, đi nửa ô nhìn ô kế tiếp. Ô kế là hố thì lùi về, quay trái và nhớ (biến bo_qua_phai) không rẽ phải ở lượt sau. Không thì đi hết ô; ô xanh dương thì dừng 5 giây. Thấy xanh lá (lối ra) thì thoát vòng lặp.

### Võ đài sumo

`12-san-thi-robot/03-vo-dai-sumo` · sân `vo-dai-sumo` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe sumo: siêu âm mũi, mắt dò line dưới mũi.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Siêu âm trên giá phía mũi, đặt thấp (5,6 cm) để thấy đối thủ thấp. Một mắt dò line giữa thanh dưới mũi nhìn mặt võ đài: gặp viền trắng là mũi xe đã ra tới mép.

```
khi bắt đầu
    đặt tốc độ 30 %
    lặp lại 2 lần
        quay phải mãi
        chờ đến khi (khoảng cách < 50)
        đi tới mãi
        chờ đến khi (độ sáng giữa > 60)
        đi tới 6 cm
        đi lùi 25 cm
```

Quay sang phải tới khi siêu âm thấy vật gần hơn 50 cm (đối thủ), lao tới đẩy cho tới khi mắt dưới mũi gặp viền trắng, đẩy thêm 6 cm cho đối thủ qua hẳn mép, rồi lùi vào giữa võ đài. Làm hai lần, vì lần đầu có thể đẩy sượt.

### Thảm nhiệm vụ: phân loại kiện hàng

`12-san-thi-robot/04-tham-phan-loai` · sân `tham-phan-loai` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe giao hàng có cảm biến màu nhìn xa.** cảm biến màu nhìn xa trên giá mũi; con quay trên nắp.

Cảm biến màu nhìn xa (TCS34725 có thấu kính) trên giá phía mũi, nhìn thẳng ra trước để đọc màu mặt kiện hàng. Con quay giúp quay đúng 90° khi đi vòng.

```
khi bắt đầu
    đi tới 35 cm
    nếu mắt giữa thấy RED thì
        quay phải 90 độ
        đi tới 25 cm
        quay trái 90 độ
        đi tới 25 cm
        quay trái 90 độ
        đi tới 75 cm
    không thì
        nếu mắt giữa thấy GREEN thì
            đi tới 75 cm
        không thì
            quay trái 90 độ
            đi tới 25 cm
            quay phải 90 độ
            đi tới 25 cm
            quay phải 90 độ
            đi tới 75 cm
```

Đi tới đọc màu. Đỏ: vòng sang phải kiện hàng, quay mặt sang trái, đẩy vào vùng đỏ. Xanh lá: đẩy thẳng lên. Còn lại (xanh dương): vòng sang trái, đẩy sang phải.

### Bám mép vạch

`12-san-thi-robot/23-bam-mep-vach` · sân `bam-mep-vach` · code mẫu đạt **3 sao** · 17 khối

**Xe: Xe tập bám mép vạch: 2 mắt dò line.** mắt dò line dưới mũi (x = 0 cm); mắt dò line dưới mũi (x = 3 cm); con quay trên nắp.

Giống xe của bài Đường đua dò line: mắt giữa nằm trên mép phải của vạch, mắt phải nằm trên nền trắng để nhận ra vạch đích.

```
khi bắt đầu
    lặp đến khi (độ sáng phải < 50) và (độ sáng giữa < 50)
        đặt lệch = (độ sáng giữa - 50)
        chạy bánh trái (45 - (0,4 * lệch)) % bánh phải (45 + (0,4 * lệch)) %
    dừng lại
```

Mỗi vòng lặp đo độ lệch khỏi mép vạch, rồi cho hai bánh chênh nhau theo độ lệch đó. Cả hai mắt cùng thấy đen thì dừng.

### Đường đua dò line

`12-san-thi-robot/05-duong-dua-do-line` · sân `duong-dua-toc-do` · code mẫu đạt **3 sao** · 17 khối

**Xe: Xe đua dò line: 2 mắt bám mép vạch.** mắt dò line dưới mũi (x = 0 cm); mắt dò line dưới mũi (x = 3 cm); con quay trên nắp.

Hai mắt dò line TCRT5000 dưới mũi: mắt giữa nằm trên mép phải của vạch để đo xe lệch bao nhiêu, mắt phải cách 3 cm nằm trên nền trắng để nhận ra vạch đích. Mắt đặt xa trục bánh nên thấy khúc cua trước khi bánh xe tới đó.

```
khi bắt đầu
    lặp đến khi (độ sáng phải < 50) và (độ sáng giữa < 50)
        đặt lệch = (độ sáng giữa - 50)
        chạy bánh trái (60 - (0,6 * lệch)) % bánh phải (60 + (0,6 * lệch)) %
    dừng lại
```

Mỗi vòng lặp đo xe lệch khỏi mép vạch bao nhiêu (độ sáng − 50), rồi chia tốc độ cho hai bánh theo số đo đó: lệch ít lái ít, lệch nhiều lái nhiều. Khi cả hai mắt cùng thấy đen là tới vạch đích thì dừng.

> Máy yếu đọc cảm biến thưa hơn nên xe dễ lạc ở cua. Khi đó giảm tốc độ xuống 40 và k xuống 0,4.

### Vòng quanh một cột

`12-san-thi-robot/24-vong-quanh-mot-cot` · sân `vong-quanh-mot-cot` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Giống xe của bài Vòng quanh ba cột: chỉ cần con quay để đo góc thân xe.

```
khi bắt đầu
    đi tới 55 cm
    đặt lại góc quay
    chạy bánh trái 24 % bánh phải 40 %
    chờ đến khi (góc quay < -264)
    dừng lại
    quay trái (270 + góc quay) độ
    đi tới 55 cm
    dừng lại
```

Đi tới ngang cột, đặt góc về 0, cho hai bánh chạy khác tốc độ, đợi gần đủ góc thì dừng, quay bù phần còn thiếu rồi chạy thẳng vào ô đích.

### Vòng quanh ba cột

`12-san-thi-robot/06-vong-quanh-ba-cot` · sân `vong-quanh-ba-cot` · code mẫu đạt **3 sao** · 36 khối

**Xe: Xe gọn chỉ có con quay.** con quay trên nắp.

Chỉ giữ con quay để đo góc thân xe. Bài này không cần nhìn cột, chỉ cần chạy đúng cung tròn.

```
khi bắt đầu
    đi tới 50 cm
    đặt lại góc quay
    chạy bánh trái 24 % bánh phải 40 %
    chờ đến khi (góc quay < -264)
    dừng lại
    quay trái (270 + góc quay) độ
    đi tới 78 cm
    quay trái 90 độ
    đi tới 22 cm
    đặt lại góc quay
    chạy bánh trái 40 % bánh phải 24 %
    chờ đến khi (góc quay > 264)
    dừng lại
    quay phải (270 - góc quay) độ
    đi tới 72 cm
    quay phải 90 độ
    đi tới 109 cm
    đặt lại góc quay
    chạy bánh trái 40 % bánh phải 24 %
    chờ đến khi (góc quay > 174)
    dừng lại
    quay phải (180 - góc quay) độ
    đi tới 133 cm
    dừng lại
```

Mỗi cung tròn: đặt góc về 0, cho hai bánh chạy khác tốc độ, đợi gần đủ góc thì dừng, rồi quay bù phần góc còn thiếu. Giữa các cung là những đoạn thẳng.

### Mê cung vạch

`12-san-thi-robot/07-me-cung-vach` · sân `me-cung-vach` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe dò mê cung vạch: mắt dò line ở mũi, cảm biến màu dưới gầm.** mắt dò line dưới mũi (x = 0 cm); cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Mắt dò line ở giữa mũi soi nhánh đường trước mặt khi xe đứng trên nút. Cảm biến màu dưới gầm nhận ra ô đỏ. Con quay giúp quay đúng 90° nhiều lần liên tiếp.

```
khi bắt đầu
    đặt tốc độ 60 %
    lặp đến khi mắt cổng 7 thấy RED
        quay trái 90 độ
        lặp đến khi (độ sáng giữa < 50)
            quay phải 90 độ
        đi tới 40 cm
    dừng lại
```

Ở mỗi nút: quay trái, chưa thấy vạch thì quay phải dần cho tới khi thấy, rồi đi sang nút kế tiếp. Thấy đỏ thì dừng.

### Né một cột màu

`12-san-thi-robot/25-ne-mot-cot-mau` · sân `ne-mot-cot-mau` · code mẫu đạt **3 sao** · 26 khối

**Xe: Xe tự lái: siêu âm ở mũi, cảm biến màu nhìn xa trên trụ.** siêu âm trên giá mũi; con quay trên nắp; servo trên nắp.

Giống xe của bài Xe tự lái né cột màu. Siêu âm ở giá mũi đo khoảng cách, cảm biến màu nhìn xa đặt trên trụ cao để nhìn qua đầu siêu âm.

```
khi bắt đầu
    đi tới mãi
    chờ đến khi (khoảng cách < 10)
    dừng lại
    nếu mắt giữa thấy RED thì
        quay phải 90 độ
        đi tới 24 cm
        quay trái 90 độ
        đi tới 48 cm
        quay trái 90 độ
        đi tới 24 cm
        quay phải 90 độ
    không thì
        quay trái 90 độ
        đi tới 24 cm
        quay phải 90 độ
        đi tới 48 cm
        quay phải 90 độ
        đi tới 24 cm
        quay trái 90 độ
    đi tới mãi
    chờ đến khi (khoảng cách < 38)
    dừng lại
```

Chạy tới gần cột, đọc màu, né sang bên đúng rồi về giữa đường, chạy tới khi cách tường đủ gần thì dừng.

### Xe tự lái né cột màu

`12-san-thi-robot/08-xe-tu-lai` · sân `xe-tu-lai` · code mẫu đạt **3 sao** · 28 khối

**Xe: Xe tự lái: siêu âm ở mũi, cảm biến màu nhìn xa trên trụ.** siêu âm trên giá mũi; con quay trên nắp; servo trên nắp.

Siêu âm ở giá mũi đo khoảng cách tới cột và tường. Cảm biến màu nhìn xa đặt trên trụ cao để nhìn qua đầu siêu âm và đọc màu cột. Con quay giữ cho xe chạy thẳng và rẽ đúng 90°.

```
khi bắt đầu
    lặp lại 4 lần
        đi tới mãi
        chờ đến khi (khoảng cách < 10)
        dừng lại
        nếu mắt giữa thấy RED thì
            quay phải 90 độ
            đi tới 24 cm
            quay trái 90 độ
            đi tới 48 cm
            quay trái 90 độ
            đi tới 24 cm
            quay phải 90 độ
        không thì
            quay trái 90 độ
            đi tới 24 cm
            quay phải 90 độ
            đi tới 48 cm
            quay phải 90 độ
            đi tới 24 cm
            quay trái 90 độ
        đi tới mãi
        chờ đến khi (khoảng cách < 38)
        dừng lại
        quay phải 90 độ
```

Mỗi cạnh đường: chạy tới gần cột, đọc màu, né sang bên đúng rồi về giữa đường, chạy tới góc thì rẽ phải. Lặp lại 4 lần là hết một vòng.

### Mặt bàn không thành

`12-san-thi-robot/09-mat-ban` · sân `mat-ban` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe bàn: mắt dò mép ở mũi, cảm biến màu dưới gầm.** mắt dò line dưới mũi (x = 0 cm); cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Mắt dò line ở giữa mũi nằm trước bánh trước nhỏ nên thấy mép bàn khi cả ba bánh còn ở trên bàn. Cảm biến màu dưới gầm nhận ra khu nhà màu đỏ.

```
khi bắt đầu
    đặt tốc độ 20 %
    đi tới mãi
    chờ đến khi (độ sáng giữa < 40)
    dừng lại
    đi lùi 20 cm
    quay phải 180 độ
    đặt tốc độ 50 %
    đi tới mãi
    chờ đến khi mắt cổng 7 thấy RED
    đi tới 10 cm
```

Đẩy lon đi chậm tới khi mắt ở mũi không còn thấy mặt bàn thì dừng. Lùi vào trong, quay đầu, chạy về tới khi thấy màu đỏ, đi thêm 10 cm cho cả xe vào hẳn khu nhà.

### Đẩy một lon vào gôn

`12-san-thi-robot/26-day-mot-lon` · sân `day-mot-lon` · code mẫu đạt **3 sao** · 12 khối

**Xe: Xe gom lon: siêu âm nhìn sang trái, mắt dò line ở mũi.** siêu âm trên giá trái; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Giống xe của bài Gom lon vào gôn. Siêu âm ở giá bên trái tìm lon trong lúc xe chạy, mắt dò line ở mũi nhận ra vạch gôn.

```
khi bắt đầu
    đi tới mãi
    chờ đến khi (khoảng cách < 60)
    dừng lại
    đi tới 11 cm
    quay trái 90 độ
    đi tới mãi
    chờ đến khi (độ sáng giữa < 50)
    dừng lại
```

Chạy ngang tới khi siêu âm thấy lon, đi thêm cho trục bánh ngang lon, quay trái rồi đẩy tới khi mắt ở mũi thấy vạch gôn.

### Gom lon vào gôn

`12-san-thi-robot/10-gom-lon` · sân `gom-lon` · code mẫu đạt **3 sao** · 15 khối

**Xe: Xe gom lon: siêu âm nhìn sang trái, mắt dò line ở mũi.** siêu âm trên giá trái; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Siêu âm gắn ở giá bên trái, nhìn sang ngang để tìm lon trong lúc xe chạy. Mắt dò line ở mũi nhận ra vạch gôn. Mũi xe phẳng để đẩy lon.

```
khi bắt đầu
    lặp lại 3 lần
        đi tới mãi
        chờ đến khi (khoảng cách < 60)
        dừng lại
        đi tới 11 cm
        quay trái 90 độ
        đi tới mãi
        chờ đến khi (độ sáng giữa < 50)
        dừng lại
        đi lùi 97 cm
        quay phải 90 độ
```

Chạy ngang tới khi siêu âm bên trái thấy lon, đi thêm một chút cho thẳng hàng, quay trái, đẩy lon tới vạch gôn, lùi về đường cũ và quay lại hướng chạy. Làm 3 lần.

### Đường đua hai vạch biên

`12-san-thi-robot/11-duong-dua-hai-vach` · sân `duong-dua-hai-vach` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe đua: hai mắt dò line hai bên mũi, siêu âm phía trước.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = -3 cm); mắt dò line dưới mũi (x = 3 cm); con quay trên nắp.

Hai mắt dò line đặt xa nhau hết mức ở mũi để canh hai vạch biên. Siêu âm ở giá mũi thấy hộp trắng ở cuối đường.

```
khi bắt đầu
    lặp đến khi (khoảng cách < 12)
        nếu (độ sáng trái < 50) thì
            chạy bánh trái 40 % bánh phải -15 %
        không thì
            nếu (độ sáng phải < 50) thì
                chạy bánh trái -15 % bánh phải 40 %
            không thì
                chạy bánh trái 45 % bánh phải 45 %
    dừng lại
```

Mắt bên nào thấy vạch đen thì lái về bên kia, không thấy vạch thì chạy thẳng. Siêu âm thấy hộp gần hơn 12 cm thì dừng.

### Robot chữa cháy

`12-san-thi-robot/12-chua-chay` · sân `nha-bon-phong` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe chữa cháy: siêu âm ở mũi.** siêu âm trên giá mũi; con quay trên nắp.

Siêu âm ở giá mũi đo xem phòng sâu bao nhiêu. Con quay giúp quay đúng 90° và 180° trong hành lang hẹp.

```
khi bắt đầu
    đi tới 60 cm
    quay trái 90 độ
    lặp đến khi (khoảng cách < 80)
        quay phải 180 độ
        nếu (khoảng cách > 80) thì
            quay trái 90 độ
            đi tới 60 cm
            quay trái 90 độ
    đi tới mãi
    chờ đến khi (khoảng cách < 12)
    dừng lại
    chờ 2 giây
```

Đứng ở cửa đo độ sâu của phòng. Chưa thấy vật gần hơn 80 cm thì nhìn sang phòng đối diện, rồi đi tới hàng cửa kế tiếp. Thấy nến thì chạy vào, dừng cách 12 cm và đứng yên 2 giây.

### Phòng cứu nạn nhân

`12-san-thi-robot/13-cuu-nan-nhan` · sân `phong-cuu-nan` · code mẫu đạt **3 sao** · 25 khối

**Xe: Xe cứu hộ có lồng trên cánh tay.** con quay trên nắp.

Cánh tay ở mũi xe mang một cái lồng hình chữ U, động cơ cổng C nâng hạ. Cảm biến màu nhìn xa nằm ngay trên mũi, nhìn chúc xuống để thấy nạn nhân.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    lặp lại 2 lần
        đặt tốc độ 30 %
        đi tới mãi
        chờ đến khi (mắt giữa thấy RED hoặc mắt giữa thấy GREEN)
        dừng lại
        nếu mắt giữa thấy RED thì
            đặt hướng = 1
        không thì
            đặt hướng = -1
        đi tới 16 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đặt tốc độ 50 %
        quay phải (90 * hướng) độ
        đi tới 65 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 65 cm
        quay phải (-90 * hướng) độ
```

Thấy nạn nhân thì dừng, nhớ màu vào biến hướng, áp sát rồi hạ lồng. Quay về phía khu đúng, kéo tới nơi, giơ lồng, lùi về giữa sân và tìm người thứ hai.

### Dốc và bập bênh

`12-san-thi-robot/14-doc-bap-benh` · sân `doc-bap-benh` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe vượt chướng ngại: cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Cảm biến màu ở dưới gầm, giữa hai bánh, thấy ô đỏ trên cầu và ở đích. Con quay giữ xe chạy thẳng trên dốc và trên ván.

```
khi bắt đầu
    đặt tốc độ 50 %
    đi tới mãi
    chờ đến khi mắt giữa thấy RED
    dừng lại
    quay phải 90 độ
    đi tới 15 cm
    đi tới mãi
    chờ đến khi mắt giữa thấy RED
    dừng lại
```

Chạy tới khi thấy ô đỏ trên cầu thì dừng và quay phải. Đi 15 cm để ra khỏi ô cũ, rồi chạy qua bập bênh tới ô đỏ ở đích.

### Robot đá bóng

`12-san-thi-robot/15-da-bong` · sân `san-bong` · code mẫu đạt **3 sao** · 19 khối

**Xe: Xe đá bóng: siêu âm và mắt dò line ở mũi.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Siêu âm ở giá mũi tìm bóng. Mắt dò line ở mũi thấy vạch sút màu đen. Mũi xe phẳng để đẩy bóng.

```
khi bắt đầu
    đi tới mãi
    chờ đến khi (khoảng cách < 12)
    dừng lại
    quay phải 90 độ
    đi tới 25 cm
    quay trái 90 độ
    đi tới 60 cm
    quay trái 90 độ
    đi tới 25 cm
    quay trái 90 độ
    đặt tốc độ 100 %
    đi tới mãi
    chờ đến khi (độ sáng giữa < 30)
    dừng lại
    chờ 5 giây
```

Tới gần bóng thì dừng, đi vòng ra phía sau, quay mũi về gôn, tăng tốc rồi dừng ở vạch đen cho bóng tự lăn vào gôn.

### Chuột mê cung

`12-san-thi-robot/16-chuot-me-cung` · sân `chuot-me-cung` · code mẫu đạt **3 sao** · 14 khối

**Xe: Xe chuột: con quay giữ hướng.** siêu âm trên giá mũi; con quay trên nắp.

Đã có bản đồ nên xe chỉ cần đi đúng số ô và quay đúng 90°. Con quay giữ cho xe chạy giữa lối đi rộng 40 cm.

```
khi bắt đầu
    đặt tốc độ 60 %
    tới (5; 90)
    tới (3; -90)
    tới (1; 90)
    tới (1; 90)
    tới (1; -90)
    tới (1; 90)
    tới (1; 90)
    tới (1; 0)
    định nghĩa khối tới (ô, góc)
        đi tới (40 * ô) cm
        quay phải góc độ
```

Khối "tới" đi một số ô rồi quay phải (góc âm là quay trái). Mỗi dòng của chương trình chính là một đoạn thẳng trên đường ngắn nhất, dài 14 ô.

### Đẩy bóng sang sân bạn

`12-san-thi-robot/17-day-bong` · sân `san-day-bong` · code mẫu đạt **3 sao** · 16 khối

**Xe: Xe đẩy bóng: cảm biến màu nhìn xa và mắt dò line.** cảm biến màu nhìn xa trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Cảm biến màu nhìn xa ở giá mũi đọc màu bóng trước khi chạm. Mắt dò line ở mũi thấy vạch giữa sân. Mũi xe phẳng để đẩy bóng.

```
khi bắt đầu
    đặt tốc độ 80 %
    lặp lại 4 lần
        đi tới 20 cm
        nếu mắt cổng 2 thấy YELLOW thì
            đi tới mãi
            chờ đến khi (độ sáng giữa < 30)
            dừng lại
            đi lùi 88 cm
        không thì
            đi lùi 20 cm
        quay phải 90 độ
        đi tới 40 cm
        quay trái 90 độ
    chờ 2 giây
```

Mỗi làn: tới gần bóng, nhìn màu. Bóng vàng thì đẩy tới vạch rồi lùi về, bóng khác thì lùi về ngay. Sau đó sang làn bên phải.

### Rượt đuổi trên vạch

`12-san-thi-robot/18-ruot-duoi` · sân `duong-dua-kin` · code mẫu đạt **3 sao** · 14 khối

**Xe: Xe rượt đuổi: mắt dò line và siêu âm ở mũi.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Mắt dò line ở giữa mũi, nằm trên mép phải của vạch. Siêu âm ở giá mũi thấy thùng tròn sau xe trước.

```
khi bắt đầu
    lặp đến khi (khoảng cách < 12)
        đặt lệch = (độ sáng giữa - 50)
        chạy bánh trái (50 - (0,6 * lệch)) % bánh phải (50 + (0,6 * lệch)) %
    dừng lại
```

Bám mép phải của vạch bằng lái tỉ lệ ở tốc độ 50 %. Siêu âm thấy thùng tròn gần hơn 12 cm thì dừng.

### Bàn gom hàng

`12-san-thi-robot/19-ban-gom-hang` · sân `ban-gom-hang` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe gom hàng có lồng trên cánh tay.** con quay trên nắp.

Cánh tay ở mũi mang lồng, động cơ cổng C nâng hạ. Hạ lồng trùm lên kiện hàng rồi lùi thì kiện hàng bị kéo theo.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 100 %
    đặt tốc độ 80 %
    lấy (48)
    quay trái 90 độ
    đi tới 45 cm
    quay phải 90 độ
    lấy (148)
    quay trái 90 độ
    đi tới 90 cm
    quay phải 90 độ
    lấy (118)
    quay trái 90 độ
    đi lùi 135 cm
    quay phải 90 độ
    định nghĩa khối lấy (xa)
        đi tới xa cm
        quay động cơ C tới 0 độ, tốc độ 100 %
        đi lùi xa cm
        quay động cơ C tới 80 độ, tốc độ 100 %
```

Khối "lấy" đi tới kiện hàng, hạ lồng, kéo về cột xe chạy rồi giơ lồng. Chương trình lấy kiện 2, 4 và 5 điểm, bỏ kiện 1 điểm vì tốn giờ mà ít điểm, rồi lùi về nhà.

### Thổi tắt nến

`12-san-thi-robot/20-thoi-tat-nen` · sân `phong-toi` · code mẫu đạt **3 sao** · 28 khối

**Xe: Xe chữa cháy: cảm biến lửa và quạt.** cảm biến lửa trên giá mũi; con quay trên nắp; quạt thổi ở mũi.

Cảm biến lửa ở giá mũi, quạt Ø 5 cm bắt trên giá cố định ngay phía dưới. Hai thứ cùng nhìn thẳng ra trước, nên hướng thấy lửa rõ nhất cũng là hướng quạt thổi trúng lửa. Con quay đo góc hai mép.

```
khi bắt đầu
    đặt tốc độ 10 %
    quay phải mãi
    chờ đến khi (độ mạnh ngọn lửa > 10)
    đặt mép đầu = góc quay
    chờ 0,3 giây
    chờ đến khi (độ mạnh ngọn lửa < 10)
    dừng lại
    quay trái ((góc quay - mép đầu) / 2) độ
    đặt tốc độ 40 %
    đi tới mãi
    chờ đến khi (độ mạnh ngọn lửa > 60)
    dừng lại
    bật quạt thổi
    chờ đến khi (độ mạnh ngọn lửa < 5)
    tắt quạt thổi
```

Xoay phải tới khi thấy lửa (số đo > 10), nhớ góc của mép đầu, xoay tiếp tới khi mất lửa. Quay trái lại một nửa khoảng vừa quét là hướng thẳng vào nến. Lại gần tới khi số đo trên 60 rồi bật quạt cho tới khi không còn thấy lửa.

### Con lăn gom khối

`12-san-thi-robot/21-con-lan-gom-khoi` · sân `san-con-lan` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe gom khối: hai con lăn ở mũi.** con quay trên nắp; con lăn hút vật ở mũi.

Hai con lăn bọc mút Ø 3,2 cm trên giá cố định, sát mặt sân, nuốt vật rộng 2 đến 3,5 cm. Con quay giúp xe đi thẳng và quay đúng 90°.

```
khi bắt đầu
    lặp lại 2 lần
        con lăn: hút vật vào
        đi tới 36 cm
        con lăn: đứng yên
        quay phải 90 độ
        đi tới 46 cm
        con lăn: đẩy vật ra
        chờ 1 giây
        đi lùi 46 cm
        quay trái 90 độ
```

Mỗi vòng lặp lấy một khối: con lăn quay vào trong lúc xe chạy tới, đứng yên để giữ khối, quay ra ở kho. Lùi về đường giữa rồi quay lại hướng cũ là sẵn sàng lấy khối kế tiếp.

### Thả hộp cứu thương

`12-san-thi-robot/22-tha-hop-cuu-thuong` · sân `hanh-lang-cuu-thuong` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe cứu thương: máng thả hộp bên phải.** máng thả hộp trên giá phải; con quay trên nắp.

Máng chứa 4 hộp gắn ở giá bên phải, đáy ống cách sân 2 cm nên hộp rơi xuống không nảy. Con quay giữ xe chạy thẳng giữa hành lang.

```
khi bắt đầu
    đi tới 50 cm
    thả 1 hộp cứu thương
    đi tới 52 cm
    lặp lại 3 lần
        đi tới 4 cm
        thả 1 hộp cứu thương
    đi tới 40 cm
```

Dừng giữa ô của bạn A thả 1 hộp. Tới mép ô của bạn B thì lặp 3 lần: nhích 4 cm rồi thả 1 hộp, để ba hộp nằm cạnh nhau.

## Chặng 11 · Luyện đề WRO

### Đưa chậu cây ra nắng

`13-luyen-de-wro/00-tap-1-dua-chau-cay-ra-nang` · sân `wro-tap-chau-cay` · code mẫu đạt **3 sao** · 6 khối

**Xe: Xe mang lồng.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi tới 70 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi lùi 40 cm
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 30 cm
```

Giơ lồng rồi đi 70 cm thì lồng ở ngay trên chậu. Chụp xong thì lùi 40 cm là chậu vào ô nắng. Thả rồi lùi thêm 70 − 40 = 30 cm là về chỗ cũ.

### Bưu kiện đi đường nào?

`13-luyen-de-wro/00-tap-2-buu-kien-di-duong-nao` · sân `wro-tap-buu-kien` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe mang lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy vật trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi tới 70 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    nếu mắt giữa thấy RED thì
        đi tới 40 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 110 cm
    không thì
        đi lùi 40 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 30 cm
```

Phần đầu giống bài trước: giơ lồng, đi 70 cm, chụp. Bưu kiện đã nằm ở chỗ lồng nên cảm biến đọc đúng màu. Đỏ thì đi tiếp 40 cm, xanh dương thì lùi 40 cm, rồi thả và về chỗ xuất phát.

### Chọn quả chín cho siêu thị

`13-luyen-de-wro/2018-e1-chon-qua-chin` · sân `wro-2018-sieu-thi` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe chọn quả: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy quả trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    lặp lại 5 lần
        đi tới 24 cm
        nếu mắt giữa thấy RED thì
            đi tới 9 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 33 cm
            quay phải 180 độ
            đi tới 36 cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi 36 cm
            quay phải 180 độ
        không thì
            đi lùi 24 cm
        quay phải 90 độ
        đi tới 36 cm
        quay trái 90 độ
```

Mỗi vòng lặp xét một chỗ. Quả đỏ thì trùm lồng, kéo xuống siêu thị rồi quay lại lối đi. Không đỏ thì lùi về lối đi. Sau đó sang chỗ kế tiếp.

### Đưa thức ăn về đúng nơi

`13-luyen-de-wro/2018-e2-thuc-an-dung-noi` · sân `wro-2018-thuc-an` · code mẫu đạt **3 sao** · 32 khối

**Xe: Xe phân loại thức ăn: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng, động cơ cổng C. Cảm biến màu nhìn xa đọc màu món ăn. Con quay giúp quay đúng góc.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt hướng = 0
    đặt kệ = -60
    lặp lại 3 lần
        quay tới (kệ)
        đi tới 24 cm
        nếu mắt giữa thấy GREEN thì
            đặt đích = 120
        nếu mắt giữa thấy YELLOW thì
            đặt đích = 180
        nếu mắt giữa thấy BLUE thì
            đặt đích = 240
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 33 cm
        quay tới (đích)
        đi tới 36 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 35,5 cm
        thay đổi kệ thêm 60
    định nghĩa khối quay tới (n)
        quay phải (n - hướng) độ
        đặt hướng = n
```

Biến "kệ" là hướng của món đang lấy, "đích" là hướng của nơi nhận, "hướng" là hướng xe đang nhìn. Khối "quay tới" quay phải n − hướng độ, số âm thì xe quay trái. Đẩy một món tới nơi thì xe đi hụt khoảng nửa cm, nên lúc về chỉ lùi 35,5 để hụt không cộng dồn qua ba món.

### Gieo cây theo dữ liệu đất

`13-luyen-de-wro/2018-j1-gieo-theo-du-lieu-dat` · sân `wro-2018-du-lieu-dat` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe gieo cây: lồng và mắt dò line dưới gầm.** mắt dò line dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Mắt dò line đặt đúng giữa hai bánh, nên xe dừng ở đâu là đọc thẻ ở đó. Cánh tay ở mũi mang lồng, động cơ cổng C.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đặt đất = danh sách trống
    lặp lại 4 lần
        đi tới 17 cm
        thêm độ sáng giữa vào cuối danh sách đất
    với mỗi thẻ trong danh sách đất
        đi tới 35 cm
        nếu (thẻ > 50) thì
            quay trái 90 độ
            đi tới 28 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 28 cm
            quay phải 180 độ
            đi tới 28 cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi 28 cm
            quay trái 90 độ
```

Vòng lặp đầu đọc bốn thẻ và ghi độ sáng vào danh sách "đất". Vòng lặp sau đi qua từng thửa, lấy từng mục trong danh sách theo thứ tự. Mục lớn hơn 50 là đất màu mỡ thì trồng.

### Chở cây con tránh rào

`13-luyen-de-wro/2018-j2-cho-cay-tranh-rao` · sân `wro-2018-nong-trai` · code mẫu đạt **3 sao** · 33 khối

**Xe: Xe chở cây con: lồng và siêu âm bên hông.** siêu âm trên giá trái; con quay trên nắp.

Cảm biến siêu âm gắn bên hông trái nên lồng ở mũi không che mất. Cánh tay ở mũi mang lồng, động cơ cổng C.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    lặp lại 3 lần
        đặt vòng = 0
        nếu (khoảng cách < 40) thì
            đặt vòng = 30
        quay phải 90 độ
        đi tới 28 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 28 cm
        quay trái 90 độ
        đi tới vòng cm
        quay trái 90 độ
        đi tới 45 cm
        quay trái 90 độ
        đi tới vòng cm
        quay phải 90 độ
        đi tới 15 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 15 cm
        quay phải 90 độ
        đi tới vòng cm
        quay trái 90 độ
        đi lùi 45 cm
        quay phải 90 độ
        đi tới (60 - vòng) cm
```

Biến "vòng" là độ lệch sang phải: 30 khi đường thẳng có rào, 0 khi không. Mọi cột dùng chung một chuỗi lệnh. Cuối vòng lặp, xe đi 60 − vòng để tới đúng cột kế tiếp.

### Đón khách áo trắng về nhà

`13-luyen-de-wro/2019-e1-don-khach-ve-nha` · sân `wro-2019-pho-bon-tram` · code mẫu đạt **3 sao** · 34 khối

**Xe: Taxi có lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu trên mũi nhìn chúc xuống, thấy màu áo trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt khách = 0
    đặt trạm = 1
    lặp lại 4 lần
        quay phải 90 độ
        đi tới 40 cm
        quay trái 90 độ
        đi tới 24 cm
        nếu mắt giữa thấy WHITE thì
            đi tới 9 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 33 cm
            quay trái 90 độ
            đi tới (((40 * trạm) + 15) - (15 * khách)) cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi (((40 * trạm) + 15) - (15 * khách)) cm
            quay phải 90 độ
            thay đổi khách thêm 1
        không thì
            đi lùi 24 cm
        thay đổi trạm thêm 1
```

Vòng lặp ghé lần lượt bốn trạm. Khối "nếu" chỉ chở người áo trắng. Biến "trạm" cho biết quãng đường về nhà, biến "khách" chừa chỗ cho người sau.

### Lấy viên pin nào?

`13-luyen-de-wro/2019-e2-lay-vien-pin-nao` · sân `wro-2019-tram-sac` · code mẫu đạt **3 sao** · 19 khối

**Xe: Xe chở pin có lồng.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp rẽ đúng 90° ở từng góc phố.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đi tới 45 cm
    quay phải 90 độ
    đi tới 45 cm
    quay trái 90 độ
    đi tới 28 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi tới 107 cm
    quay trái 90 độ
    đi tới 28 cm
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 28 cm
    quay trái 90 độ
    đi tới 135 cm
    quay phải 90 độ
    đi tới 45 cm
    quay trái 90 độ
    đi tới 45 cm
```

Xe lấy pin B vì nó nằm sẵn trên đường tới trạm sạc. Lúc về, xe đi lại đúng các đoạn phố đó theo thứ tự ngược.

### Thu bóng đèn cũ

`13-luyen-de-wro/2019-j1-thu-bong-den-cu` · sân `wro-2019-ngoi-nha-bon-phong` · code mẫu đạt **3 sao** · 42 khối

**Xe: Xe thu gom có lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu trên mũi nhìn chúc xuống sàn phòng: thấy đen là có bóng đèn cũ.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đặt bên = 1
    lặp lại 2 lần
        quay phải (90 * bên) độ
        đi tới 55 cm
        quay trái (90 * bên) độ
        đi tới 27 cm
        nếu mắt giữa thấy BLACK thì
            đi tới 6 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 33 cm
        không thì
            đi lùi 27 cm
            quay phải 180 độ
            đi tới 33 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 33 cm
            quay phải 180 độ
        quay trái (90 * bên) độ
        đi tới 55 cm
        quay phải (90 * bên) độ
        đi tới (34 + (6 * bên)) cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi (34 + (6 * bên)) cm
        đặt bên = (-1 * bên)
```

Mỗi vòng lặp lo một bên nhà. Phòng trên không có bóng thì xe sang thẳng phòng dưới mà không hỏi lại. Biến "bên" đổi dấu để quay ngược chiều ở bên kia.

### Lắp đèn thông minh

`13-luyen-de-wro/2019-j2-lap-den-thong-minh` · sân `wro-2019-lap-den` · code mẫu đạt **3 sao** · 54 khối

**Xe: Xe lắp đèn: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu trên mũi nhìn chúc xuống nên thấy màu đèn trước khi lồng trùm lên.

```
khi bắt đầu
    đặt X = danh sách trống
    thêm -70 vào cuối danh sách X
    thêm -20 vào cuối danh sách X
    thêm 25 vào cuối danh sách X
    thêm 75 vào cuối danh sách X
    đặt Y = danh sách trống
    thêm 55 vào cuối danh sách Y
    thêm 80 vào cuối danh sách Y
    thêm 60 vào cuối danh sách Y
    thêm 40 vào cuối danh sách Y
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt đang ở = 0
    đặt ngăn = -40
    lặp lại 3 lần
        tới x (ngăn)
        quay phải 180 độ
        đi tới 24 cm
        nếu mắt giữa thấy RED thì
            đặt phòng = 0
        không thì
            nếu mắt giữa thấy YELLOW thì
                đặt phòng = 1
            không thì
                nếu mắt giữa thấy GREEN thì
                    đặt phòng = 2
                không thì
                    đặt phòng = 3
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 33 cm
        quay phải 180 độ
        tới x (mục số phòng của danh sách X)
        đi tới (mục số phòng của danh sách Y - 17) cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi (mục số phòng của danh sách Y - 17) cm
        thay đổi ngăn thêm 40
    định nghĩa khối tới x (a)
        quay phải 90 độ
        đi tới (a - đang ở) cm
        quay trái 90 độ
        đặt đang ở = a
```

Hai danh sách X, Y là bảng địa chỉ của bốn phòng. Màu đèn đổi thành số phòng, số phòng tra ra tọa độ. Khối "tới x" đi một đoạn bằng x mới trừ x cũ.

### Đẩy cây đổ khỏi phố

`13-luyen-de-wro/2020-e1-day-cay-do` · sân `wro-2020-cay-do` · code mẫu đạt **3 sao** · 25 khối

**Xe: Xe dọn cây có laze bên trái.** laze trên giá trái; con quay trên nắp.

Laze gắn ở giá bên trái, nhìn vuông góc với đường chạy nên thấy rõ hai đầu thân cây. Mũi xe phẳng để đẩy. Con quay giữ xe chạy thẳng và quay đúng 90°.

```
khi bắt đầu
    đặt tốc độ 40 %
    đi tới mãi
    chờ đến khi (khoảng cách < 45)
    đặt đầu = số vòng bánh trái đã lăn
    chờ đến khi (khoảng cách > 45)
    đặt cuối = số vòng bánh trái đã lăn
    dừng lại
    đi lùi ((20 * (số vòng bánh trái đã lăn - ((đầu + cuối) / 2))) - 6) cm
    quay trái 90 độ
    đi tới 54 cm
    đi lùi 54 cm
```

Xe chạy ngang qua thân cây và ghi số vòng bánh ở hai đầu cây. Trung bình cộng của hai số là điểm giữa. Xe lùi về đúng điểm đó, quay trái, đẩy cây qua phố rồi lùi về.

### Giao hàng cứu trợ

`13-luyen-de-wro/2020-e2-giao-hang-cuu-tro` · sân `wro-2020-cuu-tro` · code mẫu đạt **3 sao** · 50 khối

**Xe: Xe giao hàng: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa trên mũi nhìn chúc xuống nên thấy món hàng trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt x = -60
    đặt cột = -60
    đặt bệnh viện = -60
    đặt trường học = -10
    đặt nhà ở = 40
    lặp lại 4 lần
        tới (cột)
        đi tới 24 cm
        đặt đích = 999
        nếu mắt giữa thấy RED thì
            đặt đích = bệnh viện
            thay đổi bệnh viện thêm 20
        nếu mắt giữa thấy BLUE thì
            đặt đích = trường học
            thay đổi trường học thêm 20
        nếu mắt giữa thấy YELLOW thì
            đặt đích = nhà ở
            thay đổi nhà ở thêm 20
        nếu (đích < 999) thì
            đi tới 9 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 33 cm
            tới (đích)
            quay phải 180 độ
            đi tới 33 cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi 33 cm
            quay phải 180 độ
        không thì
            đi lùi 24 cm
        thay đổi cột thêm 40
    định nghĩa khối tới (n)
        quay phải 90 độ
        đi tới (n - x) cm
        quay trái 90 độ
        đặt x = n
```

Biến "x" là chỗ xe đang đứng, "cột" là món đang xét. Mỗi khu có một biến giữ tọa độ chỗ trống kế tiếp. Biến "đích" bằng 999 nghĩa là không giao món này.

### Đọc mã phố, dọn tuyết và rải sỏi

`13-luyen-de-wro/2020-j1-doc-ma-don-tuyet` · sân `wro-2020-ma-pho` · code mẫu đạt **3 sao** · 25 khối

**Xe: Xe ủi tuyết có cảm biến màu dưới mũi.** mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Mũi xe phẳng để đẩy tuyết và sỏi. Cảm biến màu dưới mũi nhìn xuống đọc hai ô gạch mã. Con quay giữ xe đi thẳng và quay đúng 90°.

```
khi bắt đầu
    đặt tốc độ 60 %
    lặp lại 4 lần
        đặt mã = 0
        lặp lại 2 lần
            đi tới 10 cm
            đặt mã = (2 * mã)
            nếu (độ sáng giữa > 50) thì
                thay đổi mã thêm 1
        đi tới 20 cm
        nếu (mã = 0) thì
            đặt mã = 4
        quay trái 90 độ
        đi tới (22 * mã) cm
        đi lùi (22 * mã) cm
        quay phải 90 độ
```

Vòng lặp trong đọc hai ô gạch thành số từ 0 đến 3. Mã 0 đổi thành 4 vì kho tuyết ở sau đoạn 3. Quãng đẩy luôn là 22 × mã.

### Kéo xe mắc kẹt trong tuyết

`13-luyen-de-wro/2020-j2-keo-xe-mac-ket` · sân `wro-2020-xe-mac-ket` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe cứu hộ: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U để kéo xe, động cơ cổng C. Cảm biến màu nhìn xa trên mũi nhìn chúc xuống mặt đường phía trước để tìm xe đỏ.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    lặp lại 3 lần
        đặt bước = 0
        lặp đến khi mắt giữa thấy RED
            đi tới 20 cm
            thay đổi bước thêm 1
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi (9 + (20 * bước)) cm
        quay phải 180 độ
        đi tới 16 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 16 cm
        quay trái 90 độ
        đi tới 40 cm
        quay trái 90 độ
```

Biến "bước" đếm số lần đi 20 cm cho tới khi thấy xe đỏ. Lúc kéo về, robot lùi đúng 20 × bước + 9 nên luôn về lại làn xe. Ba phố dùng chung một vòng lặp.

### Gỡ bóng đèn hỏng

`13-luyen-de-wro/2021-e1-go-bong-den-hong` · sân `wro-2021-day-den` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe thợ điện: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn chúc xuống nên thấy bóng đèn trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    lặp lại 6 lần
        đi tới 24 cm
        nếu mắt giữa thấy RED thì
            đi tới 9 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 33 cm
            quay phải 180 độ
            đi tới 20 cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi 20 cm
            quay phải 180 độ
        không thì
            đi lùi 24 cm
        quay phải 90 độ
        đi tới 25 cm
        quay trái 90 độ
```

Mỗi vòng lặp kiểm tra một ổ đèn. Thấy đỏ thì kéo bóng về khu tái chế, không thấy đỏ thì lùi về. Cả hai nhánh đều kết thúc ở lối giữa, mặt nhìn lên, nên lệnh sang ổ kế tiếp dùng chung.

### Lắp pin mặt trời đúng hướng nắng

`13-luyen-de-wro/2021-e2-lap-pin-mat-troi` · sân `wro-2021-huong-nang` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe lắp pin: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn vào chỗ trước mũi để tìm mặt trời. Con quay giúp quay đúng từng nấc 45°.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đặt n = 0
    lặp đến khi mắt giữa thấy YELLOW
        quay phải 45 độ
        thay đổi n thêm 1
    quay trái (90 + (45 * n)) độ
    đi tới 19 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi tới 71 cm
    quay phải (90 + (45 * n)) độ
    đi tới 20 cm
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 20 cm
```

Vòng lặp đến khi quay từng nấc 45° và đếm vào biến n. Xe quay về phía nhà, đẩy tấm pin tới tâm nhà, rồi quay phải 90 + 45 × n để nhìn đúng hướng nắng và đẩy tấm pin ra ô mái.

### Xếp xe vào bãi cùng màu

`13-luyen-de-wro/2021-j1-xep-xe-vao-bai` · sân `wro-2021-bai-do` · code mẫu đạt **3 sao** · 43 khối

**Xe: Xe kéo ô tô: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn chúc xuống nên thấy màu ô tô trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đặt i = 0
    đặt đỏ = 45
    đặt lá = 45
    đặt dương = 45
    lặp lại 6 lần
        đi tới (20 + (16 * i)) cm
        nếu mắt giữa thấy RED thì
            đặt góc = 90
            đặt xa = đỏ
            thay đổi đỏ thêm -16
        không thì
            nếu mắt giữa thấy GREEN thì
                đặt góc = 180
                đặt xa = lá
                thay đổi lá thêm -16
            không thì
                đặt góc = 270
                đặt xa = dương
                thay đổi dương thêm -16
        đi tới 7 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi (27 + (16 * i)) cm
        quay phải góc độ
        đi tới xa cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi xa cm
        quay trái góc độ
        thay đổi i thêm 1
```

Biến i là thứ tự ô tô trong hàng. Mỗi nhánh nếu ghi góc quay và quãng đường tới chỗ trống của bãi cùng màu, rồi bớt 16 cm cho xe sau. Phần lái xe dùng chung cho cả ba màu.

### Giao pin cho xe điện trước

`13-luyen-de-wro/2021-j2-giao-pin-xe-dien` · sân `wro-2021-tram-sac` · code mẫu đạt **3 sao** · 52 khối

**Xe: Xe giao pin: lồng và mắt màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu gắn dưới gầm, ngay giữa hai bánh, đọc thẻ màu trên lối đi.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt xe = danh sách trống
    lặp lại 6 lần
        đi tới 25 cm
        nếu mắt giữa thấy GREEN thì
            thêm 2 vào cuối danh sách xe
        không thì
            nếu mắt giữa thấy BLUE thì
                thêm 1 vào cuối danh sách xe
            không thì
                thêm 0 vào cuối danh sách xe
    đặt ô = 5
    đặt pin = 1
    đặt mức = 2
    lặp lại 2 lần
        đặt i = 0
        lặp lại 6 lần
            nếu (mục số i của danh sách xe = mức) và (pin < 4) thì
                giao pin (i)
            thay đổi i thêm 1
        thay đổi mức thêm -1
    định nghĩa khối tới cột (n)
        đi tới (25 * (n - ô)) cm
        đặt ô = n
    định nghĩa khối giao pin (xe nào)
        tới cột (pin)
        quay phải 90 độ
        đi tới 23 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 23 cm
        quay trái 90 độ
        tới cột (xe nào)
        quay trái 90 độ
        đi tới 17 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 17 cm
        quay phải 90 độ
        thay đổi pin thêm 1
```

Lượt đầu ghi sáu con số vào danh sách "xe". Sau đó biến "mức" bằng 2 rồi 1: dò danh sách, xe nào đúng mức và còn pin thì gọi khối "giao pin". Khối "tới cột" chạy 25 × (n − ô) cm, số âm thì lùi.

### Đưa bọ rùa ra bãi cỏ

`13-luyen-de-wro/2022-e1-dua-bo-rua-ra-co` · sân `wro-2022-vuon-bo-rua` · code mẫu đạt **3 sao** · 5 khối

**Xe: Xe làm vườn mũi phẳng.** con quay trên nắp.

Bài này chỉ cần thanh ngang ở mũi để đẩy. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    đặt tốc độ 50 %
    lặp lại 4 lần
        đi tới 65 cm
        đi lùi 5 cm
        quay phải 90 độ
```

Đi 65 cm để đẩy bọ rùa qua hẳn mép lối đi, lùi 5 cm để trục bánh về đúng góc vuông, rồi quay sang cạnh kế tiếp.

### Chỉ cắt cỏ cao

`13-luyen-de-wro/2022-e2-chi-cat-co-cao` · sân `wro-2022-bai-co-cao` · code mẫu đạt **3 sao** · 10 khối

**Xe: Xe cắt cỏ có lưỡi nâng hạ.** siêu âm trên giá mũi; con quay trên nắp.

Thanh trượt ở mũi mang một đầu thép làm lưỡi cắt, động cơ C đưa lên xuống. Siêu âm gắn cao 10,6 cm nên chỉ thấy cỏ cao. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 500 độ, tốc độ 60 %
    lặp lại 5 lần
        nếu (khoảng cách < 40) thì
            đi tới 27 cm
            đi lùi 27 cm
        quay phải 90 độ
        đi tới 30 cm
        quay trái 90 độ
```

Đặt lưỡi cắt một lần ở đầu chương trình. Trước mỗi luống, khối "nếu" hỏi siêu âm: gần thì là cỏ cao, đi tới cắt rồi lùi về. Xa thì là hoa, bỏ qua.

### Chở cỏ dại, tiết kiệm pin

`13-luyen-de-wro/2022-e3-cho-co-dai-tiet-kiem-pin` · sân `wro-2022-vuon-rau` · code mẫu đạt **3 sao** · 26 khối

**Xe: Xe chở cỏ có lồng trên cánh tay.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp quay đúng 90° và 180°.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt x = -60
    chở (-90; -60)
    chở (-30; 81)
    chở (30; 93)
    định nghĩa khối chở (cỏ, thùng)
        tới (cỏ)
        đi tới 19 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 19 cm
        tới (thùng)
        quay phải 180 độ
        đi tới 19 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 19 cm
        quay phải 180 độ
    định nghĩa khối tới (nơi)
        quay phải 90 độ
        đi tới (nơi - x) cm
        quay trái 90 độ
        đặt x = nơi
```

Khối "chở" nhận hai số: cột có cỏ và cột có thùng. Muốn thử phương án khác chỉ cần đổi thứ tự và các con số ở ba lần gọi. Hai cây vào thùng xa thả ở 81 và 93 để không đụng nhau.

### Bật ba trạm bơm nước

`13-luyen-de-wro/2022-e4-bat-ba-tram-bom` · sân `wro-2022-tram-bom` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe thợ bơm có đầu đẩy nâng hạ.** con quay trên nắp.

Thanh trượt ở mũi mang đầu đẩy bằng thép, động cơ C đưa lên xuống nên chọn được độ cao đẩy. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    lặp lại 3 lần
        đi tới 28 cm
        đi lùi 28 cm
        quay phải 90 độ
        đi tới 40 cm
        quay trái 90 độ
```

Đầu đẩy lên cao nhất một lần ở đầu chương trình. Mỗi vòng lặp đẩy đổ một trụ rồi sang trụ bên cạnh.

### Đánh dấu người bị nạn lên bản đồ

`13-luyen-de-wro/2022-j1-danh-dau-nguoi-len-ban-do` · sân `wro-2022-ban-do-cuu-nan` · code mẫu đạt **3 sao** · 37 khối

**Xe: Xe trinh sát có siêu âm bên trái và lồng.** siêu âm trên giá trái; con quay trên nắp.

Siêu âm gắn bên trái nhìn vào phòng khi xe chạy dọc hành lang. Cánh tay ở mũi mang lồng để kéo thẻ. Con quay giữ hướng.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt x = 0
    đặt người = danh sách trống
    lặp lại 4 lần
        nếu (khoảng cách < 45) thì
            thêm x vào cuối danh sách người
        tới ((x + 40))
    đặt thẻ = 90
    với mỗi p trong danh sách người
        tới (thẻ)
        quay phải 90 độ
        đi tới 33 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 33 cm
        quay trái 90 độ
        tới ((p / 2))
        quay phải 90 độ
        đi tới 33 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 33 cm
        quay trái 90 độ
        thay đổi thẻ thêm 25
    định nghĩa khối tới (nơi)
        đi tới (nơi - x) cm
        đặt x = nơi
```

Phần một đi qua bốn phòng và ghi x của phòng có người vào danh sách. Phần hai lấy từng mục p ra, kéo một thẻ tới ô p : 2 trên bản đồ. Biến "thẻ" tăng 25 để lần sau lấy thẻ thứ hai.

### Dập lửa đúng phòng

`13-luyen-de-wro/2022-j2-dap-lua-dung-phong` · sân `wro-2022-dap-lua` · code mẫu đạt **3 sao** · 27 khối

**Xe: Xe chữa cháy: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng để kéo bình nước, động cơ cổng C. Cảm biến màu nhìn xa trên mũi phân biệt lửa đỏ với người áo vàng. Con quay giúp quay đúng 90° và 180°.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt đã dập = 0
    lặp đến khi (đã dập = 2)
        đi tới 26 cm
        đặt cháy = 0
        nếu mắt giữa thấy RED thì
            đặt cháy = 1
        đi lùi 26 cm
        nếu (cháy = 1) thì
            quay phải 180 độ
            đi tới 19 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi lùi 19 cm
            quay phải 180 độ
            đi tới 18 cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi 18 cm
            thay đổi đã dập thêm 1
        quay phải 90 độ
        đi tới 40 cm
        quay trái 90 độ
```

Mỗi vòng lặp xem một phòng. Biến "cháy" nhớ màu vừa nhìn thấy, biến "đã dập" đếm số đám cháy đã xử lí. Đếm đủ hai thì vòng lặp dừng.

### Dò cá voi bằng tiếng vọng

`13-luyen-de-wro/2023-e1-do-ca-voi` · sân `wro-2023-vinh-ca-voi` · code mẫu đạt **3 sao** · 19 khối

**Xe: Xe dò cá voi: siêu âm bên hông và lồng.** siêu âm trên giá trái; con quay trên nắp.

Cảm biến siêu âm bắt ở giá bên trái, nhìn ngang ra hông xe nên quét được các vòng tròn khi xe chạy dọc lối đi. Cánh tay ở mũi mang lồng, động cơ cổng C.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đặt n = 0
    lặp đến khi (khoảng cách < 45)
        đi tới 35 cm
        thay đổi n thêm 1
    quay trái 90 độ
    đi tới 20 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi lùi 20 cm
    quay trái 90 độ
    đi tới (20 + (35 * n)) cm
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 20 cm
```

Vòng lặp đi từng đoạn 35 cm tới khi siêu âm thấy vật gần hơn 45 cm, biến n đếm số đoạn. Xe quay trái, hạ lồng trùm cá voi, kéo về lối đi, rồi dùng n để tính quãng đường về vùng ngắm.

### Nhấc rác khỏi hầm tàu

`13-luyen-de-wro/2023-e2-nhac-rac-khoi-ham-tau` · sân `wro-2023-cang-tai-che` · code mẫu đạt **3 sao** · 26 khối

**Xe: Xe cẩu rác có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt tốc độ 60 %
    lặp lại 2 lần
        lấy rác
        quay phải 90 độ
        đi tới 30 cm
        quay phải 90 độ
        đi tới 45 cm
        quay phải 90 độ
        đặt rác
        quay phải 90 độ
        đi tới 45 cm
        quay phải 90 độ
        đi tới 30 cm
        quay trái 90 độ
    định nghĩa khối lấy rác
        đi tới 30 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
    định nghĩa khối đặt rác
        đi tới 15 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 15 cm
```

Hai khối tự tạo lo việc lấy và đặt. Vòng lặp lo đường đi: vòng sang phải, xuống dưới, vào khu tái chế, rồi đi lên tới cột tàu kế tiếp. Mỗi lượt kết thúc ở chỗ cách chỗ đầu đúng 60 cm nên lặp lại được.

### Kéo cáp quang dưới biển

`13-luyen-de-wro/2023-j1-keo-cap-quang` · sân `wro-2023-cap-quang` · code mẫu đạt **3 sao** · 37 khối

**Xe: Xe kéo cáp: lồng và cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 4 cm); con quay trên nắp.

Cảm biến màu ở dưới gầm nhìn xuống lối đi để đọc biển. Cánh tay ở mũi mang lồng, động cơ cổng C, để kéo cuộn cáp và máy chủ.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt i = 0
    lặp lại 4 lần
        thay đổi i thêm 1
        đi tới 32 cm
        nếu mắt giữa thấy YELLOW thì
            đặt cáp = i
        nếu mắt giữa thấy BLUE thì
            đặt máy = i
    đi lùi 128 cm
    chở (-90; cáp)
    chở (90; máy)
    định nghĩa khối chở (góc, trạm)
        quay phải góc độ
        đi tới 23 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 23 cm
        quay trái góc độ
        đi tới (32 * trạm) cm
        quay trái 90 độ
        đi tới 28 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 28 cm
        quay phải 90 độ
        đi lùi (32 * trạm) cm
```

Phần đầu đi qua bốn biển và nhớ số trạm vào "cáp" và "máy". Khối "chở" nhận góc quay về phía kho và số trạm, tự lấy hàng, đưa tới trạm rồi trở về chỗ xuất phát.

### Xoay giàn pin đón nắng

`13-luyen-de-wro/2023-j2-xoay-gian-pin` · sân `wro-2023-gian-pin` · code mẫu đạt **3 sao** · 13 khối

**Xe: Xe đẩy cần mũi phẳng.** con quay trên nắp.

Mũi xe phẳng đẩy vào cần cam của giàn pin. Con quay giữ cho xe đi thẳng và quay đúng 90°.

```
khi bắt đầu
    đặt tốc độ 40 %
    đặt r = 8
    lặp lại 3 lần
        đi tới (26 + r) cm
        đi lùi (26 + r) cm
        quay phải 90 độ
        đi tới 50 cm
        quay trái 90 độ
        thay đổi r thêm 4
```

Biến r là khoảng cách từ trục tới mép mũi xe, cũng là đoạn phải đẩy. Mỗi giàn xa thêm 4 cm nên cuối vòng lặp r tăng 4.

### Thu hoạch cà chua

`13-luyen-de-wro/2024-e1-thu-hoach-ca-chua` · sân `wro-2024-vuon-ca-chua` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe hái cà chua: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu ở mũi nhìn chúc xuống, thấy quả trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    lặp lại 4 lần
        đi tới 19 cm
        nếu mắt giữa thấy RED thì
            đặt xa = 21
        không thì
            đặt xa = 53
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 28 cm
        quay phải 180 độ
        đi tới xa cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi xa cm
        quay trái 90 độ
        đi tới 40 cm
        quay trái 90 độ
```

Mỗi vòng lặp xử lí một cột. Khối "nếu" chỉ chọn giá trị của biến "xa" (21 hoặc 53), các lệnh đi, thả, lùi về dùng chung.

### Tưới rau, xới đất

`13-luyen-de-wro/2024-e2-tuoi-rau-khat-nuoc` · sân `wro-2024-luong-rau` · code mẫu đạt **3 sao** · 22 khối

**Xe: Xe tưới rau: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U để kéo giọt nước, động cơ cổng C. Cảm biến màu nhìn xa phân biệt cây rau với cục đất. Mũi xe phẳng để đẩy đất.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    lặp lại 5 lần
        đi tới 30 cm
        nếu mắt giữa thấy GREEN thì
            tưới
        không thì
            xới
        quay phải 90 độ
        đi tới 34 cm
        quay trái 90 độ
    định nghĩa khối tưới
        đi lùi 30 cm
        quay phải 180 độ
        đi tới 23 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 23 cm
        quay phải 180 độ
        đi tới 26 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 26 cm
    định nghĩa khối xới
        đi tới 25 cm
        đi lùi 55 cm
```

Khối "tưới" quay ra sau lấy giọt nước rồi đặt trước cây. Khối "xới" chỉ đẩy tới rồi lùi. Cả hai kết thúc ở lối đi nên chương trình chính dùng chung lệnh sang cột.

### Dựng hai công viên mới

`13-luyen-de-wro/2024-j1-hai-cong-vien-moi` · sân `wro-2024-hai-cong-vien` · code mẫu đạt **3 sao** · 46 khối

**Xe: Xe dựng công viên: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa phân biệt hồ với cây. Con quay giúp bốn lần quay 90° khép đúng một vòng.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt ô hồ = danh sách trống
    thêm 1 vào cuối danh sách ô hồ
    thêm 4 vào cuối danh sách ô hồ
    đặt ô cây = danh sách trống
    thêm 0 vào cuối danh sách ô cây
    thêm 2 vào cuối danh sách ô cây
    thêm 3 vào cuối danh sách ô cây
    thêm 5 vào cuối danh sách ô cây
    đặt cột = 0
    đặt số hồ = 0
    đặt số cây = 0
    lặp lại 6 lần
        đi tới 16 cm
        nếu mắt giữa thấy BLUE thì
            đặt chỗ = mục số số hồ của danh sách ô hồ
            thay đổi số hồ thêm 1
        không thì
            đặt chỗ = mục số số cây của danh sách ô cây
            thay đổi số cây thêm 1
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 25 cm
        quay phải 90 độ
        đi tới (30 * (chỗ - cột)) cm
        quay phải 90 độ
        đi tới 25 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 25 cm
        thay đổi cột thêm 1
        quay phải 90 độ
        đi tới (30 * (chỗ - cột)) cm
        quay phải 90 độ
```

Hai danh sách ghi các ô dành cho hồ và cho cây. Hai biến đếm cho biết lấy mục thứ mấy, nên hai vật cùng loại không bao giờ vào chung một ô.

### Phủ xanh khu nhà

`13-luyen-de-wro/2024-j2-phu-xanh-khu-nha` · sân `wro-2024-khu-nha` · code mẫu đạt **3 sao** · 17 khối

**Xe: Xe đẩy chậu cây mũi phẳng.** con quay trên nắp.

Không cần cánh tay, chỉ dùng thanh ngang ở mũi để đẩy chậu và đẩy cửa. Con quay giữ cho xe đi thẳng, đẩy đúng giữa vật.

```
khi bắt đầu
    đặt tốc độ 60 %
    giao cây (40)
    giao cây (60)
    giao cây (89)
    quay phải 90 độ
    đi tới 13 cm
    quay trái 90 độ
    đi tới 91 cm
    quay trái 90 độ
    đi tới 31 cm
    định nghĩa khối giao cây (quãng)
        đi tới quãng cm
        đi lùi quãng cm
        quay phải 90 độ
        đi tới 45 cm
        quay trái 90 độ
```

Khối "giao cây" nhận quãng đường làm tham số, gọi ba lần với ba con số. Giao xong cả ba chậu, xe mới vòng sang phải đẩy cửa trượt đóng lại.

### Đưa vệ tinh lên quỹ đạo

`13-luyen-de-wro/2025-e1-ve-tinh-len-quy-dao` · sân `wro-2025-quy-dao` · code mẫu đạt **3 sao** · 35 khối

**Xe: Xe phóng vệ tinh: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy vệ tinh trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    lặp lại 5 lần
        đi tới 14 cm
        đặt bậc = 0
        nếu mắt giữa thấy RED thì
            đặt bậc = 1
        nếu mắt giữa thấy YELLOW thì
            đặt bậc = 2
        nếu mắt giữa thấy GREEN thì
            đặt bậc = 3
        nếu mắt giữa thấy BLUE thì
            đặt bậc = 4
        đặt đẩy = (22 * bậc)
        nếu (bậc > 0) thì
            đi tới 9 cm
            quay động cơ C tới 0 độ, tốc độ 50 %
            đi tới đẩy cm
            quay động cơ C tới 80 độ, tốc độ 50 %
            đi lùi đẩy cm
            đi lùi 9 cm
        đi lùi 14 cm
        quay phải 90 độ
        đi tới 25 cm
        quay trái 90 độ
```

Biến "bậc" là số thứ tự quỹ đạo, bằng 0 khi chỗ đỗ trống. Quãng đẩy tính bằng 22 × bậc. Lùi đúng quãng vừa đẩy thì xe về lại hàng.

### Dọn rác vũ trụ

`13-luyen-de-wro/2025-e2-don-rac-vu-tru` · sân `wro-2025-rac-vu-tru` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe dọn rác có lồng trên cánh tay.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp quay đúng hướng của từng mảnh rác.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    lấy rác (40; 70)
    lấy rác (120; 55)
    lấy rác (-90; 80)
    định nghĩa khối lấy rác (góc, xa)
        quay phải góc độ
        đi tới (xa - 17) cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi (xa - 21) cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 4 cm
        quay trái góc độ
```

Khối "lấy rác" nhận góc và khoảng cách. Góc −90 nghĩa là quay trái 90°. Sau mỗi lần gọi, xe về giữa trạm và nhìn lại hướng ban đầu.

### Đưa mẫu đá Sao Hỏa về phòng thí nghiệm

`13-luyen-de-wro/2025-j1-mau-da-sao-hoa` · sân `wro-2025-phong-thi-nghiem` · code mẫu đạt **3 sao** · 65 khối

**Xe: Xe lấy mẫu: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy mẫu đá trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt x = -30
    đặt bên = 1
    lặp lại 3 lần
        lặp lại 2 lần
            đi tới 14 cm
            đặt ngang = 0
            nếu mắt giữa thấy RED thì
                đặt ngang = -1
                đặt dọc = 1
            nếu mắt giữa thấy YELLOW thì
                đặt ngang = 1
                đặt dọc = 1
            nếu mắt giữa thấy GREEN thì
                đặt ngang = -1
                đặt dọc = -1
            nếu mắt giữa thấy BLUE thì
                đặt ngang = 1
                đặt dọc = -1
            nếu (ngang = 0) thì
                đi lùi 14 cm
            không thì
                đi tới 10 cm
                quay động cơ C tới 0 độ, tốc độ 50 %
                đi lùi 24 cm
                giao mẫu
            quay phải 180 độ
            đặt bên = (-1 * bên)
        quay phải 90 độ
        đi tới 30 cm
        quay trái 90 độ
        thay đổi x thêm 30
    định nghĩa khối giao mẫu ()
        quay phải (90 * bên) độ
        đi tới ((75 * ngang) - x) cm
        quay trái (90 * dọc) độ
        đi tới 23 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 23 cm
        quay phải (90 * dọc) độ
        đi lùi ((75 * ngang) - x) cm
        quay trái (90 * bên) độ
```

Màu đổi thành hai số "ngang" và "dọc". Khối "giao mẫu" dùng hai số đó để tính quãng đường và chiều quay, rồi quay về chỗ cũ. Biến "bên" cho biết xe đang nhìn lên hay nhìn xuống.

### Chở nước cho nhà kính Sao Hỏa

`13-luyen-de-wro/2025-j2-cho-nuoc-sao-hoa` · sân `wro-2025-tram-nuoc` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe chở nước: nam châm điện và siêu âm.** siêu âm trên giá mũi; con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Siêu âm ở phía trên nhìn thấy thùng nước dưới chân tháp.

```
khi bắt đầu
    quay động cơ C tới 590 độ, tốc độ 60 %
    đặt tốc độ 60 %
    lặp lại 2 lần
        quay phải 90 độ
        đặt xa = khoảng cách
        đi tới xa cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 590 độ, tốc độ 60 %
        đi lùi xa cm
        quay phải 90 độ
        đi tới 30 cm
        quay động cơ C tới 370 độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 590 độ, tốc độ 60 %
        đi lùi 30 cm
```

Mỗi vòng lặp chở một thùng: quay về phía tháp, đo và cất vào biến "xa", tới lấy, lùi đúng "xa", quay về phía bể, đặt. Hai vòng lặp quay đủ 360°.

### Nối dây loa cho sân khấu

`13-luyen-de-wro/2026-e1-noi-day-loa` · sân `wro-2026-san-khau` · code mẫu đạt **3 sao** · 26 khối

**Xe: Xe kéo dây có lồng trên cánh tay.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    đặt bên = 1
    lặp lại 2 lần
        quay phải (90 * bên) độ
        đi tới 53 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 18 cm
        quay trái (90 * bên) độ
        đi tới 68 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 68 cm
        quay trái (90 * bên) độ
        đi tới 35 cm
        quay phải (90 * bên) độ
        đặt bên = (-1 * bên)
```

Vòng lặp chạy hai lần, mỗi lần một bên. Biến "bên" bằng 1 rồi −1 làm mọi góc quay đổi chiều, còn quãng đường giữ nguyên.

### Xếp nốt nhạc lên khuông

`13-luyen-de-wro/2026-e2-xep-not-nhac` · sân `wro-2026-khuong-nhac` · code mẫu đạt **3 sao** · 38 khối

**Xe: Xe xếp nốt nhạc: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa nằm trên mũi, nhìn chúc xuống nên thấy nốt nhạc trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt ô = 0
    đặt cột = 0
    lặp lại 4 lần
        tới cột (cột)
        đi tới 24 cm
        nếu mắt giữa thấy RED thì
            đặt đích = 0
        không thì
            nếu mắt giữa thấy YELLOW thì
                đặt đích = 1
            không thì
                nếu mắt giữa thấy GREEN thì
                    đặt đích = 2
                không thì
                    đặt đích = 3
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 33 cm
        tới cột (đích)
        quay phải 180 độ
        đi tới 36 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 36 cm
        quay phải 180 độ
        thay đổi cột thêm 1
    định nghĩa khối tới cột (n)
        quay phải 90 độ
        đi tới (40 * (n - ô)) cm
        quay trái 90 độ
        đặt ô = n
```

Biến "cột" là nốt đang lấy, "đích" là cột có màu đó, "ô" là cột xe đang đứng. Khối "tới cột" tính quãng đường bằng 40 × (n − ô), số âm thì xe lùi.

### Dựng lại ba tháp cổ

`13-luyen-de-wro/2026-j1-dung-lai-thap-co` · sân `wro-2026-thap-co` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe dựng tháp có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 60° và 180°.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt i = 1
    lặp lại 3 lần
        quay phải 60 độ
        đi tới 30 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
        quay phải 180 độ
        đi tới 30 cm
        quay động cơ C tới (360 + (60 * i)) độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
        thay đổi i thêm 1
```

Mỗi vòng lặp dựng một tháp: quay 60° tới đỉnh, lấy, quay nửa vòng tới đế, đặt. Biến i là số tháp, cũng là số bậc của đế, nên góc đặt là 360 + 60 × i.

### Quét đường lát gạch cổ

`13-luyen-de-wro/2026-j2-quet-duong-lat-gach` · sân `wro-2026-duong-gach` · code mẫu đạt **3 sao** · 7 khối

**Xe: Xe quét mũi phẳng.** con quay trên nắp.

Không cần cánh tay hay cảm biến khoảng cách, chỉ dùng thanh ngang ở mũi để đẩy đất. Con quay giữ cho các làn song song.

```
khi bắt đầu
    đặt tốc độ 60 %
    lặp lại 5 lần
        đi tới 72 cm
        đi lùi 72 cm
        quay phải 90 độ
        đi tới 9,5 cm
        quay trái 90 độ
```

Mỗi vòng lặp quét một làn rồi dịch sang phải 9,5 cm. Năm làn phủ hết 48 cm bề rộng đường.

## Chặng 12 · Luyện thi Sáng tạo Robotics

### Hành khách bí ẩn

`14-sang-tao-robotics/01-hanh-khach-bi-an` · sân `str-ga-trung-tam` · code mẫu đạt **3 sao** · 45 khối

**Xe: Xe đón khách: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn chúc xuống, thấy màu trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đi tới 21 cm
    nếu mắt giữa thấy RED thì
        đặt cần = 0
    không thì
        nếu mắt giữa thấy GREEN thì
            đặt cần = 1
        không thì
            nếu mắt giữa thấy BLUE thì
                đặt cần = 2
            không thì
                đặt cần = 3
    đi lùi 21 cm
    đặt thấy = -1
    đặt trạm = 0
    lặp đến khi (thấy = cần)
        quay phải 90 độ
        đi tới 36 cm
        quay trái 90 độ
        thay đổi trạm thêm 1
        đi tới 21 cm
        nếu mắt giữa thấy RED thì
            đặt thấy = 0
        không thì
            nếu mắt giữa thấy GREEN thì
                đặt thấy = 1
            không thì
                nếu mắt giữa thấy BLUE thì
                    đặt thấy = 2
                không thì
                    đặt thấy = 3
        đi lùi 21 cm
    đi tới 28 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi lùi 28 cm
    quay trái 90 độ
    đi tới (36 * trạm) cm
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 17 cm
```

Biến "cần" giữ màu của thẻ. Vòng lặp đi từng trạm tới khi màu thấy được bằng màu cần tìm. Biến "trạm" cho biết phải về bao xa.

### Chuyến nào cũng chở khách

`14-sang-tao-robotics/02-chuyen-nao-cung-cho-khach` · sân `str-bon-dia-diem` · code mẫu đạt **3 sao** · 31 khối

**Xe: Xe buýt: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa đọc màu áo của khách.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt ô = 0
    lặp lại 4 lần
        đi tới 21 cm
        nếu mắt giữa thấy RED thì
            đặt đích = 0
        không thì
            nếu mắt giữa thấy GREEN thì
                đặt đích = 1
            không thì
                nếu mắt giữa thấy BLUE thì
                    đặt đích = 2
                không thì
                    đặt đích = 3
        đi tới 7 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 28 cm
        quay phải 90 độ
        đi tới (40 * (đích - ô)) cm
        quay phải 90 độ
        đi tới 28 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 28 cm
        quay phải 180 độ
        đặt ô = đích
```

Mỗi vòng lặp đón người ở cột đang đứng và chở tới cột của người đó. Dòng "đặt ô = đích" làm chuyến sau bắt đầu ngay tại nơi vừa trả khách.

### Đẩy hàng cấm vào hộp cách li

`14-sang-tao-robotics/03-day-hang-cam` · sân `str-hop-cach-li` · code mẫu đạt **3 sao** · 9 khối

**Xe: Xe an ninh: mũi phẳng, cảm biến màu nhìn xa.** cảm biến màu nhìn xa trên giá mũi; con quay trên nắp.

Mũi xe phẳng đẩy vào đuôi gậy. Cảm biến màu ở mũi nhìn thẳng ra trước để đọc màu gậy.

```
khi bắt đầu
    đặt tốc độ 50 %
    lặp lại 3 lần
        nếu mắt giữa thấy RED thì
            đi tới 35 cm
            đi lùi 35 cm
        quay phải 90 độ
        đi tới 50 cm
        quay trái 90 độ
```

Mỗi vòng lặp xử lí một làn: thấy gậy đỏ mới đẩy tới 35 cm rồi lùi về. Lệnh sang làn dùng chung cho cả hai trường hợp.

### Cân hàng bằng đòn bẩy

`14-sang-tao-robotics/04-can-hang-bang-don-bay` · sân `str-can-don-bay` · code mẫu đạt **3 sao** · 27 khối

**Xe: Xe đặt quả cân: nam châm điện trên thanh trượt.** con quay trên nắp.

Động cơ cổng C kéo thanh trượt lên xuống, cổng D bật nam châm điện hút quả cân bằng thép. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt i = 1
    lặp lại 3 lần
        quay phải 180 độ
        đi tới 30 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
        quay trái 90 độ
        đi tới (7 * i) cm
        quay trái 90 độ
        đi tới 30 cm
        quay động cơ C tới 740 độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
        quay phải 90 độ
        đi tới (60 - (7 * i)) cm
        quay trái 90 độ
        thay đổi i thêm 1
```

Biến i vừa là số thứ tự của cân, vừa là số lần kiện hàng nặng hơn quả cân. Quả cân đặt cách trục 7 × i nên mômen hai bên bằng nhau.

### Kho hàng thông minh

`14-sang-tao-robotics/05-kho-hang-thong-minh` · sân `str-kho-thong-minh` · code mẫu đạt **3 sao** · 45 khối

**Xe: Xe kho: lồng, hai mắt dò line, cảm biến màu dưới gầm.** mắt dò line dưới gầm (x = -3, z = 7 cm); cảm biến màu dưới gầm (x = 0, z = 4 cm); mắt dò line dưới gầm (x = 3, z = 7 cm); con quay trên nắp.

Cánh tay ở mũi mang lồng, động cơ cổng C. Dưới gầm có cảm biến màu ở giữa để đọc thẻ, hai mắt dò line hai bên cách nhau 6 cm để bám vạch rộng 3 cm.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 50 %
    đi tới 14 cm
    nếu mắt giữa thấy RED thì
        đặt mã = 1
    không thì
        nếu mắt giữa thấy GREEN thì
            đặt mã = 2
        không thì
            nếu mắt giữa thấy BLUE thì
                đặt mã = 3
            không thì
                đặt mã = 4
    đi tới 14 cm
    qua vạch (mã)
    quay trái 90 độ
    đi tới 28 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi lùi 28 cm
    quay phải 90 độ
    qua vạch ((5 - mã))
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 25 cm
    định nghĩa khối qua vạch (n)
        lặp lại n lần
            lặp đến khi (độ sáng trái < 50) và (độ sáng phải < 50)
                nếu (độ sáng trái < 50) thì
                    chạy bánh trái -10 % bánh phải 40 %
                không thì
                    nếu (độ sáng phải < 50) thì
                        chạy bánh trái 40 % bánh phải -10 %
                    không thì
                        chạy bánh trái 35 % bánh phải 35 %
            dừng lại
            đi tới 7 cm
```

Khối "qua vạch (n)" dò line cho tới khi đếm đủ n vạch ngang. Gọi nó hai lần, với mã và với 5 − mã, là đi hết con đường.

## Chặng 13 · Thi túi đậu tự động

### Mỗi chuyến một túi

`15-thi-tui-dau/01-moi-chuyen-mot-tui` · sân `tui-dau-o-san` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe chở túi có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện: động cơ C đưa lên xuống, cổng D cấp điện. Túi đậu có miếng sắt mỏng bên trong nên nam châm hút được.

```
khi bắt đầu
    đặt tốc độ 100 %
    quay động cơ C tới 500 độ, tốc độ 100 %
    đặt quãng = 42
    lặp lại 4 lần
        đi tới 20 cm
        quay động cơ C tới 360 độ, tốc độ 100 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 500 độ, tốc độ 100 %
        đi lùi 20 cm
        quay trái 90 độ
        đi tới quãng cm
        quay động cơ C tới 360 độ, tốc độ 100 %
        dừng động cơ D
        chờ 0,3 giây
        quay động cơ C tới 500 độ, tốc độ 100 %
        đi lùi quãng cm
        quay phải 90 độ
        thay đổi quãng thêm -6
```

Mỗi vòng lặp là một chuyến và kết thúc ở đúng chỗ xuất phát. Biến "quãng" bắt đầu từ 42, mỗi chuyến bớt 6, nên túi sau nằm ngay trước túi trước.

### Bậc cao trước

`15-thi-tui-dau/02-bac-cao-truoc` · sân `tui-dau-kim-tu-thap` · code mẫu đạt **3 sao** · 27 khối

**Xe: Xe lên bậc có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện: động cơ C đưa lên xuống, cổng D cấp điện. Túi đậu có miếng sắt mỏng bên trong nên nam châm hút được. Con quay giúp quay đúng góc tới từng bậc.

```
khi bắt đầu
    đặt tốc độ 100 %
    quay động cơ C tới 500 độ, tốc độ 100 %
    đặt bậc = 4
    lặp lại 3 lần
        đi tới 20 cm
        quay động cơ C tới 360 độ, tốc độ 100 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 100 %
        đi lùi 20 cm
        quay phải (60 + (40 * bậc)) độ
        đi tới 20 cm
        quay động cơ C tới (355 + (115 * bậc)) độ, tốc độ 100 %
        dừng động cơ D
        chờ 0,3 giây
        quay động cơ C tới 850 độ, tốc độ 100 %
        đi lùi 20 cm
        quay trái (60 + (40 * bậc)) độ
        thay đổi bậc thêm -1
```

Biến "bậc" đi 4, 3, 2: làm việc nhiều điểm trước. Hai công thức đổi số bậc thành góc quay của xe và góc của động cơ C.

### Đúng màu, đúng tháp

`15-thi-tui-dau/03-dung-mau-dung-thap` · sân `tui-dau-ba-thap` · code mẫu đạt **3 sao** · 31 khối

**Xe: Xe nhìn màu có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện: động cơ C đưa lên xuống, cổng D cấp điện. Túi đậu có miếng sắt mỏng bên trong nên nam châm hút được. Cảm biến màu ở đầu cần nhìn thẳng xuống túi.

```
khi bắt đầu
    đặt tốc độ 100 %
    quay động cơ C tới 420 độ, tốc độ 100 %
    lặp lại 3 lần
        đi tới 18 cm
        nếu mắt giữa thấy RED thì
            đặt góc = 120
            đặt cao = 700
        không thì
            nếu mắt giữa thấy BLUE thì
                đặt góc = 240
                đặt cao = 700
            không thì
                đặt góc = 180
                đặt cao = 815
        đi tới 2 cm
        quay động cơ C tới 360 độ, tốc độ 100 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 100 %
        đi lùi 20 cm
        quay phải góc độ
        đi tới 20 cm
        quay động cơ C tới cao độ, tốc độ 100 %
        dừng động cơ D
        chờ 0,3 giây
        quay động cơ C tới 850 độ, tốc độ 100 %
        đi lùi 20 cm
        quay trái góc độ
        quay động cơ C tới 420 độ, tốc độ 100 %
```

Hai khối "nếu" đổi màu túi thành hai con số: góc quay và độ cao. Phần lấy, chở, đặt và quay về dùng chung cho mọi màu.

### Còn kịp một chuyến nữa không?

`15-thi-tui-dau/04-con-kip-mot-chuyen-khong` · sân `tui-dau-canh-gio` · code mẫu đạt **3 sao** · 27 khối

**Xe: Xe canh giờ có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện: động cơ C đưa lên xuống, cổng D cấp điện. Túi đậu có miếng sắt mỏng bên trong nên nam châm hút được. Cảm biến màu ở đầu cần cho biết túi đã được đặt vào vùng nạp chưa.

```
khi bắt đầu
    đặt lại đồng hồ về 0
    đặt tốc độ 100 %
    quay động cơ C tới 420 độ, tốc độ 100 %
    đặt góc = 120
    lặp đến khi (đồng hồ (giây) > 72)
        đi tới 18 cm
        chờ đến khi mắt giữa thấy RED
        đi tới 2 cm
        quay động cơ C tới 360 độ, tốc độ 100 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 100 %
        đi lùi 20 cm
        quay phải góc độ
        đi tới 20 cm
        quay động cơ C tới 700 độ, tốc độ 100 %
        dừng động cơ D
        chờ 0,3 giây
        quay động cơ C tới 850 độ, tốc độ 100 %
        đi lùi 20 cm
        quay trái góc độ
        quay động cơ C tới 420 độ, tốc độ 100 %
        thay đổi góc thêm 30
```

Vòng lặp chỉ bắt đầu một chuyến mới khi đồng hồ chưa quá 72 giây, tức là còn ít nhất 33 giây, đủ cho chuyến chậm nhất. Khối "chờ đến khi" đợi người nạp đặt túi.

## Chặng 14 · Luyện đề MakeX

### Phát vòng từ chồng vòng

`16-luyen-de-makex/2026-i1-phat-vong-tu-chong` · sân `makex-2026-chong-vong` · code mẫu đạt **3 sao** · 27 khối

**Xe: Xe đưa thư có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng hướng từng góc sân.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt i = 1
    lặp lại 4 lần
        đi tới 23 cm
        quay động cơ C tới (870 - (200 * i)) độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 23 cm
        quay phải ((90 * i) - 45) độ
        đi tới 50 cm
        quay động cơ C tới 80 độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 50 cm
        quay trái ((90 * i) - 45) độ
        thay đổi i thêm 1
```

Biến i là lượt lấy. Mỗi lượt chồng thấp đi một vòng nên góc C giảm 200, còn khu phát nằm xa thêm 90° nên góc quay tăng 90.

### Giải mã địa chỉ gói tin

`16-luyen-de-makex/2026-i2-giai-ma-dia-chi` · sân `makex-2026-ma-dich` · code mẫu đạt **3 sao** · 52 khối

**Xe: Xe đưa thư: lồng và cảm biến màu.** con quay trên nắp.

Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa nằm trên mũi, nhìn chúc xuống nên thấy thẻ khóa và gói tin trước khi lồng trùm lên.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 70 %
    đặt ô = 0
    đặt cột = 1
    đi tới 24 cm
    đọc số
    đặt khóa = số
    đi lùi 24 cm
    lặp lại 3 lần
        tới cột (cột)
        đi tới 24 cm
        đọc số
        đi tới 9 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 33 cm
        đặt hộp = (số - khóa)
        nếu (hộp < 0) thì
            thay đổi hộp thêm 4
        tới cột (hộp)
        quay phải 180 độ
        đi tới 36 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 36 cm
        quay phải 180 độ
        thay đổi cột thêm 1
    định nghĩa khối đọc số
        nếu mắt giữa thấy RED thì
            đặt số = 0
        không thì
            nếu mắt giữa thấy YELLOW thì
                đặt số = 1
            không thì
                nếu mắt giữa thấy GREEN thì
                    đặt số = 2
                không thì
                    đặt số = 3
    định nghĩa khối tới cột (n)
        quay phải 90 độ
        đi tới (40 * (n - ô)) cm
        quay trái 90 độ
        đặt ô = n
```

Khối "đọc số" đổi màu thành số từ 0 đến 3. Đọc thẻ khóa một lần, rồi với mỗi gói lấy số của gói trừ khóa, âm thì cộng 4, ra số hộp thư.

### Quay kim giải mã

`16-luyen-de-makex/2026-s1-quay-kim-giai-ma` · sân `makex-2026-kim-giai-ma` · code mẫu đạt **3 sao** · 18 khối

**Xe: Xe quay kim có mắt màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 0 cm); con quay trên nắp.

Cảm biến màu dưới gầm đọc thẻ ngay chỗ xuất phát. Con quay hồi chuyển đo góc xe đã quay, cũng là góc của kim. Mũi phẳng đẩy kim.

```
khi bắt đầu
    đặt tốc độ 40 %
    nếu mắt giữa thấy RED thì
        đặt góc = 90
    không thì
        nếu mắt giữa thấy GREEN thì
            đặt góc = 180
        không thì
            đặt góc = 270
    đi tới 20 cm
    đặt lại góc quay
    chạy bánh trái 34 % bánh phải 20 %
    chờ đến khi (góc quay > (góc - 5))
    dừng lại
    đi lùi 15 cm
```

Đọc thẻ và cất góc vào biến. Bánh trái nhanh gấp 1,7 lần bánh phải nên xe chạy đúng vòng tròn 22 cm, chờ con quay đo đủ góc thì dừng và lùi ra.

### Đổi chỗ khối dữ liệu

`16-luyen-de-makex/2026-s2-doi-cho-khoi-du-lieu` · sân `makex-2026-doi-khoi` · code mẫu đạt **3 sao** · 37 khối

**Xe: Xe chuyển khối có nam châm điện.** con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    đặt tốc độ 70 %
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt ô = 0
    chuyển (0; 2)
    chuyển (3; 0)
    chuyển (1; 3)
    chuyển (4; 1)
    chuyển (2; 4)
    định nghĩa khối chuyển (từ, đến)
        quay phải 90 độ
        đi tới (30 * (từ - ô)) cm
        quay trái 90 độ
        đặt ô = từ
        đi tới 30 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
        quay phải 90 độ
        đi tới (30 * (đến - ô)) cm
        quay trái 90 độ
        đặt ô = đến
        đi tới 30 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
```

Khối "chuyển (từ, đến)" lấy khối ở ô "từ", đặt vào ô "đến". Khối đỏ đầu tiên ra ô tạm số 2, sau đó mỗi lần chuyển lấp đúng ô vừa trống.

### Ba mươi giây tự động

`16-luyen-de-makex/2026-x1-ba-muoi-giay-tu-dong` · sân `makex-2026-30-giay` · code mẫu đạt **3 sao** · 8 khối

**Xe: Xe đẩy vệ tinh mũi phẳng.** con quay trên nắp.

Mũi xe phẳng đẩy vệ tinh đi thẳng. Con quay giúp quay đúng 60° và 120°.

```
khi bắt đầu
    đi tới 65 cm
    đi lùi 65 cm
    quay phải 60 độ
    đi tới 25 cm
    đi lùi 25 cm
    quay phải 120 độ
    đi tới 30 cm
    đi lùi 30 cm
```

Ba vệ tinh có điểm trên giây cao nhất là vàng, xanh lá, xanh dương, tổng 80 điểm. Hướng của chúng là 0°, 60°, 180° nên xe chỉ quay về một phía.

## Chặng 15 · Luyện đề FIRST LEGO League

### Lật đá xem sinh vật

`17-luyen-de-fll/2026-m03-lat-da-xem-sinh-vat` · sân `fll-ba-tang-da` · code mẫu đạt **3 sao** · 27 khối

**Xe: Xe nhấc đá: nam châm và cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 4 cm); con quay trên nắp.

Thanh trượt ở mũi mang nam châm điện: cổng C nâng hạ, cổng D bật nam châm. Cảm biến màu dưới gầm nhìn xuống đất.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt tốc độ 60 %
    đặt n = 0
    lặp lại 3 lần
        đi tới 30 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        chạy động cơ D ở 100 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi tới 11 cm
        nếu mắt giữa thấy RED thì
            thay đổi n thêm 1
        đi lùi 11 cm
        quay động cơ C tới 360 độ, tốc độ 60 %
        dừng động cơ D
        chờ 0,5 giây
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 30 cm
        quay phải 90 độ
        đi tới 45 cm
        quay trái 90 độ
    quay trái 90 độ
    đi tới (45 * n) cm
    quay trái 90 độ
    đi tới 45 cm
```

Mỗi vòng lặp nhấc một tảng đá, nhích tới 11 cm để nhìn, lùi lại và đặt đá đúng chỗ. Biến n đếm số lần thấy đỏ, rồi thành quãng đường 45 × n.

### Bọ muỗm ngụy trang

`17-luyen-de-fll/2026-m04-la-may-man` · sân `fll-to-la` · code mẫu đạt **3 sao** · 9 khối

**Xe: Xe dọn tổ: cảm biến màu nhìn xa.** con quay trên nắp.

Cảm biến màu ở mũi nhìn chúc xuống phía trước. Cánh tay mang lồng luôn giơ cao, xe đẩy lá bằng mũi phẳng.

```
khi bắt đầu
    quay động cơ C tới 80 độ, tốc độ 50 %
    đặt tốc độ 60 %
    lặp lại 6 lần
        nếu (độ sáng giữa > 20) thì
            đi tới 30 cm
            đi lùi 30 cm
        quay phải 60 độ
```

Sáu lần, mỗi lần đọc độ sáng của vật trước mặt. Sáng hơn ngưỡng là lá thì đẩy ra rồi lùi về tâm. Tối hơn là bọ thì bỏ qua.

### Thả máy quay trượt theo đà

`17-luyen-de-fll/2023-m08-tha-may-quay` · sân `fll-truong-quay` · code mẫu đạt **3 sao** · 16 khối

**Xe: Xe đẩy máy quay: mũi phẳng, cảm biến màu dưới gầm.** cảm biến màu dưới gầm (x = 0, z = 4 cm); con quay trên nắp.

Mũi xe phẳng đẩy máy quay lấy đà. Cảm biến màu dưới gầm nhìn thấy vạch đỏ để biết lúc phanh.

```
khi bắt đầu
    đặt tốc độ = danh sách trống
    thêm 44 vào cuối danh sách tốc độ
    thêm 62 vào cuối danh sách tốc độ
    thêm 76 vào cuối danh sách tốc độ
    với mỗi v trong danh sách tốc độ
        đặt tốc độ v %
        đi tới mãi
        chờ đến khi mắt giữa thấy RED
        dừng lại
        đi lùi 40 cm
        đặt tốc độ 50 %
        quay phải 90 độ
        đi tới 50 cm
        quay trái 90 độ
```

Danh sách giữ ba tốc độ. Mỗi lượt, xe chạy tới vạch đỏ rồi phanh gấp cho máy quay trượt đi, lùi về và sang đường kế tiếp.

### Đòn bẩy nâng cành cây

`17-luyen-de-fll/2026-m12-don-bay-nang-canh` · sân `fll-ba-don-bay` · code mẫu đạt **3 sao** · 15 khối

**Xe: Xe ấn đòn bẩy: thanh trượt nâng hạ.** con quay trên nắp.

Thanh trượt ở mũi chạy lên xuống bằng động cơ cổng C. Đầu thanh trượt mang nam châm điện, bài này không bật nam châm, chỉ dùng nó để ấn.

```
khi bắt đầu
    quay động cơ C tới 850 độ, tốc độ 60 %
    đặt tốc độ 50 %
    đặt k = 2
    lặp lại 3 lần
        đi tới 15 cm
        quay động cơ C tới (618 - (860 / k)) độ, tốc độ 60 %
        quay động cơ C tới 850 độ, tốc độ 60 %
        đi lùi 15 cm
        quay phải 90 độ
        đi tới 55 cm
        quay trái 90 độ
        thay đổi k thêm 1
```

Biến k là tỉ số hai tay đòn, tăng từ 2 đến 4. Góc của động cơ C tính bằng 618 − 860 : k, nên đòn càng dài thì xe ấn càng nông.

### Gỡ dây leo quấn cây

`17-luyen-de-fll/2026-m08-go-day-leo` · sân `fll-cay-co-thu` · code mẫu đạt **3 sao** · 11 khối

**Xe: Xe gỡ dây hai bánh.** con quay trên nắp.

Xe gọn, chỉ có hai bánh và con quay. Hai bánh cách nhau 11,4 cm.

```
khi bắt đầu
    đặt tốc độ 50 %
    đặt r = 25
    lặp lại 4 lần
        quay bánh trái ((r - 5,7) / 6,37) bánh phải ((r + 5,7) / 6,37) vòng
        thay đổi r thêm 10
```

Biến r là bán kính của nửa đường tròn đang chạy. Số vòng của mỗi bánh bằng bán kính đường đi của nó chia cho đường kính bánh.

### Trận đấu 2 phút 30 giây

`17-luyen-de-fll/2026-tran-dau-150-giay` · sân `fll-ban-thi-dau` · code mẫu đạt **3 sao** · 31 khối

**Xe: Xe thi đấu: lồng và mũi phẳng.** con quay trên nắp.

Cánh tay mang lồng kéo được hạt giống và loài chủ chốt, động cơ cổng C. Khi giơ lồng, mũi xe phẳng đẩy được nắp hầm và cửa sổ trời. Một xe làm được mọi nhiệm vụ nên không phải về đổi đồ.

```
khi bắt đầu
    đặt tốc độ 70 %
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi tới 30,5 cm
    đi lùi 30,5 cm
    quay phải 90 độ
    đi tới 40 cm
    quay trái 90 độ
    lặp lại 3 lần
        đi tới 21 cm
        quay động cơ C tới 0 độ, tốc độ 50 %
        đi lùi 21 cm
        quay phải 180 độ
        đi tới 15 cm
        quay động cơ C tới 80 độ, tốc độ 50 %
        đi lùi 15 cm
        quay trái 90 độ
        đi tới 30 cm
        quay trái 90 độ
    quay phải 90 độ
    đi tới 10 cm
    quay trái 90 độ
    đi tới 21 cm
    quay động cơ C tới 0 độ, tốc độ 50 %
    đi lùi 21 cm
    quay phải 90 độ
    đi tới 33 cm
    quay động cơ C tới 80 độ, tốc độ 50 %
    đi lùi 13 cm
    quay trái 90 độ
    đi tới 30,5 cm
    đi lùi 20 cm
```

Xe đi một mạch từ trái sang phải: đẩy nắp hầm, lặp ba lần để trồng ba hạt giống, đưa loài chủ chốt lên bệ, rồi lùi lại đẩy cửa sổ trời. Chương trình bỏ qua hạt giống thứ tư và được 100 điểm.

## Chặng 16 · Luyện đề RoboCupJunior

### Hai dấu xanh: quay đầu!

`18-robocup-junior/01-hai-dau-xanh-quay-dau` · sân `rcj-duong-cut` · code mẫu đạt **3 sao** · 35 khối

**Xe: Xe dò line cứu hộ: 2 mắt dò line, 2 cảm biến màu.** mắt dò line dưới mũi (x = -2 cm); mắt dò line dưới mũi (x = 2 cm); cảm biến màu dưới gầm (x = -3,5, z = 9 cm); cảm biến màu dưới gầm (x = 3,5, z = 9 cm); con quay trên nắp.

Hai mắt dò line ở mũi cách nhau 4 cm, kẹp vạch 2 cm. Hai cảm biến màu dưới gầm nằm lùi về sau, đúng chỗ dấu xanh khi hai mắt gặp ngã tư.

```
khi bắt đầu
    lặp đến khi (mắt cổng 7 thấy RED hoặc mắt cổng 8 thấy RED)
        nếu (độ sáng trái < 50) và (độ sáng phải < 50) thì
            dừng lại
            nếu mắt cổng 7 thấy GREEN và mắt cổng 8 thấy GREEN thì
                quay phải 180 độ
            không thì
                nếu mắt cổng 7 thấy GREEN thì
                    đi tới 12 cm
                    quay trái 90 độ
                không thì
                    nếu mắt cổng 8 thấy GREEN thì
                        đi tới 12 cm
                        quay phải 90 độ
                    không thì
                        đi tới 10 cm
        không thì
            nếu (độ sáng trái < 50) thì
                chạy bánh trái 5 % bánh phải 20 %
            không thì
                nếu (độ sáng phải < 50) thì
                    chạy bánh trái 20 % bánh phải 5 %
                không thì
                    chạy bánh trái 15 % bánh phải 15 %
    dừng lại
```

Dò line bằng hai mắt. Tới ngã tư thì hỏi "cả hai bên đều có dấu xanh?" trước tiên. Quay đầu xong xe dò line ngược về ngã tư dưới và đọc dấu dành cho chiều đi xuống. Gặp ngã tư thì dừng trước rồi mới đọc dấu, để xe không trôi qua dấu trong lúc đọc. Khi chỉ một mắt thấy đen thì bẻ lái nhẹ (bánh trong vẫn lăn tới), để ngay sau đó mắt kia cũng gặp ngã tư và hai cảm biến màu còn nằm trên dấu.

### Tìm lối ra khỏi phòng cứu nạn

`18-robocup-junior/02-tim-loi-ra-phong-cuu-nan` · sân `rcj-phong-hai-cua` · code mẫu đạt **3 sao** · 21 khối

**Xe: Xe thoát hiểm: siêu âm và mắt dò line.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Siêu âm ở mũi nhìn xem cửa nào mở. Mắt dò line dưới mũi đọc vạch trên sàn. Con quay giúp quay đúng 90°.

```
khi bắt đầu
    lặp đến khi (độ sáng giữa < 25)
        lặp đến khi (khoảng cách > 70)
            quay phải 90 độ
        đi tới mãi
        chờ đến khi ((độ sáng giữa < 25) hoặc (độ sáng giữa > 75))
        dừng lại
        nếu (độ sáng giữa > 75) thì
            đi lùi 43 cm
            quay phải 90 độ
    đi tới 42 cm
```

Vòng lặp trong quay tới khi thấy cửa mở. Xe chạy tới vạch: vạch bạc thì lùi về giữa phòng và thử cửa khác, vạch đen thì thoát vòng lặp ngoài và đi ra.

### Bia năm vòng màu

`18-robocup-junior/03-bia-nam-vong-mau` · sân `rcj-bia-nam-vong` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe đọc bia: cảm biến màu ở mũi.** mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Một cảm biến màu TCS34725 giữa thanh dưới mũi, trước trục bánh 12 cm, nhìn thẳng xuống sàn. Con quay giữ xe đi thẳng qua tâm bia.

```
khi bắt đầu
    đặt tổng = 0
    lặp lại 5 lần
        đi tới 6 cm
        nếu mắt giữa thấy BLACK thì
            thay đổi tổng thêm -2
        nếu mắt giữa thấy RED thì
            thay đổi tổng thêm -1
        nếu mắt giữa thấy GREEN thì
            thay đổi tổng thêm 1
        nếu mắt giữa thấy BLUE thì
            thay đổi tổng thêm 2
    quay phải 90 độ
    đi tới (50 + (35 * tổng)) cm
```

Năm lần đi 6 cm là năm lần đọc màu. Bốn khối "nếu" cộng dồn vào biến tổng. Quãng đường tới trạm tính bằng một công thức.

### Khám phá mê cung rồi về nhà

`18-robocup-junior/04-kham-pha-roi-ve-nha` · sân `rcj-me-cung-3x3` · code mẫu đạt **3 sao** · 16 khối

**Xe: Xe khám phá: siêu âm và cảm biến màu ở mũi.** siêu âm trên giá mũi; mắt dò line dưới mũi (x = 0 cm); con quay trên nắp.

Siêu âm ở giá mũi thấy tường. Cảm biến màu dưới mũi nhìn sàn. Con quay để quay đúng 90° suốt 16 ô.

```
khi bắt đầu
    đi một ô
    lặp đến khi mắt giữa thấy YELLOW
        đi một ô
    định nghĩa khối đi một ô
        quay phải 90 độ
        lặp đến khi (khoảng cách > 25)
            quay trái 90 độ
        đi tới 40 cm
        nếu mắt giữa thấy RED thì
            sáng đèn báo 5 giây
        nếu mắt giữa thấy GREEN thì
            sáng đèn báo 2 giây
```

Khối "đi một ô" theo luật bàn tay phải và báo nạn nhân. Bước đầu gọi riêng để rời ô vàng, sau đó lặp cho đến khi gặp lại ô vàng.

### Thủ môn không rời mắt khỏi bóng

`18-robocup-junior/05-thu-mon-nhin-bong` · sân `rcj-san-thu-mon` · code mẫu đạt **3 sao** · 15 khối

**Xe: Thủ môn mecanum có camera.** camera trên giá mũi; con quay trên nắp.

Bốn bánh mecanum cho xe trượt ngang mà không quay thân. Camera OV2640 ở giá mũi nhìn thẳng ra sân, tìm vùng màu đỏ trong ảnh.

```
khi bắt đầu
    đặt lại đồng hồ về 0
    lặp đến khi (đồng hồ (giây) > 20)
        đặt lực = (8 * vị trí màu RED trong ảnh camera)
        chạy bánh A (0 - lực) % B lực % C lực % D (0 - lực) %
    dừng lại
```

Mỗi vòng lặp chụp một ảnh, đổi độ lệch của bóng thành lực, rồi ra lệnh cho bốn bánh trượt ngang. Lệch âm thì bốn bánh tự đổi chiều.

### Song vũ đúng nhịp

`18-robocup-junior/06-song-vu-dung-nhip` · sân `rcj-san-khau` · code mẫu đạt **3 sao** · 20 khối

**Xe: Xe vũ công.** con quay trên nắp.

Xe gọn có con quay để xoay đúng một vòng và đi thẳng. Đèn báo trên nắp dùng để đếm mở màn.

```
khi bắt đầu
    lặp lại 3 lần
        sáng đèn báo 0,4 giây
        chờ 0,4 giây
    đặt nhịp = 0
    đặt lại đồng hồ về 0
    lặp lại 3 lần
        đặt tốc độ 18 %
        đi tới 40 cm
        chờ nhịp
        đặt tốc độ 50 %
        quay phải 360 độ
        chờ nhịp
        đặt tốc độ 18 %
        đi lùi 40 cm
        chờ nhịp
    định nghĩa khối chờ nhịp
        thay đổi nhịp thêm 5
        chờ đến khi (đồng hồ (giây) > nhịp)
```

Ba nháy đèn mở màn, rồi đặt đồng hồ về 0. Sau mỗi động tác, khối "chờ nhịp" đợi đồng hồ tới mốc 5 giây kế tiếp, nên chậm hay nhanh một chút ở động tác này không lan sang động tác sau.

