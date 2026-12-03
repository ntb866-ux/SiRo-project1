# Sinh sân + bài + code mẫu "Vạch đứt" từ map Line Following "Gaps 1" của GEARS.
# Chạy: python3 scripts/san/tao-bai-gears-gaps1.py
# Kết quả: san/gears-gaps1/{nen.png, thumb.png, world.json},
#          thu-thach/09-do-line-nang-cao/gaps1-vach-dut.json, code-mau/09-do-line-nang-cao/gaps1-vach-dut.json
#
# Nguồn: public/textures/maps/Line Following/Gaps 1.png (có sẵn trong repo GEARS, GPL v3), 1000 × 2000 px,
# 10 px/cm → sân 100 × 200 cm. Giữ nguyên đường và các khoảng hở; chỉ thêm lưới nhạt, dấu xuất phát,
# và thay đoạn vạch cuối sát tường trên bằng VẠCH ĐÍCH (thanh ngang trong ô vàng) để robot biết chỗ dừng
# mà xe vẫn còn cách tường (tấm cản xe mẫu nhô 15,5 cm trước trục bánh).
#
# Các khoảng hở (đo trên ảnh gốc, tính theo y, cm): 70,5→76,5 (6), 81,5→91,5 (10, ở bản gốc),
# 19,5→29,5 (10), 4→14,5 (10,5), -6→-1, -16→-11, -26→-21 (mỗi khoảng 5).
import json
import math
import os
from PIL import Image, ImageDraw, ImageFont

DAY = os.path.join(os.path.dirname(__file__), '..', '..')
PUBLIC = os.path.join(DAY, 'public')
SRA = os.path.join(PUBLIC, 'san-robot-ao')
GOC_ANH = os.path.join(PUBLIC, 'textures', 'maps', 'Line Following', 'Gaps 1.png')
TEN_SAN = 'gears-gaps1'
CHANG = '09-do-line-nang-cao'
TEN_BAI = 'gaps1-vach-dut'

PX = 10
RONG, DAI = 100, 200          # cm
DEN = (20, 20, 20)
LUOI = (236, 240, 245)
VANG_NHAT = (253, 224, 102)
CAM_NHAT = (255, 196, 120)
CHU = (110, 118, 130)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

Y_DICH = 85                   # vạch đích (thanh ngang) ở y = 85
XUAT_PHAT = (0, -85, 0)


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


def tao_san():
    goc = Image.open(GOC_ANH).convert('L')
    assert goc.size == (RONG * PX, DAI * PX)
    im = Image.new('RGB', goc.size, (255, 255, 255))
    d = ImageDraw.Draw(im)
    for k in range(-50, 51, 25):
        d.line([px(k, -100), px(k, 100)], fill=LUOI, width=3)
    for k in range(-100, 101, 25):
        d.line([px(-50, k), px(50, k)], fill=LUOI, width=3)
    # Dấu xuất phát (chữ V cam nhạt, kênh đỏ cao nên mắt hồng ngoại coi như trắng): vẽ TRƯỚC vạch đen
    x, y, g = XUAT_PHAT
    pts = [(x + 7, y - 4), (x, y + 4), (x - 7, y - 4)]
    d.line([px(*p) for p in pts], fill=CAM_NHAT, width=12, joint='curve')
    # Ô đích vàng
    hcn(d, 0, Y_DICH + 3, 22, 16, VANG_NHAT)
    # Đường gốc: chép điểm ảnh tối, bỏ đoạn vạch cuối sát tường trên (y > 90)
    mat_na = goc.point(lambda v: 255 if v < 128 else 0)
    cat = px(-50, 90)[1]
    ImageDraw.Draw(mat_na).rectangle([0, 0, RONG * PX, cat], fill=0)
    im.paste(DEN, (0, 0), mat_na)
    # Vạch đích: thanh ngang 12 cm × 4 cm: dày hơn đường để vòng lặp kịp đọc thấy dù đọc cảm biến chậm
    hcn(d, 0, Y_DICH, 12, 4, DEN)
    chu(d, 0, 96, 'ĐÍCH', 34)
    chu(d, 28, -88, 'XUẤT PHÁT', 34)
    chu(d, 28, 25, 'HỞ 10 cm', 28)
    chu(d, 28, 9, 'HỞ 10 cm', 28)
    thu_muc = os.path.join(SRA, 'san', TEN_SAN)
    os.makedirs(thu_muc, exist_ok=True)
    im.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    im.resize((100, 200), Image.LANCZOS).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
    luu_json(os.path.join(thu_muc, 'world.json'), {
        'worldName': 'custom',
        'tenSan': 'Vạch đứt (Gaps 1)',
        'moTaSan': 'Sân 100 × 200 cm, theo map Line Following "Gaps 1" của GEARS. Đường đen rộng 2 cm có các đoạn đứt: '
                   'ba khoảng hở 5 cm, hai khoảng hở 10 cm và một khoảng hở 6 cm, xen giữa hai khúc lượn. Vạch đích (thanh ngang) trong ô vàng ở đầu trên.',
        'options': {
            'imageURL': 'san-robot-ao/san/%s/nen.png' % TEN_SAN,
            'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center',
        },
    })
    print('đã ghi sân', TEN_SAN)


# ---- bài -----------------------------------------------------------------------------------------
NGUONG = 65
# Đọc mắt trái/phải MỘT lần mỗi vòng, lưu vào biến. Mỗi lần đọc cảm biến mất khoảng 25 ms (một khung mô phỏng):
# nếu điều kiện "lặp cho đến khi" và các nhánh "nếu" đều tự đọc thì mỗi vòng 4 lần đọc ≈ 0,1 s, lệnh quay giữ quá lâu,
# xe lắc ±20° và bay khỏi vạch ở khoảng hở (đo khi thử: 2–3 lượt hỏng trên 6). Đọc vào biến: 2 lần đọc/vòng, 6/6 lượt đạt.
DOC = [['datBien', 'trái', ['sang', 'TRAI']], ['datBien', 'phải', ['sang', 'PHAI']]]
TRAI_DEN = ['<', ['bien', 'trái'], NGUONG]
PHAI_DEN = ['<', ['bien', 'phải'], NGUONG]
VACH_DICH = ['va', TRAI_DEN, PHAI_DEN]
# Bám vạch kiểu bật/tắt như bài 5–8, thêm nhánh cuối: cả ba mắt trắng (mất vạch) thì ĐI THẲNG.
BAM_DUONG = ['neu', TRAI_DEN, [['banh', -12, 25]],
             [['neu', PHAI_DEN, [['banh', 25, -12]],
               [['banh', 20, 20]]]]]
TG_SAO3 = 30     # code mẫu chạy khoảng 18 s (đo khi thử), cộng rộng tay ~1,6 lần


def vung(ten, tenEn, x, y, rong, dai):
    return {'ten': ten, 'tenEn': tenEn, 'x': x, 'y': y, 'rong': rong, 'dai': dai, 'an': True}


def tao_bai():
    vungs = {
        'kt1': vung('qua 3 khoảng hở 5 cm', 'past the three 5 cm gaps', 0, -3, 24, 6),
        'kt2': vung('qua khoảng hở 10 cm thứ nhất', 'past the first 10 cm gap', 0, 17, 24, 6),
        'kt3': vung('qua khoảng hở 10 cm thứ hai', 'past the second 10 cm gap', 0, 33, 24, 6),
        'dich': vung('vạch đích', 'finish line', 0, 81, 24, 16),
        'leTrai': vung('lề trái (lạc khỏi đường)', 'left margin (off the line)', -32, 0, 36, 200),
        'lePhai': vung('lề phải (lạc khỏi đường)', 'right margin (off the line)', 32, 0, 36, 200),
    }
    bai = {
        'tieuDe': 'Vạch đứt: qua các khoảng hở',
        'tieuDeEn': 'Broken line: cross the gaps',
        'thuTu': 10,  # vị trí trong chặng (không có mục lục chung)
        'san': TEN_SAN, 'robot': 'do-line', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': XUAT_PHAT[0], 'y': XUAT_PHAT[1], 'goc': XUAT_PHAT[2]},
        'vung': vungs,
        'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai'],
        'nguong': NGUONG,
        'deBai': ('Đường đen này **bị đứt** nhiều chỗ: ba khoảng hở 5 cm, hai khoảng hở **10 cm**, xen giữa là hai khúc lượn. '
                  'Robot dò đường ba mắt phải đi hết đường, **qua mọi khoảng hở**, và dừng ở **vạch đích** (thanh ngang trong ô vàng).\n\n'
                  'Thử trước: chạy chương trình bám vạch của bài 6 trên sân này vài lần. Tới khoảng hở, robot làm gì? Vì sao có lượt qua được, có lượt không?'),
        'nguyenLi': ('Chương trình bám vạch kiểu "nếu … không thì nếu …" chỉ nói robot phải làm gì khi **một mắt thấy đen**. '
                     'Ở khoảng hở cả ba mắt đều thấy trắng, không nhánh nào đúng, nên robot cứ **giữ lệnh cũ**: lệnh cũ là "quay trái" thì robot quay vòng tại chỗ; lệnh cũ là "đi thẳng" mà xe đang chéo thì xe trôi khỏi đường. Lượt nào qua được là nhờ may. '
                     'Cách xử lí: thêm nhánh cuối "**không thì** (cả ba mắt trắng) **đi thẳng**". Robot giữ hướng vừa có và lướt qua khoảng hở; khi vạch hiện lại dưới gầm, các nhánh bám vạch tiếp tục làm việc.\n\n'
                     'Đi thẳng qua được là nhờ **quán tính hướng**: ngay trước khoảng hở robot đang bám một đoạn thẳng, nên hướng xe gần trùng hướng vạch. Lệch 10° thì sau 10 cm xe trôi ngang khoảng 10 × tan 10° ≈ 1,8 cm, '
                     'vẫn nằm trong tầm hai mắt ngoài (cách mắt giữa 3 cm). Khoảng hở càng dài hoặc hướng lệch càng nhiều thì càng dễ trượt khỏi vạch: đó là lí do bản khó (Gaps 2) có khoảng hở rộng hơn.\n\n'
                     'Một điều nữa: mỗi lần đọc cảm biến mất một chút thời gian (khoảng 1/40 giây). Nếu điều kiện vòng lặp và từng khối \"nếu\" đều tự đọc lại cảm biến thì mỗi vòng mất gấp đôi thời gian; '
                     'lệnh quay cũ được giữ lâu hơn, xe lắc mạnh hơn, và lúc tới khoảng hở hướng xe có thể lệch tới 20°: sau 10 cm xe trôi ngang 3,6 cm, ra khỏi tầm mắt. '
                     'Vì vậy chương trình mẫu **đọc mỗi mắt một lần** mỗi vòng, lưu vào biến \"trái\", \"phải\", rồi mọi phép so sánh dùng biến. Vòng lặp nhanh hơn thì robot phản ứng sớm hơn: đây là ý tưởng **tần số lấy mẫu** của mọi bộ điều khiển.\n\n'
                     'Vạch đích là thanh ngang (dày 4 cm) nên hai mắt ngoài **cùng** thấy đen, điều không bao giờ xảy ra trên đường rộng 2 cm. Robot lặp bám vạch **cho đến khi** gặp dấu hiệu đó thì dừng.\n\n'
                     'Nói với học sinh: giống như đi trên vạch kẻ đường bị mờ: mất vạch thì cứ **đi thẳng theo hướng đang đi**, đừng quay đầu tìm, vài bước sau sẽ gặp lại vạch.'),
        'mucTieu': [
            {'loai': 'quaCacVung', 'vung': ['kt1', 'kt2', 'kt3'], 'theoThuTu': True, 'moTa': 'Robot đi theo đường qua mọi khoảng hở'},
            {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Robot dừng ngay trước vạch đích'},
        ],
        'sao': [
            {'moTa': 'Qua mọi khoảng hở và dừng ở vạch đích'},
            {'moTa': 'Không lạc khỏi đường (cách vạch quá 14 cm)',
             'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'leTrai'}, {'loai': 'khongVaoVung', 'vung': 'lePhai'}]},
            {'moTa': 'Tới đích trong tối đa %d giây' % TG_SAO3, 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': TG_SAO3}]},
        ],
        'goiY': [
            'Quan sát bảng số đo khi robot tới khoảng hở: cả ba mắt đọc khoảng bao nhiêu? Trong chương trình bám vạch, nhánh nào chạy khi cả ba mắt cùng thấy trắng?',
            {'noiDung': 'Thêm nhánh **không thì** cuối cùng vào khối "nếu … không thì nếu …": khi cả ba mắt đều trắng thì **chạy bánh 20 % / 20 %** (đi thẳng). '
                        'Bọc tất cả trong **lặp cho đến khi** < mắt trái < 65 **và** mắt phải < 65 > (gặp vạch đích), rồi **dừng lại**. '
                        'Robot vẫn lắc mạnh và đôi khi lạc? Đọc mắt trái, mắt phải **một lần** mỗi vòng vào hai biến rồi so sánh biến: vòng lặp nhanh gấp đôi. '
                        'Ngưỡng là **65**: mắt nằm ngay mép vạch đọc khoảng 60.', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải: **đặt** trái = độ sáng mắt trái, **đặt** phải = độ sáng mắt phải; **lặp cho đến khi** < trái < 65 **và** phải < 65 > { **nếu** trái < 65 **thì** chạy bánh -12 % / 25 % '
                        '**không thì nếu** phải < 65 **thì** chạy bánh 25 % / -12 % **không thì** chạy bánh 20 % / 20 %; **đặt** lại trái, phải từ hai mắt }; **dừng lại**.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 90,
    }
    mau = {
        'bai': CHANG + '/' + TEN_BAI,
        'tenXe': 'Xe ba mắt dưới gầm',
        'giaiThichXe': ('Ba mắt dò line dưới gầm, cách nhau 3 cm, đặt trước trục bánh 4 cm (giống xe ở các bài ngã rẽ). '
                        'Mắt giữa thường nằm trên vạch; mắt trái hay phải thấy đen nghĩa là vạch lệch sang bên đó. '
                        'Ba mắt cùng thấy trắng là đang ở khoảng hở; hai mắt ngoài cùng thấy đen là vạch đích.'),
        'xe': {
            'sa': [], 'duoi': [],
            'gam': [{'loai': 'doLine', 'x': -3, 'z': 4}, {'loai': 'doLine', 'x': 0, 'z': 4}, {'loai': 'doLine', 'x': 3, 'z': 4}],
            'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
            'son': {'khung': '#00897b'},
        },
        'chuongTrinh': DOC + [['lapDen', VACH_DICH, [BAM_DUONG] + DOC], ['dung']],
        'giaiThichCode': ('Vòng lặp bám vạch chạy cho đến khi hai mắt ngoài cùng thấy đen (vạch đích). Mắt trái thấy đen thì quay trái, mắt phải thấy đen thì quay phải, '
                          'còn lại (mắt giữa trên vạch, HOẶC cả ba mắt trắng ở khoảng hở) thì đi thẳng 20 %. Nhánh "không thì" cuối cùng chính là cách xử lí mất vạch: '
                          'xe giữ hướng đang đi để lướt qua khoảng hở thay vì giữ lệnh quay cũ. Hai biến "trái", "phải" giữ số đo của hai mắt ngoài: mỗi vòng chỉ đọc cảm biến một lần, '
                          'vòng lặp nhanh gấp đôi nên xe ít lắc, tới khoảng hở hướng xe vẫn gần trùng hướng vạch. (Mắt giữa không cần đọc: mắt giữa đen hay trắng thì xe cũng đi thẳng.)'),
        'sao': 3,
    }
    luu_json(os.path.join(SRA, 'thu-thach', CHANG, TEN_BAI + '.json'), bai)
    luu_json(os.path.join(SRA, 'code-mau', CHANG, TEN_BAI + '.json'), mau)
    print('đã ghi bài', TEN_BAI)


if __name__ == '__main__':
    tao_san()
    tao_bai()
