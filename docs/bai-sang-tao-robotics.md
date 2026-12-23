# Chặng 12 · Luyện thi Sáng tạo Robotics

Cuộc thi **Sáng tạo Robotics toàn quốc 2026**, bảng **R2** (THCS), có hai phần: vòng loại chạy trên phần mềm mô phỏng với chủ đề hậu cần thông minh, và vòng chung kết chạy xe thật trên sa bàn 2,4 m × 1,2 m, trong 150 giây. Chặng này tách đề thành năm bài, mỗi bài luyện một nhiệm vụ. Chỉ lấy **ý tưởng**: đề bài, sân, số đo và luật chấm đều tự viết, không phải đề chính thức.

Nguồn: kế hoạch và thể lệ 2026, tệp `RBT2026_Kehoach_Thele.pdf` trên tainangviet.vn (phụ lục 01 là vòng loại mô phỏng, phụ lục 04 là bảng R2).

Chạy `python3 scripts/san/tao-bai-sang-tao-robotics.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 14-sang-tao-robotics`. Thử lời giải sai: `SIRO_ROBOT='co-ban&xe=mau' node scripts/thu-thach/kiem-tra-bai.js 14-sang-tao-robotics/04-can-hang-bang-don-bay`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `01` Hành khách bí ẩn | đón khách theo khối màu bốc thăm về ga (chung kết) | 6, 7 | lặp cho đến khi, biến nhớ | phản xạ màu, trung bình cộng | 5 |
| `02` Chuyến nào cũng chở khách | đưa khách về địa điểm cùng màu (chung kết) | 8, 9 | hoán vị, tối ưu quãng đường | độ dời và quãng đường | 5 |
| `03` Đẩy hàng cấm vào hộp cách li | xử lí hàng cấm (vòng loại) | 6, 7 | nếu trong vòng lặp | định luật III Newton | 3 |
| `04` Cân hàng bằng đòn bẩy | cân hàng hoá (vòng loại) | 8 | biến trong công thức | mômen lực, đòn bẩy | 1 |
| `05` Kho hàng thông minh | nhận mã người gửi, lấy và trung chuyển bưu kiện (vòng loại) | 8, 9 | khối có tham số, đếm vạch | phản xạ ánh sáng trên vạch đen | 4 |

Chưa thành bài, vì kĩ năng trùng bài đã có: nâng drone lên bãi đáp (*Dựng lại ba tháp cổ*, *Vệ tinh lên quỹ đạo*), quay tay máy đóng gói và máy dỡ hàng (*Xoay giàn pin đón nắng*), nháy đèn báo (*Đèn hiệu Morse*).

**Khác với thi thật.** Thi thật bắt xe luôn nằm trên vạch đen. Trong chặng này chỉ bài 05 chạy theo vạch, các bài khác dùng con quay để học sinh tập trung vào một ý. Muốn luyện dò line thì làm thêm chặng 7.

## 1. Hành khách bí ẩn

**Đáp án.** Đi 21, đổi màu thẻ thành số *cần*, lùi 21; thấy = −1; trạm = 0; lặp cho đến khi thấy = cần { phải 90, đi 36, trái 90, tăng trạm, đi 21, đổi màu thành số *thấy*, lùi 21 }; đi 28, hạ lồng, lùi 28, trái 90, đi 36 × trạm, giơ lồng, lùi 17.

**Nguyên lí.** Tìm kiếm tuần tự: hỏi từng trạm, gặp đúng thì dừng. Với 4 trạm, số lần hỏi trung bình là (1 + 2 + 3 + 4) : 4 = 2,5.

> Nói với học sinh: ra sân bay đón người lạ, tay cầm bảng tên, nhìn từng người tới khi khớp thì thôi.

**Từ nguyên.** *Hành khách* là 行客: 行 (*hành*) là đi, 客 (*khách*) là người từ nơi khác tới. Tiếng Anh *passenger* từ tiếng Pháp cổ *passager* "người đi qua". *Robot* từ tiếng Séc *robota* "việc nặng phải làm", xuất hiện trong vở kịch *R.U.R.* năm 1920 của Karel Čapek.

| Học sinh làm | Kết quả |
|---|---|
| Đón luôn người ở trạm 1 | 0 sao, trừ khi may mắn đúng màu |
| Quên đặt *thấy* = −1 | biến bắt đầu bằng 0, thẻ đỏ thì vòng lặp không chạy |
| Về ga bằng một con số cố định | chỉ đúng với một trạm |

## 2. Chuyến nào cũng chở khách

**Đáp án.** ô = 0; lặp 4 lần { đi 21, đổi màu thành số *đích*, đi 7, hạ lồng, lùi 28, phải 90, đi 40 × (đích − ô), phải 90, đi 28, giơ lồng, lùi 28, phải 180, ô = đích }.

**Nguyên lí.** Bốn khách đứng nhầm chỗ tạo thành một hoán vị. Ở mọi phiên bản sân của bài này, hoán vị là **một** chu trình dài 4, nên đi theo khách là qua đủ bốn cột rồi về chỗ cũ. Nếu có hai cặp đổi chỗ cho nhau (0 ↔ 1, 2 ↔ 3) thì cách này chỉ xong một cặp. Hãy hỏi học sinh giỏi: khi đó chương trình cần thêm gì?

> Nói với học sinh: bốn bạn ngồi nhầm ghế. A về ghế của mình thì B đang ngồi đó phải đứng dậy về ghế của B, cứ thế tới khi ai cũng đúng ghế.

**Từ nguyên.** *Hoán vị* là 換位: 換 (*hoán*) là đổi, 位 (*vị*) là chỗ. Tiếng Anh *permutation* từ tiếng Latin *permutare* "đổi hẳn cho nhau". *Chu trình* là 週程: 週 (*chu*) là một vòng, 程 (*trình*) là quãng đường. Tiếng Anh *cycle* từ tiếng Hi Lạp *kyklos* "vòng tròn, bánh xe".

| Học sinh làm | Kết quả |
|---|---|
| Làm lần lượt cột 0, 1, 2, 3 | 2 sao: đủ 120 điểm nhưng đi quá 790 cm |
| Quên đặt ô = đích | từ chuyến hai, xe tính sai độ dời |
| Chỉ chở một khách | 0 sao |

## 3. Đẩy hàng cấm vào hộp cách li

**Đáp án (8 khối).** Tốc độ 50; lặp 3 lần { nếu thấy đỏ { đi 35, lùi 35 }; phải 90; đi 50; trái 90 }.

**Nguyên lí.** Lực truyền qua gậy cứng. Quãng chạy = 12 cm chưa chạm + 23 cm đẩy = 35 cm. Gậy càng dài thì xe càng đứng xa vật nguy hiểm.

> Nói với học sinh: dép rơi dưới gầm giường thì lấy chổi đẩy ra. Tay không chạm dép mà dép vẫn chạy.

**Từ nguyên.** *Cách li* là 隔離: 隔 (*cách*) là ngăn ra, 離 (*li*) là rời xa. Tiếng Anh *isolate* từ tiếng Latin *insula* "hòn đảo": để một mình như trên đảo. *Quarantine* (cách li kiểm dịch) từ tiếng Venezia *quaranta giorni* "bốn mươi ngày", thời gian tàu phải neo ngoài cảng để phòng dịch hạch.

| Học sinh làm | Kết quả |
|---|---|
| Đẩy cả ba làn | 0 sao: 20 + 20 − 20 = 20 điểm |
| Quên 12 cm chạy không | 0 sao: hàng chưa vào hộp |
| Đẩy 42 cm | 2 sao: mũi xe vượt vạch vàng |

## 4. Cân hàng bằng đòn bẩy

**Đáp án (22 khối).** C tới 850; i = 1; lặp 3 lần { phải 180, đi 30, C tới 360, D 100 %, C tới 850, lùi 30, trái 90, đi 7 × i, trái 90, đi 30, C tới 740, dừng D, nghỉ 0,5, C tới 850, lùi 30, phải 90, đi 60 − 7 × i, trái 90, tăng i }.

**Nguyên lí.** Quy tắc mômen: F₁ × d₁ = F₂ × d₂. Kiện nặng gấp i lần, cách trục 7 cm, nên quả cân cách trục 7 × i. Cân trong mô phỏng là **vật lí thật**: đòn quay quanh bản lề, kiện hàng và quả cân nằm trên đòn nhờ ma sát. Đòn chỉ nghiêng tối đa khoảng 2,3° rồi chạm sàn. Bài chấm đạt khi đòn nghiêng không quá 1,2°.

Bài này dùng tốt khi dạy mômen lực và đòn bẩy ở KHTN 8. Có thể cho học sinh làm trước bằng thước kẻ, bút chì và đồng xu, rồi mới lập trình.

> Nói với học sinh: chơi bập bênh với em nhỏ, bạn nặng hơn nên ngồi gần trục, em ngồi tận đầu ván.

**Từ nguyên.** *Đòn bẩy* là từ thuần Việt: cái đòn dùng để bẩy. Tiếng Hán gọi là 槓桿 (*cống can*), đều là tên các loại gậy. Tiếng Anh *lever* từ tiếng Pháp *lever* "nâng lên", gốc Latin *levis* "nhẹ". *Mômen* từ tiếng Latin *momentum* "sự chuyển động, sức làm nghiêng cán cân".

| Học sinh làm | Kết quả |
|---|---|
| Cân nào cũng đặt cách trục 7 cm | 1 sao: chỉ cân 1 thăng bằng |
| Sang cân kế đi 60 thay vì 60 − 7 × i | xe lệch khỏi trục cân 2 |
| Quên nâng C trước khi tới cân | nam châm húc vào đòn |

## 5. Kho hàng thông minh

**Đáp án.** Giơ lồng, đi 14, đổi màu thẻ thành *mã*, đi 14, qua vạch (mã), trái 90, đi 28, hạ lồng, lùi 28, phải 90, qua vạch (5 − mã), giơ lồng, lùi 25.
*Qua vạch (n)*: lặp n lần { lặp cho đến khi cả hai mắt < 50 { trái tối: bánh −10, 40; phải tối: 40, −10; không thì 35, 35 }; dừng; đi 7 }.

**Nguyên lí.** Vạch đen hấp thụ phần lớn ánh sáng, nền trắng phản xạ. Hai mắt nằm hai bên vạch, nên cả hai cùng tối chỉ xảy ra ở vạch ngang.

> Nói với học sinh: tìm lớp ở tầng 3 thì chỉ cần đếm đủ số tầng, không cần đo mỗi tầng cao bao nhiêu.

**Từ nguyên.** *Hậu cần* là 後勤: 後 (*hậu*) là phía sau, 勤 (*cần*) là việc phục vụ, tức việc phục vụ ở phía sau mặt trận. Tiếng Anh *logistics* từ tiếng Pháp *logistique*, vốn cũng là từ dùng trong quân đội. *Mã* là 碼: nghĩa gốc là thẻ đánh dấu số. Tiếng Anh *code* từ tiếng Latin *codex* "tập bảng viết, bộ luật".

| Học sinh làm | Kết quả |
|---|---|
| Không đọc thẻ, luôn lấy kiện 1 | 0 sao, trừ khi mã là 1 |
| Quên đi thêm 7 cm sau mỗi vạch | một vạch bị đếm nhiều lần |
| Bắt đầu dò line khi mắt còn trên thẻ | thẻ màu tối bị coi là vạch ngang |
