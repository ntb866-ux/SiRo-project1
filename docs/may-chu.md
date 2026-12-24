# Máy chủ: lớp học, tiến độ và bài làm

Web vẫn là trang tĩnh trên GitHub Pages. Máy chủ (thư mục `server/`) chỉ giữ lớp, tiến độ, chương trình và xe của học sinh. Cùng một mã nguồn chạy được ở hai nơi:

| | Lúc đầu, miễn phí | Sau này, trên N100 |
|---|---|---|
| Chạy bằng | Cloudflare Workers | Node trong Docker |
| Dữ liệu | D1 (SQLite của Cloudflare) | một tệp SQLite |
| Tệp riêng | `src/worker.js`, `src/csdl-d1.js` | `src/may-chu-node.js`, `src/csdl-sqlite.js` |

Phần xử lí chung nằm ở `src/ung-dung.js`. Khi `DIA_CHI` trong `public/san-robot-ao/core/may-chu.js` còn trống, web chạy như chưa có máy chủ.

## Dùng thế nào

**Giáo viên:** cuối trang chọn bài, bấm **Giáo viên: tổng hợp kết quả lớp**, đăng nhập bằng mật khẩu máy chủ, tạo lớp rồi gửi học sinh liên kết vào lớp. **Xem kết quả** đưa cả lớp vào bảng; bấm tên một em, bấm **Mở bài làm** để chạy chính chương trình và chiếc xe của em đó. Em quên PIN thì bấm **Đặt lại mã PIN**.

**Học sinh:** ghi mã lớp, biệt danh, mã PIN tự đặt (4 đến 6 số). Từ đó bài tự lưu, sang máy khác vào lại là làm tiếp. Dùng máy chung thì xong giờ bấm **Rời máy này**.

Bài luôn ghi vào trình duyệt trước. Mất mạng hoặc máy chủ hết lượt thì bài nằm trong hàng chờ trên máy đó, lần sau mở web sẽ gửi tiếp.

Có mã PIN vì chỉ dùng biệt danh thì bạn cùng lớp gõ tên nhau là vào được bài của nhau.

## Đưa lên Cloudflare

Làm một lần:

1. Tạo tài khoản Cloudflare, bật xác thực hai lớp. Mở mục **Workers & Pages** một lần để Cloudflare cấp địa chỉ dạng `<tên>.workers.dev`.
2. Tạo API token từ mẫu **Edit Cloudflare Workers**. Xem trong danh sách quyền có **D1: Edit** chưa, chưa có thì thêm. Chỉ cấp cho tài khoản này.
3. Trong repo trên GitHub: **Settings → Secrets and variables → Actions**, thêm bốn secret:

   | Tên | Giá trị |
   |---|---|
   | `CLOUDFLARE_API_TOKEN` | token ở bước 2 |
   | `CLOUDFLARE_ACCOUNT_ID` | Account ID trên bảng điều khiển Cloudflare |
   | `MAT_KHAU_GIAO_VIEN` | mật khẩu giáo viên, ít nhất 12 kí tự |
   | `KHOA_BI_MAT` | chuỗi ngẫu nhiên ít nhất 32 kí tự, vd. kết quả của `openssl rand -hex 32` |

   **Cất `KHOA_BI_MAT` vào nơi giữ mật khẩu của bạn.** GitHub và Cloudflare không cho xem lại. Mất nó thì mọi mã PIN đều phải đặt lại.
4. Vào **Actions → Máy chủ → Run workflow**. Lần chạy tạo cơ sở dữ liệu, tạo bảng, đưa mã lên. Địa chỉ máy chủ in ở cuối bước "Đưa lên Cloudflare".
5. Mở `<địa chỉ>/api/khoe`, thấy `{"khoe":true}` là chạy. Thử cả bằng mạng của trường. Rồi ghi địa chỉ đó vào `DIA_CHI` trong `core/may-chu.js`.

Từ đó, đổi mã trong `server/` rồi gộp vào `master` là tự đưa lên.

Giới hạn miễn phí: [Workers](https://developers.cloudflare.com/workers/platform/pricing/), [D1](https://developers.cloudflare.com/d1/platform/pricing/). Hết lượt trong ngày thì D1 báo lỗi tới 0 giờ UTC (7 giờ sáng Việt Nam), dữ liệu không mất.

## Có tên miền riêng

Thêm nguồn mới vào `NGUON_CHO_PHEP` trong `wrangler.jsonc`, ví dụ `https://ntb866-ux.github.io,https://robot.tenban.com`. Gắn `api.tenban.com` cho Worker (Workers → san-robot-ao → Domains) và đổi `DIA_CHI` sang địa chỉ đó. Dùng địa chỉ riêng thì chuyển máy chủ sau này không phải sửa web.

## Chuyển về N100

Chọn lúc không có lớp học. Bài học sinh làm trong lúc chuyển nằm chờ trên máy các em rồi tự gửi.

1. Trên N100: `git clone` repo, vào `server/`, tạo tệp `.env` (không đưa lên git):

   ```
   MAT_KHAU_GIAO_VIEN=...
   KHOA_BI_MAT=...            # đúng chuỗi đã dùng ở Cloudflare
   NGUON_CHO_PHEP=https://robot.tenban.com
   TUNNEL_TOKEN=...           # Cloudflare Zero Trust → Networks → Tunnels
   ```

2. Ngừng nhận ghi ở bản cũ: gỡ `api.tenban.com` khỏi Worker (hoặc tắt địa chỉ workers.dev).
3. Xuất dữ liệu (máy nào có Node và đã `npx wrangler login`): `npx wrangler d1 export san-robot-ao --remote --output du-lieu.sql`, rồi chép tệp sang `server/` trên N100.
4. Nhập và chạy:

   ```bash
   docker compose build
   docker compose run --rm -v ./du-lieu.sql:/tmp/du-lieu.sql:ro --no-deps may-chu node src/nhap-du-lieu.js /tmp/du-lieu.sql /du-lieu
   docker compose up -d
   ```

5. Trong Tunnel, trỏ `api.tenban.com` tới `http://may-chu:8787`. Mở `/api/khoe` để kiểm tra, xong thì xóa `du-lieu.sql`.
6. Xóa secret `CLOUDFLARE_API_TOKEN` trên GitHub để bản Cloudflare ngừng cập nhật.

Mỗi ngày máy chủ tự sao lưu vào `/du-lieu/sao-luu`, giữ 14 bản. Các bản này nằm cùng ổ với dữ liệu, nên cần chép định kì sang nơi khác: `docker compose cp may-chu:/du-lieu/sao-luu ./sao-luu`.

## Dữ liệu của học sinh

- Chỉ lưu biệt danh, không có họ tên, email hay ngày sinh. Mã PIN lưu dạng HMAC, mã phiên lưu dạng băm. Địa chỉ mạng lưu dạng HMAC, chỉ khi có người nhập sai mã, để chặn dò.
- Giáo viên xóa được từng em hoặc cả lớp, bài làm mất theo.
- Tiến độ do máy học sinh gửi lên nên vẫn có thể bị sửa: để theo dõi, không để chấm điểm.
- Repo công khai: đừng đưa mật khẩu, tệp `.env`, tệp xuất dữ liệu hay bản sao lưu vào git.

## Đường dẫn

Mọi đường dẫn nằm dưới `/api`, trao đổi JSON, lỗi có dạng `{"loi":"mã-lỗi"}`. Phiên gửi ở tiêu đề `Authorization: Bearer …`.

| | |
|---|---|
| `GET /khoe` | máy chủ và cơ sở dữ liệu có chạy không |
| `POST /vao-lop` | `{ma, bietDanh, pin, taoMoi}` → phiên của học sinh |
| `GET /em/bai?tu=&sau=` | bài đã đổi từ mốc đó, 20 bài mỗi trang |
| `POST /em/bai` | `{bai: [{id, banGhi, ma, xe}]}`, tối đa 10 bài; tiến độ gộp giữ kết quả tốt nhất, chương trình lấy bản gửi sau |
| `POST /roi` | bỏ phiên đang dùng |
| `POST /gv/vao` | `{matKhau}` → phiên của giáo viên, 7 ngày |
| `GET, POST /gv/lop` | danh sách lớp, tạo lớp `{ten}` |
| `GET, POST, DELETE /gv/lop/<id>` | kết quả cả lớp, đóng mở lớp `{moCua}`, xóa lớp |
| `GET /gv/em/<id>/bai?bai=` | một bài làm, kèm chương trình và xe |
| `POST /gv/em/<id>/pin`, `DELETE /gv/em/<id>` | đặt PIN mới, xóa em |

Đổi cấu trúc bảng thì thêm tệp mới vào `server/migrations/`, không sửa tệp cũ.

## Kiểm tra

```bash
cd server && npm run kiem-tra                      # máy chủ, bản Node
node scripts/may-chu/kiem-tra-trinh-duyet.js       # cả vòng, bằng trình duyệt
```

Thử bản Cloudflare trên máy mình: xem đầu tệp `server/kiem-tra/api.test.js`. Thử web với máy chủ trên máy mình: mở web ở localhost, đặt `localStorage['sanRobotAo.mayChu'] = 'http://localhost:8787'`.
