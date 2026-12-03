# Sinh sân + bài + code mẫu "Mê cung 1" (map Basic: Maze 1 của GEARS, worlds/challenges_basic/maze-1.json).
# Chạy: python3 scripts/san/tao-gears-maze-1.py
# Kết quả: san/gears-maze-1/{world.json, nen.png, thumb.png},
#          thu-thach/08-thu-thach-co-ban/maze-1-ghe-hai-o-xanh.json,
#          code-mau/08-thu-thach-co-ban/maze-1-ghe-hai-o-xanh.json
#
# Map gốc: lưới 2 × 2 ô, mỗi ô 25 cm (sân 50 cm), xe xuất phát ở ô dưới trái, một bức tường ngăn ô dưới trái
# với ô trên trái, hai ô đích (trên trái, dưới phải) phải dừng trong mỗi ô 1 giây.
# Xe mBot dài ~17 cm, quay tại chỗ thì đuôi quét bán kính ~16 cm, không quay được trong ô 25 cm,
# nên mọi kích thước nhân 2: ô 50 cm, sân 100 cm. Ảnh nền GEARS (files.aposteriori.com.sg) là một ô lưới lặp
# lại; ở đây vẽ lại ảnh mới cho đúng sân 100 cm, có nhãn ô.
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng.
import json, os
from PIL import Image, ImageDraw, ImageFont

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
K = 2                 # hệ số phóng so với map GEARS
O = 25 * K            # cạnh ô (cm)
N = 2                 # số ô mỗi cạnh
CO = N * O            # cạnh sân (cm)
PX = 5                # điểm ảnh mỗi cm (imageScale 2 → 500 px = 100 cm)
MA = 'maze-1-ghe-hai-o-xanh'
CHANG = '08-thu-thach-co-ban'


def tam(c, r):
    return (-CO / 2 + O / 2 + c * O, -CO / 2 + O / 2 + r * O)


FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def px(x, y): return ((x + CO / 2) * PX, (CO / 2 - y) * PX)


def nen():
    im = Image.new('RGB', (CO * PX, CO * PX), (255, 255, 255)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, 4 * PX * 2)
    for c in range(N):
        for r in range(N):
            x, y = tam(c, r)
            mau = (255, 236, 205) if (c, r) == (0, 0) else (255, 255, 255)
            d.rectangle([px(x - O / 2, y + O / 2), px(x + O / 2, y - O / 2)], fill=mau, outline=(200, 208, 220), width=3)
            d.text(px(x - O / 2 + 3, y + O / 2 - 2), 'AB'[c] + str(r + 1), fill=(190, 198, 210), font=f, anchor='la')
    return im


def luu(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2); f.write('\n')


# ---------------- sân ----------------
SAN = os.path.join(GOC, 'san', 'gears-maze-1')
os.makedirs(SAN, exist_ok=True)
im = nen()
im.save(os.path.join(SAN, 'nen.png'))
im.resize((300, 300), Image.LANCZOS).save(os.path.join(SAN, 'thumb.png'))
luu(os.path.join(SAN, 'world.json'), {
    'worldName': 'custom',
    'tenSan': 'Mê cung 2 × 2',
    'moTaSan': 'Sân phẳng 100 cm × 100 cm, chia lưới 2 × 2 ô, mỗi ô 50 cm. Cột A–B từ trái sang phải, hàng 1–2 từ dưới lên. Gốc tọa độ (0, 0) ở tâm sân. Phóng to gấp đôi map Maze 1 của GEARS cho vừa xe mBot.',
    'options': {
        'imageURL': 'san-robot-ao/san/gears-maze-1/nen.png', 'groundType': 'box', 'imageScale': 2,
        'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#1A1A1A',
        'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
        'timer': 'none', 'objects': [], 'startPos': 'center'}})

# ---------------- bài ----------------
xA1, yA1 = tam(0, 0)
xA2, yA2 = tam(0, 1)
xB1, yB1 = tam(1, 0)
VUNG = 44   # vùng đích nhỏ hơn ô một chút để vẫn thấy vạch ô
GIAY_SAO2 = 35

bai = {
    'tieuDe': 'Mê cung 1: ghé hai ô xanh',
    'tieuDeEn': 'Maze 1: visit two green cells',
    'thuTu': 30,  # vị trí trong chặng (không có mục lục chung)
    'san': 'gears-maze-1',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': {'x': xA1, 'y': yA1, 'goc': 0},
    'vung': {
        'o1': {'ten': 'ô xanh A2', 'tenEn': 'green cell A2', 'x': xA2, 'y': yA2, 'rong': VUNG, 'dai': VUNG, 'mau': 'xanh'},
        'o2': {'ten': 'ô xanh B1', 'tenEn': 'green cell B1', 'x': xB1, 'y': yB1, 'rong': VUNG, 'dai': VUNG, 'mau': 'xanh'},
    },
    'vatThe': [{
        'type': 'box', 'position': [-O / 2, 0, 3 * K], 'size': [O, 2, 6 * K],
        'color': '#000000', 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}],
    'deBai': 'Robot xuất phát ở ô **A1** (ô cam), mặt hướng lên trên. Hãy cho robot vào **cả hai ô xanh** (A2 và B1). '
             'Vào mỗi ô xanh, robot phải **dừng lại 1 giây** rồi mới đi tiếp. Ô nào trước cũng được.\n\n'
             'Cẩn thận: giữa ô A1 và ô A2 có **bức tường đen**, robot không đi thẳng lên được. Mỗi ô rộng 50 cm.',
    'nguyenLi': 'Robot không nhìn thấy tường, nó chỉ làm đúng chuỗi lệnh: đi bao nhiêu cm, quay bao nhiêu độ, nghỉ bao lâu. '
                'Muốn tới ô bị tường chắn thì phải **đi vòng**: vẽ đường đi trên giấy trước, chia thành các đoạn thẳng nối bằng chỗ rẽ, '
                'rồi đổi mỗi đoạn thành một lệnh "đi" và mỗi chỗ rẽ thành một lệnh "quay". '
                'Khối "nghỉ 1 giây" giữ hai bánh đứng yên, giống như người giao hàng dừng lại trao hàng rồi mới đi tiếp.\n\n'
                'Nói với học sinh: tường chắn thì đi vòng qua ô bên cạnh, mỗi ô là 50 cm, mỗi chỗ rẽ là 90 độ.',
    'mucTieu': [
        {'loai': 'dungLaiTrongCacVung', 'vung': ['o1', 'o2'], 'giay': 1, 'theoThuTu': False},
    ],
    'sao': [
        {'moTa': 'Dừng 1 giây trong cả hai ô xanh'},
        {'moTa': 'Không chạm tường, tối đa %d giây' % GIAY_SAO2,
         'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': GIAY_SAO2}]},
        {'moTa': 'Chỉ dùng 8 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 8}]},
    ],
    'goiY': [
        'Ô B1 nằm ngay bên phải ô xuất phát, không có tường chắn. Ghé ô B1 trước thì dễ hơn.',
        {'noiDung': 'Từ B1 đi lên ô B2 (không có tường), rồi rẽ sang trái là tới A2. Mỗi đoạn dài đúng 1 ô = 50 cm.', 'moSauLanThu': 1},
        {'noiDung': 'Lời giải 8 khối: **quay phải 90 độ**, **đi tới 50 cm**, **nghỉ 1 giây**, **quay trái 90 độ**, **đi tới 50 cm**, '
                    '**quay trái 90 độ**, **đi tới 50 cm**, **nghỉ 1 giây**.', 'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 60,
}
luu(os.path.join(GOC, 'thu-thach', CHANG, MA + '.json'), bai)

# ---------------- code mẫu ----------------
luu(os.path.join(GOC, 'code-mau', CHANG, MA + '.json'), {
    'bai': CHANG + '/' + MA,
    'tenXe': 'Xe gọn chỉ có con quay',
    'giaiThichXe': 'Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và "quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc.',
    'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}], 'son': {'khung': '#1565c0'}},
    'chuongTrinh': [['phai', 90], ['di', O], ['nghi', 1], ['trai', 90], ['di', O], ['trai', 90], ['di', O], ['nghi', 1]],
    'giaiThichCode': 'Rẽ phải sang ô B1 và nghỉ 1 giây, rồi đi vòng lên ô B2 và rẽ trái vào ô A2 để tránh bức tường, nghỉ thêm 1 giây.',
    'sao': 3,
})
print('Xong:', MA)
