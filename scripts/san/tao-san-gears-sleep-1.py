# Sinh ảnh nền sân gears-sleep-1 (175 × 175 cm, lưới 7 × 7 ô 25 cm, ô xuất phát ở tâm).
# Chạy: python3 scripts/san/tao-san-gears-sleep-1.py
# Bố cục ô lấy theo map "Basic: Sleep 1" của GEARS (challenges_basic/sleep-1.json):
# robot xuất phát ở tâm, các ô cần dừng ở (0, 25), (0, 50), (25, 50), (50, 50) cm.
from PIL import Image, ImageDraw
import os

PX = 5                      # điểm ảnh mỗi cm (ảnh 875 px, imageScale 2 → 175 cm)
CM = 175
N = CM * PX
O = 25 * PX                 # một ô
nen = Image.new('RGB', (N, N), (236, 240, 244))
d = ImageDraw.Draw(nen)
# lưới: đường ô tại ±12,5; ±37,5; ±62,5 cm tính từ tâm
for i in range(8):
    p = round(i * O)
    p = min(p, N - 1)
    d.line([(p, 0), (p, N)], fill=(176, 186, 198), width=2)
    d.line([(0, p), (N, p)], fill=(176, 186, 198), width=2)
def o(x, y):  # tâm ô (cm, y lên trên) -> hình chữ nhật điểm ảnh
    cx, cy = (CM / 2 + x) * PX, (CM / 2 - y) * PX
    return [cx - O / 2 + 3, cy - O / 2 + 3, cx + O / 2 - 3, cy + O / 2 - 3]
# ô xuất phát: viền xám đậm, mũi tên chỉ lên
d.rectangle(o(0, 0), outline=(90, 100, 115), width=4)
cx, cy = CM / 2 * PX, CM / 2 * PX
d.polygon([(cx, cy - 30), (cx - 18, cy + 5), (cx + 18, cy + 5)], fill=(150, 160, 175))
d.rectangle([cx - 6, cy + 5, cx + 6, cy + 30], fill=(150, 160, 175))
# vệt đường gợi ý nối các ô (nét đứt mờ)
diem = [(0, 0), (0, 25), (0, 50), (25, 50), (50, 50)]
for (x1, y1), (x2, y2) in zip(diem, diem[1:]):
    a = ((CM / 2 + x1) * PX, (CM / 2 - y1) * PX)
    b = ((CM / 2 + x2) * PX, (CM / 2 - y2) * PX)
    for k in range(0, 25, 2):
        t1, t2 = k / 25, min((k + 1) / 25, 1)
        d.line([(a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1),
                (a[0] + (b[0] - a[0]) * t2, a[1] + (b[1] - a[1]) * t2)], fill=(200, 208, 218), width=4)
thu_muc = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao', 'san', 'gears-sleep-1')
os.makedirs(thu_muc, exist_ok=True)
nen.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
nen.resize((200, 200)).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
print('ok', N)
