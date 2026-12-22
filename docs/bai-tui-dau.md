# Chặng 13 · Thi túi đậu tự động

Tài liệu cho giáo viên. Bốn bài lấy **ý tưởng** từ trò chơi mùa 2026–2027 của một giải robot quốc tế cho học sinh THCS, phần thi xe tự chạy theo chương trình. Đề bài, sân, số đo và luật chấm đều tự viết, không dùng tên, hình hay câu chữ của giải.

Sinh bài: `python3 scripts/san/tao-bai-tui-dau.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 15-thi-tui-dau`. Lời giải sai thường gặp: `SIRO_ROBOT='co-ban&xe=mau' node scripts/thu-thach/kiem-tra-bai.js <mã bài đầy đủ>`.

| Bài | Ý từ luật thi | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân | Một lượt đúng |
|---|---|---|---|---|---|---|
| `01` Mỗi chuyến một túi | mỗi lần chỉ mang một túi, nạp túi khi vùng trống | 6, 7 | vòng lặp, biến giảm dần | chu kì, nam châm điện | 1 | 87 giây |
| `02` Bậc cao trước | bậc càng cao càng nhiều điểm, bậc cao nhất chỉ nhận túi vàng | 7, 8 | công thức theo biến đếm | hàm bậc nhất, công, thế năng | 1 | 65 giây |
| `03` Đúng màu, đúng tháp | túi phải cùng màu với tháp | 7, 8 | nếu lồng nhau, biến | phản xạ màu, cường độ sáng theo khoảng cách | 6 | 69 giây |
| `04` Còn kịp một chuyến nữa không? | hết giờ thì xe phải nhả túi | 8, 9 | lặp lại đến khi, đồng hồ, chờ đến khi | đo thời gian, hệ số an toàn | 5 | 77–92 giây |

## Khác gì với luật thi thật

- Điểm từng bậc (sàn 1, rồi 3, 6, 12, 16), luật một túi mỗi chuyến, túi cùng màu với đích, bậc cao nhất chỉ nhận túi vàng: **giống** luật mùa này.
- Lượt thi thật dài **60 giây**. Xe mô phỏng chạy chậm và phanh êm hơn, nên các bài cho 75 đến 105 giây.
- Sân thật 6 × 8 feet (khoảng 1,8 × 2,4 m), có hai kim tự tháp ở hai góc. Sân của bài nhỏ hơn, các bậc xếp thành vòng cung cách đều chỗ xe đứng để học sinh tập trung vào thuật toán.
- Túi thật là túi vải nhồi hạt, xe thật gắp bằng con lăn hoặc kẹp. Túi trong bài là khối có miếng sắt để dùng nam châm điện.
- Độ cao các bậc và bố trí sân thật **không** được mô phỏng. Đội đi thi phải đọc luật gốc.

## Mỗi chuyến một túi

**Đáp án (18 khối).** C tới 500, quãng = 42; lặp 4 lần { đi 20, C tới 360, D 100 %, C tới 500, lùi 20, trái 90, đi quãng, C tới 360, dừng D, chờ 0,3, C tới 500, lùi quãng, phải 90, quãng tăng −6 }.

**Từ nguyên.** *Chu kì* là 週期: 週 (*chu*) là một vòng, 期 (*kì*) là khoảng thời gian hẹn trước. Tiếng Anh *period* từ tiếng Hi Lạp *peri-* "quanh" + *hodos* "đường đi": đi hết một vòng. Tiếng Pháp *période*, tiếng Đức *Periode* cùng gốc.

> Nói với học sinh: xếp ghế vào hội trường thì xếp hàng trong cùng trước, kẻo tự chặn lối của mình.

| Học sinh làm | Kết quả |
|---|---|
| Viết riêng bốn chuyến | 2 sao |
| Chuyến nào cũng đi 42 cm | 1 sao: túi sau đẩy túi trước ra khỏi ô |
| Quên bật nam châm | 0 sao |

## Bậc cao trước

**Đáp án.** C tới 500, bậc = 4; lặp 3 lần { đi 20, C tới 360, D 100 %, C tới 850, lùi 20, phải 60 + 40 × bậc, đi 20, C tới 355 + 115 × bậc, dừng D, chờ 0,3, C tới 850, lùi 20, trái 60 + 40 × bậc, bậc tăng −1 }.

**Từ nguyên.** *Chiến lược* là 戰略: 戰 (*chiến*) là đánh trận, 略 (*lược*) là mưu tính phần chính. Tiếng Anh *strategy* từ tiếng Hi Lạp *strategos* "người chỉ huy quân", ghép từ *stratos* "đạo quân" và *agein* "dẫn dắt". Hai nơi đều lấy hình ảnh vị tướng chọn việc chính trước.

> Nói với học sinh: còn 15 phút mà còn ba câu 3 điểm, 2 điểm, 1 điểm, câu nào cũng mất 7 phút. Làm câu nào trước?

**Câu hỏi thảo luận.** Nếu bậc 4 xa gấp ba lần thì có nên làm trước không? Khi đó phải so **điểm chia cho thời gian**, không chỉ so điểm.

| Học sinh làm | Kết quả |
|---|---|
| Viết riêng ba chuyến | 2 sao |
| Đi từ bậc 1 lên | 1 sao: được 21 điểm thì hết giờ |
| Quên dừng nam châm | 0 sao: túi theo nam châm về |

## Đúng màu, đúng tháp

**Đáp án (26 khối).** Lặp 3 lần { đi 18; nếu thấy đỏ thì góc = 120, cao = 700; không thì nếu thấy xanh dương thì góc = 240, cao = 700; không thì góc = 180, cao = 815; đi 2, lấy túi, lùi 20, phải góc, đi 20, C tới cao, nhả, lùi 20, trái góc, C về 420 }.

**Từ nguyên.** *Tháp* là 塔, tiếng Hán phiên âm từ tiếng Phạn *stūpa* "gò, đống đắp cao". Tiếng Anh *pyramid* từ tiếng Hi Lạp *pyramis*; có thuyết cho rằng từ này vốn chỉ một loại bánh lúa mì hình chóp. *Kim tự tháp* 金字塔 nghĩa là tháp có dáng chữ 金 (*kim*).

> Nói với học sinh: người phát thư đọc địa chỉ một lần, rồi việc đưa thư thì nhà nào cũng như nhau.

| Học sinh làm | Kết quả |
|---|---|
| Viết theo một thứ tự đoán sẵn | 0 sao khi gặp thứ tự khác |
| Hỏi màu khi còn ở xa | 1 sao: túi nào cũng đi vào nhánh cuối (vàng) |

## Còn kịp một chuyến nữa không?

**Đáp án (22 khối).** Đặt lại đồng hồ, C tới 420, góc = 120; lặp lại đến khi đồng hồ > 72 { đi 18, chờ đến khi thấy đỏ, đi 2, lấy túi, lùi 20, phải góc, đi 20, C tới 700, nhả, lùi 20, trái góc, C về 420, góc tăng 30 }.

Người nạp nhanh thì được bốn túi, người nạp chậm thì ba túi. Cả hai đều có thể đạt 3 sao.

**Từ nguyên.** *Đồng hồ* 銅壺 vốn là cái **bình bằng đồng**: ngày xưa đo giờ bằng nước nhỏ giọt từ bình đồng. Tiếng Anh *clock* từ tiếng Latin *clocca* "cái chuông", vì đồng hồ tháp báo giờ bằng chuông. Tiếng Việt nhớ cách đo, tiếng Anh nhớ cách báo.

> Nói với học sinh: còn 10 phút vào học, mua bánh mất 6 phút, hôm đông thì 12 phút. Bạn có đi không?

| Học sinh làm | Kết quả |
|---|---|
| Lặp 3 lần, gặp người nạp nhanh | 2 sao: còn thừa giờ cho một chuyến |
| Lặp 4 lần, gặp người nạp chậm | 1 sao: hết giờ giữa đường |
| Tính theo chuyến nhanh (đồng hồ > 82) | có lượt 3 sao, có lượt 1 sao |
