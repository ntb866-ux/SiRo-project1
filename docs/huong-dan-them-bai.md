# Cách thêm một bài thử thách mới

Tài liệu cho người viết bài (giáo viên và các gói G4–G9). Cách chọn tiêu chí, đặt ngưỡng và thiết kế ba sao: xem [huong-dan-dat-tieu-chi.md](huong-dan-dat-tieu-chi.md). Thêm bài **không cần sửa mã JS** và **không sửa tệp dùng chung nào**: chỉ thêm tệp mới, nên nhiều PR thêm bài chạy song song không xung đột với nhau.

## 1. Bốn bước

1. **Chọn sân** trong `public/san-robot-ao/san/`. Hiện có `luoi-toa-do` (200 × 200 cm, lưới 8 × 8 ô, mỗi ô 25 cm). Cần sân mới thì xem mục 5.
2. **Viết tệp bài** `public/san-robot-ao/thu-thach/<chặng>/<số>-<tên-bài>.json`, ví dụ `01-di-chuyen/02-lui-ve-cho-cu.json`. Tên viết thường, không dấu, nối bằng gạch ngang.
3. **Ghi thứ tự bài** bằng trường `"thuTu"` ngay trong tệp bài (số nguyên, bài nhỏ hơn đứng trước). Các bài cũ đánh 10, 20, 30…, nên chen giữa thì chọn số ở giữa (ví dụ 25), thêm cuối thì lấy số lớn nhất + 10. Không có tệp mục lục chung để sửa: trang chọn bài tự dựng mục lục từ các thư mục (mục 6). Mã bài là đường dẫn bỏ `.json`: `01-di-chuyen/02-lui-ve-cho-cu`.
4. **Gắn nhãn** để trang chọn bài lọc được (sau khi đã có code mẫu): `node scripts/thu-thach/gan-nhan.js <chặng>/<bài> <lớp>`. Xem [nhan-bai.md](nhan-bai.md).

Mở thử: `http://localhost:1337/san-robot-ao/` (chạy `python -m http.server 1337` trong `public/`), hoặc mở thẳng bài: `http://localhost:1337/index.html?baiTap=01-di-chuyen/02-lui-ve-cho-cu`.

Bài mẫu đầy đủ: [`thu-thach/01-di-chuyen/01-tien-toi-o-dich.json`](../public/san-robot-ao/thu-thach/01-di-chuyen/01-tien-toi-o-dich.json).

## 2. Hệ tọa độ

- Đơn vị **cm**. Gốc (0, 0) ở **tâm sân**.
- **x** tăng sang phải, **y** tăng lên trên (nhìn từ trên xuống, đúng chiều ảnh nền).
- **Vị trí robot** là **điểm giữa hai bánh** (tâm quay, cũng là chỗ đặt bút vẽ), không phải tâm thân robot. `viTriBatDau` đặt điểm này, và mọi điều kiện vùng đều xét điểm này. Robot quay tại chỗ thì điểm này đứng yên.
- **Góc** tính bằng độ: `0` = robot quay mặt lên trên (+y), `90` = quay sang phải (+x), `180` = quay xuống, `270` = quay sang trái. Robot quay phải thì góc tăng.
- Trên sân `luoi-toa-do`, tâm ô cột A…H có x = −87,5; −62,5; −37,5; −12,5; 12,5; 37,5; 62,5; 87,5. Hàng 1…8 có y cùng dãy số đó (hàng 1 ở dưới).

## 3. Các trường của tệp bài

| Trường | Bắt buộc | Ý nghĩa |
|---|---|---|
| `tieuDe` | có | Tên bài hiện trên trang chọn bài và khung đề. |
| `thuTu` | có | Vị trí của bài trong chặng (số, nhỏ đứng trước). Xem mục 6. |
| `tieuDeEn` | không | Tên bài tiếng Anh, hiện khi giao diện không phải tiếng Việt. Vùng (`vung`) có thể thêm `tenEn`, điều kiện có `tenKhoi` có thể thêm `tenKhoiEn`. |
| `san` | có | Tên thư mục sân trong `san/`. |
| `robot` | nên có | Tên tệp robot trong `robots/` (không có `.json`), ví dụ `co-ban`. Chưa có tệp đó thì dùng robot mặc định của GEARS. |
| `viTriBatDau` | có | `{ "x": …, "y": …, "goc": … }` vị trí và hướng xuất phát. |
| `vung` | thường có | Các vùng trên sân, đặt tên tùy ý. Mỗi vùng: `x`, `y` (tâm), `rong` (theo x), `dai` (theo y), `ten` (tên đọc cho học sinh, ví dụ "ô đích D6"), `mau` (`xanh`, `vang`, `do`, `lam`, `tim` hoặc mã `#rrggbb`), `an: true` nếu không muốn vẽ. |
| `deBai` | có | Đề bài. Chữ thường; `**chữ đậm**`; dòng trống để tách đoạn. |
| `mucTieu` | có | Danh sách điều kiện **phải đạt hết** mới tính là hoàn thành (sao 1). |
| `sao` | có | Đúng 3 mục, xem mục 4. |
| `nguyenLi` | nên có | Nguyên lí khoa học, hiện trong ô "Vì sao robot làm được vậy?". Nên có một câu nói đơn giản cho học sinh. |
| `goiY` | nên có | Ba mức gợi ý, không mức nào chứa lời giải. Cách viết: mục 3b. Mỗi gợi ý là một chuỗi, hoặc `{ "noiDung": "…", "moSauLanThu": 2 }` để chỉ mở sau khi học sinh đã chạy ít nhất 2 lần (bấm Chạy khi chưa xếp khối nào thì không tính). |
| `thoiGianToiDa` | không | Giây tối đa cho một lượt chạy, hết giờ thì dừng và tính chưa đạt. Mặc định 90. |
| `vatThe` | không | Vật thể thêm vào sân riêng cho bài này (tường ngăn, khối hộp…), theo định dạng `objects` của GEARS (xem tệp sân). Vật thể có `"physicsOptions": "fixed"` được tính là tường. |
| `maBatDau` | không | Chương trình khối mở sẵn (XML của Blockly), dùng cho bài "sửa lỗi chương trình". |
| `cheDo` | không | `co-ban` hoặc `nang-cao`: ép chế độ khối của gói G1 (khối "đi tới … cm", "quay phải … độ" ở Cơ bản). Bỏ trống thì giữ chế độ học sinh đang dùng. |
| `locKhoi` | không | Ẩn bớt khối trong hộp công cụ, theo định dạng lọc của GEARS: `{ "deny": { "categories": [...], "blocks": [...] } }`. Bộ lọc chỉ có `deny` dùng được cả ở chế độ Cơ bản (ví dụ `{ "deny": { "blocks": ["sra_quay"] } }` khóa khối "quay … độ"); bộ lọc có `allow` sẽ chuyển sang Nâng cao. Khi đã lọc ở Cơ bản, bảng Nâng cao không bị lọc. |
| `camera` | không | `toanSan` (mặc định: nhìn từ trên xuống thấy cả sân), `follow` (bám robot) hoặc `arc`. |
| `phieu` | không | Đường dẫn phiếu học tập, tính từ `san-robot-ao/`. |
| `soDo` | không | Bật bảng số đo nổi trên sân: `true` (mọi dòng) hoặc mảng tên dòng, ví dụ `["vongTrai", "vongPhai", "tien", "thoiGian"]`. Dòng có sẵn (G5): `thoiGian`, `vongTrai`, `vongPhai`, `vongGiay`, `quangDuong`, `tien`, `tocDo`, `quayThan`, `lechNgang`. Gói khác thêm dòng bằng `SRA.soDo.them(...)` (xem `core/so-do.js`). Cảm biến màu (G7): `doSangGiua`, `doSangTrai`, `doSangPhai`, `mauGiua`, `mauTrai`, `mauPhai`; có dòng `doSang…` thì hiện thêm biểu đồ độ sáng theo thời gian. |
| `robotChon` | không | Cho học sinh đổi robot ngay trong bài: `[{ "tep": "banh-to", "ten": "Robot bánh to" }, …]`. Robot lúc mở bài là trường `robot`. Thêm `"banh": "to"` hoặc `"nho"` thì nút này đổi bánh của xe lắp mô-đun. |
| `motorYeu` | không | Làm một motor yếu đi: `{ "banh": "phai", "phanTram": 8 }` (bánh phải chỉ đạt 92 % tốc độ được lệnh). Ghi đè trường `sraMotorYeu` của tệp robot; `null` thì tắt. |
| `giaTocBanh` | không | Gia tốc tối đa của bánh (độ/giây sau mỗi mili giây). GEARS mặc định 20 (gần như tức thì, bánh trượt và xe lệch hướng lúc khởi động); `2.5` cho khởi động êm trong 0,2 giây. |
| `tuGiuThang` | không | Mặc định mọi bài (trừ chặng `03-hieu-chinh`) tự giữ xe đi thẳng khi hai bánh nhận cùng tốc độ, kể cả xe không có con quay. `false` thì để xe lệch tự nhiên, `true` thì bật cả trong chặng hiệu chỉnh. Xe bị đẩy lệch thì không tự quay về hướng cũ. |
| `hienTiaDo` | không | `true`/`false`: hiện ô "Hiện tia đo của cảm biến" dưới khung đề, giá trị là trạng thái mặc định. Bật thì sân vẽ 21 tia của cảm biến khoảng cách, tia ngắn nhất màu đỏ kèm số cm, thanh cản sáng vàng khi cảm biến chạm bị nhấn (gói G6, `core/cam-bien.js`). |
| `ketThucKhiVao` | không | Tên một vùng: robot vào vùng này thì lượt chạy kết thúc ngay và được chấm, dù chương trình còn chạy. Dùng cho bài có khối "lặp mãi" (mê cung, đi tìm đích). |
| `bienThe` | không | Các phiên bản sân; mỗi lần bấm Chạy chọn ngẫu nhiên một bản. Mỗi bản có thể ghi đè `viTriBatDau`, nối thêm `vatThe` và ghi đè vị trí (`x`, `y`, `rong`, `dai`) của vùng cùng tên. Dùng để học sinh không đo sẵn quãng đường mà phải dùng cảm biến. Xem `03-cam-bien-mau/03-phan-loai-mau.json`. |
| `nguong` | không | Ngưỡng vẽ trên biểu đồ độ sáng (mặc định 50). |
| `hinhMau` | không | Hình mẫu vẽ sẵn trên sân cho bài bút vẽ (G8). Mỗi hình đặt một tên: `{ "tamGiac": { "buoc": [["lap", 3, [["di", 100], ["phai", 120]]]] } }`. `buoc` là đường đi của "robot mẫu" từ `batDau` (mặc định `viTriBatDau`): `["di", cm]`, `["lui", cm]`, `["phai", độ]`, `["trai", độ]`, `["nhac"]`, `["ha"]`, `["lap", n, [...]]`. Hoặc cho thẳng tọa độ: `"net": [[[x, y], [x, y], …]]`. Tùy chọn: `mau` (`#rrggbb`), `day` (bề rộng nét, cm), `an: true`. Mỗi `bienThe` có `hinhMau` riêng thì chấm theo hình của phiên bản đó. Xem [`core/net-ve.js`](../public/san-robot-ao/core/net-ve.js). |
| `matSan` | không | `{ "maSat": 0.08 }`: hệ số ma sát mặt sân (sân thường 1). Số nhỏ thì sân trơn, bánh trượt. |
| `cuDay` | không | `[{ "vung": "gio", "phia": "phai", "manh": 1, "thongBao": "…" }]`: lần đầu robot đi vào vùng thì bị đẩy ngang vào mũi, lệch sang `phia`. `manh: 1` làm robot chuẩn đang chạy 40–50 % lệch khoảng 30°. Xem [`core/vat-li-san.js`](../public/san-robot-ao/core/vat-li-san.js). |
| `bayRoi`, `dayVuc`, `khungNhin` | không | Sân treo kiểu hầm ngục GEARS (mặt sân chỉ là ô xuất phát, các ô khác là vật thể hộp, ra khỏi ô là rơi). `bayRoi: [{ "vung": "oNut", "vatThe": 0 }]`: tâm robot vào vùng thì vật thể thứ 0 trong `vatThe` của bài sập xuống. `dayVuc` (mặc định −15 cm): thân robot thấp hơn mức này thì dừng và chấm (chưa đạt), bảng chấm báo robot đã rơi hoặc mắc ở mép đường. `khungNhin: { "x", "y", "rong", "dai" }`: hình chữ nhật mà góc nhìn toàn sân nhìn vào. Xem [`core/bay-roi.js`](../public/san-robot-ao/core/bay-roi.js) và bài `08-thu-thach-co-ban/abstraction-1-…`. |
| `cong` | không | Ô nút mở cổng: `[{ "vung": "nut", "vatThe": 0 }]`. Lần đầu robot vào vùng thì vật thể thứ 0 trong `vatThe` của bài (cánh cổng) thôi chặn đường và chìm xuống. Xem [`core/cong-va-vat-pham.js`](../public/san-robot-ao/core/cong-va-vat-pham.js) và bài `08-thu-thach-co-ban/dungeon-4-…`. |
| `vatPham` | không | Vật phẩm nhặt được: `[{ "vung": "xu1", "vatThe": 0 }]`. Vật thể xoay tại chỗ, robot vào vùng thì nó biến mất. Chấm "nhặt đủ" bằng `quaCacVung`. Vật phẩm ghi `"physicsOptions": false`. Xem bài `08-thu-thach-co-ban/loops-5-…`. |
| `meCung` | không | Mê cung ngẫu nhiên có mã số: `{ "cot": 5, "hang": 5, "o": 40, "soBan": 100 }`, khung tự dựng `bienThe`. Thêm `&meCung=37` vào địa chỉ thì luôn ra mê cung số 37 (cả lớp cùng một mê cung). Thêm `"loiThem": 5, "batDau": [2, 2], "loiRa": [4, 4], "soBuoc": 20` thì mê cung có vòng kín: men tường phải đi vòng mãi, thuật toán Pledge ra được sau không quá `soBuoc` ô (bài `08-thu-thach-co-ban/maze-imperfect-…`). Tệp code mẫu ghi `"thuBan": [0, 4, …]` để lệnh kiểm tra chỉ thử vài bản. Xem [`core/me-cung-ngau-nhien.js`](../public/san-robot-ao/core/me-cung-ngau-nhien.js). |
| `diemSo` | không | Tính điểm theo vật nằm trong vùng: `[{ "vatThe": [0, 1], "vung": "kho", "diem": 2 }]` (điểm âm là bị trừ; thêm `"ngoai": true` thì vật nằm **ngoài** vùng mới được điểm). Tổng điểm hiện ở khung đề bài khi xe chạy. Mỗi `bienThe` ghi đè được. Xem [`core/diem-so.js`](../public/san-robot-ao/core/diem-so.js), bài `12-san-thi-robot/19-ban-gom-hang`. |
| `ngonLua` | không | Nến đang cháy trên sân: `[{ "x": 60, "y": 0 }]`. Mỗi `bienThe` ghi đè được. Cảm biến lửa thấy nến, quạt thổi tắt được. Mã: [`core/ngon-lua.js`](../public/san-robot-ao/core/ngon-lua.js), bài `12-san-thi-robot/20-…`. |
| `napTui`, `tuiPhaiNha` | không | Người nạp túi: `{ "vung": "nap", "vatThe": [1, 2, 3], "cach": 26, "cho": 5 }`. Khi vùng nạp trống và xe đã lùi ra thì vật kế tiếp được đặt vào giữa vùng, sau `cho` giây (số hoặc mảng). `tuiPhaiNha: true`: vật còn dính nam châm chưa được tính điểm. Mỗi `bienThe` ghi đè được. Xem [`core/nap-tui.js`](../public/san-robot-ao/core/nap-tui.js), bài `15-thi-tui-dau/01-…`. |
| `chuyenDong` | không | Vật thể tự di chuyển: `[{ "vatThe": 0, "diem": [[0, 50, 50, 180], [3, 0, 50, 180]], "lap": true, "lechPha": 2 }]`, mỗi điểm là `[giây, x, y, góc]`. Mỗi `bienThe` ghi đè được để đổi nhịp. Vật thể ghi `"physicsOptions": "fixed"`. Xem [`core/vat-chuyen-dong.js`](../public/san-robot-ao/core/vat-chuyen-dong.js), bài `08-thu-thach-co-ban/dungeon-3-…` và `03-cam-bien-cham-khoang-cach/08-xe-bam-duoi`. |
| `chuyenDongTheoXe` | không | `true`: vật trong `chuyenDong` đứng yên ở điểm đầu cho tới khi robot bắt đầu lăn bánh. Xem bài `03-hieu-chinh/06-chay-theo-do-thi`. |
| `dongNuoc`, `hienVecto` | không | Dòng nước đẩy xe: `"dongNuoc": [{ "vung": "song", "vx": 9, "vy": 0 }]` (cm/s). Trong vùng đó xe bị mang theo, còn khối "đi tới … cm" vẫn đo quãng đường so với nước. `hienVecto: true` vẽ ba mũi tên vận tốc trên xe. Dòng số đo thêm: `tocDoNuoc`, `tocDoDong`, `tocDoBo`. Xem [`core/dong-nuoc.js`](../public/san-robot-ao/core/dong-nuoc.js) và bài `03-hieu-chinh/08-thuyen-qua-song`. |
| `ketThucSauGiay` | không | Lượt chạy tự kết thúc và được chấm sau chừng đó giây, dùng cho bài có khối "lặp mãi" không có đích. |
| `den` | không | Đèn giao thông: `[{ "vatThe": [0, 2], "vung": "quaDuong1", "xanhLuc": [4, 9] }]`. Các vật thể đỏ, tới giây `xanhLuc` thì chuyển xanh (mảng hai số: chọn ngẫu nhiên). Chấm bằng `khongVuotDenDo`. Xem bài `03-cam-bien-mau/09-den-giao-thong`. |
| `nutBam` | không | `true`: luôn hiện nút tròn "Bấm nút" trên sân khi chạy. Không ghi thì nút chỉ hiện khi chương trình có khối đọc nút (`sra_nut_bam`). Code mẫu và lời giải của bài cần người bấm thì ghi `bamNut`, kịch bản để máy bấm hộ. Xem [`core/nut-bam.js`](../public/san-robot-ao/core/nut-bam.js), bài `11-nhiem-vu-tham-hiem/07-…`. |
| `nguoiGiup` | không | Số thứ tự các vật thể mà "người giúp" nhấc đi khi nút được bấm lúc xe đứng yên trước vật, ví dụ `[1, 2]`. Mỗi `bienThe` ghi đè được. Xem bài `11-nhiem-vu-tham-hiem/08-…`. |
| `laBan` | không | `true`: khối "góc quay" đọc hướng tuyệt đối (0 là lên trên, 90 bên phải) dù xe xuất phát theo hướng nào, và không đặt lại về 0 được. Xem bài `11-nhiem-vu-tham-hiem/10-…`. |
| `denPhong` | không | Đèn phòng: `[[0, 4], [16, 23]]` là các quãng giây đèn sáng, ngoài ra là tối. Khối "độ sáng phòng" (`sra_sang_phong`) đọc khoảng 86 khi sáng, khoảng 5 khi tối. Mỗi `bienThe` ghi đè được. Mã: `core/tin-hieu.js`. Xem bài `11-nhiem-vu-tham-hiem/17-…`. |
| `huanLuyenVien` | không | `{ "x": 0, "y": 60, "nhip": 1.5 }`: robot tập mẫu đứng đối diện, làm chuỗi tư thế của điều kiện `chuoiTuThe` như ảnh trong gương. Mã: `core/tu-the.js`. |
| `tuSang` (trong từng mục `vatThe` là mô hình) | không | Số từ 0 đến 1: mô hình `.glb` màu tối tự sáng thêm chừng đó. |
| `sieuAmThayHop` | không | `true`: siêu âm thấy hộp bao của các mô hình (xe hơi…) thay cho vỏ cong của chúng, vì vỏ cong làm lệch tiếng vọng. |
| `anhBai` | không cần | Trường cũ. Ảnh thẻ của bài nay nằm ở `san-robot-ao/anh-bai/<chặng>/<bài>.jpg`, trang chọn bài tự lấy theo mã bài. Chụp bằng `node scripts/san/chup-thumb-bai.js <bài>` (xe của code mẫu trên sân của bài, máy quay tự đặt); muốn đổi góc thì ghi một dòng vào tệp riêng `scripts/san/goc-chup/<tên>.json`, các trường ghi ở đầu script. |

## 3b. Viết gợi ý ba mức

Mỗi bài có đúng ba gợi ý. Đọc hết cả ba, học sinh biết phải nghĩ gì tiếp, nhưng vẫn phải tự ráp chương trình.

| Mức | Viết gì | `moSauLanThu` |
|---|---|---|
| 1 | Câu hỏi gợi mở về hiện tượng hoặc nguyên lí, gắn với việc các em làm được bằng tay, bằng chân hay trên giấy. | không ghi (mở ngay) |
| 2 | Tả việc robot cần làm hoặc cần biết, rồi hỏi một câu để học sinh tự chọn cách làm. | 2 |
| 3 | Chỉ vào chỗ hay kẹt nhất: dấu hiệu nhìn thấy trên sân, cách tự đo hoặc tự kiểm tra để tìm ra lỗi. | 4 |

Số lần chạy trong bảng là mặc định, bài dài có thể tăng lên. Bấm Chạy khi chưa xếp khối nào dưới khối "khi bắt đầu" thì không tính.

**Không viết:**

- Tên khối theo đúng chữ ghi trên khối. Học sinh hay dò khối theo chữ mà chưa hiểu khối làm gì. Viết "robot vừa chạy vừa canh xem tường còn xa bao nhiêu", đừng viết "chờ đến khi khoảng cách < 20".
- Dãy lệnh theo thứ tự, kể cả khi chia nhỏ ra nhiều gợi ý.
- Con số hay công thức là đáp án của bài. Số đã có trong đề thì nhắc lại được. Số cần tìm thì chỉ cách đo hoặc cách tính.
- Chữ "lời giải", "code mẫu", "chương trình mẫu".

**Tự kiểm:** đóng vai người chép, chỉ ráp đúng những khối và con số mà ba gợi ý viết ra. Qua được bài thì phải viết lại. `nguyenLi` và `deBai` cũng kiểm như vậy, vì học sinh đọc được hai phần đó trước khi chạy lần nào: `nguyenLi` giải thích vì sao, không kể lại chương trình.

Ví dụ (bài "Dừng cách tường 20 cm"):

```json
"goiY": [
  "Bạn bịt mắt đi về phía tường, có người đọc to khoảng cách còn lại. Nghe tới đâu thì bạn dừng? Robot nghe con số đó từ cảm biến nào?",
  {
    "noiDung": "Robot vừa chạy vừa canh **một con số**: tường còn xa bao nhiêu. Càng gần tường, số đó tăng hay giảm? Tới lúc nào thì robot thôi canh, và lúc đó nó phải làm gì?",
    "moSauLanThu": 2
  },
  {
    "noiDung": "Robot đứng yên rồi mà số đo vẫn nhỏ hơn 20? Lấy 20 trừ số đo đó, bạn được quãng robot trôi thêm vì **quán tính**. Muốn trôi ít hơn thì đổi con số nào? Muốn bù cho quãng trôi thì đổi con số nào?",
    "moSauLanThu": 4
  }
]
```

## 4. Điều kiện và cách chấm sao

**Sao 1** = đạt mọi điều kiện trong `mucTieu`.
**Sao 2, sao 3** = đã hoàn thành **và** đạt điều kiện riêng của sao đó. Hai sao này tính độc lập: học sinh có thể được sao 1 + sao 3 mà thiếu sao 2 (khi đó hiện 2 sao). Trang chọn bài ghi kết quả tốt nhất từng đạt.

```json
"sao": [
  { "moTa": "Robot dừng trong ô đích" },
  { "moTa": "Không chạm tường, tối đa 10 giây",
    "dieuKien": [ { "loai": "khongChamTuong" }, { "loai": "thoiGianDuoi", "giay": 10 } ] },
  { "moTa": "Chỉ dùng 1 khối lệnh",
    "dieuKien": [ { "loai": "soKhoiToiDa", "khoi": 1 } ] }
]
```

`moTa` là câu hiện cho học sinh; bỏ trống thì khung tự ghép từ các điều kiện.

Các loại điều kiện (`loai`) có sẵn, dùng được cả trong `mucTieu` lẫn trong `sao`:

| `loai` | Tham số | Đạt khi |
|---|---|---|
| `dungTrongVung` | `vung` | Lúc kết thúc, tâm robot nằm trong vùng. |
| `denVung` | `vung` | Tâm robot từng đi vào vùng ít nhất một lần. |
| `quaCacVung` | `vung` (mảng tên), `theoThuTu` (true/false) | Robot đi qua mọi vùng trong danh sách, đúng thứ tự nếu `theoThuTu`. |
| `khongVaoVung` | `vung` (tên, hoặc mảng tên các mảnh của một vùng cấm) | Robot không bao giờ đi vào vùng (vùng cấm). Vùng cấm hình chữ L, bậc thang… thì ghép từ nhiều hình chữ nhật và cho `vung` là mảng tên: chấm như một điều kiện, báo tên mảnh robot đã lọt vào. |
| `khongChamTuong` | | Robot không chạm tường bao hay vật cản cố định. Robot dội lại rồi chạm tiếp trong 0,3 giây vẫn tính một lần. |
| `thoiGianDuoi` | `giay` | Thời gian chạy không quá số giây. |
| `soKhoiToiDa` | `khoi` | Số khối lệnh không quá `khoi`. Không tính khối mũ "When Started" và khối số/phép toán gắn bên trong. Học sinh viết Python thì điều kiện này không đạt. |
| `huongCuoi` | `goc`, `saiSo` (mặc định 10) | Lúc kết thúc, robot quay mặt về hướng `goc` ± `saiSo` độ. |
| `giuKhoangCach` | `vatThe`, `tu`, `den`, `tuGiay`, `phanTram` | Khe hở giữa mũi xe và đuôi vật chuyển động (`chuyenDong`) nằm trong `tu` đến `den` cm ít nhất `phanTram` % thời gian, tính từ giây `tuGiay`. Mã: `core/vat-chuyen-dong.js`. |
| `baoSatVat` | `vatThe`, `saiSo`, `phanTram` | Theo chiều y, tâm robot cách vật chuyển động không quá `saiSo` cm trong ít nhất `phanTram` % thời gian vật đi. |
| `gapNhau` | `vatThe`, `saiSo` | Lúc bánh robot ngừng quay lần cuối, vật chuyển động (`chuyenDong`, chạy dọc trục y ở làn bên cạnh) đang ngang robot, lệch không quá `saiSo` cm. Mã: `core/gap-nhau.js`. |
| `khongVuotDenDo` | | Robot không vào vùng sau đèn (`den`) khi đèn còn đỏ. |
| `chuoiTuThe` | `tuThe` (mảng `[hướng, góc tay]`), `saiSo` (mặc định 10), `giay` (mặc định 0,3) | Xe lần lượt đứng yên ở từng tư thế, đúng thứ tự. Giơ tay sai bên hoặc sai góc thì dừng đếm. Mã: `core/tu-the.js`. |
| `nhinTungVat` | `vatThe` (mảng), `saiSo` (mặc định 8), `giay` (mặc định 0,6), `maxLech` | Xe lần lượt đứng yên quay mặt về từng vật, đúng thứ tự, tâm xe không rời chỗ quá `maxLech` cm. |
| `batDenBangTay` | `vatThe` (mảng) | Công tắc ở đầu cánh tay đã chạm đủ các vật. Vật được chạm sáng lên. Mã: `core/tin-hieu.js`. |
| `khongEpCongTac` | `giay` | Sau khi công tắc bị nhấn, động cơ tay không đẩy tiếp quá `giay` giây. |
| `nghiKhiDenSang` | `giay` | Mỗi quãng đèn phòng sáng (`denPhong`), xe đứng yên sau nhiều nhất `giay` giây. |
| `tinMorse` | `tin` | Các lần sáng đèn báo (khối `sra_nhay_den`) đọc ra đúng chữ `tin`. |
| `nhipMorse` | | Độ dài nháy và nghỉ đúng tỉ lệ 1 : 3 : 1 : 3. |
| `nguoiGiupDoiHet` | | Mọi vật trong `nguoiGiup` đã được người dời đi. Mã: `core/nut-bam.js`. |
| `soLanBamToiDa` | `lan` | Nút trên xe được bấm không quá `lan` lần. |
| `moiLanBamMotViec` | `viec` | Sau lần bấm thứ k xe làm đúng việc thứ k trong danh sách (`nangTay`, `haTay`, `chay`, `dung`), không làm thêm việc khác. Dùng trong `sao`. |
| `vatTheNhacCao` | `vatThe`, `cao`, `toiDa` (không bắt buộc) | Có lúc vật thể được nhấc lên ít nhất `cao` cm so với lúc đầu. Có `toiDa` thì nâng quá số đó cũng không đạt. Dùng trong `sao`. |
| `quangDuongToiDa` | `cm` | Tổng quãng đường robot đã đi không quá `cm`. Dùng khi chấm đường đi ngắn. Mã: `core/so-do-chuyen-dong.js`. |
| `giuHuong` | `saiSo` (mặc định 10), `goc` (không bắt buộc) | Suốt lượt chạy (mọi khung hình), thân xe lệch khỏi hướng `goc` (không ghi thì hướng lúc xuất phát) không quá `saiSo` độ. Quay đi rồi quay về vẫn không đạt. Dùng cho bài xe mecanum (đi ngang, đi chéo mà không quay thân). Mã: `core/giu-huong.js`. |
| `kiemTraBangTay` | `vatThe` (số hoặc mảng), `banKinh` (mặc định 5), `goc` (mặc định 10), `giay` (mặc định 0,8) | Với từng vật: xe đứng yên, hạ cánh tay một đoạn xuống ngay trên vật đủ `giay` giây. Đo xong vật đổi màu xanh lá. Mã: `core/kiem-tra-bang-tay.js`, bài `11-nhiem-vu-tham-hiem/11-kiem-tra-ba-moi-han`. |
| `khongKeoLeTay` | `goc` (mặc định 30) | Lúc xe lăn bánh, cánh tay luôn nâng cao hơn `goc` độ. |
| `vatTheRaKhoiVong` | `vatThe` (số thứ tự trong `vatThe` của bài, vật của phiên bản sân nối tiếp sau; số hoặc mảng), `tam` ([x, y], mặc định [0, 0]), `banKinh` | Lúc kết thúc, tâm vật cách `tam` xa hơn `banKinh` cm (bị đẩy ra khỏi võ đài). Vật đẩy được: `physicsOptions` là đối tượng có `mass`. Mã: `core/vat-the-day.js`. |
| `vatTheConNguyen` | `vatThe` (số hoặc mảng), `saiSo` (cm, mặc định 1.5) | Lúc kết thúc, các vật vẫn ở chỗ ban đầu và chưa đổ. Dùng cho vật xe không được đụng vào. Mã: `core/vat-the-con-nguyen.js`. |
| `thapDung` | `vatThe` (mảng, từ tầng dưới lên), `saiSo` (cm, mặc định 1.2) | Lúc kết thúc, các vật chồng lên nhau đúng thứ tự, đứng thẳng, hai tầng kề nhau lệch không quá `saiSo`. Mã: `core/vat-the-con-nguyen.js`. |
| `canThangBang` | `vatThe` (số hoặc mảng), `saiSo` (độ, mặc định 1.5) | Lúc kết thúc, đòn của từng cái cân (vật ghép có bản lề trục nằm ngang) nằm ngang, nghiêng không quá `saiSo` độ. Mã: `core/can-don-bay.js`, bài `14-sang-tao-robotics/04-can-hang-bang-don-bay`. |
| `diemToiThieu` | `diem` | Lúc kết thúc, tổng điểm theo trường `diemSo` ít nhất bằng `diem`. Mã: `core/diem-so.js`. |
| `dapTatLua` | không | Mọi cây nến trong `ngonLua` đã tắt. |
| `thaHop` | `vung` (tên vùng → số hộp, ví dụ `{ "nguoiA": 1, "nguoiB": 3 }`) | Mỗi vùng có đúng chừng ấy hộp từ máng thả. |
| `xongTrongKhoang` | `tu`, `den` | Xe tự làm xong trong khoảng từ giây `tu` đến giây `den`: sớm hơn là bỏ phí thời gian, muộn hơn là quá giờ. Mã: `core/nap-tui.js`. |
| `duoiKip` | `khe` | Trong lượt chạy có lúc khe hở giữa mũi xe và vật chuyển động đầu tiên (`chuyenDong`) không quá `khe` cm. Mã: `core/vat-chuyen-dong.js`. |
| `vatTheTrongVung` | `vatThe`, `vung` | Lúc kết thúc, tâm mọi vật trong danh sách nằm trong vùng chữ nhật `vung`. |
| `oTrongVong` | `tam`, `banKinh` | Suốt lượt chạy (mọi khung hình), điểm giữa hai bánh xe không ra ngoài vòng tròn. |
| `dungKhoi` | `khoi` (tên loại khối Blockly, chuỗi hoặc mảng), `toiThieu` (mặc định 1), `tenKhoi` (tên đọc, không bắt buộc) | Chương trình có ít nhất `toiThieu` khối thuộc các loại đó, ví dụ `["controls_repeat_ext", "controls_repeat"]` để bắt buộc dùng vòng lặp, `["sra_ha_but", "penDown"]` cho khối hạ bút. Viết Python thì không đạt. |
| `veGiongMau` | `mau` (tên trong `hinhMau`), `saiSo` (cm, mặc định 4), `phu`, `chinhXac` (%, mặc định 90) | Nét bút vẽ trùng hình mẫu: ít nhất `phu` % chiều dài hình mẫu có nét vẽ đi qua (cách không quá `saiSo`), và ít nhất `chinhXac` % chiều dài nét vẽ nằm sát hình mẫu. Cách chấm: [bai-gyro-but-ve.md](bai-gyro-but-ve.md#cách-chấm-nét-vẽ-so-với-hình-mẫu). |
| `bieuDoTanSuat` | `soLan`, `x0`, `buoc`, `y0`, `donVi`, `saiSo` (mặc định 2) | Chương trình gieo khối số ngẫu nhiên (1 đến 6) đúng `soLan` lần và bút vẽ sáu cột, cột của mặt k ở x = `x0` + (k − 1) × `buoc`, chân ở y = `y0`, cao bằng số lần ra mặt k × `donVi` cm. Mã: `core/xuc-xac.js`; bảng số đo có thêm dòng `soLanGieo`, `tanSuat`. |
| `dungCamBien` | `toiThieu` | Chương trình khối dùng ít nhất `toiThieu` cảm biến màu khác nhau (giữa, trái, phải). Viết Python thì không đạt. |
| `khoangCachCuoi` | `tu`, `den` (cm) | Lúc kết thúc, cảm biến khoảng cách (siêu âm) đo được trong khoảng `tu`…`den`. Số đo tính đúng như khối "khoảng cách (cm) đo bởi cảm biến siêu âm". |
| `tocDoKhiPhanh` | `tu` | Lúc bắt đầu phanh (cả hai bánh nhận lệnh dừng khi xe còn chạy), xe chạy ít nhất `tu` cm/s. Tính theo cú phanh cuối. Dòng số đo đi kèm: `tocDoPhanh`, `quangPhanh`. Mã: `core/phanh.js`. |
| `giamTocToiDa` | `cmS2` | Cả lượt chạy, xe không giảm tốc gắt hơn `cmS2` cm/s². Dòng số đo đi kèm: `giamToc`. Xe chuẩn ở 75 % dừng đột ngột: khoảng 190 cm/s². |

Các điều kiện dựa trên bảng số đo (G5, tệp `core/so-do-chuyen-dong.js`). Số đo tính từ chỗ và hướng của robot lúc bắt đầu lăn bánh:

| `loai` | Tham số | Đạt khi |
|---|---|---|
| `diDuoc` | `cm`, `saiSo` (mặc định 2) | Robot đi tới được `cm` ± `saiSo` theo hướng đầu xe lúc xuất phát. |
| `lechNgangToiDa` | `cm` | Lúc dừng, robot lệch khỏi đường thẳng xuất phát không quá `cm`. |
| `quayThan` | `do` (dương = quay phải), `saiSo` (mặc định 2) | Thân xe đã quay `do` ± `saiSo` độ so với lúc xuất phát. |
| `chenhVongToiDa` | `vong` | Số vòng hai bánh đã quay chênh nhau không quá `vong`. |
| `thoiGianChuyenDong` | `tu`, `den` | Thời gian bánh được lệnh chạy (từ lệnh chạy đầu tiên tới lệnh dừng) nằm trong khoảng, tính bằng giây. |
| `hoanThanhVoiCacRobot` | `robot` (mảng tên tệp robot) | Đã đạt `mucTieu` với từng robot trong danh sách, cộng dồn qua các lượt chạy (dùng cùng `robotChon`). |
| `khongDungKhoi` | `khoi` (tên loại khối, chuỗi hoặc mảng) | Chương trình không có khối nào thuộc các loại đó. Viết Python thì không đạt. |

Mỗi điều kiện có thể thêm `"moTa": "…"` để thay câu mô tả tự động.

**Khi nào một lượt chạy kết thúc:** chương trình chạy xong và robot đứng yên 0,4 giây, hoặc hết `thoiGianToiDa`. Học sinh bấm Dừng, kéo robot bằng tay hay dùng tay điều khiển thì lượt đó không chấm. Nút ▶ Chạy luôn đặt robot về chỗ xuất phát trước khi chạy.

Cần loại điều kiện mới (ví dụ "đẩy hộp vào vùng", "vẽ đủ hình vuông")? Thêm một mục vào `SRA.luat` trong [`core/star-rules.js`](../public/san-robot-ao/core/star-rules.js) với hai hàm `moTa()` và `kiemTra()`; dữ liệu lượt chạy (`ctx`) được ghi chú ở đầu tệp. Nếu cần theo dõi thêm dữ liệu trong lúc chạy thì sửa hàm `render` trong `core/challenge-engine.js`.

## 5. Thêm sân mới

Mỗi sân một thư mục `san/<tên-sân>/`:

- `world.json`: định dạng thế giới của GEARS (`"worldName": "custom"`), cộng hai trường `tenSan`, `moTaSan` cho học sinh đọc. Đường dẫn ảnh (`imageURL`) tính từ thư mục `public/`, ví dụ `san-robot-ao/san/luoi-toa-do/nen.png`. Để ảnh trong repo, không dùng ảnh ở máy chủ ngoài.
- `nen.png`: ảnh nền. Kích thước thật của sân = số điểm ảnh ÷ 10 × `imageScale` (cm). Ảnh 1000 px với `imageScale: 2` cho sân 200 cm.
- `thumb.png`: ảnh nhỏ (không bắt buộc).

Màu nền lấy từ bộ chất liệu chung: thảm trắng `#FAFAF8` (ô ca rô thứ hai `#ECEFF3`), sàn xám `#D6DAE0`/`#CED2D8`, đường nhựa `#5C626E`, cỏ `#96BA76`/`#8FB46F`, lối đi `#DECDAA`, nước `#4F97C4`, đất đỏ `#B26242`, gỗ `#D6BA96`, vực sâu `#22304A`; vạch dò line `#141414`, rộng 2 cm. Sau khi sinh hoặc sinh lại sân, chạy `python3 scripts/san/dong-bo-mau-nen.py <tên sân>` để đưa màu nền về bộ này, rồi mới thử code mẫu.

Khung bàn (thành xanh mực, nẹp trắng, góc cam), biển tên bài và nền ngoài do [`core/khung-san.js`](../public/san-robot-ao/core/khung-san.js) vẽ giống nhau cho mọi sân: đừng vẽ khung riêng trong ảnh nền, cũng không cần đổi `wallColor`. Tệp đó cũng vẽ dấu chung trên mặt sân: xuất phát (khung xanh dương có mũi nhọn), đích (khung xanh lá, dải ca rô, từ `dungTrongVung`), vùng cấm (viền sọc đỏ trắng, từ `khongVaoVung`), ô nút mở cổng (khung vàng có vòng tròn). Vùng ghi `an: true` không có dấu, nên vị trí cần học sinh tự tìm thì để `an`. Đích in sẵn trong ảnh nền thì ghi ô in vào trường `dauDich` của bài (`{ "x", "y", "rong", "dai" }`) để có khung đích. Khung và dấu chỉ để nhìn, xe và cảm biến không chạm tới. Kiểm tra sân mới: `node scripts/san/kiem-tra-khung-san.js <mã bài>`.

Cách nhanh: dựng sân bằng menu Worlds → Custom của GEARS, lưu ra tệp, đổi `imageURL` về ảnh trong repo.

## 6. Mục lục: mỗi chặng một thư mục, mỗi bài tự ghi thứ tự

Không có tệp mục lục chung. Mỗi chặng là một thư mục trong `thu-thach/`, có tệp `chang.json`:

```json
{
  "thuTu": 10,
  "ten": "Chặng 1 · Di chuyển",
  "tenEn": "Stage 1 · Movement",
  "moTa": "Làm quen với robot…",
  "moTaEn": "Get to know the robot…",
  "moKhoaTuanTu": false
}
```

- Chặng xếp theo `thuTu` trong `chang.json` (10, 20, 30…). Chặng mới: tạo thư mục và `chang.json`, chọn `thuTu` theo chỗ muốn chen vào.
- Bài trong chặng xếp theo `thuTu` trong tệp bài. Hai bài trùng `thuTu` thì xếp theo tên tệp, không lỗi, nhưng lệnh kiểm tra (và GitHub Actions trên PR) sẽ cảnh báo.
- Xem mục lục dựng ra: `node scripts/thu-thach/tao-danh-sach.js`.
- Trên GitHub Pages, bước deploy chạy `node scripts/thu-thach/tao-danh-sach.js --ghi` để sinh `thu-thach/danh-sach.json` (tệp sinh ra, có trong `.gitignore`). Chạy ở máy bằng `python3 -m http.server` thì trang tự đọc trang liệt kê thư mục của máy chủ, không phải chạy lệnh gì. Mã dựng mục lục: `core/danh-sach.js`.

`moKhoaTuanTu: true` thì bài sau chỉ mở khi bài trước đạt ít nhất 1 sao. Giáo viên mở hết bằng `san-robot-ao/?moKhoa=1`. Nút "Bài tiếp theo" sau khi đạt đi theo thứ tự này.

**Những tệp chung PR thêm bài không được sửa** (để các PR song song không xung đột):

- Mục lục: đã bỏ, dùng `thuTu` như trên.
- Lời giải kiểm tra: viết vào tệp riêng `scripts/thu-thach/loi-giai/<chặng>/<bài>.js` (`module.exports = [ … ]`), đừng thêm vào bảng `CA` trong `kiem-tra-bai.js`.
- `docs/code-mau-xe-lap-rap.md`: tệp sinh ra; sau khi gộp vào master, GitHub Actions tự sinh lại. Chạy `node scripts/code-mau/tao-tai-lieu.js` ở máy để xem thử thì được, nhưng đừng commit thay đổi của tệp đó.

## 7. Tiến độ lưu ở đâu

Trong `localStorage` của trình duyệt: `sanRobotAo.tienDo.v1` (sao, thời gian tốt nhất, số khối ít nhất, số lần chạy, số gợi ý đã xem) và `sanRobotAo.ma.v1.<mã-bài>` (chương trình khối của từng bài). Đổi tên tệp bài là mất tiến độ của bài đó, nên đừng đổi mã bài sau khi học sinh đã dùng. Trang chọn bài có nút tải tiến độ ra tệp `.json` để học sinh nộp.

## 8. Kiểm tra trước khi mở PR

- [ ] Tệp JSON hợp lệ (`python -m json.tool tep.json`).
- [ ] Mở bài, đọc đề: không lỗi, vùng hiện đúng chỗ, robot xuất phát đúng ô và đúng hướng.
- [ ] Chạy một lời giải đúng: được 3 sao. Chạy một lời giải sai: thông báo chưa đạt có lí do dễ hiểu.
- [ ] Gợi ý viết theo mục 3b: chỉ ráp những gì ba gợi ý viết ra thì không qua được bài. `nguyenLi` và `deBai` cũng không kể trọn chương trình.
- [ ] Con số nêu trong gợi ý, `deBai`, `nguyenLi` đúng với xe hiện tại (chạy thử, đừng chép từ bài cũ).
- [ ] Không dùng tên, logo hay hình ảnh của VEX.
