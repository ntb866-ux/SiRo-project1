# Sinh sân "Vật cản và mép sàn" (dựng lại map Line Following · Obstacles 3 của GEARS), bài thử thách và code mẫu.
# Chạy: python3 scripts/san/tao-bai-obstacles3.py
# Kết quả: san/gears-obstacles3/{world.json,thumb.png}, thu-thach/09-do-line-nang-cao/obstacles3-vat-can-va-mep-san.json,
#          code-mau/09-do-line-nang-cao/obstacles3-vat-can-va-mep-san.json
#
# Sân gốc của GEARS không phải một tấm nền chữ nhật: mặt sàn ghép từ các tấm rộng 100 cm, có ba khúc tấm lệch
# 35 cm sang trái hoặc phải (chọn ngẫu nhiên). Đường đen thẳng ở x = 0 chạy suốt sân; ba hộp 20 × 20 × 20 cm
# chắn ngay trên đường. Ở khúc tấm lệch, một bên đường chỉ còn 15 cm sàn: vòng qua vật cản phía đó thì xe rơi.
# Ở đây sàn là các hộp cố định (groundType "none"), dời cả sân xuống 20 cm để tâm sân ở gốc, khúc đầu dài
# thêm 15 cm cho xe lắp mô-đun có chỗ đứng. Phía tấm lệch đổi theo 8 phiên bản sân (bienThe).
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng.
import itertools, json, os
from PIL import Image, ImageDraw

DAY = os.path.join(os.path.dirname(__file__), '..', '..')
PUBLIC = os.path.join(DAY, 'public', 'san-robot-ao')
MA = '09-do-line-nang-cao/obstacles3-vat-can-va-mep-san'
SAN = 'gears-obstacles3'

MAU_SAN = '#F2F2EE'
RONG = 100                       # bề rộng tấm sàn
LECH = 35                        # tấm lệch: tâm ở x = ±35
# Các khúc sàn theo y: (y0, y1, có lệch không)
KHUC = [(-185, -140, False), (-140, -120, True), (-120, -60, False), (-60, -40, True), (-40, 90, False), (90, 180, True)]
VAT_CAN = [-130, -30, 80]        # tâm y của ba hộp (x = 0)
VACH = (-180, 165)               # đường đen x = 0, rộng 2 cm
BAT_DAU = -165                   # tâm quay của xe lúc xuất phát


def tam(x, y, rong, dai, cao, z, mau, vat_li):
    o = {'type': 'box', 'position': [x, y, z], 'size': [rong, dai, cao], 'color': mau,
         'physicsOptions': vat_li, 'castShadows': False, 'receiveShadows': True}
    if vat_li is not False:
        o['laserDetection'] = 'invisible'
        o['ultrasonicDetection'] = 'invisible'
    return o


SAN_VL = {'mass': 0, 'friction': 1, 'restitution': 0}


def tam_san(y0, y1, x=0):
    return tam(x, (y0 + y1) / 2, RONG, y1 - y0, 10, -5, MAU_SAN, SAN_VL)


def hop(y):
    return {'type': 'box', 'position': [0, y, 10], 'size': [20, 20, 20], 'color': '#CC1ACC',
            'physicsOptions': 'fixed', 'castShadows': True}


def luu_json(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


# ---------- Sân: tấm sàn cố định, đường đen, ba vật cản ----------
co_dinh = [tam_san(y0, y1) for (y0, y1, lech) in KHUC if not lech]
co_dinh.append(tam(0, (VACH[0] + VACH[1]) / 2, 2, VACH[1] - VACH[0], 0.1, 0.05, '#111111', False))
co_dinh += [hop(y) for y in VAT_CAN]

luu_json(os.path.join(PUBLIC, 'san', SAN, 'world.json'), {
    'worldName': 'custom',
    'tenSan': 'Vật cản và mép sàn',
    'moTaSan': 'Dựng lại map Line Following · Obstacles 3 của GEARS. Sàn ghép từ các tấm rộng 100 cm, ngoài tấm là khoảng trống. '
               'Đường đen thẳng dài 345 cm, ba hộp 20 cm chắn trên đường. Ở ba khúc sàn lệch, một bên đường chỉ còn 15 cm sàn.',
    'kichThuoc': [200, 370],
    'options': {
        'imageURL': 'san-robot-ao/san/' + SAN + '/thumb.png',
        'groundType': 'none',
        'imageScale': 1, 'uScale': 1, 'vScale': 1,
        'wall': False,
        'groundFriction': 1, 'groundRestitution': 0,
        'timer': 'none',
        'objects': co_dinh,
        'startPos': 'center'
    }
})

# ---------- Ảnh nhỏ: nhìn từ trên xuống (phiên bản lệch phải cả ba khúc) ----------
TL = 2   # px mỗi cm
anh = Image.new('RGB', (200 * TL, 370 * TL), (40, 48, 60))
d = ImageDraw.Draw(anh)
px = lambda x, y: (int((x + 100) * TL), int((185 - y) * TL))


def ve_hcn(x0, y0, x1, y1, mau):
    a, b = px(x0, y1), px(x1, y0)
    d.rectangle([a, (b[0] - 1, b[1] - 1)], fill=mau)


for (y0, y1, lech) in KHUC:
    cx = LECH if lech else 0
    ve_hcn(cx - RONG / 2, y0, cx + RONG / 2, y1, (242, 242, 238))
ve_hcn(-1, VACH[0], 1, VACH[1], (17, 17, 17))
for y in VAT_CAN:
    ve_hcn(-10, y - 10, 10, y + 10, (204, 26, 204))
ve_hcn(-15, 153, 15, 177, (250, 204, 21))
ve_hcn(-1, VACH[0], 1, VACH[1], (17, 17, 17))
os.makedirs(os.path.join(PUBLIC, 'san', SAN), exist_ok=True)
anh.save(os.path.join(PUBLIC, 'san', SAN, 'thumb.png'))

# ---------- Bài ----------
def vung(ten, tenEn, x, y, rong, dai, an=True, mau=None):
    v = {'ten': ten, 'tenEn': tenEn, 'x': x, 'y': y, 'rong': rong, 'dai': dai}
    if mau: v['mau'] = mau
    if an: v['an'] = True
    return v


lech_khuc = [k for k in KHUC if k[2]]
ten_khuc = ['khúc vật cản 1', 'khúc vật cản 2', 'khúc vật cản 3']
ten_khuc_en = ['obstacle 1 section', 'obstacle 2 section', 'obstacle 3 section']


def vung_vuc(i, ben):
    # Ben của tấm lệch = +1 (phải) thì khoảng trống ở bên trái đường (x < -15), và ngược lại
    y0, y1, _ = lech_khuc[i]
    return {'x': -ben * 37.5, 'y': (y0 + y1) / 2, 'rong': 45, 'dai': y1 - y0}


bien_the = []
for bens in itertools.product([1, -1], repeat=3):
    ten = ', '.join(('phải' if b > 0 else 'trái') for b in bens)
    bien_the.append({
        'ten': 'sàn rộng ở bên ' + ten,
        'vatThe': [tam_san(lech_khuc[i][0], lech_khuc[i][1], bens[i] * LECH) for i in range(3)],
        'vung': {'vuc' + str(i + 1): vung_vuc(i, bens[i]) for i in range(3)},
    })

vung_bai = {
    'dich': vung('cuối đường', 'end of the line', 0, 165, 30, 24, an=False, mau='vang'),
}
for i in range(3):
    v = vung_vuc(i, 1)
    vung_bai['vuc' + str(i + 1)] = vung('khoảng trống cạnh ' + ten_khuc[i], 'the gap beside the ' + ten_khuc_en[i], v['x'], v['y'], v['rong'], v['dai'])
vung_bai['vuc4'] = vung('khoảng trống sau cuối sân', 'the gap past the end of the field', 0, 200, 120, 40)

bai = {
    'tieuDe': 'Vật cản và mép sàn',
    'tieuDeEn': 'Obstacles and the edge of the world',
    'thuTu': 50,  # vị trí trong chặng (không có mục lục chung)
    'san': SAN,
    'robot': 'do-line',
    'cheDo': 'co-ban',
    'viTriBatDau': {'x': 0, 'y': BAT_DAU, 'goc': 0},
    'vung': vung_bai,
    'bienThe': bien_the,
    'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai'],
    'nguong': 65,
    'hienTiaDo': True,
    'deBai': 'Sân này **không có tường**: mặt sàn ghép từ các tấm, ra ngoài tấm là **khoảng trống**, xe đi ra đó thì rơi.\n\n'
             'Đường đen chạy thẳng, có **ba hộp** chắn ngay trên đường. Xe phải dò theo đường, gặp hộp thì **vòng qua** rồi bắt lại đường. '
             'Ở chỗ có hộp, sàn **lệch** sang một bên: một bên đường rộng, bên kia chỉ còn **15 cm** sàn. Mỗi lần bấm ▶ Chạy, sàn có thể lệch sang bên khác.\n\n'
             'Tới **cuối đường** (ô vàng) thì **dừng lại**, đừng chạy tiếp kẻo rơi khỏi sân.',
    'nguyenLi': '**Siêu âm** đo khoảng cách tới vật phía trước bằng thời gian tiếng vang: khi số đo nhỏ hơn khoảng 15 cm là có vật cản, phải rời đường để vòng qua.\n\n'
                '**Mắt dò line** (TCRT5000) chiếu tia hồng ngoại xuống sàn và đo phần ánh sáng dội lại. Vạch đen hút ánh sáng nên số đo nhỏ. '
                'Ra khỏi mép sàn thì bên dưới mắt **không có gì** để dội lại, số đo gần 0, còn tối hơn cả vạch đen. '
                'Đây là cách robot hút bụi thật nhận ra mép cầu thang ("cảm biến chống rơi"). '
                'Lúc vòng qua hộp, xe đi ở chỗ không có vạch, nên mắt nào bỗng thấy tối là xe đang ở **mép sàn**: lùi lại và vòng phía bên kia.\n\n'
                'Cuối đường, vạch hết nhưng sàn vẫn còn: cả ba mắt cùng thấy **sáng** là dấu hiệu dừng.\n\n'
                'Nói với học sinh: robot "nhìn" sàn bằng mắt dưới gầm. Thấy đen là vạch, thấy đen ở chỗ không có vạch là vực, thấy trắng hết là hết đường.',
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Robot dừng ở cuối đường (ô vàng)'},
        {'loai': 'khongVaoVung', 'vung': 'vuc1', 'moTa': 'Không rơi khỏi sàn ở khúc vật cản 1'},
        {'loai': 'khongVaoVung', 'vung': 'vuc2', 'moTa': 'Không rơi khỏi sàn ở khúc vật cản 2'},
        {'loai': 'khongVaoVung', 'vung': 'vuc3', 'moTa': 'Không rơi khỏi sàn ở khúc vật cản 3'},
        {'loai': 'khongVaoVung', 'vung': 'vuc4', 'moTa': 'Không chạy quá cuối sân'},
    ],
    'sao': [
        {'moTa': 'Vòng qua 3 vật cản, không rơi, dừng ở cuối đường'},
        {'moTa': 'Không chạm vật cản lần nào', 'dieuKien': [{'loai': 'khongChamTuong'}]},
        {'moTa': 'Dùng cả 3 mắt dò line (trái, giữa, phải)', 'dieuKien': [{'loai': 'dungCamBien', 'toiThieu': 3}]},
    ],
    'goiY': [
        'Chương trình chính vẫn là bám vạch. Thêm một câu hỏi trong mỗi vòng lặp: **siêu âm có thấy vật cản gần không?** Có thì vòng qua, không thì bám vạch tiếp.',
        {'noiDung': 'Vòng qua hộp theo hình chữ U vuông: quay 90°, đi ngang 25 cm, quay lại hướng cũ, đi thẳng qua hộp, quay về phía đường, chạy tới khi mắt giữa thấy vạch, đi thêm 12 cm (mắt dưới mũi nằm trước trục bánh 12 cm) rồi quay lại hướng cũ. '
                    'Lúc đi thẳng qua hộp, hãy **đi từng đoạn 2 cm** và sau mỗi đoạn xem mắt dò: mắt nào tối là xe đang ở mép sàn. '
                    'Đi đoạn dài hơn thì bi tự do ở đầu xe có thể đã ra khỏi sàn trước khi xe kịp thấy.', 'moSauLanThu': 1},
        {'noiDung': 'Lời giải: **lặp cho đến khi** cả ba mắt > 65 { **nếu** khoảng cách < 15 **thì** [vòng qua hộp] **không thì** [bám vạch] }; đi tới 6 cm; **dừng lại**. '
                    'Vòng qua hộp: dùng biến **bên** (1 = phải, -1 = trái) và biến **xong**. Lặp đến khi xong = 1: quay về phía **bên** 90°, đi 25 cm, quay ngược 90°; đặt **d** = 0; '
                    'lặp đến khi d ≥ 60 hoặc có mắt < 65 { đi 2 cm; d tăng 2 }; nếu d ≥ 60 thì xong = 1, không thì lùi d cm, quay về phía đường, đi 25 cm, quay lại hướng cũ, đổi **bên** = -**bên**. '
                    'Xong thì quay về phía đường, chạy tới khi mắt giữa < 65, đi 12 cm, quay lại hướng cũ. '
                    'Cả ba mắt cùng sáng thì chưa chắc đã hết đường: quay phải 15° xem lại, rồi quay trái 30° xem lại; vẫn sáng hết mới là hết đường, đi thêm 6 cm vào sâu trong ô vàng rồi dừng.', 'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 480,
}
luu_json(os.path.join(PUBLIC, 'thu-thach', MA + '.json'), bai)

# ---------- Code mẫu ----------
T = 65
MAT = 12                         # mắt dò line ở thanh dưới mũi, trước trục bánh 12 cm
sang = lambda m: ['sang', m]
toi = lambda m: ['<', sang(m), T]
sang_het = ['va', ['>', sang('TRAI'), T], ['va', ['>', sang('GIUA'), T], ['>', sang('PHAI'), T]]]
mat_toi = ['hoac', toi('TRAI'), ['hoac', toi('GIUA'), toi('PHAI')]]
ben_phai = ['=', ['bien', 'bên'], 1]


def quay_ve_ben(nguoc=False):
    # Quay 90° về phía "bên" (nguoc: về phía ngược lại)
    a, b = (['trai', 90], ['phai', 90]) if nguoc else (['phai', 90], ['trai', 90])
    return ['neu', ben_phai, [a], [b]]


bam_vach = ['neu', toi('TRAI'), [['banh', -12, 25]],
            [['neu', toi('PHAI'), [['banh', 25, -12]],
              [['banh', 20, 20]]]]]
LUI = 10                 # lùi lại trước khi vòng: lúc quay, bi tự do ở mũi không quét ra khoảng trống
DI_QUA = 70
BUOC = 2
vong_qua = [
    ['dung'],
    ['lui', LUI],
    ['datBien', 'xong', 0],
    ['lapDen', ['=', ['bien', 'xong'], 1], [
        quay_ve_ben(),
        ['di', 25],
        quay_ve_ben(nguoc=True),
        ['datBien', 'd', 0],
        ['lapDen', ['hoac', ['>', ['bien', 'd'], DI_QUA - 1], mat_toi], [
            ['di', BUOC],
            ['tangBien', 'd', BUOC],
        ]],
        ['neu', ['>', ['bien', 'd'], DI_QUA - 1],
         [['datBien', 'xong', 1]],
         [['lui', ['bien', 'd']],
          quay_ve_ben(nguoc=True),
          ['di', 25],
          quay_ve_ben(),
          ['datBien', 'bên', ['*', ['bien', 'bên'], -1]]]],
    ]],
    quay_ve_ben(nguoc=True),
    ['lapDen', toi('GIUA'), [['banh', 20, 20]]],
    ['di', MAT],
    quay_ve_ben(),
    ['dung'],
    ['nghi', 0.3],
]
# Cả ba mắt cùng sáng: có thể xe chỉ lệch khỏi vạch, có thể đã hết đường. Ngoái sang phải rồi sang trái tìm vạch;
# vẫn không thấy thì đúng là hết đường.
tim_vach = [
    ['dung'],
    ['phai', 15],
    ['nghi', 0.2],
    ['neu', sang_het, [
        ['trai', 30],
        ['nghi', 0.2],
        ['neu', sang_het, [
            ['phai', 15],
            ['datBien', 'hết đường', 1],
        ]],
    ]],
]
chuong_trinh = [
    ['datBien', 'bên', 1],
    ['datBien', 'hết đường', 0],
    ['lapDen', ['=', ['bien', 'hết đường'], 1], [
        ['neu', ['<', ['kc'], 15], vong_qua,
         [['neu', sang_het, tim_vach, [bam_vach]]]],
    ]],
    ['di', 6],                   # hết vạch thì xe mới chớm vào ô đích, đi thêm cho chắc
    ['dung'],
]

luu_json(os.path.join(PUBLIC, 'code-mau', MA + '.json'), {
    'bai': MA,
    'tenXe': 'Xe ba mắt dưới mũi và siêu âm',
    'giaiThichXe': 'Ba mắt dò line trên thanh dưới mũi, cách nhau 2 cm (vạch rộng 2 cm luôn nằm dưới ít nhất một mắt), trước trục bánh 12 cm. '
                   'Mắt dưới mũi đi trước bi tự do (bi ở trước trục 10,5 cm): xe thấy mép sàn trước khi bi rơi ra ngoài. Mắt dưới gầm nằm sau bi nên khi nó thấy mép sàn thì bi đã hẫng, xe chúi mũi xuống. '
                   'Siêu âm trên giá phía mũi, nhìn thẳng trước, thấy hộp chắn đường từ xa. Con quay giúp khối "đi … cm" và "quay … độ" đi thẳng, quay đúng góc khi vòng qua hộp.',
    'xe': {
        'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}],
        'duoi': [{'loai': 'doLine', 'x': -2}, {'loai': 'doLine', 'x': 0}, {'loai': 'doLine', 'x': 2}],
        'gam': [],
        'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
        'son': {'khung': '#6a1b9a'},
    },
    'chuongTrinh': chuong_trinh,
    'giaiThichCode': 'Vòng lặp chính bám vạch bằng ba mắt cho tới khi cả ba mắt cùng thấy sáng (hết đường). '
                     'Siêu âm đo dưới 15 cm thì vòng qua hộp hình chữ U, thử bên phải trước: đi ngang 25 cm, rồi đi thẳng từng đoạn 2 cm tới 60 cm. '
                     'Đang đi mà có mắt thấy tối thì đó là mép sàn (chỗ này không có vạch): lùi về, sang bên kia (biến **bên** đổi dấu) rồi thử lại. '
                     'Qua hộp rồi thì quay về phía đường, chạy tới khi mắt giữa thấy vạch, đi thêm 12 cm cho trục bánh nằm trên vạch và quay lại hướng cũ. '
                     'Cả ba mắt cùng sáng thì xe ngoái phải 15°, trái 30° tìm vạch; không thấy mới là hết đường, đi thêm 6 cm vào sâu trong ô vàng rồi dừng.',
    'sao': 3,
})
print('Đã sinh sân', SAN, 'và bài', MA)
