# Sinh sân + bài + code mẫu "Vật cản và lối bị chặn", chuyển từ map Line Following › Obstacles 2 của GEARS.
# Chạy: python3 scripts/san/tao-bai-gears-obstacles2.py
# Kết quả: san/gears-obstacles2/, thu-thach/09-do-line-nang-cao/obstacles2-vat-can-loi-bi-chan.json,
#          code-mau/09-do-line-nang-cao/obstacles2-vat-can-loi-bi-chan.json
#
# Map gốc (public/js/worlds/world_LineFollowing.js, loadObstacles2): sân 100 × 300 cm, một đường đen thẳng
# có một khúc lượn (y từ -70 đến -17), ba khối 20 × 20 × 20 cm nằm trên đường ở y = -98, -2, 90. Cạnh mỗi
# khối có một khối 30 × 20 cm đặt ngẫu nhiên bên trái hoặc bên phải (x = ±30; ở đây ±34, xem X_CHAN) để chặn một phía:
#   khối 1: khối chặn ở y = -123 (TRƯỚC vật cản, sát chỗ xe dừng)
#   khối 2: khối chặn ở y = -2   (NGANG vật cản, khe giữa hai khối chỉ 9 cm, xe không lọt)
#   khối 3: khối chặn ở y = 115  (SAU vật cản, xe không quay về đường được phía đó)
# GEARS gieo ngẫu nhiên mỗi lần đặt lại; ở đây là 8 phiên bản sân (bienThe), mỗi lần bấm Chạy chọn một bản.
#
# Quy ước như tao-san-cam-bien.py: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng.
# Ảnh gốc 1000 × 3000 px, 10 px/cm: đã kiểm tra trong GEARS rằng mép trên ảnh là y = +150 (khúc lượn ở
# nửa dưới, giữa khối 1 và khối 2).
import json
import math
import os
from PIL import Image, ImageDraw

DAY = os.path.join(os.path.dirname(__file__), '..', '..')
PUBLIC = os.path.join(DAY, 'public', 'san-robot-ao')
MA = 'obstacles2-vat-can-loi-bi-chan'
CHANG = '09-do-line-nang-cao'
SAN = 'gears-obstacles2'
ANH_GOC = os.path.join(DAY, 'public', 'textures', 'maps', 'Line Following', 'Obstacles 2.png')

RONG, DAI, PX = 100, 300, 10
DEN = (20, 20, 20)
VANG_NHAT = (253, 224, 102)
CAM_NHAT = (255, 196, 120)
MAU_KHOI = '#CC1ACC'      # màu vật cản của GEARS
NGUONG = 65
BAT_DAU = (0, -135)   # như GEARS: vật cản 1 đã ở ngay trước mặt, xe không bám vạch mà dừng luôn, nằm đúng giữa vạch
# Khối chặn: GEARS đặt ở x = ±30 (mặt trong cách tâm đường 15 cm). Xe mẫu dài hơn robot GEARS: mũi xe quét
# tới 14,4 cm khi quay tại chỗ, và khi quay tâm xe có thể trôi 2–3 cm, nên ở vật cản 1 (khối chặn ngay cạnh
# xe) hay quệt. Dời ra ±34 (mặt trong 19 cm, mặt ngoài cách tường 1 cm). Vẫn chặn được: khe giữa vật cản và
# khối chặn còn 9 cm, xe rộng gần 10 cm cộng bánh.
X_CHAN = 34
Y_DICH = 126   # không đặt sát mép trên: mũi xe dài 13,6 cm, xe dừng ở vạch còn cách tường bao > 10 cm


def px(x, y):
    return ((x + RONG / 2) * PX, (DAI / 2 - y) * PX)


def hcn(d, x, y, rong, dai, mau):
    x0, y0 = px(x - rong / 2, y + dai / 2)
    x1, y1 = px(x + rong / 2, y - dai / 2)
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=mau)


def luu_json(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


# ---- sân -----------------------------------------------------------------------------------------
def tao_san():
    goc = Image.open(ANH_GOC).convert('L')
    assert goc.size == (RONG * PX, DAI * PX)
    im = Image.new('RGB', goc.size, (255, 255, 255))
    d = ImageDraw.Draw(im)
    # Dấu xuất phát (chữ V cam nhạt) và ô vàng của đích vẽ TRƯỚC, đường đen vẽ đè lên sau
    x, y = BAT_DAU
    d.line([px(x + 7, y - 4), px(x, y + 4), px(x - 7, y - 4)], fill=CAM_NHAT, width=12, joint='curve')
    hcn(d, 0, Y_DICH, 26, 26, VANG_NHAT)
    den = goc.point(lambda v: 255 if v < 128 else 0)
    im.paste(DEN, (0, 0), den)
    hcn(d, 0, Y_DICH, 20, 4, DEN)          # vạch đích: thanh ngang 20 × 4 cm, rộng và dày để hai mắt ngoài cùng thấy
    thu_muc = os.path.join(PUBLIC, 'san', SAN)
    os.makedirs(thu_muc, exist_ok=True)
    im.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    im.resize((100, 300), Image.LANCZOS).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
    luu_json(os.path.join(thu_muc, 'world.json'), {
        'worldName': 'custom',
        'tenSan': 'Vật cản và lối bị chặn (GEARS Obstacles 2)',
        'moTaSan': 'Sân 100 × 300 cm chuyển từ map Line Following › Obstacles 2 của GEARS: đường đen rộng 2 cm đi thẳng lên, có một khúc lượn; ba vật cản 20 × 20 cm nằm trên đường, mỗi vật cản có một khối chặn ở một bên. Cuối đường là vạch đích trong ô vàng.',
        'options': {
            'imageURL': 'san-robot-ao/san/' + SAN + '/nen.png',
            'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center'
        }
    })


def khoi(x, y, rong, dai, cao=20):
    return {'type': 'box', 'position': [x, y, cao / 2], 'size': [rong, dai, cao], 'color': MAU_KHOI,
            'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}


VAT_CAN = [khoi(0, -98, 20, 20), khoi(0, -2, 20, 20), khoi(0, 90, 20, 20)]
Y_CHAN = [-123, -2, 115]


def bien_the():
    ds = []
    for i in range(8):
        ben = [1 if (i >> k) & 1 else -1 for k in range(3)]   # +1: khối chặn bên phải
        ten = ', '.join(('chặn phải' if b > 0 else 'chặn trái') for b in ben)
        ds.append({'ten': 'vật cản 1, 2, 3: ' + ten,
                   'vatThe': [khoi(X_CHAN * b, y, 30, 20) for b, y in zip(ben, Y_CHAN)]})
    return ds


# ---- chương trình mẫu (DSL của core/code-mau.js) ----------------------------------------------
def nho(ten):
    return ['<', ['sang', ten], NGUONG]


BAM_VACH = [['neu', nho('TRAI'), [['banh', -12, 25]],
             [['neu', nho('PHAI'), [['banh', 25, -12]],
               [['banh', 20, 20]]]]]]
CACH = 12          # dừng khi vật cản còn cách cảm biến siêu âm 12 cm
NGANG = 25         # đi ngang 25 cm sang một bên: giữa lối trống (vật cản tới 10 cm, tường ở 50 cm)
LUI_TOI = 16       # vật cản 2, 3: lùi tới khi siêu âm đo hơn 16 cm
VUOT = 60          # đi dọc 60 cm để qua hẳn vật cản


def ve_duong(trai):
    """Vòng qua vật cản. Xe đang đứng cạnh vật cản ở phía đã chọn, mặt hướng lên.
    Đi dọc qua vật cản, quay về phía đường, chạy tới khi mắt giữa thấy vạch thì dừng (xe còn trôi khoảng 2 cm,
    trục bánh dừng cách vạch vài cm về phía xe đến) rồi quay lên. Không đi thêm: phía bên kia có thể có khối chặn
    (vật cản 3) chỉ cách vạch 19 cm, mũi xe dài 13,6 cm."""
    vao, ra = ('phai', 'trai') if trai else ('trai', 'phai')
    return [['di', VUOT], [vao, 90], ['toc', 20],
            ['chay'], ['cho', nho('GIUA')],
            ['dung'], [ra, 90], ['toc', 50]]


def chuong_trinh():
    # Xe có thể dừng khi đang lượn (vật cản 2 nằm ngay sau khúc lượn) nên mũi xe lệch khỏi hướng 0.
    # Con quay đo góc so với lúc xuất phát: xoay chậm tới khi góc về 0, rồi đặt lại góc quay về 0 để
    # các lần quay 90° sau tính từ hướng thẳng này.
    thang_lai = [['toc', 15],
                 ['neu', ['>', ['goc'], 1], [['xoay', 'TRAI'], ['cho', ['<', ['goc'], 1]], ['dung']]],
                 ['neu', ['<', ['goc'], -1], [['xoay', 'PHAI'], ['cho', ['>', ['goc'], -1]], ['dung']]],
                 ['goc0'], ['toc', 50]]
    # Vật cản 1: khối chặn nằm TRƯỚC vật cản, ngay cạnh chỗ xe đứng. Quay phải đo: gần (< 24 cm) là bị chặn.
    vat_can_1 = thang_lai + [
        ['phai', 90],
        ['neu', ['>', ['kc'], 24],
         [['di', NGANG], ['trai', 90]] + ve_duong(False),
         [['trai', 180], ['di', NGANG], ['phai', 90]] + ve_duong(True)]]
    # Vật cản 2, 3: khối chặn nằm NGANG hoặc SAU vật cản. Lùi tới khi cách vật cản 16 cm (để quay mặt lên ở
    # bên cạnh không quệt khối chặn), đi ngang sang phải rồi nhìn lên: thấy vật trong 50 cm là bị chặn.
    vat_can_2_3 = thang_lai + [
        ['chayLui'], ['cho', ['>', ['kc'], LUI_TOI]], ['dung'],
        ['phai', 90], ['di', NGANG], ['trai', 90],
        ['neu', ['>', ['kc'], 50],
         ve_duong(False),
         [['trai', 90], ['toc', 20], ['chay'], ['cho', nho('GIUA')], ['toc', 50], ['di', NGANG], ['phai', 90]] + ve_duong(True)]]
    return [
        ['goc0'], ['nghi', 0.5],     # chờ cảm biến siêu âm có số đo đầu tiên
        ['lapDen', ['<', ['kc'], CACH], BAM_VACH],
        ['dung'],
    ] + vat_can_1 + [
        ['lap', 2, [
            ['lapDen', ['<', ['kc'], CACH], BAM_VACH],
            ['dung'],
        ] + vat_can_2_3],
        ['lapDen', ['va', nho('TRAI'), nho('PHAI')], BAM_VACH],
        ['dung'],
    ]


def tao_bai():
    bai = {
        'tieuDe': 'Vật cản và lối bị chặn',
        'tieuDeEn': 'Obstacles and blocked path',
        'thuTu': 40,  # vị trí trong chặng (không có mục lục chung)
        'nguon': 'GEARS · Line Following › Obstacles 2',
        'san': SAN,
        'robot': 'do-line',
        'cheDo': 'co-ban',
        'hienTiaDo': True,
        'viTriBatDau': {'x': BAT_DAU[0], 'y': BAT_DAU[1], 'goc': 0},
        'vung': {
            'kt1': {'ten': 'đường sau vật cản 1', 'tenEn': 'line after obstacle 1', 'x': 0, 'y': -70, 'rong': 16, 'dai': 16, 'an': True},
            'kt2': {'ten': 'đường sau vật cản 2', 'tenEn': 'line after obstacle 2', 'x': 0, 'y': 30, 'rong': 16, 'dai': 16, 'an': True},
            'kt3': {'ten': 'đường sau vật cản 3', 'tenEn': 'line after obstacle 3', 'x': 0, 'y': 112, 'rong': 16, 'dai': 16, 'an': True},
            'dich': {'ten': 'vạch đích', 'tenEn': 'finish line', 'x': 0, 'y': Y_DICH - 6, 'rong': 16, 'dai': 14, 'an': True},
        },
        'vatThe': VAT_CAN,
        'bienThe': bien_the(),
        'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai', 'khoangCach'],
        'nguong': NGUONG,
        'deBai': (
            'Đường đen chạy thẳng lên, có một khúc lượn. **Ba vật cản** (khối tím 20 × 20 cm) nằm ngay trên đường. '
            'Cạnh mỗi vật cản có thêm một **khối chặn** ở bên trái hoặc bên phải, nên chỉ **một phía** đi vòng được:\n\n'
            '- vật cản 1: khối chặn nằm **trước** vật cản, sát chỗ xe dừng;\n'
            '- vật cản 2: khối chặn nằm **ngang** vật cản, khe giữa hai khối chỉ 9 cm, xe không lọt;\n'
            '- vật cản 3: khối chặn nằm **sau** vật cản, chắn chỗ quay về đường.\n\n'
            'Mỗi lần bấm ▶ Chạy, khối chặn có thể đổi bên. Robot phải **bám vạch**, dùng **cảm biến siêu âm** để phát hiện vật cản và tìm phía còn trống, '
            'vòng qua rồi **quay lại đường**, cuối cùng **dừng ở vạch đích** (thanh đen ngang trong ô vàng).'
        ),
        'nguyenLi': (
            'Bài ghép hai cảm biến. **Mắt dò line** (hồng ngoại) đo ánh sáng phản xạ từ mặt sân: nền trắng phản xạ nhiều, vạch đen hấp thụ gần hết. '
            '**Cảm biến siêu âm** phát xung âm thanh tần số 40 kHz và đo thời gian tiếng vọng quay về: khoảng cách = vận tốc âm (≈ 343 m/s) × thời gian ÷ 2.\n\n'
            'Siêu âm chỉ nhìn **phía trước** trong một hình nón hẹp (khoảng ±20°). Vì vậy muốn biết bên nào bị chặn, robot phải **quay mặt** về phía đó rồi đo. '
            'Khối chặn ngang hay sau vật cản không nằm ngay bên cạnh xe, nên robot phải **đi ngang một đoạn rồi nhìn lên** mới thấy nó. '
            'Sóng âm gặp mặt vật **nghiêng quá** (tia đi gần như song song với mặt, lệch hơn khoảng 45° so với phương vuông góc) thì phản xạ đi chỗ khác, không quay về cảm biến: cảm biến "không thấy" mặt đó. Vì vậy phải nhìn **thẳng vào** mặt khối chặn.\n\n'
            'Đây là cách robot thật dò đường: mỗi lần đo chỉ trả lời một câu hỏi \"phía trước có gì không, cách bao xa\".\n\n'
            'Nói với học sinh: siêu âm giống như dơi kêu rồi nghe tiếng vọng. Dơi phải quay đầu về hướng nào thì mới \"nghe\" được hướng đó.'
        ),
        'mucTieu': [
            {'loai': 'quaCacVung', 'vung': ['kt1', 'kt2', 'kt3'], 'theoThuTu': True,
             'moTa': 'Vòng qua cả 3 vật cản và quay lại đường sau mỗi vật cản'},
            {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở vạch đích'},
        ],
        'sao': [
            {'moTa': 'Vượt 3 vật cản và dừng ở vạch đích'},
            {'moTa': 'Không đụng vật cản, khối chặn hay tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Tới đích trong tối đa 150 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 150}]},
        ],
        'goiY': [
            'Chia bài thành từng phần: **bám vạch cho tới khi** siêu âm đo được vật cản gần (dưới 12 cm), **vòng qua**, rồi làm lại cho vật cản sau. '
            'Vật cản 2 và 3 giống nhau (khối chặn ở ngang hoặc sau vật cản) nên phần của chúng **lặp 2 lần**; vật cản 1 khác (khối chặn ở ngay cạnh xe) nên viết riêng.',
            {'noiDung': 'Làm sao biết bên nào trống? Ở **vật cản 1**, **quay phải 90°** rồi đo: dưới 24 cm là khối chặn ở ngay bên phải. '
                        'Ở **vật cản 2, 3**: **đi lùi cho tới khi** khoảng cách > 16 cm, **quay phải 90°**, **đi ngang 25 cm**, **quay trái 90°** cho mặt hướng lên rồi đo: dưới 50 cm nghĩa là khối chặn nằm phía trước, phải sang bên trái: quay trái, đặt tốc độ 20 %, **đi tới mãi**, **đợi đến khi** mắt giữa < 65 (xe vừa băng qua vạch), **đi tới 25 cm**, quay phải.',
             'moSauLanThu': 1},
            {'noiDung': 'Vật cản 2 nằm ngay sau khúc lượn, nên lúc dừng mũi xe thường lệch. Trước khi quay 90°, cho xe **quay chậm tới khi** góc quay (con quay) về 0, rồi **đặt lại góc quay về 0**. '
                        'Nhớ **đặt lại góc quay về 0** ngay đầu chương trình.',
             'moSauLanThu': 2},
            {'noiDung': 'Vòng qua khi đã đứng đúng phía: **đi tới 60 cm** (qua hẳn vật cản), quay về phía đường, đặt tốc độ 20 %, **đi tới mãi**, **đợi đến khi** mắt giữa < 65, **dừng lại**, quay lên rồi đặt lại tốc độ 50 %. Đừng đi thêm: bên kia vạch có thể có khối chặn. '
                        'Sau 3 vật cản: bám vạch **cho đến khi** mắt trái < 65 **và** mắt phải < 65 (vạch đích), **dừng lại**.',
             'moSauLanThu': 3},
        ],
        'thoiGianToiDa': 240,
    }
    luu_json(os.path.join(PUBLIC, 'thu-thach', CHANG, MA + '.json'), bai)

    mau = {
        'bai': CHANG + '/' + MA,
        'tenXe': 'Xe ba mắt dò line và siêu âm',
        'giaiThichXe': 'Ba mắt dò line dưới gầm, cách nhau 3 cm, trước trục bánh 4 cm (như xe ở bài ngã rẽ) để bám vạch. Cảm biến siêu âm gắn ở giá mũi, nhìn thẳng phía trước để phát hiện vật cản và khối chặn. Con quay giúp các lệnh quay 90° chính xác.',
        'xe': {
            'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}],
            'duoi': [],
            'gam': [{'loai': 'doLine', 'x': -3, 'z': 4}, {'loai': 'doLine', 'x': 0, 'z': 4}, {'loai': 'doLine', 'x': 3, 'z': 4}],
            'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
            'son': {'khung': '#8e24aa'},
        },
        'chuongTrinh': chuong_trinh(),
        'giaiThichCode': (
            'Mỗi vật cản: bám vạch tới khi siêu âm đo dưới 12 cm thì dừng, xoay chậm tới khi con quay chỉ về 0 rồi đặt lại góc quay về 0 '
            '(vật cản 2 nằm ngay sau khúc lượn nên lúc dừng mũi xe có thể lệch 10–20°; thẳng lại thì các lần quay 90° sau mới đúng hướng). '
            'Vật cản 1: quay phải đo, dưới 24 cm là khối chặn ở ngay cạnh nên quay sang trái; trống thì đi ngang 25 cm sang phải. '
            'Vật cản 2, 3 (vòng lặp 2 lần): lùi tới khi cách vật cản hơn 16 cm (đứng xa ra để lúc quay mặt lên bên cạnh không quệt khối chặn), đi ngang 25 cm sang phải, quay mặt lên đo: dưới 50 cm là khối chặn nằm ngang hoặc sau vật cản, nên quay trái chạy sang bên kia, lấy vạch làm mốc: băng qua vạch thì đi thêm 25 cm (chỗ xe dừng trước vật cản 2 lệch theo khúc lượn, đi đúng 50 cm thì có khi sát tường). '
            'Đứng đúng phía rồi, xe đi dọc 60 cm qua hẳn vật cản, quay về phía đường, chạy chậm (20 %) tới khi mắt giữa thấy vạch thì dừng rồi quay lên; không đi thêm vì ở vật cản 3 khối chặn bên kia vạch chỉ cách vạch 19 cm mà mũi xe dài 13,6 cm. '
            'Khối "đợi đến khi" đọc cảm biến liên tục; nếu đặt "đi tới mãi" trong vòng lặp thì mỗi lần lặp khối này tốn 0,3 giây tăng tốc nên có thể lướt qua vạch. '
            'Sau 3 vật cản, bám vạch tới khi hai mắt ngoài cùng thấy đen (vạch đích) thì dừng.'
        ),
        'sao': 3,
    }
    luu_json(os.path.join(PUBLIC, 'code-mau', CHANG, MA + '.json'), mau)


if __name__ == '__main__':
    tao_san()
    tao_bai()
    print('xong', MA)
