# Chặng 11 · Luyện đề WRO: mùa 2023

Quy ước chung của chặng, bốn mẫu xe và các bẫy: [bai-wro.md](bai-wro.md). Mùa 2023 có chủ đề kết nối thế giới: Elementary nói về bảo vệ biển, Junior nói về cáp quang và điện mặt trời. Chỉ lấy ý tưởng nhiệm vụ, đề bài, sân, số đo và luật chấm đều tự viết.

Sinh bài: `python3 scripts/san/tao-bai-wro-2023.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2023`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2023-e1` Dò cá voi bằng tiếng vọng | đưa cá voi về vùng ngắm | 6, 7 | lặp cho đến khi, biến đếm | phản xạ âm | 4 |
| `2023-e2` Nhấc rác khỏi hầm tàu | đưa rác tàu vào khu tái chế có rào | 6, 7 | khối tự tạo, vòng lặp | moment lực, phép dời hình | 1 |
| `2023-j1` Kéo cáp quang dưới biển | đặt cáp và máy chủ theo khối đánh dấu | 8, 9 | tìm kiếm tuần tự, khối có hai tham số | phản xạ toàn phần | 4 |
| `2023-j2` Xoay giàn pin đón nắng | gạt cần cho tấm pin nghiêng lên | 8, 9 | biến tăng dần trong vòng lặp | tam giác vuông cân, góc tới của tia nắng | 1 |

## Dò cá voi bằng tiếng vọng

**Đáp án (14 khối).** Giơ lồng; tốc độ 60; n = 0; lặp cho đến khi khoảng cách < 45 { đi 35, tăng n thêm 1 }; trái 90; đi 20; hạ lồng; lùi 20; trái 90; đi 20 + 35 × n; giơ lồng; lùi 20.

**Từ nguyên.** *Siêu âm* là 超音 trong Hán Việt: 超 (*siêu*) là vượt, 音 (*âm*) là tiếng, tức là tiếng vượt quá ngưỡng tai nghe được (trên 20 000 Hz). Tiếng Anh *ultrasound* ghép y như vậy: Latin *ultra* "vượt quá" + *sound*. *Echo* là tên một nữ thần rừng trong thần thoại Hi Lạp, chỉ còn nhắc lại được lời người khác.

> Nói với học sinh: hét vào vách núi rồi đếm xem bao lâu nghe tiếng vọng. Vách càng xa thì đợi càng lâu.

| Học sinh làm | Kết quả |
|---|---|
| Không đếm số đoạn, đi về một quãng cố định | chỉ đúng khi cá voi ở một vòng nhất định |
| Quên hạ lồng | 0 sao: cá voi vẫn ở chỗ cũ |
| Đặt ngưỡng 80 cm | xe quay ngay ở ô xuất phát vì thấy tường cách 74 cm |

## Nhấc rác khỏi hầm tàu

**Đáp án.** Khối *lấy rác* { đi 30, C tới 360, D 100 %, C tới 850, lùi 30 }. Khối *đặt rác* { đi 15, C tới 360, dừng D, chờ 0,5, C tới 850, lùi 15 }. Chương trình chính: C tới 850; lặp 2 lần { lấy rác, phải 90, đi 30, phải 90, đi 45, phải 90, đặt rác, phải 90, đi 45, phải 90, đi 30, trái 90 }.

**Từ nguyên.** *Tái chế* là 再製: 再 (*tái*) là lần nữa, 製 (*chế*) là làm ra. Tiếng Anh *recycle* từ *re-* "lại" + tiếng Hi Lạp *kyklos* "vòng tròn": đưa vật liệu đi thêm một vòng. *Moment* từ tiếng Latin *momentum*, gốc *movere* "chuyển động".

> Nói với học sinh: lấy trứng ra khỏi vỉ thì nhấc thẳng lên. Kéo ngang thì trứng vấp vào thành vỉ và đổ.

| Học sinh làm | Kết quả |
|---|---|
| Viết hai lần, không vòng lặp | 2 sao |
| Chỉ làm tàu xanh lá | 1 sao |
| Kéo lê, không nâng nam châm | khối rác nghiêng khi vấp thành hầm; không được sao 2 |
| Quay 180° rồi đi thẳng xuống | nam châm hạ trúng hàng rào và kẹt, 0 sao |

## Kéo cáp quang dưới biển

**Đáp án.** Phần đọc: giơ lồng; tốc độ 70; i = 0; lặp 4 lần { tăng i thêm 1, đi 32, nếu thấy vàng thì *cáp* = i, nếu thấy xanh dương thì *máy* = i }; lùi 128. Phần chở: chở (−90, cáp); chở (90, máy).
Khối *chở (góc, trạm)* { phải góc, đi 23, hạ lồng, lùi 23, trái góc, đi 32 × trạm, trái 90, đi 28, giơ lồng, lùi 28, phải 90, lùi 32 × trạm }.

**Từ nguyên.** *Quang* là 光, ánh sáng. *Cáp* mượn từ tiếng Pháp *câble*, gốc Latin *capulum* "dây buộc súc vật". Tiếng Anh *optical fibre*: *optical* từ tiếng Hi Lạp *optikos* "thuộc về nhìn", *fibre* từ tiếng Latin *fibra* "sợi".

> Nói với học sinh: đọc bảng chỉ dẫn của siêu thị một lần, ghi ra giấy, rồi mới đẩy xe đi lấy từng món.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ chở cuộn cáp | 1 sao |
| Dùng số trạm cố định | chỉ đúng ở một phiên bản sân |
| Quên lùi về chỗ xuất phát sau khi đọc biển | lấy hụt cuộn cáp |

## Xoay giàn pin đón nắng

**Đáp án (9 khối).** Tốc độ 40; r = 8; lặp 3 lần { đi 26 + r, lùi 26 + r, phải 90, đi 50, trái 90, tăng r thêm 4 }.

Giàn pin được tính là đúng khi lệch khỏi 45° không quá khoảng 8°. Code mẫu xoay được 45,6° đến 46,8°.

**Từ nguyên.** *Mặt trời* trong tiếng Hán là 太陽 (*thái dương*): 太 là rất lớn, 陽 là phía sáng. Tiếng Anh *solar* từ tiếng Latin *sol* "Mặt Trời". *Tangent* từ tiếng Latin *tangere* "chạm": tan của góc gốc là độ dài đoạn tiếp tuyến chạm đường tròn bán kính 1.

> Nói với học sinh: cầm quyển vở hứng mưa. Giơ mặt vở thẳng về phía mưa bay tới thì ướt nhiều nhất.

| Học sinh làm | Kết quả |
|---|---|
| Viết ba lần, không vòng lặp | 2 sao |
| Đẩy cả ba giàn cùng 8 cm | 1 sao: giàn 3 mới xoay khoảng 27° |
| Chỉ chạm cần rồi lùi | 0 sao |

## Ghi chú cho người viết bài

- Giàn pin là vật `compound` có bản lề (`hinge`): đế cố định, cần cam quay quanh trục đứng, tấm pin chỉ để nhìn. Hàm `SRA.meshVatTheBai` (trong `core/bay-roi.js`) hiểu vật ghép: với vật có bản lề, vị trí đo được là vị trí của phần quay, nên chấm góc bằng `vatTheTrongVung`.
- Siêu âm bắt ở giá bên trái, cao 5 cm, thấy được khối trụ cao 4 cm cách 30 cm, nhưng chỉ khi xe lệch khỏi khối không quá 1,8 cm dọc đường đi. Vì vậy xe phải đi từng đoạn đúng bằng khoảng cách hai vòng tròn.
- Nam châm kéo lê khối thép vẫn vượt được thành cao 1,2 cm (khối lật nghiêng), nên muốn buộc nhấc lên thì phải chấm bằng `vatTheNhacCao`.
