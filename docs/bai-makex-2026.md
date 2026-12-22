# Chặng 14 · Luyện đề MakeX: mùa 2026

MakeX là cuộc thi robot do Makeblock (hãng làm mBot) khởi xướng. Chặng này tách đề mùa 2026 thành năm bài nhỏ, mỗi bài luyện **một** nhiệm vụ. Chỉ lấy **ý tưởng**: đề bài, sân, số đo và luật chấm đều tự viết, không chép câu chữ, ảnh sân hay logo.

Tài liệu gốc đã đọc: Rules Guide 2026 của [Inspire "Code Courier"](https://s3.us-east-1.amazonaws.com/lms.creativakids.com/makex/%5BEnglish%5D+2026+MakeX+Inspire+Code+Courier+Rules+Guide.pdf) (bản 1.2) và [ngân hàng nhiệm vụ bí mật](https://s3.us-east-1.amazonaws.com/lms.creativakids.com/makex/2026+MakeX+Inspire+Code+Courier+Mysterious+Mission+Bank.pdf), [Starter "Signal Rise"](https://s3.us-east-1.amazonaws.com/lms.creativakids.com/makex/%5BEnglish%5D+2026+MakeX+Starter+Signal+Rise+Rules+Guide.pdf), [Explorer "Strategy Front"](https://s3.us-east-1.amazonaws.com/lms.creativakids.com/makex/%5BEnglish%5D+2026+Explorer+Strategy+Front+Rules+Guide.pdf). Luật thay đổi theo mùa và theo từng giải, nên trước khi đăng kí hãy tải bản mới ở [trang MakeX](https://www.makex.cc/en/information/download).

## mBot2 thi được bảng nào?

Luật không ghi tên mBot2, chỉ ghi thông số linh kiện. Đối chiếu với mBot2 (CyberPi dùng chip ESP32-WROVER-B, pin 3,7 V 2500 mAh):

| Hạng | Ngày sinh được thi mùa 2026 | Mạch CyberPi | Cần thêm gì cho mBot2 |
|---|---|---|---|
| Inspire | 2/1/2013 đến 31/12/2020 | đúng loại chip luật ghi | Ít nhất. Xe tối đa 25 × 25 × 30 cm, 2 kg, 2 bánh chủ động, tối đa 5 động cơ và servo. Phải ráp xe tại chỗ, không được nhìn hướng dẫn |
| Starter | 2/1/2012 đến 31/12/2020 | đúng loại chip luật ghi | **Bắt buộc có cảm biến hình ảnh** (camera), cơ cấu gắp và nâng. Xe tối đa 30 × 30 × 30 cm, 2,5 kg |
| Explorer | 2/1/2010 đến 31/12/2018 | đúng loại chip luật ghi | Camera, cơ cấu bắn bóng, khung chắc để đấu đối kháng (cho phép xe nặng tới 6 kg). mBot2 nguyên bản không đủ sức |
| Challenge | 11–18 tuổi (theo trang MakeX) | chưa đọc luật | Robot lớn, ngoài phạm vi chặng này |

Makeblock cũng [bán chung mBot2 với sân thi Inspire](https://www.makeblock.com/products/mbot2-inspire-activity-bundle-for-stem-activities) (mẫu sân mùa trước). Đây là suy ra từ thông số, chưa phải xác nhận của ban tổ chức, nên hãy hỏi ban tổ chức giải bạn định dự.

## Năm bài

Sinh bằng `python3 scripts/san/tao-bai-makex-2026.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 16-luyen-de-makex`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2026-i1` Phát vòng từ chồng vòng | Inspire, đưa vòng về trụ cùng màu | 6, 7 | biến đếm trong công thức | ngăn xếp, hàm bậc nhất, lực từ theo khoảng cách | 1 |
| `2026-i2` Giải mã địa chỉ gói tin | Inspire, phân loại theo màu | 7, 8 | khối tự tạo, nếu số âm thì cộng 4 | mã dịch, phép tính môđun | 4 |
| `2026-s1` Quay kim giải mã | Starter M01, M02 | 8, 9 | đọc con quay, biến | tiếp tuyến, bánh trong và bánh ngoài, quán tính | 3 |
| `2026-s2` Đổi chỗ khối dữ liệu | Starter M04 | 7, 8 | khối tự tạo có hai tham số | biến tạm, đếm số bước ít nhất | 1 |
| `2026-x1` Ba mươi giây tự động | Explorer, phần tự động 30 giây | 6–9 | trình tự lệnh, chọn việc | điểm trên giây, bài toán cái túi | 1 |

**Khác đề gốc ở đâu?** Vòng thật luồn vào trụ, còn ở đây đặt vào ô tâm. Mã dịch là phần tự thêm, dựa theo chủ đề "người đưa thư mã hóa". Thẻ góc của Starter là mã AprilTag đọc bằng camera, còn ở đây là thẻ màu (giữ đúng quy ước đỏ 90°, xanh lá 180°, xanh dương 270°). Bài Explorer thay việc bắn bóng bằng đẩy vật.

### Phát vòng từ chồng vòng

**Đáp án.** C tới 850; i = 1; lặp 4 lần { đi 23, C tới 870 − 200 × i, D 100 %, chờ 0,5, C tới 850, lùi 23, phải 90 × i − 45, đi 50, C tới 80, dừng D, chờ 0,5, C tới 850, lùi 50, trái 90 × i − 45, i tăng 1 }.

**Từ nguyên.** *Ngăn xếp* dịch từ tiếng Anh *stack*, gốc Bắc Âu cổ *stakkr* "đống cỏ khô". Hán Việt gọi là *đôi điệp* 堆疊: 堆 (*đôi*) là đống, 疊 (*điệp*) là chồng lên nhau.

> Nói với học sinh: chồng đĩa trong bếp, đĩa rửa xong sau cùng được lấy ra đầu tiên.

| Học sinh làm | Kết quả |
|---|---|
| Viết bốn chuyến, không vòng lặp | 2 sao |
| Lượt nào cũng hạ tới 670 | 1 sao: chỉ lấy được vòng đỏ |
| Quên bật nam châm | 0 sao |

### Giải mã địa chỉ gói tin

**Đáp án.** Đọc thẻ khóa thành số. Với mỗi gói: hộp = số − khóa, nếu hộp < 0 thì cộng 4, rồi chở gói tới cột *hộp*.

**Từ nguyên.** *Mật mã* là 密碼: 密 (*mật*) là kín, 碼 (*mã*) là con số, kí hiệu. Tiếng Anh *cipher* từ tiếng Ả Rập *ṣifr* "số không, trống rỗng", cũng là gốc của từ *zero*. *Cryptography* từ tiếng Hi Lạp *kryptós* "giấu kín" + *gráphein* "viết".

> Nói với học sinh: hẹn nhau "cứ nói giờ thì cộng thêm 2", nghe 7 giờ thì tự hiểu là 5 giờ.

| Học sinh làm | Kết quả |
|---|---|
| Đi thẳng theo màu, bỏ qua khóa | 0 sao |
| Quên cộng 4 khi số âm | xe đi quá sang trái, đụng tường |
| Cộng khóa thay vì trừ | sai hộp, trừ khi khóa là 2 (cộng 2 và trừ 2 trên đồng hồ bốn số là như nhau) |

### Quay kim giải mã

**Đáp án.** Đọc thẻ, đặt góc = 90, 180 hoặc 270; đi 20; đặt lại góc quay; bánh trái 34 %, bánh phải 20 %; chờ góc quay > góc − 5; dừng; lùi 15.

**Từ nguyên.** *Tiếp tuyến* là 切線/接線: 接 (*tiếp*) là chạm vào, 線 (*tuyến*) là đường. Tiếng Anh *tangent* từ tiếng Latin *tangere* "chạm", cùng gốc với *contact*.

> Nói với học sinh: hai bạn nắm tay đi vòng quanh cột cờ, bạn phía ngoài phải bước nhanh hơn.

| Học sinh làm | Kết quả |
|---|---|
| Viết riêng ba trường hợp, không dùng biến | 2 sao |
| Dừng sớm 20° | 0 sao |
| Hai bánh chạy bằng nhau | xe đi thẳng, rời khỏi kim |

### Đổi chỗ khối dữ liệu

**Đáp án.** Khối *chuyển (từ, đến)*, gọi năm lần: 0 → 2, 3 → 0, 1 → 3, 4 → 1, 2 → 4.

**Từ nguyên.** *Hoán vị* là 換位: 換 (*hoán*) là đổi, 位 (*vị*) là chỗ. Tiếng Anh *permutation* từ tiếng Latin *permutare*: *per-* "hoàn toàn" + *mutare* "thay đổi", cùng gốc với *mutation* (đột biến).

> Nói với học sinh: đổi nước cam và sữa giữa hai cốc đầy thì phải có cốc thứ ba.

| Học sinh làm | Kết quả |
|---|---|
| Đổi từng cặp, sáu lần chuyển | 2 sao: đường đi dài hơn 1150 cm |
| Chỉ đổi một cặp | 1 sao |

### Ba mươi giây tự động

**Đáp án.** Vàng, xanh lá, xanh dương: đi 65, lùi 65, phải 60, đi 25, lùi 25, phải 120, đi 30. Được 80 điểm.

**Từ nguyên.** *Chiến lược* là 戰略: 戰 (*chiến*) là đánh, 略 (*lược*) là mưu tính. Tiếng Anh *strategy* từ tiếng Hi Lạp *stratēgós* "người dẫn quân": *stratós* "đạo quân" + *ágein* "dẫn đi".

> Nói với học sinh: còn 10 phút nộp bài thì làm hai câu dễ trước, hay lao vào câu khó?

| Học sinh làm | Kết quả |
|---|---|
| Gần trước: cam, xanh lá, xanh dương, vàng | 1 sao: 50 điểm, hết giờ trước khi tới vàng |
| Nhiều điểm trước: vàng, tím, xanh lá | 2 sao: hết giờ trước khi xong cái thứ ba |
| Xanh lá, xanh dương, vàng để cuối | 3 sao |

## Số đo và bẫy khi dựng bài

- Vòng thép dẹt 3,2 × 3,2 × 1,394 cm xếp chồng bốn cái: nam châm chỉ nhấc cái trên cùng, không lật. Mặt trước của chồng phải cách mũi xe ít nhất 0,9 cm (rộng 3,2 cm, đặt cách trục bánh 15,5 cm). Để sát 0,3 cm thì mũi xe huých vào vòng giữa, vòng bị dính lệch, có lượt xe kẹt ở góc sân tới hết giờ.
- Chừa 10° đến 20° khi hạ động cơ C xuống gần vật hoặc sàn, đừng hạ đúng góc chạm.
- Kim quay quanh bản lề còn trôi khoảng 10° khi `dampAngular` là 0,95; đặt 0,99999 thì chỉ còn vài độ.
- Xe đi và về một quãng *d* mất chừng 4 + 0,12 × *d* giây, khối "tốc độ" 70 % hay 100 % cho kết quả gần như nhau.
