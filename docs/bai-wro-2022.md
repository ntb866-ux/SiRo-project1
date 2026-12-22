# Chặng 11 · Luyện đề WRO: mùa 2022

Sáu bài lấy ý từ ba sân mùa 2022: robot làm vườn (Elementary, hai cách xếp vật) và robot cứu nạn trong nhà máy (Junior). Đề bài, sân, số đo và luật chấm đều tự viết. Quy ước chung của chặng: [bai-wro.md](bai-wro.md).

- Sinh bài: `python3 scripts/san/tao-bai-wro-2022.py`
- Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2022`
- Kiểm tra lời giải sai: `node scripts/thu-thach/kiem-tra-bai.js 13-luyen-de-wro/2022-e1-dua-bo-rua-ra-co` (ghi đủ mã bài)

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2022-e1` Đưa bọ rùa ra bãi cỏ | dời bọ rùa khỏi đường xe chạy | 6 | vòng lặp | quãng đường và độ dời, ma sát | 1 |
| `2022-e2` Chỉ cắt cỏ cao | cắt ngọn cỏ, chừa gốc | 6, 7 | vòng lặp chứa khối nếu | phản xạ sóng âm, trọng tâm | 4 |
| `2022-e3` Chở cỏ dại, tiết kiệm pin | gom cỏ dại về hai điểm thu | 7, 8 | khối có hai tham số | trục số, bài toán tối ưu | 1 |
| `2022-e4` Bật ba trạm bơm nước | lật trạm dịch vụ sang mặt xanh | 8, 9 | vòng lặp, động cơ tới góc | mô-men lực, ma sát, trọng tâm | 1 |
| `2022-j1` Đánh dấu người bị nạn lên bản đồ | tìm người, đánh dấu lên bản đồ | 7, 8 | danh sách, lặp qua từng mục | tỉ lệ bản đồ, phản xạ sóng âm | 4 |
| `2022-j2` Dập lửa đúng phòng | mang nước vào phòng cháy | 7, 8 | lặp cho đến khi, biến đếm, biến nhớ | nhiệt hoá hơi, ba yếu tố của sự cháy | 4 |

## Đưa bọ rùa ra bãi cỏ

**Đáp án (4 khối).** Lặp 4 lần { đi 65, lùi 5, phải 90 }. Đi từ 62 đến 69 cm đều được, rồi lùi phần thừa.

**Từ nguyên.** *Bọ rùa* đặt theo hình: lưng khum như mai rùa. Tiếng Anh *ladybird, ladybug*: *Lady* là Đức Mẹ Maria. Tiếng Đức cũng gọi *Marienkäfer*, "bọ của Maria". *Displacement* (độ dời) từ tiếng Pháp *déplacer*, "dời khỏi chỗ".

> Nói với học sinh: bước tới 6 bước, lui 1 bước. Chân bước 7 lần nhưng chỉ cách chỗ cũ 5 bước.

| Học sinh làm | Kết quả |
|---|---|
| Đi đúng 60 rồi quay | 0 sao: bọ rùa còn chạm lối đi |
| Đi 72 rồi lùi 12 | 0 sao: bọ rùa bị ép vào hàng rào, rào xê dịch |
| Viết từng cạnh, không vòng lặp | 2 sao |

## Chỉ cắt cỏ cao

**Đáp án.** C tới 500; lặp 5 lần { nếu khoảng cách < 40 { đi 27, lùi 27 }, phải 90, đi 30, trái 90 }.

**Từ nguyên.** *Siêu âm* là 超音: 超 (*siêu*) là vượt quá, 音 (*âm*) là tiếng. Tiếng Anh *ultrasonic* ghép từ tiếng Latin *ultra* "quá, bên kia" và *sonus* "âm thanh". Cả hai cùng nói: âm vượt quá mức tai người nghe được (trên 20 000 Hz).

> Nói với học sinh: giơ tay ngang trán đi qua lớp thì chạm người lớn, còn em bé chui lọt bên dưới.

| Học sinh làm | Kết quả |
|---|---|
| Luống nào cũng cắt, không hỏi cảm biến | 1 sao: hoa bị đổ |
| Quên nâng lưỡi | 0 sao: lưỡi húc vào gốc, ngọn không rơi |

## Chở cỏ dại, tiết kiệm pin

**Đáp án.** Chở A vào thùng gần, B rồi C vào thùng xa: chở (−90, −60), chở (−30, 81), chở (30, 93). Code mẫu đi khoảng 543 cm.

- Khối *tới (nơi)* { phải 90, đi nơi − x, trái 90, x = nơi }.
- Khối *chở (cỏ, thùng)* { tới (cỏ), đi 19, hạ lồng, lùi 19, tới (thùng), phải 180, đi 19, giơ lồng, lùi 19, phải 180 }.

| Phương án (tính tới tâm thùng) | Điểm | Quãng đường |
|---|---|---|
| A gần, B xa, C xa | 33 | 558 cm |
| B gần, A xa, C xa | 33 | 618 cm |
| Cả ba vào thùng xa | 36 | 798 cm |
| Cả ba vào thùng gần | 27 | 528 cm |

**Từ nguyên.** *Tối ưu* là 最優: 最 (*tối*) là nhất, 優 (*ưu*) là trội, tốt. Tiếng Anh *optimal* từ tiếng Latin *optimus* "tốt nhất". Hai thứ tiếng ghép nghĩa giống hệt nhau.

> Nói với học sinh: có 20 nghìn để mua ba món quà vặt, không mua món đắt nhất cả ba lần được.

| Học sinh làm | Kết quả |
|---|---|
| Cả ba vào thùng gần | 1 sao: 27 điểm |
| Đúng 33 điểm nhưng chở B trước | 2 sao: hết pin |

## Bật ba trạm bơm nước

**Đáp án.** C tới 850; lặp 3 lần { đi 28, lùi 28, phải 90, đi 40, trái 90 }.

Nên cho học sinh đẩy thử ở C = 0 trước. Trụ trượt mà không đổ, đó là lúc hỏi "vì sao?".

**Từ nguyên.** *Mô-men* mượn từ tiếng Pháp *moment*, gốc Latin *momentum*, từ *movere* "làm chuyển động". Tiếng Anh *lever* (đòn bẩy) từ tiếng Latin *levare* "nâng lên". Vì vậy *moment* của lực là "khả năng làm quay", không liên quan tới "khoảnh khắc", dù hai nghĩa cùng một gốc từ.

> Nói với học sinh: muốn đổ chồng sách thì đẩy quyển trên cùng. Đẩy quyển dưới cùng thì cả chồng chỉ trượt.

| Học sinh làm | Kết quả |
|---|---|
| Để đầu đẩy ở thấp | 0 sao: trụ chỉ trượt |
| Chỉ lật trụ 1 | 1 sao |
| Viết ba lần, không vòng lặp | 2 sao |

Khung bài nhận ra "đã lật" nhờ điều kiện `vatTheNhacCao`: khi lật qua cạnh đáy, tâm trụ vồng lên khoảng 0,8 cm. Trụ trượt thì tâm không lên. Dòng kết quả ghi "vật được nhấc cao nhất … cm" là số đo này.

## Đánh dấu người bị nạn lên bản đồ

**Đáp án.** x = 0; danh sách *người* trống; lặp 4 lần { nếu khoảng cách < 45 thì thêm x vào *người*; tới (x + 40) }. Đặt thẻ = 90. Với mỗi p trong *người* { tới (thẻ), phải 90, đi 33, hạ lồng, lùi 33, trái 90; tới (p : 2), phải 90, đi 33, giơ lồng, lùi 33, trái 90; tăng thẻ thêm 25 }.

**Từ nguyên.** *Tỉ lệ* là 比例: 比 (*tỉ*) là so sánh, 例 (*lệ*) là mẫu, lệ thường. Tiếng Anh *scale* từ tiếng Latin *scala* "cái thang", vì thước tỉ lệ có vạch đều như bậc thang. *Map* từ tiếng Latin *mappa* "tấm khăn vải", vì bản đồ xưa vẽ trên vải.

> Nói với học sinh: vẽ sơ đồ lớp, 1 cm trên giấy là 1 m ngoài lớp. Bàn cách cửa 4 m thì chấm bút cách cửa 4 cm.

| Học sinh làm | Kết quả |
|---|---|
| Đi xem phòng nhưng không đặt thẻ | 0 sao |
| Đặt thẻ ở x = p, quên chia 2 | thẻ ra ngoài ô, trừ khi người ở phòng 0 |

## Dập lửa đúng phòng

**Đáp án.** Đã dập = 0; lặp cho đến khi đã dập = 2 { đi 26; cháy = 0; nếu thấy đỏ thì cháy = 1; lùi 26; nếu cháy = 1 { phải 180, đi 19, hạ lồng, lùi 19, phải 180, đi 18, giơ lồng, lùi 18, tăng đã dập 1 }; phải 90, đi 40, trái 90 }.

**Từ nguyên.** *Cứu hoả* là 救火: 救 (*cứu*) là giúp, chặn lại, 火 (*hoả*) là lửa. Nghĩa là "chữa đám lửa", không phải "cứu lửa". Tiếng Anh *fire* cùng gốc Ấn–Âu với tiếng Hi Lạp *pyr*, có trong *pyrotechnics* (pháo hoa).

> Nói với học sinh: mất hai chiếc bút trong bốn ngăn kéo, tìm đủ hai chiếc thì khỏi mở ngăn còn lại.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ xem phòng, không lấy nước | 0 sao |
| Đưa nước vào phòng không cháy | bị trừ 3 điểm, mất sao 2 |
| Lặp 4 lần thay cho "lặp cho đến khi" | mất sao 3 |

Phần cháy và nước nên nói thêm: cháy xăng dầu hoặc cháy điện thì không được dùng nước.
