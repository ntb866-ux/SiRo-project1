# Sinh bài 4 và 5 chặng 8 "Xe bánh mecanum" (thư mục thu-thach/10-xe-mecanum), code mẫu của chúng và sân "kho-hang".
# Chạy: python3 scripts/san/tao-bai-mecanum-2.py
#
# Bài 4 Nhân viên kho: đi ngang dọc kệ, siêu âm ở mũi tìm ô kệ trống rồi đưa mũi xe vào.
# Bài 5 Vòng ra sau bóng: siêu âm ở đuôi đo chỗ bóng, xe đi vòng chữ U mà mũi luôn hướng về gôn
#       (dùng lại sân "san-bong" của chặng 10).
# Ý tưởng từ kho tự động (AGV bánh mecanum) và robot đá bóng RoboCup Junior; bố cục và luật là thiết kế riêng.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe mecanum = điểm giữa 4 bánh.
import json, os
from PIL import Image, ImageDraw, ImageFont

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
CHANG = '10-xe-mecanum'
GYRO = {'loai': 'gyro', 'x': -3, 'z': 3.95}


def luu(thu, ten, du_lieu):
    with open(os.path.join(GOC, thu, CHANG, ten + '.json'), 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def hop(x, y, rong, dai, cao, mau, ten=None):
    v = {'type': 'box', 'position': [round(x, 2), round(y, 2), cao / 2], 'size': [round(rong, 2), round(dai, 2), cao],
         'color': mau, 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}
    if ten:
        v['ten'], v['tenEn'] = ten
    return v


# ---------------------------------------------------------------------------
# Bài 4. Nhân viên kho: tìm ô kệ trống
# ---------------------------------------------------------------------------
# Kệ có 6 ô, mỗi ô rộng 30 cm (lòng ô 28 cm), sâu 25 cm. Mặt trước kệ ở y = 60, lưng kệ ở y = 85.
# Năm ô có kiện hàng, một ô trống. Xe rộng 13,8 cm nên vào giữa ô thì mỗi bên hở khoảng 7 cm.
O_KE, Y_KE, SAU_KE, VACH = 30, 60, 25, 2
X_O = [-75 + O_KE * i for i in range(6)]
MAU_KIEN = ['#C58B4E', '#D9A15F', '#B87B3F', '#CF9654', '#C08548', '#DBA768']
PX = 5


def p(x, y):
    return ((100 + x) * PX, (100 - y) * PX)


anh = Image.new('RGB', (1000, 1000), (214, 217, 221))
d = ImageDraw.Draw(anh)
for k in range(-100, 101, 50):                                                   # mạch ghép tấm bê tông
    d.line([p(k, -100), p(k, 100)], fill=(200, 203, 208), width=3)
    d.line([p(-100, k), p(100, k)], fill=(200, 203, 208), width=3)
d.rectangle([*p(-94, 58), *p(94, 20)], outline=(234, 179, 8), width=8)            # lối đi trước kệ
phong = ImageFont.load_default(size=60)
for i, x in enumerate(X_O):
    d.text(p(x, 6), str(i + 1), font=phong, fill=(90, 98, 110), anchor='mm')      # số thứ tự ô kệ
thu_muc = os.path.join(GOC, 'san', 'kho-hang')
os.makedirs(thu_muc, exist_ok=True)
anh.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
with open(os.path.join(thu_muc, 'world.json'), 'w', encoding='utf-8') as f:
    json.dump({
        'worldName': 'custom', 'tenSan': 'Kho hàng',
        'moTaSan': 'Sân 200 cm × 200 cm nền bê tông. Lối đi viền vàng chạy dọc trước kệ hàng, số 1 đến 6 trên sàn là số thứ tự ô kệ.',
        'options': {
            'imageURL': 'san-robot-ao/san/kho-hang/nen.png', 'groundType': 'box', 'imageScale': 2,
            'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5,
            'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0,
            'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
        }}, f, ensure_ascii=False, indent=2)
    f.write('\n')

KE = [hop(0, Y_KE + SAU_KE + VACH / 2, 6 * O_KE + VACH, VACH, 16, '#475569', ('lưng kệ', 'shelf back'))]
KE += [hop(-90 + O_KE * i, Y_KE + SAU_KE / 2, VACH, SAU_KE, 16, '#475569', ('vách kệ', 'shelf divider')) for i in range(7)]


def vung_trong(i):
    # Điểm giữa xe khi mũi (9,1 cm phía trước) đã vào trong ô ít nhất 9 cm
    return {'x': X_O[i], 'y': 69, 'rong': O_KE - VACH, 'dai': 18}


# (ô trống, y xuất phát): không ô nào ở ngay trước chỗ xuất phát (ô 1)
KHO = [(3, 10), (4, -5), (2, 18), (5, 3)]
NGANG4 = 11           # đi ngang thêm từ lúc thấy ô trống tới giữa ô
BD4 = {'x': X_O[0], 'y': 10, 'goc': 0}
XE4 = {'banh': 'mecanum', 'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [GYRO],
       'son': {'khung': '#ea580c'}}

luu('thu-thach', '04-nhan-vien-kho', {
    'tieuDe': 'Nhân viên kho: tìm ô kệ trống',
    'tieuDeEn': 'Warehouse worker: find the empty shelf bay',
    'thuTu': 40,
    'san': 'kho-hang',
    'anhBai': 'san/kho-hang/thumb.png',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'soDo': ['khoangCach'],
    'hienTiaDo': True,
    'viTriBatDau': BD4,
    'vung': {'oTrong': dict(vung_trong(KHO[0][0]), ten='ô kệ trống', tenEn='empty bay', an=True)},
    'vatThe': KE,
    'bienThe': [{
        'viTriBatDau': {'x': X_O[0], 'y': y, 'goc': 0},
        'vatThe': [hop(x, Y_KE + SAU_KE / 2, O_KE - VACH, SAU_KE, 13, MAU_KIEN[i], ('kiện hàng', 'crate'))
                   for i, x in enumerate(X_O) if i != trong],
        'vung': {'oTrong': vung_trong(trong)},
    } for trong, y in KHO],
    'thoiGianToiDa': 90,
    'deBai': ('Kệ hàng có **6 ô**, năm ô đã xếp kiện hàng, **một ô còn trống**. Xe chở hàng đứng trước ô số 1, mũi quay về phía kệ.\n\n'
              'Hãy cho xe tới gần kệ, **đi ngang dọc theo kệ** để tìm ô trống, rồi **đưa mũi xe vào ô đó** và dừng lại.\n\n'
              'Lối đi trong kho hẹp nên thân xe **không được quay** (lệch tối đa 10°), cũng không được chạm kệ hay kiện hàng.\n\n'
              'Mỗi lần bấm Chạy, ô trống và chỗ xuất phát lại đổi, nên không đo sẵn quãng đường được. Xe có **siêu âm ở mũi**. '
              'Mỗi ô rộng 30 cm, sâu 25 cm.'),
    'nguyenLi': ('**Siêu âm đo khoảng cách bằng thời gian.** Cảm biến phát một xung âm rồi chờ tiếng vọng. Âm đi tới vật rồi quay về nên '
                 'khoảng cách = tốc độ âm × thời gian ÷ 2. Trước kiện hàng, âm dội lại sớm. Trước ô trống, âm phải đi thêm 25 cm tới lưng kệ '
                 'mới dội lại, nên **số đo tăng vọt**.\n\n'
                 '**Vì sao phải đi ngang thêm một đoạn?** Chùm âm tỏa ra thành hình nón, cảm biến nhận tiếng vọng **sớm nhất**, nên ở mép ô trống '
                 'kiện hàng bên cạnh vẫn còn được "nghe" thấy. Xe đang chạy cũng cần một quãng ngắn mới dừng hẳn. Vì vậy xe dừng khi đã lấn vào '
                 'ô khoảng 3 cm, còn cách giữa ô chừng 11 cm.\n\n'
                 '**Vì sao dùng bánh mecanum?** Mũi xe luôn quay về phía kệ, còn xe trượt ngang nhờ tổng hợp lực của 4 bánh. Xe 2 bánh phải '
                 'quay ra, chạy, quay vào ở mỗi ô, vừa lâu vừa cần lối đi rộng. Kho và nhà máy thật cũng dùng xe mecanum vì lí do này.\n\n'
                 'Nói với học sinh: bạn đi ngang như con cua dọc theo dãy tủ, tay luôn đưa ra trước. Tay đang chạm cửa tủ mà bỗng hụt vào trong '
                 'là gặp ngăn trống.'),
    'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'oTrong', 'moTa': 'Mũi xe nằm trong ô kệ trống'}],
    'sao': [
        {'moTa': 'Dừng khi mũi xe đã vào ô kệ trống'},
        {'moTa': 'Không chạm kệ và kiện hàng, thân xe không quay quá 10°',
         'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không chạm kệ và kiện hàng'}, {'loai': 'giuHuong', 'goc': 0, 'saiSo': 10}]},
        {'moTa': 'Dùng siêu âm, tối đa 10 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_khoang_cach', 'tenKhoi': 'khoảng cách siêu âm', 'tenKhoiEn': 'ultrasonic distance'},
                      {'loai': 'soKhoiToiDa', 'khoi': 10}]},
    ],
    'goiY': [
        'Chia việc thành ba bước: tới gần kệ, đi ngang tìm ô trống, đi vào ô. Nhìn bảng số đo: trước kiện hàng và trước ô trống, khoảng cách khác nhau thế nào?',
        {'noiDung': ('Bước 1: **chạy tới mãi**, **đợi đến khi** khoảng cách < 12, **dừng**. Bước 2: **đi ngang sang phải mãi**, '
                     '**đợi đến khi** khoảng cách > 25, **dừng**. Lúc này xe mới ở gần mép trái ô trống, chưa vào giữa.'),
         'moSauLanThu': 1},
        {'noiDung': 'Bước 3: **đi ngang sang phải %d cm** cho xe vào giữa ô, rồi **đi tới 22 cm**. Tổng cộng 8 khối.' % NGANG4, 'moSauLanThu': 2},
    ],
})
code4 = [['chay'], ['cho', ['<', ['kc'], 12]], ['dung'],
         ['chayNgang', 'PHAI'], ['cho', ['>', ['kc'], 25]], ['dung'],
         ['ngang', 'PHAI', NGANG4], ['di', 22]]
luu('code-mau', '04-nhan-vien-kho', {
    'bai': CHANG + '/04-nhan-vien-kho',
    'tenXe': 'Xe kho hàng: bánh mecanum, siêu âm ở mũi',
    'giaiThichXe': 'Bốn bánh mecanum để đi ngang dọc kệ. Siêu âm trên giá mũi luôn nhìn vào kệ. Con quay giữ thân xe không bị xoay.',
    'xe': XE4,
    'chuongTrinh': code4,
    'giaiThichCode': ('Tới gần kệ thì dừng, đi ngang sang phải tới khi khoảng cách tăng vọt là gặp ô trống. '
                      'Đi ngang thêm một đoạn cho vào giữa ô rồi tiến vào.'),
    'sao': 3,
})

# ---------------------------------------------------------------------------
# Bài 5. Vòng ra sau bóng, mũi luôn hướng về gôn
# ---------------------------------------------------------------------------
# Sân "san-bong" (200 × 240 cm): gôn rộng 90 cm ở y = 80, vạch sút đen ở y = 20. Bóng đường kính 11 cm nằm sau đuôi xe.
D_BONG = 11
BONG_VL = {'mass': 50, 'friction': 0.5, 'restitution': 0.2, 'dampLinear': 0.25, 'dampAngular': 0.25}
CUNG = {'mass': 0, 'friction': 1, 'restitution': 0}
NE = 22             # đi ngang để né bóng
LUI = 34            # lùi thêm ngoài khoảng cách đo được
# (x xe và bóng, y xe, y tâm bóng)
BONG = [(0, -15, -52), (-14, -10, -58), (14, -18, -50), (6, -12, -66)]
XE5 = {'banh': 'mecanum', 'sa': [{'gia': 'sau', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [],
       'tren': [GYRO], 'son': {'khung': '#0f766e'}}


def cot(x):
    return {'type': 'cylinder', 'position': [x, 80, 10], 'size': [20, 4], 'color': '#F8FAFC', 'physicsOptions': 'fixed',
            'castShadows': False, 'receiveShadows': False, 'ten': 'cột gôn', 'tenEn': 'goal post'}


luu('thu-thach', '05-vong-ra-sau-bong', {
    'tieuDe': 'Vòng ra sau bóng, mắt không rời gôn',
    'tieuDeEn': 'Get behind the ball, eyes on the goal',
    'thuTu': 50,
    'san': 'san-bong',
    'anhBai': 'san/san-bong/thumb-mecanum.png',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    # Không bật soDo: dòng của bảng ghi "Khoảng cách phía trước", mà siêu âm bài này ở đuôi. Nhãn trên tia đo đã hiện số cm
    'hienTiaDo': True,
    'viTriBatDau': {'x': BONG[0][0], 'y': BONG[0][1], 'goc': 0},
    'vung': {
        'gon': {'x': 0, 'y': 100, 'rong': 90, 'dai': 40, 'ten': 'gôn', 'tenEn': 'goal', 'an': True},
        'cam': {'x': 0, 'y': 70, 'rong': 200, 'dai': 100, 'ten': 'phần sân sau vạch sút', 'tenEn': 'area past the kick line', 'an': True},
    },
    'vatThe': [cot(-47), cot(47)],
    'bienThe': [{
        'viTriBatDau': {'x': x, 'y': y, 'goc': 0},
        'vatThe': [{'type': 'sphere', 'position': [x, yb, D_BONG / 2], 'size': [D_BONG, 0, 0], 'color': '#F97316',
                    'physicsOptions': dict(BONG_VL), 'ten': 'quả bóng', 'tenEn': 'ball'}],
    } for x, y, yb in BONG],
    'thoiGianToiDa': 90,
    'deBai': ('Cầu thủ robot đứng quay mặt về **gôn**, còn **bóng nằm sau lưng**. Hãy vòng ra sau bóng rồi sút bóng vào gôn.\n\n'
              'Luật:\n\n'
              '- Mũi xe phải luôn hướng về gôn: thân xe **không được quay** (lệch tối đa 10°) suốt lượt chạy.\n'
              '- Điểm giữa xe không được vượt qua **vạch đen**. Bóng phải tự lăn phần đường còn lại vào gôn.\n\n'
              'Mỗi lần bấm Chạy, khoảng cách từ xe tới bóng lại đổi. Xe có **siêu âm ở đuôi** (nhìn về phía bóng) và **mắt dò line ở mũi** '
              '(thấy vạch đen). Bóng có đường kính 11 cm, xe dài gần 19 cm.'),
    'nguyenLi': ('**Bóng đi theo hướng của lực đẩy.** Muốn bóng lăn về gôn thì lực phải hướng về gôn, nên xe phải đứng ở phía đối diện: '
                 'gôn, bóng, xe nằm trên một đường thẳng.\n\n'
                 '**Độ dời.** Xe đi sang phải, đi lùi, rồi đi sang trái một đoạn bằng đoạn đầu. Hai đoạn ngang bằng nhau, ngược chiều nên '
                 '**triệt tiêu**. Tổng độ dời chỉ còn đoạn lùi: xe nằm đúng trên đường thẳng cũ, nhưng ở phía sau bóng. Quãng đường đi được '
                 'thì dài hơn độ dời nhiều.\n\n'
                 '**Tính đoạn lùi.** Siêu âm đo từ đuôi xe tới mặt gần của bóng. Xe phải lùi hết khoảng đó, qua cả bóng (11 cm), rồi thêm '
                 'chiều dài thân xe để mũi xe nằm sau bóng, và chừa vài xentimét. Vậy đoạn lùi = số đo + một hằng số.\n\n'
                 '**Quán tính.** Xe dừng ở vạch nhưng bóng không gắn vào xe, nên bóng giữ vận tốc và lăn tiếp, chậm dần vì lực cản.\n\n'
                 'Nói với học sinh: bạn bước sang phải 2 bước, lùi 5 bước, bước sang trái 2 bước. Mặt bạn vẫn nhìn về trước, và bạn chỉ '
                 'như vừa lùi 5 bước.'),
    'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': [2], 'vung': 'gon', 'moTa': 'Bóng nằm trong gôn'}],
    'sao': [
        {'moTa': 'Bóng vào gôn'},
        {'moTa': 'Thân xe không quay quá 10°, xe không vượt vạch đen',
         'dieuKien': [{'loai': 'giuHuong', 'goc': 0, 'saiSo': 10}, {'loai': 'khongVaoVung', 'vung': 'cam', 'moTa': 'Xe không vượt vạch đen'}]},
        {'moTa': 'Dùng siêu âm và mắt dò line, tối đa 12 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_khoang_cach', 'tenKhoi': 'khoảng cách siêu âm', 'tenKhoiEn': 'ultrasonic distance'},
                      {'loai': 'dungKhoi', 'khoi': 'sra_do_sang', 'tenKhoi': 'độ sáng phản xạ (mắt dò line)', 'tenKhoiEn': 'reflected light (line sensor)'},
                      {'loai': 'soKhoiToiDa', 'khoi': 12}]},
    ],
    'goiY': [
        'Vẽ ra giấy: gôn, xe, bóng trên một đường thẳng. Xe phải tới phía dưới bóng mà không quay đầu và không chạm bóng. Đường đi giống chữ U.',
        {'noiDung': ('Đo **trước khi** đi: đặt biến **cách** = khoảng cách siêu âm (vì đi ngang rồi thì siêu âm không còn thấy bóng). '
                     'Sau đó: đi ngang phải %d, đi lùi (cách + %d), đi ngang trái %d.' % (NE, LUI, NE)),
         'moSauLanThu': 1},
        {'noiDung': ('Sút: đặt tốc độ 100, **chạy tới mãi**, **đợi đến khi** độ sáng giữa < 30, **dừng**. '
                     'Thêm **đợi 5 giây** ở cuối để bóng lăn tới gôn trước khi chấm.'),
         'moSauLanThu': 2},
    ],
})
luu('code-mau', '05-vong-ra-sau-bong', {
    'bai': CHANG + '/05-vong-ra-sau-bong',
    'tenXe': 'Cầu thủ mecanum: siêu âm ở đuôi, mắt dò line ở mũi',
    'giaiThichXe': ('Bốn bánh mecanum để đi vòng mà không quay thân. Siêu âm ở giá đuôi đo khoảng cách tới bóng phía sau. '
                    'Mắt dò line ở mũi thấy vạch sút. Con quay giữ hướng.'),
    'xe': XE5,
    'chuongTrinh': [['datBien', 'cách', ['kc']], ['ngang', 'PHAI', NE], ['lui', ['+', ['bien', 'cách'], LUI]], ['ngang', 'TRAI', NE],
                    ['toc', 100], ['chay'], ['cho', ['<', ['sang', 'GIUA'], 30]], ['dung'], ['nghi', 5]],
    'giaiThichCode': ('Đo khoảng cách tới bóng và nhớ vào biến, đi hình chữ U ra sau bóng (hai đoạn ngang bằng nhau), '
                      'rồi tăng tốc đẩy bóng và dừng ở vạch đen cho bóng tự lăn vào gôn.'),
    'sao': 3,
})
print('Đã sinh bài 4, 5, code mẫu và sân kho-hang')
