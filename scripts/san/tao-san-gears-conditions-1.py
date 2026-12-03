# Sinh sân "gears-conditions-1" cho bài Conditions 1 (chuyển từ thử thách Condition: Color 1 của GEARS).
# Chạy: python3 scripts/san/tao-san-gears-conditions-1.py
# Kết quả: public/san-robot-ao/san/gears-conditions-1/{nen.png, thumb.png, world.json}
#
# Sân 100 × 100 cm như bản gốc, ảnh 1000 × 1000 px (10 px/cm, imageScale 1).
# Ảnh nền GEARS gốc nằm ở máy chủ ngoài nên vẽ lại: nền trắng, lưới 25 cm,
# hai khung nét đứt đánh dấu hai chỗ ô đích có thể xuất hiện.
# Mọi nét trang trí có kênh đỏ cao để cảm biến màu coi như nền trắng.
import json
import os
from PIL import Image, ImageDraw, ImageFont

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao', 'san', 'gears-conditions-1')
PX = 10
CO = 100
TRANG = (255, 255, 255)
LUOI = (232, 236, 242)
KHUNG = (196, 204, 214)
CHU = (150, 158, 170)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def px(x, y):
    return ((x + CO / 2) * PX, (CO / 2 - y) * PX)


def khung_dut(d, x, y, canh, mau, day=5, net=30, ho=20):
    x0, y1 = x - canh / 2, y - canh / 2
    x1, y0 = x + canh / 2, y + canh / 2
    canhs = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    for (ax, ay), (bx, by) in canhs:
        (pax, pay), (pbx, pby) = px(ax, ay), px(bx, by)
        dai = ((pbx - pax) ** 2 + (pby - pay) ** 2) ** 0.5
        t = 0
        while t < dai:
            t2 = min(t + net, dai)
            d.line([(pax + (pbx - pax) * t / dai, pay + (pby - pay) * t / dai),
                    (pax + (pbx - pax) * t2 / dai, pay + (pby - pay) * t2 / dai)], fill=mau, width=day)
            t = t2 + ho


def main():
    os.makedirs(GOC, exist_ok=True)
    im = Image.new('RGB', (CO * PX, CO * PX), TRANG)
    d = ImageDraw.Draw(im)
    for k in range(-50, 51, 25):
        d.line([px(k, -50), px(k, 50)], fill=LUOI, width=3)
        d.line([px(-50, k), px(50, k)], fill=LUOI, width=3)
    # Hai chỗ ô đích có thể xuất hiện: phía trước (0, 25) và bên phải (25, 0)
    f = ImageFont.truetype(FONT, 44)
    for (x, y, s) in [(0, 25, '?'), (25, 0, '?')]:
        khung_dut(d, x, y, 25, KHUNG)
        d.text(px(x, y), s, fill=CHU, font=f, anchor='mm')
    im.save(os.path.join(GOC, 'nen.png'), optimize=True)
    im.resize((200, 200), Image.LANCZOS).save(os.path.join(GOC, 'thumb.png'), optimize=True)

    world = {
        'worldName': 'custom',
        'tenSan': 'Sân rẽ theo màu (GEARS Conditions 1)',
        'moTaSan': 'Sân trắng 100 × 100 cm, lưới 25 cm. Ô đích hiện ở phía trước hoặc bên phải chỗ xuất phát; ô xanh dưới xe cho biết đích ở đâu.',
        'options': {
            'imageURL': 'san-robot-ao/san/gears-conditions-1/nen.png',
            'groundType': 'box',
            'imageScale': 1,
            'uScale': 1,
            'vScale': 1,
            'wall': True,
            'wallHeight': 7.7,
            'wallThickness': 4.5,
            'wallColor': '#3A4A5A',
            'groundFriction': 1,
            'wallFriction': 0.1,
            'groundRestitution': 0,
            'wallRestitution': 0.1,
            'timer': 'none',
            'objects': [],
            'startPos': 'center',
        },
    }
    with open(os.path.join(GOC, 'world.json'), 'w', encoding='utf-8') as t:
        json.dump(world, t, ensure_ascii=False, indent=2)
        t.write('\n')


if __name__ == '__main__':
    main()
