# Lộ trình buổi học, câu hỏi củng cố và phiếu dạy

Trang chọn bài có hai cách xem: **Theo chặng** (mặc định) và **Theo buổi học**. Mở thẳng cách thứ hai bằng `san-robot-ao/index.html?xem=buoi`.

Lộ trình 26 buổi theo trình tự chủ đề của giáo trình *Coding and Computational Thinking* (Carnegie Mellon Robotics Academy). Sân, đề bài và câu hỏi trên web đều viết riêng, không chép từ giáo trình gốc.

## Sửa các buổi

Tệp `public/san-robot-ao/lo-trinh/chinh.json`. Mỗi buổi gồm:

- `ma`: mã riêng của buổi, dùng để tìm phiếu dạy. Đổi tên hay đổi thứ tự buổi thì giữ nguyên mã.
- `ten`, `tenEn`: tên buổi.
- `mucTieu`: học sinh làm được gì sau buổi đó.
- `bai`: các bài chính, dạng `"<chặng>/<bài>"`, theo thứ tự làm.
- `lamThem`: bài cho học sinh xong sớm.

Thêm bài hoặc đổi chỗ bài chỉ cần sửa các danh sách này. Mỗi bài chỉ xuất hiện một lần trong cả lộ trình, và phải có tệp câu hỏi.

## Thêm hoặc sửa câu hỏi

Tệp `public/san-robot-ao/cau-hoi/<chặng>/<bài>.json`:

```json
{ "cauHoi": [
  { "hoi": "Câu hỏi?",
    "dung": "Đáp án đúng",
    "sai": ["Sai 1", "Sai 2", "Sai 3"],
    "viSao": "Giải thích, hiện sau khi trả lời đúng." }
] }
```

- Bài nào có tệp này thì tự có mục "Câu hỏi củng cố", kể cả khi không nằm trong lộ trình.
- Web tự trộn thứ tự đáp án. Trả lời sai được chọn lại, nhưng chỉ câu đúng ngay lần đầu mới tính điểm.
- Viết đáp án sai dài gần bằng đáp án đúng, để học sinh không đoán được theo độ dài.
- Đáp án nằm trong tệp công khai, nên câu hỏi dùng để ôn tập, không dùng để kiểm tra lấy điểm.

## Phiếu dạy cho giáo viên

Mỗi buổi có một phiếu một trang A4: mục tiêu, nguyên lí khoa học, cách nói với học sinh, lỗi hay gặp, gợi ý theo ba mức và việc cho bạn xong sớm.

- Mở một phiếu: `san-robot-ao/phieu-day.html?buoi=5`. Xếp cả 26 phiếu để in một lượt: `?buoi=tat-ca`.
- Mở `san-robot-ao/index.html?xem=buoi&giaoVien=1` một lần thì mỗi buổi có thêm liên kết "Phiếu dạy" trên máy đó. `?giaoVien=0` để tắt. Mặc định học sinh không thấy liên kết, vì mức 3 là lời giải. Đây chỉ là ẩn đi: ai biết địa chỉ vẫn mở được phiếu.
- Nội dung nằm trong `public/san-robot-ao/lo-trinh/phieu-day.json`, khóa là `ma` của buổi. Chữ nằm giữa hai cặp dấu sao (`**chữ**`) thì in đậm.
- `goiY` phải có đúng 3 mức cho mỗi bài chính. Mức 1 là câu hỏi gợi mở, mức 2 chỉ hướng làm, mức 3 là lời giải. Sửa bài thì nhớ sửa phiếu theo.
- Thêm chữ xong, mở `?buoi=tat-ca` rồi xem trước khi in: mỗi phiếu phải vừa một trang.

## Kiểm tra

```
node scripts/thu-thach/kiem-tra-lo-trinh.js
```

Lệnh này báo bài không tồn tại, bài bị trùng, bài trong lộ trình thiếu câu hỏi và buổi thiếu phiếu dạy. GitHub cũng tự chạy trên mỗi pull request.
