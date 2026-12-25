# Học sinh nộp kết quả, giáo viên xem cả lớp

Đây là cách nộp tay, dùng khi lớp không vào lớp trên máy chủ (cách tự động: [may-chu.md](may-chu.md)). Kết quả đi theo đường học sinh tự nộp, không có gì được gửi tự động, và **không đưa tệp kết quả của học sinh vào repo này vì repo công khai**.

## Học sinh

1. Ở trang chọn bài, bấm **Nộp kết quả**.
2. Ghi họ tên và lớp, lần nào cũng ghi giống nhau.
3. Chọn một cách:
   - **Tải tệp kết quả**, rồi gửi tệp qua Zalo, email hoặc Google Classroom.
   - **Chép mã kết quả**, rồi dán vào Google Form hoặc tin nhắn. Làm 46 bài thì mã dài khoảng 2.500 kí tự, nên câu hỏi trong Google Form phải là loại "Đoạn".

Kết quả gồm mọi bài đã làm trên trình duyệt đó. Phòng máy dùng chung thì sau khi nộp xong, bấm **Xóa tiến độ trên máy này** ở cuối trang chọn bài để em sau bắt đầu từ đầu.

## Giáo viên

1. Ở cuối trang chọn bài, bấm **Giáo viên: tổng hợp kết quả lớp**.
2. Kéo thả các tệp vào, hoặc dán mã. Dán được nguyên cột câu trả lời chép từ Google Trang tính.
3. Lọc theo lớp, theo buổi học hoặc theo chặng. Bấm tiêu đề cột để xếp, bấm tên một em để xem từng bài.
4. **Tải bảng Excel** lưu đúng phần đang lọc, gồm hai trang tính: số sao và số câu hỏi đúng.

Bảng được nhớ trong trình duyệt của giáo viên. Nộp nhiều lần thì các lần được gộp, mỗi bài giữ kết quả tốt nhất. Trang nhận ra cùng một em nhờ tên và lớp (không phân biệt chữ hoa, chữ thường); em nào ghi sai thì bấm vào tên để sửa.

Kết quả do máy học sinh ghi nên có thể bị sửa. Dùng để theo dõi việc học, không nên lấy làm điểm.

## Mã nguồn

| Tệp trong `public/san-robot-ao/` | Việc |
|---|---|
| `nop-bai.html`, `core/nop-bai.js` | Trang học sinh |
| `lop-hoc.html`, `core/lop-hoc.js` | Trang giáo viên |
| `core/ket-qua.js` | Đóng gói, tạo và đọc mã, làm sạch, gộp kết quả |
| `core/xuat-excel.js` | Ghi tệp .xlsx |
| `core/trang.js`, `core/lop-hoc.css` | Phần chung của hai trang |

Kiểm tra: `node scripts/ket-qua/kiem-tra-ket-qua.js`
