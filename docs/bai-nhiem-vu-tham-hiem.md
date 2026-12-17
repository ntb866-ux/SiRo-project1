# Nhiệm vụ thám hiểm và cứu hộ (Chặng 9)

Tài liệu cho giáo viên. Sáu bài có cốt truyện trong thư mục `thu-thach/11-nhiem-vu-tham-hiem`, chế độ khối **Cơ bản**. Ý tưởng lấy từ các challenge trong giáo trình lập trình robot của CMU Robotics Academy (Vacuum, Investigate the Collapsed Building, Search for Ice / Ice Sample Collection, Detour Detection / Washed Out Roadway, Line Track Lap, Subterranean Challenge). Đề gốc nằm trên CS2N và phải đăng nhập mới xem được, nên sân, số đo và luật chấm ở đây là thiết kế riêng của Sân Robot Ảo, chỉ giữ tinh thần của từng bài.

Sân, vùng chấm và code mẫu sinh bằng `python3 scripts/san/tao-bai-nhiem-vu.py`. Kiểm tra code mẫu trên mọi phiên bản sân: `node scripts/code-mau/kiem-tra-code-mau.js 11-nhiem-vu-tham-hiem` (cần `python3 -m http.server 1337` trong `public/`).

Thứ tự trong chặng theo thứ tự unit của giáo trình gốc: cảm biến số, cảm biến tương tự, vòng lặp, rẽ nhánh, quyết định liên tục, dự án cuối.

| Bài | Ý lập trình | Cảm biến | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|
| 4. Robot hút bụi | đợi đến khi, lặp n lần, đi kiểu cắt cỏ | công tắc chạm | tín hiệu số; định luật III Newton | 3 |
| 5. Khảo sát tòa nhà sập | đợi đến khi (so sánh số), lặp n lần | siêu âm mũi | tín hiệu tương tự; quán tính làm xe dừng quá | 3 |
| 1. Thu mẫu băng trên sao Hỏa | vòng lặp lặp lại n lần, đợi đến khi | mắt dò line dưới gầm | suất phản chiếu (albedo), ngưỡng | 4 |
| 2. Đường vòng sau sạt lở | nếu … thì … không thì trong vòng lặp | siêu âm mũi | đo khoảng cách bằng tiếng vang | 4 |
| 6. Một vòng đường đua | lặp đến khi (và), nếu lồng nhau liên tục | 3 mắt dò line | điều khiển phản hồi (vòng kín) | 1 |
| 3. Thám hiểm hang ngầm (bài cuối khóa) | lặp đến khi, nếu lồng nhau, hoặc, chia bài toán | siêu âm + mắt dò line + bút vẽ | sóng vô tuyến bị đất đá chặn; cảm biến không cần ánh sáng | 3 |

Thứ tự trong danh sách bài: 4, 5, 1, 2, 6, 3 (trường `thuTu`; tên tệp giữ số cũ để không mất tiến độ học sinh). Mỗi lần bấm Chạy, sân chọn ngẫu nhiên một phiên bản, nên học sinh không đo sẵn quãng đường được mà phải dùng cảm biến. Dạy sau các chặng cảm biến màu, cảm biến khoảng cách và vòng lặp.

## Bài 1. Thu mẫu băng trên sao Hỏa

**Đề.** Xe tự hành đi dọc đường khảo sát trên nền đá bazan sẫm. Có 3 mảng băng (tấm trắng xanh 30 × 12 cm) ở vị trí khác nhau mỗi lượt. Xe phải dừng trên từng mảng, khoan 2 giây, rồi đi tiếp.

**Chấm sao.**
- 1 sao: đứng yên ít nhất 1,5 giây trên cả 3 mảng băng theo thứ tự, có dùng khối cảm biến. Đề nói "khoan 2 giây" nhưng chấm 1,5 giây vì sau khối "dừng" xe cần khoảng 0,3 giây mới đứng hẳn.
- 2 sao: không chạm tường, xong trong 45 giây.
- 3 sao: dùng vòng lặp, tối đa 7 khối.

**Code mẫu (6 khối, 3 sao trên cả 4 phiên bản, 10,7–11,6 s):** lặp lại 3 lần { chạy tới mãi; đợi đến khi độ sáng < 40; đợi đến khi độ sáng > 60; dừng; đợi 2 giây }. Xe: một mắt dò line dưới gầm ở giữa hai bánh, con quay.

**Số đo:** nền đá đọc khoảng 30, mảng băng gần 100. Ngưỡng 60 để thấy băng, 40 để biết đã ra khỏi băng (hai ngưỡng cách nhau gọi là **vùng trễ**, giúp số đo dao động quanh mép băng không làm xe đổi ý liên tục).

**Nguyên lí cho giáo viên.** Mắt dò line TCRT5000 gồm đèn LED hồng ngoại (bước sóng khoảng 950 nm) và tranzito quang đặt cạnh nhau. Đèn chiếu xuống, tranzito đo phần ánh sáng dội lên. Phần dội lên tỉ lệ với **suất phản chiếu** của bề mặt: đá bazan sẫm khoảng 0,15–0,25, băng và tuyết 0,5–0,9. Chương trình so số đo với một ngưỡng để biến đại lượng liên tục (độ sáng) thành quyết định có/không (đang trên băng hay không).

Từ nguyên: *albedo* là từ Latinh muộn, gốc *albus* ("trắng"), cùng gốc với *album* (thời La Mã là tấm bảng trắng để ghi thông báo). Johann Heinrich Lambert đưa từ này vào quang học năm 1760, trong sách Photometria. Tiếng Việt gọi **suất phản chiếu** hoặc **hệ số phản xạ** (phản 反 = quay lại, xạ 射 = chiếu tia); tiếng Pháp *albédo*, tiếng Trung 反照率 (phản chiếu suất).

Chuyện thật để kể: tháng 6/2008, tàu đổ bộ Phoenix của NASA đào rãnh ở vùng cực bắc sao Hỏa, thấy vài cục trắng sáng. Bốn ngày sau chúng biến mất: băng nước thăng hoa trong khí quyển rất loãng.

> Nói với học sinh: áo trắng hắt ánh nắng đi nên mặc mát, áo đen giữ lại nên nóng. Cảm biến của xe chiếu đèn xuống đất: chỗ nào hắt lại nhiều ánh sáng là băng.

**Lỗi thường gặp (đã chạy thử):**

| Học sinh làm | Kết quả |
|---|---|
| Quên "đợi đến khi độ sáng < 40": lặp { chạy; đợi sáng > 60; dừng; đợi 2 giây } | 0 sao: sau mảng 1, xe đang đứng trên băng nên "thấy băng" ngay và dừng mãi tại chỗ, báo "chưa vào mảng băng 2" |
| Đo sẵn quãng đường bằng "đi tới … cm" | Đúng một phiên bản, sai các phiên bản khác |

## Bài 2. Đường vòng sau sạt lở

**Đề.** Xe cứu trợ đi theo đường chính về làng. Hai đoạn đường giữa các ngã rẽ có thể bị đất đá chắn (4 phiên bản: không bị chặn, chặn đoạn 1, chặn đoạn 2, chặn cả hai). Ở mỗi ngã rẽ, siêu âm nhìn tới trước: bị chặn thì rẽ phải đi đường đất vòng, không thì đi thẳng. Bật sẵn "Hiện tia đo của cảm biến".

Số đo sân: xuất phát (−37,5; −85), ngã rẽ 1 ở y = −60, ngã rẽ 2 ở y = 5, cổng làng ở y = 70 (cách nhau 65 cm). Đường vòng ở x = 12,5, cách đường chính 50 cm.

**Chấm sao.**
- 1 sao: dừng ở cổng làng.
- 2 sao: không chạm đất đá hay tường, **không đi đường vòng khi đoạn đó thông** (vùng cấm ẩn trên đường vòng, chỉ bật ở phiên bản đoạn đó thông).
- 3 sao: dùng vòng lặp và "nếu … thì … không thì", tối đa 12 khối.

**Code mẫu (11 khối, 3 sao cả 4 phiên bản, 15–50 s):** đi tới 25; lặp lại 2 lần { nếu khoảng cách < 40 thì [quay phải 90, đi 50, quay trái 90, đi 65, quay trái 90, đi 50, quay phải 90] không thì [đi tới 65] }. Xe: siêu âm giá mũi, con quay.

**Số đo:** ở ngã rẽ, đường bị chặn thì siêu âm đọc khoảng 15–20 cm; thông thì từ 70 cm trở lên. Ngưỡng 40 cm nằm giữa hai nhóm.

**Nguyên lí cho giáo viên.** Cảm biến HC-SR04 phát 8 xung siêu âm 40 kHz rồi đo thời gian t tới khi nghe tiếng vang. Âm thanh đi tới vật rồi về nên quãng đường gấp đôi: d = v·t/2, với v ≈ 343 m/s ở 20 °C (v tăng khoảng 0,6 m/s mỗi độ C). Vật cách 17 cm thì t ≈ 1 ms. Sóng âm phản xạ tốt trên mặt cứng, gần vuông góc với tia; mặt quá xiên (trên khoảng 45°) dội tiếng vang đi chỗ khác và cảm biến không thấy, nên xe phải nhìn thẳng vào đống đất ở ngã rẽ.

Ý lập trình là **rẽ nhánh**: một điều kiện, hai cách làm. Vì câu hỏi ở hai ngã rẽ giống hệt nhau và sau mỗi nhánh xe đều đứng ở ngã rẽ kế tiếp, đặt khối "nếu" trong vòng lặp 2 lần là đủ. Chỉ ra cho học sinh điều kiện bất biến này: "đầu mỗi lần lặp, xe đứng ở một ngã rẽ, mũi chỉ lên".

Từ nguyên: *siêu âm* = siêu 超 (vượt quá) + âm 音 (tiếng), dịch từ tiếng Anh *ultrasound* (Latinh *ultra* "vượt quá, bên kia"); tiếng Pháp *ultrason*, tiếng Trung 超声波. "Vượt quá" ở đây là vượt quá ngưỡng nghe của tai người (khoảng 20 kHz). Định vị bằng tiếng vang (*echolocation*, chữ do Donald Griffin đặt năm 1944 khi nghiên cứu dơi) là cùng nguyên lí.

> Nói với học sinh: hét vào vách núi rồi chờ tiếng vọng. Vách càng xa, tiếng vọng về càng lâu. Cảm biến làm y như vậy nhưng nhanh hơn một nghìn lần.

**Lỗi thường gặp (đã chạy thử):**

| Học sinh làm | Kết quả |
|---|---|
| Luôn đi thẳng: đi 25; lặp 2 lần { đi 65 } | Phiên bản thông: 2 sao (thiếu khối nếu). Phiên bản bị chặn: 0 sao, xe húc vào đất đá |
| Luôn đi đường vòng (không dùng cảm biến) | 1 sao: tới làng nhưng đi vòng cả khi đường thông |

## Bài 3. Thám hiểm hang ngầm (bài cuối khóa)

**Đề.** Sân 4 × 4 ô hang, mỗi ô 50 cm, nền đá tối. Đường hầm không rẽ nhánh, đi qua 12–14 ô, có 3 phiên bản hình dạng. Ô cuối có ba lô cứu hộ màu cam (tấm 30 × 30 cm). Ba phần: (1) vào cửa hầm (ô ngay trên ô xuất phát) đứng yên 2 giây để thả trạm tiếp sóng; (2) tự lái trong hầm bằng siêu âm; (3) nhận ra ba lô bằng mắt dò line và dừng trên nó, hạ bút để vẽ bản đồ.

**Chấm sao.**
- 1 sao: dừng trên ba lô (tâm xe trong ô 46 × 46 cm quanh ba lô).
- 2 sao: đứng yên ít nhất 1,5 giây ở cửa hầm, không chạm vách đá.
- 3 sao: dùng khối hạ bút, khối khoảng cách siêu âm và khối mắt dò line, tối đa 14 khối.

**Code mẫu (11 khối, 3 sao cả 3 phiên bản, 43–56 s):**

```
hạ bút
đi tới 50 cm
đợi 2 giây
lặp lại cho đến khi độ sáng > 60
    chạy tới mãi
    đợi đến khi (khoảng cách < 12) hoặc (độ sáng > 60)
    dừng
    nếu độ sáng < 60 thì
        quay phải 90
        nếu khoảng cách < 30 thì quay trái 180
```

Xe: siêu âm giá mũi, một mắt dò line dưới gầm (x = 0, z = 4 cm: ống bút chiếm chính giữa gầm nên mắt dời lên trước 4 cm), bút vẽ, con quay.

Thử thêm: bỏ "hoặc (độ sáng > 60)" vẫn được 3 sao (ô ba lô là ngõ cụt, xe chạy tới vách rồi mới đọc độ sáng). Bản có "hoặc" dừng sớm hơn, ngay khi thấy ba lô, và vẫn đúng nếu ba lô nằm giữa một đoạn hầm. Đây là chỗ tốt để hỏi học sinh: "chương trình của bạn còn đúng không nếu ba lô không ở ngõ cụt?"

**Nguyên lí cho giáo viên.**
- *Trạm tiếp sóng.* Sóng vô tuyến (wifi 2,4 GHz, sóng điện thoại) là sóng điện từ. Đất đá, nhất là đá ẩm có muối khoáng, dẫn điện một phần nên hấp thụ năng lượng sóng; cường độ giảm theo hàm mũ với bề dày lớp đá (độ sâu xuyên thấu chỉ cỡ vài cm đến vài m tuỳ loại đá và tần số). Vì vậy trong hang chỉ cần khuất một khúc quanh là mất liên lạc. Cuộc thi DARPA Subterranean Challenge (2018–2021) yêu cầu robot tự thả các nút mạng nhỏ dọc đường để nối liên lạc về trạm ngoài cửa hang.
- *Cảm biến không cần ánh sáng.* Siêu âm dùng sóng âm; mắt dò line tự mang đèn hồng ngoại. Cả hai đều chạy được trong hang tối. Ba lô cam hắt hồng ngoại mạnh (đọc khoảng 90), đá tối hắt yếu (khoảng 20).
- *Thuật toán.* Trong một đường hầm không rẽ nhánh, ở mỗi khúc quanh chỉ có một lối đi tiếp. Quy tắc "quay phải nhìn; phải là vách thì quay hẳn sang trái" luôn tìm ra lối đó, nên chương trình đúng với mọi hình dạng hầm. Hầm có ngã ba thì cần quy tắc bám tường (xem bài "Mê cung nhiều lối" ở chặng cảm biến khoảng cách).
- *Lặp cải tiến.* Gợi ý đầu tiên hướng học sinh làm từng phần, chạy thử từng phần. Đây là cách các đội robot thật làm, và là ý chính của bài cuối khóa.

Từ nguyên: tiếng Anh *subterranean* từ Latinh *sub* (dưới) + *terra* (đất), nghĩa "dưới lòng đất"; tiếng Pháp *souterrain*. Tiếng Việt *hang ngầm*, *địa đạo* (địa 地 = đất, đạo 道 = đường), tiếng Trung 地下.

> Nói với học sinh: bịt mắt đi trong hành lang, bạn đưa tay ra trước, chạm tường thì xoay người thử bên phải, bên phải cũng là tường thì quay hẳn sang trái. Xe của bạn "đưa tay" bằng tiếng vang.

**Lỗi thường gặp (đã chạy thử):**

| Học sinh làm | Kết quả |
|---|---|
| Quên "đợi 2 giây" ở cửa hầm | 2 sao (1 và 3): báo chỉ đứng yên 0,2–0,3 giây ở cửa hầm |
| Mắt dò line đặt giữa gầm cùng chỗ bút | Bảng lắp ráp không cho, báo đụng ống giữ bút |

## Bài 4. Robot hút bụi

**Đề.** Phòng khách sàn gỗ, tường trái ở x = −75, tường dưới ở y = −90, ghế sofa chắn phía trên ở y = 30, 50 hoặc 70 tùy phiên bản. Robot chỉ có công tắc chạm có tấm cản ở mũi, phải đi kiểu cắt cỏ 6 làn (mỗi làn 25 cm) để qua cả 4 vết bụi. Vết bụi gần ghế đổi chỗ theo phiên bản, nên đi theo quãng đo sẵn sẽ không qua được.

**Chấm sao.**
- 1 sao: đi qua cả 4 vết bụi (không cần theo thứ tự), có dùng khối cảm biến chạm.
- 2 sao: xong trong 120 giây.
- 3 sao: dùng vòng lặp, tối đa 16 khối.

Bài này **không** có tiêu chí "không chạm tường": robot dùng chính việc đâm vào tường để biết hết làn.

**Code mẫu (15 khối, 3 sao cả 3 phiên bản, 76–84 s):** lặp lại 3 lần { chạy tới mãi; đợi đến khi đang chạm; dừng; lùi 5; quay phải 90; đi tới 25; quay phải 90; chạy tới mãi; đợi đến khi đang chạm; dừng; lùi 5; quay trái 90; đi tới 25; quay trái 90 }. Bỏ hai khối "lùi 5" vẫn 3 sao (13 khối, 66–74 s): xe quay được ngay sát tường vì tâm quay cách tường hơn 15 cm. Khối lùi vẫn nên giữ khi dạy, vì robot thật có thể kẹt bánh khi quay sát tường.

**Nguyên lí cho giáo viên.** Công tắc hành trình (microswitch) có lá tiếp điểm và lò xo. Tấm cản bị ép thì tiếp điểm đóng, mạch đọc mức điện áp cao, chương trình nhận "đang chạm"; thả ra lò xo đẩy tiếp điểm mở. Chỉ có hai trạng thái nên là tín hiệu **số** (digital, từ Latinh *digitus* "ngón tay", vì người xưa đếm bằng ngón tay: tín hiệu chỉ nhận những giá trị đếm được). Lực đóng công tắc là phản lực của ghế lên tấm cản, bằng và ngược chiều lực tấm cản ép vào ghế (định luật III Newton).

> Nói với học sinh: đi trong phòng tối, bạn giơ tay ra trước, chạm tường mới biết tới nơi. Tay chỉ báo "chạm" hay "chưa chạm".

## Bài 5. Khảo sát tòa nhà sập

**Đề.** Ba khối nhà đổ (hộp xám có gạch vụn trên đỉnh) ở phía bắc, đông, nam của đường đi; khoảng cách tới từng tòa đổi theo phiên bản. Xe chạy tới tòa phía bắc, dừng cách 8–12 cm, đứng 2 giây chụp ảnh, quay phải 90° sang tòa phía đông, rồi tòa phía nam.

**Chấm sao.**
- 1 sao: đứng yên ít nhất 1,5 giây trước cả 3 tòa theo thứ tự, khi siêu âm cách mặt tòa từ 3 đến 25 cm.
- 2 sao: không chạm tòa nào.
- 3 sao: đứng yên 1,5 giây ở khoảng 8–12 cm trước cả 3 tòa, dùng vòng lặp, tối đa 6 khối.

Vùng chấm tính từ số đo: siêu âm của xe nằm trước điểm giữa hai bánh 13,5 cm (đo trên sân: tâm xe cách mặt vật 25,5 cm thì siêu âm đọc 12,0 cm).

**Code mẫu (6 khối, 3 sao cả 3 phiên bản, 18–20 s):** lặp lại 3 lần { chạy tới mãi; đợi đến khi khoảng cách < 10; dừng; đợi 2 giây; quay phải 90 }. Với ngưỡng 10 cm, xe đứng ở khoảng 8,7 cm.

**Nguyên lí cho giáo viên.** Siêu âm cho số đo **tương tự** (analog, từ Hi Lạp *analogos* "tương ứng, cùng tỉ lệ"): số đo biến thiên liên tục theo khoảng cách thật, khác công tắc chạm chỉ có 0 và 1. Vì vậy xe biết "còn bao xa" và dừng ở khoảng chọn trước. Xe dừng quá ngưỡng 1–1,5 cm vì hai lí do: chương trình đọc cảm biến từng lần cách nhau một khoảng thời gian (trong lúc đó xe vẫn đi), và sau lệnh dừng xe còn **quán tính**. Có thể cho học sinh thử tốc độ khác nhau rồi ghi chỗ dừng, để thấy chạy nhanh thì trôi xa hơn.

> Nói với học sinh: công tắc chạm như hỏi "tới chưa?" và chỉ nghe "chưa, chưa, rồi!". Siêu âm như hỏi "còn bao xa?" và nghe "30 cm, 20 cm, 10 cm".

## Bài 6. Một vòng đường đua

**Đề.** Đường đua khép kín vạch đen 2 cm (hình chữ nhật 140 × 110 cm bo góc bán kính 35 cm), vạch xuất phát đen dày 4 cm, dài 14 cm cắt ngang cạnh dưới ở x = −30. Xe đứng ngay sau vạch, mũi sang phải. Chạy đúng một vòng ngược chiều kim đồng hồ và dừng ở vạch.

**Chấm sao.**
- 1 sao: đi qua cạnh phải, cạnh trên, cạnh trái theo thứ tự, rồi dừng ở vạch xuất phát.
- 2 sao: dùng ít nhất 2 mắt dò line.
- 3 sao: xong một vòng trong 40 giây.

**Code mẫu (7 khối, 3 sao, 26,8 s):** lặp lại cho đến khi (trái < 50) và (phải < 50) { nếu trái < 50 thì bánh −15, 30; không thì nếu phải < 50 thì bánh 30, −15; không thì bánh 30, 30 }; dừng. Xe: 3 mắt dò line dưới gầm (x = −3, 0, 3; z = 4).

**Nguyên lí cho giáo viên.** Dò line là **điều khiển phản hồi** (vòng kín): đo, so với mục tiêu, sửa, rồi đo lại kết quả của chính lần sửa đó. Ở đây là điều khiển bật/tắt (bang-bang): chỉ có ba mức lái (rẽ trái, thẳng, rẽ phải), nên xe lắc nhẹ quanh vạch. Muốn mượt hơn thì lái tỉ lệ với độ lệch (điều khiển P), có thể làm bài mở rộng cho học sinh khá. Điều kiện thoát vòng lặp dùng hình học: hai mắt ngoài cách nhau 6 cm, vạch đường chỉ 2 cm, nên chỉ thanh xuất phát dày mới phủ cả hai mắt.

Từ nguyên: *feedback* (tiếng Anh, đầu thế kỉ 20, ban đầu trong kĩ thuật điện tử radio) = *feed* (cho ăn, cấp vào) + *back* (ngược lại): một phần đầu ra được cấp ngược về đầu vào. Tiếng Việt *phản hồi* (phản 反 = ngược lại, hồi 回 = quay về), tiếng Trung 反馈 (phản quỹ, "đưa trả lại"), tiếng Pháp *rétroaction*.

> Nói với học sinh: đi xe đạp trên lề hẹp, thấy lệch trái thì lái sang phải một chút, lệch phải thì lái sang trái. Mắt nhìn, tay sửa, liên tục.

**Lỗi thường gặp (đã chạy thử, bài 4–6):**

| Học sinh làm | Kết quả |
|---|---|
| Bài 5: đợi 1 giây thay vì 2 giây | 0 sao: xe chỉ đứng yên khoảng 0,7 giây trước mỗi tòa (mất khoảng 0,3 giây để dừng hẳn) |
| Bài 5: ngưỡng quá nhỏ, khoảng cách < 4 | 0 sao: xe không đứng yên được trước tòa nhà nào |
| Bài 6: thoát vòng lặp khi mắt **giữa** thấy đen | 0 sao, dừng ngay sau 0,5 giây: xe đứng trên vạch đường nên mắt giữa đã thấy đen từ đầu |

## Gợi ý xếp buổi học

| Buổi | Nội dung |
|---|---|
| 1 | Bài 4 và 5: so sánh cảm biến số (công tắc) và cảm biến tương tự (siêu âm). Cho học sinh bật tắt một công tắc đèn rồi xoay núm chỉnh âm lượng để thấy khác biệt. |
| 2 | Bài 1. Mở đầu bằng thí nghiệm áo trắng áo đen hoặc soi đèn pin lên giấy trắng và giấy đen. Cho học sinh tự đọc biểu đồ độ sáng để chọn ngưỡng. |
| 3 | Bài 2. Đo thời gian tiếng vọng (vỗ tay trước một bức tường lớn cách 50 m, tiếng vọng về sau khoảng 0,3 s). Vẽ sơ đồ khối "nếu" trên bảng trước khi lập trình. |
| 4 | Bài 6. Thi chạy một vòng nhanh nhất, rồi bàn: vì sao chạy nhanh hơn thì dễ văng khỏi vạch? |
| 5–6 | Bài 3 theo nhóm: mỗi nhóm nộp bản đồ hầm (ảnh chụp nét bút) và kể lại các lần sửa chương trình. |
