# Sân thi robot (Chặng 10)

Tài liệu cho giáo viên. Hai mươi sáu bài trong thư mục `thu-thach/12-san-thi-robot`, chế độ khối **Cơ bản** (riêng bài 13 và 19 để **Nâng cao**), dành cho học sinh khá giỏi muốn luyện thi. Mỗi bài dựng theo **tinh thần thể lệ** của một loại cuộc thi robot phổ biến cho học sinh. Bản vẽ sân, hình ảnh, tên gọi và nhãn hiệu của các cuộc thi đều có bản quyền và không có giấy phép mở, nên ở đây **không chép** sân nào: bố cục, kích thước, màu và luật chấm là thiết kế riêng của Sân Robot Ảo. Chỉ giữ những quy tắc hình học chung, ai cũng dùng được (vạch đen trên nền trắng, dấu màu vuông nhỏ, lưới ô vuông, vòng tròn có viền trắng).

Sân, vùng chấm và code mẫu sinh bằng `python3 scripts/san/tao-bai-san-thi.py` (bài 1–5), `python3 scripts/san/tao-bai-san-thi-2.py` (bài 6–10), `python3 scripts/san/tao-bai-san-thi-3.py` (bài 11–15) và `python3 scripts/san/tao-bai-san-thi-4.py` (bài 16–19; lệnh này sinh lại cả 19 bài đầu), `python3 scripts/san/tao-bai-thiet-bi.py` (bài 20–22). Kiểm tra code mẫu trên mọi phiên bản sân: `node scripts/code-mau/kiem-tra-code-mau.js 12-san-thi-robot` (cần `python3 -m http.server 1337` trong `public/`).

| Bài | Cảm hứng từ loại cuộc thi | Ý lập trình | Cảm biến | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| 1. Dò line cứu hộ: dấu xanh ở ngã tư | dò line cứu hộ (đường có ngã tư, vạch đứt, dấu xanh) | lặp đến khi, nếu lồng nhau, và / hoặc | 2 mắt dò line + 2 cảm biến màu | hồng ngoại và ánh sáng nhìn thấy; đọc đúng thời điểm | 4 |
| 2. Mê cung cứu hộ | mê cung cứu hộ (lưới ô, ô hố đen, ô màu) | lặp đến khi, biến, nếu lồng nhau | siêu âm + cảm biến màu | thuật toán bàn tay phải; hai cảm biến bù chỗ mù | 3 |
| 3. Võ đài sumo | sumo robot | lặp n lần, quay mãi, đợi đến khi | siêu âm + mắt dò line | lực đẩy và ma sát trượt | 5 |
| 4. Thảm nhiệm vụ: phân loại kiện hàng | thảm nhiệm vụ (vật đặt sẵn, màu bốc thăm) | nếu … không thì nếu (ba nhánh) | cảm biến màu nhìn xa | ba kênh màu R, G, B; đẩy vật qua trọng tâm | 3 |
| 5. Đường đua dò line | dò line tốc độ | lặp đến khi, biến, phép tính | 2 mắt dò line | điều khiển tỉ lệ (chữ P trong PID); độ trễ | 1 |
| 6. Vòng quanh ba cột | thi lái robot vòng cọc | chạy hai bánh khác tốc độ, đợi đến khi | con quay | bán kính cung và tỉ số tốc độ; sai số cộng dồn | 1 |
| 7. Mê cung vạch | mê cung dò line | hai vòng lặp đến khi lồng nhau | mắt dò line + cảm biến màu dưới gầm | luật bàn tay trái trên đồ thị cây | 4 |
| 8. Xe tự lái né cột màu | xe tự lái thu nhỏ | lặp 4 lần, nếu … không thì | siêu âm + cảm biến màu nhìn xa | cảm nhận, quyết định, hành động; tiếng vang | 6 |
| 9. Mặt bàn không thành | robot trên mặt bàn | đợi đến khi, chọn tốc độ | mắt dò line + cảm biến màu dưới gầm | phản xạ hồng ngoại; quãng đường dừng; trọng tâm | 4 |
| 10. Gom lon vào gôn | dọn lon, đưa vật vào gôn | lặp 3 lần, đợi đến khi | siêu âm nhìn sang bên + mắt dò line | quét có hệ thống; chùm siêu âm; đẩy qua trọng tâm | 4 |
| 11. Đường đua hai vạch biên | xe tự lái chạy trong làn đường | lặp đến khi, nếu … không thì nếu | 2 mắt dò line đặt xa nhau + siêu âm | điều khiển có vùng chết; độ trễ | 1 |
| 12. Robot chữa cháy | robot chữa cháy trong nhà bốn phòng | lặp đến khi, nếu | siêu âm | cảm biến tìm lửa và 1/r²; ba yếu tố của sự cháy | 6 |
| 13. Phòng cứu nạn nhân | phòng cứu nạn sau phần dò line | lặp 2 lần, biến ±1, và / hoặc | cảm biến màu nhìn xa + cánh tay mang lồng | chuyển động tròn; lực hướng tâm | 4 |
| 14. Dốc và bập bênh | đường dò line có chướng ngại | đợi đến khi | cảm biến màu dưới gầm | mặt phẳng nghiêng; mô-men lực | 3 |
| 15. Robot đá bóng | robot đá bóng, bài sút gôn trống | tuần tự, đợi đến khi | siêu âm + mắt dò line | quán tính; lực cản | 4 |
| 16. Chuột mê cung | micromouse (lượt chạy nhanh) | khối riêng có tham số | con quay | loang nước: tìm kiếm theo chiều rộng | 1 |
| 17. Đẩy bóng sang sân bạn | đẩy bóng sang sân đối phương | lặp 4 lần, nếu … không thì | cảm biến màu nhìn xa + mắt dò line | quán tính; bất biến vòng lặp | 4 |
| 18. Rượt đuổi trên vạch | hai xe dò line đuổi nhau | lặp đến khi, biến, phép tính | mắt dò line + siêu âm | chuyển động đuổi nhau; tốc độ tương đối | 3 |
| 19. Bàn gom hàng | robot gom hàng ghi điểm có hạn giờ | khối riêng có tham số | con quay + cánh tay mang lồng | điểm trên giây; bài toán cái túi | 1 |
| 20. Thổi tắt nến | robot chữa cháy | biến, đợi đến khi | cảm biến lửa + con quay; quạt | nghịch đảo bình phương khoảng cách; vì sao gió làm tắt lửa | 5 |
| 21. Con lăn gom khối | robot gom vật ghi điểm | lặp n lần | con quay; con lăn hút vật | ma sát nghỉ, lực ép | 1 |
| 22. Thả hộp cứu thương | robot cứu hộ thả hộp | lặp n lần, chia quãng đường | con quay; máng thả hộp | quán tính của vật rời xe | 1 |

Ở các bài 1–4, 7–10, 12–15, 17 và 18, mỗi lần bấm Chạy, sân chọn ngẫu nhiên một phiên bản, nên học sinh không đo sẵn quãng đường được mà phải dùng cảm biến. Dạy sau các chặng cảm biến màu, cảm biến khoảng cách, vòng lặp và chặng 9 (Nhiệm vụ thám hiểm). Thứ tự gợi ý khi dạy: 9, 14, 3, 4, 12, 15, 6, 17, 10, 11, 1, 7, 5, 18, 16, 13, 19, 8, 2 (từ chương trình ngắn, một cảm biến tới chương trình dài, nhiều cảm biến).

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

## Bài 6. Vòng quanh ba cột

**Đề.** Sân 200 × 200 cm, ba cột cam đường kính 8 cm ở ba đỉnh tam giác đều cạnh 100 cm. Xe vòng cột 1 ngược chiều kim đồng hồ, cột 2 và cột 3 cùng chiều kim đồng hồ, rồi về ô xanh. Không có phiên bản khác, nên cả lớp so thời gian với nhau được.

**Chấm sao.**
- 1 sao: đi qua các mốc ẩn quanh từng cột theo đúng thứ tự, dừng ở ô đích.
- 2 sao: không chạm cột, xong trong 90 giây.
- 3 sao: dùng khối chạy hai bánh, xong trong 60 giây.

**Code mẫu (24 khối, 3 sao, 56–57 s).** Một cung tròn quanh cột 1:

```
đặt lại góc quay về 0
chạy bánh trái 24, bánh phải 40
đợi đến khi góc quay < −264
dừng
quay trái (270 + góc quay)        ← bù phần góc còn thiếu
```

**Nguyên lí cho giáo viên.** Xe quay quanh một tâm nằm trên đường nối dài hai trục bánh. Cả xe có cùng tốc độ góc ω, bánh cách tâm r chạy với tốc độ v = ω·r. Với khoảng cách hai bánh b, bán kính R tính tới giữa hai bánh:

v_trong / v_ngoài = (R − b/2) / (R + b/2)

Khoảng cách hai bánh hiệu dụng đo từ lượt chạy thử là khoảng 11,4 cm. Muốn R = 22 cm thì tỉ số phải là 16,3 / 27,7 ≈ 0,59, nên chọn 24 và 40.

Bước quay bù cần thiết vì xe không dừng tức thì, và mỗi góc sai sẽ thành độ lệch ngang ở đoạn thẳng sau: lệch ≈ quãng đường × sin(góc sai). Sai 5° trên 100 cm là lệch gần 9 cm.

Từ nguyên: *gyroscope* (con quay hồi chuyển) do Léon Foucault đặt năm 1852, ghép từ tiếng Hy Lạp *gŷros* "vòng tròn" và *skopeîn* "nhìn": dụng cụ để "nhìn thấy sự quay" của Trái Đất. "Hồi chuyển" là Hán Việt 回轉, "quay vòng". Con quay trong điện thoại và trong xe robot ngày nay không còn đĩa quay, mà là một mẩu silic rung rất nhỏ.

> Nói với học sinh: mấy bạn khoác vai nhau đi vòng tròn. Bạn ngoài cùng phải bước dài và nhanh, bạn trong cùng gần như giậm chân tại chỗ.

**Mở rộng.** Đổi hai số thành 48 và 80 (tỉ số giữ nguyên): vòng có còn như cũ không? Vì sao xe thật chạy nhanh thì vòng hay bị rộng ra?

## Bài 7. Mê cung vạch

**Đề.** Đường đi là vạch đen 3 cm trên lưới 5 × 5 nút cách nhau 40 cm. Xe phải tự dò tới ô đỏ. Bốn mê cung, đều không có vòng kín; luật bàn tay trái đi 11–20 đoạn.

**Chấm sao.**
- 1 sao: dừng ở ô đỏ.
- 2 sao: dùng cảm biến nhìn vạch, xong trong 240 giây.
- 3 sao: tối đa 7 khối.

**Code mẫu (7 khối, 3 sao trên cả 4 mê cung, 90–175 s tuỳ mê cung):**

```
đặt tốc độ 60 %
lặp lại cho đến khi màu cổng 7 thấy đỏ
  quay trái 90
  lặp lại cho đến khi độ sáng giữa < 50: quay phải 90
  đi 40
dừng
```

**Nguyên lí cho giáo viên.** Coi nút là đỉnh, vạch là cạnh thì mê cung là một **đồ thị**. Không có vòng kín thì đồ thị là một **cây**, và luật bàn tay trái đi hết cây theo chiều sâu: mỗi cạnh đi nhiều nhất hai lần, nên chắc chắn gặp đích. Nếu có vòng kín, luật này có thể đi quanh mãi. Đây chính là thuật toán "tìm theo chiều sâu" học ở tin học THPT.

Mắt dò line nằm trước trục bánh 12 cm. Khi xe đứng tâm trên nút và quay về một hướng, mắt nằm trên vạch của nhánh đó nếu có. Vì vậy xe "nhìn" được một nhánh mà chưa cần đi vào.

Từ nguyên: *thuật toán* dịch từ *algorithm*, bắt nguồn từ tên nhà toán học al-Khwārizmī (thế kỉ 9), người vùng Khwarazm ở Trung Á. Sách của ông dịch sang tiếng Latin mở đầu bằng "Dixit Algorizmi" (Algorizmi nói rằng), và tên người dần thành tên cách tính. "Thuật" 術 là cách làm, "toán" 算 là tính. *Nút* trong tiếng Anh là *node*, từ tiếng Latin *nodus*, "nút thắt".

> Nói với học sinh: vào mê cung, đặt tay trái lên tường và đi không nhấc tay ra. Có thể đi hơi xa, nhưng không bao giờ bị lạc.

**Lỗi hay gặp.** Dùng mắt dò line để hỏi "có thấy đỏ không": mắt hồng ngoại không phân biệt được màu, phải dùng cảm biến màu ở cổng 7.

**Mở rộng.** Đổi thành luật bàn tay phải: mê cung nào nhanh hơn, mê cung nào chậm hơn? Ghi lại đường đã đi, bỏ các ngõ cụt để lần sau đi đường ngắn nhất.

## Bài 8. Xe tự lái né cột màu

**Đề.** Đường vuông rộng 100 cm quanh khối tường đen 100 × 100 cm. Giữa mỗi cạnh có một cột 8 × 8 × 20 cm: đỏ thì qua bên phải, xanh lá thì qua bên trái. Sáu phiên bản đổi màu cột và chỗ đứng (lệch dọc tới 5 cm).

**Chấm sao.**
- 1 sao: qua đúng bên của bốn cột theo thứ tự, dừng ở ô xuất phát.
- 2 sao: không vào bên sai của cột nào, không chạm cột hay tường.
- 3 sao: dùng vòng lặp và khối "nếu", tối đa 26 khối, trong 150 giây.

**Xe:** siêu âm trên giá mũi; cảm biến màu nhìn xa gắn trên tay servo ở nắp, cao khoảng 12 cm, nhìn qua đầu siêu âm; con quay. Servo đứng yên ở giữa.

**Code mẫu (23 khối, 3 sao trên cả 6 phiên bản, 110–112 s):**

```
lặp lại 4 lần
  chạy tới mãi; đợi đến khi khoảng cách < 10; dừng
  nếu thấy đỏ: phải 90; đi 24; trái 90; đi 48; trái 90; đi 24; phải 90
  không thì:   trái 90; đi 24; phải 90; đi 48; phải 90; đi 24; trái 90
  chạy tới mãi; đợi đến khi khoảng cách < 38; dừng; quay phải 90
```

**Nguyên lí cho giáo viên.** Siêu âm phát xung 40 kHz, đo thời gian t tới khi tiếng vang về: d = v·t/2, với v ≈ 343 m/s ở 20 °C. Vật cách 10 cm thì t ≈ 0,58 ms. Cảm biến màu nhìn xa lấy trung bình ánh sáng trong một hình nón rộng 30°: ở khoảng cách d, vòng nhìn có bán kính d × tan 15° ≈ 0,27·d. Cột rộng 8 cm lấp đầy vòng nhìn khi cách khoảng 15 cm trở lại.

Ngưỡng 38 ở góc đường tính từ hình học: siêu âm nằm trước giữa hai bánh 13,5 cm, tường ngoài cách tim đường 50 cm, nên khi xe đứng giữa ngã rẽ siêu âm đọc khoảng 50 − 13,5 = 36,5 cm; cộng thêm quãng phanh thì thành 38.

Từ nguyên: *tự lái* tiếng Anh là *autonomous*, từ tiếng Hy Lạp *autós* "tự mình" và *nómos* "luật": kẻ tự đặt luật cho mình. Từ này vốn dùng cho thành phố tự trị, sau mới dùng cho máy. Tiếng Trung là 自动驾驶 (tự động giá sử: tự động cầm cương, lái xe).

> Nói với học sinh: bạn đi trong hành lang đông người. Thấy người phía trước thì nhìn xem họ nhường bên nào, rồi mới bước tránh sang bên đó.

**Mở rộng.** Xe dừng hẳn trước mỗi cột nên an toàn mà chậm. Làm sao đọc màu khi xe còn đang chạy? Khi đó cần đọc màu ở khoảng cách bao nhiêu?

## Bài 9. Mặt bàn không thành

**Đề.** Mặt bàn 240 × 80 cm treo cao, không có thành. Xe đẩy lon rơi khỏi mép xa rồi về khu nhà màu đỏ. Bốn phiên bản đổi chỗ xe và chỗ lon. Xe rơi thì lượt chạy kết thúc.

**Chấm sao.**
- 1 sao: lon rơi, xe dừng trong khu nhà.
- 2 sao: xong trong 60 giây.
- 3 sao: dùng khối độ sáng phản xạ, tối đa 11 khối.

**Code mẫu (10 khối, 3 sao trên cả 4 phiên bản, 33,5–35 s):**

```
đặt tốc độ 20 %; chạy tới mãi
đợi đến khi độ sáng giữa < 40; dừng
lùi 20; quay phải 180
đặt tốc độ 50 %; chạy tới mãi
đợi đến khi màu cổng 7 thấy đỏ; đi 10
```

**Số đo khi thử các tốc độ khác:**

| Tốc độ lúc đẩy | Kết quả (mỗi phiên bản sân ít nhất một lượt) |
|---|---|
| 20 % | không rơi lượt nào (20 lượt) |
| 40 % | không rơi lượt nào (8 lượt) |
| 60 % | rơi 3 trong 4 phiên bản |
| 100 % | rơi cả 2 phiên bản đã thử |

Lời giải sai để so sánh: đo sẵn rồi đi 196 cm. Lon rơi khi xe xuất phát ở x = −89, nhưng vẫn còn trên bàn khi xe xuất phát ở x = −104.

**Nguyên lí cho giáo viên.** Lượng hồng ngoại quay về mắt giảm rất nhanh khi mặt phản xạ lùi ra xa, nên ngoài mép bàn số đo gần 0. Quãng đường dừng gồm hai phần: s = v·t_phản ứng + v²/(2a). Mắt dò nằm trước bánh trước nhỏ khoảng 2 cm, và bánh chủ động còn lùi sau 12 cm. Khi bánh nhỏ ra khỏi mép thì mũi xe chúi xuống. Lon rơi khi trọng tâm của nó vượt qua mép bàn: lúc đó trọng lực tạo mô-men làm lon lật ra ngoài.

Từ nguyên: *hồng ngoại* là Hán Việt 紅外, "phía ngoài màu đỏ" của dải quang phổ. Tiếng Anh *infrared* dùng tiếng Latin *infra*, "phía dưới": tần số thấp hơn đỏ. Cùng một thứ ánh sáng, tiếng Trung và tiếng Việt nhìn theo vị trí trên dải màu, tiếng Anh nhìn theo thang cao thấp. William Herschel phát hiện ra nó năm 1800 khi đặt nhiệt kế ngoài vạch đỏ và thấy nhiệt kế vẫn nóng lên.

> Nói với học sinh: đi trong phòng tối gần cầu thang, bạn đưa chân ra dò trước. Hết sàn thì rụt chân lại. Đi càng nhanh càng khó rụt kịp.

## Bài 10. Gom lon vào gôn

**Đề.** Sân 240 × 200 cm, ba lon đứng rải rác, vùng gôn xanh nhạt ở phía trên vạch đen. Bốn phiên bản, các lon luôn cách nhau ít nhất 40 cm theo chiều ngang.

**Chấm sao.**
- 1 sao: lon bên trái nhất nằm trong gôn.
- 2 sao: cả ba lon nằm trong gôn.
- 3 sao: dùng vòng lặp và siêu âm, tối đa 13 khối, trong 120 giây.

**Code mẫu (11 khối, 3 sao trên cả 4 phiên bản, 53–56 s):**

```
lặp lại 3 lần
  chạy tới mãi; đợi đến khi khoảng cách < 60; dừng
  đi 11; quay trái 90
  chạy tới mãi; đợi đến khi độ sáng giữa < 50; dừng
  lùi 97; quay phải 90
```

**Nguyên lí cho giáo viên.** Chùm siêu âm loe ra nên lon được "thấy" sớm khi còn chếch phía trước; ngoài ra siêu âm gắn trước trục bánh, còn xe quay quanh trục bánh. Hai điều này cộng lại thành quãng đi thêm 11 cm, xác định bằng cách đo thử. Nếu bỏ bước này: mũi xe lệch lon khoảng 11 cm, và khi chạy thử mỗi lượt chỉ được nhiều nhất một lon vào gôn. Đi thêm 8 cm thì còn lệch 3 cm, đôi lúc vẫn trượt lon (3 trong 29 lượt); 11 cm thì không trượt lượt nào. Quét theo làn song song là cách máy gặt, máy hút bụi và tàu tìm kiếm cứu nạn dùng để không bỏ sót chỗ nào.

Từ nguyên: *gôn* mượn từ tiếng Anh *goal*, có mặt trong tiếng Việt cùng với môn bóng đá. Trong tiếng Anh trung đại, *gol* có nghĩa "ranh giới, giới hạn"; gốc xa hơn chưa rõ. Tiếng Việt còn gọi là "khung thành", tiếng Trung là 球門 (cầu môn, "cửa bóng"), từ đó ta có "cầu môn".

> Nói với học sinh: nhặt rác trên sân trường, bạn đi dọc hàng rào và nhìn sang một bên. Thấy rác thì bước vào nhặt, rồi quay lại đúng chỗ cũ đi tiếp.

**Mở rộng.** Nếu không biết trước có mấy lon thì lặp đến khi nào? (Gợi ý: đến khi chạy hết sân; có thể đếm bằng quãng đường hoặc thêm một siêu âm ở mũi.)

## Bài 11. Đường đua hai vạch biên

**Đề.** Đường trắng rộng 20 cm, mỗi mép có vạch đen 4 cm. Xe chạy giữa hai vạch, đi thẳng qua chỗ đường tự cắt nhau, dừng trước hộp trắng. Không có phiên bản khác.

**Chấm sao.** 1 sao: qua sáu mốc ẩn theo thứ tự và dừng trước hộp. 2 sao: không chạm hộp, trong 60 giây. 3 sao: dùng mắt dò line và siêu âm, trong 40 giây.

**Code mẫu (7 khối, 3 sao, khoảng 27 giây; 8/8 lượt trên bản vẽ cuối):**

```
lặp lại cho đến khi khoảng cách < 12
  nếu sáng trái < 50: chạy bánh 40, −15
  không thì nếu sáng phải < 50: chạy bánh −15, 40
  không thì: chạy bánh 45, 45
dừng
```

**Nguyên lí cho giáo viên.** Bài dò line thường cho xe bám theo vạch: số đo cho biết xe lệch bao nhiêu. Ở đây vạch là **giới hạn**, và cảm biến chỉ báo khi đã chạm giới hạn. Kiểu điều khiển này gọi là điều khiển bật/tắt có **vùng chết**: trong vùng giữa hai vạch, chương trình không sửa gì. Bình nóng lạnh cũng làm vậy: nguội quá thì bật, nóng quá thì tắt, ở giữa thì để yên.

Mỗi vòng lặp đọc ba số đo, mất khoảng 0,075 giây. Ở tốc độ 45 % xe đi được chừng 2 cm trong thời gian đó. Vạch phải rộng hơn quãng này, nếu không mắt có thể nhảy qua vạch mà không thấy. Bản vẽ đầu dùng vạch 2 cm và xe bị lạc đúng vì lí do này, nên sân dùng vạch 4 cm.

**Lời giải khác đã thử:**

- Bẻ lái quá nhẹ (45 / 25): xe vượt vạch, lạc ra ngoài từ khúc cua sau mốc 3.
- Lái ngược bên (thấy vạch trái lại rẽ trái): xe chạy lung tung, không tới đích.
- Nhanh hơn (chạy 70 / 70, bẻ lái 60 / −20): vẫn 3 sao, khoảng 18 giây. Đây là hướng cho nhóm muốn đua.

Từ nguyên: *biên* là chữ Hán 邊, "bờ, mép", cũng có trong "biên giới", "đường biên". Tiếng Anh *border* cùng gốc với *board*, vốn chỉ tấm ván ở mép thuyền.

> Nói với học sinh: đi xe đạp trên làn đường của mình. Sắp cán vạch bên nào thì lái về phía kia, đang ở giữa thì cứ đi thẳng.

**Mở rộng.** Tăng dần tốc độ cho tới khi xe lạc. Tính xem trong một vòng lặp xe đã đi được bao nhiêu.

## Bài 12. Robot chữa cháy

**Đề.** Ngôi nhà 240 × 240 cm có hành lang rộng 40 cm và bốn phòng. Nến (cột đỏ cao 16 cm) đứng giữa vòng tròn trắng trong một phòng. Xe phải tìm đúng phòng, vào vòng trắng, đứng yên 2 giây. Sáu phiên bản: đủ bốn phòng, vị trí nến trong phòng xê dịch vài cm.

**Chấm sao.** 1 sao: đứng yên ít nhất 1,5 giây trong vòng trắng. 2 sao: không chạm tường hay nến, không vào nhầm phòng. 3 sao: dùng siêu âm và vòng lặp, tối đa 16 khối, trong 60 giây.

**Code mẫu (12 khối, 3 sao trên cả 6 phiên bản, 11–26 giây tuỳ phòng; 12/12 lượt):**

```
đi 60; quay trái 90
lặp lại cho đến khi khoảng cách < 80
  quay phải 180
  nếu khoảng cách > 80: quay trái 90; đi 60; quay trái 90
chạy tới mãi; đợi đến khi khoảng cách < 12; dừng
nghỉ 2 giây
```

**Số đo:** đứng giữa hành lang, phòng trống đo khoảng 100 cm, phòng có nến đo 48–62 cm. Ngưỡng 80 nằm giữa.

**Nguyên lí cho giáo viên.** Cuộc thi thật dùng cảm biến hồng ngoại hoặc tử ngoại để tìm lửa. Ngọn nến gần như một nguồn điểm nên cường độ nhận được giảm theo 1/r². Ở đây chưa có cảm biến lửa, nên bài đổi thành tìm vật bằng siêu âm; nên nói rõ điều này với học sinh. Ba yếu tố của sự cháy (chất cháy, oxi, nhiệt) có trong KHTN 6 và KHTN 8: quạt thổi tan hơi nến và làm nguội bấc.

Từ nguyên: *hoả* 火 trong "cứu hoả", "hoả hoạn" là chữ tượng hình vẽ ngọn lửa. Tiếng Anh *fire* cùng gốc với tiếng Hy Lạp *pŷr*, gốc của *pyromania* và *pyrotechnics* (pháo hoa). "Cứu hoả" nghĩa đen là "cứu khỏi lửa", tiếng Trung nay hay dùng 消防 (tiêu phòng: dập tắt và phòng ngừa).

> Nói với học sinh: chơi trốn tìm, bạn chỉ cần đứng ở cửa ngó vào từng phòng, không phải đi hết phòng.

**Mở rộng.** Cho xe quay về ô xuất phát sau khi dập lửa. Xe phải nhớ đã đi mấy lần 60 cm: cần một biến đếm.

## Bài 13. Phòng cứu nạn nhân

**Đề.** Hai nạn nhân (khối tròn thấp, xanh lá hoặc đỏ) nằm trên đường giữa sân 220 × 220 cm. Xanh lá đưa về khu bên trái, đỏ về khu bên phải. Bốn phiên bản đổi màu và chỗ nằm. Bài để chế độ khối **Nâng cao** vì cần khối "động cơ … quay tới góc".

**Chấm sao.** 1 sao: nạn nhân thứ nhất đúng khu. 2 sao: cả hai đúng khu. 3 sao: thêm vòng lặp và cảm biến màu, trong 120 giây.

**Xe:** cánh tay một đoạn ở mũi (động cơ cổng C) mang lồng hình chữ U, cảm biến màu nhìn xa trên mũi, con quay.

**Code mẫu (17 khối, 3 sao trên cả 4 phiên bản, 44–45 giây; 16/16 lượt):**

```
động cơ C quay tới góc 80                       ← giơ lồng
lặp lại 2 lần
  đặt tốc độ 30; chạy tới mãi
  đợi đến khi (thấy đỏ hoặc thấy xanh lá); dừng
  nếu thấy đỏ: đặt hướng = 1, không thì: đặt hướng = −1
  đi 16                                          ← áp sát
  động cơ C quay tới góc 0                       ← hạ lồng
  đặt tốc độ 50; quay phải 90 × hướng; đi 65
  động cơ C quay tới góc 80; lùi 65; quay phải −90 × hướng
```

**Vì sao phải đi thêm 16 cm.** Màu đỏ được thấy từ xa hơn màu xanh lá, nên chỗ dừng lần đầu không cố định. Đi tới khi nạn nhân chạm mũi xe thì lần nào họ cũng nằm đúng một chỗ dưới lồng. Hạ lồng khi còn ở xa thì thanh lồng đè lên nạn nhân và xe bị kẹt.

**Lời giải sai để so sánh:**

- Không nhìn màu, lúc nào cũng rẽ trái: nạn nhân đỏ vào nhầm khu, 0 sao.
- Rẽ trái mà không hạ lồng: nạn nhân ở lại giữa sân, 0 sao.

**Nguyên lí cho giáo viên.** Khi xe quay, nạn nhân cách tâm quay khoảng 17 cm và chuyển động tròn. Thanh lồng và ma sát sàn tạo ra lực hướng tâm giữ nó trên đường tròn. Đẩy bằng mũi phẳng thì không có gì chặn phía ngoài nên vật văng ra theo hướng tiếp tuyến. Dùng 1 và −1 để chỉ hướng là cách dùng số có dấu rất gần với toán lớp 6.

Từ nguyên: việc phân loại nạn nhân tiếng Anh gọi là *triage*, từ tiếng Pháp *trier*, "chọn, sàng lọc", ban đầu dùng cho việc phân loại len và cà phê. Bác sĩ quân y Dominique-Jean Larrey thời Napoléon thường được coi là người mở đầu việc chữa thương binh theo mức độ nặng nhẹ thay vì theo cấp bậc. *Nạn nhân* là Hán Việt 難人, "người gặp nạn".

> Nói với học sinh: úp cái cốc lên viên bi rồi kéo cốc đi. Viên bi phải đi theo, kể cả khi bạn rẽ ngang.

## Bài 14. Dốc và bập bênh

**Đề.** Xe leo dốc lên sàn cầu cao 8 cm, rẽ phải, xuống dốc 10°, qua tấm ván bập bênh dài 90 cm, dừng ở ô đích. Ba phiên bản: dốc lên 7°, 9°, 11° và chỗ xuất phát khác nhau. Ô đỏ trên sàn cầu và ở đích để cảm biến màu nhận ra.

**Chấm sao.** 1 sao: qua cầu, qua hai nửa tấm ván theo thứ tự, dừng ở ô đích. 2 sao: trong 60 giây. 3 sao: dùng cảm biến màu, tối đa 11 khối.

**Code mẫu (9 khối, 3 sao trên cả 3 phiên bản, 18–20 giây; 9/9 lượt):**

```
đặt tốc độ 50
chạy tới mãi; đợi đến khi thấy đỏ; dừng; quay phải 90
đi 15                                            ← ra khỏi ô đỏ cũ
chạy tới mãi; đợi đến khi thấy đỏ; dừng
```

**Số đã thử:** tốc độ 25, 50 và 75 % đều được 3 sao (38, 19 và 14 giây). Ở 10 % xe mất hơn 90 giây, có lượt hết giờ khi chưa tới ván. Ở 100 % có lượt xe chạy vọt qua ô đỏ ở đích mà không dừng, vì cảm biến không kịp đọc. Đo sẵn quãng đường (đi 122, phải 90, đi 240) thì dừng hụt 20–45 cm: bánh trượt một ít trên dốc và chỗ xuất phát mỗi lần một khác.

**Nguyên lí cho giáo viên.** Phân tích trọng lực trên mặt nghiêng góc α: thành phần dọc dốc P·sin α, thành phần ép vuông góc P·cos α. Xe leo được khi lực kéo của bánh lớn hơn P·sin α, và lực kéo không vượt quá ma sát nghỉ cực đại μ·N. Bỏ qua chuyện bi tự do đỡ một phần trọng lượng thì điều kiện là tan α < μ.

Tấm bập bênh quay quanh trục khi tổng mô-men đổi dấu. Mô-men của xe là trọng lượng nhân khoảng cách tới trục, nên ván lật gần như ngay khi trọng tâm xe đi qua trục. Ván được làm lệch 3 cm để lúc đầu luôn chúi về phía xe tới.

Giả lập bài này tính lực thật: trọng lực, ma sát, động cơ. Khe giữa sân và mũi xe thấp nên dốc trên khoảng 12° dễ cạ mũi, vì vậy bài dừng ở 11°.

Từ nguyên: *bập bênh* là từ láy tượng hình của tiếng Việt, gợi cảnh nhấp nhô lên xuống. Tiếng Anh *seesaw* cũng là từ láy, từ *saw* (cái cưa), theo nhịp kéo qua kéo lại của hai người thợ xẻ. Tiếng Pháp gọi là *bascule*, tiếng Trung là 跷跷板 (kiễu kiễu bản, "tấm ván nhổng lên").

> Nói với học sinh: đẩy xe đạp lên dốc nặng hơn đẩy trên đường bằng, vì dốc luôn muốn kéo xe tụt lại.

## Bài 15. Robot đá bóng

**Đề.** Xe đứng giữa bóng và gôn, mũi quay về phía bóng. Phải vòng ra sau bóng rồi sút vào gôn trống rộng 90 cm. Xe không được vượt vạch đen, bóng tự lăn 60 cm còn lại. Bốn phiên bản đổi chỗ xe và bóng.

**Chấm sao.** 1 sao: bóng trong gôn. 2 sao: điểm giữa hai bánh xe không vượt vạch đen. 3 sao: thêm siêu âm và mắt dò line, trong 45 giây.

**Code mẫu (15 khối, 3 sao trên cả 4 phiên bản, 29–30 giây; 16/16 lượt):**

```
chạy tới mãi; đợi đến khi khoảng cách < 12; dừng
phải 90; đi 25; trái 90; đi 60; trái 90; đi 25; trái 90
đặt tốc độ 100; chạy tới mãi
đợi đến khi độ sáng giữa < 30; dừng
nghỉ 5 giây                                      ← chờ bóng lăn tới gôn
```

**Bóng lăn được bao xa tuỳ tốc độ sút:** với tốc độ 40, 60 và 100 % bóng đều vào gôn. Ở 20 % bóng dừng giữa đường. Đẩy thẳng ngay từ đầu thì bóng lăn ra xa gôn.

**Nguyên lí cho giáo viên.** Xe dừng ở vạch nhưng bóng giữ vận tốc theo quán tính (định luật I Newton). Trong giả lập, lực cản tỉ lệ với vận tốc, nên quãng đường lăn gần như tỉ lệ thuận với vận tốc lúc rời xe. Bóng thật trên cỏ chịu ma sát lăn gần như không đổi, quãng đường khi đó tỉ lệ với bình phương vận tốc. Đây là chỗ hay để bàn với học sinh giỏi về việc mô hình khác thực tế ra sao.

Từ nguyên: *quán tính* là Hán Việt 慣性: quán = quen, tính = tính chất, "tính quen giữ nguyên". Tiếng Anh *inertia* từ tiếng Latin *iners*, "lười, không hoạt động" (in- "không" + ars "tài khéo"). Kepler là người đưa từ này vào vật lí để chỉ sự ì của vật chất. Cùng một hiện tượng, tiếng Hán nhìn là "thói quen", tiếng Latin nhìn là "lười".

> Nói với học sinh: muốn sút về phía gôn, bạn phải chạy ra sau quả bóng. Chân dừng lại rồi mà bóng vẫn lăn.

## Bài 16. Chuột mê cung

**Đề.** Mê cung 8 × 8 ô, mỗi ô 40 cm. Xe đi từ góc dưới bên trái vào bốn ô vàng ở giữa bằng đường ngắn nhất. Mê cung cố định để cả lớp cùng giải trên giấy.

**Chấm sao.** 1 sao: vào được bốn ô giữa. 2 sao: không chạm tường. 3 sao: đi không quá 590 cm và xong trong 75 giây.

**Các con số loang nước** (0 là đích, hàng dưới cùng bên trái là ô xuất phát):

```
 11  10   9   8   7   6   7   6
 10  11  10   5   4   5   4   5
  9   8   7   6   3   2   3   4
 10  11   8   0   0   1   2   5
 11  12  13   0   0   2   3   6
 12  13  14  15  14  13   4   5
 13  14  13  14  11  12   7   6
 14  13  12  11  10   9   8   7
```

Đường ngắn nhất dài 14 ô: lên 5, phải 3, lên 1, phải 1, xuống 1, phải 1, xuống 1, trái 1. Đường ngắn thứ nhì dài 18 ô.

**Code mẫu (11 khối, 3 sao, 57–58 giây; 3/3 lượt):**

```
đặt tốc độ 60
tới (5; 90)   tới (3; −90)   tới (1; 90)   tới (1; 90)
tới (1; −90)  tới (1; 90)    tới (1; 90)   tới (1; 0)

khối riêng tới (ô; góc):  đi 40 × ô;  quay phải góc
```

**Lời giải khác đã thử:** đi đường 18 ô thì tới đích, không chạm tường nhưng dài 720 cm, được 2 sao.

**Khác với cuộc thi thật.** Chuột thật chưa biết bản đồ: lượt đầu nó vừa đi vừa ghi tường, lượt sau mới chạy nhanh. Bài này chỉ có lượt chạy nhanh, phần tìm đường học sinh làm trên giấy.

**Nguyên lí cho giáo viên.** Loang nước là tìm kiếm theo chiều rộng (breadth-first search): xét hết các ô cách đích 1 bước rồi mới tới các ô cách 2 bước. Vì vậy con số ghi vào ô lần đầu luôn là số bước ít nhất. Bám tay vào tường chỉ chắc tới đích khi đích nằm sát tường nối liền với tường ngoài. Ở đây tường quanh đích không nối với tường ngoài, nên cả tay trái lẫn tay phải đều đi vòng mãi. So sánh với bài 2 và bài 7, nơi bám tay luôn thắng.

Từ nguyên: *mê cung* 迷宮: mê = lạc, cung = cung điện, "cung điện làm người ta lạc". Tiếng Anh *maze* cùng gốc với *amaze* (làm sững sờ). *Labyrinth* từ tiếng Hy Lạp *labýrinthos*, toà nhà nhốt quái vật Minotaur trong thần thoại đảo Crete.

> Nói với học sinh: đổ nước vào đích, nước lan ra từng ô. Đi ngược dòng nước là tới đích.

**Mở rộng.** Che một lối đi trên đường ngắn nhất rồi cho học sinh tính lại các con số. Bao nhiêu ô đổi số?

## Bài 17. Đẩy bóng sang sân bạn

**Đề.** Bốn quả bóng nằm trên bốn làn của sân nhà. Đẩy bóng vàng qua vạch đen (+1 điểm mỗi quả), để yên bóng xanh (−2 điểm nếu lọt sang). Bốn phiên bản đổi thứ tự màu.

**Chấm sao.** 1 sao: được ít nhất 1 điểm. 2 sao: cả bốn bóng nằm đúng sân. 3 sao: thêm xe không sang sân bạn, dùng vòng lặp và cảm biến màu, trong 90 giây.

**Code mẫu (13 khối, 3 sao trên cả 4 phiên bản, 71–77 giây; 20/20 lượt):**

```
đặt tốc độ 80
lặp lại 4 lần
  đi 20                                         ← mũi sát bóng
  nếu cảm biến màu thấy vàng
    chạy tới mãi; đợi đến khi độ sáng giữa < 30; dừng; lùi 88
  không thì: lùi 20
  quay phải 90; đi 40; quay trái 90             ← sang làn kế tiếp
nghỉ 2 giây
```

**Bẫy hay gặp.** Xe có hai cảm biến đọc được màu: màu nhìn xa (cổng 2) và mắt dò line (cổng 3). Mắt dò line không thấy màu vàng. Khối "thấy màu" phải chọn đúng **cổng 2**.

**Lời giải sai để so sánh:** đẩy cả bốn quả, không nhìn màu. Ba vàng một xanh thì được 1 điểm (1 sao), hai vàng hai xanh thì −2 điểm (0 sao).

**Khác với cuộc thi thật.** Bản gốc có hai đội, mỗi đội hai robot, và bóng bàn lăn hai chiều. Ở đây chỉ có một xe và không có đối thủ đẩy bóng trả lại.

**Nguyên lí cho giáo viên.** Bóng rời mũi xe khi xe phanh. Bóng không bị phanh nên giữ vận tốc theo quán tính, lăn chậm dần do ma sát lăn và lực cản. Về lập trình, hai nhánh của lệnh "nếu" đều đưa xe về cùng một hàng: điều kiện đúng trước mỗi vòng lặp thì cũng đúng sau vòng lặp. Tin học gọi đó là **bất biến vòng lặp**.

Từ nguyên: tiếng Anh *tennis* có lẽ từ tiếng Pháp *tenez!*, "này, đỡ lấy!", lời người giao bóng hô trước khi đánh. *Bóng* trong tiếng Việt vừa là quả bóng, vừa là bóng râm, bóng hình. *Robot* từ tiếng Séc *robota*, "lao dịch", xuất hiện trong vở kịch R.U.R. của Karel Čapek năm 1920.

> Nói với học sinh: dọn phòng thì phải nhìn xem món nào là rác, món nào còn dùng, rồi mới bỏ đi.

## Bài 18. Rượt đuổi trên vạch

**Đề.** Hai xe chạy cùng chiều trên đường khép kín dài 5,2 m, lúc đầu cách nhau nửa vòng (260 cm). Xe trước chạy đều 10, 12 hoặc 14 cm/s (ba phiên bản). Xe của học sinh phải đuổi kịp rồi dừng, không đâm vào. Xe trước kéo theo một thùng tròn.

**Vì sao có thùng tròn?** Bản đầu không có thùng, và ở phiên bản 12 cm/s có 4/8 lượt xe đâm vào đuôi xe trước ở khúc cua. Mặt sau của xe trước nằm xiên nên sóng siêu âm dội sang bên, cảm biến không nhận lại được. Mặt trụ luôn có một chỗ vuông góc với tia sóng, nên hướng nào cũng thấy. Tàu thuyền cũng gắn bộ phản xạ góc để radar tàu khác nhìn thấy mình, cùng một mục đích.

**Chấm sao.** 1 sao: có lúc khe hở không quá 14 cm, sau khi chạy theo vạch qua hai mốc. 2 sao: không đâm, trong 60 giây. 3 sao: dùng mắt dò line và siêu âm, trong 30 giây.

**Code mẫu (4 khối, 3 sao trên cả 3 phiên bản, 16–22 giây; 18/18 lượt):**

```
lặp lại cho đến khi khoảng cách < 12
  đặt lệch = độ sáng giữa − 50
  chạy bánh 50 − 0,6 × lệch, 50 + 0,6 × lệch
dừng
```

**So sánh tính toán với số đo.** Xe đuổi chạy khoảng 25 cm/s. Lúc đầu trục bánh xe cách tâm thùng 272 cm dọc theo vạch, lúc dừng còn khoảng 32 cm (nửa thùng 5, khoảng cách dừng 12, mũi xe 15). Vậy phải thu hẹp 240 cm.

| Xe trước | Hiệu tốc độ | Tính ra | Đo được |
|---|---|---|---|
| 10 cm/s | 15 cm/s | 240 ÷ 15 = 16,0 giây | 16,2 giây |
| 12 cm/s | 13 cm/s | 240 ÷ 13 = 18,5 giây | 18,6 giây |
| 14 cm/s | 11 cm/s | 240 ÷ 11 = 21,8 giây | 21,5 giây |

**Lời giải khác đã thử:**

- Tốc độ 60 %: 12–15 giây, vẫn 3 sao. Trên máy yếu dễ lạc vạch hơn.
- Tốc độ 40 %, hệ số 0,5: 21 đến 31 giây, phiên bản nhanh nhất chỉ được 2 sao.
- Bật/tắt 60/20: 3 sao ở hai phiên bản đã thử (22 và 27 giây).
- Tốc độ 20 %: mất 105 giây với xe trước 10 cm/s, không bao giờ đuổi kịp xe 14 cm/s.
- Quay đầu lại đón đường: 0 sao, vì không chạy theo vạch qua các mốc.

**Khác với cuộc thi thật.** Xe trước là xe của máy, chạy đều theo vạch và không phản ứng lại. Đấu hai xe do hai học sinh lập trình thì web chưa làm được.

**Nguyên lí cho giáo viên.** Đây là bài toán chuyển động cùng chiều của Toán 5 và Vật lí 10: t = d / (v₁ − v₂). Trong hệ quy chiếu gắn với xe trước, xe sau tiến lại với vận tốc tương đối v₁ − v₂. Vẽ quãng đường theo thời gian của hai xe trên cùng một đồ thị thì chỗ hai đường cắt nhau là lúc đuổi kịp.

Từ nguyên: *tốc độ* 速度: tốc = nhanh, độ = mức. Tiếng Anh *speed* từ tiếng Anh cổ *spēd*, vốn nghĩa là "thành công, thịnh vượng", còn sót trong lời chúc cổ *Godspeed*. Nghĩa "nhanh" đến sau. *Velocity* từ tiếng Latin *velox*, "nhanh".

> Nói với học sinh: hai bạn chạy quanh sân trường. Mỗi giây bạn nhanh chỉ gần thêm được đúng phần mình chạy hơn.

**Mở rộng.** Cho học sinh đổi tốc độ 50 thành 40, đoán thời gian trước, chạy, rồi so sánh.

## Bài 19. Bàn gom hàng

**Đề.** Trận đấu dài 75 giây. Bốn kiện hàng 2, 4, 1 và 5 điểm nằm ở bốn hàng, xa gần khác nhau. Kéo hàng về kho rồi đưa xe về nhà trước khi hết giờ. Bài để chế độ khối **Nâng cao** vì cần khối "động cơ … quay tới góc". Sân cố định, như bàn thi thật trong một mùa giải.

**Chấm sao.** Hết 75 giây thì chương trình tự dừng và chấm. 1 sao: ít nhất 2 điểm. 2 sao: ít nhất 6 điểm và xe ở nhà. 3 sao: ít nhất 11 điểm, xe ở nhà, dùng khối riêng.

**Code mẫu (18 khối, 3 sao, 70–71 giây; 5/5 lượt):**

```
động cơ C quay tới góc 80; đặt tốc độ 80
lấy (48)                                       ← kiện 2 điểm
trái 90; đi 45; phải 90;  lấy (148)            ← kiện 4 điểm
trái 90; đi 90; phải 90;  lấy (118)            ← kiện 5 điểm, bỏ qua hàng thứ ba
trái 90; lùi 135; phải 90                      ← về nhà

khối riêng lấy (xa):  đi xa;  C tới góc 0;  lùi xa;  C tới góc 80
```

**Bảng điểm trên giây** (tốc độ 80 %, đo trên sân ảo, làm tròn; mỗi lần đổi sang hàng kế tiếp mất thêm khoảng 8 giây):

| Kiện | Điểm | Thời gian lấy | Điểm mỗi giây |
|---|---|---|---|
| Xanh lá | 2 | 9 giây | 0,22 |
| Xanh dương | 4 | 16 giây | 0,25 |
| Nâu | 1 | 8 giây | 0,13 |
| Đỏ | 5 | 14 giây | 0,36 |

Lấy cả bốn kiện ở tốc độ 80 % cần hơn 80 giây, nên phải bỏ một kiện.

**Lời giải khác đã thử:**

- Lấy lần lượt cả bốn kiện: hết giờ khi xe chưa về nhà, chỉ được 1 sao. Tăng lên tốc độ 100 % cũng không kịp.
- Lấy hai kiện gần (2 và 1 điểm): về nhà ở giây 49 nhưng chỉ có 3 điểm, 1 sao.

**Khác với cuộc thi thật.** Bản gốc có hai đội cùng sân, giành nhau hàng. Ở đây chỉ có một xe đấu với đồng hồ.

**Nguyên lí cho giáo viên.** Đây là **bài toán cái túi** (knapsack problem). Chọn theo tỉ số điểm/giây là cách làm nhanh và thường tốt, nhưng không phải lúc nào cũng cho kết quả tốt nhất, vì các kiện không chia nhỏ được. Với bốn kiện thì chỉ có 16 cách chọn, học sinh liệt kê hết được. Mỗi kiện thêm vào làm số cách chọn tăng gấp đôi.

Từ nguyên: *chiến lược* 戰略: chiến = đánh nhau, lược = mưu tính. Tiếng Anh *strategy* từ tiếng Hy Lạp *stratēgós*, "tướng quân": stratós (đạo quân) + ágein (dẫn dắt). Còn *chiến thuật* (*tactics*) từ *taktikós*, "sắp xếp đội hình". Chọn kiện nào là chiến lược, kéo kiện thế nào cho khéo là chiến thuật.

> Nói với học sinh: đi siêu thị chỉ có 2 phút, được lấy gì thì lấy. Bạn chạy tới kệ nào trước?

**Mở rộng.** Đổi hạn giờ thành 60 giây (tưởng tượng), hỏi nên lấy những kiện nào.

## Bài 20. Thổi tắt nến

**Đề.** Nến cách xe 60 cm, mỗi lượt ở một hướng khác. Tìm hướng ngọn lửa, lại gần, bật quạt thổi tắt.

**Chấm sao.** 1 sao: nến tắt. 2 sao: có dùng khối "độ mạnh ngọn lửa". 3 sao: tối đa 20 khối, trong 30 giây.

**Code mẫu (3 sao trên cả 5 hướng, 5–9 giây):**

```
tốc độ 10 %; xoay phải
đợi đến khi lửa > 10;  mép đầu = góc quay
đợi đến khi lửa < 10;  dừng
quay trái (góc quay − mép đầu) ÷ 2
tốc độ 40 %; chạy tới; đợi đến khi lửa > 60; dừng
bật quạt; đợi đến khi lửa < 5; tắt quạt
```

**Lỗi hay gặp.** Xoay ở tốc độ 25 %: xe đọc cảm biến trễ nên hai mép bị ghi lệch, xe đi chệch hướng và được 0 sao.

**Nguyên lí cho giáo viên.** Ngọn lửa toả hồng ngoại đều mọi hướng, cường độ E = P ÷ (4πr²). Số đo trên sân ảo khi nến cách trục bánh 80, 60, 45, 35 cm lần lượt khoảng 9, 18, 38, 80. Vẽ số đo theo 1/r² (r tính từ mắt cảm biến, tức là trừ đi khoảng 12 cm) thì các điểm nằm gần một đường thẳng.

> Nói với học sinh: đọc sách dưới đèn, ra xa gấp đôi thì trang sách chỉ còn sáng bằng một phần tư.

Từ nguyên: *hồng ngoại* 紅外 = ngoài màu đỏ; tiếng Anh *infrared*, tiếng Latin *infra* = bên dưới (tần số thấp hơn ánh sáng đỏ).

**Mở rộng.** Cho học sinh ghi số đo ở năm khoảng cách rồi tự tìm ra quy luật.

## Bài 21. Con lăn gom khối

**Đề.** Khối gần vào kho 1, khối xa vào kho 2, dùng hai con lăn ở mũi xe.

**Chấm sao.** 1 sao: đúng kho. 2 sao: dùng khối "con lăn" và vòng lặp. 3 sao: tối đa 14 khối, trong 45 giây.

**Code mẫu (3 sao, khoảng 39 giây):**

```
lặp 2 lần
   con lăn hút vào; đi 36; con lăn đứng yên
   phải 90; đi 46; con lăn đẩy ra; nghỉ 1 giây
   lùi 46; trái 90
```

**Nguyên lí cho giáo viên.** Lò xo ép mỗi con lăn vào khối với lực F. Lực kéo tối đa là 2·μ·F. Khi con lăn đứng yên, ma sát nghỉ giữ khối chừng nào trọng lượng và lực quán tính còn nhỏ hơn mức đó.

> Nói với học sinh: máy in kéo tờ giấy vào cũng nhờ hai trục cao su ép vào nhau.

**Mở rộng.** Hỏi: nếu hai con lăn quay cùng chiều thì khối sẽ thế nào? (Khối chỉ xoay tại chỗ.)

## Bài 22. Thả hộp cứu thương

**Đề.** Thả 1 hộp cho bạn A, 3 hộp cho bạn B, rồi tới lối ra. Máng có đúng 4 hộp.

**Chấm sao.** 1 sao: đủ hộp và tới lối ra. 2 sao: không chạm ai, không chạm tường. 3 sao: dùng vòng lặp, trong 30 giây.

**Code mẫu (3 sao, khoảng 23 giây):**

```
đi 50; thả 1 hộp
đi 52; lặp 3 lần { đi 4; thả 1 hộp }
đi 40
```

**Nguyên lí cho giáo viên.** Lúc rời máng, hộp có vận tốc bằng vận tốc v của xe. Thả khi đang chạy thì hộp trượt thêm s = v² ÷ (2·μ·g) trên sân (chưa kể đoạn đi được lúc rơi). Dừng rồi mới thả thì s = 0.

> Nói với học sinh: hộp rời xe đang chạy giống như bạn bước xuống xe buýt chưa dừng hẳn, người vẫn lao về trước.

**Mở rộng.** Thả một hộp khi xe chạy 20 % rồi 60 %, đo khoảng lệch và so sánh.

## Bài đệm 23–26: làm trước bốn bài khó

Khi cho học sinh ảo làm thử, bốn bài 5, 6, 8, 10 là nơi các em kẹt lâu nhất. Mỗi bài có một bài đệm đặt ngay trước nó trong danh sách, dùng đúng loại xe và cảm biến của bài khó nhưng chỉ giữ lại một kĩ năng.

| Bài đệm | Đặt trước | Kĩ năng tách riêng | Lớp |
|---|---|---|---|
| 23. Bám mép vạch | 5. Đường đua dò line | hỏi mắt dò line lặp lại, nắn hai bánh, nhận vạch đích bằng hai mắt | 7 |
| 24. Vòng quanh một cột | 6. Vòng quanh ba cột | cung tròn bằng hai tốc độ bánh, đo góc bằng con quay | 7 |
| 25. Né một cột màu | 8. Xe tự lái né cột màu | tới đủ gần rồi mới hỏi màu, né và trở lại giữa đường | 7 |
| 26. Đẩy một lon vào gôn | 10. Gom lon vào gôn | tìm vật bằng siêu âm, đi thêm cho trục bánh ngang vật rồi mới quay | 6 |

Sân, đề, gợi ý và code mẫu sinh bằng `python3 scripts/san/tao-bai-dem-san-thi.py`. Tệp này đứng riêng, chạy lại không ghi đè 22 bài kia. Bài 24 chỉ luyện vòng sang trái; cột 2 và cột 3 của bài 6 vòng sang phải, nên nhắc học sinh đổi bánh ngoài và chiều đếm góc.

## Gợi ý xếp buổi học

- Buổi 1 (45 phút): bài 3 (sumo) rồi bài 4 (thảm nhiệm vụ). Hai bài ngắn, nhấn mạnh vật lí: ma sát, trọng tâm, cảm biến màu.
- Buổi 2 (45 phút): bài 1 (dò line cứu hộ). Cho học sinh tự làm dò line 2 mắt trước, sau đó thêm nhánh ngã tư; dùng phiên bản 4 để thảo luận "đọc đúng lúc".
- Buổi 3 (45 phút): bài 5 (đường đua). Cho cả lớp làm bản bật/tắt trước, ghi thời gian lên bảng, rồi đổi sang lái tỉ lệ. Chia nhóm, mỗi nhóm giữ nguyên tốc độ và chỉ thay k, vẽ đồ thị thời gian theo k.
- Buổi 4 (60–90 phút): bài 2 (mê cung cứu hộ). Mỗi lượt chạy mất khoảng 3,5 phút giả lập, nên cho học sinh chạy thử thuật toán bàn tay phải trên giấy kẻ ô trước khi lập trình.
- Buổi 5 (45 phút): bài 9 (mặt bàn) rồi bài 10 (gom lon). Ở bài 9 cho mỗi nhóm thử một tốc độ khác nhau, ghi lại xe dừng cách mép bao xa hoặc có rơi không.
- Buổi 6 (45 phút): bài 6 (ba cột). Tính tỉ số tốc độ trên giấy trước, chạy thử một cung, đo lại rồi mới ghép cả đường.
- Buổi 7 (60 phút): bài 7 (mê cung vạch) rồi so sánh với bài 2: cùng là mê cung, một bài hỏi "có tường không", bài kia hỏi "có đường không".
- Buổi 8 (60 phút): bài 8 (xe tự lái). Làm xong một cạnh đường rồi mới đặt vào vòng lặp.
- Buổi 9 (45 phút): bài 14 (dốc và bập bênh) rồi bài 12 (chữa cháy). Bài 14 chương trình ngắn, dành thời gian cho phân tích lực trên mặt nghiêng.
- Buổi 10 (45 phút): bài 15 (đá bóng). Mỗi nhóm thử một tốc độ sút, đo quãng đường bóng lăn, vẽ đồ thị chung của cả lớp.
- Buổi 11 (45 phút): bài 11 (hai vạch biên), so sánh với bài 5: một bài bám vạch, một bài tránh vạch.
- Buổi 12 (60 phút): bài 13 (cứu nạn nhân). Cho học sinh đóng vai xe, dùng rổ nhựa làm lồng, đi từng bước theo chương trình trước khi lập trình.
- Buổi 13 (45 phút): bài 17 (đẩy bóng). Hỏi trước: đẩy cả bốn quả thì được mấy điểm?
- Buổi 14 (45 phút): bài 18 (rượt đuổi), sau bài 5. Tính thời gian đuổi kịp trên giấy, rồi chạy và so sánh.
- Buổi 15 (60 phút): bài 16 (chuột mê cung). Nửa đầu buổi điền số trên giấy in, nửa sau mới lập trình.
- Buổi 16 (60 phút): bài 19 (bàn gom hàng), sau bài 13. Mỗi nhóm đo thời gian lấy một kiện, góp số liệu thành bảng chung, rồi từng nhóm tự chọn chiến lược và thi.
- Buổi 17 (45 phút): bài 22 (thả hộp) rồi bài 21 (con lăn). Hai bài ngắn, nói về quán tính và ma sát.
- Buổi 18 (45 phút): bài 20 (thổi tắt nến), sau bài 12. Đo độ mạnh ngọn lửa theo khoảng cách trước, rồi mới viết chương trình.
