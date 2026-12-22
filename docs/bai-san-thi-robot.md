# Sân thi robot (Chặng 10)

Tài liệu cho giáo viên. Năm bài trong thư mục `thu-thach/12-san-thi-robot`, chế độ khối **Cơ bản**, dành cho học sinh khá giỏi muốn luyện thi. Mỗi bài dựng theo **tinh thần thể lệ** của một loại cuộc thi robot phổ biến cho học sinh. Bản vẽ sân, hình ảnh, tên gọi và nhãn hiệu của các cuộc thi đều có bản quyền và không có giấy phép mở, nên ở đây **không chép** sân nào: bố cục, kích thước, màu và luật chấm là thiết kế riêng của Sân Robot Ảo. Chỉ giữ những quy tắc hình học chung, ai cũng dùng được (vạch đen trên nền trắng, dấu màu vuông nhỏ, lưới ô vuông, vòng tròn có viền trắng).

Sân, vùng chấm và code mẫu sinh bằng `python3 scripts/san/tao-bai-san-thi.py`. Kiểm tra code mẫu trên mọi phiên bản sân: `node scripts/code-mau/kiem-tra-code-mau.js 12-san-thi-robot` (cần `python3 -m http.server 1337` trong `public/`).

| Bài | Cảm hứng từ loại cuộc thi | Ý lập trình | Cảm biến | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| 1. Dò line cứu hộ: dấu xanh ở ngã tư | dò line cứu hộ (đường có ngã tư, vạch đứt, dấu xanh) | lặp đến khi, nếu lồng nhau, và / hoặc | 2 mắt dò line + 2 cảm biến màu | hồng ngoại và ánh sáng nhìn thấy; đọc đúng thời điểm | 4 |
| 2. Mê cung cứu hộ | mê cung cứu hộ (lưới ô, ô hố đen, ô màu) | lặp đến khi, biến, nếu lồng nhau | siêu âm + cảm biến màu | thuật toán bàn tay phải; hai cảm biến bù chỗ mù | 3 |
| 3. Võ đài sumo | sumo robot | lặp n lần, quay mãi, đợi đến khi | siêu âm + mắt dò line | lực đẩy và ma sát trượt | 5 |
| 4. Thảm nhiệm vụ: phân loại kiện hàng | thảm nhiệm vụ (vật đặt sẵn, màu bốc thăm) | nếu … không thì nếu (ba nhánh) | cảm biến màu nhìn xa | ba kênh màu R, G, B; đẩy vật qua trọng tâm | 3 |
| 5. Đường đua dò line | dò line tốc độ | lặp đến khi, biến, phép tính | 2 mắt dò line | điều khiển tỉ lệ (chữ P trong PID); độ trễ | 1 |

Ở bài 1–4, mỗi lần bấm Chạy, sân chọn ngẫu nhiên một phiên bản, nên học sinh không đo sẵn quãng đường được mà phải dùng cảm biến. Dạy sau các chặng cảm biến màu, cảm biến khoảng cách, vòng lặp và chặng 9 (Nhiệm vụ thám hiểm). Thứ tự gợi ý khi dạy: 3, 4, 1, 5, 2 (sumo ngắn nhất, mê cung dài nhất).

Các loại cuộc thi tham khảo (đọc luật gốc để biết thêm, không dùng hình của họ trong lớp nếu chưa xin phép): cứu hộ dò line và mê cung cứu hộ của RoboCup Junior Rescue, thảm nhiệm vụ của WRO RoboMission (ở Việt Nam là thể thức Robotacon), sumo robot và dò line tốc độ (luật chung của nhiều giải). Trang chính thức: [RoboCup Junior Rescue](https://junior.robocup.org/rcj-rescue-line/), [WRO](https://wro-association.org/).

## Điều kiện chấm mới

Bài 3 và 4 cần chấm **vật bị đẩy**, nên có thêm tệp `core/vat-the-day.js` với ba loại điều kiện (ghi trong [huong-dan-them-bai.md](huong-dan-them-bai.md#4-điều-kiện-và-cách-chấm-sao)):

- `vatTheRaKhoiVong`: lúc kết thúc, tâm vật cách tâm vòng xa hơn bán kính.
- `vatTheTrongVung`: lúc kết thúc, tâm vật nằm trong vùng chữ nhật.
- `oTrongVong`: suốt lượt chạy, điểm giữa hai bánh xe không ra khỏi vòng tròn.

Vật đẩy được là vật trong `vatThe` có `physicsOptions` là một đối tượng có khối lượng (`{"mass": 300, "friction": 0.6, …}`). Vật có khối lượng không tính là tường khi chấm "không chạm tường".

## Bài 1. Dò line cứu hộ: dấu xanh ở ngã tư

**Đề.** Nền trắng, vạch đen 2 cm. Làn giữa chạy từ chỗ xuất phát lên dải đỏ về đích, cắt một vòng chữ nhật bo góc 120 × 80 cm ở hai ngã tư. Làn giữa có một chỗ vạch đứt 10 cm. Hai làn bên không có chỗ đứt: khi thử, xe vừa ra khỏi góc bo còn lắc tới 15°, đi lệch như vậy qua 10 cm trống là trượt khỏi vạch. Muốn làm khó hơn cho học sinh giỏi, có thể bàn cách giữ hướng bằng con quay khi gặp chỗ đứt. Dấu xanh (3 × 4 cm) nằm sát vạch, ngay trước ngã tư: bên trái là rẽ trái, bên phải là rẽ phải, không có dấu là đi thẳng. Dấu nằm sau ngã tư là của chiều ngược lại, phải bỏ qua.

**Bốn phiên bản:** không dấu (đi thẳng làn giữa); rẽ trái ở ngã tư 1 rồi rẽ trái ở ngã tư 2 (đi làn trái); rẽ phải hai lần (làn phải); có ba dấu xanh nằm **sau** ngã tư (bẫy, vẫn phải đi thẳng làn giữa).

**Chấm sao.**
- 1 sao: đi qua làn đúng (vùng ẩn giữa làn) và dừng ở dải đỏ.
- 2 sao: không lạc sang hai làn sai, xong trong 60 giây.
- 3 sao: dùng khối độ sáng phản xạ và khối cảm biến màu, tối đa 20 khối.

**Xe:** 2 mắt dò line dưới mũi ở x = ±2 cm (kẹp vạch), 2 cảm biến màu TCS34725 dưới gầm ở x = ±3,5 cm, z = 9 cm (cổng 7 và 8), con quay. Thanh dưới mũi nằm ở z = 12,35 cm, nên cảm biến màu đi sau mắt dò line 3,35 cm.

**Code mẫu (15 khối, 3 sao trên cả 4 phiên bản, 16,5 s đi thẳng, 30 s đi vòng):**

```
lặp lại cho đến khi (màu cổng 7 thấy đỏ) hoặc (màu cổng 8 thấy đỏ)
  nếu (sáng trái < 50) và (sáng phải < 50)            ← gặp ngã tư
    nếu màu cổng 7 thấy xanh lá: đi 12; quay trái 90
    không thì nếu màu cổng 8 thấy xanh lá: đi 12; quay phải 90
    không thì: đi 10
  không thì nếu sáng trái < 50: chạy bánh −12, 25
  không thì nếu sáng phải < 50: chạy bánh 25, −12
  không thì: chạy bánh 20, 20
dừng
```

**Vì sao đọc dấu đúng lúc gặp ngã tư.** Hai mắt cách nhau 4 cm, vạch rộng 2 cm, nên khi bám vạch hai mắt không bao giờ cùng đen; chỉ vạch ngang của ngã tư làm cả hai cùng đen. Đúng lúc đó cảm biến màu (lùi sau 3,35 cm) nằm trên chỗ đặt dấu. Nhờ chỉ đọc vào lúc này, dấu nằm sau ngã tư tự nhiên bị bỏ qua mà không cần biến nhớ. Đi 12 cm đưa điểm giữa hai bánh tới giữa ngã tư, quay 90° xong thì hai mắt lại kẹp đúng vạch mới. Đi thẳng 10 cm để mắt và cảm biến màu qua hẳn vạch ngang.

**Số đo:** vạch đen đọc khoảng 10, nền trắng 90, dấu xanh (#28BE50) cũng đọc 90 trên mắt dò line.

**Nguyên lí cho giáo viên.** Mắt dò line TCRT5000 chỉ có đèn hồng ngoại (khoảng 950 nm) và một tranzito quang: nó đo **một con số** là lượng hồng ngoại dội lên. Mực màu in trên giấy phần lớn trong suốt với hồng ngoại, nên dấu xanh dưới mắt dò line trông sáng như giấy trắng; chỉ mực đen (có muội than hấp thụ mọi bước sóng) mới tối. Cảm biến màu TCS34725 có đèn LED trắng và bốn nhóm điốt quang: ba nhóm có kính lọc đỏ, lục, lam và một nhóm không lọc. So ba kênh với nhau thì biết màu. Hai cảm biến "nhìn" cùng một mặt sân mà thấy khác nhau: đây là ví dụ tốt về việc chọn đúng cảm biến cho từng câu hỏi.

> Nói với học sinh: đi theo vạch kẻ đường, đến ngã tư thì nhìn biển chỉ hướng đặt **trước** ngã tư theo chiều mình đi. Biển ở bên kia ngã tư là cho người đi chiều ngược lại.

**Lỗi hay gặp.** Đọc dấu xanh liên tục trong lúc dò line và lưu vào biến: phiên bản 4 (dấu sau ngã tư) sẽ làm xe rẽ sai ở ngã tư 2.

## Bài 2. Mê cung cứu hộ

**Đề.** Lưới 5 × 5 ô gạch, mỗi ô 40 cm, tường cao 14 cm. Xe xuất phát ở ô bạc góc dưới trái, mũi chỉ lên, phải tới lối ra (ô xanh lá). Ô hố (đen) không được đi vào; ô xanh dương phải dừng 5 giây.

**Ba phiên bản:** ba mê cung hoàn hảo (mỗi hai ô có đúng một đường) sinh từ hạt giống 3, 5, 8. Ô hố luôn là một ngõ cụt nằm trên đường đi của thuật toán bàn tay phải, nên coi hố như tường vẫn ra được. Thuật toán bàn tay phải đi 18–20 ô.

**Chấm sao.**
- 1 sao: dừng trong ô lối ra.
- 2 sao: không vào ô hố, không chạm tường.
- 3 sao: đứng yên ít nhất 4,5 giây trong ô xanh dương, dùng cả khối khoảng cách siêu âm lẫn khối cảm biến màu.

**Xe:** siêu âm trên giá mũi (cao 5,6 cm), một cảm biến màu TCS34725 giữa thanh dưới mũi (12,35 cm trước điểm giữa hai bánh), con quay.

**Code mẫu (15 khối, 3 sao trên cả 3 mê cung, 203–225 s):**

```
đặt bo_qua_phai = 0
lặp lại cho đến khi màu giữa thấy xanh lá
  nếu bo_qua_phai = 0: quay phải 90
  đặt bo_qua_phai = 0
  lặp lại cho đến khi khoảng cách > 25: quay trái 90
  đi 15
  nếu màu giữa thấy đen: lùi 15; quay trái 90; đặt bo_qua_phai = 1
  không thì: đi 25; nếu màu giữa thấy xanh dương: đợi 5 giây
```

**Số đo:** ở giữa ô, siêu âm đo tường ngay trước mặt khoảng 6 cm, lối mở trên 40 cm; ngưỡng 25 nằm giữa. Đi 15 cm thì cảm biến màu đã vào ô kế tiếp 7 cm, còn bánh xe còn cách mép ô 5 cm.

**Nguyên lí cho giáo viên.** Thuật toán bám tường (bàn tay phải) chắc chắn ra được khi mọi bức tường nối liền với tường ngoài (mê cung "liên thông đơn"). Nếu có một cụm tường đứng riêng giữa mê cung và lối ra nằm cạnh cụm đó, xe có thể đi vòng mãi quanh nó; khi ấy cần thuật toán khác (Trémaux, tìm kiếm theo chiều rộng). Đây là chỗ hay để học sinh giỏi tranh luận. Biến `bo_qua_phai` là ví dụ đầu tiên về **trạng thái**: cùng một vị trí, xe làm khác nhau tuỳ điều vừa xảy ra.

Từ nguyên: *mê cung* là từ Hán Việt (迷宮: mê = lạc lối, cung = cung điện), dịch từ *labyrinth* của tiếng Hy Lạp *labýrinthos*, tên cung điện giam quái vật Minotaur ở đảo Crete trong thần thoại. Có thuyết cho rằng gốc là *labrys*, chiếc rìu hai lưỡi biểu tượng của cung điện Knossos, nhưng chưa chắc chắn. Tiếng Anh phân biệt *maze* (có ngã rẽ, có ngõ cụt) và *labyrinth* (thường chỉ một đường quanh co); tiếng Pháp *labyrinthe*, tiếng Trung 迷宫.

> Nói với học sinh: đi trong nhà tối, bạn đưa tay phải lần theo tường. Đến chỗ rẽ thì cứ theo tay phải. Chân dò thấy bậc hụt thì lùi lại, coi như đó là tường.

## Bài 3. Võ đài sumo

**Đề.** Võ đài tròn đường kính 120 cm, mặt đen, viền trắng 5 cm, hai vạch nâu ở giữa. Một robot đối thủ hình trụ (đường kính 15 cm, cao 9 cm, 300 g, hệ số ma sát 0,6) đứng yên ở một trong năm chỗ, có chỗ ở sau lưng xe. Xe xuất phát ở vạch dưới, mũi chỉ lên.

**Chấm sao.**
- 1 sao: tâm đối thủ ra ngoài vòng bán kính 60 cm.
- 2 sao: điểm giữa hai bánh xe không bao giờ ra ngoài vòng, xong trong 30 giây.
- 3 sao: dùng khối khoảng cách siêu âm và khối mắt dò line, tối đa 10 khối.

**Code mẫu (8 khối, 3 sao trên cả 5 phiên bản, 15,9–18,2 s):**

```
đặt tốc độ 30 %
lặp lại 2 lần
  quay mãi sang phải
  đợi đến khi khoảng cách < 50
  chạy tới mãi
  đợi đến khi độ sáng phản xạ > 60
  đi 6
  lùi 25
```

Xe: siêu âm trên giá mũi, một mắt dò line giữa thanh dưới mũi, con quay.

**Vì sao lặp hai lần.** Mũi xe chạm lệch tâm thì đối thủ trượt sang bên và vẫn còn trong vòng. Khi chạy thử, chương trình chỉ đẩy một lần trượt khoảng 1 trong 25 lượt. Lặp lại thì lần sau sửa lỗi của lần trước. Đi thêm 6 cm sau khi gặp viền trắng để đối thủ qua hẳn mép; lúc đó điểm giữa hai bánh vẫn còn trong vòng.

Lời giải sai để so sánh: bỏ mắt dò line, thấy đối thủ thì "đi 80 cm". Xe đẩy được đối thủ nhưng lao ra khỏi võ đài, chỉ được 1 sao.

**Vì sao đối thủ hình trụ.** Siêu âm chỉ nhận được tiếng vang khi mặt phản xạ gần vuông góc với tia. Một hộp vuông đứng xiên 40° so với tia thì tiếng vang dội đi chỗ khác và siêu âm "không thấy" nó (đã thử: hộp xiên đọc 400 cm, tức là không có gì). Mặt trụ luôn có một đường vuông góc với tia, nên thấy được từ mọi hướng. Đây cũng là chỗ để bàn với học sinh: robot vỏ phẳng, vát nghiêng thì khó bị siêu âm phát hiện.

**Nguyên lí cho giáo viên.** Muốn đẩy đối thủ trượt, lực đẩy phải lớn hơn ma sát trượt F = μ·m·g ≈ 0,6 × 0,3 × 9,8 ≈ 1,8 N. Lực đẩy lớn nhất của xe cũng bị giới hạn bởi ma sát giữa bánh và sàn (μ ≈ 1 nhân với phần trọng lượng đè lên bánh chủ động), nên xe nặng hơn, bánh bám hơn thì đẩy khoẻ hơn. Vì vậy luật sumo robot giới hạn khối lượng và kích thước: hạng phổ biến là robot tối đa 20 × 20 cm, 3 kg trên võ đài 154 cm; hạng mini là 10 × 10 cm, 500 g trên võ đài 77 cm. Viền trắng để robot nhận ra mép võ đài bằng cảm biến nhìn xuống.

Từ nguyên: *sumo* là tiếng Nhật 相撲 (sumō), chữ Hán đọc Hán Việt là "tương phốc": tương = lẫn nhau, phốc = vật, đánh. Môn vật truyền thống này có từ hơn 1 300 năm trước; võ đài gọi là *dohyō* (土俵, "bao đất"), viền là những bao rơm nhồi đất. Sumo robot bắt đầu ở Nhật cuối thập niên 1980 rồi lan ra thế giới. Chữ *robot* do nhà văn Séc Karel Čapek dùng lần đầu trong vở kịch R.U.R. (1920), lấy từ tiếng Séc *robota* là "lao dịch, việc nặng nhọc".

> Nói với học sinh: bạn đẩy một cái thùng nặng trên sàn, thùng càng nặng càng khó đẩy. Đi giày đế cao su đẩy dễ hơn đi tất, vì chân bám sàn hơn.

## Bài 4. Thảm nhiệm vụ: phân loại kiện hàng

**Đề.** Thảm 200 × 200 cm, ô xuất phát giữa cạnh dưới. Kiện hàng là khối lập phương cạnh 8 cm (80 g, ma sát 0,4) đặt cách điểm giữa hai bánh xe 60 cm về phía trước. Màu kiện hàng (đỏ, xanh lá, xanh dương) bốc thăm mỗi lượt. Xe phải đẩy nó vào vùng cùng màu: đỏ bên trái, xanh lá phía trên, xanh dương bên phải (mỗi vùng 44 × 44 cm).

**Chấm sao.**
- 1 sao: tâm kiện hàng nằm trong vùng cùng màu lúc kết thúc.
- 2 sao: không chạm tường, xong trong 30 giây.
- 3 sao: dùng khối cảm biến màu và khối "nếu", tối đa 20 khối.

**Code mẫu (16 khối, 3 sao trên cả 3 màu, 10,3 s đẩy thẳng, 23,5–23,8 s đẩy ngang):**

```
đi 35
nếu thấy đỏ: quay phải 90; đi 25; quay trái 90; đi 25; quay trái 90; đi 75
không thì nếu thấy xanh lá: đi 75
không thì: quay trái 90; đi 25; quay phải 90; đi 25; quay phải 90; đi 75
```

Xe: cảm biến màu nhìn xa (TCS34725 có thấu kính) trên giá mũi, nhìn thẳng ra trước, con quay. Sau "đi 35" mặt kiện hàng cách cảm biến khoảng 8 cm.

**Nguyên lí cho giáo viên.** Vật màu đỏ hắt mạnh ánh sáng đỏ và hấp thụ phần lớn lục, lam, nên kênh R lớn nhất; tương tự cho lục, lam. Mắt người cũng có ba loại tế bào hình nón (nhạy nhất ở khoảng 565, 535 và 430 nm), đây là lí do màn hình chỉ cần ba màu điểm ảnh. Ba nhánh dùng hai khối "nếu" lồng nhau: nhánh cuối không cần hỏi "có phải xanh dương" vì chỉ còn một khả năng. Đẩy vật: lực đẩy đi qua trọng tâm thì vật trượt thẳng; lệch khỏi trọng tâm thì sinh mô-men làm vật xoay và trượt khỏi mũi xe. Vì vậy xe phải vòng ra sau kiện hàng rồi mới đẩy, và có thể lắp thêm "càng" hình chữ U ở mũi để giữ vật khỏi trượt.

> Nói với học sinh: đẩy một hộp sữa trên bàn bằng một ngón tay. Đẩy đúng giữa thì hộp đi thẳng, đẩy lệch sang góc thì hộp xoay.

**Mở rộng cho học sinh giỏi:** thêm khối cho xe quay về ô xuất phát sau khi giao hàng (nhiều cuộc thi cộng điểm khi robot về lại vùng xuất phát).

## Bài 5. Đường đua dò line

**Đề.** Sân 200 × 200 cm, vạch đen rộng 3 cm dài khoảng 5,6 m: đoạn thẳng dài, cua bán kính 30 cm, cua chữ U bán kính 25 cm, khúc chữ S bán kính 20 cm. Vạch ngang dày 4 cm ở cuối là đích. Đường không đổi giữa các lượt, nên cả lớp so thời gian với nhau được.

**Chấm sao.**
- 1 sao: đi qua bốn mốc ẩn dọc đường theo đúng thứ tự (không đi tắt), dừng ở vạch đích.
- 2 sao: về đích trong 30 giây.
- 3 sao: dùng khối phép tính (lái tỉ lệ) và về đích trong 20 giây.

**Code mẫu (4 khối, 3 sao, 16,8–18,0 s):**

```
lặp cho đến khi (mắt phải < 50 và mắt giữa < 50)
  đặt lệch = mắt giữa − 50
  chạy bánh (60 − 0,6 × lệch), (60 + 0,6 × lệch)
dừng
```

Xe: mắt giữa nằm trên **mép phải** của vạch, mắt phải cách 3 cm nằm trên nền trắng để nhận ra vạch đích.

**Nguyên lí cho giáo viên.** Mắt hồng ngoại thu ánh sáng hắt về từ một đốm nhỏ trên sân. Khi đốm nằm vắt qua mép vạch, số đo tỉ lệ gần đúng với phần đốm nằm trên nền trắng. Vì vậy trong khoảng ±2,5 mm quanh mép, số đo tăng từ khoảng 9 % lên 88 % và cho biết xe **lệch bao nhiêu**. Ngoài khoảng đó số đo bão hoà, chỉ còn biết lệch về bên nào. (Xem [mo-hinh-lambert-tcrt5000.md](mo-hinh-lambert-tcrt5000.md).)

Bộ điều khiển tỉ lệ lấy độ chênh tốc độ hai bánh = 2·k·lệch. Xe hai bánh quay với tốc độ góc ω = (v_phải − v_trái) / khoảng cách hai bánh, nên lệch càng nhiều xe quay về càng nhanh. Đây là **phản hồi âm**: số đo sai lệch được dùng để làm giảm chính sai lệch đó.

Độ trễ giới hạn tốc độ. Mỗi vòng lặp mất một lần đọc cảm biến; xe chạy càng nhanh thì quãng đường đi được giữa hai lần đọc càng dài. Mắt đặt cách trục bánh khoảng 12 cm về phía trước giúp thấy khúc cua sớm, bù bớt độ trễ.

**Số đo khi chạy thử** (mỗi dòng ít nhất hai lượt):

| Cách lái | Thời gian | Ghi chú |
|---|---|---|
| Bật/tắt 30/70 | khoảng 21 s | 2 sao |
| Bật/tắt 40/80 | lạc ở khúc chữ S | bẻ lái không đủ mạnh |
| Bật/tắt 36/84 | 18,5 s | bật/tắt nhanh nhất đã thử; 2 sao vì không dùng phép tính |
| Tỉ lệ 60, k = 0,6 | 16,8–18,0 s | code mẫu |
| Tỉ lệ 60, k = 0,8 | 19,5 s | k lớn, xe lắc nhiều hơn nên chậm lại |
| Tỉ lệ 70, k = 0,8 | lạc ở khúc chữ S | quá nhanh |

Lái bật/tắt chỉnh khéo chỉ chậm hơn code mẫu khoảng 1 giây, nên đừng nói với học sinh rằng bật/tắt "sai". Khác biệt rõ hơn là độ lắc: trên đoạn thẳng đầu, hướng xe dao động (độ lệch chuẩn) khoảng 2° với lái tỉ lệ của code mẫu và khoảng 3° với bật/tắt 30/70. Đồ thị độ sáng vẫn cho thấy mắt giữa lên xuống giữa khoảng 10 và 90 ở các khúc cua, vì vùng đo được độ lệch chỉ rộng khoảng 5 mm.

**Máy yếu.** Máy vẽ hình chậm thì đọc cảm biến thưa hơn, xe dễ lạc ở cua. Khi giả lập máy chậm khoảng 1,6 lần, code mẫu vẫn về đích trong 18 s, còn bật/tắt 30/70 bị lạc (mỗi cách thử một lượt). Máy chậm 3 lần thì code mẫu cũng lạc. Nếu gặp, cho học sinh giảm tốc độ xuống 40, k xuống 0,4 (khoảng 24 s, 2 sao). Khi thi đua cả lớp, nên chạy trên cùng một máy.

Từ nguyên: *PID* viết tắt ba từ tiếng Anh *proportional* (tỉ lệ), *integral* (tích phân), *derivative* (đạo hàm). *Proportional* từ tiếng Latin *pro portione*, "theo phần của mỗi bên". "Tỉ lệ" là chữ Hán 比例: tỉ = so sánh, lệ = lệ, quy tắc. *Integral* từ *integer*, "nguyên vẹn" (gộp lại thành toàn thể); *derivative* từ *derivare*, "dẫn nước ra khỏi dòng" (*rivus* = dòng suối). Kĩ sư Nicolas Minorsky phân tích cách lái này năm 1922 khi nghiên cứu lái tàu thuỷ tự động: ông để ý rằng người lái tàu giỏi không chỉ nhìn độ lệch hiện tại, mà còn nhìn độ lệch đã kéo dài bao lâu và đang thay đổi nhanh thế nào.

> Nói với học sinh: đi xe đạp lệch một chút, bạn chỉ nghiêng tay lái một chút. Nếu lần nào cũng bẻ lái thật mạnh, xe sẽ loạng choạng.

**Mở rộng cho học sinh giỏi (thêm chữ D):** thêm biến `lệch cũ`, tính lái = k × lệch + d × (lệch − lệch cũ), cuối vòng lặp đặt lệch cũ = lệch. Với tốc độ 70, k = 0,9, d = 0,5 xe về đích trong khoảng 17,1 s (hai lượt thử). Chữ I ít cần ở bài này.

## Gợi ý xếp buổi học

- Buổi 1 (45 phút): bài 3 (sumo) rồi bài 4 (thảm nhiệm vụ). Hai bài ngắn, nhấn mạnh vật lí: ma sát, trọng tâm, cảm biến màu.
- Buổi 2 (45 phút): bài 1 (dò line cứu hộ). Cho học sinh tự làm dò line 2 mắt trước, sau đó thêm nhánh ngã tư; dùng phiên bản 4 để thảo luận "đọc đúng lúc".
- Buổi 3 (45 phút): bài 5 (đường đua). Cho cả lớp làm bản bật/tắt trước, ghi thời gian lên bảng, rồi đổi sang lái tỉ lệ. Chia nhóm, mỗi nhóm giữ nguyên tốc độ và chỉ thay k, vẽ đồ thị thời gian theo k.
- Buổi 4 (60–90 phút): bài 2 (mê cung cứu hộ). Mỗi lượt chạy mất khoảng 3,5 phút giả lập, nên cho học sinh chạy thử thuật toán bàn tay phải trên giấy kẻ ô trước khi lập trình.
