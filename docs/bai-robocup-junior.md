# Chặng 16 · Luyện đề RoboCupJunior

Tài liệu cho giáo viên. Sáu bài trong `thu-thach/18-robocup-junior`, sinh bằng `python3 scripts/san/tao-bai-robocup-junior.py`. Chỉ lấy **ý tưởng** nhiệm vụ trong luật RoboCupJunior 2026. Đề bài, sân, số đo và luật chấm tự viết, không chép câu chữ, hình hay logo.

**Độ tuổi.** Vòng quốc tế nhận học sinh **14 đến 19 tuổi**, tính tới ngày 1/7 của năm thi. Các bảng nhập môn (Entry, Primary) không có ở vòng quốc tế. Giải khu vực có thể tổ chức các bảng này và tự đặt tuổi. Với lớp 6–7, hãy coi chặng này là bài luyện tư duy trước khi đủ tuổi.

## Luật có gì, web đã có gì

| Phần luật | Bài trên web |
|---|---|
| Rescue Line: một dấu xanh, vạch đứt | Chặng 10 bài 1, Chặng 7 (gaps) |
| Rescue Line: **hai dấu xanh** | **Chặng 16 bài 1** |
| Rescue Line: vật cản, dốc, bập bênh | Chặng 7 (obstacles), Chặng 10 bài 14 |
| Rescue Line: đưa nạn nhân về khu | Chặng 10 bài 13 |
| Rescue Line: **vạch bạc ở lối vào, vạch đen ở lối ra** | **Chặng 16 bài 2** |
| Rescue Maze: ô đen, ô xanh dương dừng 5 giây | Chặng 10 bài 2 |
| Rescue Maze: **bia vòng tròn màu, số hộp cứu thương** | **Chặng 16 bài 3** |
| Rescue Maze Entry: **nạn nhân màu trên sàn, đèn báo, về ô xuất phát** | **Chặng 16 bài 4** |
| Soccer: vòng ra sau bóng, sút | Chặng 8 bài 5, Chặng 10 bài 15 |
| Soccer: **giữ khung thành** | **Chặng 16 bài 5** |
| OnStage: **diễn theo nhịp, không ra khỏi viền** | **Chặng 16 bài 6** |

Chưa làm: gờ giảm tốc, cầu thang trong mê cung, nhận chữ Φ Ψ Ω bằng camera, trận đấu nhiều robot (web mới chạy được một xe lập trình), phần phỏng vấn và áp phích của OnStage.

## Sáu bài

| Bài | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|
| 1 Hai dấu xanh: quay đầu! | 7–9 | thứ tự điều kiện, "và" | tập con; hồng ngoại và ánh sáng nhìn thấy | 4 |
| 2 Tìm lối ra khỏi phòng cứu nạn | 7–9 | lặp trong lặp, hai ngưỡng | phản xạ gương và phản xạ khuếch tán | 5 |
| 3 Bia năm vòng màu | 6–8 | biến cộng dồn | số nguyên âm, hàm bậc nhất | 5 |
| 4 Khám phá mê cung rồi về nhà | 8–9 | khối tự tạo, điều kiện dừng | đồ thị cây, duyệt theo chiều sâu | 3 |
| 5 Thủ môn không rời mắt khỏi bóng | 8–9 | điều khiển tỉ lệ | phản hồi âm, tổng hợp lực | 3 |
| 6 Song vũ đúng nhịp | 6–8 | đồng hồ, khối tự tạo | v = s ÷ t, sai số cộng dồn | 1 |

Thứ tự dạy gợi ý, từ dễ tới khó: 3, 6, 2, 1, 5, 4.

### 1. Hai dấu xanh: quay đầu!

**Đáp án.** Ở ngã tư (hai mắt cùng thấy đen): dừng để đọc dấu cho chắc, rồi nếu cổng 7 **và** cổng 8 thấy xanh lá thì quay 180; không thì nếu cổng 7 thì đi 12, trái 90; không thì nếu cổng 8 thì đi 12, phải 90; không thì đi 10.

**Lỗi hay gặp.** Hỏi "bên trái có dấu?" trước: xe rẽ trái ở đường cụt.

> Nói với học sinh: hỏi "có sốt và phát ban không?" trước khi hỏi "có sốt không?".

### 2. Tìm lối ra khỏi phòng cứu nạn

**Đáp án (10 khối).** Lặp đến khi độ sáng < 25 { lặp đến khi khoảng cách > 70 { phải 90 }; chạy tới; chờ độ sáng < 25 hoặc > 75; dừng; nếu độ sáng > 75 { lùi 43; phải 90 } }; đi 42.

**Lưu ý khoa học.** Trên web, vạch bạc là một màu rất sáng (số đo khoảng 85). Băng bạc thật phản xạ **gương**: cảm biến đặt nghiêng có thể đọc rất cao hoặc rất thấp. Khi làm robot thật phải đo lại ngưỡng.

> Nói với học sinh: lạc trong trung tâm thương mại thì về sảnh giữa rồi thử lối khác.

### 3. Bia năm vòng màu

**Đáp án (13 khối).** Tổng = 0; lặp 5 { đi 6; bốn khối "nếu" cộng −2, −1, 1, 2 }; phải 90; đi 50 + 35 × tổng.

| Bia (ngoài vào trong) | Tổng |
|---|---|
| xanh dương, đỏ, xanh lá, vàng, vàng | 2 |
| xanh lá, đen, xanh dương, đỏ, xanh lá | 1 |
| đỏ, xanh dương, đen, xanh lá, vàng | 0 |
| đen, xanh dương, xanh lá, vàng, xanh lá | 2 |
| vàng, đỏ, đỏ, xanh dương, xanh lá | 1 |

> Nói với học sinh: thẻ xanh thì tiến, thẻ đỏ thì lùi trên trục số.

### 4. Khám phá mê cung rồi về nhà

**Đáp án (11 khối).** Khối *đi một ô* { phải 90; lặp đến khi khoảng cách > 25 { trái 90 }; đi 40; đỏ thì sáng đèn 5 giây; xanh lá thì sáng đèn 2 giây }. Chương trình chính: *đi một ô*; lặp đến khi thấy vàng { *đi một ô* }. Mỗi lượt khoảng 2 phút 30 giây.

**Vì sao chắc chắn đi hết?** Mê cung là một cây: 9 ô, 8 lối nối. Ô xuất phát chỉ có một lối, nên về lại đó là đã đi mỗi lối hai lần, tổng cộng 16 ô. Muốn tự làm mê cung mới thì phải giữ hai điều này.

**Lỗi hay gặp.** Vào vòng lặp ngay: cảm biến đang thấy vàng nên xe đứng im.

> Nói với học sinh: đặt tay phải lên tường bảo tàng và không nhấc ra.

### 5. Thủ môn không rời mắt khỏi bóng

**Đáp án (5 khối).** Đặt lại đồng hồ; lặp đến khi đồng hồ > 20 { lực = 8 × camera đỏ; chạy 4 bánh −lực, lực, lực, −lực }; dừng.

**Thí nghiệm nên làm.** Đổi hệ số rồi ghi phần trăm thời gian thủ môn đứng trong khoảng 9 cm quanh bóng. Khi chạy thử:

| Hệ số | 2 | 5 | 8 |
|---|---|---|---|
| Phần trăm thời gian | 51–60 | 75–81 | 97–98 |

> Nói với học sinh: giữ chổi đứng trên lòng bàn tay, chổi nghiêng nhiều thì tay chạy nhanh.

### 6. Song vũ đúng nhịp

**Đáp án.** Lặp 3 { sáng đèn 0,4; nghỉ 0,4 }; nhịp = 0; đặt lại đồng hồ; lặp 3 { tốc độ 18, đi 40, *chờ nhịp*; tốc độ 50, phải 360, *chờ nhịp*; tốc độ 18, lùi 40, *chờ nhịp* }. Khối *chờ nhịp* { tăng nhịp thêm 5; chờ đến khi đồng hồ > nhịp }.

**So sánh.** Chương trình múa ở tốc độ 50, không chờ đồng hồ, chỉ ngang hàng gấu trúc (lệch dưới 12 cm) 39 % thời gian. Có chờ đồng hồ: 100 %.

> Nói với học sinh: tập thể dục thì nghe tiếng hô chung, đừng nhìn chân bạn bên cạnh.

## Từ nguyên

- **Robot**: từ tiếng Séc *robota* "lao dịch, việc nặng", xuất hiện trong vở kịch *R.U.R.* của Karel Čapek (1920).
- **RoboCup**: ghép *robot* và *cup*, chiếc cúp trao cho đội thắng.
- **Cứu hộ** 救護: 救 (*cứu*) là giúp thoát nguy, 護 (*hộ*) là che chở. Tiếng Anh *rescue* qua tiếng Pháp cổ *rescourre*, gốc Latin *excutere* "giũ ra, giật ra": kéo ai đó ra khỏi chỗ nguy.
- **Đồng bộ** 同步: 同 (*đồng*) là cùng, 步 (*bộ*) là bước, tức "cùng bước". Tiếng Anh *synchronous* từ tiếng Hi Lạp *syn-* "cùng" và *khronos* "thời gian". Hán Việt nhìn vào bước chân, Hi Lạp nhìn vào thời gian.
- **Thủ môn** 守門: 守 (*thủ*) là giữ, 門 (*môn*) là cửa. Tiếng Anh *goalkeeper* cũng là "người giữ gôn".

## Kiểm tra

```
node scripts/code-mau/kiem-tra-code-mau.js 18-robocup-junior
node scripts/thu-thach/kiem-tra-bai.js 18-robocup-junior/01-hai-dau-xanh-quay-dau
```

## Nguồn luật

[Luật chung](https://robocup-junior.github.io/general-rules/main/general-rules.html) · [Rescue Line 2026 (bản nháp)](https://junior.robocup.org/wp-content/uploads/2026/01/RCJRescueLine2026-draft.pdf) · [Rescue Maze 2026](https://junior.robocup.org/wp-content/uploads/2026/02/RCJRescueMaze2026-final.pdf) · [Rescue Maze Entry 2026 (bản nháp)](https://junior.robocup.org/wp-content/uploads/2026/05/RCJRescueMazeEntry2026-draft1.pdf) · [Soccer](https://robocup-junior.github.io/soccer-rules/master/rules.html) · [OnStage](https://robocup-junior.github.io/onstage-rules/main/onstage_rules.html)
