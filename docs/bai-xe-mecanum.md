# Bài xe bánh mecanum (Chặng 8)

Tài liệu cho giáo viên. Ba bài trong thư mục `thu-thach/10-xe-mecanum`, sân **Lưới tọa độ** (200 × 200 cm, ô 25 cm, cột A–H, hàng 1–8), chế độ khối **Cơ bản**. Xe của cả chặng là xe lắp mô-đun **4 bánh mecanum có con quay** (cấu hình trong `code-mau/10-xe-mecanum/*.json`). Bảng khối Cơ bản của xe này có thêm các khối **đi ngang sang phải/trái … cm**, **đi theo hướng … ° được … cm**, **đi ngang … mãi** và **chạy bánh A … B … C … D …**.

Sân, vùng chấm và code mẫu sinh bằng `python3 scripts/san/tao-bai-mecanum.py`. Kiểm tra: `node scripts/code-mau/kiem-tra-code-mau.js 10-xe-mecanum` (code mẫu) và `node scripts/thu-thach/kiem-tra-bai.js 10-xe-mecanum/<bài>` (lời giải đúng và sai trong `scripts/thu-thach/loi-giai/10-xe-mecanum/`).

Dạy sau các bài di chuyển, vòng lặp và con quay: học sinh cần biết khối "đi", "quay", vòng lặp và (bài 3) biến.

## Nguyên lí: bánh mecanum đẩy xe theo phương chéo

**Cách hoạt động.** Vành bánh mecanum gắn nhiều con lăn nhỏ, trục con lăn nghiêng 45° so với trục bánh. Con lăn quay tự do quanh trục của nó, nên mặt sàn **không cản** được chuyển động theo phương vuông góc với trục con lăn (con lăn chỉ việc lăn). Lực ma sát sàn tác dụng lên bánh chỉ còn theo **phương dọc trục con lăn**, tức là chéo 45° so với hướng xe. Khi motor quay bánh tới, lực đẩy xe hướng chéo; quay lùi thì lực hướng chéo ngược lại.

Bốn bánh lắp kiểu chữ X nhìn từ trên xuống: bánh A (sau trái) và D (trước phải) đẩy theo một đường chéo, B (sau phải) và C (trước trái) đẩy theo đường chéo kia. Chọn chiều quay từng bánh là chọn bốn vectơ lực, **hợp lực** của chúng quyết định xe đi đâu:

| Chuyển động | A | B | C | D | Hợp lực |
|---|---|---|---|---|---|
| Đi tới | tới | tới | tới | tới | phần ngang triệt tiêu, phần tới cộng lại |
| Đi ngang sang phải | tới | lùi | lùi | tới | phần tới/lùi triệt tiêu, phần sang phải cộng lại |
| Đi chéo lên phải | tới | đứng | đứng | tới | chỉ A, D đẩy, đúng theo đường chéo |
| Quay tại chỗ sang phải | tới | lùi | tới | lùi | hợp lực bằng 0, còn mômen quay |

Trong giả lập, lực ma sát từng bánh được tính đúng theo cách này mỗi 1/240 s (tệp `xe/vat-li.js`, lớp `GiaiConLan`), không đặt thẳng vận tốc cho xe. Con quay đo góc lệch nhỏ của thân và khối "đi ngang", "đi theo hướng" tự chỉnh lại, nên thân xe giữ hướng.

> Nói với học sinh: bốn bạn đẩy một cái bàn, mỗi bạn chỉ được đẩy theo một hướng chéo. Hai bạn đẩy chéo lên, hai bạn đẩy chéo xuống: phần "lên" và phần "xuống" cãi nhau hết, chỉ còn phần "sang ngang", nên bàn trượt ngang.

## Bài 1. Đỗ ngang vào khe hẹp

Hai ô tô đỗ sát lề phải (tường sân). Khe giữa hai xe dài 26 cm, xe mecanum dài 18,9 cm, rộng 13,8 cm. Xe xuất phát ở (40, −70), mũi chỉ lên.

- 1 sao: xe dừng trong khe (ô vàng).
- 2 sao: không chạm xe nào, không chạm lề.
- 3 sao: đỗ ngay ngắn, mũi xe chỉ lên (lệch tối đa 5°), tâm xe lệch khỏi chỗ chuẩn (giữa khe, mép bánh cách lề 2 cm) tối đa 2 cm.

Lời giải 2 khối: **đi tới 78 cm**, **đi ngang sang phải 51 cm** (≈ 11 s).

Lỗi thường gặp (đã chạy thử):

| Học sinh làm | Kết quả |
|---|---|
| Đi ngang trước rồi mới đi tới: xe vướng xe đỏ, không vào được khe | 0 sao |
| Quay phải 90°, tiến đầu vào khe | 2 sao: vào khe, không chạm, nhưng đỗ ngang thân |
| Tiến đầu vào khe 48 cm rồi quay trái 90° cho thẳng | 1 sao: khi quay, góc xe quét trúng xe đỗ |
| Tiến đầu vào khe 51 cm rồi quay trái 90° | 2 sao: đỗ thẳng, sát lề nhưng có chạm lề |
| Vào khe nhưng dừng lệch, xa lề | 2 sao |
| Đi ngang chưa đủ xa | 0 sao |

Ba sao chấm độc lập: số sao là số điều kiện sao đạt được, nên xe chạm lề mà vẫn đỗ thẳng, sát lề thì được 2 sao.

Ý vật lí để giảng: **tổng hợp lực** (bảng trên, dòng "đi ngang"). Câu hỏi gợi mở: "Ô tô thật đỗ vào khe hẹp phải lùi tới lùi lui mấy lần? Vì sao xe mecanum chỉ cần một lần?"

## Bài 2. Đi chéo qua hành lang

Hành lang chạy chéo từ ô A1 tới ô H8, lòng rộng 34 cm giữa hai vách gỗ nối từ tường sân tới tường sân. Xe chở "chồng thùng hàng" nên thân xe không được quay.

- 1 sao: xe dừng trong ô đích H8.
- 2 sao: không chạm vách, thân xe không lệch quá 10° so với hướng lên **suốt lượt chạy** (điều kiện `giuHuong`).
- 3 sao: chỉ dùng 2 khối lệnh.

Lời giải 1 khối: **đi theo hướng 45 ° được 247,5 cm** (7 đường chéo ô × 35,36 cm, ≈ 15 s).

Xe giữ mũi chỉ lên mà đi chéo thì chiếm (13,8 + 18,9) ÷ √2 ≈ 23,1 cm bề ngang hành lang, mỗi bên còn hở chừng 5 cm.

Lỗi thường gặp (đã chạy thử):

| Học sinh làm | Kết quả |
|---|---|
| Bậc thang bậc 25 cm: lặp 7 lần (đi tới 25 cm, đi ngang 25 cm) | 1 sao: tới đích nhưng góc xe chạm vách 7 lần |
| Bậc thang bậc 12,5 cm (lặp 14 lần) | 0 sao: vẫn chạm vách, kẹt lại, hết 60 giây |
| Kiểu xe 2 bánh: quay phải 45°, đi 247,5 cm, quay trái 45° | 1 sao: thân xe quay 45° |
| Đi thẳng lên rồi đi ngang | 2 sao: đâm vách, vách đẩy xe trượt theo mà vẫn tới đích (thân xe bị xoay 28°) |

Vì sao bậc thang không lọt: mỗi bậc làm xe lệch khỏi đường chéo tới (bậc ÷ 1,41) cm, mà mỗi bên hành lang chỉ hở chừng 5 cm. Bậc phải nhỏ hơn 7,5 cm, tức hơn 30 lần lặp, mỗi lần xe dừng hẳn rồi chạy lại nên không kịp giờ. Hành lang này buộc phải đi chéo thật.

Ý vật lí để giảng: **tổng hợp vận tốc**. Khối "đi theo hướng 45°" cho xe hai vận tốc bằng nhau, một hướng tới, một hướng sang phải; cộng theo quy tắc hình bình hành ra vận tốc chéo. Khi đi chéo chỉ bánh A và D quay, B và C đứng yên. Một nửa số bánh làm việc nên tốc độ chéo chỉ bằng khoảng 0,71 lần tốc độ đi thẳng; đường chéo một ô vuông lại dài gấp khoảng 1,41 lần cạnh. 0,71 × 1,41 ≈ 1: đi chéo qua một ô mất đúng bằng thời gian đi tới một cạnh rồi đi ngang một cạnh (không tính lúc tăng tốc, phanh). Đi chéo không nhanh hơn, nhưng gọn và lách được chỗ hẹp.

> Nói với học sinh: bước tới một bước và bước sang phải một bước cùng lúc thì chân bạn đi theo đường chéo. Con thuyền chèo thẳng sang bờ bên kia, dòng nước kéo xuôi, thuyền đi chéo.

## Bài 3. Xe quay phim vòng quanh sân khấu

Sân khấu tròn bán kính 20 cm ở tâm sân. Bốn mốc Nam (xuất phát), Đông, Bắc, Tây cách tâm 60 cm. Máy quay ở mũi xe phải luôn hướng lên (về khán đài). Xe đi ngược chiều kim đồng hồ: Nam → Đông → Bắc → Tây → về Nam.

- 1 sao: qua mốc Đông, Bắc, Tây đúng thứ tự và dừng ở mốc Nam.
- 2 sao: thân xe lệch tối đa 10° so với hướng lên suốt lượt, không chạm sân khấu.
- 3 sao: có khối lặp, có khối "thay đổi biến … một lượng …", tối đa 6 khối.

Lời giải 3 sao ngắn nhất (hình vuông đứng trên một đỉnh): đặt biến **hướng** = 45; lặp 4 lần: **đi theo hướng** (hướng) được 84,85 cm, **thay đổi** hướng một lượng −90. Code mẫu đi hình bát giác cho tròn hơn: hướng = 67,5; lặp 8 lần: đi theo hướng (hướng) được 45,9 cm, thay đổi hướng một lượng −45 (≈ 39 s).

Lỗi thường gặp (đã chạy thử):

| Học sinh làm | Kết quả |
|---|---|
| Bốn khối đi theo hướng 45, −45, −135, 135, không lặp | 2 sao |
| Kiểu xe 2 bánh: quay rồi đi, máy quay quay theo | 1 sao |
| Hình vuông bằng đi ngang, đi tới, đi lùi (5 khối, không lặp) | 2 sao: cũng là tịnh tiến, chỉ thiếu vòng lặp |
| Đi sai chiều (Tây trước) | 0 sao |

Ý vật lí để giảng: **chuyển động tịnh tiến**. Một vật chuyển động tịnh tiến khi thân nó không xoay; mọi điểm trên vật vạch những đường giống hệt nhau. Đường đi không cần thẳng: cabin vòng đu quay đi theo đường tròn mà luôn thẳng đứng. Xe 2 bánh muốn đổi hướng đi phải quay thân; xe mecanum đổi tỉ lệ tốc độ bốn bánh để đổi hướng hợp lực, còn mômen của bốn lực quanh tâm xe vẫn cân bằng nên thân không quay. Nối sang Toán: tổng các lần đổi hướng đi trong một vòng kín là 360° (4 × 90° hoặc 8 × 45°), giống bài vẽ đa giác.

> Nói với học sinh: nhìn cabin đu quay. Nó đi một vòng tròn lớn mà người ngồi trong không bao giờ bị lộn ngược.

## Điều kiện chấm mới `giuHuong`

Tệp `core/giu-huong.js`. Khác `huongCuoi` (chỉ xét lúc kết thúc), `giuHuong` xét hướng thân xe ở mọi khung hình của lượt chạy, nên xe quay đi rồi quay về vẫn không đạt. Tham số: `saiSo` (độ, mặc định 10), `goc` (không ghi thì so với hướng lúc xuất phát).

## Vị trí xe 4 bánh

Với xe omni và mecanum, vị trí xe dùng để chấm vùng là **điểm giữa bốn bánh** (xe quay tại chỗ quanh điểm này), không phải điểm giữa trục sau như xe 2 bánh. `viTriBatDau` trong tệp bài cũng là điểm này.
