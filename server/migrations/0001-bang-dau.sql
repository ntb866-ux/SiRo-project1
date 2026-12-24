-- Thời gian là mili giây từ 1970. Mã số (id) là chuỗi ngẫu nhiên.
CREATE TABLE lop (
  id TEXT PRIMARY KEY,
  ma TEXT NOT NULL UNIQUE,          -- mã lớp học sinh gõ để vào
  ten TEXT NOT NULL,
  khoa_ten TEXT NOT NULL UNIQUE,    -- tên viết thường, bỏ dấu cách và dấu chấm
  mo_cua INTEGER NOT NULL DEFAULT 1,-- 0: không nhận thêm em mới, em cũ vẫn vào được
  tao_luc INTEGER NOT NULL
);

CREATE TABLE hoc_sinh (
  id TEXT PRIMARY KEY,
  lop TEXT NOT NULL REFERENCES lop(id),
  biet_danh TEXT NOT NULL,
  khoa_ten TEXT NOT NULL,
  pin TEXT NOT NULL,                -- HMAC của mã PIN, không lưu PIN gốc
  tao_luc INTEGER NOT NULL
);
CREATE UNIQUE INDEX hoc_sinh_ten ON hoc_sinh (lop, khoa_ten);

CREATE TABLE bai_lam (
  hoc_sinh TEXT NOT NULL REFERENCES hoc_sinh(id),
  bai TEXT NOT NULL,                -- mã bài, vd. 01-di-chuyen/02-re-toi-o-dich
  ban_ghi TEXT NOT NULL,            -- tiến độ (JSON): sao, số lần chạy, câu hỏi…
  ma TEXT NOT NULL,                 -- chương trình khối (XML)
  xe TEXT NOT NULL,                 -- xe em đã lắp ở bài này (JSON), trống nếu dùng robot mẫu
  cap_nhat INTEGER NOT NULL,
  PRIMARY KEY (hoc_sinh, bai)
) WITHOUT ROWID;

CREATE TABLE phien (
  khoa TEXT PRIMARY KEY,            -- SHA-256 của mã phiên, không lưu mã phiên gốc
  hoc_sinh TEXT,                    -- trống: phiên của giáo viên
  het_han INTEGER NOT NULL
) WITHOUT ROWID;
CREATE INDEX phien_hoc_sinh ON phien (hoc_sinh);

-- Đếm số lần nhập sai, để không ai dò được mã PIN và mật khẩu
CREATE TABLE thu_sai (
  khoa TEXT PRIMARY KEY,
  so_lan INTEGER NOT NULL,
  den INTEGER NOT NULL
) WITHOUT ROWID;
