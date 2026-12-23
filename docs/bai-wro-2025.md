# Chặng 11 · Luyện đề WRO: mùa 2025

Quy ước chung ở [bai-wro.md](bai-wro.md). Bốn bài lấy **ý tưởng** từ đề RoboMission 2025: nhóm Elementary là vệ tinh và rác vũ trụ, nhóm Junior là căn cứ trên Sao Hỏa. Đề bài, sân, số đo và luật chấm đều tự viết.

Sinh bài: `python3 scripts/san/tao-bai-wro-2025.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2025`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân | Một lượt đúng |
|---|---|---|---|---|---|---|
| `2025-e1` Đưa vệ tinh lên quỹ đạo | đưa vệ tinh về quỹ đạo cùng màu | 6, 7 | đổi màu thành số, số 0 là "không có" | tỉ lệ thuận, trọng lực | 3 | khoảng 130 s |
| `2025-e2` Dọn rác vũ trụ | đem ba mảnh rác về ô xuất phát | 6, 7 | khối tự tạo có hai tham số | góc và khoảng cách, quán tính | 1 | khoảng 50 s |
| `2025-j1` Đưa mẫu đá về phòng thí nghiệm | đưa bốn mẫu về phòng cùng màu | 8, 9 | vòng lặp lồng nhau, hai biến dấu | bốn góc phần tư, sắt oxit | 3 | khoảng 200 s |
| `2025-j2` Chở nước cho nhà kính | đưa hai bình nước vào bể chứa | 8, 9 | đo một lần, dùng hai lần | sóng âm, trọng lượng P = mg | 4 | khoảng 55 s |

Chưa làm thành bài: phóng tên lửa theo ray, tiếp nhiên liệu (Elementary); mở tấm pin của xe thám hiểm, thu máy bay không người lái, vượt địa hình gồ ghề (Junior).

## Đưa vệ tinh lên quỹ đạo

**Đáp án.** Giơ lồng; lặp 5 lần { đi 14, bậc = 0, đỏ thì bậc = 1, vàng 2, xanh lá 3, xanh dương 4; nếu bậc > 0 { đi 9, hạ lồng, đi 22 × bậc, giơ lồng, lùi 22 × bậc, lùi 9 }; lùi 14, phải 90, đi 25, trái 90 }.

**Từ nguyên.** *Vệ tinh* là 衛星: 衛 (*vệ*) là canh giữ, 星 (*tinh*) là sao, tức "ngôi sao canh giữ" bên hành tinh. Tiếng Anh *satellite* từ tiếng Latin *satelles* "người hầu, người hộ vệ", nên hai thứ tiếng dùng cùng một hình ảnh. *Quỹ đạo* là 軌道: 軌 (*quỹ*) là vết bánh xe, 道 (*đạo*) là đường. Tiếng Anh *orbit* từ tiếng Latin *orbita*, cũng nghĩa là "vết bánh xe".

> Nói với học sinh: quay viên bi buộc dây quanh đầu. Trọng lực là sợi dây vô hình giữ vệ tinh.

| Học sinh làm | Kết quả |
|---|---|
| Đẩy lên quỹ đạo 1, không đọc màu | 0 sao |
| Không đặt lại bậc = 0 ở mỗi chỗ | tới chỗ trống vẫn nhớ màu cũ, xe đi đẩy chỗ không có gì |

## Dọn rác vũ trụ

**Đáp án.** Khối *lấy rác (góc, xa)* { phải góc, đi xa − 17, hạ lồng, lùi xa − 21, giơ lồng, lùi 4, trái góc }. Gọi với (40, 70), (120, 55), (−90, 80).

**Vì sao lùi hai lần?** Thả rác khi xe còn cách tâm trạm 4 cm, để mảnh rác nằm cách tâm 21 cm. Thả ngay ở tâm thì rác nằm sát mũi xe, quay xe dễ hất nó đi.

**Từ nguyên.** *Quán tính* là 慣性: 慣 (*quán*) là thói quen, 性 (*tính*) là tính chất, tức "tính giữ thói quen". Tiếng Anh *inertia* từ tiếng Latin *iners* "ì, không hoạt động". *Radar* là chữ viết tắt của *radio detection and ranging*, nghĩa là dò tìm và đo xa bằng sóng vô tuyến.

> Nói với học sinh: chỉ đường cho bạn đang bịt mắt thì cần hai điều: quay bao nhiêu và đi mấy bước.

| Học sinh làm | Kết quả |
|---|---|
| Viết ba lần, không tạo khối | 2 sao |
| Chỉ lấy mảnh 1 | 1 sao |
| Quên hạ lồng | 0 sao |
| Quên trừ 17 cm (chỉ thử với mảnh 1) | mũi xe húc mảnh rác đi trước rồi lồng vẫn trùm được: có điểm nhờ may |

## Đưa mẫu đá Sao Hỏa về phòng thí nghiệm

**Đáp án.** x = −30, bên = 1; lặp 3 { lặp 2 { đi 14, ngang = 0, màu nào thì đặt (ngang, dọc) màu đó; nếu ngang = 0 thì lùi 14, không thì { đi 10, hạ lồng, lùi 24, *giao mẫu* }; phải 180, bên = −1 × bên }; phải 90, đi 30, trái 90, x tăng 30 }.

Khối *giao mẫu* { phải 90 × bên, đi 75 × ngang − x, trái 90 × dọc, đi 23, giơ lồng, lùi 23, phải 90 × dọc, lùi 75 × ngang − x, trái 90 × bên }.

| Phòng | đỏ | vàng | xanh lá | xanh dương |
|---|---|---|---|---|
| ngang | −1 | 1 | −1 | 1 |
| dọc | 1 | 1 | −1 | −1 |

**Từ nguyên.** *Hỏa tinh* là 火星: 火 (*hỏa*) là lửa, 星 (*tinh*) là sao, vì hành tinh này đỏ như lửa. Phương Tây gọi là *Mars*, tên thần chiến tranh La Mã, vì màu đỏ gợi tới máu. Hai nền văn hóa cùng nhìn một màu mà đặt hai tên.

> Nói với học sinh: muốn chỉ một góc lớp thì trả lời hai câu: trái hay phải, trên hay dưới.

| Học sinh làm | Kết quả |
|---|---|
| Đem mọi mẫu về một phòng, không đọc màu | 0 sao |
| Quên đổi dấu biến *bên* | mẫu lấy ở hàng dưới bị đưa sai phía |

Bài này khó nhất mùa. Nên cho học sinh làm trước bài `2026-e2` (một chiều) rồi mới sang hai chiều.

## Chở nước cho nhà kính Sao Hỏa

**Đáp án.** C tới 590; lặp 2 lần { phải 90, xa = khoảng cách siêu âm, đi xa, C tới 360, D 100 %, C tới 590, lùi xa, phải 90, đi 30, C tới 370, dừng D, chờ 0,5, C tới 590, lùi 30 }.

**Từ nguyên.** *Siêu âm* là 超音: 超 (*siêu*) là vượt qua, 音 (*âm*) là tiếng. Tiếng Anh *ultrasound* ghép tiếng Latin *ultra* "vượt quá" với *sound*. Cả hai đều chỉ âm vượt quá ngưỡng tai người nghe được, khoảng 20 000 Hz. *Trọng lượng* 重量 là độ nặng, còn *khối lượng* 塊量 là lượng chất trong một khối. Tiếng Anh cũng tách *weight* và *mass*.

> Nói với học sinh: hét vào vách núi, tiếng vọng về càng muộn thì núi càng xa.

| Học sinh làm | Kết quả |
|---|---|
| Viết hai lần, không vòng lặp | 2 sao |
| Chỉ chở thùng bên phải | 1 sao |
| Đi quãng cố định, không đo | 0 sao |

Hai điều cần biết khi sửa bài này:

- Siêu âm lắp ở mũi làm thanh trượt đi ngắn lại: cảm biến cao 9,4 cm thì cổng C chỉ tới khoảng 430°, cao 10,6 cm thì tới khoảng 600°. Vì vậy thành bể chỉ cao 0,8 cm.
- Thùng thấp hơn cảm biến nên phải đủ xa mới lọt vào chùm siêu âm. Thùng cách tâm sân 74 cm trở lên thì cảm biến thấy thùng, 62 cm trở xuống thì chỉ thấy tháp phía sau. Bốn phiên bản đều đặt từ 76 cm.
