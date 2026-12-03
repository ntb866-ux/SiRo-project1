# Sinh sân + bài + code mẫu "Hầm ngục: cầu đá bậc thang" (chặng 08-thu-thach-co-ban),
# chuyển từ map "Basic: Dungeon 1" (worlds/challenges_basic/dungeon-1.json, mã hoàn thành ORC) của GEARS.
# Chạy: python3 scripts/san/tao-dungeon-1.py
# Kết quả: san/gears-dungeon-1/{world.json, o-da.png, thumb.png},
#          thu-thach/08-thu-thach-co-ban/dungeon-1-cau-da-bac-thang.json,
#          code-mau/08-thu-thach-co-ban/dungeon-1-cau-da-bac-thang.json
#
# Map gốc: không có sàn lớn, chỉ có các ô đá 25 × 25 cm treo trên vực (ảnh nền GEARS là một ô đá 25 cm,
# robot xuất phát trên ô đó). Đường đi gốc: (0,0) → (25,0) → (50,0) → (50,25) → (50,50) → (75,50) → đích (100,50).
# Ở đây dời cả map đi (−50, −25) để tâm map trùng tâm sân (máy quay "toanSan" nhìn quanh gốc tọa độ):
# xuất phát (−50,−25), đích (50,25). Rơi khỏi ô đá = rơi xuống vực thật (vật lí), và tính trượt nhờ các vùng cấm ẩn.
# Ảnh ô đá tự vẽ (ảnh gốc ở files.aposteriori.com.sg không tải được).
import json, os, random
from PIL import Image, ImageDraw, ImageFilter

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
TEN_SAN = 'gears-dungeon-1'
MA_BAI = '08-thu-thach-co-ban/dungeon-1-cau-da-bac-thang'
O = 25                                   # cạnh ô đá (cm)
DX, DY = 0, 0                            # giữ nguyên tọa độ GEARS (ô xuất phát là mặt sân, ở gốc tọa độ)
GOC_O = [(0, 0), (25, 0), (50, 0), (50, 25), (50, 50), (75, 50), (100, 50)]   # tọa độ gốc GEARS
O_DA = [(x + DX, y + DY) for x, y in GOC_O]
BAT_DAU, DICH = O_DA[0], O_DA[-1]


def ve_o_da(rnd, px=250):
    """Một phiến đá vuông: mặt xám ấm có vân, viền sẫm, vài vết nứt."""
    im = Image.new('RGB', (px, px), (112, 104, 92))
    d = ImageDraw.Draw(im)
    for _ in range(2600):                # vân đá
        x, y = rnd.randrange(px), rnd.randrange(px)
        c = rnd.randint(-22, 22)
        r = rnd.randint(1, 4)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(112 + c, 104 + c, 92 + c))
    im = im.filter(ImageFilter.GaussianBlur(1.6))
    d = ImageDraw.Draw(im)
    for _ in range(3):                   # vết nứt
        x, y = rnd.randrange(30, px - 30), rnd.randrange(30, px - 30)
        pts = [(x, y)]
        for _ in range(rnd.randint(3, 6)):
            x += rnd.randint(-22, 22); y += rnd.randint(-22, 22)
            pts.append((x, y))
        d.line(pts, fill=(64, 58, 50), width=2)
    b = 9                                # viền: sáng trên-trái, tối dưới-phải như phiến đá nổi
    d.rectangle([0, 0, px - 1, px - 1], outline=(46, 41, 36), width=4)
    d.line([(4, 4), (px - 5, 4)], fill=(150, 142, 128), width=b - 4)
    d.line([(4, 4), (4, px - 5)], fill=(150, 142, 128), width=b - 4)
    d.line([(4, px - 6), (px - 5, px - 6)], fill=(72, 66, 58), width=b - 4)
    d.line([(px - 6, 4), (px - 6, px - 5)], fill=(72, 66, 58), width=b - 4)
    return im


def vat_o(x, y, anh):
    return {
        'type': 'box', 'position': [x, y, -5], 'rotationMode': 'degrees', 'rotation': [0, 0, 0],
        'size': [O, O, 10], 'color': '#80E680', 'imageType': 'top', 'imageURL': anh,
        'uScale': 1, 'vScale': 1, 'physicsOptions': {'friction': 1},
        'receiveShadows': True, 'castShadows': False, 'isPickable': True,
    }


def tao_san():
    thu = os.path.join(GOC, 'san', TEN_SAN)
    os.makedirs(thu, exist_ok=True)
    ve_o_da(random.Random(1)).save(os.path.join(thu, 'o-da.png'))
    anh = 'san-robot-ao/san/%s/o-da.png' % TEN_SAN
    objs = [vat_o(x, y, anh) for x, y in O_DA[1:]]      # ô đầu là mặt sân
    world = {
        'worldName': 'custom',
        'tenSan': 'Hầm ngục: cầu đá bậc thang',
        'moTaSan': 'Bảy phiến đá 25 × 25 cm treo trên vực, nối thành cây cầu hình bậc thang: sang phải 2 ô, lên 2 ô, '
                   'sang phải 2 ô. Không có sàn ở chỗ khác: đi lệch khỏi phiến đá là rơi xuống vực. '
                   'Chuyển từ map "Basic: Dungeon 1" của GEARS. Gốc tọa độ (0, 0) ở phiến đá xuất phát (mặt sân).',
        'options': {
            'imageURL': anh, 'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': False, 'groundFriction': 1, 'groundRestitution': 0,
            'timer': 'none', 'startPos': 'center', 'objects': objs,
        },
    }
    json.dump(world, open(os.path.join(thu, 'world.json'), 'w'), ensure_ascii=False, indent=2)

    # Ảnh nhỏ 300 px: vực tối, cầu đá, ô đích xanh, mũi tên xuất phát
    S, k = 300, 300 / 150             # 150 cm vừa khung
    th = Image.new('RGB', (S, S), (23, 19, 15))
    phien = ve_o_da(random.Random(1)).resize((int(O * k), int(O * k)))

    def px(x, y):
        return (S / 2 + x * k, S / 2 - y * k)
    for x, y in O_DA:
        a, b = px(x - O / 2, y + O / 2)
        th.paste(phien, (int(round(a)), int(round(b))))
    d = ImageDraw.Draw(th, 'RGBA')
    a, b = px(DICH[0] - O / 2, DICH[1] + O / 2)
    d.rectangle([a, b, a + O * k, b + O * k], fill=(34, 197, 94, 130))
    cx, cy = px(*BAT_DAU)
    d.polygon([(cx, cy - 14), (cx - 9, cy + 8), (cx + 9, cy + 8)], fill=(239, 68, 68))
    th.save(os.path.join(thu, 'thumb.png'))


def tao_bai():
    vung = {'dich': {'ten': 'cửa ra (ô xanh)', 'tenEn': 'exit (green tile)', 'x': DICH[0], 'y': DICH[1],
                     'rong': O, 'dai': O, 'mau': 'xanh'}}
    bai = {
        'tieuDe': 'Hầm ngục: cầu đá bậc thang',
        'tieuDeEn': 'Dungeon: stepped stone bridge',
        'thuTu': 50,  # vị trí trong chặng (không có mục lục chung)
        'san': TEN_SAN,
        'robot': 'co-ban',
        'cheDo': 'co-ban',
        'viTriBatDau': {'x': BAT_DAU[0], 'y': BAT_DAU[1], 'goc': 0},
        'vung': vung,
        'deBai': 'Robot đứng trên phiến đá đầu cầu, mặt hướng **lên trên**. Cây cầu gồm các phiến đá vuông, '
                 'mỗi phiến rộng **25 cm**, treo trên vực sâu. Ngoài các phiến đá **không có sàn**: '
                 'đi lệch một chút là robot rơi xuống vực.\n\n'
                 'Hãy cho robot đi theo cây cầu: **sang phải 2 phiến**, **lên 2 phiến**, rồi **sang phải 2 phiến**, '
                 'và **dừng trên phiến đá xanh** ở cửa ra.',
        'nguyenLi': 'Robot hai bánh đổi hướng bằng cách **quay tại chỗ**: hai bánh quay ngược chiều nhau nên tâm trục bánh '
                    'gần như đứng yên, chỉ hướng thay đổi. Vì vậy đường đi gấp khúc được tách thành các đoạn '
                    '**đi thẳng** và các lần **quay 90°**, và thứ tự lệnh quan trọng như thứ tự bước trong một công thức. '
                    'Quãng đường mỗi đoạn = số phiến × 25 cm. Sai số nhỏ cộng dồn qua từng đoạn (quay lệch 5° rồi đi 50 cm '
                    'là lệch ngang 50 × sin 5° ≈ 4,4 cm), nên trên cây cầu hẹp robot phải quay thật đúng góc.\n\n'
                    'Nói với học sinh: giống như chỉ đường cho bạn bịt mắt đi trên cầu khỉ: "quay phải, bước 2 bước, '
                    'quay trái, bước 2 bước…". Nói sai một câu hay đảo thứ tự là bạn rơi xuống nước.',
        'dayVuc': -15,
        'khungNhin': {'x': 50, 'y': 25, 'rong': 150, 'dai': 100},
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich'}],
        'sao': [
            {'moTa': 'Đi hết cây cầu, dừng trên phiến đá xanh, không rơi xuống vực'},
            {'moTa': 'Tối đa 30 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 30}]},
            {'moTa': 'Chỉ dùng 6 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 6}]},
        ],
        'goiY': [
            'Lấy ngón tay dò cây cầu trên màn hình: robot phải quay mặt về hướng nào trước khi đi đoạn đầu tiên?',
            {'noiDung': 'Cây cầu có 3 đoạn thẳng, mỗi đoạn dài 2 phiến = 50 cm. Giữa hai đoạn là một lần quay 90°: '
                        'lần thứ nhất quay trái, lần thứ hai quay phải.', 'moSauLanThu': 1},
            {'noiDung': 'Một lời giải: **quay phải 90 độ**, **đi tới 50 cm**, **quay trái 90 độ**, **đi tới 50 cm**, '
                        '**quay phải 90 độ**, **đi tới 50 cm**.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 60,
    }
    os.makedirs(os.path.join(GOC, 'thu-thach', '08-thu-thach-co-ban'), exist_ok=True)
    json.dump(bai, open(os.path.join(GOC, 'thu-thach', MA_BAI + '.json'), 'w'), ensure_ascii=False, indent=2)

    mau = {
        'bai': MA_BAI,
        'tenXe': 'Xe gọn chỉ có con quay',
        'giaiThichXe': 'Chỉ giữ con quay (gyro) trên nắp mạch chủ, tháo hết cảm biến khác cho xe nhẹ. Khối "đi … cm" và '
                       '"quay … độ" dùng con quay để tự sửa hướng, nên xe đi thẳng và quay đúng góc, không trượt khỏi cầu.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}], 'son': {'khung': '#1565c0'}},
        'chuongTrinh': [['phai', 90], ['di', 50], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50]],
        'giaiThichCode': 'Quay phải để nhìn dọc cầu, đi 2 phiến (50 cm); quay trái để nhìn lên, đi 2 phiến; '
                         'quay phải lần nữa, đi 2 phiến tới phiến đá xanh. 6 khối, mỗi khối là một bước.',
        'sao': 3,
    }
    os.makedirs(os.path.join(GOC, 'code-mau', '08-thu-thach-co-ban'), exist_ok=True)
    json.dump(mau, open(os.path.join(GOC, 'code-mau', MA_BAI + '.json'), 'w'), ensure_ascii=False, indent=2)


if __name__ == '__main__':
    tao_san()
    tao_bai()
    print('Xong:', TEN_SAN, MA_BAI)
