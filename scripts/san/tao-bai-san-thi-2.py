# Sinh 5 bài đợt 2 của chặng 10 "Sân thi robot": vòng quanh ba cột, mê cung vạch, xe tự lái né cột màu,
# mặt bàn không thành, gom lon vào gôn. Mỗi bài có sân, tệp bài và code mẫu.
# Chạy: python3 scripts/san/tao-bai-san-thi-2.py   (chạy luôn tao-bai-san-thi.py vì dùng chung hàm)
#
# Cũng như đợt 1: chỉ theo tinh thần thể lệ, bố cục, cỡ sân và luật chấm là thiết kế riêng.
# Nguồn tham khảo và cách dạy: docs/bai-san-thi-robot.md.
import importlib.util, json, os, random
from PIL import Image, ImageDraw

DAY = os.path.dirname(os.path.abspath(__file__))
_mo_ta = importlib.util.spec_from_file_location('san_thi', os.path.join(DAY, 'tao-bai-san-thi.py'))
T = importlib.util.module_from_spec(_mo_ta)
_mo_ta.loader.exec_module(T)
luu, hop, tam, GOC, CHANG, PX, GYRO, SA_MUI = T.luu, T.hop, T.tam, T.GOC, T.CHANG, T.PX, T.GYRO, T.SA_MUI
TRANG, DEN = (250, 250, 248), (20, 20, 20)


class San:
    """Ảnh nền sân rong × dai (cm), gốc ở tâm, y lên trên"""

    def __init__(self, rong, dai, nen=TRANG):
        self.rong, self.dai = rong, dai
        self.anh = Image.new('RGB', (rong * PX, dai * PX), nen)
        self.d = ImageDraw.Draw(self.anh)

    def p(self, x, y):
        return ((self.rong / 2 + x) * PX, (self.dai / 2 - y) * PX)

    def o(self, x, y, rong, dai, **k):
        self.d.rectangle([*self.p(x - rong / 2, y + dai / 2), *self.p(x + rong / 2, y - dai / 2)], **k)

    def tron(self, x, y, r, **k):
        self.d.ellipse([*self.p(x - r, y + r), *self.p(x + r, y - r)], **k)

    def luu(self, ten, ten_san, mo_ta, tuong=True):
        thu_muc = os.path.join(GOC, 'san', ten)
        os.makedirs(thu_muc, exist_ok=True)
        self.anh.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
        with open(os.path.join(thu_muc, 'world.json'), 'w', encoding='utf-8') as f:
            json.dump({
                'worldName': 'custom', 'tenSan': ten_san, 'moTaSan': mo_ta,
                'options': {
                    'imageURL': 'san-robot-ao/san/%s/nen.png' % ten, 'groundType': 'box', 'imageScale': 2,
                    'uScale': 1, 'vScale': 1, 'wall': tuong, 'wallHeight': 7.7, 'wallThickness': 4.5,
                    'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0,
                    'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
                },
            }, f, ensure_ascii=False, indent=2)
            f.write('\n')


def vung(x, y, rong, dai, ten=None, ten_en=None, an=True):
    v = {'x': x, 'y': y, 'rong': rong, 'dai': dai}
    if ten:
        v['ten'], v['tenEn'] = ten, ten_en
        if an:
            v['an'] = True
    return v


def tru(x, y, duong_kinh, cao, mau, vat_li, ten):
    return {'type': 'cylinder', 'position': [x, y, cao / 2], 'size': [cao, duong_kinh], 'color': mau, 'physicsOptions': vat_li,
            'castShadows': False, 'receiveShadows': False, 'ten': ten[0], 'tenEn': ten[1]}


def khoi(loai, ten, ten_en, **k):
    return dict({'loai': 'dungKhoi', 'khoi': loai, 'tenKhoi': ten, 'tenKhoiEn': ten_en}, **k)


BIEN = lambda ten: ['bien', ten]


# ===========================================================================
# Bài 6. Vòng quanh ba cột: chạy cung tròn bằng hai bánh khác tốc độ
# ===========================================================================
R6 = 22                                         # bán kính cung quanh cột (tâm cột tới giữa hai bánh)
COT = [(-50, -30), (50, -30), (0, 57)]          # ba đỉnh tam giác đều cạnh 100 cm
X6 = COT[0][0] + R6                             # -28: chạy lên sát bên phải cột 1
BD6 = {'x': X6, 'y': -80, 'goc': 0}
s = San(200, 200)
for i, (x, y) in enumerate(COT):
    s.tron(x, y, R6, outline=(196, 206, 218), width=PX // 2)
s.o(X6, -92, 26, 3, fill=(37, 99, 205))
s.o(19, -76, 30, 30, outline=(22, 130, 70), width=PX)
s.luu('vong-quanh-ba-cot', 'Vòng quanh ba cột',
      'Sân 200 cm × 200 cm nền trắng. Ba cột cam đứng ở ba đỉnh tam giác đều cạnh 100 cm: cột 1 bên trái, cột 2 bên phải, cột 3 phía trên. '
      'Vòng tròn mờ bán kính 22 cm quanh mỗi cột là đường gợi ý.')
v6 = {}
XUNG = {'phai': (1, 0), 'tren': (0, 1), 'trai': (-1, 0), 'duoi': (0, -1)}
TEN_BEN = {'phai': ('bên phải', 'right of'), 'tren': ('phía trên', 'above'), 'trai': ('bên trái', 'left of'), 'duoi': ('phía dưới', 'below')}
THU_TU = [(0, ['phai', 'tren', 'trai', 'duoi']), (1, ['trai', 'tren', 'phai', 'duoi']), (2, ['trai', 'tren', 'phai'])]
qua = []
for c, ben in THU_TU:
    for b in ben:
        ten = 'c%d%s' % (c + 1, b)
        x, y = COT[c]
        v6[ten] = vung(x + XUNG[b][0] * 25, y + XUNG[b][1] * 25, 26, 26, '%s cột %d' % (TEN_BEN[b][0], c + 1), '%s post %d' % (TEN_BEN[b][1], c + 1))
        qua.append(ten)
v6['dich'] = vung(19, -76, 30, 30, 'ô về đích', 'finish box', an=False)
BANH_T, BANH_N = 24, 40                          # % bánh trong, bánh ngoài của cung R6 (chỉnh theo số đo)


def cung(ben, goc):
    """Chạy cung tròn `goc` độ sang trái/phải rồi quay bù cho đúng góc"""
    t = ben == 'trai'
    return [['goc0'], ['banh', BANH_T, BANH_N] if t else ['banh', BANH_N, BANH_T],
            ['cho', ['<', ['goc'], 6 - goc] if t else ['>', ['goc'], goc - 6]], ['dung'],
            ['trai', ['+', goc, ['goc']]] if t else ['phai', ['-', goc, ['goc']]]]


luu('thu-thach', '06-vong-quanh-ba-cot', {
    'tieuDe': 'Vòng quanh ba cột', 'tieuDeEn': 'Around three posts', 'thuTu': 60,
    'san': 'vong-quanh-ba-cot', 'anhBai': 'san/vong-quanh-ba-cot/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': BD6, 'vung': v6,
    'vatThe': [tru(x, y, 8, 12, '#EA7317', 'fixed', ('cột %d' % (i + 1), 'post %d' % (i + 1))) for i, (x, y) in enumerate(COT)],
    'soDo': ['quayThan', 'quangDuong', 'thoiGian'],
    'thoiGianToiDa': 120,
    'deBai': ('Chạy vòng quanh ba cột theo đúng thứ tự, không chạm cột, rồi về ô đích:\n\n'
              '- **Cột 1** (bên trái): vòng ngược chiều kim đồng hồ.\n'
              '- **Cột 2** (bên phải): vòng cùng chiều kim đồng hồ.\n'
              '- **Cột 3** (phía trên): vòng cùng chiều kim đồng hồ, rồi chạy thẳng về ô xanh.\n\n'
              'Số đo: hai cột cách nhau 100 cm. Xe xuất phát cách tâm cột 1 là 22 cm về bên phải và thấp hơn 50 cm, mũi chỉ lên. '
              'Vòng tròn mờ quanh mỗi cột có bán kính 22 cm.'),
    'nguyenLi': ('**Cung tròn.** Khi xe đi theo cung tròn, bánh ngoài phải lăn quãng dài hơn bánh trong trong cùng một thời gian, nên phải quay nhanh hơn. '
                 'Gọi R là bán kính cung (tính tới giữa hai bánh), b là khoảng cách hai bánh thì:\n\n'
                 'tốc độ bánh trong ÷ tốc độ bánh ngoài = (R − b/2) ÷ (R + b/2)\n\n'
                 'Tỉ số này quyết định vòng to hay nhỏ. Tăng tốc cả hai bánh cùng một tỉ lệ thì vòng gần như không đổi, chỉ đi nhanh hơn.\n\n'
                 '**Sai số cộng dồn.** Quay thiếu 5° rồi chạy thẳng 100 cm thì lệch ngang khoảng 9 cm. Con quay đo góc thật của thân xe, '
                 'nên dùng nó để biết lúc nào đủ góc và quay bù phần còn thiếu.\n\n'
                 'Nói với học sinh: mấy bạn khoác vai nhau đi vòng tròn. Bạn đứng ngoài cùng phải bước dài và nhanh, bạn trong cùng gần như giậm chân tại chỗ.'),
    'mucTieu': [{'loai': 'quaCacVung', 'vung': qua, 'theoThuTu': True, 'moTa': 'Vòng quanh cột 1, 2, 3 đúng thứ tự và đúng chiều'},
                {'loai': 'dungTrongVung', 'vung': 'dich'}],
    'sao': [
        {'moTa': 'Vòng đủ ba cột, dừng ở ô đích'},
        {'moTa': 'Không chạm cột, xong trong 90 giây', 'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': 90}]},
        {'moTa': 'Chạy cung tròn bằng khối chạy hai bánh, xong trong 60 giây',
         'dieuKien': [khoi('sra_chay_banh', 'chạy bánh trái … bánh phải …', 'run left wheel … right wheel …'), {'loai': 'thoiGianDuoi', 'giay': 60}]},
    ],
    'goiY': [
        'Làm cột 1 trước. Đi tới 50 cm thì xe ở ngay bên phải cột 1. Từ đó cho bánh trái chạy chậm hơn bánh phải để xe vòng sang trái.',
        {'noiDung': ('Một cung tròn gồm: **đặt lại góc quay về 0**, **chạy bánh** với hai tốc độ khác nhau, **đợi đến khi** góc quay đủ, **dừng**. '
                     'Quay trái thì góc là số âm. Vòng quanh cột 1 là 270 độ. Muốn vòng to hơn thì cho hai tốc độ gần nhau hơn.'), 'moSauLanThu': 1},
        {'noiDung': ('Vòng quanh cột 1: đặt góc về 0; chạy bánh trái 24 bánh phải 40; đợi đến khi góc < -264; dừng; quay trái (270 + góc) để bù phần còn thiếu. '
                     'Sau đó: đi 78, trái 90, đi 22 là tới bên trái cột 2. Vòng phải thì đổi hai tốc độ cho nhau và đợi góc > 264.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '06-vong-quanh-ba-cot', {
    'bai': CHANG + '/06-vong-quanh-ba-cot', 'tenXe': 'Xe gọn chỉ có con quay',
    'giaiThichXe': 'Chỉ giữ con quay để đo góc thân xe. Bài này không cần nhìn cột, chỉ cần chạy đúng cung tròn.',
    'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#ef6c00'}},
    'chuongTrinh': [['di', 50], *cung('trai', 270), ['di', 78], ['trai', 90], ['di', 22], *cung('phai', 270), ['di', 72], ['phai', 90], ['di', 109],
                    *cung('phai', 180), ['di', 133], ['dung']],
    'giaiThichCode': ('Mỗi cung tròn: đặt góc về 0, cho hai bánh chạy khác tốc độ, đợi gần đủ góc thì dừng, rồi quay bù phần góc còn thiếu. '
                      'Giữa các cung là những đoạn thẳng.'),
    'sao': 3,
})

# ===========================================================================
# Bài 7. Mê cung vạch: đường đi vẽ bằng vạch đen, bám tay trái
# ===========================================================================
B7, S7 = 40, 5                                   # khoảng cách hai nút lưới (cm), số nút mỗi cạnh
HUONG = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def nut(c, r):
    return ((c - 2) * B7, (r - 2) * B7)


def duong_di(noi, dau, dich):
    """Bám tay trái: thử trái, thẳng, phải, quay lại. Trả về số đoạn đã đi."""
    o, h, n = dau, 0, 0
    while o != dich:
        h = (h + 3) % 4
        while frozenset((o, (o[0] + HUONG[h][0], o[1] + HUONG[h][1]))) not in noi:
            h = (h + 1) % 4
        o, n = (o[0] + HUONG[h][0], o[1] + HUONG[h][1]), n + 1
        if n > 99:
            raise ValueError('không tới đích')
    return n


def me_cung_vach(hat, dich, so_nut=17):
    """Cây ngẫu nhiên trên lưới nút (không có vòng kín), gồm so_nut nút, chứa nút xuất phát và đích"""
    rd = random.Random(hat)
    while True:
        da, noi, dau = {(2, 0), (2, 1)}, {frozenset(((2, 0), (2, 1)))}, [(2, 1)]
        while len(da) < so_nut:
            c = dau[-1] if rd.random() < .72 else rd.choice(sorted(da - {(2, 0)}))
            ke = [(c[0] + x, c[1] + y) for x, y in HUONG if 0 <= c[0] + x < S7 and 0 <= c[1] + y < S7 and (c[0] + x, c[1] + y) not in da]
            if not ke:
                dau.append(rd.choice(sorted(da - {(2, 0)})))
                continue
            k = rd.choice(ke)
            noi.add(frozenset((c, k)))
            da.add(k)
            dau.append(k)
        if dich in da and sum(dich in x for x in noi) == 1:
            return noi


MC7 = [(1, (4, 4)), (2, (0, 3)), (3, (4, 2)), (4, (0, 4))]
s = San(200, 200)
s.luu('me-cung-vach', 'Mê cung vạch', 'Sân 200 cm × 200 cm nền trắng. Mê cung vẽ bằng vạch đen rộng 3 cm trên lưới 5 × 5 nút, hai nút cách nhau 40 cm. '
      'Hình mê cung đổi theo từng phiên bản.')
BD7 = {'x': 0, 'y': -80, 'goc': 0}
bien_the_7 = []
for hat, dich in MC7:
    noi = me_cung_vach(hat, dich)
    n = duong_di(noi, (2, 0), dich)
    print('  mê cung vạch hạt %d: bám tay trái đi %d đoạn' % (hat, n))
    vt = []
    for canh in sorted(tuple(sorted(x)) for x in noi):
        (x1, y1), (x2, y2) = nut(*canh[0]), nut(*canh[1])
        vt.append(tam((x1 + x2) / 2, (y1 + y2) / 2, abs(x2 - x1) + 3, abs(y2 - y1) + 3, '#141414'))
        vt[-1]['size'][2], vt[-1]['position'][2] = 0.1, 0.05
    x, y = nut(*dich)
    vt.append(tam(x, y, 14, 14, '#DC2626'))
    bien_the_7.append({'vatThe': vt, 'vung': {'dich': vung(x, y, 26, 26)}})
luu('thu-thach', '07-me-cung-vach', {
    'tieuDe': 'Mê cung vạch', 'tieuDeEn': 'Line maze', 'thuTu': 70,
    'san': 'me-cung-vach', 'anhBai': 'san/me-cung-vach/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': BD7, 'vung': {'dich': vung(80, 80, 26, 26, 'ô đỏ', 'red square')}, 'bienThe': bien_the_7,
    'thoiGianToiDa': 300,
    'deBai': ('Mê cung này không có tường. Đường đi là **vạch đen** trên nền trắng, có ngã rẽ và ngõ cụt. Hãy cho xe đi theo vạch tới **ô đỏ** rồi dừng.\n\n'
              'Mỗi lần bấm Chạy là một mê cung khác, nên không học thuộc đường được: xe phải tự dò.\n\n'
              'Số đo: vạch nằm trên lưới ô vuông, hai nút liền nhau cách nhau **40 cm**. Mọi ngã rẽ đều vuông góc. Xe xuất phát ngay trên một nút, mũi chỉ lên.\n\n'
              'Xe có một **mắt dò line** ở giữa mũi, cách trục bánh khoảng 12 cm, và một **cảm biến màu** dưới gầm (cổng 7).'),
    'nguyenLi': ('**Bám tay trái.** Nếu mê cung không có vòng kín, chỉ cần ở mỗi ngã rẽ luôn thử theo thứ tự **trái, thẳng, phải, quay lại** thì chắc chắn tới đích. '
                 'Xe sẽ đi vào vài ngõ cụt, nhưng mỗi đoạn đường đi nhiều nhất hai lần: một lần vào, một lần ra.\n\n'
                 '**Nhìn trước khi đi.** Mắt dò line nằm trước trục bánh 12 cm. Khi xe đứng trên một nút và quay về hướng nào, mắt soi đúng chỗ bắt đầu của nhánh đường hướng đó: '
                 'thấy đen là có đường, thấy trắng là không có.\n\n'
                 '**Vì sao chỉ cần quay phải để thử tiếp?** Quay trái một lần để nhìn bên trái. Không có đường thì quay phải 90°, xe lại nhìn thẳng. '
                 'Vẫn không có thì quay phải nữa để nhìn bên phải, rồi cuối cùng là quay lại. Một vòng lặp là đủ cho cả bốn hướng.\n\n'
                 'Nói với học sinh: vào mê cung, đặt tay trái lên tường và đi không nhấc tay ra. Có thể đi hơi xa, nhưng sẽ không bao giờ bị lạc.'),
    'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich'}],
    'sao': [
        {'moTa': 'Tới ô đỏ và dừng'},
        {'moTa': 'Dùng cảm biến để dò đường, xong trong 240 giây',
         'dieuKien': [khoi(['sra_do_sang', 'sra_mau_thay', 'sra_thay_mau'], 'cảm biến nhìn vạch', 'line or colour sensor'), {'loai': 'thoiGianDuoi', 'giay': 240}]},
        {'moTa': 'Tối đa 7 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 7}]},
    ],
    'goiY': [
        'Lấy bút vẽ một mê cung nhỏ ra giấy, đi thử bằng ngón tay theo luật: trái, thẳng, phải, quay lại.',
        {'noiDung': ('Đứng ở mỗi nút, làm ba việc: quay trái 90; **lặp lại cho đến khi** mắt giữa thấy đen thì quay phải 90; đi tới 40 cm sang nút kế tiếp.'), 'moSauLanThu': 1},
        {'noiDung': ('Lời giải 6 khối: lặp cho đến khi cảm biến màu thấy đỏ { quay trái 90; lặp cho đến khi (độ sáng giữa < 50) { quay phải 90 }; đi tới 40 }; dừng.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '07-me-cung-vach', {
    'bai': CHANG + '/07-me-cung-vach', 'tenXe': 'Xe dò mê cung vạch: mắt dò line ở mũi, cảm biến màu dưới gầm',
    'giaiThichXe': 'Mắt dò line ở giữa mũi soi nhánh đường trước mặt khi xe đứng trên nút. Cảm biến màu dưới gầm nhận ra ô đỏ. Con quay giúp quay đúng 90° nhiều lần liên tiếp.',
    'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [GYRO], 'son': {'khung': '#1565c0'}},
    'chuongTrinh': [['toc', 60], ['lapDen', ['mau', 'CONG7', 'RED'], [['trai', 90], ['lapDen', ['<', ['sang', 'GIUA'], 50], [['phai', 90]]], ['di', B7]]], ['dung']],
    'giaiThichCode': 'Ở mỗi nút: quay trái, chưa thấy vạch thì quay phải dần cho tới khi thấy, rồi đi sang nút kế tiếp. Thấy đỏ thì dừng.',
    'sao': 3,
})

# ===========================================================================
# Bài 8. Xe tự lái: một vòng đường đua, cột đỏ đi bên phải, cột xanh lá đi bên trái
# ===========================================================================
LAN8 = 100                                       # tim làn đường cách tâm sân
BD8 = {'x': -LAN8, 'y': -75, 'goc': 0}
s = San(300, 300)
for a, b, dau in ((-1, -1, 0), (-1, 1, 1), (1, 1, 2), (1, -1, 3)):
    s.o(a * 100, b * 50, 98, 1.5, fill=(214, 120, 40))
    s.o(a * 50, b * 100, 1.5, 98, fill=(70, 110, 190))
s.o(-LAN8, -88, 40, 46, outline=(37, 99, 205), width=PX)
s.luu('xe-tu-lai', 'Đường xe tự lái',
      'Sân 300 cm × 300 cm. Đường chạy hình vuông rộng 100 cm bao quanh khối tường đen 100 × 100 cm ở giữa. '
      'Giữa mỗi cạnh có một cột màu đỏ hoặc xanh lá, chỗ đứng và màu đổi theo từng phiên bản.')
TUONG8 = dict(hop(0, 0, 100, 100, 10, '#26313D'), ten='tường trong', tenEn='inner wall')
MAU8 = {'D': ('#DC2626', 'cột đỏ', 'red pillar'), 'X': ('#16A34A', 'cột xanh lá', 'green pillar')}
# Mỗi phiên bản: màu bốn cột theo thứ tự gặp, và mỗi cột lệch dọc làn bao nhiêu cm
BT8 = [('DXDX', (0, 5, -5, 0)), ('XXDD', (-5, 0, 5, -5)), ('DDXX', (5, -5, 0, 5)), ('XDDX', (0, -5, 5, 0)), ('DXXD', (-5, 5, 0, -5)), ('XDXD', (5, 0, -5, 5))]


def canh8(i, doc, ngang):
    """Điểm trên cạnh thứ i (0 trái, 1 trên, 2 phải, 3 dưới; chạy theo chiều kim đồng hồ): `doc` cm dọc chiều chạy,
    lệch `ngang` cm sang phải của chiều chạy so với tim làn"""
    return [(-LAN8 + ngang, doc), (doc, LAN8 - ngang), (LAN8 - ngang, -doc), (-doc, -LAN8 + ngang)][i]


bien_the_8 = []
for mau, lech in BT8:
    vt, vg = [], {}
    for i in range(4):
        x, y = canh8(i, lech[i], 0)
        vt.append(dict(hop(x, y, 8, 8, 20, MAU8[mau[i]][0]), ten=MAU8[mau[i]][1], tenEn=MAU8[mau[i]][2]))
        ben = 1 if mau[i] == 'D' else -1
        for k, ten in ((ben, 'dung'), (-ben, 'sai')):
            x, y = canh8(i, lech[i], k * 25)
            vg['%s%d' % (ten, i + 1)] = vung(x, y, 46 if i % 2 == 0 else 14, 14 if i % 2 == 0 else 46)
    bien_the_8.append({'vatThe': vt, 'vung': vg})
v8 = {}
for i in range(4):
    v8['dung%d' % (i + 1)] = dict(bien_the_8[0]['vung']['dung%d' % (i + 1)], ten='bên đúng của cột %d' % (i + 1), tenEn='correct side of pillar %d' % (i + 1), an=True)
    v8['sai%d' % (i + 1)] = dict(bien_the_8[0]['vung']['sai%d' % (i + 1)], ten='bên sai của cột %d' % (i + 1), tenEn='wrong side of pillar %d' % (i + 1), an=True)
v8['dich'] = vung(-LAN8, -88, 60, 46, 'ô xuất phát', 'start box')
NE = 24                                          # né ngang (cm)


def ne(ra, vao):
    return [[ra, 90], ['di', NE], [vao, 90], ['di', 48], [vao, 90], ['di', NE], [ra, 90]]


luu('thu-thach', '08-xe-tu-lai', {
    'tieuDe': 'Xe tự lái né cột màu', 'tieuDeEn': 'Self-driving car: colour pillars', 'thuTu': 80,
    'san': 'xe-tu-lai', 'anhBai': 'san/xe-tu-lai/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': BD8, 'vatThe': [TUONG8], 'vung': v8, 'bienThe': bien_the_8, 'hienTiaDo': False, 'thoiGianToiDa': 200,
    'deBai': ('Xe tự lái phải chạy **một vòng** quanh khối tường đen theo chiều kim đồng hồ rồi dừng lại ở ô xuất phát. Giữa mỗi cạnh đường có một **cột màu** làm biển báo:\n\n'
              '- **Cột đỏ**: đi qua **bên phải** của cột.\n'
              '- **Cột xanh lá**: đi qua **bên trái** của cột.\n\n'
              'Trái, phải tính theo chiều xe đang chạy. Mỗi lần bấm Chạy, màu cột và chỗ đứng của cột lại đổi.\n\n'
              'Số đo: đường rộng 100 cm, xe chạy giữa đường. Xe có **siêu âm** ở mũi, **cảm biến màu nhìn xa** và **con quay** trên nắp.'),
    'nguyenLi': ('**Cảm nhận, quyết định, hành động.** Xe tự lái nào cũng lặp ba bước này. Siêu âm trả lời "có gì phía trước không, cách bao xa?". '
                 'Cảm biến màu trả lời "đó là biển gì?". Chương trình chọn đường, hai bánh thực hiện.\n\n'
                 '**Siêu âm** phát âm thanh 40 kHz rồi đo thời gian tiếng vang quay về. Khoảng cách = tốc độ âm thanh × thời gian ÷ 2, chia 2 vì âm thanh đi một lượt và về một lượt.\n\n'
                 '**Vì sao phải tới gần mới đọc màu?** Chùm nhìn của cảm biến màu loe ra như đèn pin. Ở xa, cột chỉ chiếm một phần chùm sáng nên màu bị lẫn với nền. Tới gần thì cột chiếm phần lớn chùm sáng, màu đọc được mới chắc.\n\n'
                 '**Hai loại vật cản.** Cột và tường đều làm siêu âm báo gần. Ở đây thứ tự luôn là cột rồi tới tường ở góc đường, nên chương trình biết đang gặp cái nào.\n\n'
                 'Nói với học sinh: bạn đi trong hành lang đông người. Thấy người phía trước thì nhìn xem họ nhường bên nào, rồi mới bước tránh sang bên đó.'),
    'mucTieu': [{'loai': 'quaCacVung', 'vung': ['dung1', 'dung2', 'dung3', 'dung4'], 'theoThuTu': True, 'moTa': 'Qua đúng bên của cả bốn cột'},
                {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Chạy đủ một vòng, dừng ở ô xuất phát'}],
    'sao': [
        {'moTa': 'Qua đúng bên cả bốn cột, về lại ô xuất phát'},
        {'moTa': 'Không đi sai bên, không chạm cột hay tường',
         'dieuKien': [{'loai': 'khongVaoVung', 'vung': ['sai1', 'sai2', 'sai3', 'sai4'], 'moTa': 'Không đi sai bên cột nào'}, {'loai': 'khongChamTuong'}]},
        {'moTa': 'Dùng vòng lặp và khối "nếu", tối đa 26 khối, trong 150 giây',
         'dieuKien': [khoi(['controls_repeat_ext', 'controls_repeat'], 'lặp lại … lần', 'repeat … times'), khoi('controls_if', 'nếu … thì', 'if … then'),
                      {'loai': 'soKhoiToiDa', 'khoi': 26}, {'loai': 'thoiGianDuoi', 'giay': 150}]},
    ],
    'goiY': [
        'Bốn cạnh đường giống hệt nhau. Làm xong một cạnh (gặp cột, né cột, tới góc thì rẽ phải) rồi đặt vào **lặp lại 4 lần**.',
        {'noiDung': ('Gặp cột: **chạy tới mãi**, **đợi đến khi** khoảng cách < 10, **dừng**. **Nếu** thấy màu đỏ thì né sang phải: phải 90, đi 24, trái 90, đi 48, trái 90, đi 24, phải 90. '
                     '**Không thì** làm ngược lại, đổi trái thành phải.'), 'moSauLanThu': 1},
        {'noiDung': ('Tới góc: sau khi né cột, xe lại ở giữa đường. **Chạy tới mãi**, **đợi đến khi** khoảng cách < 38 (tường ngoài), **dừng**, quay phải 90. Hết 4 lần lặp là xe về ô xuất phát.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '08-xe-tu-lai', {
    'bai': CHANG + '/08-xe-tu-lai', 'tenXe': 'Xe tự lái: siêu âm ở mũi, cảm biến màu nhìn xa trên trụ',
    'giaiThichXe': 'Siêu âm ở giá mũi đo khoảng cách tới cột và tường. Cảm biến màu nhìn xa đặt trên trụ cao để nhìn qua đầu siêu âm và đọc màu cột. Con quay giữ cho xe chạy thẳng và rẽ đúng 90°.',
    'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'son': {'khung': '#263238'},
           'tren': [GYRO, {'loai': 'servo', 'x': 0, 'z': 4.5, 'nghieng': 0, 'xoay': 0, 'tay': 'don', 'gan': ['mauXa']}]},
    'chuongTrinh': [['lap', 4, [['chay'], ['cho', ['<', ['kc'], 10]], ['dung'],
                                ['neu', ['mau', 'GIUA', 'RED'], ne('phai', 'trai'), ne('trai', 'phai')],
                                ['chay'], ['cho', ['<', ['kc'], 38]], ['dung'], ['phai', 90]]]],
    'giaiThichCode': 'Mỗi cạnh đường: chạy tới gần cột, đọc màu, né sang bên đúng rồi về giữa đường, chạy tới góc thì rẽ phải. Lặp lại 4 lần là hết một vòng.',
    'sao': 3,
})

# ===========================================================================
# Bài 9. Mặt bàn không thành: đẩy lon rơi khỏi mép bàn, xe không được rơi
# ===========================================================================
RB, DB = 240, 80                                  # bàn dài 240 cm, rộng 80 cm
s = San(RB, DB, (236, 226, 204))
for k in range(-30, 40, 10):                      # vân gỗ nhạt (kênh lớn nhất vẫn cao: mắt hồng ngoại thấy sáng)
    s.d.line([s.p(-RB / 2, k), s.p(RB / 2, k)], fill=(226, 212, 184), width=2)
s.o(-99, 0, 42, DB, fill=(220, 38, 38))           # khu nhà màu đỏ ở đầu bàn bên trái
s.luu('mat-ban', 'Mặt bàn không thành',
      'Mặt bàn gỗ dài 240 cm, rộng 80 cm, mép bàn không có thành chắn: ra khỏi mép là rơi. Khu nhà màu đỏ dài 42 cm ở đầu bên trái.', tuong=False)
LON_VL = {'mass': 40, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.5}
LON = lambda x, y, so='': tru(x, y, 7, 12, '#EA7317', LON_VL, (('lon %s' % so).strip(), ('can %s' % so).strip()))
BT9 = [(-104, 60), (-94, 75), (-99, 45), (-89, 85)]                    # (chỗ xe đứng, chỗ lon đứng) dọc bàn
luu('thu-thach', '09-mat-ban', {
    'tieuDe': 'Mặt bàn không thành', 'tieuDeEn': 'Table with no edge', 'thuTu': 90,
    'san': 'mat-ban', 'anhBai': 'san/mat-ban/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': BT9[0][0], 'y': 0, 'goc': 90},
    'vung': {'nha': vung(-99, 0, 42, 60, 'khu nhà màu đỏ', 'red home area')},
    'vatThe': [], 'bienThe': [{'viTriBatDau': {'x': a, 'y': 0, 'goc': 90}, 'vatThe': [LON(b, 0)]} for a, b in BT9],
    'dayVuc': -8, 'khungNhin': {'x': 0, 'y': 0, 'rong': 250, 'dai': 150},
    'soDo': ['doSangGiua'], 'nguong': 40, 'thoiGianToiDa': 120,
    'deBai': ('Xe đang ở trên một **mặt bàn cao, mép bàn không có thành chắn**. Trên bàn có một cái **lon**.\n\n'
              'Hãy cho xe **đẩy lon rơi khỏi mép bàn phía xa**, dừng kịp trước khi xe rơi theo, rồi **quay về khu nhà màu đỏ**.\n\n'
              'Bàn dài 240 cm, rộng 80 cm. Mỗi lần bấm Chạy, chỗ xe xuất phát và chỗ đặt lon lại đổi, nên đo sẵn quãng đường sẽ rất nguy hiểm. '
              'Xe có một **mắt dò line** ở mũi nhìn xuống mặt bàn và một **cảm biến màu** dưới gầm (cổng 7).'),
    'nguyenLi': ('**Thấy "không có gì".** Mắt dò line chiếu hồng ngoại xuống và đo phần hắt lại. Mặt bàn ở gần nên hắt nhiều (số đo trên 80). '
                 'Ra khỏi mép, ánh sáng đi xuống sâu và gần như không quay về, số đo tụt về gần 0. Số đo tụt nghĩa là trước mũi xe hết bàn.\n\n'
                 '**Quãng đường dừng.** Từ lúc thấy mép tới lúc xe đứng yên, xe vẫn đi thêm một đoạn: đoạn đi trong lúc máy chưa kịp phản ứng cộng với đoạn phanh. '
                 'Đoạn phanh tỉ lệ với **bình phương** tốc độ: chạy nhanh gấp đôi thì phanh dài gấp bốn. Mắt chỉ nằm trước bánh trước nhỏ khoảng 2 cm, nên phải chạy chậm.\n\n'
                 '**Vì sao lon rơi mà xe không rơi?** Một vật đổ khỏi mép bàn khi trọng tâm của nó ra ngoài mép. Lon nằm trước mũi xe nên trọng tâm của lon ra ngoài trước, còn trọng tâm của xe vẫn ở trên bàn.\n\n'
                 'Nói với học sinh: đi trong phòng tối gần cầu thang, bạn đưa chân ra dò trước. Hết sàn thì rụt chân lại. Đi càng nhanh càng khó rụt kịp.'),
    'mucTieu': [{'loai': 'vatTheRaKhoiVong', 'vatThe': 0, 'tam': [0, 0], 'banKinh': 119, 'moTa': 'Đẩy lon rơi khỏi mép bàn phía xa'},
                {'loai': 'dungTrongVung', 'vung': 'nha', 'moTa': 'Xe về khu nhà màu đỏ, không rơi khỏi bàn'}],
    'sao': [
        {'moTa': 'Lon rơi, xe về nhà an toàn'},
        {'moTa': 'Xong trong 60 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 60}]},
        {'moTa': 'Dùng mắt dò line để thấy mép bàn, tối đa 11 khối lệnh',
         'dieuKien': [khoi('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)'), {'loai': 'soKhoiToiDa', 'khoi': 11}]},
    ],
    'goiY': [
        'Xem bảng số đo: mắt giữa trên mặt bàn đọc khoảng bao nhiêu? Ngoài mép bàn sẽ gần 0. Chọn một ngưỡng ở giữa.',
        {'noiDung': ('Chạy chậm: **đặt tốc độ 20 %**, **chạy tới mãi**, **đợi đến khi** độ sáng < 40, **dừng**. Lon đã rơi, mũi xe đang ở sát mép. Lùi lại 20 cm trước khi quay.'), 'moSauLanThu': 1},
        {'noiDung': ('Lời giải 10 khối: đặt tốc độ 20; chạy tới mãi; đợi đến khi độ sáng giữa < 40; dừng; lùi 20; quay phải 180; đặt tốc độ 50; chạy tới mãi; '
                     'đợi đến khi cảm biến cổng 7 thấy màu đỏ; đi tới 10.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '09-mat-ban', {
    'bai': CHANG + '/09-mat-ban', 'tenXe': 'Xe bàn: mắt dò mép ở mũi, cảm biến màu dưới gầm',
    'giaiThichXe': 'Mắt dò line ở giữa mũi nằm trước bánh trước nhỏ nên thấy mép bàn khi cả ba bánh còn ở trên bàn. Cảm biến màu dưới gầm nhận ra khu nhà màu đỏ.',
    'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [GYRO], 'son': {'khung': '#00838f'}},
    'chuongTrinh': [['toc', 20], ['chay'], ['cho', ['<', ['sang', 'GIUA'], 40]], ['dung'], ['lui', 20], ['phai', 180],
                    ['toc', 50], ['chay'], ['cho', ['mau', 'CONG7', 'RED']], ['di', 10]],
    'giaiThichCode': 'Đẩy lon đi chậm tới khi mắt ở mũi không còn thấy mặt bàn thì dừng. Lùi vào trong, quay đầu, chạy về tới khi thấy màu đỏ, đi thêm 10 cm cho cả xe vào hẳn khu nhà.',
    'sao': 3,
})

# ===========================================================================
# Bài 10. Gom lon vào gôn: chạy ngang sân, siêu âm nhìn sang bên, thấy lon thì đẩy vào gôn
# ===========================================================================
YL = -65                                          # đường tuần tra của xe
Y_GON = 45                                        # vạch gôn
s = San(240, 200)
s.o(0, (Y_GON + 100) / 2, 240, 100 - Y_GON, fill=(196, 232, 206))
s.o(0, Y_GON, 240, 3, fill=DEN)
s.d.line([s.p(-112, YL), s.p(112, YL)], fill=(205, 214, 224), width=2)
s.o(-98, YL, 30, 30, outline=(37, 99, 205), width=PX)
s.luu('gom-lon', 'Sân gom lon', 'Sân 240 cm × 200 cm nền trắng. Vạch gôn màu đen nằm ngang, phía trên vạch là vùng gôn xanh nhạt dài hết sân. '
      'Ba lon cam đứng rải rác giữa sân, chỗ đứng đổi theo từng phiên bản. Đường mờ phía dưới là đường xe chạy ngang.')
BD10 = {'x': -98, 'y': YL, 'goc': 90}
BT10 = [((-55, -20), (0, -15), (50, -25)), ((-40, -15), (5, -25), (70, -20)), ((-60, -25), (-20, -20), (60, -15)), ((-30, -20), (25, -15), (65, -25))]
BU = 11                                           # đi thêm bao nhiêu cm cho mũi xe thẳng hàng với lon (chỉnh theo số đo)
luu('thu-thach', '10-gom-lon', {
    'tieuDe': 'Gom lon vào gôn', 'tieuDeEn': 'Cans into the goal', 'thuTu': 100,
    'san': 'gom-lon', 'anhBai': 'san/gom-lon/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': BD10, 'vung': {'gon': vung(0, (Y_GON + 100) / 2, 240, 100 - Y_GON, 'vùng gôn', 'goal area')},
    'vatThe': [], 'bienThe': [{'vatThe': [LON(x, y, i + 1) for i, (x, y) in enumerate(b)]} for b in BT10],
    'hienTiaDo': False, 'thoiGianToiDa': 180,
    'deBai': ('Trên sân có **3 cái lon** đứng rải rác. Hãy cho xe **đẩy cả ba lon qua vạch đen vào vùng gôn** màu xanh nhạt.\n\n'
              'Mỗi lần bấm Chạy, các lon đứng ở chỗ khác. Hai lon luôn cách nhau ít nhất 40 cm theo chiều ngang.\n\n'
              'Số đo: xe xuất phát ở góc dưới bên trái, mũi chỉ sang phải. Vạch gôn cách đường chạy của xe 110 cm về phía trên. '
              'Xe có **siêu âm gắn bên trái** nhìn sang ngang và một **mắt dò line** ở mũi.'),
    'nguyenLi': ('**Quét có hệ thống.** Thay vì chạy lung tung, xe chạy theo một đường thẳng và nhìn sang bên. Mọi lon đều nằm phía trên đường đó, nên chắc chắn không sót.\n\n'
                 '**Chùm siêu âm rộng dần.** Âm thanh loe ra khoảng 15° nên siêu âm báo có lon **trước khi** lon nằm ngay bên cạnh. Vì vậy xe cần đi thêm vài cm rồi mới quay, để mũi xe thẳng hàng với lon.\n\n'
                 '**Đẩy trúng giữa.** Lực đẩy đi qua trọng tâm thì lon trượt thẳng, lệch sang bên thì lon xoay và trượt khỏi mũi xe. Ma sát của sàn cản lon lại, nên khi xe dừng thì lon cũng dừng gần như ngay.\n\n'
                 '**Ngưỡng khoảng cách.** Lon cách đường chạy dưới 55 cm, lon đã vào gôn thì cách xa hơn 100 cm. Chọn ngưỡng ở giữa thì xe không đẩy lại lon cũ.\n\n'
                 'Nói với học sinh: nhặt rác trên sân trường, bạn đi dọc hàng rào và nhìn sang một bên. Thấy rác thì bước vào nhặt, rồi quay lại đúng chỗ cũ đi tiếp.'),
    'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': [0], 'vung': 'gon', 'moTa': 'Lon thứ nhất (bên trái) nằm trong gôn'}],
    'sao': [
        {'moTa': 'Đưa lon bên trái nhất vào gôn'},
        {'moTa': 'Cả ba lon vào gôn', 'dieuKien': [{'loai': 'vatTheTrongVung', 'vatThe': [0, 1, 2], 'vung': 'gon', 'moTa': 'Cả ba lon nằm trong gôn'}]},
        {'moTa': 'Cả ba lon, dùng vòng lặp và siêu âm, tối đa 13 khối, trong 120 giây',
         'dieuKien': [{'loai': 'vatTheTrongVung', 'vatThe': [0, 1, 2], 'vung': 'gon', 'moTa': 'Cả ba lon nằm trong gôn'}, khoi(['controls_repeat_ext', 'controls_repeat', 'controls_whileUntil', 'sra_lap_mai'], 'lặp lại', 'a loop'), khoi('sra_khoang_cach', 'khoảng cách siêu âm', 'ultrasonic distance'),
                      {'loai': 'soKhoiToiDa', 'khoi': 13}, {'loai': 'thoiGianDuoi', 'giay': 120}]},
    ],
    'goiY': [
        'Làm một lon trước: **chạy tới mãi**, **đợi đến khi** khoảng cách < 60, **dừng**, rồi quay trái 90 xem mũi xe đã thẳng hàng với lon chưa.',
        {'noiDung': ('Sau khi siêu âm thấy lon, **đi tới 11 cm** nữa thì mũi xe mới thẳng hàng. Quay trái 90, **chạy tới mãi**, **đợi đến khi** độ sáng giữa < 50 (vạch gôn), **dừng**. '
                     'Lon nằm trước mũi xe nên lúc này đã qua vạch.'), 'moSauLanThu': 1},
        {'noiDung': 'Về lại đường cũ: lùi 97, quay phải 90. Đặt tất cả vào **lặp lại 3 lần** là xong cả ba lon.', 'moSauLanThu': 2},
    ],
})
luu('code-mau', '10-gom-lon', {
    'bai': CHANG + '/10-gom-lon', 'tenXe': 'Xe gom lon: siêu âm nhìn sang trái, mắt dò line ở mũi',
    'giaiThichXe': 'Siêu âm gắn ở giá bên trái, nhìn sang ngang để tìm lon trong lúc xe chạy. Mắt dò line ở mũi nhận ra vạch gôn. Mũi xe phẳng để đẩy lon.',
    'xe': {'sa': [{'gia': 'trai', 'u': 6, 'goc': 0, 'cao': 6}], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#2e7d32'}},
    'chuongTrinh': [['lap', 3, [['chay'], ['cho', ['<', ['kc'], 60]], ['dung'], ['di', BU], ['trai', 90], ['chay'],
                                ['cho', ['<', ['sang', 'GIUA'], 50]], ['dung'], ['lui', 97], ['phai', 90]]]],
    'giaiThichCode': 'Chạy ngang tới khi siêu âm bên trái thấy lon, đi thêm một chút cho thẳng hàng, quay trái, đẩy lon tới vạch gôn, lùi về đường cũ và quay lại hướng chạy. Làm 3 lần.',
    'sao': 3,
})
print('Đã sinh 5 bài đợt 2')
