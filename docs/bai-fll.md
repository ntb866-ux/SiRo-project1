# Chặng 15 · Luyện đề FIRST LEGO League

Sáu bài lấy ý từ phần robot game của FIRST LEGO League Challenge (9–16 tuổi). Năm bài theo mùa BIOGLOW 2026–2027, một bài theo mùa MASTERPIECE 2023–2024. Chỉ lấy ý tưởng nhiệm vụ. Đề bài, sân, số đo và luật chấm đều tự viết, tổng điểm của bài trận đấu cũng không phải điểm của luật thật.

Sinh bài: `python3 scripts/san/tao-bai-fll.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 17-luyen-de-fll`.

| Bài | Ý nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2026-m03` Lật đá xem sinh vật | lật đá, soi sinh vật bên dưới | 6, 7 | vòng lặp, điều kiện, biến đếm | điều tra sinh vật | 5 |
| `2026-m04` Bọ muỗm ngụy trang | dọn lá, để yên con bọ | 6, 7 | so sánh với ngưỡng | phản xạ, hấp thụ ánh sáng | 4 |
| `2023-m08` Thả máy quay trượt theo đà | đưa máy quay vào vùng đích | 8, 9 | danh sách, chờ đến khi | quán tính, ma sát, động năng | 1 |
| `2026-m12` Đòn bẩy nâng cành cây | nâng cành cây nặng | 8 | biến trong phép tính | đòn bẩy | 1 |
| `2026-m08` Gỡ dây leo quấn cây | gỡ dây quấn quanh cây | 8, 9 | biến tăng dần, khối quay hai bánh | chu vi đường tròn, vi sai bánh xe | 1 |
| `2026-tran-dau` Trận đấu 2 phút 30 giây | cả trận đấu | 7, 8, 9 | chia nhỏ bài toán, chọn thứ tự | tốc độ, quản lí thời gian | 1 |

## Lật đá xem sinh vật

**Đáp án (24 khối).** Đặt n = 0; lặp 3 lần { nhấc đá; đi 11; nếu thấy đỏ thì tăng n thêm 1; lùi 11; đặt đá; lùi về lối đi; sang tảng kế 45 cm }; trái 90; đi 45 × n; trái 90; đi 45.

**Nguyên lí.** Nhà sinh vật học đếm mẫu ở vài ô nhỏ rồi suy ra cả khu. Đặt đá về chỗ cũ để giữ độ ẩm và bóng tối mà sinh vật cần.

**Từ nguyên.** *Sinh vật* là 生物: 生 (*sinh*) là sống, 物 (*vật*) là vật thể. Tiếng Anh *organism* từ tiếng Hi Lạp *organon* "công cụ": một cơ thể gồm nhiều bộ phận cùng làm việc.

> Nói với học sinh: giở chăn xem em bé ngủ rồi thì đắp lại như cũ.

| Học sinh làm | Kết quả |
|---|---|
| Không xem đá, đứng ở lối đi | 0 sao |
| Dùng số ô cố định | chỉ đúng ở một vài phiên bản sân |
| Quên đặt n = 0 hoặc đặt trong vòng lặp | đếm sai |

## Bọ muỗm ngụy trang

**Đáp án (7 khối).** Giơ lồng; lặp 6 lần { nếu độ sáng > 20 thì đi 30, lùi 30; quay phải 60 }.

**Nguyên lí.** Vật nhạt màu phản xạ nhiều ánh sáng, vật đậm màu hấp thụ nhiều hơn. Trên sân, lá đọc được khoảng 27, bọ khoảng 12. Tên màu của cả hai đều là xanh lá, vì tên màu chỉ là một nhãn gộp nhiều sắc độ.

**Từ nguyên.** *Ngụy trang* là 偽裝: 偽 (*ngụy*) là giả, 裝 (*trang*) là ăn mặc, bày biện. Tiếng Anh *camouflage* mượn từ tiếng Pháp *camoufler* "cải trang". *Phản xạ* là 反射: bắn ngược lại; *reflect* từ tiếng Latin *re-* "ngược lại" + *flectere* "bẻ cong".

> Nói với học sinh: hai chiếc áo cùng gọi là xanh, nhưng ra nắng thì chiếc nhạt trông chói hơn.

| Học sinh làm | Kết quả |
|---|---|
| Đẩy cả sáu vật | 0 sao, đụng vào bọ |
| Hỏi "thấy màu xanh lá không?" | 0 sao, vì bọ cũng là xanh lá |
| Đặt ngưỡng 50 | không vật nào được đẩy, 0 sao |

## Thả máy quay trượt theo đà

**Đáp án (14 khối).** Với mỗi v trong danh sách 44, 62, 76 { đặt tốc độ v; chạy tới; chờ thấy đỏ; dừng; lùi 40; tốc độ 50; sang đường kế 50 cm }.

**Nguyên lí.** Khi xe phanh, máy quay tiếp tục đi vì quán tính. Lực ma sát sinh công làm hết động năng: ½mv² = μmgs, suy ra s = v² : (2μg). Quãng trượt tỉ lệ với **bình phương** tốc độ, và khối lượng bị giản ước. Muốn trượt xa gấp đôi thì tốc độ nhân với √2 ≈ 1,41 (44 → 62); xa gấp ba thì nhân với √3 ≈ 1,73 (44 → 76).

**Từ nguyên.** *Quán tính* là 慣性: 慣 (*quán*) là quen, 性 (*tính*) là tính chất, tức là tính giữ thói quen chuyển động. Tiếng Anh *inertia* từ tiếng Latin *iners* "ì, không hoạt động". Hai cách gọi nhìn cùng một tính chất từ hai phía: giữ nguyên và không tự thay đổi.

> Nói với học sinh: xe buýt phanh gấp thì người chúi về phía trước. Xe càng nhanh thì chúi càng mạnh.

| Học sinh làm | Kết quả |
|---|---|
| Đẩy máy thẳng vào ô | 0 sao, xe qua vạch đỏ |
| Dùng "đi tới 42 cm" | 0 sao, khối này giảm tốc từ từ nên máy không trượt |
| Cả ba đường cùng tốc độ 44 | 1 sao |

## Đòn bẩy nâng cành cây

**Đáp án (12 khối).** C tới 850; k = 2; lặp 3 lần { đi 15; C tới 618 − 860 : k; C tới 850; lùi 15; phải 90; đi 55; trái 90; tăng k thêm 1 }.

**Nguyên lí.** Hai đầu đòn quay cùng một góc, nên quãng đi tỉ lệ với khoảng cách tới trục. Đầu nâu cách trục gấp k lần thì lên cao gấp k lần chỗ ấn. Đổi lại, lực ấn phải lớn gấp k lần: F₁d₁ = F₂d₂. Lợi bao nhiêu lần về đường đi thì thiệt bấy nhiêu lần về lực.

**Từ nguyên.** *Đòn bẩy* là từ thuần Việt: *đòn* là thanh dài, *bẩy* là nâng vật nặng lên. Tiếng Hán gọi là 槓桿. Tiếng Anh *lever* qua tiếng Pháp *levier*, gốc Latin *levare* "nâng lên", cùng họ với *elevator* (thang máy).

> Nói với học sinh: chơi bập bênh, bạn ngồi xa trục được nhấc lên cao hơn bạn ngồi gần.

| Học sinh làm | Kết quả |
|---|---|
| Ấn cả ba đòn 3 cm | 1 sao: đòn 2 và 3 lên quá cao |
| Ấn đòn 1 chỉ 1,5 cm | 0 sao, cành lên khoảng 3 cm |
| Lùi xe khi chưa đưa C về 850 | thanh trượt kéo lê trên đòn bẩy |

## Gỡ dây leo quấn cây

**Đáp án (5 khối).** r = 25; lặp 4 lần { quay bánh trái (r − 5,7) : 6,37 vòng, bánh phải (r + 5,7) : 6,37 vòng; tăng r thêm 10 }.

**Nguyên lí.** Nửa đường tròn bán kính R dài πR. Mỗi vòng bánh xe lăn được πd. Số vòng bằng πR : πd = R : d, nên số π tự triệt tiêu. Bánh ngoài đi đường dài hơn nên phải quay nhiều vòng hơn.

**Từ nguyên.** *Xoắn ốc* gợi hình vỏ con ốc. Tiếng Hán là 螺旋: 螺 (*loa*) là con ốc, 旋 (*toàn*) là xoay. Tiếng Anh *spiral* từ tiếng Latin *spira*, gốc Hi Lạp *speira* "vòng cuộn".

> Nói với học sinh: hai bạn nắm tay nhau đi vòng quanh gốc cây, bạn ở phía ngoài phải bước nhiều hơn.

| Học sinh làm | Kết quả |
|---|---|
| Làm hai nửa vòng đầu | 1 sao |
| Đổi nhầm hai bánh | 0 sao, xe rẽ phải và chạm vật cản |
| Quên tăng r | 0 sao, xe chạy mãi một vòng tròn |

## Trận đấu 2 phút 30 giây

**Đáp án (31 khối, 100 điểm).** Nắp hầm ủ; ba hạt giống bằng vòng lặp; loài chủ chốt; cửa sổ trời. Xong ở khoảng giây 123, bỏ hạt giống thứ tư. Đã thử lấy hạt này sau cùng: xe húc loài chủ chốt ra khỏi bệ, còn 70 điểm, và cũng hết giờ trước khi về tới trạm. Chưa có chương trình mẫu nào đạt đủ 110 điểm, bạn có thể dùng làm thử thách thêm.

**Nguyên lí.** Mỗi nhiệm vụ có số điểm trên giây khác nhau. Nắp hầm ủ mất chừng 10 giây cho 20 điểm. Ba hạt giống mất chừng 80 giây cho 30 điểm. Chọn việc theo tỉ số này trước, rồi mới xét đường đi.

**Từ nguyên.** *Chiến lược* là 戰略: 戰 (*chiến*) là đánh trận, 略 (*lược*) là mưu tính. Tiếng Anh *strategy* từ tiếng Hi Lạp *strategos* "tướng chỉ huy", gồm *stratos* "đội quân" + *agein* "dẫn dắt".

> Nói với học sinh: vào phòng thi thì làm câu dễ, nhiều điểm trước.

| Học sinh làm | Kết quả |
|---|---|
| Chỉ đẩy nắp hầm | 20 điểm, 0 sao |
| Nắp hầm và ba hạt giống | 50 điểm, 1 sao |
| Làm đủ việc nhưng đặt tốc độ 15 | hết giờ ở 80 điểm, 2 sao |

## Ghi chú cho người viết bài

- Đòn bẩy là vật `compound` có bản lề. GEARS lấy phần con thứ nhất làm vật cha, nên vị trí và góc xoay phải đặt ở phần đó, phần thứ hai tính tương đối.
- `vatTheNhacCao` nhận thêm `toiDa` (nâng quá cao thì không đạt) và `moTa`. Độ cao gốc là độ cao thấp nhất trong 0,8 giây đầu, vì vật có bản lề cần chút thời gian nằm yên.
- Độ sáng của cảm biến màu lấy từ kênh đỏ, nên vật xanh lá cho số khá thấp.
- Khối "đi tới" giảm tốc từ từ. Bài cần quán tính thì dùng chạy tới, chờ đến khi, dừng.

## Nguồn

- [Luật BIOGLOW 2026–2027](https://firstinspires.blob.core.windows.net/fll/challenge/2026-27/fll-challenge-bioglow-rgr.pdf)
- [Luật MASTERPIECE 2023–2024](https://education.theiet.org/media/9400/fll_challenge-rgr_masterpiece.pdf)
