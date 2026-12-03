#!/usr/bin/env python3
# Sân "Lối đi lơ lửng" chuyển từ map GEARS "Loops: Repeat 0b" (challenges_basic/loops-0b.json).
# Bản gốc là 7 viên gạch 25 cm nổi giữa khoảng không; ở đây vẽ lại thành sân phẳng 125 × 125 cm
# có tường: ô gạch là lối đi, ô tối là vực (bài chấm bằng vùng cấm).
# Chạy: python3 scripts/san/tao-san-gears-loops-0b.py
# Kết quả: public/san-robot-ao/san/gears-loops-0b/{world.json, nen.png, thumb.png}
import json, os, random
from PIL import Image, ImageDraw, ImageFont

GOC = os.path.dirname(os.path.abspath(__file__))
SAN = os.path.join(GOC, '../../public/san-robot-ao/san/gears-loops-0b')
CM = 125            # cạnh sân, cm
PX = 5              # điểm ảnh mỗi cm (ảnh 625 px, imageScale 2)
O = 25              # cạnh ô, cm
XUAT_PHAT = (25, 25)
DICH = (25, -25)
LOI_DI = [(25, 25), (0, 25), (-25, 25), (-25, 0), (-25, -25), (0, -25), (25, -25)]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def px(x, y):
    return ((x + CM / 2) * PX, (CM / 2 - y) * PX)

def o(x, y, lui=0):
    a = px(x - O / 2 + lui, y + O / 2 - lui); b = px(x + O / 2 - lui, y - O / 2 + lui)
    return [a[0], a[1], b[0] - 1, b[1] - 1]

def ve():
    random.seed(4)
    im = Image.new('RGB', (CM * PX, CM * PX), (24, 28, 38)); d = ImageDraw.Draw(im)
    # vực: chấm sao mờ
    for _ in range(260):
        x, y = random.randrange(CM * PX), random.randrange(CM * PX)
        c = random.randint(45, 80); d.point((x, y), fill=(c, c, c + 15))
    for (x, y) in LOI_DI:
        dich = (x, y) == DICH
        nen = (120, 205, 130) if dich else (226, 214, 186)
        vien = (60, 140, 72) if dich else (160, 142, 110)
        d.rectangle(o(x, y), fill=vien)
        d.rectangle(o(x, y, 1.2), fill=nen)
        if not dich:  # vân gạch
            d.line([px(x - O / 2 + 1.2, y), px(x + O / 2 - 1.2, y)], fill=(205, 192, 162), width=2)
            d.line([px(x, y + O / 2 - 1.2), px(x, y)], fill=(205, 192, 162), width=2)
            d.line([px(x - O / 4, y), px(x - O / 4, y - O / 2 + 1.2)], fill=(205, 192, 162), width=2)
            d.line([px(x + O / 4, y), px(x + O / 4, y - O / 2 + 1.2)], fill=(205, 192, 162), width=2)
    f = ImageFont.truetype(FONT, 4 * PX)
    d.text(px(DICH[0], DICH[1]), 'ĐÍCH', fill=(20, 80, 30), font=f, anchor='mm')
    # mũi tên hướng xuất phát (lên trên)
    x, y = XUAT_PHAT
    d.polygon([px(x, y + 9), px(x - 4, y + 4), px(x + 4, y + 4)], fill=(200, 60, 50))
    d.text(px(x, y - 7), 'XP', fill=(120, 100, 70), font=ImageFont.truetype(FONT, 3 * PX), anchor='mm')
    return im

def main():
    os.makedirs(SAN, exist_ok=True)
    im = ve()
    im.save(os.path.join(SAN, 'nen.png'))
    im.resize((300, 300), Image.LANCZOS).save(os.path.join(SAN, 'thumb.png'))
    world = {
        "worldName": "custom",
        "tenSan": "Lối đi lơ lửng (GEARS Loops 0b)",
        "moTaSan": "Sân phẳng 125 cm × 125 cm, lưới 5 × 5 ô, mỗi ô 25 cm. Bảy ô gạch nối thành lối đi hình chữ C từ ô xuất phát (trên phải) vòng sang trái, xuống dưới rồi sang phải tới ô đích (dưới phải). Ô tối là vực. Gốc tọa độ (0, 0) ở tâm sân.",
        "options": {
            "imageURL": "san-robot-ao/san/gears-loops-0b/nen.png",
            "groundType": "box", "imageScale": 2, "uScale": 1, "vScale": 1,
            "wall": True, "wallHeight": 7.7, "wallThickness": 4.5, "wallColor": "#3A4A5A",
            "groundFriction": 1, "wallFriction": 0.1, "groundRestitution": 0, "wallRestitution": 0.1,
            "timer": "none", "objects": [], "startPos": "center"
        }
    }
    with open(os.path.join(SAN, 'world.json'), 'w', encoding='utf8') as t:
        json.dump(world, t, ensure_ascii=False, indent=2); t.write('\n')

main()
