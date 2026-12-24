# Chặng 11 · Luyện đề WRO: hai bài tập khởi động

Hai bài ngắn đứng đầu chặng, làm trước khi vào các mùa. Lí do: khi cho học sinh ảo làm 22 bài WRO đầu, 64 trong 66 em được 0 sao, và hay kẹt nhất ở quãng đường, ở khoảng 17 cm từ trục bánh tới tâm lồng, và ở việc quên giơ lồng. Hai bài này tập riêng các việc đó.

Sinh bài: `python3 scripts/san/tao-bai-wro-khoi-dong.py`, rồi `python3 scripts/san/dong-bo-mau-nen.py wro-tap-chau-cay wro-tap-buu-kien`. Kiểm tra code mẫu: `node scripts/code-mau/kiem-tra-code-mau.js 13-luyen-de-wro/00-tap`.

| Bài | Tập việc gì | Lớp gợi ý | Ý khoa học | Phiên bản sân |
|---|---|---|---|---|
| `00-tap-1` Đưa chậu cây ra nắng | lấy và thả một vật, chỉ đi thẳng | 6 | chuyển động tịnh tiến, lực ma sát | 1 |
| `00-tap-2` Bưu kiện đi đường nào? | nhìn màu rồi chọn chỗ thả | 6 | phản xạ ánh sáng | 2 |

## Đưa chậu cây ra nắng

**Đáp án (6 khối).** Giơ lồng, đi 70, hạ lồng, lùi 40, giơ lồng, lùi 30. Số đo tính sẵn từ lồng để tập riêng ba lúc giơ, hạ, giơ; phép trừ 17 cm nằm ở câu hỏi củng cố. Ô nắng nằm giữa xe và chậu cây, nên chỉ húc chậu tới thì không qua được.

**Từ nguyên.** *Ma sát* là 摩擦: 摩 (*ma*) là xoa, 擦 (*sát*) là chà. Tiếng Anh *friction* từ tiếng Latin *fricare* "chà xát".

> Nói với học sinh: úp cốc lên viên bi rồi trượt cốc, bi đi theo. Nhấc cốc lên, bi ở lại.

| Học sinh làm | Kết quả |
|---|---|
| Quên giơ lồng lúc đầu | 0 sao: lồng húc chậu đi |
| Đi quá chậu cây rồi mới hạ lồng | 0 sao |
| Thả chậu rồi đứng luôn | 1 sao |

## Bưu kiện đi đường nào?

**Đáp án (10 khối).** Giơ lồng, đi 70, hạ lồng; nếu thấy đỏ { đi 40, giơ lồng, lùi 110 } không thì { lùi 40, giơ lồng, lùi 30 }.

Số đo giống hệt bài trước, chỉ thêm một việc mới là nhìn màu. Từ các mùa WRO trở đi, số đo tính từ **trục bánh**, học sinh phải tự trừ 17 cm; câu hỏi củng cố của hai bài này tập phép trừ đó.

**Từ nguyên.** *Phản xạ* là 反射: 反 (*phản*) là ngược lại, 射 (*xạ*) là bắn. Tiếng Anh *reflection* từ tiếng Latin *re-* "trở lại" + *flectere* "bẻ cong".

> Nói với học sinh: nhận thư thì đọc địa chỉ rồi mới chọn đường. Đứng cách phong bì mười bước thì chưa đọc được chữ.

| Học sinh làm | Kết quả |
|---|---|
| Không hỏi màu | 0 sao |
| Hỏi màu ngay lúc xuất phát | màu nào cũng bị kéo về ô xanh dương |
| Thả xong không về | 1 sao |

Chương trình chỉ đúng một màu vẫn được sao ở lượt gặp đúng màu đó. Khi chấm trên lớp, bạn cho chạy vài lượt để gặp cả hai màu.
