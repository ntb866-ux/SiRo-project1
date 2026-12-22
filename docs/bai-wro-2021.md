# Chặng 11 · Luyện đề WRO: mùa 2021

Quy ước chung của chặng ở [bai-wro.md](bai-wro.md). Chủ đề mùa 2021 là năng lượng: ngôi nhà tiết kiệm điện (Elementary) và bãi đỗ xe điện (Junior). Chỉ lấy ý tưởng nhiệm vụ, còn đề bài, sân, số đo và luật chấm đều tự viết.

Chạy `python3 scripts/san/tao-bai-wro-2021.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2021`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2021-e1` Gỡ bóng đèn hỏng | bỏ đèn cũ vào khu tái chế | 6, 7 | vòng lặp, nếu … không thì | phản xạ màu, đèn sợi đốt và LED | 5 |
| `2021-e2` Lắp pin mặt trời đúng hướng nắng | đặt pin mặt trời về phía mặt trời | 6, 7 | lặp đến khi, biến đếm | góc chiếu của nắng, tia song song | 5 |
| `2021-j1` Xếp xe vào bãi cùng màu | đưa xe trong hàng chờ vào chỗ cùng màu | 8, 9 | ba biến đếm, nếu lồng nhau | hàm bậc nhất, hiệu suất động cơ | 5 |
| `2021-j2` Giao pin cho xe điện trước | đưa khối pin tới xe điện và xe lai | 8, 9 | danh sách, ưu tiên, khối có tham số | năng lượng trong pin | 5 |

## Gỡ bóng đèn hỏng

**Đáp án.** Lặp 6 lần { đi 24; nếu thấy đỏ { đi 9, hạ lồng, lùi 33, phải 180, đi 20, giơ lồng, lùi 20, phải 180 } không thì { lùi 24 }; phải 90, đi 25, trái 90 }. 17 khối, chạy khoảng 140 giây.

**Từ nguyên.** *Tái chế* là 再製: 再 (*tái*) là lần nữa, 製 (*chế*) là làm ra. Tiếng Anh *recycle* ghép *re-* "lại" với *cycle*, gốc Hi Lạp *kyklos* "vòng tròn". Tiếng Việt nhìn vào việc làm lại, tiếng Anh nhìn vào cái vòng khép kín.

> Nói với học sinh: kiểm tra hộp bút, cây hết mực thì bỏ vào thùng, cây còn viết được thì để lại.

| Học sinh làm | Kết quả |
|---|---|
| Quên hạ lồng | 0 sao |
| Nhánh "không thì" quên lùi 24 | xe không về lối giữa, các ổ sau sai hết |
| Đặt lệnh sang ổ kế tiếp trong nhánh "nếu" | gặp bóng vàng thì xe đứng mãi ở ổ đó |

## Lắp pin mặt trời đúng hướng nắng

**Đáp án.** n = 0; lặp đến khi thấy vàng { phải 45, n tăng 1 }; trái 90 + 45 × n; đi 19; hạ lồng; đi 71; phải 90 + 45 × n; đi 20; giơ lồng; lùi 20. 14 khối, chạy 23 đến 32 giây.

**Từ nguyên.** *Pin* mượn từ tiếng Pháp *pile* "chồng", vì chiếc pin đầu tiên của Volta (1800) là một chồng đĩa kẽm và đồng. *Quang điện* là 光電: ánh sáng và điện. Tiếng Anh *photovoltaic* ghép tiếng Hi Lạp *phos* "ánh sáng" với tên Volta.

> Nói với học sinh: xòe tay hứng lửa trại, lòng bàn tay hướng thẳng vào lửa thì ấm nhất.

| Học sinh làm | Kết quả |
|---|---|
| Đẩy tấm pin tới giữa nhà, không quay theo hướng nắng | 1 sao |
| Chỉ tìm mặt trời rồi dừng | 0 sao |
| Không đếm n, quay một góc cố định ở nhà | chỉ đúng khi mặt trời tình cờ ở vị trí đó |

## Xếp xe vào bãi cùng màu

**Đáp án.** i = 0; đỏ = lá = dương = 45; lặp 6 lần { đi 20 + 16 × i; theo màu: đặt *góc* (đỏ 90, lá 180, dương 270), đặt *xa* bằng biến của màu, tăng biến đó thêm −16; đi 7; hạ lồng; lùi 27 + 16 × i; phải *góc*; đi *xa*; giơ lồng; lùi *xa*; trái *góc*; i tăng 1 }. 28 khối, chạy khoảng 167 giây.

**Từ nguyên.** *Ô tô* mượn từ tiếng Pháp *auto*, viết gọn của *automobile*: tiếng Hi Lạp *autos* "tự" và tiếng Latin *mobilis* "di chuyển được". Tiếng Hán gọi là 汽車 (*khí xa*), xe chạy bằng hơi.

> Nói với học sinh: hàng ghế cụt một đầu thì người vào trước phải ngồi tít bên trong.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ xếp hai xe đầu hàng | 1 sao |
| Lấp chỗ gần trước | xe thứ hai bị chặn, đẩy vào xe đang đỗ |
| Quên cộng 16 × i | từ xe thứ hai trở đi lồng úp vào chỗ trống |

## Giao pin cho xe điện trước

**Đáp án.** Lượt khảo sát: lặp 6 lần { đi 25; thấy xanh lá thì thêm 2, xanh dương thì thêm 1, còn lại thêm 0 vào danh sách }. Sau đó ô = 5, pin = 1, mức = 2; lặp 2 lần { i từ 0 đến 5: nếu mục thứ i = mức và pin < 4 thì giao pin tới cột i; mức giảm 1 }. 35 khối, chạy khoảng 116 đến 124 giây.

**Từ nguyên.** *Ưu tiên* là 優先: 優 (*ưu*) là hơn, 先 (*tiên*) là trước. Tiếng Anh *priority* từ tiếng Latin *prior* "đứng trước". Tiếng Anh *battery* vốn chỉ một dàn đại bác, sau Benjamin Franklin dùng cho một dãy bình tích điện nối với nhau.

> Nói với học sinh: có ba vé mà sáu người muốn đi, hỏi hết sáu người rồi hãy phát.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ giao một viên cho xe điện | 1 sao |
| Chỉ khảo sát | 0 sao |
| Gặp xe nào không đỏ thì giao ngay | có lượt được 24 điểm, có lượt chỉ 18 vì hết pin trước khi tới xe điện cuối |

## Bẫy đã gặp

- Đỏ cờ `#DC2626` pha với nền tối bị đọc thành **nâu** khi xe lệch 0,5 cm. Đỏ hơi hồng `#E11D48` thì đọc chắc.
- Cảm biến màu nhìn xa gắn lệch sang phải 1,7 cm, nên xe trôi sang phải thì màu nhạt rất nhanh.
- Xe **quay trái** khi lồng đang giữ vật thì đoạn đi tới ngay sau đó hụt 1 cm, rồi lùi về bị quá 1 cm. Quay phải 270 thay cho quay trái 90 thì hết. Vật nhẹ (`mass: 12`) và hẹp hơn lòng lồng (3,4 cm) cũng giúp lồng úp trúng ở những lượt sau.
