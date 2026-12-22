# Bốn bài Chặng 9: nút bấm, nhờ người giúp, dọn đường, la bàn

Tài liệu cho giáo viên. Bốn bài trong `thu-thach/11-nhiem-vu-tham-hiem`, lấy ý tưởng từ các challenge của CMU Robotics Academy (Touch to Move, CoBot Assist, Clearing the Road, Turn Around the Craters). Đề, sân, số đo và luật chấm là thiết kế riêng của Sân Robot Ảo.

Sinh bằng `python3 scripts/san/tao-4-bai-cmu.py`. Kiểm tra: `node scripts/code-mau/kiem-tra-code-mau.js 11-nhiem-vu-tham-hiem/07` (đổi số bài), lời giải đúng và sai: `node scripts/thu-thach/kiem-tra-bai.js <mã bài>`.

| Bài | Ý lập trình | Cảm biến | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|
| 7. Xe thang nghe nút bấm | chờ thả rồi chờ bấm, khối tự tạo | nút trên xe | tín hiệu số, sườn lên; thời gian phản xạ | 3 |
| 8. Robot nhờ người giúp | lặp đến khi, nếu … không thì | siêu âm, màu dưới gầm, nút | tiếng vang; quãng phanh | 4 |
| 9. Xe dọn đường sau bão | lặp n lần, nếu … không thì | màu nhìn xa | hấp thụ và phản xạ ánh sáng; lực, mô-men, ma sát | 5 |
| 10. Vòng qua hai miệng núi lửa | khối tự tạo có tham số, dùng số đo để tính | la bàn | góc tương đối và tuyệt đối; từ trường Trái Đất | 4 |

**Nút trên xe.** Khối "nút trên xe đang được bấm?" ở nhóm Cảm biến. Khi chương trình chạy, học sinh bấm nút tròn trên sân hoặc bấm thẳng vào chiếc xe. Nút hiện ở mọi bài, miễn chương trình có khối này. mBot2 thật cũng có nút trên mạch CyberPi, nên bài 7 và 8 làm lại được với xe thật.

## Bài 7. Xe thang nghe nút bấm

**Đề.** Bốn lần bấm, bốn việc: nâng thang 60°, chạy tới, dừng, hạ thang 0°. Cột đèn ở một trong ba chỗ, xe phải dừng trong ô sáng sâu 24 cm. Chế độ Nâng cao, vì dùng khối động cơ cổng C.

**Chấm sao.** 1 sao: dừng trong ô sáng, có dùng khối nút. 2 sao: mỗi lần bấm đúng một việc. 3 sao: có khối tự tạo, tối đa 12 khối.

**Code mẫu (10 khối).** Khối riêng *đợi bấm* { chờ đến khi không phải (nút được bấm); chờ đến khi (nút được bấm) }. Chương trình: đợi bấm, C tới 60°, đợi bấm, chạy tới mãi, đợi bấm, dừng, đợi bấm, C tới 0°.

**Nguyên lí cho giáo viên.** Nút là tín hiệu số có hai mức. Đọc *mức* cho biết nút đang ra sao, đọc *sườn* cho biết nút vừa đổi. Một lần bấm kéo dài 0,1 đến 0,3 giây, chương trình đọc nút khoảng 40 lần mỗi giây, nên một lần bấm có thể bị đọc nhiều lần. Chờ thả rồi chờ bấm chính là chờ sườn lên.

Quãng đường xe đi thêm từ lúc mắt thấy vạch là s = v·t (phản xạ) cộng quãng phanh. Có thể cho học sinh đo: để thanh tốc độ 25, 50, 75 %, cùng một người bấm, ghi chỗ xe dừng rồi vẽ đồ thị s theo v. Độ dốc của đồ thị cho thời gian phản xạ.

**Từ nguyên.** *Button* từ tiếng Pháp cổ *boton* (nụ, cúc áo), gốc động từ *bouter* "đẩy, thúc ra": cái nụ nhú lên khỏi cành, rồi cái cúc nhú lên khỏi vải, rồi cái nút nhú lên khỏi máy. Tiếng Trung 按钮 (*án nữu*: ấn + cái núm). Tiếng Việt *nút* chỉ cả cái nắp chai, chỗ thắt dây, cúc áo và vật để bấm.

> Nói với học sinh: bấm chuông cửa một lần là một lần "tính tong". Nếu chủ nhà cứ nghe chuông còn kêu là ra mở cửa lại, họ sẽ mở cửa mười lần cho một lần bấm.

**Lỗi thường gặp (đã chạy thử)**

| Học sinh làm | Kết quả |
|---|---|
| Chỉ "chờ đến khi nút được bấm", quên chờ thả | 2 sao: ở lần bấm thứ ba xe vừa dừng vừa hạ thang luôn |
| Bấm dừng quá sớm | 0 sao: xe chưa tới ô sáng |

## Bài 8. Robot nhờ người giúp

**Đề.** Hành lang có 1 đến 3 thùng chắn ở chỗ thay đổi. Xe dừng trước thùng, đợi người dời thùng và bấm nút, đi tiếp tới tấm thảm xanh dương. Học sinh đóng vai người giúp. Bấm nút khi xe còn chạy thì thùng không được dời.

**Chấm sao.** 1 sao: dừng ở thảm, mọi thùng do người dời. 2 sao: không đụng thùng. 3 sao: dùng khối nút và "lặp lại đến khi", tối đa 8 khối.

**Code mẫu (6 khối).** Lặp lại đến khi (thấy màu xanh dương) { nếu khoảng cách < 15 thì { dừng, chờ đến khi nút được bấm } không thì { chạy tới mãi } }; dừng.

**Nguyên lí cho giáo viên.** d = v·t/2 với v ≈ 343 m/s ở 20 °C. Mắt siêu âm nằm trước trục bánh 13,5 cm. Xe dừng cách thùng khoảng 14 cm. Điều kiện dừng vòng lặp là màu sàn, không phải số thùng, nên có mấy thùng chương trình vẫn đúng.

**Từ nguyên.** *Cobot* = *collaborative* + *robot*, do James Colgate và Michael Peshkin (Đại học Northwestern) đặt năm 1996. *Collaborative* từ Latinh *com-* (cùng) + *laborare* (làm lụng). *Robot* từ tiếng Séc *robota* (việc khổ sai, lao dịch), qua vở kịch *R.U.R.* của Karel Čapek năm 1920; Čapek kể anh trai Josef là người nghĩ ra chữ này. Tiếng Trung 协作机器人 (hiệp tác cơ khí nhân), tiếng Việt *robot cộng tác*.

> Nói với học sinh: bạn bưng chồng sách tới cửa đóng. Bạn đứng lại, đợi người mở cửa nói "đi đi", rồi mới bước.

**Lỗi thường gặp (đã chạy thử)**

| Học sinh làm | Kết quả |
|---|---|
| Dừng nhưng không đợi nút, thấy trống là chạy | 2 sao. Hỏi học sinh: nếu người đó mới nhấc thùng lên mà tay còn trước mũi xe thì sao? |
| Đợi nút nhưng quên khối dừng | 0 sao: xe húc vào thùng |
| Không ai bấm nút | 0 sao: xe đợi tới hết giờ |

## Bài 9. Xe dọn đường sau bão

**Đề.** Ba thùng 8 cm ở giữa đường, cách nhau 50 cm, màu thay đổi (5 phiên bản). Xanh lá đẩy sang phải, xanh dương đẩy sang trái, thùng phải ra hẳn ngoài mặt đường 44 cm.

**Chấm sao.** 1 sao: ba thùng đúng bên, xe dừng ở cuối đường. 2 sao: không đụng tường, xong trong 100 giây (code mẫu khoảng 86 giây). 3 sao: vòng lặp và "nếu", tối đa 21 khối.

**Code mẫu (20 khối).** Lặp lại 3 lần { đi tới 28; nếu thấy xanh lá thì { trái 90, tới 25, phải 90, tới 22, phải 90, tới 45, lùi 20, trái 90 } không thì { như trên, đổi trái với phải } }; đi tới 40.

**Nguyên lí cho giáo viên.** Điều kiện bất biến của vòng lặp: đầu mỗi vòng, thùng kế tiếp luôn cách xe 50 cm và xe nhìn thẳng tới nó. Lùi 20 cm sau khi đẩy là để giữ đúng điều kiện đó. Sơn xanh lá hấp thụ phần đỏ và lam, phản xạ phần lục (quanh 520 nm). Đẩy lệch tâm một đoạn a sinh mô-men M = F·a làm thùng xoay.

**Từ nguyên.** *Colour* từ Latinh *color*, thường được nối với gốc Ấn-Âu *\*kel-* "che phủ": màu là lớp phủ bên ngoài. *Sắc* 色 trong *màu sắc* là từ Hán Việt, nghĩa cổ là vẻ mặt, rồi mới là màu.

> Nói với học sinh: muốn đẩy tủ sang phải, bạn phải đứng bên trái tủ. Đọc nhãn trước, rồi mới chọn đứng bên nào.

**Lỗi thường gặp (đã chạy thử trên phiên bản xanh lá, xanh dương, xanh lá)**

| Học sinh làm | Kết quả |
|---|---|
| Đẩy hết sang phải | 0 sao: thùng xanh dương sai bên |
| Nhầm bên đứng với bên đẩy | 0 sao: cả ba thùng sai bên |

## Bài 10. Vòng qua hai miệng núi lửa

**Đề.** Mỗi lượt xe nhìn về một hướng khác (60°, −110°, 150°, −20°). Trong bài này khối "góc quay" đọc như la bàn: bắc 0, đông 90, tây −90, và "đặt lại góc quay về 0" không có tác dụng. Đi theo bản đồ: hướng −45 đi 70, hướng 45 đi 140, hướng −45 đi 70.

**Chấm sao.** 1 sao: tới trạm, không vào miệng núi lửa. 2 sao: cuối cùng nhìn về bắc (±8°). 3 sao: khối tự tạo có dùng góc quay, tối đa 9 khối.

**Code mẫu (8 khối).** Khối riêng *quay tới hướng (hướng)* { quay phải (hướng − góc quay) độ }, gọi 4 lần xen giữa ba khối đi.

**Nguyên lí cho giáo viên.** Góc cần quay = hướng muốn tới − hướng hiện tại, giống *sai số* e = r − y trong điều khiển. Khi hiệu vượt 180° (ví dụ −45 − 150 = −195) xe vẫn tới đúng hướng nhưng đi đường dài. Câu hỏi mở rộng: thêm bước nào để xe luôn quay theo phía ngắn hơn?

La bàn từ dùng được trên Trái Đất vì lõi ngoài bằng sắt lỏng chuyển động sinh ra từ trường. Mặt Trăng và sao Hỏa hiện không có từ trường toàn cầu, nên xe tự hành ở đó định hướng bằng Mặt Trời và các sao. Vì vậy bài này đặt trên cao nguyên núi lửa, không đặt trên Mặt Trăng. Nếu dạy kĩ hơn: bắc từ lệch bắc địa lí một góc gọi là độ từ thiên.

**Từ nguyên.** *La bàn* 羅盤: *la* 羅 (tấm lưới, bày ra) + *bàn* 盤 (cái mâm), cái mâm bày đủ các phương. Tiếng Trung hiện đại hay dùng 指南针 (*chỉ nam châm*, kim chỉ hướng nam), nên có chữ *kim chỉ nam* trong tiếng Việt. *Compass* từ Latinh *com-* + *passus* (bước chân), nghĩa cũ là đo, đi vòng quanh. *Crater* từ Hi Lạp *kratḗr*, cái bát lớn để pha rượu với nước.

> Nói với học sinh: "rẽ phải" chỉ đúng khi hai người đứng cùng chiều. "Đi về phía mặt trời mọc" thì ai đứng kiểu gì cũng đi giống nhau.

**Lỗi thường gặp (đã chạy thử)**

| Học sinh làm | Kết quả |
|---|---|
| Quay trái 45, phải 90, trái 90 (góc tương đối) | 0 sao |
| Quên quay về bắc lúc cuối | 1 sao trên khung chấm: đạt sao 1 và sao 3, thiếu sao 2 |
