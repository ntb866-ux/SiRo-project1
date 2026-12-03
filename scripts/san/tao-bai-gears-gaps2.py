# Sinh sân + bài + code mẫu "Vạch đứt 2" từ map Line Following "Gaps 2" của GEARS.
# Chạy: python3 scripts/san/tao-bai-gears-gaps2.py
# Kết quả: public/san-robot-ao/san/gears-gaps2/, thu-thach/09-do-line-nang-cao/gaps2-vach-dut-2.json,
#          code-mau/09-do-line-nang-cao/gaps2-vach-dut-2.json
#
# Ảnh gốc: public/textures/maps/Line Following/Gaps 2.png (có sẵn trong GEARS, 1000 × 2000 px, 1 px = 1 mm),
# nên sân là 100 × 200 cm. Giữ nguyên đường đen của bản gốc, chỉ vẽ thêm dấu xuất phát và ô đích màu vàng.
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải thì góc tăng.
#
# Đường gồm 11 mảnh hình chữ L, đặt so le hai bên. Mỗi mảnh: đi thẳng vài cm, gãy 90°, đi tiếp 6–8 cm rồi
# hết vạch. Khoảng trống giữa hai mảnh dài 10 cm (chỗ đầu) rồi 20 cm, nằm đúng trên phần kéo dài của đoạn
# vạch vừa hết: xe giữ hướng đi thẳng qua thì gặp lại vạch.
import json
import os
from PIL import Image, ImageDraw, ImageFont

DAY = os.path.join(os.path.dirname(__file__), '..', '..')
PUBLIC = os.path.join(DAY, 'public')
SRA = os.path.join(PUBLIC, 'san-robot-ao')
GOC_ANH = os.path.join(PUBLIC, 'textures', 'maps', 'Line Following', 'Gaps 2.png')
TEN_SAN = 'gears-gaps2'
CHANG = '09-do-line-nang-cao'
MA_BAI = 'gaps2-vach-dut-2'
PX = 10                       # điểm ảnh mỗi cm
RONG, DAI = 100, 200          # cm
DEN = (20, 20, 20)
VANG_NHAT = (253, 224, 102)   # kênh đỏ cao: mắt hồng ngoại coi như nền trắng
CAM_NHAT = (255, 196, 120)
CHU = (110, 118, 130)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

XUAT_PHAT = (16, -85)         # đoạn vạch đầu tiên ở x ≈ 16
DICH_X, DICH_Y = 18.75, 91    # đoạn vạch cuối (x ≈ 18,75) chạy lên mép trên sân


def px(x, y):
    return ((x + RONG / 2) * PX, (DAI / 2 - y) * PX)


def hcn(d, x, y, rong, dai, mau):
    x0, y0 = px(x - rong / 2, y + dai / 2)
    x1, y1 = px(x + rong / 2, y - dai / 2)
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=mau)


def chu(d, x, y, s, co=40):
    d.text(px(x, y), s, fill=CHU, font=ImageFont.truetype(FONT, co), anchor='mm')


def luu_json(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


# ---- sân -----------------------------------------------------------------------------------------
def tao_san():
    goc = Image.open(GOC_ANH).convert('L')
    assert goc.size == (RONG * PX, DAI * PX)
    mat_na = goc.point(lambda v: 255 if v < 128 else 0)      # điểm đen của đường gốc
    im = Image.new('RGB', goc.size, (255, 255, 255))
    d = ImageDraw.Draw(im)
    # Dấu xuất phát và ô vàng vẽ trước, đường đen của bản gốc dán đè lên sau
    x, y = XUAT_PHAT
    d.line([px(x + 7, y - 4), px(x, y + 4), px(x - 7, y - 4)], fill=CAM_NHAT, width=12, joint='curve')
    hcn(d, DICH_X, DICH_Y, 22, 14, VANG_NHAT)
    im.paste(DEN, mask=mat_na)
    chu(d, -22, -85, 'XUẤT PHÁT')
    chu(d, -18, 91, 'ĐÍCH')

    thu_muc = os.path.join(SRA, 'san', TEN_SAN)
    os.makedirs(thu_muc, exist_ok=True)
    im.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    im.resize((100, 200), Image.LANCZOS).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
    luu_json(os.path.join(thu_muc, 'world.json'), {
        'worldName': 'custom',
        'tenSan': 'Vạch đứt 2',
        'moTaSan': 'Sân 100 × 200 cm theo map "Gaps 2" của GEARS: 11 mảnh vạch đen rộng 2 cm hình chữ L, giữa các mảnh '
                   'là khoảng trống 10–20 cm. Ô đích màu vàng ở đầu trên sân, chỗ đoạn vạch cuối chạy lên.',
        'options': {
            'imageURL': 'san-robot-ao/san/' + TEN_SAN + '/nen.png',
            'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center'
        }
    })


# ---- bài -----------------------------------------------------------------------------------------
# Tâm 9 mảnh vạch giữa đường (đo từ ảnh gốc), theo thứ tự xe đi qua. Vùng ẩn 18 × 18 cm.
MANH = [(-6, -48.9), (17.3, -42.3), (17.3, -15.4), (-9.6, -10.2), (-10.3, 16.9),
        (16.3, 21.4), (16.8, 47.9), (-9.2, 52.4), (-9.2, 78.9)]
SO_GOC = 12   # đường có 12 góc vuông; rẽ xong góc cuối là tới ô đích
DI_CUOI = 2    # rẽ xong góc cuối, đi thêm 2 cm vào giữa ô đích
K = float(os.environ.get('K', 1.0))      # hệ số lái tỉ lệ (% bánh mỗi độ lệch)
A = float(os.environ.get('A', 0.2))      # độ lệch hướng mỗi đơn vị chênh sáng hai mắt bên
TOC = int(os.environ.get('TOC', 10))
DEN_HAN = 50   # ngưỡng: mắt bên dưới 50 là nằm hẳn trên vạch (thanh ngang của góc vuông)
DI = float(os.environ.get('DI', 4))      # thấy thanh ngang thì đi thêm DI cm cho trục bánh tới góc


def tao_bai():
    vung = {}
    for i, (x, y) in enumerate(MANH, 1):
        vung['m%d' % i] = {'ten': 'mảnh vạch %d' % i, 'tenEn': 'line piece %d' % i, 'x': x, 'y': y,
                           'rong': 18, 'dai': 18, 'an': True}
    vung['dich'] = {'ten': 'ô đích', 'tenEn': 'finish box', 'x': DICH_X, 'y': DICH_Y - 5,
                    'rong': 18, 'dai': 12, 'an': True}
    bai = {
        'tieuDe': 'Vạch đứt 2: vượt khoảng trống dài',
        'tieuDeEn': 'Gaps 2: crossing long gaps',
        'thuTu': 20,  # vị trí trong chặng (không có mục lục chung)
        'san': TEN_SAN,
        'robot': 'do-line',
        'cheDo': 'co-ban',
        'viTriBatDau': {'x': XUAT_PHAT[0], 'y': XUAT_PHAT[1], 'goc': 0},
        'vung': vung,
        'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai'],
        'nguong': DEN_HAN,
        'deBai': 'Đường đen bị **cắt thành 11 mảnh**. Mỗi mảnh có một **góc vuông** rồi **hết vạch**; mảnh sau nằm '
                 'cách đó **20 cm**, đúng trên đường kéo dài của đoạn vạch vừa hết. Cả đường có **12 góc vuông** '
                 '(mảnh đầu tiên có 2 góc).\n\n'
                 'Hãy cho robot đi theo đường, **đi thẳng qua các khoảng trống**, qua đủ 11 mảnh và **dừng trong ô '
                 'vàng** ở đầu trên sân.\n\n'
                 'Quan sát: khi xe ra khỏi một góc vuông, xe có thật sự chĩa thẳng theo vạch không? Lệch 10° thì đi '
                 'hết 20 cm khoảng trống xe trượt sang ngang bao nhiêu?',
        'nguyenLi': 'Bám vạch kiểu bật/tắt (mắt nào thấy đen thì quay về phía đó) giữ được xe **trên vạch** nhưng '
                    'không giữ được **hướng**: xe luôn lắc qua lắc lại, nhất là ngay sau một góc vuông. Trên khoảng '
                    'trống không còn vạch để sửa, sai lệch hướng biến thành sai lệch ngang: '
                    'lệch ngang = quãng đường × tan(góc lệch). Với 20 cm, lệch 10° đã thành 3,5 cm, lệch 15° '
                    'thành 5,4 cm, trong khi vạch chỉ rộng 2 cm.\n\n'
                    'Cách giải: dùng **con quay (gyro)** làm la bàn. Mọi đoạn vạch trên sân đều chạy theo một trong '
                    'bốn hướng 0°, 90°, 180°, 270°. Robot nhớ **hướng chuẩn** (biến `huong`) và luôn lái theo gyro '
                    'cho đúng hướng đó (điều khiển tỉ lệ: lệch càng nhiều lái càng mạnh). Hai mắt bên chỉ dùng để '
                    'sửa nhẹ: vạch lệch về bên nào thì mắt bên đó tối hơn, robot nhắm lệch về bên đó vài độ cho '
                    'tâm xe trở lại giữa vạch. Ở khoảng trống hai mắt bên đều trắng nên robot chỉ còn giữ hướng.\n\n'
                    'Góc vuông: thanh ngang của chữ L chạy qua đúng một mắt bên, mắt đó đọc rất tối (dưới 50). Robot '
                    'đi thêm 4 cm cho trục bánh tới góc (mắt nằm trước trục bánh 4 cm), quay 90° về bên đó và đổi '
                    'hướng chuẩn thêm ±90°. Đếm đủ 12 góc là tới đích.\n\n'
                    'Một điều về tốc độ: mỗi lần đọc cảm biến tốn thời gian. Trong mỗi vòng lặp, đọc mỗi cảm biến '
                    '**một lần** vào biến rồi mới so sánh; đọc đi đọc lại thì vòng lặp chậm, xe chạy quá thanh '
                    'ngang 2 cm mà chương trình không kịp thấy.\n\n'
                    'Nói với học sinh: đi qua một quãng đường mất vạch kẻ, người lái xe nhìn la bàn để giữ '
                    'hướng, không lái theo cảm giác. Robot cũng vậy: hết vạch thì tin gyro.',
        'mucTieu': [
            {'loai': 'quaCacVung', 'vung': ['m%d' % i for i in range(1, len(MANH) + 1)], 'theoThuTu': True,
             'moTa': 'Robot đi qua lần lượt các mảnh vạch'},
            {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Robot dừng trong ô đích'},
        ],
        'sao': [
            {'moTa': 'Qua đủ các mảnh vạch và dừng trong ô đích'},
            {'moTa': 'Dùng con quay (gyro) để giữ hướng qua khoảng trống',
             'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_goc_quay'}]},
            {'moTa': 'Tới đích trong tối đa 150 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 150}]},
        ],
        'goiY': [
            'Thử chương trình bám vạch 3 mắt của bài trước, thêm một nhánh: **cả ba mắt thấy trắng thì đi '
            'thẳng**. Xe trượt khỏi đường ở khoảng trống nào, vì sao? Lúc xe vào khoảng trống, góc quay đang là bao nhiêu?',
            {'noiDung': 'Đặt **góc quay về 0** lúc xuất phát, tạo biến **huong** = 0 (hướng chuẩn). Đi thẳng theo '
                        'gyro: **chạy bánh** (10 − lệch) % / (10 + lệch) %, với lệch = góc quay − huong. Gặp góc vuông '
                        '(mắt trái hoặc mắt phải < 50): **đi 4 cm**, **quay 90°** về bên đó, đổi huong thêm −90 '
                        '(trái) hoặc +90 (phải).',
             'moSauLanThu': 1},
            {'noiDung': 'Lời giải: **lặp cho đến khi** số góc đã rẽ = 12 { đặt trai = độ sáng trái, phai = độ sáng '
                        'phải, lech = góc quay − huong; **nếu** trai < 50 **thì** đi 4 cm, quay trái 90°, huong −90, '
                        'số góc +1; **nếu** phai < 50 **thì** đi 4 cm, quay phải 90°, huong +90, số góc +1; **chạy '
                        'bánh** (10 − s) % / (10 + s) % với s = lech + 0,2 × (phai − trai) }; **đi 2 cm**; **dừng lại**.',
             'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 240,
    }
    luu_json(os.path.join(SRA, 'thu-thach', CHANG, MA_BAI + '.json'), bai)


# ---- code mẫu ------------------------------------------------------------------------------------
# Mỗi vòng lặp đọc mỗi cảm biến MỘT lần vào biến (trai, phai, lech) rồi mới tính: đọc cảm biến tốn thời gian,
# đọc lại nhiều lần thì vòng lặp chậm, xe đi quá thanh ngang 2 cm mà chương trình không kịp thấy (đo trên trình
# duyệt không có card đồ hoạ: mỗi lần đọc cảm biến ≈ một khung hình 0,05 s, ở 10 % xe đi ≈ 0,4 cm mỗi lần đọc).
B = lambda ten: ['bien', ten]


def tao_code_mau():
    # Lệch so với hướng mong muốn: lệch gyro so với hướng chuẩn, cộng phần sửa ngang theo hai mắt bên
    # (vạch lệch sang trái thì mắt trái tối hơn, phai − trai dương, xe nhắm lệch về trái một chút).
    sai = ['+', B('lech'), ['*', A, ['-', B('phai'), B('trai')]]]

    def goc_vuong(mat, lenh, doi):
        return ['neu', ['<', B(mat), DEN_HAN],
                [['di', DI], [lenh, 90], ['tangBien', 'huong', doi], ['tangBien', 'goc_da_re', 1]]]
    ct = [
        ['goc0'],
        ['datBien', 'huong', 0],
        ['datBien', 'goc_da_re', 0],
        ['lapDen', ['=', B('goc_da_re'), SO_GOC], [
            ['datBien', 'trai', ['sang', 'TRAI']],
            ['datBien', 'phai', ['sang', 'PHAI']],
            ['datBien', 'lech', ['-', ['goc'], B('huong')]],
            # Góc vuông: mắt bên nằm hẳn trên vạch (thanh ngang của chữ L)
            goc_vuong('trai', 'trai', -90),
            goc_vuong('phai', 'phai', 90),
            # Còn lại (trên vạch thẳng hay ở khoảng trống): lái tỉ lệ theo gyro, giữ hướng chuẩn
            ['banh', ['-', TOC, ['*', K, sai]], ['+', TOC, ['*', K, sai]]],
        ]],
        ['di', DI_CUOI],
        ['dung'],
    ]
    luu_json(os.path.join(SRA, 'code-mau', CHANG, MA_BAI + '.json'), {
        'bai': CHANG + '/' + MA_BAI,
        'tenXe': 'Xe ba mắt dưới gầm và con quay',
        'giaiThichXe': 'Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm như các bài dò line trước. '
                       'Thêm con quay (gyro) trên nóc làm la bàn để giữ hướng khi đi qua khoảng trống không có vạch.',
        'xe': {
            'sa': [], 'duoi': [],
            'gam': [{'loai': 'doLine', 'x': -3, 'z': 4}, {'loai': 'doLine', 'x': 0, 'z': 4},
                    {'loai': 'doLine', 'x': 3, 'z': 4}],
            'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
            'son': {'khung': '#ef6c00'}
        },
        'chuongTrinh': ct,
        'giaiThichCode': 'Biến huong là hướng chuẩn (bội của 90°). Mỗi vòng lặp đọc ba cảm biến đúng một lần vào '
                         'biến: độ sáng trái, độ sáng phải và lech = góc quay − huong. Mắt bên nào dưới 50 là đang nằm '
                         'trên thanh ngang của góc vuông: xe đi 4 cm, quay 90° về bên đó, đổi huong ±90° và đếm góc. '
                         'Ngoài góc vuông, xe lái tỉ lệ: s = lech + 0,2 × (phai − trai), bánh trái 10 − s, bánh phải '
                         '10 + s. Phần gyro giữ đúng hướng chuẩn, phần hai mắt bên kéo xe về giữa vạch; ở khoảng '
                         'trống hai mắt cùng trắng nên xe chỉ giữ hướng và đi thẳng tới mảnh sau. Rẽ đủ 12 góc thì '
                         'đi thêm 2 cm vào ô đích và dừng.',
        'sao': 3,
    })


if __name__ == '__main__':
    tao_san()
    tao_bai()
    tao_code_mau()
    print('Xong:', TEN_SAN, CHANG + '/' + MA_BAI)
