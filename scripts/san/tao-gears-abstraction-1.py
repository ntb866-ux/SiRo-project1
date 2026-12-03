#!/usr/bin/env python3
"""Sinh sân và vật thể cho bài GEARS "Abstraction: Dungeon 1" (hầm ngục treo, ô sàn sập).

Nguồn: public/worlds/challenges_basic/abstraction-1.json (bộ thử thách cơ bản của GEARS, GPL v3).
Đổi so với bản gốc:
  * Phóng to 1,2 lần: ô 25 cm thành ô 30 cm, cho xe mBot (dài ~20 cm, rộng ~17 cm) đủ chỗ quay.
  * Như GEARS, mặt sân chỉ là một ô (ảnh 300 px → ô xuất phát 30 × 30 cm ở gốc), các ô khác là
    vật thể hộp; ra khỏi ô là rơi. Không dùng "groundType": "none" vì vật thể (mô hình .glb) nạp
    sau robot, robot rơi trước khi có ô sàn. Khung nhìn đặt bằng trường "khungNhin" của bài.
  * Ảnh ô sàn ở máy chủ files.aposteriori.com.sg nên tự vẽ ảnh đá lát trong repo.
  * Hộp xanh (đích) và ô sàn nứt chuyển sang tệp bài; hộp kích hoạt ẩn của GEARS thành vùng.

Chạy: python3 scripts/san/tao-gears-abstraction-1.py
Ghi: public/san-robot-ao/san/gears-abstraction-1/{world.json,o-da.png,o-nut.png,thumb.png}
     và cập nhật "vatThe" trong thu-thach/08-thu-thach-co-ban/abstraction-1-ham-nguc-bo-chi-tiet-thua.json
"""
import json
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

GOC = os.path.join(os.path.dirname(__file__), '../../public')
NGUON = os.path.join(GOC, 'worlds/challenges_basic/abstraction-1.json')
SAN = os.path.join(GOC, 'san-robot-ao/san/gears-abstraction-1')
BAI = os.path.join(GOC, 'san-robot-ao/thu-thach/08-thu-thach-co-ban/abstraction-1-ham-nguc-bo-chi-tiet-thua.json')
URL_SAN = 'san-robot-ao/san/gears-abstraction-1/'

TI_LE = 1.2
DOI_Y = 0.0


def doi(p):
    return [round(p[0] * TI_LE, 2), round(p[1] * TI_LE + DOI_Y, 2), p[2]]


# ---------------------------------------------------------------------------
# Ảnh ô sàn: đá lát 2 × 2 phiến, mạch vữa tối; bản nứt có vết nứt lan từ giữa
# ---------------------------------------------------------------------------
def ve_o(nut, hat):
    rnd = random.Random(hat)
    n = 300
    im = Image.new('RGB', (n, n), (92, 84, 76))
    px = im.load()
    for y in range(n):
        for x in range(n):
            v = rnd.randint(-10, 10)
            r, g, b = px[x, y]
            px[x, y] = (r + v, g + v, b + v)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    d = ImageDraw.Draw(im)
    # Bốn phiến đá, mỗi phiến một sắc hơi khác
    for i in range(2):
        for j in range(2):
            x0, y0 = i * 150 + 6, j * 150 + 6
            sac = rnd.randint(-14, 14)
            phien = Image.new('RGB', (138, 138), (128 + sac, 120 + sac, 108 + sac))
            pp = phien.load()
            for y in range(138):
                for x in range(138):
                    v = rnd.randint(-12, 12)
                    r, g, b = pp[x, y]
                    pp[x, y] = (r + v, g + v, b + v)
            phien = phien.filter(ImageFilter.GaussianBlur(0.8))
            mat = Image.new('L', (138, 138), 0)
            ImageDraw.Draw(mat).rounded_rectangle([0, 0, 137, 137], radius=10, fill=255)
            im.paste(phien, (x0, y0), mat)
            # Viền sáng phía trên trái, tối phía dưới phải: phiến đá nổi lên
            d.line([(x0 + 8, y0 + 2), (x0 + 130, y0 + 2)], fill=(160, 152, 140), width=2)
            d.line([(x0 + 2, y0 + 8), (x0 + 2, y0 + 130)], fill=(150, 142, 130), width=2)
            d.line([(x0 + 8, y0 + 135), (x0 + 130, y0 + 135)], fill=(70, 64, 58), width=2)
            d.line([(x0 + 135, y0 + 8), (x0 + 135, y0 + 130)], fill=(70, 64, 58), width=2)
    # Viền ngoài tối để thấy rõ mép ô khi nhìn từ trên xuống
    d.rectangle([0, 0, n - 1, n - 1], outline=(40, 36, 32), width=3)
    if nut:
        tam = (150 + rnd.randint(-10, 10), 150 + rnd.randint(-10, 10))
        for k in range(7):
            goc = k * 2 * math.pi / 7 + rnd.uniform(-0.3, 0.3)
            x, y = tam
            dai = rnd.randint(70, 140)
            diem = [(x, y)]
            for _ in range(dai // 12):
                goc += rnd.uniform(-0.5, 0.5)
                x += 12 * math.cos(goc)
                y += 12 * math.sin(goc)
                diem.append((x, y))
            d.line(diem, fill=(28, 24, 22), width=4)
            d.line([(a + 1, b + 1) for a, b in diem], fill=(150, 140, 126), width=1)
        d.ellipse([tam[0] - 14, tam[1] - 14, tam[0] + 14, tam[1] + 14], fill=(30, 26, 24))
    return im


def ve_thumb(o_tren):
    """Ảnh nhỏ 200 × 200: sơ đồ hầm ngục nhìn từ trên xuống (mỗi ô 30 cm = 20 px)."""
    im = Image.new('RGB', (200, 200), (24, 22, 30))
    d = ImageDraw.Draw(im)

    def o(x, y, mau):
        px, py = 100 + x / 1.5, 100 - (y - 60) / 1.5
        d.rectangle([px - 10, py - 10, px + 9, py + 9], fill=mau, outline=(40, 36, 32))

    for x, y in o_tren:
        o(x, y, (128, 120, 108))
    o(-30, 60, (150, 90, 70))
    o(-60, 90, (60, 190, 90))
    o(0, 0, (90, 140, 220))
    return im


def main():
    os.makedirs(SAN, exist_ok=True)
    ve_o(False, 7).save(os.path.join(SAN, 'o-da.png'))
    ve_o(True, 11).save(os.path.join(SAN, 'o-nut.png'))

    goc = json.load(open(NGUON, encoding='utf-8'))
    vat = goc['options']['objects']

    o_san = []      # ô sàn thường (vật thể của sân)
    trang_tri = []  # cổng, tường kim loại, quái vật, đèn vàng (vật thể của sân)
    o_nut = None
    dich = None
    for i, v in enumerate(vat):
        v = json.loads(json.dumps(v))
        if v['type'] == 'box' and v['position'][2] == -5:
            v['position'] = doi(v['position'])
            v['size'] = [30, 30, 10]
            v['imageURL'] = URL_SAN + ('o-nut.png' if i == 0 else 'o-da.png')
            v['color'] = '#8A8070'
            if i == 0:
                o_nut = v
            else:
                o_san.append(v)
        elif i == 1:
            # Hộp xanh trong suốt: đích
            v['position'] = doi(v['position'])
            v['size'] = [30, 30, 25]
            v['color'] = '22c55e70'
            dich = v
        elif i == 19:
            # Hộp ẩn kích hoạt sập sàn: thay bằng vùng "oNut" trong tệp bài
            continue
        else:
            v['position'] = doi(v['position'])
            if v['type'] == 'box':
                v['size'] = [round(v['size'][0] * TI_LE, 2), v['size'][1], v['size'][2]]
            if v['type'] == 'cylinder':
                v['size'] = [30, 30, 25]
            for k in v.get('animationKeys') or []:
                k['position'] = doi(k['position'])
            trang_tri.append(v)

    world = {
        'worldName': 'custom',
        'tenSan': 'Hầm ngục treo',
        'tenSanEn': 'Floating dungeon',
        'moTaSan': 'Các ô sàn đá 30 × 30 cm treo giữa khoảng tối, không có tường bao. Đi ra ngoài ô sàn là robot rơi. Gốc tọa độ (0, 0) ở tâm ô xuất phát.',
        'nguon': 'Phỏng theo bài "Abstraction: Dungeon 1" trong bộ Challenges Basic của GEARS (GPL v3), phóng to 1,2 lần, ảnh sàn vẽ lại.',
        'options': {
            'imageURL': URL_SAN + 'o-da.png',
            'groundType': 'box',
            'imageScale': 1,
            'uScale': 1,
            'vScale': 1,
            'wall': False,
            'groundFriction': 1,
            'groundRestitution': 0,
            'timer': 'none',
            'restartAnimationOnRun': True,
            'objects': o_san + trang_tri,
            'startPos': 'center',
        },
    }
    with open(os.path.join(SAN, 'world.json'), 'w', encoding='utf-8') as f:
        json.dump(world, f, ensure_ascii=False, indent=2)
        f.write('\n')

    ve_thumb([tuple(v['position'][:2]) for v in o_san]).save(os.path.join(SAN, 'thumb.png'))

    if os.path.exists(BAI):
        bai = json.load(open(BAI, encoding='utf-8'))
        bai['vatThe'] = [o_nut, dich]
        with open(BAI, 'w', encoding='utf-8') as f:
            json.dump(bai, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print('Ô sàn:', [tuple(v['position'][:2]) for v in o_san])
    print('Ô nứt:', o_nut['position'], ' Đích:', dich['position'])


if __name__ == '__main__':
    main()
