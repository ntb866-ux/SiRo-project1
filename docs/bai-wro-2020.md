# Luyện đề WRO: mùa 2020

Bốn bài của chặng 11, lấy ý từ hai đề WRO mùa 2020: ngôi làng **sau cơn bão gió** (Elementary) và thành phố **sau bão tuyết** (Junior). Chỉ lấy ý tưởng nhiệm vụ, còn đề bài, sân, số đo và luật chấm đều tự viết. Quy ước chung của chặng: [bai-wro.md](bai-wro.md).

Sinh bài: `python3 scripts/san/tao-bai-wro-2020.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2020`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2020-e1` Đẩy cây đổ khỏi phố | dời cây đổ | 7, 8 | biến nhớ số đo, chờ cảm biến | trọng tâm, mô-men lực, trung bình cộng | 4 |
| `2020-e2` Giao hàng cứu trợ | giao thuốc, nước, pin; chừa máy phát điện | 6, 7 | khối có tham số, biến chỗ trống kế tiếp | tọa độ, độ dời, phản xạ màu | 4 |
| `2020-j1` Đọc mã phố, dọn tuyết và rải sỏi | đọc ô mã, xúc tuyết, rải sỏi | 8, 9 | vòng lặp lồng nhau, đọc số nhị phân | hệ nhị phân, ma sát | 4 |
| `2020-j2` Kéo xe mắc kẹt trong tuyết | kéo xe về bãi | 7, 8 | lặp đến khi, đếm bước | độ dời và quãng đường, ma sát nghỉ | 4 |

Phần của đề gốc chưa đưa vào: nối dây điện, kho tuyết trên cao và cần gạt nhả sỏi.

## Đẩy cây đổ khỏi phố

**Đáp án (11 khối).** Tốc độ 40; chạy; chờ khoảng cách < 45; đầu = số vòng bánh trái; chờ khoảng cách > 45; cuối = số vòng bánh trái; dừng; lùi 20 × (số vòng bánh trái − (đầu + cuối) : 2) − 6; trái 90; đi 54; lùi 54.

**Nguyên lí.** Lực đi qua trọng tâm thì vật tịnh tiến. Lực lệch khỏi trọng tâm một đoạn d tạo mô-men M = F × d nên vật quay. Thân cây đều có trọng tâm ở chính giữa, vì vậy tìm điểm giữa là tìm chỗ đẩy. Mũi xe rộng khoảng 10 cm nên lệch vài xentimét vẫn đẩy được.

**Từ nguyên.** *Mô-men* mượn từ tiếng Pháp *moment*, gốc Latin *momentum*, rút từ *movere* "làm chuyển động". *Laze* từ *laser*, viết tắt của *Light Amplification by Stimulated Emission of Radiation*: khuếch đại ánh sáng bằng phát xạ kích thích. Tiếng Trung gọi là 激光 (*kích quang*), ánh sáng do kích thích mà có.

> Nói với học sinh: lấy một ngón tay đẩy cây thước. Đẩy ở giữa thì thước đi thẳng, đẩy ở đầu thì thước xoay.

| Học sinh làm | Kết quả |
|---|---|
| Đẩy ngay khi vừa thấy đầu cây | 0 sao: cây xoay và còn nằm trên phố |
| Đẩy đúng nhưng không lùi về | 2 sao (thiếu sao "về vỉa hè") |

## Giao hàng cứu trợ

**Đáp án.** Khối *tới (n)* { phải 90, đi n − x, trái 90, x = n }. Ba biến bệnh viện = −60, trường học = −10, nhà ở = 40. Lặp 4 lần: tới (cột); đi 24; đích = 999; mỗi màu một khối "nếu" { đích = biến của khu, tăng biến đó thêm 20 }; nếu đích < 999 { đi 9, hạ lồng, lùi 33, tới (đích), phải 180, đi 33, giơ lồng, lùi 33, phải 180 }, không thì lùi 24; cột tăng 40.

**Nguyên lí.** Độ dời = tọa độ cuối − tọa độ đầu, có dấu. Vật màu đỏ phản xạ phần đỏ của ánh sáng trắng và hấp thụ phần còn lại, nên cảm biến phân biệt được các món hàng.

**Từ nguyên.** *Cứu trợ* là 救助: 救 (*cứu*) là cứu, 助 (*trợ*) là giúp. *Tọa độ* là từ Hán Việt ghép *tọa* (坐, ngồi, chỗ đứng) với *độ* (度, số đo). Tiếng Trung gọi là 坐標 (*tọa tiêu*, mốc đánh dấu chỗ). Tiếng Anh *coordinate* từ Latin *co-* "cùng" + *ordinare* "sắp thứ tự".

> Nói với học sinh: đặt xong một quyển vở thì dán mũi tên sang ô kế bên, quyển sau cứ theo mũi tên mà đặt.

| Học sinh làm | Kết quả |
|---|---|
| Không tăng biến chỗ trống | hai món cùng loại dồn vào một chỗ, món trước dễ bị đẩy lệch |
| Kéo món hàng ra rồi không giao | 0 sao |

## Đọc mã phố, dọn tuyết và rải sỏi

**Đáp án (15 khối).** Tốc độ 60; lặp 4 lần { mã = 0; lặp 2 lần { đi 10, mã = 2 × mã, nếu độ sáng > 50 thì mã tăng 1 }; đi 20; nếu mã = 0 thì mã = 4; trái 90; đi 22 × mã; lùi 22 × mã; phải 90 }.

**Nguyên lí.** Mỗi lần thêm một chữ số vào bên phải thì số nhị phân gấp đôi rồi cộng chữ số mới. Sỏi làm tăng ma sát giữa lốp và mặt băng nên xe bớt trượt.

**Từ nguyên.** *Nhị phân* là 二分: 二 (*nhị*) là hai, 分 (*phân*) là chia. Tiếng Trung gọi hệ này là 二進制 (*nhị tiến chế*), "đủ hai thì tiến một hàng". Tiếng Anh *binary* từ Latin *bini* "từng đôi một". *Bit* là viết gọn của *binary digit*, chữ số nhị phân.

> Nói với học sinh: tay trái đáng 2 điểm, tay phải đáng 1 điểm. Giơ hay không giơ từng tay thì báo được bốn số từ 0 đến 3.

| Học sinh làm | Kết quả |
|---|---|
| Quên đổi mã 0 thành 4 | 1 sao: phố tuyết chưa dọn |
| Đẩy phố đầu 88 cm, không đọc mã | 0 sao |

## Kéo xe mắc kẹt trong tuyết

**Đáp án (17 khối).** Giơ lồng; tốc độ 60; lặp 3 lần { bước = 0; lặp đến khi thấy đỏ { đi 20, bước tăng 1 }; đi 9; hạ lồng; lùi 9 + 20 × bước; phải 180; đi 16; giơ lồng; lùi 16; trái 90; đi 40; trái 90 }.

**Nguyên lí.** Tiến và lùi cùng một quãng thì độ dời bằng 0, dù quãng đường khác 0. Xe mắc kẹt vì ma sát nghỉ cực đại trên tuyết nhỏ hơn lực mà bánh xe cần để đẩy xe đi.

**Từ nguyên.** *Độ dời* là từ thuần Việt "dời" ghép với 度 (*độ*) "số đo". Tiếng Anh *displacement*: *dis-* "rời khỏi" + *place* "chỗ". Tiếng Trung là 位移 (*vị di*), "dời vị trí".

> Nói với học sinh: lên cầu thang tối, vừa đi vừa đếm bậc. Lúc về đếm đủ chừng đó bậc là tới nơi.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ kéo xe ở phố 1 | 1 sao |
| Quên hạ lồng | 0 sao |
