# Chặng 11 · Luyện đề WRO: mùa 2024

Quy ước chung của chặng: [bai-wro.md](bai-wro.md). Chủ đề mùa 2024 là bảo vệ Trái Đất: nhóm Elementary làm vườn rau, nhóm Junior phủ xanh thành phố. Đề bài, sân, số đo và luật chấm đều tự viết, chỉ lấy ý tưởng nhiệm vụ.

Chạy `python3 scripts/san/tao-bai-wro-2024.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2024`. Thử lời giải sai bằng đúng xe của bài: `SIRO_ROBOT='co-ban&xe=mau' node scripts/thu-thach/kiem-tra-bai.js 13-luyen-de-wro/2024-j2-phu-xanh-khu-nha`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2024-e1` Thu hoạch cà chua | quả chín ra chợ, quả hỏng vào hố ủ | 6, 7 | nếu … không thì, biến | phản xạ màu, phân huỷ | 5 |
| `2024-e2` Tưới rau, xới đất | đưa nước vào ô có rau, dọn khối đất | 6, 7 | chia việc thành khối tự tạo | thoát hơi nước, quang hợp | 5 |
| `2024-j1` Dựng hai công viên mới | mỗi công viên một hồ, hai cây | 8, 9 | danh sách, biến đếm | nhiệt dung riêng, đảo nhiệt đô thị | 4 |
| `2024-j2` Phủ xanh khu nhà | đưa cây vào nhà, đóng cửa nhà | 8, 9 | khối có tham số, thứ tự việc | mômen lực, bay hơi thu nhiệt | 1 |

Hai nhiệm vụ gốc chưa thành bài: đẩy xe đạp điện vào bãi sạc và kéo dây sạc. Kĩ năng của chúng trùng với bài *Nối dây loa* và *Phủ xanh khu nhà*.

## Thu hoạch cà chua

**Đáp án (17 khối).** C tới 80; tốc độ 70; lặp 4 lần { đi 19; nếu thấy đỏ thì xa = 21, không thì xa = 53; đi 9; hạ lồng; lùi 28; phải 180; đi xa; giơ lồng; lùi xa; trái 90; đi 40; trái 90 }.

**Nguyên lí.** Vật có màu vì nó hấp thụ một phần ánh sáng trắng và phản xạ phần còn lại. Quả đỏ hấp thụ lục và lam. Quả vàng phản xạ đỏ và lục. Cảm biến so ba phần này để gọi tên màu.

> Nói với học sinh: quả đỏ "ăn" hết các màu khác, chỉ "trả lại" màu đỏ cho mắt bạn.

**Từ nguyên.** *Cà chua* là tên tả theo vị: một loại cà có vị chua. Tiếng Hán gọi là 番茄 (*phiên gia*), "cà của người nước ngoài", vì cây từ châu Mĩ tới. Tiếng Anh *tomato* qua tiếng Tây Ban Nha *tomate*, gốc là *tomatl* trong tiếng Nahuatl của người Aztec. *Compost* (phân ủ) từ tiếng Latin *compositum* "đặt chung lại với nhau", cùng gốc với *compose*.

| Học sinh làm | Kết quả |
|---|---|
| Mang cả bốn quả ra chợ | 0 sao: 10 + 10 − 5 − 5 = 10 điểm |
| Đọc màu ngay ở lối đi | quả nào cũng thành "không đỏ" |
| Quên lùi đúng biến **xa** | xe lệch hàng, từ cột 2 lồng trượt quả |

## Tưới rau, xới đất

**Đáp án (21 khối).** Lặp 5 lần { đi 30; nếu thấy xanh lá thì *tưới*, không thì *xới*; phải 90; đi 34; trái 90 }.
*Tưới*: lùi 30, phải 180, đi 23, hạ lồng, lùi 23, phải 180, đi 26, giơ lồng, lùi 26. *Xới*: đi 25, lùi 55.

**Nguyên lí.** Nước đi từ rễ lên lá nhờ sự **thoát hơi nước**: nước bay hơi ở lá kéo cột nước trong thân đi lên. Nước bay hơi thu nhiệt nên lá mát.

> Nói với học sinh: cây uống nước bằng ống hút rất dài, và chính cái lá đang hút ở đầu trên.

**Từ nguyên.** *Quang hợp* là 光合: 光 (*quang*) là ánh sáng, 合 (*hợp*) là ghép lại. Tiếng Anh *photosynthesis* từ tiếng Hi Lạp *phōs* "ánh sáng" + *synthesis* "ghép lại với nhau". Hai thứ tiếng ghép cùng một ý. *Irrigate* (tưới tiêu) từ tiếng Latin *in-* "vào" + *rigare* "làm ướt".

| Học sinh làm | Kết quả |
|---|---|
| Xới mọi luống | 0 sao: cây rau bị đẩy ra ngoài |
| Tưới mọi luống | 0 sao: 3 × 10 − 2 × 5 = 20 điểm, chưa tới 25 |
| Khối *xới* lùi 25 thay vì 55 | xe không về lối đi, hỏng từ luống sau |

## Dựng hai công viên mới

**Đáp án.** Danh sách *ô hồ* = 1, 4; *ô cây* = 0, 2, 3, 5; cột = số hồ = số cây = 0. Lặp 6 lần { đi 16; nếu thấy xanh dương thì chỗ = ô hồ[số hồ], tăng số hồ, không thì chỗ = ô cây[số cây], tăng số cây; đi 9; hạ lồng; lùi 25; phải 90; đi 30 × (chỗ − cột); phải 90; đi 25; giơ lồng; lùi 25; tăng cột; phải 90; đi 30 × (chỗ − cột); phải 90 }.

**Nguyên lí.** Nước có nhiệt dung riêng khoảng 4200 J/(kg·K), bê tông khoảng 900 J/(kg·K). Cùng nhận một nhiệt lượng, 1 kg nước chỉ nóng lên bằng khoảng 1/5 so với 1 kg bê tông.

> Nói với học sinh: trưa hè, sân bê tông bỏng chân mà nước hồ vẫn mát, dù cùng phơi một mặt trời.

**Từ nguyên.** *Công viên* là 公園: 公 (*công*) là chung, 園 (*viên*) là vườn, tức "vườn của mọi người". Tiếng Anh *park* từ tiếng Pháp cổ *parc*, vốn là khu đất **rào kín** để nuôi thú săn. Một từ nhấn vào "chung", một từ ban đầu nhấn vào "rào". *Danh sách* là 名冊: 名 (*danh*) là tên, 冊 (*sách*) vẽ hình những thẻ tre buộc lại.

| Học sinh làm | Kết quả |
|---|---|
| Không đếm, hồ nào cũng vào ô 1 | vật thứ hai đụng vật thứ nhất, thiếu điểm |
| Đếm từ 1 thay vì 0 | lấy nhầm mục kế tiếp, lần cuối hết danh sách |
| Tính lại độ dời trước khi tăng cột | xe về cột cũ, nơi không còn vật |

## Phủ xanh khu nhà

**Đáp án (15 khối).** *Giao cây (quãng)* { đi quãng, lùi quãng, phải 90, đi 45, trái 90 }. Chương trình chính: giao cây 40, giao cây 60, giao cây 89, phải 90, đi 13, trái 90, đi 91, trái 90, đi 31.

**Nguyên lí.** Lực đẩy có đường tác dụng qua trọng tâm thì vật trượt thẳng. Lệch một đoạn *d* thì có mômen M = F·d làm vật xoay. Cửa trượt dài nên càng cần đẩy đúng giữa đầu cửa.

> Nói với học sinh: đẩy quyển sách ở chính giữa gáy thì nó đi thẳng, đẩy ở góc thì nó xoay.

**Từ nguyên.** *Tham số* là 參數: 參 (*tham*) là dự vào, 數 (*số*) là con số, tức "con số tham gia vào phép tính". Tiếng Anh *parameter* từ tiếng Hi Lạp *para-* "bên cạnh" + *metron* "số đo". *Mômen* từ tiếng Latin *momentum* "sự chuyển động, sức làm nghiêng cán cân".

| Học sinh làm | Kết quả |
|---|---|
| Quên đóng cửa | 1 sao |
| Dùng một quãng 40 cho cả ba chậu | 0 sao: chỉ chậu 1 đúng chỗ |
| Đóng cửa trước khi giao chậu 3 | 1 sao: chậu 3 bị cửa chặn |
