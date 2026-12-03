# Sinh bài "Obstacles 4" (dò line vượt vật cản) từ sân Line Following gốc của GearsBot và code mẫu của nó.
# Chạy: python3 scripts/san/tao-bai-obstacles4.py
# Kết quả: san/gears-obstacles4/ (ảnh nền là ảnh gốc "Obstacles 4.png", 2000 px = 200 cm),
#          thu-thach/09-do-line-nang-cao/obstacles4-vuot-vat-can.json, code-mau cùng đường dẫn.
#
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng.
# Đường đen (đo trên ảnh): lên ở x = 75 → góc A (75; -36,85) → sang trái → góc B (-68,95; -36,85) → lên →
# góc C (-68,95; 74,6) → chéo xuống phải 45° → góc D (-9,6; 15,35) → sang phải → góc E (73,05; 15,35) → lên tới mép trên.
# Mỗi góc có một khối vật cản cao 20 cm, đúng chỗ như world_LineFollowing.js (loadObstacles4). Bản gốc đổi cỡ khối
# ngẫu nhiên 10–40 cm mỗi lần đặt lại; ở đây mỗi bản sân (bienThe) là một bộ cỡ khối, mỗi lượt chạy chọn ngẫu nhiên.
import json, os, shutil
from PIL import Image

DAY = os.path.join(os.path.dirname(__file__), '..', '..')
PUBLIC = os.path.join(DAY, 'public', 'san-robot-ao')
SAN = os.path.join(PUBLIC, 'san', 'gears-obstacles4')
MA = '09-do-line-nang-cao/obstacles4-vuot-vat-can'

GOC = {'A': (75.0, -36.85), 'B': (-68.95, -36.85), 'C': (-68.95, 74.6), 'D': (-9.6, 15.35), 'E': (73.05, 15.35)}
# Tâm khối của bản gốc (hơi lệch so với góc vạch vài mm)
TAM = {'A': (75.0, -36.9), 'B': (-68.9, -36.9), 'C': (-68.9, 74.6), 'D': (-9.6, 15.3), 'E': (73.1, 15.3)}
CAO = 20

# Các bộ cỡ khối (rộng theo x, dài theo y), trong khoảng 10–40 cm như bản gốc. Khối C và D chung một khoảng trống
# (khoảng cách hai mép là 59 cm theo y trừ nửa cỡ hai khối): giữ dài C + dài D ≤ 60 cm để xe lọt qua giữa hai khối.
# Vòng qua khối B xong, mũi xe lên tới y ≈ 11 ở x ≈ -41 + rộng B / 2: giữ mép phải thân xe (thêm 8 cm) cách mép trái
# khối D (-9,6 - rộng D / 2) ít nhất 4 cm, tức rộng B / 2 + rộng D / 2 ≤ 28 khi khối D thấp hơn y = 11.
# Bản gốc chọn ngẫu nhiên hoàn toàn nên đôi khi các khối chặn nhau; ở đây chỉ dùng những bộ cỡ đã thử đi qua được.
BIEN_THE = [
    ('khối vừa 20 cm (như bản gốc)', {k: (20, 20) for k in 'ABCDE'}),
    ('khối nhỏ', {'A': (10, 12), 'B': (12, 10), 'C': (10, 10), 'D': (12, 12), 'E': (10, 14)}),
    ('khối to', {'A': (36, 34), 'B': (30, 36), 'C': (30, 30), 'D': (24, 28), 'E': (34, 36)}),
    ('khối dẹt', {'A': (38, 12), 'B': (12, 38), 'C': (38, 12), 'D': (14, 34), 'E': (36, 12)}),
    ('khối dài', {'A': (12, 38), 'B': (28, 12), 'C': (12, 30), 'D': (26, 14), 'E': (12, 36)}),
    ('khối lẫn lộn', {'A': (26, 16), 'B': (18, 30), 'C': (24, 14), 'D': (16, 24), 'E': (30, 22)}),
]


def luu_json(duong, du_lieu):
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def khoi(ten, rong, dai):
    x, y = TAM[ten]
    return {'type': 'box', 'position': [x, y, CAO / 2], 'size': [rong, dai, CAO], 'color': '#CC1ACC',
            'physicsOptions': 'fixed', 'castShadows': True, 'receiveShadows': False}


def san():
    os.makedirs(SAN, exist_ok=True)
    goc = os.path.join(DAY, 'public', 'textures', 'maps', 'Line Following', 'Obstacles 4.png')
    shutil.copyfile(goc, os.path.join(SAN, 'nen.png'))
    Image.open(goc).convert('RGB').resize((200, 200), Image.LANCZOS).save(os.path.join(SAN, 'thumb.png'))
    luu_json(os.path.join(SAN, 'world.json'), {
        'worldName': 'custom',
        'tenSan': 'Dò line vượt vật cản (Obstacles 4)',
        'moTaSan': 'Sân 200 × 200 cm lấy từ bản đồ Line Following "Obstacles 4" của GearsBot: đường đen rộng 2 cm gấp khúc qua 5 góc, '
                   'có một đoạn chéo 45°. Mỗi góc có một khối vật cản; cỡ khối đổi theo từng lượt chạy.',
        'options': {
            'imageURL': 'san-robot-ao/san/gears-obstacles4/nen.png', 'groundType': 'box', 'imageScale': 1,
            'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center'},
    })


# ---- code mẫu (ngôn ngữ viết gọn của core/code-mau.js) ----------------------------------------------
N = 65  # ngưỡng đen/trắng của mắt hồng ngoại, như các bài ngã rẽ
den = lambda m: ['<', ['sang', m], N]
# Bám vạch: mắt trái thấy đen thì lái sang trái, mắt phải thấy đen thì lái sang phải, còn lại đi thẳng.
# Nhánh "còn lại" gồm cả lúc vạch nằm lọt giữa hai mắt (không mắt nào dưới ngưỡng): vừa quay 90° xong xe có thể đứng
# đúng chỗ đó, nếu không cho đi thẳng thì xe đứng im mãi. Mọi đoạn bám vạch ở đây đều thẳng nên đi thẳng là an toàn.
BAM = [['neu', den('TRAI'), [['banh', -12, 25]],
        [['neu', den('PHAI'), [['banh', 25, -12]],
          [['banh', 20, 20]]]]]]
MOT_MAT_DEN = ['hoac', den('TRAI'), ['hoac', den('GIUA'), den('PHAI')]]


T = 8      # siêu âm đọc dưới 8 cm: có vật cản ngay trước mũi (trục bánh còn cách mặt khối khoảng 19 cm)
X = 32     # đi ngang 32 cm cho thân xe ra khỏi khối to nhất (nửa khối 20 cm + nửa thân xe 8 cm + dư)
K = 79     # đứng quay mặt về tường trái, siêu âm đọc 79 cm thì trục bánh ở x ≈ -9,6, ngay trên khối góc D
LEN = 34   # quay mặt lên, siêu âm đọc 34 cm tới tường trên thì trục bánh ở y ≈ 55: quay đầu ở đó mũi xe không quét vào khối D
DICH = 12  # đoạn cuối: siêu âm đọc 12 cm tới tường trên thì dừng (trục bánh ở y ≈ 77)


def vong_qua(ben):
    """Vòng qua khối đang chắn trước mũi, sang phía `ben` (phía đường đen đi tiếp), rồi về lại đường đen."""
    nguoc = 'phai' if ben == 'trai' else 'trai'
    return [[ben, 90], ['di', X], [nguoc, 90], ['banh', 20, 20], ['cho', MOT_MAT_DEN], ['di', 4], [ben, 90]]


def bam_toi_vat_can():
    return ['lapDen', ['<', ['kc'], T], BAM]


def chuong_trinh():
    ct = json.loads(os.environ.get('SIRO_CT', 'null'))
    if ct: return ct
    return ([bam_toi_vat_can()] + vong_qua('trai') +          # góc A: đường đi tiếp sang trái
            [bam_toi_vat_can()] + vong_qua('phai') +          # góc B: đi tiếp lên trên (bên phải)
            [bam_toi_vat_can(),                               # góc C: ngay sau C là đoạn chéo dẫn thẳng vào góc khối D
             ['trai', 90], ['banh', -20, -20], ['cho', ['>', ['kc'], K]],   # quay mặt về tường trái, lùi tới khi cách tường K
             ['phai', 90], ['banh', 20, 20], ['cho', ['<', ['kc'], LEN]],   # quay mặt lên, tiến tới khi cách tường trên LEN (lấy chỗ quay đầu)
             ['phai', 180], ['banh', 20, 20], ['cho', ['<', ['kc'], T]]] +  # quay mặt xuống, tiến tới khi gặp mặt trên khối D
            vong_qua('trai') +                                # góc D: đường đi tiếp sang phải (bên trái của xe)
            [bam_toi_vat_can()] + vong_qua('trai') +          # góc E: đi tiếp lên trên (bên trái)
            [['lapDen', ['<', ['kc'], DICH], BAM], ['dung']])


def vung(ten, tenEn, x, y, rong=24, dai=24, an=True, mau=None):
    v = {'ten': ten, 'tenEn': tenEn, 'x': x, 'y': y, 'rong': rong, 'dai': dai}
    if an: v['an'] = True
    if mau: v['mau'] = mau
    return v


DE_BAI = (
    'Bản đồ **Obstacles 4** của GearsBot: đường đen gấp khúc qua **5 góc**, và **mỗi góc có một khối vật cản** đặt đè lên đường. '
    'Robot phải bám vạch, thấy vật cản thì **vòng qua nó** rồi tìm lại đường đen, đi tới **ô đích vàng** ở cuối đường và dừng trong đó.\n\n'
    'Hai điều làm bài này khó hơn các bài dò line trước:\n\n'
    '- **Cỡ khối thay đổi** mỗi lần bấm ▶ Chạy (từ 10 đến 40 cm). Đo sẵn rồi lập trình quãng đường cố định sẽ không chạy được: robot phải dùng **siêu âm** để biết lúc nào tới gần khối.\n'
    '- Đường **không đi thẳng qua** khối mà **rẽ ở ngay dưới khối**: sau khối, đường đi tiếp sang trái, sang phải, hoặc chéo 45°. Vòng qua khối xong, robot phải đi về phía đường rẽ thì mới gặp lại vạch.\n\n'
    'Bật **Hiện tia đo** để xem siêu âm "nhìn" thấy gì. Chạy thử đoạn chéo: khi robot lao chéo vào góc khối, tia đo báo gì?')

NGUYEN_LI = (
    '**Siêu âm đo bằng tiếng vọng.** Cảm biến phát một xung âm (40 kHz), âm truyền đi với tốc độ khoảng 343 m/s, gặp vật thì dội lại. '
    'Khoảng cách = thời gian từ lúc phát tới lúc nghe tiếng vọng × 343 m/s ÷ 2 (chia 2 vì âm đi tới vật rồi quay về).\n\n'
    '**Âm phản xạ như ánh sáng trên gương:** góc phản xạ bằng góc tới. Mặt khối nhẵn và rộng hơn nhiều so với bước sóng (khoảng 8,6 mm), nên gần như toàn bộ âm dội theo hướng phản xạ gương. '
    'Gặp mặt vuông góc, âm dội thẳng về cảm biến. Gặp mặt nghiêng quá khoảng 30°, âm dội lệch sang bên và **không quay về** cảm biến: cảm biến "không thấy" vật dù vật ở ngay trước mũi. '
    'Robot đi theo đoạn chéo 45° lao thẳng vào **góc** của khối D: cả hai mặt khối đều nghiêng 45° so với tia đo, nên siêu âm không nhận được tiếng vọng và robot đâm vào khối. '
    'Muốn thấy khối D, robot phải tới gần nó theo hướng **vuông góc** với một mặt khối.\n\n'
    '**Vòng qua vật cản** là chuỗi 4 bước: rẽ sang phía đường đi tiếp, đi ngang một đoạn đủ để thân xe ra khỏi khối to nhất, rẽ ngược lại, rồi đi thẳng tới khi một mắt dò line thấy đen. '
    'Lúc đó xe đang cắt ngang đường đen: đi thêm 4 cm cho trục bánh nằm trên vạch rồi quay 90° là xe lại nằm dọc đường.\n\n'
    'Nói với học sinh: siêu âm giống như ta hét vào vách núi để nghe tiếng vang. Đứng đối diện vách thì nghe rõ; đứng xiên góc thì tiếng vang bay đi chỗ khác, ta không nghe thấy gì.')

GOI_Y = [
    'Chia đường thành từng đoạn: bám vạch **cho đến khi** siêu âm đọc dưới khoảng 8 cm, rồi vòng qua khối. Nhìn sân từ trên xuống và ghi ra giấy: ở mỗi góc, đường đi tiếp về phía nào so với xe? (góc 1: rẽ trái; góc 2: rẽ phải; góc 3: quay gắt sang phải vào đoạn chéo; góc 4: rẽ trái 45°; góc 5: rẽ trái)',
    {'noiDung': 'Vòng qua một khối: **quay 90°** về phía đường đi tiếp, **đi 32 cm**, **quay 90°** ngược lại, **chạy tới** cho đến khi một trong ba mắt thấy đen (độ sáng < 65), **đi 4 cm**, **quay 90°** lần nữa về phía đường đi tiếp. Khối to nhất rộng 40 cm, nên 32 cm là đủ để thân xe đi ngang qua.', 'moSauLanThu': 1},
    {'noiDung': 'Đoạn chéo: siêu âm không thấy góc khối D khi xe đi chéo vào. Cách làm của code mẫu: tới khối C thì **quay trái 90°** (mặt hướng về tường trái), **chạy lùi** cho đến khi siêu âm đọc **trên 79 cm** (lúc đó xe đứng ngay trên khối D). Quay ngay mặt xuống thì mũi xe quét vào khối D, nên trước hết **quay phải 90°** (mặt hướng lên) và **chạy tới** cho đến khi siêu âm đọc **dưới 34 cm** (đủ xa khối D), rồi **quay phải 180°** và **chạy tới** cho đến khi siêu âm đọc **dưới 8 cm**. Giờ khối D ở ngay trước mũi, mặt trên của nó vuông góc với tia đo.', 'moSauLanThu': 2},
    {'noiDung': 'Đoạn cuối: sau khối E bám vạch đi lên **cho đến khi** siêu âm đọc dưới 12 cm (tới gần tường trên) rồi **dừng lại**. Xe sẽ đứng trong ô đích vàng.', 'moSauLanThu': 2},
]

GIAI_THICH_CODE = (
    'Chương trình đi qua 5 góc theo thứ tự. Ở mỗi góc: bám vạch cho đến khi siêu âm đọc dưới 8 cm (khối ở ngay trước mũi), rồi vòng qua khối về phía đường đi tiếp: '
    'quay 90°, đi 32 cm, quay ngược 90°, chạy tới khi một mắt thấy đen, đi 4 cm, quay 90° để nằm lại dọc đường. '
    'Góc C khác các góc còn lại: đoạn chéo sau C dẫn thẳng vào góc khối D, mà siêu âm không nghe được tiếng vọng từ mặt nghiêng 45°. '
    'Vì vậy xe không bám đoạn chéo: tới khối C, xe quay mặt về tường trái và chạy lùi tới khi siêu âm đọc trên 79 cm (xe đứng ngay trên khối D), '
    'quay mặt lên chạy tới khi cách tường trên 34 cm (chỗ đủ rộng để quay đầu mà mũi xe không quét vào khối D), quay 180° rồi chạy tới khối D: lúc này mặt trên của khối vuông góc với tia đo. Sau góc E, xe bám vạch đi lên tới khi cách tường trên 12 cm thì dừng trong ô đích.')


def bai():
    vungs = {
        'k1': vung('đoạn dưới cùng', 'bottom stretch', 3, -36.85, 30, 24),
        'k2': vung('đoạn dọc bên trái', 'left upright', -68.95, 19, 24, 30),
        'k3': vung('đoạn chéo', 'diagonal', -34, 40, 34, 34),
        'k4': vung('đoạn ngang giữa sân', 'middle stretch', 32, 15.35, 30, 24),
        'dich': vung('ô đích', 'finish box', 73.05, 79, 26, 20, an=False, mau='vang'),
    }
    return {
        'tieuDe': 'Obstacles 4: dò line vượt vật cản',
        'tieuDeEn': 'Obstacles 4: line following around obstacles',
        'thuTu': 60,  # vị trí trong chặng (không có mục lục chung)
        'san': 'gears-obstacles4',
        'robot': 'do-line',
        'cheDo': 'co-ban',
        'hienTiaDo': True,
        'viTriBatDau': {'x': 75.0, 'y': -88, 'goc': 0},
        'vung': vungs,
        'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai', 'khoangCach'],
        'nguong': N,
        'bienThe': [{'ten': ten, 'vatThe': [khoi(k, *co[k]) for k in 'ABCDE']} for ten, co in BIEN_THE],
        'deBai': DE_BAI,
        'nguyenLi': NGUYEN_LI,
        'mucTieu': [
            {'loai': 'quaCacVung', 'vung': ['k1', 'k2', 'k3', 'k4'], 'theoThuTu': True, 'moTa': 'Đi hết đường đen, vòng qua cả 5 vật cản'},
            {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trong ô đích vàng ở cuối đường'},
        ],
        'sao': [
            {'moTa': 'Đi hết đường và dừng trong ô đích'},
            {'moTa': 'Không chạm vật cản và tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Tới đích trong tối đa 160 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 160}]},
        ],
        'goiY': GOI_Y,
        'thoiGianToiDa': 300,
    }


def mau():
    return {
        'bai': MA,
        'tenXe': 'Xe ba mắt dò line và siêu âm mũi',
        'giaiThichXe': 'Ba mắt dò line dưới gầm (cách nhau 3 cm, trước trục bánh 4 cm) để bám vạch và nhận ra lúc cắt ngang đường đen; '
                       'một siêu âm trên giá mũi để thấy vật cản phía trước và đo khoảng cách tới tường; con quay để các lệnh quay 90° chính xác.',
        'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [],
               'gam': [{'loai': 'doLine', 'x': -3, 'z': 4}, {'loai': 'doLine', 'x': 0, 'z': 4}, {'loai': 'doLine', 'x': 3, 'z': 4}],
               'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}], 'son': {'khung': '#6a1b9a'}},
        'chuongTrinh': chuong_trinh(),
        'giaiThichCode': GIAI_THICH_CODE,
        'sao': 3,
    }


if __name__ == '__main__':
    san()
    luu_json(os.path.join(PUBLIC, 'thu-thach', MA + '.json'), bai())
    os.makedirs(os.path.dirname(os.path.join(PUBLIC, 'code-mau', MA + '.json')), exist_ok=True)
    luu_json(os.path.join(PUBLIC, 'code-mau', MA + '.json'), mau())
    print('ok')
