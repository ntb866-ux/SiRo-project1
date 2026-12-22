# Chặng 11 · Luyện đề WRO: mùa 2019

Chủ đề mùa 2019 là thành phố thông minh. Bốn bài dưới đây chỉ lấy **ý tưởng** nhiệm vụ, còn đề, sân, số đo và luật chấm tự viết. Quy ước chung của chặng: [bai-wro.md](bai-wro.md).

Sinh bài: `python3 scripts/san/tao-bai-wro-2019.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2019`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2019-e1` Đón khách áo trắng về nhà | chở hành khách về đúng nơi | 6, 7 | vòng lặp, nếu, biến đếm | phản xạ ánh sáng, đại lượng tỉ lệ | 4 |
| `2019-e2` Lấy viên pin nào? | mang một viên pin tới trạm sạc, tránh rào chắn | 6, 7 | lập kế hoạch, đường về đảo ngược | quãng đường, công của lực cản | 1 |
| `2019-j1` Thu bóng đèn cũ | bỏ bóng đèn cũ vào khu rác | 8, 9 | nếu / không thì, biến đổi dấu | loại trừ, bit thông tin, hấp thụ ánh sáng | 4 |
| `2019-j2` Lắp đèn thông minh | đưa đèn mới vào phòng cùng màu | 8, 9 | danh sách, khối có tham số | tọa độ, hiệu suất đèn LED | 4 |

## Đón khách áo trắng về nhà

**Đáp án.** Khách = 0, trạm = 1; lặp 4 lần { phải 90, đi 40, trái 90, đi 24; nếu thấy trắng { đi 9, hạ lồng, lùi 33, trái 90, đi (40 × trạm + 15 − 15 × khách), giơ lồng, lùi đúng quãng đó, phải 90, khách tăng 1 } không thì lùi 24; trạm tăng 1 }.

**Từ nguyên.** *Taxi* rút từ *taximeter cab*: *taxe* là tiền cước, *metron* tiếng Hi Lạp là "số đo", tức là xe có đồng hồ đo cước. *Hành khách* là 行客: 行 (*hành*) là đi, 客 (*khách*) là người từ nơi khác tới. Tiếng Anh *passenger* từ tiếng Pháp cổ *passager* "người đi qua".

> Nói với học sinh: lên xe buýt, người vào trước ngồi trong cùng thì người sau mới có chỗ.

| Học sinh làm | Kết quả |
|---|---|
| Quên lùi đúng quãng đã đi | các trạm sau lệch hết |
| Thả khách nào cũng ở cùng một chỗ | khách sau húc khách trước |
| Chở tất cả, không đọc màu | bị trừ điểm |

## Lấy viên pin nào?

**Đáp án.** Lấy pin B: đi 45, phải 90, đi 45, trái 90, đi 28, hạ lồng, đi 107, trái 90, đi 28, giơ lồng. Về: lùi 28, trái 90, đi 135, phải 90, đi 45, trái 90, đi 45. Cả chuyến khoảng **506 cm**. Lấy pin A thì thêm 28 + 28, thành khoảng **562 cm**.

**Từ nguyên.** *Pin* mượn từ tiếng Pháp *pile* "chồng, xếp chồng", vì pin đầu tiên của Volta (1800) là một chồng đĩa đồng và kẽm. Tiếng Anh *battery* gốc là "dàn pháo": Benjamin Franklin dùng chữ này cho một dãy bình tích điện xếp cạnh nhau. Tiếng Trung gọi là 電池 (*điện trì*), "cái ao chứa điện".

> Nói với học sinh: tiệm bánh nằm sẵn trên đường đi học thì ghé mua ở đó. Tiệm sát nhà nhưng ngược đường thì phải quay lại.

| Học sinh làm | Kết quả |
|---|---|
| Lấy pin A vì thấy gần | 2 sao |
| Tới trạm rồi đứng luôn ở đó | 1 sao |
| Đi thẳng, húc rào chắn | 0 sao |

## Thu bóng đèn cũ

**Đáp án.** Bên = 1; lặp 2 lần { phải 90 × bên, đi 55, trái 90 × bên, đi 27; nếu thấy đen { đi 6, hạ lồng, lùi 33 } không thì { lùi 27, phải 180, đi 33, hạ lồng, lùi 33, phải 180 }; trái 90 × bên, đi 55, phải 90 × bên, đi (34 + 6 × bên), giơ lồng, lùi đúng quãng đó, bên = −1 × bên }.

**Từ nguyên.** *Loại trừ* ghép hai chữ gốc Hán: 類 (*loại*) là nhóm, 除 (*trừ*) là bỏ đi. Tiếng Anh *eliminate* từ tiếng Latin *e-* "ra ngoài" + *limen* "ngưỡng cửa": đẩy ra khỏi cửa. *Bit* là *binary digit*, "chữ số nhị phân", và cũng có nghĩa là "một mẩu nhỏ".

> Nói với học sinh: kẹo ở một trong hai bàn tay. Tay trái trống thì chắc chắn ở tay phải.

| Học sinh làm | Kết quả |
|---|---|
| Hỏi lại cả phòng dưới | vẫn đúng, nhưng chậm hơn và dài hơn |
| Hai nhánh kết thúc ở hai hướng khác nhau | xe đi lạc sau khối nếu |
| Thả hai bóng cùng một độ sâu | bóng sau húc bóng trước |

Sàn phòng phải là **xám vừa**. Cảm biến lấy trung bình cả chùm tia: từ 27 cm, sàn trống đọc khoảng 38 và có bóng đen thì khoảng 25, còn ngưỡng đen là 30. Sàn trắng thì bóng đen vẫn đọc ra trắng.

## Lắp đèn thông minh

**Đáp án.** X = [−70, −20, 25, 75], Y = [55, 80, 60, 40]. Khối *tới x (a)* { phải 90, đi (a − đang ở), trái 90, đang ở = a }. Chương trình chính: ngăn = −40; lặp 3 lần { tới x (ngăn), phải 180, đi 24, đổi màu thành số *phòng*, đi 9, hạ lồng, lùi 33, phải 180, tới x (mục *phòng* của X), đi (mục *phòng* của Y − 17), giơ lồng, lùi đúng quãng đó, ngăn tăng 40 }.

**Từ nguyên.** *Tọa độ* là 座標 trong tiếng Trung và Nhật, nghĩa là "dấu mốc chỗ ngồi"; tiếng Việt dùng 度 (*độ*, mức) thay cho 標. Tiếng Anh *coordinate* từ tiếng Latin *co-* "cùng" + *ordinare* "xếp thứ tự": hai số cùng xếp chỗ cho một điểm. *LED* là *light-emitting diode*, đi-ốt phát sáng.

> Nói với học sinh: người đưa thư đọc tên, tra địa chỉ trong sổ rồi mới đi.

| Học sinh làm | Kết quả |
|---|---|
| Đánh số phòng từ 1 | lệch một phòng, vì danh sách đánh số từ 0 |
| Quên trừ 17 | đèn nằm quá ô trắng |
| Dùng bốn khối nếu với số đo riêng, không có danh sách | 2 sao |

Tên biến trong Blockly **không phân biệt chữ hoa, chữ thường**: đã có danh sách `X` thì đừng đặt biến `x`. Code mẫu dùng tên `đang ở`.
