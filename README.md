# Blocksbot

Giả lập robot lập trình bằng khối kéo thả và Python, chạy ngay trên trình duyệt, dành cho học sinh THCS (bắt đầu từ lớp 6). Học sinh làm các thử thách trên từng sân: tiến lùi, quay, hiệu chỉnh motor, làm quen từng loại cảm biến, rồi đến mê cung tính kỉ lục và các trò thi đấu như sumo, bóng đá.

**Chạy thử:** https://ntb866-ux.github.io/SiRo-project1/

> Trước 25/12/2026 dự án mang tên tạm "Sân Robot Ảo", nên thư mục và mã vẫn dùng `san-robot-ao`, `SRA`. Dự án không liên kết với, không được tài trợ hay xác nhận bởi VEX Robotics, Innovation First hay LEGO. Các tên đó thuộc về chủ sở hữu tương ứng.

## Dự án này dựa trên GEARS (GearsBot)

Blocksbot là bản phái sinh (fork) của **GEARS – Generic Educational Autonomous Robotics Simulator**, thường gọi là GearsBot.

- Tác giả gốc: **Cort Wee** và **A Posteriori** (https://aposteriori.com.sg)
- Mã nguồn gốc: https://github.com/QuirkyCort/gears
- Bản chạy chính thức: https://gears.aposteriori.com.sg
- Những người đóng góp cho GEARS: Steven Murray (sân bóng đá, ObjectTracker, nam châm, Wheel Actuators), humbug99 (bút vẽ, nhiều tab Python), Yuvix25 (mô hình FLL Mission) và các tác giả khác trong lịch sử commit.
- GEARS được xây trên Babylon.js, Blockly, Ammo.js, Skulpt và các thư viện mã nguồn mở khác; giấy phép của từng thư viện nằm trong thư mục của thư viện đó.

Toàn bộ lịch sử commit của GEARS được giữ nguyên trong repo này. Chúng tôi chân thành cảm ơn tác giả gốc đã chia sẻ công cụ này miễn phí.

## Giấy phép: GPL v3

GEARS phát hành theo **GNU General Public License phiên bản 3** (xem [LICENSE](LICENSE)), nên Blocksbot cũng phát hành theo GPL v3. Nói ngắn gọn:

- Bạn được dùng, sao chép, sửa và phân phối lại miễn phí, kể cả cho lớp học và trường học.
- Nếu bạn phân phối bản đã sửa (kể cả đưa lên mạng cho người khác dùng), bạn phải công khai mã nguồn bản sửa đó theo cùng giấy phép GPL v3 và giữ nguyên thông báo bản quyền, ghi công tác giả gốc.
- Phần mềm được cung cấp "nguyên trạng", không kèm bảo hành.

Văn bản pháp lí đầy đủ là tệp [LICENSE](LICENSE) bằng tiếng Anh; phần tóm tắt tiếng Việt ở trên chỉ để dễ hiểu và không thay thế văn bản đó.

Copyright (C) 2020 Cort Wee. Các phần chỉnh sửa trong Blocksbot: Copyright (C) 2026 những người đóng góp cho Blocksbot.

## Những gì khác với GEARS gốc

Danh sách này cập nhật dần theo từng gói việc:

- [x] Giao diện và khối lệnh tiếng Việt (xem [docs/thuat-ngu.md](docs/thuat-ngu.md))
- [x] Khối lệnh bo tròn (Zelos), màu theo nhóm, chế độ Cơ bản / Nâng cao cho học sinh mới học
- [x] Robot chuẩn cho lớp 6 (`public/san-robot-ao/robots/`)
- [x] Trang mở đầu giới thiệu robot và cảm biến (`public/mo-dau.html`, hiện khi vào địa chỉ gốc của web; hình chụp bằng `scripts/robot/chup-anh-mo-dau.js`)
- [x] Khung thử thách có chấm sao: trang chọn bài `san-robot-ao/`, hướng dẫn thêm bài ở [docs/huong-dan-them-bai.md](docs/huong-dan-them-bai.md)
- [ ] Các sân học tập: di chuyển (đã có 6 bài, xem [docs/bai-di-chuyen.md](docs/bai-di-chuyen.md)), hiệu chỉnh motor (5 bài và bảng số đo, xem [docs/bai-hieu-chinh-dong-co.md](docs/bai-hieu-chinh-dong-co.md)), cảm biến chạm, khoảng cách, màu, gyro, bút vẽ
- [x] Kho code mẫu cho xe lắp mô-đun: mỗi bài một cách lắp cảm biến và một chương trình mẫu; học sinh chỉ thấy các khối cần dùng, giáo viên nhập mật khẩu để mở code mẫu (xem [docs/code-mau-xe-lap-rap.md](docs/code-mau-xe-lap-rap.md))
- [x] Học sinh nộp kết quả (`san-robot-ao/nop-bai.html`), giáo viên xem bảng cả lớp (`san-robot-ao/lop-hoc.html`): [docs/ket-qua-ca-lop.md](docs/ket-qua-ca-lop.md)
- [x] Máy chủ tùy chọn để lưu bài theo lớp (Cloudflare miễn phí hoặc máy riêng): [docs/may-chu.md](docs/may-chu.md)
- [x] Giao diện song ngữ Việt / Anh: đổi ngôn ngữ (nút quả địa cầu ở trang chính, nút Tiếng Việt / English ở trang chọn bài) thì mọi tab, menu, nút, bảng số đo, bảng lắp ráp xe và lời chấm sao đổi theo. Chữ do Blocksbot tự viết dùng `sraT('tiếng Việt', 'English')` trong `public/san-robot-ao/ngon-ngu.js`. Nội dung bài (đề bài, gợi ý, tên vùng) hiện chỉ có tiếng Việt; tiêu đề bài và tên chặng có thêm `tieuDeEn`, `tenEn`.
- [ ] Mê cung mã 001–100 có kỉ lục
- [ ] Sân thi đấu: sumo, bóng đá, bắn bóng

Phần thêm mới được đặt trong thư mục `public/san-robot-ao/` để tách khỏi mã GEARS gốc, giúp cập nhật bản mới từ GEARS dễ hơn. Đề xuất cấu trúc chi tiết: [docs/cau-truc-thu-muc.md](docs/cau-truc-thu-muc.md).

README gốc (tiếng Anh) của GEARS được giữ ở [README.gears.md](README.gears.md).

## Chạy trên máy của bạn

Trình duyệt không cho chạy trang này từ `file://`, nên cần một web server nhỏ. Nếu máy có Python 3:

```bash
cd public
python -m http.server 1337
```

Rồi mở http://localhost:1337. Muốn học sinh cùng mạng LAN truy cập thì dùng `http://<địa-chỉ-IP-máy-bạn>:1337`.

## Đóng góp

Báo lỗi hoặc góp ý bài thử thách qua mục Issues của repo. Lỗi thuộc phần lõi giả lập (vật lí, robot, Blockly) nên báo thêm cho dự án gốc tại https://github.com/QuirkyCort/gears/issues.
