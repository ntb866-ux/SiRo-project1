# Lộ trình buổi học và câu hỏi củng cố

Trang chọn bài có hai cách xem: **Theo chặng** (mặc định) và **Theo buổi học**. Mở thẳng cách thứ hai bằng `san-robot-ao/index.html?xem=buoi`.

Lộ trình 26 buổi theo trình tự chủ đề của giáo trình *Coding and Computational Thinking* (Carnegie Mellon Robotics Academy). Sân, đề bài và câu hỏi trên web đều viết riêng, không chép từ giáo trình gốc.

## Sửa các buổi

Tệp `public/san-robot-ao/lo-trinh/chinh.json`. Mỗi buổi gồm:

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

## Kiểm tra

```
node scripts/thu-thach/kiem-tra-lo-trinh.js
```

Lệnh này báo bài không tồn tại, bài bị trùng và bài trong lộ trình thiếu câu hỏi. GitHub cũng tự chạy trên mỗi pull request.
