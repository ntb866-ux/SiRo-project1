# Chặng 11 · Luyện đề WRO: quy ước chung và mùa 2026

WRO (World Robot Olympiad) có hạng RoboMission: xe tự chạy trên một tấm thảm, làm nhiều nhiệm vụ để lấy điểm trong 2 phút. Chặng này tách mỗi đề thành vài bài nhỏ, mỗi bài luyện **một** nhiệm vụ. Chỉ lấy **ý tưởng**: đề bài, sân, số đo và luật chấm đều tự viết. Repo công khai nên **không chép câu chữ, ảnh thảm, logo** của WRO.

## Quy ước để nhiều luồng làm song song

| Việc | Quy ước |
|---|---|
| Thư mục | `public/san-robot-ao/thu-thach/13-luyen-de-wro/` (`chang.json` đã có, đừng sửa) |
| Tên bài | `<năm>-<e hoặc j><số>-<tên>`, ví dụ `2026-e1-noi-day-loa`. `e` là Elementary, `j` là Junior |
| `thuTu` | (năm − 2018) × 100 + số trong mùa. Elementary dùng 10–40, Junior dùng 60–90. Hàm `thu_tu` tự tính |
| Mùa có hai sân cùng nhóm (2022 Elementary) | sân 1 là `e1`, `e2`; sân 2 là `e3`, `e4` |
| Tên sân | `wro-<năm>-<tên>` |
| Script sinh bài | mỗi mùa một tệp `scripts/san/tao-bai-wro-<năm>.py`, nạp `scripts/san/wro_chung.py` và ghi bài bằng `luu_wro(năm, nhóm, số, tên, sân, bài, mẫu)` |
| Góc chụp thumbnail | `scripts/san/goc-chup/wro-<năm>.json`. Ảnh phải là xe mBot trên sân của bài |
| Lời giải kiểm tra | `scripts/thu-thach/loi-giai/13-luyen-de-wro/<tên bài>.js` |
| Tài liệu giáo viên | mùa khác viết tệp riêng `docs/bai-wro-<năm>.md`, đừng sửa tệp này |

Bốn mẫu xe hay dùng:

| Hàm trong `wro_chung.py` | Dùng khi | Số đo |
|---|---|---|
| `xe_long(màu)` | kéo vật nhỏ trên sàn | cổng C: 80 giơ, 0 hạ. Tâm lồng trước trục bánh 17 cm. Vật rộng tối đa 5 cm, **cao tối đa 4 cm** |
| `xe_long(màu, True)` | kéo và phân loại theo màu | dừng khi vật cách trục bánh **26 cm** thì đọc màu, đi thêm 9 cm rồi hạ lồng |
| `xe_nang(màu)` | nhấc, đặt lên cao | cổng C: 360° = 2,51 cm, cao nhất 850; cổng D bật nam châm. Nam châm trước trục 15 cm |
| `xe_mui_phang(màu)` | đẩy, quét | mũi xe trước trục 13 cm, vệt quét khoảng 10 cm |

Phần chấm mới: `vatTheConNguyen` (vật không được đụng), `thapDung` (xếp chồng), `"ngoai": true` trong `diemSo` (điểm khi vật ra khỏi vùng). Cách ghi: [huong-dan-them-bai.md](huong-dan-them-bai.md).

Các bẫy đã gặp:

- Cảm biến màu nhìn xa lấy **trung bình cả nền** trong chùm tia. Nền sáng làm màu nhạt đi và đọc nhầm. Nền dưới vật phải **tối** (`#2C2C32`), và số đo độ sáng phải trên 30 nên phải tới đủ gần.
- Nam châm điện: vật thép nhẹ hơn khoảng 1/10 lực hút, khi áp phẳng vào mặt hút thì dính chặt và không rung (sửa trong `xe/vat-li.js`). Khối gần vuông `3.4 × 3.4 × 3.5` đã chạy chắc. Khối **dẹt** cao 1,5–2 cm từng bị lật lúc hút, và chưa thử lại từ khi sửa nam châm, nên hãy thử kĩ trước khi dùng.
- Khối 3,5 cm chỉ xếp được lên đế thấp dưới khoảng 1,6 cm, vì mũi xe chỉ cao hơn sàn 1,7 cm.
- Sau khi dừng cổng D, chờ 0,5 giây rồi mới nâng.
- Kéo lồng qua lại nhiều lần thì xe trôi khoảng 1 cm mỗi vòng. Ô đích rộng 18 cm mới chắc đạt 3 sao.

## Mùa 2026

Chạy `python3 scripts/san/tao-bai-wro-2026.py`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/2026`.

| Bài | Nhiệm vụ gốc | Lớp gợi ý | Ý lập trình | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|---|
| `2026-e1` Nối dây loa cho sân khấu | nối ampli với loa | 6, 7 | vòng lặp, biến đổi dấu | đối xứng trục | 1 |
| `2026-e2` Xếp nốt nhạc lên khuông | đặt nốt nhạc đúng ô màu | 6, 7 | khối có tham số, biến nhớ vị trí | số nguyên âm, phản xạ màu | 4 |
| `2026-j1` Dựng lại ba tháp cổ | đặt đỉnh tháp lên đế | 8, 9 | biến đếm trong công thức | hàm bậc nhất, trọng tâm | 1 |
| `2026-j2` Quét đường lát gạch cổ | dọn đất khỏi đường gạch | 8, 9 | vòng lặp phủ kín | ma sát, làm tròn lên | 4 |

### Nối dây loa cho sân khấu

**Đáp án.** Bên = 1; lặp 2 lần { phải 90 × bên, đi 53, hạ lồng, lùi 18, trái 90 × bên, đi 68, giơ lồng, lùi 68, trái 90 × bên, đi 35, phải 90 × bên, bên = −1 × bên }.

**Từ nguyên.** *Đối xứng* là từ Hán Việt 對稱: 對 (*đối*) là hướng vào nhau, 稱 (*xứng*) là cân bằng, vừa khớp. Tiếng Anh *symmetry* từ tiếng Hi Lạp *syn-* "cùng" + *metron* "số đo": hai bên có cùng số đo. *Amplifier* từ tiếng Latin *amplus* "rộng, lớn": máy làm lớn tín hiệu.

> Nói với học sinh: soi gương thì tay giơ cao bằng nhau, chỉ khác bên.

| Học sinh làm | Kết quả |
|---|---|
| Viết riêng từng bên, không vòng lặp | 2 sao |
| Chỉ làm một bên | 1 sao |
| Quên hạ lồng | 0 sao: cuộn dây vẫn ở chỗ cũ |

### Xếp nốt nhạc lên khuông

**Đáp án.** Khối *tới cột (n)* { phải 90, đi 40 × (n − ô), trái 90, ô = n }. Chương trình chính lặp 4 lần: tới cột (cột), đi 24, đổi màu thành số *đích*, đi 9, hạ lồng, lùi 33, tới cột (đích), phải 180, đi 36, giơ lồng, lùi 36, phải 180, cột tăng 1.

**Từ nguyên.** *Nốt* mượn từ tiếng Pháp *note*, gốc Latin *nota* "dấu ghi". *Khuông nhạc* tiếng Anh là *staff*, nghĩa gốc là "cây gậy", vì năm dòng kẻ trông như năm cây gậy đặt ngang.

> Nói với học sinh: đang ở tầng 3 muốn xuống tầng 1 thì 1 − 3 = −2, dấu trừ là đi xuống.

| Học sinh làm | Kết quả |
|---|---|
| Lấy *ô − n* thay cho *n − ô* | xe đi ngược hướng, đụng tường |
| Đọc màu khi còn xa | màu nào cũng thành "không nhận ra" |
| Kéo thẳng một nốt về, không đọc màu | 0 sao |

### Dựng lại ba tháp cổ

**Đáp án.** C tới 850; i = 1; lặp 3 lần { phải 60, đi 30, C tới 360, D 100 %, C tới 850, lùi 30, phải 180, đi 30, C tới 360 + 60 × i, dừng D, chờ 0,5, C tới 850, lùi 30, i tăng 1 }.

**Từ nguyên.** *Trọng tâm* là 重心: 重 (*trọng*) là nặng, 心 (*tâm*) là chỗ giữa. Tiếng Anh *center of gravity*: *gravity* từ tiếng Latin *gravis* "nặng". *Tower* từ tiếng Latin *turris*.

> Nói với học sinh: đặt cốc lên bậc thang, bậc cao hơn thì tay giơ cao hơn đúng một bậc.

| Học sinh làm | Kết quả |
|---|---|
| Viết ba lần, không vòng lặp | 2 sao |
| Chỉ dựng tháp 1 | 1 sao |
| Quên bật nam châm | 0 sao |

### Quét đường lát gạch cổ

**Đáp án (6 khối).** Lặp 5 lần { đi 72, lùi 72, phải 90, đi 9,5, trái 90 }.

**Từ nguyên.** *Ma sát* là 摩擦: 摩 (*ma*) là xoa, 擦 (*sát*) là chà. Tiếng Anh *friction* từ tiếng Latin *fricare* "chà xát". Ba thứ tiếng đều tả cùng một động tác tay.

> Nói với học sinh: lau bảng thì kéo khăn từng vệt sát nhau, đừng quẹt lung tung.

| Học sinh làm | Kết quả |
|---|---|
| Quét một làn | 0 sao: mới được vài cục |
| Đi 45 cm rồi lùi | 0 sao: đất còn nằm trên gạch |
| Làn cách nhau quá 11 cm | có lượt còn sót đất giữa hai làn |
