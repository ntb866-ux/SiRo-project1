# Chặng 11 · Luyện đề WRO: mùa 2018

Mùa 2018 nói về thức ăn. Nhóm Elementary phân loại thức ăn để giảm lãng phí. Nhóm Junior làm nông nghiệp chính xác. Bốn bài dưới đây chỉ lấy ý tưởng nhiệm vụ; đề, sân và luật chấm tự viết. Quy ước chung: [bai-wro.md](bai-wro.md).

Sinh bài: `python3 scripts/san/tao-bai-wro-2018.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2018`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2018-e1` Chọn quả chín cho siêu thị | đưa thức ăn còn tươi vào siêu thị | 6 | nếu … không thì trong vòng lặp | sắc tố, phản xạ màu | 4 |
| `2018-e2` Đưa thức ăn về đúng nơi | đưa thức ăn khác tới phòng ủ, xưởng, bể khí | 6, 7 | biến, khối có tham số | góc hướng, etilen, khí metan | 4 |
| `2018-j1` Gieo cây theo dữ liệu đất | đọc số liệu đất, chỉ trồng ô màu mỡ | 8, 9 | danh sách, ngưỡng | phản xạ hồng ngoại | 6 |
| `2018-j2` Chở cây con tránh rào | trồng cây cùng màu, không đụng rào | 8, 9 | biến nhận giá trị 0 | sóng siêu âm, cộng độ dời | 4 |

## Chọn quả chín cho siêu thị

**Đáp án (17 khối).** Giơ lồng; lặp 5 lần { đi 24; nếu thấy đỏ { đi 9, hạ lồng, lùi 33, phải 180, đi 36, giơ lồng, lùi 36, phải 180 } không thì { lùi 24 }; phải 90, đi 36, trái 90 }.

**Từ nguyên.** *Siêu thị* là từ Hán Việt 超市: 超 (*siêu*) là vượt, 市 (*thị*) là chợ. Tiếng Anh *supermarket* ghép y như vậy: *super* từ tiếng Latin "ở trên", *market* từ *mercatus* "việc mua bán". *Lycopen* lấy từ tên khoa học cũ của cà chua, *lycopersicum*, gốc Hi Lạp "quả đào của sói".

> Nói với học sinh: đi dọc quầy cà chua, đỏ thì bỏ vào giỏ, không đỏ thì đi tiếp.

| Học sinh làm | Kết quả |
|---|---|
| Lấy cả năm quả, không nhìn màu | 2 sao: các quả khác không còn ở chỗ cũ |
| Quên lùi 24 ở nhánh "không thì" | xe lệch khỏi lối đi, các chỗ sau đều sai |
| Đọc màu khi còn ở lối đi | không thấy đỏ, 0 sao |

## Đưa thức ăn về đúng nơi

**Đáp án (23 khối).** Hướng = 0, kệ = −60. Lặp 3 lần { quay tới (kệ); đi 24; đặt đích theo màu; đi 9, hạ lồng, lùi 33; quay tới (đích); đi 36, giơ lồng, lùi 35,5; kệ tăng 60 }. Khối *quay tới (n)*: quay phải n − hướng, đặt hướng = n.

**Từ nguyên.** *Hướng* là 向, nghĩa gốc là quay mặt về một phía. Tiếng Anh *direction* từ tiếng Latin *dirigere* "chỉnh cho thẳng". *Biogas* ghép *bio-* (Hi Lạp *bios* "sự sống") với *gas*, chữ do Van Helmont đặt ở thế kỉ 17, phỏng theo *chaos* của tiếng Hi Lạp.

> Nói với học sinh: kim đồng hồ ở số 2 muốn tới số 6 thì đi 6 − 2 = 4 số.

| Học sinh làm | Kết quả |
|---|---|
| Lấy *hướng − n* thay cho *n − hướng* | quay ngược chiều, sang sai lối |
| Quên đặt lại *hướng* sau khi quay | đúng lần quay đầu, sai từ lần sau |
| Quên hạ lồng | 0 sao |

## Gieo cây theo dữ liệu đất

**Đáp án (18 khối).** Tạo danh sách *đất*. Lặp 4 lần { đi 17, thêm độ sáng vào cuối danh sách }. Với mỗi *thẻ* trong *đất* { đi 35; nếu thẻ > 50 { trái 90, đi 28, hạ lồng, lùi 28, phải 180, đi 28, giơ lồng, lùi 28, trái 90 } }.

**Từ nguyên.** *Dữ liệu* là 與料: 與 (*dữ*) là cho, 料 (*liệu*) là vật liệu, tức "vật liệu được cho sẵn". Tiếng Anh *data* là số nhiều của tiếng Latin *datum* "cái đã được cho". Hai từ cùng một ý.

> Nói với học sinh: ghi danh sách đi chợ ở nhà, ra chợ đọc từng dòng.

| Học sinh làm | Kết quả |
|---|---|
| Trồng cả bốn thửa, không đọc thẻ | 0 sao: 50 − 50 = 0 điểm |
| Chỉ dùng một biến để nhớ | biến chỉ giữ số đo của thẻ cuối |
| Thêm số đo vào đầu danh sách | thứ tự bị đảo, trồng sai thửa |

Lưu ý khi dạy: thẻ trắng là "đất tốt" chỉ là kí hiệu. Đất thật nhiều mùn thường sẫm màu.

## Chở cây con tránh rào

**Đáp án (26 khối).** Lặp 3 lần { vòng = 0; nếu siêu âm < 40 thì vòng = 30; phải 90, đi 28, hạ lồng, lùi 28, trái 90; đi *vòng*, trái 90, đi 45, trái 90, đi *vòng*, phải 90, đi 15, giơ lồng; lùi 15, phải 90, đi *vòng*, trái 90, lùi 45, phải 90, đi 60 − *vòng* }.

Mỗi cột luôn có đúng một rào, chắn đường thẳng hoặc chắn đường vòng. Vì vậy cách "lúc nào cũng đi vòng" không đạt, phải dùng cảm biến.

**Từ nguyên.** *Siêu âm* là 超音: vượt trên âm thanh nghe được. Tiếng Anh *ultrasound* cũng ghép như vậy, *ultra* trong tiếng Latin là "vượt quá". Chữ *siêu* này chính là chữ *siêu* trong *siêu thị*.

> Nói với học sinh: hành lang có vũng nước thì bước sang phải, đi qua, bước lại sang trái. Không có thì "bước sang 0 bước".

| Học sinh làm | Kết quả |
|---|---|
| Luôn đi thẳng hoặc luôn đi vòng | đụng rào ở ít nhất một cột |
| Cuối vòng lặp đi 60, quên trừ *vòng* | dừng quá cột kế tiếp 30 cm |
| Đọc siêu âm khi xe đã quay đầu | cảm biến nhìn hướng khác, số đo vô nghĩa |
