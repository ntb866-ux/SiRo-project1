# Sinh sân cho bài "Tiến vào ô xanh" (map Basic 1 của bộ thử thách cơ bản GEARS).
# Chạy: python3 scripts/san/tao-san-gears-basic-1.py
# Kết quả: public/san-robot-ao/san/gears-basic-1/{nen.png, thumb.png, world.json}
#
# Map gốc: worlds/challenges_basic/basic-1.json (sân 100 × 100 cm, robot ở tâm,
# hộp xanh 25 × 25 cm có tâm cách tâm sân 25 cm về phía trước). Ảnh nền gốc nằm ở
# máy chủ ngoài nên vẽ lại ở đây: sân trắng, lưới ô 25 cm canh theo ô đích.
# Quy ước: 10 px/cm, imageScale 1; tọa độ cm, gốc ở tâm sân, y lên trên.
import json
import math
import os
from PIL import Image, ImageDraw, ImageFont

TEN = 'gears-basic-1'
THU_MUC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao', 'san', TEN)
PX = 10
CO = 100
TRANG = (255, 255, 255)
LUOI = (226, 232, 240)
CHU = (150, 158, 170)
CAM = (255, 196, 120)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def px(x, y):
    return ((x + CO / 2) * PX, (CO / 2 - y) * PX)


im = Image.new('RGB', (CO * PX, CO * PX), TRANG)
d = ImageDraw.Draw(im)
# Lưới ô 25 cm: đường kẻ ở ±12,5 và ±37,5 để robot đứng giữa một ô, ô đích là ô ngay phía trên.
for k in (-37.5, -12.5, 12.5, 37.5):
    d.line([px(k, -50), px(k, 50)], fill=LUOI, width=4)
    d.line([px(-50, k), px(50, k)], fill=LUOI, width=4)

# Dấu xuất phát: chữ V cam nhạt dưới tâm quay, mũi chỉ hướng đi (lên trên).
pts = [(-7, -4), (0, 4), (7, -4)]
d.line([px(*p) for p in pts], fill=CAM, width=12, joint='curve')
f = ImageFont.truetype(FONT, 34)
d.text(px(0, -18), 'XUẤT PHÁT', fill=CHU, font=f, anchor='mm')

os.makedirs(THU_MUC, exist_ok=True)
im.save(os.path.join(THU_MUC, 'nen.png'), optimize=True)
im.resize((200, 200), Image.LANCZOS).save(os.path.join(THU_MUC, 'thumb.png'), optimize=True)
world = {
    'worldName': 'custom',
    'tenSan': 'Sân 100 × 100 cm',
    'moTaSan': 'Sân trắng 100 cm × 100 cm, lưới ô 25 cm, robot xuất phát ở tâm sân. Dựng lại từ map Basic 1 trong bộ thử thách cơ bản của GEARS.',
    'options': {
        'imageURL': 'san-robot-ao/san/' + TEN + '/nen.png',
        'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
        'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
        'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
        'timer': 'none', 'objects': [], 'startPos': 'center'
    }
}
with open(os.path.join(THU_MUC, 'world.json'), 'w', encoding='utf-8') as fo:
    json.dump(world, fo, ensure_ascii=False, indent=2)
    fo.write('\n')
print('Đã ghi', THU_MUC)
