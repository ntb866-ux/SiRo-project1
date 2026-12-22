# Mười hai bài lấy ý từ các giáo trình robot của CMU

Tài liệu cho giáo viên. Ý tưởng lấy từ các challenge trong giáo trình EV3, V5, SPIKE, LEGO CS & AI, Arduino và Jetson của CMU Robotics Academy. Đề, sân, số đo, cốt truyện và luật chấm là thiết kế riêng của Sân Robot Ảo.

Sinh bằng `python3 scripts/san/tao-12-bai-cmu.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js <phần mã bài>`. Lời giải sai thường gặp: `SIRO_ROBOT='co-ban&xe=mau' node scripts/thu-thach/kiem-tra-bai.js <mã bài đầy đủ>`.

| Bài | Ý từ CMU | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|
| `01/09` Mời bánh từng bạn | Snack Time | lặp n lần | góc ở tâm, vận tốc góc | 1 |
| `03-hieu-chinh/09` Len rừng gạt ổ sâu | Squash the Lanternflies | lặp, hai bánh khác tốc độ | chu vi, cung đồng tâm, vi sai | 1 |
| `03-cam-bien-…/53` Vườn cây có vật cản | Obstacle Orchard | biến đếm bước, khối tự tạo | vòng hở và vòng kín, độ dời | 5 |
| `03-cam-bien-…/54` Đi tuần quanh kho | Square Lap 3 | lặp đến khi | lấy mẫu, tiếng vang | 5 |
| `09-do-line/do-line-bon-vong-banh` | Track Line for Rotation | đọc bộ đếm hai bánh | bộ đếm vòng, odometry | 2 |
| `11/12` Tay dò công tắc trên cao | Arm Position | chờ đến khi, dừng động cơ | công tắc hành trình, phản hồi | 4 |
| `11/13` Tập thể dục qua gương | Mirroring Movement | khối tự tạo, trừu tượng hoá | gương phẳng | 1 |
| `11/14` Giao hàng lên ba bệ | Delivery Route | khối có tham số | tỉ lệ thuận, công, thế năng | 1 |
| `11/15` Mang thuốc qua mê cung | Maze Challenge | lập kế hoạch đường đi | tìm đường ngắn nhất, tầm vươn | 1 |
| `11/16` Camera tìm ô đỗ trống | The Parking Challenge | chờ đến khi, ngưỡng | buồng tối, trục chính | 4 |
| `11/17` Hút bụi ban đêm | Nighttime Vacuum | nếu lồng nhau | hiệu ứng quang điện trong, ngưỡng | 4 |
| `11/18` Đèn hiệu Morse | Morse Code | khối có tham số, vòng lặp | mã hoá bằng thời gian, sự lưu ảnh | 1 |

Phần giải thích nguyên lí và cách nói với học sinh nằm sẵn trong từng bài (mục "Nguyên lí"). Tài liệu này ghi thêm đáp án, từ nguyên và lỗi thường gặp. Các lỗi trong bảng đều đã chạy thử trên sân.

## Mời bánh từng bạn

**Đáp án (4 khối).** Lặp lại 5 lần { quay phải 72, bíp, chờ 1 giây }.

**Từ nguyên.** *Degree* từ tiếng Latin *de-* + *gradus* "bước, bậc": góc chia thành từng bậc. Tiếng Hán 度 (*độ*) vốn nghĩa là thước đo, tiếng Việt mượn nguyên âm Hán Việt. Số 360 đến từ người Babylon, dùng hệ đếm cơ số 60.

> Nói với học sinh: cắt bánh sinh nhật tròn cho năm bạn, mỗi lần quay robot đi qua đúng một miếng.

| Học sinh làm | Kết quả |
|---|---|
| Quay 60° (chia nhầm cho 6) | 0 sao: lệch dần, tới bạn thứ hai đã sai |
| Quay liền, không chờ | 0 sao: chưa kịp nhìn bạn nào |
| Quay trái | 0 sao: sai thứ tự |

## Len rừng gạt ổ sâu

**Đáp án (3 khối).** Lặp lại 2 lần { quay bánh trái 4,82 bánh phải 3,03 vòng; quay bánh trái 3,03 bánh phải 4,82 vòng }.

Tính: bán kính bánh ngoài 25 + 5,7 = 30,7 cm, bánh trong 19,3 cm; nửa chu vi chia 20 cm.

**Từ nguyên.** *Differential* (bộ vi sai) từ Latin *differre* "mang đi xa nhau". 微分 (*vi phân*) trong toán và 差动 (*sai động*) trong cơ khí cùng dịch từ này; tiếng Việt *vi sai* là "chênh nhau chút ít".

> Nói với học sinh: hai bạn nắm tay đi vòng quanh cột cờ, bạn ngoài bước nhiều hơn.

| Học sinh làm | Kết quả |
|---|---|
| Hai bánh bằng nhau | 0 sao: xe đi thẳng ra tường |
| Đổi nhầm bánh trong với bánh ngoài | 0 sao: vòng ra xa hàng cây |

## Vườn cây có vật cản

Học sau bài "Đi dọc hàng cây xiên". Mỗi lối có nhiều nhất một thùng, chỗ thùng đổi theo phiên bản sân.

**Đáp án (20 khối).** Khối *đi dọc lối*: đặt bước = 0; lặp lại đến khi bước > 6 { nếu khoảng cách < 25 thì { trái 90, đi 20, phải 90, đi 60, phải 90, đi 20, trái 90, bước thêm 3 } không thì { đi 20, bước thêm 1 } }. Chương trình: lặp lại 2 lần { đi dọc lối, phải 90, đi 50, phải 90, đi dọc lối, trái 150 }.

**Từ nguyên.** *Obstacle* từ Latin *ob-* "chắn trước" + *stare* "đứng": cái đứng chắn trước mặt. Hán Việt *chướng ngại* 障礙: màn che và điều cản trở.

> Nói với học sinh: đếm bảy ô gạch tới cổng trường, có xe chắn thì bước vòng qua ba ô rồi đếm tiếp, không đếm lại từ đầu.

| Học sinh làm | Kết quả |
|---|---|
| Đi một mạch 140 cm như bài cũ | 0 sao: đẩy vào thùng rồi kẹt |
| Vòng tránh mà chỉ cộng 1 bước | 0 sao: đi quá cuối lối 40 cm |

## Đi tuần quanh kho

Ba phiên bản có thùng nằm sẵn, hai phiên bản thùng được đẩy ra khi robot đã đi qua chỗ đó, nên phải sang vòng hai mới gặp.

**Đáp án (7 khối).** Đặt bước = 0; lặp lại đến khi khoảng cách < 25 { nếu bước = 6 thì { phải 90, đặt bước = 0 }; đi 15; bước thêm 1 }.

**Từ nguyên.** *Patrol* từ tiếng Pháp *patrouiller* "lội trong bùn", gốc *patte* "bàn chân": lính đi tuần lội bì bõm. Hán Việt *tuần* 巡 là đi vòng quanh để xem xét.

> Nói với học sinh: trò nhạc và ghế, vừa đi vòng quanh vừa lắng nghe, nhạc tắt là dừng.

| Học sinh làm | Kết quả |
|---|---|
| Lặp { đi 90, phải 90 }, chỉ nhìn ở góc | 0 sao: húc thùng giữa cạnh |
| Lặp 4 lần (một vòng) | 0 sao ở phiên bản thùng hiện ra muộn |

## Dò line đúng bốn vòng bánh

**Đáp án (7 khối).** Dò line hai mắt, dừng khi (số vòng bánh trái + số vòng bánh phải) > 8.

**Từ nguyên.** *Odometry* từ Hy Lạp *hodós* "đường đi" + *métron* "thước đo". Hán Việt *lí trình kế* 里程計: máy đếm dặm đường. Ở Trung Hoa thời Hán đã có xe trống 記里鼓車, cứ đi một lí thì hình nhân gõ một tiếng trống.

> Nói với học sinh: hai bạn khoác tay đi vòng quanh sân, bạn ngoài 45 bước, bạn trong 35 bước, vậy cả đôi đi 40 bước.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ đọc một bánh | 1 sao: chiều này dừng sớm khoảng 10 cm, chiều kia dừng muộn khoảng 12 cm |
| Tổng bằng 4 thay vì 8 | 0 sao: mới đi nửa đường |

Số đo trên chỉ đúng cho đường tròn bán kính 42 cm. Trên đường thẳng, đọc bánh nào cũng như nhau.

## Tay dò công tắc trên cao

Chế độ Nâng cao. Xe có mô-đun mới **công tắc chạm** ở đầu cánh tay (bảng lắp ráp: thêm cánh tay ở mũi, chọn đầu "Công tắc chạm").

**Đáp án (8 khối).** Lặp lại 3 lần { đi 45; phải 90; chạy động cơ C 30 %; chờ đến khi chạm đang bị nhấn; dừng động cơ C; C tới 0; trái 90 }.

**Từ nguyên.** *Switch* từ tiếng Hà Lan *swijch* "cành cây mềm, cái roi", rồi thành thanh ray bẻ hướng tàu, rồi cái bẻ dòng điện. Hán Việt *khai quan* 開關 là "mở và đóng"; *công tắc* phiên âm từ tiếng Pháp *contact* "chạm nhau", đúng với việc hai lá kim loại chạm nhau.

> Nói với học sinh: vào phòng tối, giơ tay sờ dọc tường tìm công tắc đèn.

| Học sinh làm | Kết quả |
|---|---|
| Nâng tới góc ghi sẵn 25° | 0 sao: hộp treo cao thì tay không tới, hộp thấp thì tay kẹt |
| Cho nâng 4 giây thay vì chờ công tắc | 2 sao: đèn sáng nhưng động cơ còn ép vào hộp |

## Tập thể dục qua gương

Chế độ Nâng cao. Robot huấn luyện viên tập mẫu liên tục, kể cả khi chưa bấm Chạy, để học sinh quan sát trước.

**Đáp án (10 khối).** Khối *vươn tay* { C tới 60, chờ 0,5, C tới 0, chờ 0,5 }. Chương trình: lặp lại 2 lần { phải 45, vươn tay, trái 90, vươn tay, phải 45 }.

**Từ nguyên.** *Mirror* từ Latin *mirari* "ngắm nhìn, ngạc nhiên", cùng gốc với *miracle*. Hán Việt *kính* 鏡 có bộ *kim* 金 vì gương xưa bằng đồng mài bóng. Tiếng Việt *gương* còn có nghĩa bóng "tấm gương", người để soi mình theo.

> Nói với học sinh: hai bạn đứng đối diện chơi trò soi gương, một người giơ tay phải thì người kia giơ tay trái.

| Học sinh làm | Kết quả |
|---|---|
| Quay trái trước, vì huấn luyện viên quay trái | 0 sao: sai bên ngay lần giơ tay đầu |
| Từ bên này sang bên kia chỉ quay 45° | 0 sao: mới về giữa đã giơ tay |

## Giao hàng lên ba bệ

Chế độ Nâng cao, xe nâng nam châm.

**Đáp án (20 khối).** Khối *giao hàng* (độ) { trái 90, đi 20, C tới 360, D 100 %, C tới 850, lùi 20, phải 180, đi 20, C tới *độ*, dừng D, C tới 850, lùi 20, trái 90 }. Chương trình: C tới 850, giao hàng (430), đi 50, giao hàng (510), đi 50, giao hàng (590), đi 50.

**Từ nguyên.** *Parameter* từ Hy Lạp *para-* "bên cạnh" + *métron* "thước đo": con số đi kèm. Hán Việt *tham số* 參數: con số được xếp vào cùng.

> Nói với học sinh: cất ba hộp sữa lên ba ngăn tủ, chỉ cần nói "ngăn mấy", không dạy lại cách cất.

| Học sinh làm | Kết quả |
|---|---|
| Chép đoạn giao hàng ba lần | 2 sao: chạy đúng nhưng 43 khối, sửa một chỗ phải sửa ba lần |
| Quên bật nam châm | 0 sao: thùng còn nguyên chỗ cũ |

## Mang thuốc qua mê cung

Chế độ Nâng cao, xe nâng nam châm.

**Đáp án (13 khối).** C tới 600, đi 30, C tới 360, D 100 %, C tới 600, lùi 30, phải 90, đi 135, trái 90, đi 120, C tới 360, dừng D, C tới 600.

**Từ nguyên.** *Maze* từ tiếng Anh cổ *amasian* "làm bối rối", cùng gốc với *amaze*. *Labyrinth* là từ Hy Lạp chỉ cung điện nhốt quái vật Minotaur. Hán Việt *mê cung* 迷宮: cung điện làm người ta lạc.

> Nói với học sinh: bưng khay cơm giữa các dãy bàn, xoay người thì khay cũng xoay theo.

| Học sinh làm | Kết quả |
|---|---|
| Lấy thuốc rồi đi tiếp theo đường trước mặt | 2 sao: tới nơi nhưng đi 436 cm |
| Quên hộp thuốc nằm trước xe 15 cm | 0 sao: hộp đi quá giữa phòng |
| Quên lùi về ô xuất phát | 0 sao: đụng tường |

## Camera tìm ô đỗ trống

**Đáp án (8 khối).** Đặt tốc độ 30; chạy tới mãi; chờ đến khi (camera: vị trí ngang của màu xanh lá < 2); dừng; trái 90; chạy tới mãi; chờ đến khi (khoảng cách < 13); dừng.

**Từ nguyên.** *Camera* trong tiếng Latin là "căn phòng có mái vòm"; *camera obscura* là "phòng tối". Hán Việt *nhiếp ảnh* 攝影: thu lấy cái bóng.

> Nói với học sinh: ngồi xe buýt nhìn ra cửa sổ bên hông, tiệm bánh trôi tới giữa kính là lúc bạn ở ngay trước tiệm.

| Học sinh làm | Kết quả |
|---|---|
| Dừng ngay khi vừa thấy biển | 0 sao: xe chưa tới ngang ô |
| Tìm biển đỏ | 0 sao: rẽ vào ô có xe |
| Đi quãng ghi sẵn | 0 sao: không dùng camera, lượt sau ô trống đổi chỗ là trượt |

## Hút bụi ban đêm

**Đáp án (6 khối).** Lặp mãi { nếu độ sáng phòng < 50 thì { nếu khoảng cách < 20 thì phải 90 không thì chạy tới mãi } không thì dừng }.

**Từ nguyên.** *Vacuum* từ Latin *vacuus* "trống rỗng": máy tạo khoảng áp suất thấp để không khí bên ngoài đẩy bụi vào. Hán Việt *chân không* 真空: thật sự trống.

> Nói với học sinh: trò "Bà Ba ngủ chưa?", phải nhìn mắt bà suốt chứ không nhìn một lần.

| Học sinh làm | Kết quả |
|---|---|
| Không để ý đèn | 1 sao hoặc 2 sao: dọn đủ bụi nhưng chạy lúc chủ nhà còn thức |
| Chỉ chờ tối một lần lúc đầu | mất sao thứ hai: lần bật đèn sau xe vẫn chạy |
| Đổi nhầm sáng với tối | 0 sao: tối thì đứng, không đủ thời gian |

## Đèn hiệu Morse

**Đáp án (9 khối).** Khối *phát chữ* (dài) { lặp lại 3 lần { sáng đèn báo *dài* giây, chờ 0,4 } }. Chương trình: đi 60, phát chữ 0,4, chờ 0,8, phát chữ 1,2, chờ 0,8, phát chữ 0,4.

**Từ nguyên.** Mã mang tên Samuel Morse, họa sĩ và nhà phát minh Mỹ thế kỉ 19. *Telegraph* từ Hy Lạp *têle* "xa" + *gráphein* "viết". SOS **không phải** chữ viết tắt của câu nào: người ta chọn nó vì ba ngắn, ba dài, ba ngắn dễ nhận ra. "Save Our Souls" là câu đặt thêm về sau. Tín hiệu thật phát liền chín nháy, không nghỉ giữa các chữ; trong bài tách ba chữ để học sinh tập quy tắc nghỉ.

> Nói với học sinh: hai bạn ở hai nhà đối diện, tối cầm đèn pin, quy ước trước nháy ngắn và nháy dài.

| Học sinh làm | Kết quả |
|---|---|
| Quên nghỉ giữa hai nháy | 0 sao: ba nháy ngắn dính thành một nháy dài |
| Quên nghỉ thêm giữa hai chữ | 0 sao: chín nháy dính thành một chữ lạ |
| Nghỉ giữa hai chữ 2,4 giây | 2 sao: đọc được nhưng sai nhịp chuẩn |
