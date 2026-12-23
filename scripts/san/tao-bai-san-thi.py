# Sinh chặng 10 "Sân thi robot" (thư mục thu-thach/12-san-thi-robot): sân, bài và code mẫu.
# Chạy: python3 scripts/san/tao-bai-san-thi.py
#
# Các bài dựng theo TINH THẦN thể lệ của những cuộc thi robot phổ biến cho học sinh (dò line cứu hộ có dấu
# xanh ở ngã rẽ, mê cung cứu hộ ô vuông có ô hố và ô màu, võ đài sumo, thảm nhiệm vụ phân loại theo màu).
# Không chép bản vẽ sân, hình ảnh, tên gọi hay nhãn hiệu của cuộc thi nào: bố cục, kích thước, màu và luật chấm
# là thiết kế riêng của Sân Robot Ảo, chỉ giữ những quy tắc hình học chung (vạch đen trên nền trắng, dấu màu
# vuông nhỏ, lưới ô vuông, vòng tròn có viền trắng). Nguồn tham khảo: docs/bai-san-thi-robot.md.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên, góc 90 = sang phải. Vị trí xe = điểm giữa
# hai bánh. Mắt dò line TCRT5000 đọc độ sáng hồng ngoại ≈ 4 + 86·max(R,G,B)/255 (%).
import json, math, os, random
from PIL import Image, ImageDraw

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
CHANG = '12-san-thi-robot'
PX = 5          # điểm ảnh mỗi cm (ảnh 1000 px, imageScale 2 → 200 cm)
CM = 200
N = CM * PX

for thu in ('thu-thach', 'code-mau'):
    os.makedirs(os.path.join(GOC, thu, CHANG), exist_ok=True)


def luu(thu, ten, du_lieu):
    with open(os.path.join(GOC, thu, CHANG, ten + '.json'), 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def p(x, y):
    """cm (gốc tâm, y lên) → điểm ảnh"""
    return ((CM / 2 + x) * PX, (CM / 2 - y) * PX)


def chu_nhat(x, y, rong, dai):
    a, b = p(x - rong / 2, y + dai / 2), p(x + rong / 2, y - dai / 2)
    return [a[0], a[1], b[0], b[1]]


def tron(x, y, r):
    a, b = p(x - r, y + r), p(x + r, y - r)
    return [a[0], a[1], b[0], b[1]]


def luu_san(ten, anh, ten_san, mo_ta, tuong=True):
    thu_muc = os.path.join(GOC, 'san', ten)
    os.makedirs(thu_muc, exist_ok=True)
    anh.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    anh.resize((200, 200)).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
    world = {
        'worldName': 'custom', 'tenSan': ten_san, 'moTaSan': mo_ta,
        'options': {
            'imageURL': 'san-robot-ao/san/%s/nen.png' % ten, 'groundType': 'box', 'imageScale': 2,
            'uScale': 1, 'vScale': 1, 'wall': tuong, 'wallHeight': 7.7, 'wallThickness': 4.5,
            'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0,
            'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
        },
    }
    with open(os.path.join(thu_muc, 'world.json'), 'w', encoding='utf-8') as f:
        json.dump(world, f, ensure_ascii=False, indent=2)
        f.write('\n')


def hop(x, y, rong, dai, cao, mau, vat_li='fixed', goc=0, ten=None):
    v = {'type': 'box', 'position': [round(x, 2), round(y, 2), round(cao / 2, 3)], 'size': [round(rong, 2), round(dai, 2), cao],
         'color': mau, 'physicsOptions': vat_li, 'castShadows': False, 'receiveShadows': False}
    if goc:
        v['rotationMode'] = 'degrees'
        v['rotation'] = [0, goc, 0]     # GEARS đưa thẳng vào Babylon: trục y là trục đứng
    if ten:
        v['ten'], v['tenEn'] = ten
    return v


def tam(x, y, rong, dai, mau):
    """Tấm mỏng nằm trên mặt sân (dấu màu): không có vật lí, cảm biến nhìn thấy"""
    return hop(x, y, rong, dai, 0.2, mau, False)


GYRO = {'loai': 'gyro', 'x': -3, 'z': 3.95}
SA_MUI = {'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}


# ===========================================================================
# Bài 1. Dò line cứu hộ: dấu xanh ở ngã tư chỉ hướng rẽ, vạch đứt, dải đỏ về đích
# ===========================================================================
NET = 2                                  # bề rộng vạch (cm)
X_BEN, Y_N1, Y_N2, BK = 60, -40, 40, 25  # làn hai bên, hai ngã tư, bán kính góc bo
Y_DICH = 74                              # dải đỏ về đích
DEN = (20, 20, 20)
anh = Image.new('RGB', (N, N), (250, 250, 248))
d = ImageDraw.Draw(anh)
# vòng chữ nhật bo góc (hai làn bên, hai đường ngang) và làn giữa chạy suốt từ dưới lên trên
d.rounded_rectangle([*p(-X_BEN - NET / 2, Y_N2 + NET / 2), *p(X_BEN + NET / 2, Y_N1 - NET / 2)], radius=(BK + NET / 2) * PX,
                    outline=DEN, width=NET * PX)
d.rectangle(chu_nhat(0, (-90 + Y_DICH + 8) / 2, NET, Y_DICH + 8 + 90), fill=DEN)
# vạch đứt 10 cm trên làn giữa, sau đoạn thẳng 34 cm kể từ ngã tư 1 để xe đã thẳng hướng. Không đặt chỗ đứt
# ở hai làn bên: ra khỏi góc bo xe còn lắc, đi lệch 15° qua chỗ đứt là trượt khỏi vạch (đã thử)
d.rectangle(chu_nhat(0, 0, NET + 2, 10), fill=(250, 250, 248))
d.rectangle(chu_nhat(0, Y_DICH, 30, 3), fill=(220, 38, 38))                         # dải đỏ về đích
d.polygon([p(-4, -84), p(4, -84), p(0, -78)], outline=(150, 150, 150))               # dấu chỗ xuất phát (xa vạch)
luu_san('do-line-cuu-ho', anh, 'Đường dò line cứu hộ',
        'Sân 200 cm × 200 cm nền trắng, vạch đen rộng 2 cm. Làn giữa chạy từ dưới lên dải đỏ về đích, cắt một vòng chữ nhật '
        'bo góc (120 × 80 cm) ở hai ngã tư. Làn giữa có một đoạn vạch đứt 10 cm.')

XANH = '#28BE50'                 # dấu xanh: kênh lớn nhất cao để mắt hồng ngoại vẫn thấy sáng như nền trắng
DAU_X, DAU_RONG, DAU_DAI = 3.5, 3, 4


def dau_xanh(cx, cy, huong, ben):
    """Dấu xanh trước ngã tư (cx, cy) với xe đi tới theo hướng `huong` (0 lên, 90 phải, 180 xuống, 270 trái),
    nằm bên `ben` (-1 trái, 1 phải) của vạch, mép sau cách mép vạch ngang 0,5 cm"""
    lui = NET / 2 + 0.5 + DAU_DAI / 2           # tâm dấu lùi về trước ngã tư
    g = math.radians(huong)
    tx, ty = math.sin(g), math.cos(g)            # hướng đi
    nx, ny = ty, -tx                             # bên phải của hướng đi
    x, y = cx - tx * lui + nx * ben * DAU_X, cy - ty * lui + ny * ben * DAU_X
    rong, dai = (DAU_RONG, DAU_DAI) if huong % 180 == 0 else (DAU_DAI, DAU_RONG)
    return tam(x, y, rong, dai, XANH)


LAN = {'trai': -X_BEN, 'giua': 0, 'phai': X_BEN}


def vung_lan(ten):
    return {'x': LAN[ten], 'y': 0, 'rong': 24, 'dai': 30}


# Mỗi phiên bản: dấu xanh đặt ở đâu và xe phải đi làn nào
DL = [
    ('giua', []),                                                                   # không dấu: đi thẳng hai ngã tư
    ('trai', [dau_xanh(0, Y_N1, 0, -1), dau_xanh(0, Y_N2, 90, -1)]),                # rẽ trái, về ngã tư 2 từ bên trái thì rẽ trái
    ('phai', [dau_xanh(0, Y_N1, 0, 1), dau_xanh(0, Y_N2, 270, 1)]),                 # rẽ phải, về ngã tư 2 từ bên phải thì rẽ phải
    ('giua', [dau_xanh(0, Y_N1, 180, 1), dau_xanh(0, Y_N1, 180, -1), dau_xanh(0, Y_N2, 180, -1)]),  # dấu SAU ngã tư: bỏ qua
]
bien_the_1 = []
for lan, dau in DL:
    sai = [k for k in LAN if k != lan]
    bien_the_1.append({'vatThe': dau, 'vung': {'lanDung': vung_lan(lan), 'lanSai1': vung_lan(sai[0]), 'lanSai2': vung_lan(sai[1])}})
BD1 = {'x': 0, 'y': -86, 'goc': 0}
MAU_TRAI, MAU_PHAI = 'CONG7', 'CONG8'     # cổng hai cảm biến màu dưới gầm (số ổ RJ25 trên mạch chủ)
DI_RE, DI_THANG = 12, 10

luu('thu-thach', '01-do-line-cuu-ho', {
    'tieuDe': 'Dò line cứu hộ: dấu xanh ở ngã tư',
    'tieuDeEn': 'Rescue line: green markers at crossings',
    'thuTu': 10,
    'san': 'do-line-cuu-ho',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD1,
    'vung': {
        'lanDung': dict(vung_lan('giua'), ten='làn phải đi', tenEn='the lane to take', an=True),
        'lanSai1': dict(vung_lan('trai'), ten='làn sai', tenEn='wrong lane', an=True),
        'lanSai2': dict(vung_lan('phai'), ten='làn sai', tenEn='wrong lane', an=True),
        'dich': {'x': 0, 'y': Y_DICH - 8, 'rong': 30, 'dai': 22, 'ten': 'dải đỏ về đích', 'tenEn': 'red finish strip', 'an': True},
    },
    'bienThe': bien_the_1,
    'soDo': ['doSangTrai', 'doSangPhai'],
    'nguong': 50,
    'thoiGianToiDa': 120,
    'deBai': ('Trong các cuộc thi robot cứu hộ, robot dò theo vạch đen để vào vùng thảm họa. Đường đi có **ngã tư**, có chỗ **vạch bị đứt**, '
              'và trước ngã tư có thể có **dấu xanh** cho biết phải rẽ hướng nào.\n\n'
              'Luật của sân này:\n\n'
              '- Dấu xanh là ô vuông nhỏ màu xanh lá nằm sát vạch, **ngay trước ngã tư**. Dấu ở **bên trái** vạch: rẽ trái. Dấu ở **bên phải**: rẽ phải. '
              '**Không có dấu**: đi thẳng.\n'
              '- Dấu nằm **sau** ngã tư (xe đã đi qua ngã tư mới gặp) là dấu dành cho xe đi chiều ngược lại: **bỏ qua**.\n'
              '- Vạch đứt dài 10 cm: cứ đi thẳng sẽ gặp lại vạch.\n'
              '- **Dải đỏ** cắt ngang vạch là đích: thấy đỏ thì dừng.\n\n'
              'Mỗi lần bấm Chạy, dấu xanh nằm ở chỗ khác. Xe có **2 mắt dò line** dưới mũi (cách nhau 4 cm, kẹp vạch ở giữa) và '
              '**2 cảm biến màu** dưới gầm, hai bên vạch, ngay sau mắt dò line.'),
    'nguyenLi': ('**Hai loại cảm biến, hai việc.** Mắt dò line TCRT5000 chỉ đo **hồng ngoại** hắt lại: vạch đen hắt ít (số đo dưới 20), nền trắng hắt nhiều '
                 '(trên 85). Mực xanh lá trong suốt với hồng ngoại nên mắt dò line thấy dấu xanh **sáng như nền trắng**, không bị nhầm thành vạch. '
                 'Cảm biến màu TCS34725 có đèn trắng và ba kính lọc đỏ, lục, lam nên phân biệt được **xanh lá** và **đỏ**.\n\n'
                 '**Nhận ra ngã tư.** Vạch rộng 2 cm, hai mắt cách nhau 4 cm nên khi xe bám vạch, hai mắt không bao giờ cùng thấy đen. '
                 'Chỉ khi gặp vạch ngang của ngã tư thì **cả hai** mới cùng đen: đó là lúc đọc dấu xanh. Cảm biến màu đặt ngay sau mắt dò line, '
                 'nên lúc này chúng đang nằm đúng trên chỗ đặt dấu. Đọc dấu **đúng lúc gặp ngã tư** (không đọc trước, không đọc sau) thì '
                 'dấu nằm sau ngã tư tự nhiên bị bỏ qua.\n\n'
                 '**Vạch đứt.** Ở chỗ đứt, cả hai mắt cùng thấy trắng, chương trình cho xe đi thẳng. Vì đoạn vạch trước chỗ đứt dài và thẳng, '
                 'xe đã thẳng hướng nên đi thẳng 10 cm là gặp lại vạch.\n\n'
                 'Nói với học sinh: bạn đi theo vạch kẻ đường, đến ngã tư thì nhìn biển chỉ hướng **đặt trước ngã tư** theo chiều bạn đi. '
                 'Biển ở bên kia ngã tư là cho người đi chiều ngược lại.'),
    'mucTieu': [
        {'loai': 'denVung', 'vung': 'lanDung', 'moTa': 'Đi đúng làn theo dấu xanh'},
        {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở dải đỏ về đích'},
    ],
    'sao': [
        {'moTa': 'Đi đúng làn theo dấu xanh, dừng ở dải đỏ'},
        {'moTa': 'Không lạc sang làn sai, xong trong 60 giây',
         'dieuKien': [{'loai': 'khongVaoVung', 'vung': ['lanSai1', 'lanSai2'], 'moTa': 'Không lạc sang làn sai'},
                      {'loai': 'thoiGianDuoi', 'giay': 60}]},
        {'moTa': 'Dùng cả mắt dò line và cảm biến màu, tối đa 20 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_do_sang', 'tenKhoi': 'độ sáng phản xạ (mắt dò line)', 'tenKhoiEn': 'reflected light (line sensor)'},
                      {'loai': 'dungKhoi', 'khoi': ['sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'cảm biến màu', 'tenKhoiEn': 'colour sensor'},
                      {'loai': 'soKhoiToiDa', 'khoi': 20}]},
    ],
    'goiY': [
        'Bắt đầu bằng dò line 2 mắt trong **lặp lại cho đến khi** thấy đỏ: mắt trái thấy đen (độ sáng < 50) thì rẽ trái, mắt phải thấy đen thì rẽ phải, không thì đi thẳng.',
        {'noiDung': ('Thêm một nhánh **trước** hai nhánh kia: **nếu** mắt trái **và** mắt phải cùng < 50 thì đang ở ngã tư. '
                     'Lúc đó **nếu** cảm biến màu bên trái thấy xanh lá thì đi 12 cm rồi quay trái 90; **nếu không, nếu** bên phải thấy xanh lá '
                     'thì đi 12 cm rồi quay phải 90; **nếu không** thì đi thẳng 10 cm cho qua hẳn ngã tư.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 15 khối: lặp cho đến khi (màu trái thấy đỏ hoặc màu phải thấy đỏ) { nếu trái < 50 và phải < 50 thì '
                     '[nếu màu trái thấy xanh lá thì [đi 12; trái 90] không thì nếu màu phải thấy xanh lá thì [đi 12; phải 90] không thì [đi 10]] '
                     'không thì nếu trái < 50 thì [chạy bánh −12, 25] không thì nếu phải < 50 thì [chạy bánh 25, −12] không thì [chạy bánh 20, 20] }; dừng.'),
         'moSauLanThu': 2},
    ],
})

luu('code-mau', '01-do-line-cuu-ho', {
    'bai': CHANG + '/01-do-line-cuu-ho',
    'tenXe': 'Xe dò line cứu hộ: 2 mắt dò line, 2 cảm biến màu',
    'giaiThichXe': ('Hai mắt dò line TCRT5000 dưới mũi cách nhau 4 cm, kẹp vạch 2 cm ở giữa. Hai cảm biến màu TCS34725 dưới gầm, '
                    'cách giữa 3,5 cm về hai bên và lùi sau mắt dò line 3,35 cm: lúc hai mắt dò line cùng gặp vạch ngang của ngã tư '
                    'thì hai cảm biến màu nằm đúng trên chỗ đặt dấu xanh.'),
    'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': -2}, {'loai': 'doLine', 'x': 2}],
           'gam': [{'loai': 'mau', 'x': -DAU_X, 'z': 9}, {'loai': 'mau', 'x': DAU_X, 'z': 9}], 'tren': [GYRO], 'son': {'khung': '#15803d'}},
    'chuongTrinh': [
        ['lapDen', ['hoac', ['mau', MAU_TRAI, 'RED'], ['mau', MAU_PHAI, 'RED']], [
            ['neu', ['va', ['<', ['sang', 'TRAI'], 50], ['<', ['sang', 'PHAI'], 50]],
             [['neu', ['mau', MAU_TRAI, 'GREEN'], [['di', DI_RE], ['trai', 90]],
               [['neu', ['mau', MAU_PHAI, 'GREEN'], [['di', DI_RE], ['phai', 90]], [['di', DI_THANG]]]]]],
             [['neu', ['<', ['sang', 'TRAI'], 50], [['banh', -12, 25]],
               [['neu', ['<', ['sang', 'PHAI'], 50], [['banh', 25, -12]], [['banh', 20, 20]]]]]]],
        ]],
        ['dung'],
    ],
    'giaiThichCode': ('Dò line hai mắt kẹp vạch. Hai mắt cùng thấy đen là gặp ngã tư: đọc ngay hai cảm biến màu, bên nào thấy xanh lá '
                      'thì đi tới giữa ngã tư rồi quay về bên đó, không có dấu thì đi thẳng qua. Thấy đỏ thì thoát vòng lặp và dừng.'),
    'sao': 3,
})

# ===========================================================================
# Bài 2. Mê cung cứu hộ: lưới 5 × 5 ô 40 cm, ô hố đen, ô xanh dương dừng 5 giây, ô xanh lá là lối ra
# ===========================================================================
O_MC, SO_O, DAY_MC = 40, 5, 3
HUONG = [(0, 1), (1, 0), (0, -1), (-1, 0)]          # lên, phải, xuống, trái (đúng thứ tự quay phải)


def tam_o(c, r):
    return (-80 + O_MC * c, -80 + O_MC * r)


def me_cung(hat):
    """Mê cung hoàn hảo (mỗi hai ô có đúng một đường đi) sinh bằng tìm kiếm theo chiều sâu, hạt giống cố định"""
    rd = random.Random(hat)
    da, ngan, noi = {(0, 0)}, [(0, 0)], set()
    while ngan:
        c = ngan[-1]
        ke = [(c[0] + dx, c[1] + dy) for dx, dy in HUONG
              if 0 <= c[0] + dx < SO_O and 0 <= c[1] + dy < SO_O and (c[0] + dx, c[1] + dy) not in da]
        if not ke:
            ngan.pop()
            continue
        n = rd.choice(ke)
        noi.add(frozenset((c, n)))
        da.add(n)
        ngan.append(n)
    return noi


def chay_thu(noi, ho, ra):
    """Chạy thuật toán của code mẫu trên lưới ô (bàn tay phải, ô hố coi như tường). Trả về số ô đã đi."""
    c, h, bo, buoc = (0, 0), 0, False, 0
    mo = lambda c, h: frozenset((c, (c[0] + HUONG[h][0], c[1] + HUONG[h][1]))) in noi
    for _ in range(300):
        if c == ra:
            return buoc
        if not bo:
            h = (h + 1) % 4
        bo = False
        while not mo(c, h):
            h = (h - 1) % 4
        n = (c[0] + HUONG[h][0], c[1] + HUONG[h][1])
        if n == ho:
            h, bo = (h - 1) % 4, True
            continue
        c, buoc = n, buoc + 1
    raise ValueError('mê cung không ra được')


def tuong_me_cung(noi):
    ds = []
    for c in range(SO_O):
        for r in range(SO_O):
            x, y = tam_o(c, r)
            if c < SO_O - 1 and frozenset(((c, r), (c + 1, r))) not in noi:
                ds.append(hop(x + O_MC / 2, y, DAY_MC, O_MC + DAY_MC, 14, '#78716C'))
            if r < SO_O - 1 and frozenset(((c, r), (c, r + 1))) not in noi:
                ds.append(hop(x, y + O_MC / 2, O_MC + DAY_MC, DAY_MC, 14, '#78716C'))
    return ds


anh = Image.new('RGB', (N, N), (246, 246, 242))
d = ImageDraw.Draw(anh)
for k in range(-100, 101, O_MC):                                    # đường ghép gạch mờ
    d.line([p(k, -100), p(k, 100)], fill=(222, 222, 216), width=2)
    d.line([p(-100, k), p(100, k)], fill=(222, 222, 216), width=2)
d.rectangle(chu_nhat(*tam_o(0, 0), 34, 34), fill=(205, 208, 212))   # ô xuất phát màu bạc
luu_san('me-cung-cuu-ho', anh, 'Mê cung cứu hộ 5 × 5',
        'Sân 200 cm × 200 cm lát 5 × 5 ô gạch, mỗi ô 40 cm. Ô xuất phát màu bạc ở góc dưới trái. '
        'Tường mê cung, ô hố, ô xanh dương và lối ra đổi theo từng nhiệm vụ.')

# (hạt giống mê cung, ô hố, ô xanh dương, lối ra): chọn sao cho thuật toán bàn tay phải đi qua ô xanh dương
# và gặp ô hố đúng một lần trước khi tới lối ra (ô hố là ngõ cụt nên coi như tường vẫn ra được)
MC = [(3, (3, 0), (1, 0), (2, 4)), (5, (3, 0), (2, 2), (4, 4)), (8, (1, 0), (1, 3), (4, 2))]


def vung_o(o, ten, ten_en, rong=O_MC):
    x, y = tam_o(*o)
    return {'x': x, 'y': y, 'rong': rong, 'dai': rong, 'ten': ten, 'tenEn': ten_en}


bien_the_2 = []
for hat, ho, xanh, ra in MC:
    noi = me_cung(hat)
    so_o = chay_thu(noi, ho, ra)
    print('  mê cung hạt %d: bàn tay phải đi %d ô' % (hat, so_o))
    bien_the_2.append({
        'vatThe': tuong_me_cung(noi) + [tam(*tam_o(*ho), 36, 36, '#111111'), tam(*tam_o(*xanh), 36, 36, '#2563EB'),
                                         tam(*tam_o(*ra), 36, 36, '#16A34A')],
        'vung': {'ho': vung_o(ho, 'ô hố', 'hole tile'), 'xanhDuong': vung_o(xanh, 'ô xanh dương', 'blue tile', 30),
                 'loiRa': vung_o(ra, 'lối ra', 'exit', 30)},
    })
hat, ho, xanh, ra = MC[0]
BD2 = {'x': -80, 'y': -80, 'goc': 0}

luu('thu-thach', '02-me-cung-cuu-ho', {
    'tieuDe': 'Mê cung cứu hộ',
    'tieuDeEn': 'Rescue maze',
    'thuTu': 20,
    'san': 'me-cung-cuu-ho',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD2,
    'vung': {'ho': dict(vung_o(ho, 'ô hố', 'hole tile'), an=True),
             'xanhDuong': dict(vung_o(xanh, 'ô xanh dương', 'blue tile', 30), an=True),
             'loiRa': dict(vung_o(ra, 'lối ra', 'exit', 30), an=True)},
    'bienThe': bien_the_2,
    'hienTiaDo': True,
    'thoiGianToiDa': 360,
    'deBai': ('Một tòa nhà bị hư hại, bên trong là **mê cung** các hành lang. Xe cứu hộ phải tự đi từ ô xuất phát (màu bạc, góc dưới trái) '
              'tới **lối ra** (ô xanh lá). Không ai có bản đồ: mỗi lần bấm Chạy là một mê cung khác.\n\n'
              'Trong mê cung có hai loại ô đặc biệt:\n\n'
              '- **Ô hố (màu đen):** sàn bị sập. Xe **không được đi vào**, thấy ô đen phía trước thì phải lùi lại và coi như ở đó có tường.\n'
              '- **Ô xanh dương:** khu vực cần báo cáo. Khi tới giữa ô này, xe phải **dừng 5 giây**.\n\n'
              'Mê cung lát gạch vuông 40 cm. Xe xuất phát ở giữa ô bạc, mũi chỉ lên. Xe có **siêu âm ở mũi** và một **cảm biến màu dưới mũi** '
              '(nhìn mặt sàn trước bánh xe khoảng 10 cm).'),
    'nguyenLi': ('**Thuật toán bàn tay phải.** Trong mê cung mà các bức tường đều nối liền nhau (không có "đảo" tường đứng riêng), '
                 'nếu luôn giữ tay phải chạm tường mà đi thì chắc chắn tới được lối ra. Với lưới ô vuông, quy tắc ở mỗi ô là: '
                 '**thử rẽ phải trước**; phải bị chặn thì thử đi thẳng, rồi rẽ trái, cuối cùng mới quay lại.\n\n'
                 '**Coi ô hố như tường.** Xe đi nửa ô thì cảm biến màu dưới mũi đã nhìn sang ô kế tiếp. Thấy đen thì lùi về, quay trái, '
                 'và ở ô tiếp theo **không rẽ phải nữa** (bên phải lúc đó chính là cái hố). Dùng một **biến** để nhớ điều này: '
                 'biến là "ô nhớ" mang tên, xe ghi số 1 vào khi vừa gặp hố và xoá về 0 khi đã đi tiếp.\n\n'
                 '**Vì sao dùng hai cảm biến?** Siêu âm đo khoảng cách nên thấy tường, nhưng không thấy hố (hố nằm dưới sàn, không có gì dội tiếng vang). '
                 'Cảm biến màu nhìn xuống thấy hố và ô màu, nhưng không biết phía trước có tường. Mỗi cảm biến bù chỗ mù của cái kia.\n\n'
                 'Nói với học sinh: đi trong nhà tối, bạn đưa tay phải lần theo tường. Đến chỗ rẽ thì cứ theo tay phải. '
                 'Chân dò thấy bậc hụt (cái hố) thì lùi lại, coi như đó là tường.'),
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'loiRa', 'moTa': 'Xe tới lối ra'},
    ],
    'sao': [
        {'moTa': 'Xe tới lối ra'},
        {'moTa': 'Không đi vào ô hố, không chạm tường',
         'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'ho'}, {'loai': 'khongChamTuong'}]},
        {'moTa': 'Dừng 5 giây ở ô xanh dương, dùng cả siêu âm lẫn cảm biến màu',
         'dieuKien': [{'loai': 'dungLaiTrongCacVung', 'vung': ['xanhDuong'], 'giay': 4.5, 'moTa': 'Dừng 5 giây ở ô xanh dương'},
                      {'loai': 'dungKhoi', 'khoi': 'sra_khoang_cach', 'tenKhoi': 'khoảng cách siêu âm', 'tenKhoiEn': 'ultrasonic distance'},
                      {'loai': 'dungKhoi', 'khoi': ['sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'cảm biến màu', 'tenKhoiEn': 'colour sensor'}]},
    ],
    'goiY': [
        ('Làm bàn tay phải trước, chưa cần lo hố: **lặp lại cho đến khi** thấy xanh lá { quay phải 90; **lặp lại cho đến khi** khoảng cách > 25 '
         '{ quay trái 90 }; đi 40 }. Ở giữa ô, siêu âm đo tường sát bên cạnh khoảng 6 cm, lối mở thì trên 40 cm.'),
        {'noiDung': ('Thay "đi 40" bằng hai bước: đi 15, nhìn ô phía trước. **Nếu** thấy đen **thì** lùi 15, quay trái 90 và ghi biến `bo_qua_phai` = 1. '
                     '**Không thì** đi nốt 25, và **nếu** thấy xanh dương **thì** đợi 5 giây. Đầu vòng lặp: chỉ quay phải khi `bo_qua_phai` = 0, rồi đặt lại về 0.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 15 khối: đặt bo_qua_phai = 0; lặp cho đến khi thấy xanh lá { nếu bo_qua_phai = 0 thì [quay phải 90]; đặt bo_qua_phai = 0; '
                     'lặp cho đến khi khoảng cách > 25 { quay trái 90 }; đi 15; nếu thấy đen thì [lùi 15; quay trái 90; đặt bo_qua_phai = 1] '
                     'không thì [đi 25; nếu thấy xanh dương thì [đợi 5 giây]] }.'),
         'moSauLanThu': 2},
    ],
})
luu('code-mau', '02-me-cung-cuu-ho', {
    'bai': CHANG + '/02-me-cung-cuu-ho',
    'tenXe': 'Xe cứu hộ: siêu âm mũi, cảm biến màu dưới mũi',
    'giaiThichXe': ('Siêu âm trên giá phía mũi để thấy tường. Cảm biến màu TCS34725 giữa thanh dưới mũi nhìn mặt sàn trước bánh xe: '
                    'đi nửa ô là nó đã nhìn sang ô kế tiếp, nên thấy ô hố trước khi bánh xe tới. Con quay để quay đúng 90°.'),
    'xe': {'sa': [SA_MUI], 'duoi': [{'loai': 'mau', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#0f766e'}},
    'chuongTrinh': [
        ['datBien', 'bo_qua_phai', 0],
        ['lapDen', ['mau', 'GIUA', 'GREEN'], [
            ['neu', ['=', ['bien', 'bo_qua_phai'], 0], [['phai', 90]]],
            ['datBien', 'bo_qua_phai', 0],
            ['lapDen', ['>', ['kc'], 25], [['trai', 90]]],
            ['di', 15],
            ['neu', ['mau', 'GIUA', 'BLACK'], [['lui', 15], ['trai', 90], ['datBien', 'bo_qua_phai', 1]],
             [['di', 25], ['neu', ['mau', 'GIUA', 'BLUE'], [['nghi', 5]]]]],
        ]],
    ],
    'giaiThichCode': ('Bàn tay phải theo từng ô: thử rẽ phải, bị chặn thì quay trái tới khi phía trước thông, đi nửa ô nhìn ô kế tiếp. '
                      'Ô kế là hố thì lùi về, quay trái và nhớ (biến bo_qua_phai) không rẽ phải ở lượt sau. Không thì đi hết ô; '
                      'ô xanh dương thì dừng 5 giây. Thấy xanh lá (lối ra) thì thoát vòng lặp.'),
    'sao': 3,
})

# ===========================================================================
# Bài 3. Võ đài sumo: đẩy robot đối thủ ra khỏi vòng
# ===========================================================================
R_VONG, VIEN = 60, 5            # bán kính võ đài (tính cả viền trắng), bề rộng viền trắng
anh = Image.new('RGB', (N, N), (96, 104, 112))                 # sàn nhà thi đấu xám
d = ImageDraw.Draw(anh)
d.ellipse(tron(0, 0, R_VONG), fill=(250, 250, 250))             # viền trắng
d.ellipse(tron(0, 0, R_VONG - VIEN), fill=(24, 24, 24))         # mặt võ đài đen
for y in (-12, 12):                                             # hai vạch xuất phát màu nâu (kênh lớn nhất ≤ 120)
    d.rectangle(chu_nhat(0, y, 20, 2), fill=(110, 70, 40))
luu_san('vo-dai-sumo', anh, 'Võ đài sumo robot',
        'Sân 200 cm × 200 cm. Giữa sân là võ đài tròn đường kính 120 cm: mặt đen, viền trắng rộng 5 cm. '
        'Hai vạch nâu ở giữa là chỗ hai robot đứng chờ hiệu lệnh.')

DOI_THU = {'mass': 300, 'friction': 0.6, 'restitution': 0, 'dampLinear': 0.2, 'dampAngular': 0.4}
CAO_DT = 9


def doi_thu(x, y):
    """Robot đối thủ hình trụ (tiếng vang siêu âm dội thẳng về từ mọi hướng): không tự chạy, có ma sát với sàn"""
    return {'type': 'cylinder', 'position': [x, y, CAO_DT / 2], 'size': [CAO_DT, 15], 'color': '#B91C1C',
            'physicsOptions': DOI_THU, 'castShadows': False, 'receiveShadows': False, 'ten': 'robot đối thủ', 'tenEn': 'opponent robot'}


BD3 = {'x': 0, 'y': -12, 'goc': 0}
VT_DOI_THU = [(0, 30), (32, 10), (-28, 18), (30, -30), (-34, -22)]

luu('thu-thach', '03-vo-dai-sumo', {
    'tieuDe': 'Võ đài sumo',
    'tieuDeEn': 'Robot sumo ring',
    'thuTu': 30,
    'san': 'vo-dai-sumo',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD3,
    'vatThe': [],
    'bienThe': [{'vatThe': [doi_thu(*v)]} for v in VT_DOI_THU],
    'hienTiaDo': True,
    'thoiGianToiDa': 60,
    'deBai': ('**Sumo robot** là môn thi lâu đời và đơn giản nhất: hai robot trên một võ đài tròn, robot nào **đẩy được đối thủ ra khỏi vòng** '
              'trước thì thắng.\n\n'
              'Trên võ đài có một **robot đối thủ màu đỏ** đứng yên (nó chưa được lập trình). Mỗi lần bấm Chạy, đối thủ đứng ở một chỗ khác, '
              'có khi ở sau lưng xe. Hãy cho xe **tự tìm** đối thủ, **lao tới đẩy nó ra khỏi võ đài**, nhưng **xe của bạn không được ra khỏi vòng**.\n\n'
              'Võ đài đường kính 120 cm, mặt đen, viền trắng rộng 5 cm. Xe có **siêu âm ở mũi** và một **mắt dò line dưới mũi**.'),
    'nguyenLi': ('**Lực đẩy và ma sát.** Muốn đẩy đối thủ trượt đi, lực đẩy của xe phải lớn hơn **lực ma sát** giữa đối thủ và mặt sàn. '
                 'Ma sát trượt tỉ lệ với trọng lượng: F = μ·m·g. Đối thủ ở đây nặng 300 g, μ ≈ 0,6, nên cần đẩy khoảng 1,8 N. '
                 'Xe đẩy được vì bánh cao su của xe bám sàn tốt hơn (μ ≈ 1) và xe nặng hơn đối thủ. '
                 'Vì vậy trong luật thi sumo, khối lượng và kích thước robot bị giới hạn: robot nặng hơn có lợi thế.\n\n'
                 '**Hai cảm biến, hai câu hỏi.** Siêu âm trả lời "đối thủ ở đâu?" (quay tại chỗ tới khi đo được vật gần). '
                 'Mắt dò line nhìn xuống trả lời "mình sắp ra khỏi võ đài chưa?": mặt võ đài đen hắt rất ít hồng ngoại (số đo khoảng 10), '
                 'viền trắng hắt nhiều (khoảng 90). Gặp trắng là phải lùi ngay.\n\n'
                 '**Chọn ngưỡng siêu âm.** Xe đứng gần tâm, đối thủ trong vòng cách cảm biến khoảng dưới 50 cm; tường sân cách từ 75 cm trở lên. '
                 'Ngưỡng 50 cm vừa thấy đối thủ, vừa không nhầm với tường.\n\n'
                 '**Đẩy trượt thì làm lại.** Mũi xe chạm lệch tâm thì đối thủ xoay và trượt sang bên. Không ai đẩy trúng mọi lần, '
                 'nên chương trình tốt **lặp lại**: tìm, đẩy, lùi, rồi tìm lần nữa.\n\n'
                 'Nói với học sinh: bạn đẩy một cái thùng nặng trên sàn, thùng càng nặng càng khó đẩy. '
                 'Đi giày đế cao su (bám) đẩy dễ hơn đi tất (trơn). Robot sumo cũng vậy.'),
    'mucTieu': [
        {'loai': 'vatTheRaKhoiVong', 'vatThe': 0, 'tam': [0, 0], 'banKinh': R_VONG,
         'moTa': 'Đẩy robot đối thủ ra khỏi võ đài'},
    ],
    'sao': [
        {'moTa': 'Đẩy robot đối thủ ra khỏi võ đài'},
        {'moTa': 'Xe không ra khỏi võ đài, xong trong 30 giây',
         'dieuKien': [{'loai': 'oTrongVong', 'tam': [0, 0], 'banKinh': R_VONG, 'moTa': 'Xe không ra khỏi võ đài'},
                      {'loai': 'thoiGianDuoi', 'giay': 30}]},
        {'moTa': 'Dùng cả siêu âm lẫn mắt dò line, tối đa 10 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_khoang_cach', 'tenKhoi': 'khoảng cách siêu âm', 'tenKhoiEn': 'ultrasonic distance'},
                      {'loai': 'dungKhoi', 'khoi': ['sra_do_sang', 'sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'mắt dò line', 'tenKhoiEn': 'line sensor'},
                      {'loai': 'soKhoiToiDa', 'khoi': 10}]},
    ],
    'goiY': [
        'Bật "Hiện tia đo của cảm biến". Cho xe **quay mãi** sang phải và xem số đo siêu âm thay đổi thế nào khi tia quét qua đối thủ.',
        {'noiDung': ('Tìm đối thủ: **quay mãi** sang phải, **đợi đến khi** khoảng cách < 50, rồi **chạy tới mãi**. '
                     'Không để xe lao ra ngoài: **đợi đến khi** độ sáng phản xạ > 60 (mắt dưới mũi chạm viền trắng) rồi đẩy thêm vài cm và **lùi**.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 8 khối: đặt tốc độ 30 %; **lặp lại 2 lần** { quay mãi sang phải; đợi đến khi khoảng cách < 50; chạy tới mãi; '
                     'đợi đến khi độ sáng > 60; đi thêm 6 cm cho đối thủ qua hẳn mép; lùi 25 cm }.'),
         'moSauLanThu': 2},
    ],
})
luu('code-mau', '03-vo-dai-sumo', {
    'bai': CHANG + '/03-vo-dai-sumo',
    'tenXe': 'Xe sumo: siêu âm mũi, mắt dò line dưới mũi',
    'giaiThichXe': ('Siêu âm trên giá phía mũi, đặt thấp (5,6 cm) để thấy đối thủ thấp. Một mắt dò line giữa thanh dưới mũi nhìn '
                    'mặt võ đài: gặp viền trắng là mũi xe đã ra tới mép.'),
    'xe': {'sa': [SA_MUI], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#1e3a8a'}},
    'chuongTrinh': [['toc', 30], ['lap', 2, [['xoay', 'PHAI'], ['cho', ['<', ['kc'], 50]], ['chay'],
                                           ['cho', ['>', ['sang', 'GIUA'], 60]], ['di', 6], ['lui', 25]]]],
    'giaiThichCode': ('Quay sang phải tới khi siêu âm thấy vật gần hơn 50 cm (đối thủ), lao tới đẩy cho tới khi mắt dưới mũi gặp viền '
                      'trắng, đẩy thêm 6 cm cho đối thủ qua hẳn mép, rồi lùi vào giữa võ đài. Làm hai lần, vì lần đầu có thể đẩy sượt.'),
    'sao': 3,
})

# ===========================================================================
# Bài 4. Thảm nhiệm vụ: đưa kiện hàng về đúng vùng màu
# ===========================================================================
anh = Image.new('RGB', (N, N), (238, 238, 232))
d = ImageDraw.Draw(anh)
X_KIEN, Y_KIEN, CANH = 0, -20, 8           # kiện hàng (khối lập phương) đứng giữa thảm
VUNG_MAU = {'RED': (-72, Y_KIEN), 'GREEN': (0, 62), 'BLUE': (72, Y_KIEN)}
MAU_VE = {'RED': (214, 48, 48), 'GREEN': (34, 160, 80), 'BLUE': (37, 99, 205)}
MAU_KIEN = {'RED': '#DC2626', 'GREEN': '#16A34A', 'BLUE': '#2563EB'}
TEN_MAU = {'RED': ('đỏ', 'red'), 'GREEN': ('xanh lá', 'green'), 'BLUE': ('xanh dương', 'blue')}
for k, (x, y) in VUNG_MAU.items():
    d.rectangle(chu_nhat(x, y, 44, 44), fill=MAU_VE[k])
    d.rectangle(chu_nhat(x, y, 36, 36), fill=tuple(min(255, c + 60) for c in MAU_VE[k]))
d.rectangle(chu_nhat(0, -80, 30, 30), outline=(40, 40, 40), width=3 * PX // 2)       # ô xuất phát
d.rectangle(chu_nhat(X_KIEN, Y_KIEN, 14, 14), outline=(150, 150, 150), width=PX)     # chỗ đặt kiện hàng
luu_san('tham-phan-loai', anh, 'Thảm nhiệm vụ phân loại',
        'Sân 200 cm × 200 cm. Ô xuất phát ở giữa cạnh dưới, kiện hàng đặt ở giữa thảm. Ba vùng giao hàng: đỏ bên trái, '
        'xanh lá phía trên, xanh dương bên phải.')

KIEN_VL = {'mass': 80, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.6}
BD4 = {'x': 0, 'y': -80, 'goc': 0}


def kien(mau):
    return hop(X_KIEN, Y_KIEN, CANH, CANH, CANH, MAU_KIEN[mau], KIEN_VL, ten=('kiện hàng', 'parcel'))


bien_the_4 = []
for mau in ('RED', 'GREEN', 'BLUE'):
    x, y = VUNG_MAU[mau]
    bien_the_4.append({'vatThe': [kien(mau)],
                       'vung': {'dich': {'x': x, 'y': y, 'rong': 44, 'dai': 44,
                                         'ten': 'vùng ' + TEN_MAU[mau][0], 'tenEn': TEN_MAU[mau][1] + ' zone'}}})

Y_DOC = -45                                  # chỗ xe dừng đọc màu (mặt kiện hàng cách cảm biến ~8 cm)
VONG = 25                                    # đi vòng sang bên kiện hàng
DAY_NGANG = 50                               # quãng đẩy sang trái/phải
DAY_LEN = 75                                 # quãng đẩy lên trên


def day_ngang(re_dau, re_cuoi):
    # đứng dưới kiện hàng → vòng sang bên kia → quay mặt về vùng đích → đẩy
    return [[re_dau, 90], ['di', VONG], [re_cuoi, 90], ['di', Y_KIEN - Y_DOC], [re_cuoi, 90], ['di', VONG + DAY_NGANG]]


luu('thu-thach', '04-tham-phan-loai', {
    'tieuDe': 'Thảm nhiệm vụ: phân loại kiện hàng',
    'tieuDeEn': 'Mission mat: sort the parcel',
    'thuTu': 40,
    'san': 'tham-phan-loai',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD4,
    'vung': {'dich': {'x': VUNG_MAU['RED'][0], 'y': VUNG_MAU['RED'][1], 'rong': 44, 'dai': 44, 'ten': 'vùng cùng màu', 'tenEn': 'zone of the same colour', 'an': True}},
    'bienThe': bien_the_4,
    'thoiGianToiDa': 60,
    'deBai': ('Ở nhiều cuộc thi robot, sân là một **tấm thảm in** có các vùng màu, trên thảm đặt những vật mà robot phải **mang hay đẩy về đúng chỗ** '
              'trong thời gian giới hạn. Vị trí vật biết trước, nhưng **màu của vật bốc thăm ngay trước lượt thi**, nên robot phải tự nhìn và tự quyết định.\n\n'
              'Giữa thảm có một **kiện hàng** hình lập phương cạnh 8 cm, màu đỏ, xanh lá hoặc xanh dương (mỗi lần bấm Chạy một màu). '
              'Hãy cho xe **đọc màu kiện hàng** rồi **đẩy nó vào vùng cùng màu**: đỏ bên trái, xanh lá phía trên, xanh dương bên phải.\n\n'
              'Số đo: xe xuất phát ở tâm ô xuất phát (cách mép dưới sân 20 cm), mũi chỉ lên. Kiện hàng cách điểm giữa hai bánh của xe 60 cm '
              'về phía trước. Tâm vùng đỏ và vùng xanh dương cách tâm kiện hàng 72 cm sang trái, sang phải; tâm vùng xanh lá cách 82 cm lên trên. '
              'Xe có **cảm biến màu nhìn xa** gắn ở giá phía mũi, nhìn thẳng ra trước.'),
    'nguyenLi': ('**Cảm biến màu nhìn màu thế nào?** Cảm biến có một đèn LED trắng chiếu ra và một chip đo ánh sáng hắt về qua **ba kính lọc**: '
                 'đỏ, lục, lam (R, G, B). Vật màu đỏ hắt mạnh ánh sáng đỏ và hấp thụ gần hết lục, lam, nên kênh R lớn nhất. '
                 'Vật xanh lá thì kênh G lớn nhất, xanh dương thì kênh B. Mắt người cũng có ba loại tế bào hình nón nhạy với ba vùng màu này.\n\n'
                 '**Rẽ nhánh nhiều hướng.** Có ba khả năng, nên dùng khối **nếu … thì … nếu không, nếu … thì … nếu không** (lồng hai khối "nếu"): '
                 'đỏ thì làm việc A, không đỏ mà xanh lá thì làm việc B, còn lại (xanh dương) làm việc C. Không cần hỏi "có phải xanh dương không" '
                 'vì chỉ còn một khả năng.\n\n'
                 '**Đẩy vật cho thẳng.** Muốn kiện hàng đi sang trái, xe phải đứng **bên phải** nó và đẩy sang trái: lực đẩy nằm trên đường nối '
                 'xe với tâm vật thì vật trượt thẳng, lệch sang một bên thì vật bị xoay và trượt khỏi mũi xe. Vì vậy xe phải **đi vòng** ra sau kiện hàng trước khi đẩy.\n\n'
                 'Nói với học sinh: bạn đẩy một hộp sữa trên bàn bằng một ngón tay. Đẩy đúng giữa thì hộp đi thẳng, đẩy lệch sang góc thì hộp xoay.'),
    'mucTieu': [
        {'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'dich', 'moTa': 'Kiện hàng nằm trong vùng cùng màu'},
    ],
    'sao': [
        {'moTa': 'Kiện hàng nằm trong vùng cùng màu'},
        {'moTa': 'Không chạm tường, xong trong 30 giây',
         'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': 30}]},
        {'moTa': 'Dùng cảm biến màu và khối "nếu … thì … không thì", tối đa 20 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'cảm biến màu', 'tenKhoiEn': 'colour sensor'},
                      {'loai': 'dungKhoi', 'khoi': 'controls_if', 'tenKhoi': '"nếu … thì … không thì"', 'tenKhoiEn': '"if … then … else"'},
                      {'loai': 'soKhoiToiDa', 'khoi': 20}]},
    ],
    'goiY': [
        'Làm trường hợp **xanh lá** trước (dễ nhất): đi tới đọc màu, rồi đẩy thẳng lên. Sau đó mới làm trường hợp đỏ.',
        {'noiDung': ('Đi tới 35 cm (mũi xe còn cách kiện hàng vài cm). **Nếu** thấy màu đỏ **thì** đi vòng sang phải kiện hàng rồi đẩy sang trái: '
                     'quay phải 90, đi 25, quay trái 90, đi 25, quay trái 90, đi 75. **Nếu không**, **nếu** thấy xanh lá **thì** đi tới 75 cm. '
                     '**Nếu không** (xanh dương) làm giống trường hợp đỏ nhưng đổi trái thành phải.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 16 khối: đi 35; nếu thấy đỏ thì [phải 90, đi 25, trái 90, đi 25, trái 90, đi 75] không thì '
                     '[nếu thấy xanh lá thì [đi 75] không thì [trái 90, đi 25, phải 90, đi 25, phải 90, đi 75]].'),
         'moSauLanThu': 2},
    ],
})
luu('code-mau', '04-tham-phan-loai', {
    'bai': CHANG + '/04-tham-phan-loai',
    'tenXe': 'Xe giao hàng có cảm biến màu nhìn xa',
    'giaiThichXe': ('Cảm biến màu nhìn xa (TCS34725 có thấu kính) trên giá phía mũi, nhìn thẳng ra trước để đọc màu mặt kiện hàng. '
                    'Con quay giúp quay đúng 90° khi đi vòng.'),
    'xe': {'sa': [{'gia': 'truoc', 'loai': 'mauXa', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#7c3aed'}},
    'chuongTrinh': [['di', Y_DOC - BD4['y']],
                    ['neu', ['mau', 'GIUA', 'RED'], day_ngang('phai', 'trai'),
                     [['neu', ['mau', 'GIUA', 'GREEN'], [['di', DAY_LEN]], day_ngang('trai', 'phai')]]]],
    'giaiThichCode': ('Đi tới đọc màu. Đỏ: vòng sang phải kiện hàng, quay mặt sang trái, đẩy vào vùng đỏ. Xanh lá: đẩy thẳng lên. '
                      'Còn lại (xanh dương): vòng sang trái, đẩy sang phải.'),
    'sao': 3,
})

# ===========================================================================
# Bài 5. Đường đua dò line: bám mép vạch bằng lái tỉ lệ (chữ P trong PID), chấm theo thời gian
# ===========================================================================
NET5 = 3                                     # vạch rộng 3 cm: mắt bám MÉP vạch, lệch vào trong 3 cm mới lạc sang mép kia
XP5 = (-70, -82)                             # đầu vạch
# Tim đường: ('thang', dài) hoặc ('cua', bán kính, góc; dương = cua phải)
DUONG5 = [('thang', 122), ('cua', 30, 90), ('thang', 80), ('cua', 25, 180), ('thang', 30), ('cua', 20, -90), ('thang', 10),
          ('cua', 20, -90), ('thang', 20), ('cua', 20, 90), ('cua', 20, 90), ('thang', 50)]
SS5 = 4                                      # vẽ to gấp 4 rồi thu nhỏ cho mép cong mịn


def tim_duong(xp, duong, buoc=0.25):
    """Các điểm (x, y, hướng) dọc tim đường, cách nhau khoảng `buoc` cm"""
    x, y, h = xp[0], xp[1], 0.0
    ds = [(x, y, h)]
    for doan in duong:
        dai = doan[1] if doan[0] == 'thang' else math.radians(abs(doan[2])) * doan[1]
        n = max(1, round(dai / buoc))
        cong = 0 if doan[0] == 'thang' else doan[2] / n
        for _ in range(n):
            g = math.radians(h + cong / 2)
            x, y, h = x + math.sin(g) * dai / n, y + math.cos(g) * dai / n, h + cong
            ds.append((x, y, h))
    return ds


TIM5 = tim_duong(XP5, DUONG5)
DAI5 = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(TIM5, TIM5[1:]))
DAI5_M = ('%.1f' % (DAI5 / 100)).replace('.', ',')
X_DICH5, Y_DICH5 = TIM5[-1][0], TIM5[-1][1]
print('  đường đua dài %.0f cm, cuối ở (%.1f, %.1f)' % (DAI5, X_DICH5, Y_DICH5))
anh = Image.new('RGB', (N * SS5, N * SS5), (250, 250, 248))
d = ImageDraw.Draw(anh)
r = NET5 / 2 * PX * SS5
for x, y, _ in TIM5:
    a, b = p(x, y)
    d.ellipse([a * SS5 - r, b * SS5 - r, a * SS5 + r, b * SS5 + r], fill=DEN)
d.rectangle([v * SS5 for v in chu_nhat(X_DICH5, Y_DICH5, 4, 24)], fill=DEN)            # vạch đích cắt ngang
anh = anh.resize((N, N), Image.LANCZOS)
luu_san('duong-dua-toc-do', anh, 'Đường đua dò line',
        'Sân 200 cm × 200 cm nền trắng, một vạch đen rộng 3 cm dài khoảng %s m: đoạn thẳng dài, cua rộng, cua chữ U và '
        'khúc chữ S gắt. Vạch ngang dày ở cuối đường là đích.' % DAI5_M)


BD5 = {'x': XP5[0] + NET5 / 2, 'y': XP5[1] - 4, 'goc': 0}       # mắt giữa nằm đúng trên mép phải của vạch
V5, K5 = 60, 0.6                             # tốc độ chung (%) và hệ số lái của code mẫu
LECH = ['bien', 'lệch']


def moc(x, y, rong, dai, i):
    return {'x': x, 'y': y, 'rong': rong, 'dai': dai, 'ten': 'mốc %d' % i, 'tenEn': 'checkpoint %d' % i, 'an': True}


luu('thu-thach', '05-duong-dua-do-line', {
    'tieuDe': 'Đường đua dò line',
    'tieuDeEn': 'Line-following race',
    'thuTu': 50,
    'san': 'duong-dua-toc-do',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD5,
    'vung': {
        # mốc ẩn dọc đường: phải đi hết đường, không cắt ngang từ chỗ xuất phát sang đích
        'moc1': moc(0, 70, 24, 30, 1), 'moc2': moc(62, 45, 30, 24, 2), 'moc3': moc(-8, -5, 30, 24, 3), 'moc4': moc(48, -50, 30, 24, 4),
        'dich': {'x': -10, 'y': Y_DICH5, 'rong': 30, 'dai': 24, 'ten': 'vạch đích', 'tenEn': 'finish line', 'an': True},
    },
    'soDo': ['doSangGiua', 'doSangPhai'],
    'nguong': 50,
    'thoiGianToiDa': 90,
    'deBai': ('Thi dò line tốc độ: xe nào chạy **hết đường đua nhanh nhất** mà không lạc khỏi vạch thì thắng. '
              'Đường dài khoảng %s m, có đoạn thẳng dài, cua chữ U và khúc chữ S. **Vạch ngang dày** ở cuối là đích: xe phải dừng ở đó.\n\n'
              'Xe có 2 mắt dò line dưới mũi:\n\n'
              '- **Mắt giữa** nằm đúng trên **mép phải** của vạch đen. Lệch sang phải thì thấy trắng (số đo lớn), lệch sang trái thì thấy đen (số đo nhỏ).\n'
              '- **Mắt phải** nằm trên nền trắng. Chỉ ở vạch đích thì **cả hai mắt** mới cùng thấy đen.\n\n'
              'Bắt đầu bằng cách lái **bật/tắt** (thấy trắng thì rẽ trái, thấy đen thì rẽ phải), rồi thử cách lái **tỉ lệ**: lệch ít lái ít, lệch nhiều lái nhiều.'
              % DAI5_M),
    'nguyenLi': ('**Lái bật/tắt.** Xe chỉ biết "trắng" hay "đen", nên lần nào cũng bẻ lái hết cỡ, kể cả khi chỉ lệch 1 mm. Xe đi ngoằn ngoèo quanh mép vạch.\n\n'
                 '**Lái tỉ lệ.** Vùng mắt nhìn thấy là một đốm nhỏ. Khi đốm nằm nửa trên vạch, nửa trên nền thì số đo ở khoảng giữa, '
                 'nên số đo cho biết xe **lệch bao nhiêu**, không chỉ lệch về bên nào. Tính:\n\n'
                 '- lệch = độ sáng − 50\n'
                 '- bánh trái = tốc độ − k × lệch\n'
                 '- bánh phải = tốc độ + k × lệch\n\n'
                 'Đi đúng mép thì lệch gần 0, hai bánh chạy gần đều. Số **k** gọi là hệ số lái: k quá nhỏ thì không kịp ôm cua, k quá lớn thì xe lại lắc như lái bật/tắt.\n\n'
                 '**Vì sao không chạy hết tốc độ?** Mỗi vòng lặp máy mất một khoảng thời gian để đọc cảm biến. Xe chạy càng nhanh thì giữa hai lần đọc '
                 'đi được càng xa, đến cua có thể đã trượt khỏi vạch rồi mới biết.\n\n'
                 'Nói với học sinh: khi đi xe đạp, lệch một chút bạn chỉ nghiêng tay lái một chút. Nếu lần nào cũng bẻ lái thật mạnh, xe sẽ loạng choạng.'),
    'mucTieu': [
        {'loai': 'quaCacVung', 'vung': ['moc1', 'moc2', 'moc3', 'moc4'], 'theoThuTu': True, 'moTa': 'Đi hết đường đua, không đi tắt'},
        {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở vạch đích'},
    ],
    'sao': [
        {'moTa': 'Đi hết đường đua và dừng ở vạch đích'},
        {'moTa': 'Về đích trong 30 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 30}]},
        {'moTa': 'Lái tỉ lệ (dùng khối phép tính) và về đích trong 20 giây',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'math_arithmetic', 'tenKhoi': 'phép tính (+ − × ÷)', 'tenKhoiEn': 'arithmetic (+ − × ÷)'},
                      {'loai': 'thoiGianDuoi', 'giay': 20}]},
    ],
    'goiY': [
        ('Làm bản bật/tắt trước: **lặp lại cho đến khi** mắt phải < 50 **và** mắt giữa < 50. Trong vòng lặp, **nếu** mắt giữa > 50 thì chạy bánh 30, 70, '
         '**không thì** chạy bánh 70, 30. Hết vòng lặp thì dừng.'),
        {'noiDung': ('Đổi sang lái tỉ lệ: tạo biến **lệch**. Đầu mỗi vòng lặp, đặt lệch = độ sáng mắt giữa − 50. Bánh trái chạy (tốc độ − k × lệch), '
                     'bánh phải chạy (tốc độ + k × lệch). Thử tốc độ 40, k = 0,4 trước, rồi tăng dần cả hai.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 4 khối: lặp cho đến khi (phải < 50 và giữa < 50) { đặt lệch = giữa − 50; chạy bánh (60 − 0,6 × lệch), (60 + 0,6 × lệch) }; dừng.'),
         'moSauLanThu': 2},
    ],
})
luu('code-mau', '05-duong-dua-do-line', {
    'bai': CHANG + '/05-duong-dua-do-line',
    'tenXe': 'Xe đua dò line: 2 mắt bám mép vạch',
    'giaiThichXe': ('Hai mắt dò line TCRT5000 dưới mũi: mắt giữa nằm trên mép phải của vạch để đo xe lệch bao nhiêu, mắt phải cách 3 cm '
                    'nằm trên nền trắng để nhận ra vạch đích. Mắt đặt xa trục bánh nên thấy khúc cua trước khi bánh xe tới đó.'),
    'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': 0}, {'loai': 'doLine', 'x': 3}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#dc2626'}},
    'chuongTrinh': [
        ['lapDen', ['va', ['<', ['sang', 'PHAI'], 50], ['<', ['sang', 'GIUA'], 50]], [
            ['datBien', 'lệch', ['-', ['sang', 'GIUA'], 50]],
            ['banh', ['-', V5, ['*', K5, LECH]], ['+', V5, ['*', K5, LECH]]],
        ]],
        ['dung'],
    ],
    'giaiThichCode': ('Mỗi vòng lặp đo xe lệch khỏi mép vạch bao nhiêu (độ sáng − 50), rồi chia tốc độ cho hai bánh theo số đo đó: lệch ít lái ít, '
                      'lệch nhiều lái nhiều. Khi cả hai mắt cùng thấy đen là tới vạch đích thì dừng.'),
    'ghiChu': 'Máy yếu đọc cảm biến thưa hơn nên xe dễ lạc ở cua. Khi đó giảm tốc độ xuống 40 và k xuống 0,4.',
    'sao': 3,
})

with open(os.path.join(GOC, 'thu-thach', CHANG, 'chang.json'), 'w', encoding='utf-8') as f:
    json.dump({
        'thuTu': 120,
        'ten': 'Chặng 10 · Sân thi robot',
        'tenEn': 'Stage 10 · Robot competition fields',
        'moTa': ('Hai mươi hai sân dựng theo tinh thần các cuộc thi robot cho học sinh: dò line cứu hộ có dấu xanh ở ngã rẽ, mê cung cứu hộ '
                 'có ô hố và ô màu, võ đài sumo, thảm nhiệm vụ đưa khối về đúng vùng màu, đường đua dò line tốc độ, vòng quanh ba cột, mê cung vạch, '
                 'xe tự lái né cột màu, mặt bàn không thành, gom lon vào gôn, đường đua hai vạch biên, chữa cháy, '
                 'cứu nạn nhân, dốc và bập bênh, đá bóng, chuột mê cung, đẩy bóng sang sân bạn, rượt đuổi, bàn gom hàng, thổi tắt nến, con lăn gom khối, thả hộp cứu thương. Dành cho học sinh muốn luyện thi.'),
        'moTaEn': ('Twenty-two fields in the spirit of student robot competitions: rescue line with green turn markers, rescue maze with '
                   'holes and coloured tiles, sumo ring, mission mat sorting blocks by colour, line-following race, three-post loop, line maze, '
                   'self-driving car with colour pillars, table with no edge, cans into the goal, '
                   'two-edge race, firefighting, victim rescue, ramp and seesaw, soccer, micromouse, ball pushing, pursuit, cargo table, candle blowing, intake rollers, rescue kit drop. For students training for contests.'),
        'moKhoaTuanTu': False,
    }, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('Đã sinh chặng', CHANG)
