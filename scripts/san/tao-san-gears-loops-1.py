# Sinh bài "Leo bậc thang" (chuyển từ thử thách GEARS challenges_basic "Loops: Repeat 1").
# Chạy: python3 scripts/san/tao-san-gears-loops-1.py   (từ gốc repo, cần Pillow)
# Kết quả: san/gears-loops-1/{world.json, nen.png, thumb.png},
#          thu-thach/08-thu-thach-co-ban/loops-1-leo-bac-thang.json,
#          code-mau/08-thu-thach-co-ban/loops-1-leo-bac-thang.json
#
# Bản gốc GEARS: 6 ô lối đi 25 cm xếp thành 3 bậc thang lên phía trên bên trái, ô đích xanh ở bậc
# cuối, giới hạn 5 khối. Ở đây dời cả hình vào giữa sân 150 cm × 150 cm (lưới 6 × 6 ô 25 cm),
# ảnh nền tự vẽ (ảnh gốc ở máy chủ ngoài), phần ngoài lối đi là "vực" được chấm bằng vùng ẩn.
import json, os
from PIL import Image, ImageDraw, ImageFont

GOC = os.path.join(os.path.dirname(__file__), '../../public/san-robot-ao')
MA = '08-thu-thach-co-ban/loops-1-leo-bac-thang'
SAN = os.path.join(GOC, 'san/gears-loops-1')
CO = 150                       # cạnh sân, cm
O = 25                         # cạnh ô, cm
PX = 5                         # điểm ảnh mỗi cm (imageScale 2 → 750 px = 150 cm)
N = CO // O                    # 6 ô mỗi chiều

def tam(c, h):                 # cột c, hàng h (0 ở dưới) → tọa độ tâm ô, cm
    return (-CO / 2 + O * (c + 0.5), -CO / 2 + O * (h + 0.5))

# Lối đi: xuất phát (4,1), rồi trái, lên, trái, lên, trái, lên tới đích (1,4)
LOI = [(4, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 4)]
XP, DICH = LOI[0], LOI[-1]

# Vực = mọi ô ngoài lối đi, gộp thành ít hình chữ nhật (cột c0..c1, hàng h0..h1)
VUC = [
    (0, 5, 0, 0), (0, 5, 5, 5), (0, 0, 1, 4), (5, 5, 1, 4),   # vành ngoài
    (1, 2, 1, 1), (1, 1, 2, 2), (4, 4, 2, 4), (3, 3, 3, 4), (2, 2, 4, 4),
]
o_vuc = {(c, h) for c0, c1, h0, h1 in VUC for c in range(c0, c1 + 1) for h in range(h0, h1 + 1)}
assert o_vuc == {(c, h) for c in range(N) for h in range(N)} - set(LOI), 'vực phải phủ đúng phần ngoài lối đi'

# Vùng vực nới ra LE cm mỗi phía: robot đi chéo sát góc bậc (nửa thân chìa ra vực) vẫn bị tính là lọt.
# Robot đi đúng tâm lối đi còn cách mép vùng 12,5 − 5 = 7,5 cm.
LE = 5
def hcn(c0, c1, h0, h1):
    x0, y0 = tam(c0, h0); x1, y1 = tam(c1, h1)
    return {'x': (x0 + x1) / 2, 'y': (y0 + y1) / 2, 'rong': (c1 - c0 + 1) * O + 2 * LE, 'dai': (h1 - h0 + 1) * O + 2 * LE}

# ---------- Ảnh nền ----------
def px(x, y): return ((x + CO / 2) * PX, (CO / 2 - y) * PX)
def nen():
    im = Image.new('RGB', (CO * PX, CO * PX), '#1d2433')
    d = ImageDraw.Draw(im)
    # Vực: sọc chéo mờ cho cảm giác "sâu"
    for k in range(-CO * PX, CO * PX, 18):
        d.line([(k, 0), (k + CO * PX, CO * PX)], fill='#232c3e', width=6)
    for (c, h) in LOI:
        x, y = tam(c, h)
        a = px(x - O / 2, y + O / 2); b = px(x + O / 2, y - O / 2)
        mau = '#7fd17f' if (c, h) == DICH else ('#9cc3f0' if (c, h) == XP else '#e9dcc0')
        d.rectangle([a[0] + 2, a[1] + 2, b[0] - 2, b[1] - 2], fill=mau, outline='#6b5a3a', width=3)
        # vân gạch nhỏ trên ô lối đi
        if (c, h) not in (XP, DICH):
            d.line([a[0] + 2, (a[1] + b[1]) / 2, b[0] - 2, (a[1] + b[1]) / 2], fill='#d6c6a2', width=2)
    try:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    except OSError:
        f = ImageFont.load_default()
    for (c, h), chu in ((XP, 'XP'), (DICH, 'ĐÍCH')):
        x, y = px(*tam(c, h))
        d.text((x, y), chu, fill='#1d2433', font=f, anchor='mm')
    return im

def luu(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2); f.write('\n')

os.makedirs(SAN, exist_ok=True)
im = nen()
im.save(os.path.join(SAN, 'nen.png'))
im.resize((300, 300), Image.LANCZOS).save(os.path.join(SAN, 'thumb.png'))
luu(os.path.join(SAN, 'world.json'), {
    'worldName': 'custom',
    'tenSan': 'Bậc thang trên vực',
    'moTaSan': 'Sân 150 cm × 150 cm, lưới 6 × 6 ô 25 cm. Lối đi 7 ô xếp thành 3 bậc thang từ ô xuất phát (dưới phải) lên ô đích xanh (trên trái); phần tối là vực. Gốc tọa độ (0, 0) ở tâm sân.',
    'options': {
        'imageURL': 'san-robot-ao/san/gears-loops-1/nen.png', 'groundType': 'box', 'imageScale': 2,
        'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
        'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
        'timer': 'none', 'objects': [], 'startPos': 'center',
    },
})

# ---------- Tệp bài ----------
xp, dich = tam(*XP), tam(*DICH)
vung = {
    'xuatPhat': {'ten': 'ô xuất phát', 'tenEn': 'start tile', 'x': xp[0], 'y': xp[1], 'rong': O, 'dai': O, 'mau': 'lam', 'an': True},
    'dich': {'ten': 'ô đích xanh', 'tenEn': 'green goal tile', 'x': dich[0], 'y': dich[1], 'rong': O, 'dai': O, 'mau': 'xanh'},
}
ten_vuc = []
for i, r in enumerate(VUC):
    t = 'vuc%d' % (i + 1)
    vung[t] = dict(hcn(*r), ten='vực', tenEn='the pit', mau='do', an=True)
    ten_vuc.append(t)
khong_vuc = [{'loai': 'khongVaoVung', 'vung': ten_vuc}]   # 9 mảnh, chấm như một vùng
LAP = ['controls_repeat_ext', 'controls_repeat']

bai = {
    'tieuDe': 'Leo bậc thang',
    'tieuDeEn': 'Climb the stairs',
    'thuTu': 65,  # vị trí trong chặng (không có mục lục chung)
    'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Loops: Repeat 1" (GPL v3).',
    'san': 'gears-loops-1',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': {'x': xp[0], 'y': xp[1], 'goc': 0},
    'vung': vung,
    'deBai': 'Lối đi là **3 bậc thang** bắc qua vực, mỗi bậc gồm một ô sang trái và một ô lên trên (mỗi ô **25 cm**). Robot đứng ở ô xuất phát (dưới phải), mặt nhìn lên trên.\n\n'
             'Đưa robot theo bậc thang tới **ô đích xanh** (trên trái) và dừng trong đó, không lọt xuống vực (phần tối).\n\n'
             'Ba bậc giống hệt nhau. Bạn có viết được chương trình chỉ **5 khối** không?',
    'nguyenLi': 'Mỗi bậc thang là một **chu kì** gồm 4 động tác: quay trái 90°, đi 25 cm, quay phải 90°, đi 25 cm. Sau mỗi chu kì robot dời đi đúng một vectơ (−25 cm; +25 cm) và **quay về đúng hướng ban đầu** (−90° + 90° = 0°), nên chu kì sau bắt đầu y như chu kì trước. Hai điều kiện đó (dời đều, hướng trở lại như cũ) là lí do một vòng lặp lặp lại 3 lần cho ra đúng 3 bậc.\n\n'
                'Nói với học sinh: leo cầu thang, chân bạn làm đi làm lại cùng một động tác "bước sang, bước lên". Robot cũng thế: dạy nó một bậc, rồi bảo "làm 3 lần".',
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trong ô đích xanh'},
    ],
    'sao': [
        {'moTa': 'Dừng trong ô đích xanh'},
        {'moTa': 'Đi đúng bậc thang, không lọt xuống vực', 'dieuKien': khong_vuc},
        {'moTa': 'Đi đúng bậc thang bằng vòng lặp, chỉ dùng 5 khối lệnh',
         'dieuKien': khong_vuc + [
             {'loai': 'dungKhoi', 'khoi': LAP, 'tenKhoi': 'lặp lại'},
             {'loai': 'soKhoiToiDa', 'khoi': 5},
         ]},
    ],
    'goiY': [
        'Bậc thứ nhất cần những động tác nào? Đếm thử: robot đang nhìn lên trên, muốn sang trái một ô thì làm gì trước?',
        {'noiDung': 'Một bậc = **quay trái 90°**, **đi 25 cm**, **quay phải 90°**, **đi 25 cm**. Sau bậc đó robot lại nhìn lên trên, y như lúc xuất phát.', 'moSauLanThu': 1},
        {'noiDung': 'Lời giải 5 khối: **lặp lại 3 lần** { quay trái 90 độ, đi tới 25 cm, quay phải 90 độ, đi tới 25 cm }.', 'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 90,
}
luu(os.path.join(GOC, 'thu-thach', MA + '.json'), bai)

# ---------- Code mẫu cho xe lắp mô-đun ----------
luu(os.path.join(GOC, 'code-mau', MA + '.json'), {
    'bai': MA,
    'tenXe': 'Xe gọn chỉ có con quay',
    'giaiThichXe': 'Bài chỉ cần đi và quay đúng góc, nên giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho xe nhẹ.',
    'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}], 'son': {'khung': '#2e7d32'}},
    'chuongTrinh': [['lap', 3, [['trai', 90], ['di', 25], ['phai', 90], ['di', 25]]]],
    'giaiThichCode': 'Một bậc = quay trái 90°, đi 25 cm, quay phải 90°, đi 25 cm; sau mỗi bậc xe lại nhìn lên trên nên lặp 3 lần là lên đủ 3 bậc. Tổng 5 khối.',
    'sao': 3,
})
print('Xong:', MA)
