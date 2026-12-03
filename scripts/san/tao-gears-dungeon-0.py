# Sinh sân + bài + code mẫu "Hầm ngục 0" chuyển từ map Basic: Dungeon 0 của GearsBot
# (public/worlds/challenges_basic/dungeon-0.json), chặng 08-thu-thach-co-ban.
# Chạy: python3 scripts/san/tao-gears-dungeon-0.py
# Kết quả: san/gears-dungeon-0/{world.json, nen.png, vuc.png, thumb.png},
#          thu-thach/08-thu-thach-co-ban/dungeon-0-ham-nguc-dau-tien.json,
#          code-mau/08-thu-thach-co-ban/dungeon-0-ham-nguc-dau-tien.json
#
# Map gốc: các tấm sàn 25 × 25 cm treo lơ lửng, không có sàn chung, xe đi lệch là rơi xuống vực.
# Giữ đúng hình đường đi của GEARS (ô xuất phát, 2 ô lên, 2 ô sang trái, 1 ô xuống tới đích),
# chỉ dời cả map sang để đường đi nằm giữa khung nhìn. Ảnh nền gốc nằm ở máy chủ ngoài nên vẽ lại
# bằng PIL: mặt đá cho tấm sàn, dung nham cho đáy vực.
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng. Ô (c, r) tâm (25c, 25r).
import json, os, random
from PIL import Image, ImageDraw, ImageFilter

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
SAN = 'gears-dungeon-0'
BAI = '08-thu-thach-co-ban/dungeon-0-ham-nguc-dau-tien'
O = 25                                   # cạnh tấm sàn (cm)
# Đường đi theo thứ tự: xuất phát → đích (ô GEARS gốc (0,0),(0,1),(0,2),(-1,2),(-2,2),(-2,1) dời (+1,-1))
DUONG = [(1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)]
BD, DICH = DUONG[0], DUONG[-1]
DAY_VUC = -60                            # mặt đáy vực (cm)


def tam(c):
    return (O * c[0], O * c[1])


def ve_da(duong_dan, hat):
    """Tấm đá 250 px (10 px/cm): mặt đá xám ấm, viền mòn, vài vết nứt."""
    rnd = random.Random(hat)
    W = 250
    im = Image.new('RGB', (W, W), (118, 110, 100))
    px = im.load()
    for y in range(W):
        for x in range(W):
            n = rnd.randint(-10, 10)
            px[x, y] = (118 + n, 110 + n, 100 + n)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    d = ImageDraw.Draw(im)
    for _ in range(14):                  # đốm loang
        x, y, r = rnd.randint(0, W), rnd.randint(0, W), rnd.randint(8, 30)
        g = rnd.randint(-14, 10)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(118 + g, 110 + g, 100 + g))
    im = im.filter(ImageFilter.GaussianBlur(4))
    d = ImageDraw.Draw(im)
    for _ in range(3):                   # vết nứt
        x, y = rnd.randint(40, 210), rnd.randint(40, 210)
        pts = [(x, y)]
        for _ in range(5):
            x += rnd.randint(-22, 22); y += rnd.randint(-22, 22)
            pts.append((x, y))
        d.line(pts, fill=(78, 72, 66), width=2)
    # viền: mép sáng ở trên-trái, tối ở dưới-phải, khung đen mảnh để thấy rõ mép vực
    d.rectangle([0, 0, W - 1, W - 1], outline=(40, 36, 32), width=4)
    d.line([(4, 4), (W - 5, 4)], fill=(160, 152, 140), width=3)
    d.line([(4, 4), (4, W - 5)], fill=(160, 152, 140), width=3)
    d.line([(4, W - 5), (W - 5, W - 5)], fill=(70, 64, 58), width=3)
    d.line([(W - 5, 4), (W - 5, W - 5)], fill=(70, 64, 58), width=3)
    im.save(duong_dan)


def ve_vuc(duong_dan):
    """Đáy vực 600 px cho 300 cm: dung nham đỏ cam sẫm."""
    rnd = random.Random(7)
    W = 600
    im = Image.new('RGB', (W, W), (70, 14, 6))
    d = ImageDraw.Draw(im)
    for _ in range(220):
        x, y, r = rnd.randint(0, W), rnd.randint(0, W), rnd.randint(6, 34)
        c = rnd.choice([(120, 26, 8), (160, 50, 10), (95, 18, 6), (200, 80, 16)])
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    im = im.filter(ImageFilter.GaussianBlur(7))
    im.save(duong_dan)


def ve_thumb(duong_dan):
    W, k = 200, 1.6                      # 1.6 px/cm, khung 125 cm
    im = Image.new('RGB', (W, W), (90, 20, 8))
    d = ImageDraw.Draw(im)
    def hop(c, fill):
        x, y = tam(c)
        x0, y0 = W / 2 + (x - O / 2) * k, W / 2 - (y + O / 2) * k
        d.rectangle([x0 + 1, y0 + 1, x0 + O * k - 2, y0 + O * k - 2], fill=fill, outline=(40, 36, 32))
    for c in DUONG:
        hop(c, (122, 114, 104))
    hop(DICH, (60, 190, 90))
    x, y = tam(BD)
    cx, cy = W / 2 + x * k, W / 2 - y * k
    d.polygon([(cx, cy - 12), (cx - 8, cy + 8), (cx + 8, cy + 8)], fill=(30, 110, 220))
    im.save(duong_dan)


def tam_san(c, i):
    x, y = tam(c)
    return {
        'type': 'box', 'position': [x, y, -5], 'size': [O, O, 10],
        'color': '#7A7064', 'imageType': 'top',
        'imageURL': 'san-robot-ao/san/%s/nen.png' % SAN,
        'physicsOptions': {'friction': 1}, 'castShadows': False, 'receiveShadows': True,
    }


def world():
    objs = [tam_san(c, i) for i, c in enumerate(DUONG)]
    objs.append({                        # đáy vực: xe rơi xuống nằm trên dung nham, thấy rõ từ trên
        'type': 'box', 'position': [0, 0, DAY_VUC - 2], 'size': [300, 300, 4],
        'color': '#5A1006', 'imageType': 'top',
        'imageURL': 'san-robot-ao/san/%s/vuc.png' % SAN,
        'physicsOptions': {'friction': 1}, 'castShadows': False, 'receiveShadows': False,
    })
    return {
        'worldName': 'custom',
        'tenSan': 'Hầm ngục 0 (GEARS)',
        'moTaSan': 'Sáu tấm đá 25 cm × 25 cm treo trên vực dung nham, không có sàn chung và không có tường. '
                   'Robot đi lệch khỏi tấm đá là rơi. Chuyển từ map "Basic: Dungeon 0" của GearsBot.',
        'options': {
            'imageURL': '', 'groundType': 'none', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': False, 'groundFriction': 1, 'groundRestitution': 0, 'timer': 'none',
            'objects': objs, 'startPos': 'center',
        },
    }


def bai():
    # Vùng vực (ẩn) để báo rõ "robot rơi xuống vực" thay vì chỉ "không tới đích".
    # Đường đi chiếm 6 trong 9 ô của khung 3 × 3; vực = 3 ô còn lại + dải bao quanh khung.
    vung = {
        'dich': {'ten': 'cửa ra (ô xanh)', 'tenEn': 'exit (green tile)', 'x': tam(DICH)[0], 'y': tam(DICH)[1],
                 'rong': O, 'dai': O, 'mau': 'xanh'},
        'vucGiua': {'ten': 'vực', 'tenEn': 'chasm', 'x': -12.5, 'y': -25, 'rong': 50, 'dai': 25, 'an': True},
        'vucGiua2': {'ten': 'vực', 'tenEn': 'chasm', 'x': 0, 'y': 0, 'rong': 25, 'dai': 25, 'an': True},
        'vucTrai': {'ten': 'vực', 'tenEn': 'chasm', 'x': -87.5, 'y': 0, 'rong': 100, 'dai': 275, 'an': True},
        'vucPhai': {'ten': 'vực', 'tenEn': 'chasm', 'x': 87.5, 'y': 0, 'rong': 100, 'dai': 275, 'an': True},
        'vucTren': {'ten': 'vực', 'tenEn': 'chasm', 'x': 0, 'y': 87.5, 'rong': 75, 'dai': 100, 'an': True},
        'vucDuoi': {'ten': 'vực', 'tenEn': 'chasm', 'x': 0, 'y': -87.5, 'rong': 75, 'dai': 100, 'an': True},
    }
    khong_roi = [{'loai': 'khongVaoVung', 'vung': [v for v in vung if v.startswith('vuc')],
                  'moTa': 'Không rơi xuống vực'}]
    return {
        'tieuDe': 'Hầm ngục đầu tiên',
        'tieuDeEn': 'The first dungeon',
        'thuTu': 40,  # vị trí trong chặng (không có mục lục chung)
        'san': SAN,
        'robot': 'co-ban',
        'cheDo': 'co-ban',
        'viTriBatDau': {'x': tam(BD)[0], 'y': tam(BD)[1], 'goc': 0},
        'vung': vung,
        'deBai': 'Robot đứng trên một **tấm đá** trong hầm ngục, mặt hướng lên trên. Các tấm đá rộng **25 cm** '
                 'treo lơ lửng trên vực dung nham, không có tường chắn: đi lệch là rơi.\n\n'
                 'Hãy đưa robot đi theo các tấm đá tới **cửa ra** (ô xanh) và **dừng trong đó**.',
        'nguyenLi': 'Muốn tới đích an toàn, robot phải đi **đúng quãng đường** và **quay đúng góc**. '
                    'Quãng đường robot đi bằng số vòng bánh nhân với chu vi bánh, nên khối "đi tới 50 cm" '
                    'thực ra là "quay bánh đủ số vòng để lăn được 50 cm". Khi quay tại chỗ, hai bánh lăn ngược chiều '
                    'quanh điểm giữa trục bánh, nên robot đổi hướng mà không rời tâm tấm đá.\n\n'
                    'Chia đường đi thành từng đoạn thẳng nối với nhau bằng các góc vuông là cách lập trình '
                    'phổ biến nhất của robot di chuyển: đo đoạn, đo góc, rồi ghép lệnh theo thứ tự.\n\n'
                    'Nói với học sinh: giống chỉ đường cho bạn bịt mắt, "bước 2 bước, quay trái, bước 2 bước, '
                    'quay trái, bước 1 bước". Nói sai một con số là bạn rơi xuống hố.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Robot dừng ở cửa ra'}] + khong_roi,
        'sao': [
            {'moTa': 'Robot dừng ở cửa ra, không rơi xuống vực'},
            {'moTa': 'Tối đa 25 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 25}]},
            {'moTa': 'Chỉ dùng 5 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 5}]},
        ],
        'goiY': [
            'Lấy ngón tay vẽ đường đi trên màn hình: đi lên mấy tấm, quay hướng nào, rồi đi tiếp mấy tấm? Mỗi tấm 25 cm.',
            {'noiDung': 'Đường đi gồm 3 đoạn thẳng: lên 2 tấm (50 cm), sang trái 2 tấm (50 cm), xuống 1 tấm (25 cm). '
                        'Giữa hai đoạn là một lần quay trái 90 độ.', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải: **đi tới 50 cm**, **quay trái 90 độ**, **đi tới 50 cm**, **quay trái 90 độ**, '
                        '**đi tới 25 cm**.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 60,
        'nguonGoc': 'GearsBot, challenges_basic/dungeon-0.json (Basic: Dungeon 0), GPL v3',
    }


def code_mau():
    return {
        'bai': BAI,
        'tenXe': 'Xe gọn chỉ có con quay',
        'giaiThichXe': 'Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. '
                       'Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng giữa tấm đá '
                       'và quay đúng góc vuông.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
               'son': {'khung': '#6d4c41'}},
        'chuongTrinh': [['di', 50], ['trai', 90], ['di', 50], ['trai', 90], ['di', 25]],
        'giaiThichCode': 'Lên 2 tấm (50 cm), quay trái, sang trái 2 tấm (50 cm), quay trái, xuống 1 tấm (25 cm) '
                         'là tới cửa ra. Robot quay tại tâm tấm đá nên không bị hụt chân.',
        'sao': 3,
    }


def ghi(tep, data):
    os.makedirs(os.path.dirname(tep), exist_ok=True)
    with open(tep, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    thu_muc = os.path.join(GOC, 'san', SAN)
    os.makedirs(thu_muc, exist_ok=True)
    ve_da(os.path.join(thu_muc, 'nen.png'), 3)
    ve_vuc(os.path.join(thu_muc, 'vuc.png'))
    ve_thumb(os.path.join(thu_muc, 'thumb.png'))
    ghi(os.path.join(thu_muc, 'world.json'), world())
    ghi(os.path.join(GOC, 'thu-thach', BAI + '.json'), bai())
    ghi(os.path.join(GOC, 'code-mau', BAI + '.json'), code_mau())
    print('Đã sinh', SAN, 'và', BAI)
