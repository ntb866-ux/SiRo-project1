# Sinh sân, bài và code mẫu "Vòng qua vật cản 1", dựa trên map Line Following "Obstacles 1" của GEARS
# (public/textures/maps/Line Following/Obstacles 1.png, world_LineFollowing.js).
# Chạy: python3 scripts/san/tao-bai-gears-obstacles1.py
# Kết quả: san/gears-obstacles1/, thu-thach/09-do-line-nang-cao/obstacles1-vong-qua-vat-can.json và code mẫu cùng tên.
#
# Giữ đúng hình học của GEARS: sân 100 × 200 cm, đường đen 2 cm chạy dọc giữa sân có một khúc lượn chữ S,
# hai khối vật cản 20 × 20 × 20 cm đặt trên đường ở y = -48 và y = 48. Lấy nguyên nét đường từ ảnh gốc
# (khúc lượn từ y = -15 tới y = 30), cắt ở vạch đích và thêm dấu xuất phát,
# ô vàng có vạch đích (quy ước của các bài dò line có ngã rẽ).
# Quy ước tọa độ như tao-san-cam-bien.py: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng.
import importlib.util, json, os
import numpy as np
from PIL import Image, ImageDraw

DAY = os.path.join(os.path.dirname(__file__), '..', '..')
spec = importlib.util.spec_from_file_location('sc', os.path.join(os.path.dirname(__file__), 'tao-san-cam-bien.py'))
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
PUBLIC = os.path.join(DAY, 'public')
SRA = os.path.join(PUBLIC, 'san-robot-ao')
CHANG = '09-do-line-nang-cao'
TEN = 'obstacles1-vong-qua-vat-can'
SAN = 'gears-obstacles1'

RONG, DAI = 100, 200          # cm (x, y)
PX = 10
VACH_DICH_Y = 76              # vạch đích: thanh ngang 12 cm trong ô vàng
VAT_CAN = [(0, -48), (0, 48)]
CANH_VC = 20
XUAT_PHAT = (0, -88)
VANG_NHAT = (253, 224, 102)


def px(x, y):
    return ((x + RONG / 2) * PX, (DAI / 2 - y) * PX)


def hcn(d, x, y, rong, dai, mau):
    x0, y0 = px(x - rong / 2, y + dai / 2)
    x1, y1 = px(x + rong / 2, y - dai / 2)
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=mau)


def chu(d, x, y, s, co=40, mau=sc.CHU):
    from PIL import ImageFont
    d.text(px(x, y), s, fill=mau, font=ImageFont.truetype(sc.FONT, co), anchor='mm')


def vi_tri_xuat_phat(d, x, y):
    pts = [(x + 7, y - 4), (x, y + 4), (x - 7, y - 4)]
    d.line([px(*p) for p in pts], fill=(255, 196, 120), width=12, joint='curve')


def san():
    im = Image.new('RGB', (RONG * PX, DAI * PX), sc.TRANG)
    d = ImageDraw.Draw(im)
    for k in range(-50, 51, 25):
        d.line([px(k, -100), px(k, 100)], fill=sc.LUOI, width=3)
    for k in range(-100, 101, 25):
        d.line([px(-50, k), px(50, k)], fill=sc.LUOI, width=3)
    # Bóng mờ chỗ đặt vật cản (kênh đỏ cao: mắt hồng ngoại coi như nền trắng)
    for (x, y) in VAT_CAN:
        hcn(d, x, y, CANH_VC + 2, CANH_VC + 2, (246, 222, 246))
    vi_tri_xuat_phat(d, *XUAT_PHAT)          # vẽ trước, vạch đen vẽ đè lên
    hcn(d, 0, VACH_DICH_Y, 22, 22, VANG_NHAT)
    # Nét đường gốc của GEARS, cắt ở vạch đích
    goc = np.array(Image.open(os.path.join(PUBLIC, 'textures/maps/Line Following/Obstacles 1.png')).convert('L'))
    hang_dich = int(px(0, VACH_DICH_Y)[1])
    mat_na = goc < 128
    mat_na[:hang_dich, :] = False
    a = np.array(im)
    a[mat_na] = sc.DEN
    im = Image.fromarray(a)
    d = ImageDraw.Draw(im)
    hcn(d, 0, VACH_DICH_Y, 16, 4, sc.DEN)    # vạch đích dày 4 cm: xe tới hơi nghiêng vẫn có lúc hai mắt ngoài cùng đen
    chu(d, 28, -88, 'XUẤT PHÁT', 34)
    chu(d, 0, VACH_DICH_Y + 17, 'ĐÍCH', 34)
    thu_muc = os.path.join(SRA, 'san', SAN)
    os.makedirs(thu_muc, exist_ok=True)
    im.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    im.resize((100, 200), Image.LANCZOS).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
    world = {
        'worldName': 'custom',
        'tenSan': 'Dò line qua vật cản 1',
        'moTaSan': 'Sân 100 × 200 cm theo map Line Following "Obstacles 1" của GEARS: đường đen 2 cm chạy dọc giữa sân, có một khúc lượn chữ S; '
                   'hai khối vật cản 20 × 20 cm (đặt trong tệp bài) chắn ngay trên đường ở y = -48 và y = 48. Vạch đích trong ô vàng ở y = 76.',
        'options': {
            'imageURL': 'san-robot-ao/san/' + SAN + '/nen.png',
            'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center'
        }
    }
    luu_json(os.path.join(thu_muc, 'world.json'), world)


def luu_json(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def vung(ten, tenEn, x, y, rong, dai):
    return {'ten': ten, 'tenEn': tenEn, 'x': x, 'y': y, 'rong': rong, 'dai': dai, 'an': True}


def hop(x, y):
    return {'type': 'box', 'position': [x, y, CANH_VC / 2], 'size': [CANH_VC, CANH_VC, CANH_VC], 'color': '#CC1ACC',
            'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}


# ---- code mẫu ------------------------------------------------------------------------------------
NGUONG = 65
KC = 8          # cm: siêu âm thấy vật cản gần hơn số này thì vòng qua
NGANG = 30      # cm: né sang phải bao xa (tâm xe cách tâm vật cản)
DOC = 53        # cm: đi dọc bao xa để qua hẳn vật cản
VACH_DICH = ['va', ['<', ['sang', 'TRAI'], NGUONG], ['<', ['sang', 'PHAI'], NGUONG]]
BAM_DUONG = ['neu', ['<', ['sang', 'TRAI'], NGUONG], [['banh', -15, 22]],
             [['neu', ['<', ['sang', 'PHAI'], NGUONG], [['banh', 22, -15]],
               [['neu', ['<', ['sang', 'GIUA'], NGUONG], [['banh', 16, 16]]]]]]]
VONG_QUA = [['dung'], ['nghi', 0.3], ['toc', 50], ['phai', 90], ['di', NGANG], ['trai', 90], ['di', DOC], ['trai', 90],
            ['toc', 30], ['chay'], ['cho', ['<', ['sang', 'GIUA'], NGUONG]], ['di', 4],
            ['banh', 20, -20], ['cho', ['<', ['sang', 'GIUA'], NGUONG]]]
MA = [['lapDen', VACH_DICH,
       [['neu', ['<', ['kc'], KC], VONG_QUA, [BAM_DUONG]]]],
      ['dung']]
XE = {
    'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [],
    'gam': [{'loai': 'doLine', 'x': -3, 'z': 4}, {'loai': 'doLine', 'x': 0, 'z': 4}, {'loai': 'doLine', 'x': 3, 'z': 4}],
    'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
    'son': {'khung': '#7b1fa2'},
}

TG_SAO3 = 85


def bai():
    vungs = {
        'qua1': vung('ngang vật cản 1', 'beside obstacle 1', 0, -48, 100, 8),
        'giua': vung('đường giữa hai vật cản', 'line between the obstacles', 0, 0, 24, 30),
        'qua2': vung('ngang vật cản 2', 'beside obstacle 2', 0, 48, 100, 8),
        'dich': vung('vạch đích', 'finish line', 0, 70, 16, 12),
    }
    muc_tieu = [
        {'loai': 'quaCacVung', 'vung': ['qua1', 'giua', 'qua2'], 'theoThuTu': True,
         'moTa': 'Robot vòng qua vật cản 1, trở lại đường, rồi vòng qua vật cản 2'},
        {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Robot dừng ngay trước vạch đích'},
    ]
    sao = [
        {'moTa': 'Vượt cả hai vật cản và dừng ở vạch đích'},
        {'moTa': 'Không chạm vật cản và tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
        {'moTa': 'Tới đích trong tối đa %d giây' % TG_SAO3, 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': TG_SAO3}]},
    ]
    goi_y = [
        'Robot cần **hai giác quan**: mắt dò line nhìn xuống để bám đường, và **cảm biến siêu âm** nhìn phía trước để biết có vật cản. '
        'Quan sát bảng số đo: khi xe tới gần khối tím, khoảng cách phía trước giảm thế nào?',
        {'noiDung': 'Trong vòng lặp bám vạch, hỏi thêm một câu **trước tiên**: **nếu** khoảng cách phía trước < %d cm **thì** vòng qua vật cản, **không thì** bám vạch. '
                    'Vòng qua = đi theo 3 cạnh của một hình chữ nhật bao quanh khối: **quay phải 90°**, đi sang ngang, **quay trái 90°**, đi dọc qua hẳn khối, **quay trái 90°**, '
                    'rồi **chạy tới khi mắt giữa thấy đen** (đã về lại đường), đi 4 cm, rồi **xoay phải tới khi mắt giữa lại thấy đen** để xe nằm dọc theo đường.' % KC, 'moSauLanThu': 1},
        {'noiDung': 'Lời giải: **lặp cho đến khi** < trái < 65 **và** phải < 65 > (vạch đích) { **nếu** khoảng cách < %d **thì** { dừng lại; nghỉ 0,3 giây; quay phải 90°; đi %d cm; quay trái 90°; đi %d cm; quay trái 90°; '
                    'tốc độ 30 %%; đi tới mãi; đợi đến khi giữa < 65; đi 4 cm; chạy bánh 20 %% / -20 %%; đợi đến khi giữa < 65 } **không thì** bám vạch như bài Ngã ba chữ T }; **dừng lại**. Vật cản thứ hai được xử lí bằng đúng đoạn lệnh đó vì nó nằm trong vòng lặp.'
                    % (KC, NGANG, DOC), 'moSauLanThu': 2},
    ]
    de_bai = ('Map **Obstacles 1** của bộ thử thách dò line: đường đen chạy dọc sân, có một khúc lượn chữ S, nhưng **hai khối vật cản 20 × 20 cm** (màu tím) chắn ngay trên đường. '
              'Khối gắn chặt xuống sân, không đẩy đi được.\n\n'
              'Robot phải **rời đường để vòng qua từng khối**, tìm lại đường ở phía bên kia, bám tiếp và **dừng ở vạch đích** (thanh đen ngang trong ô vàng).\n\n'
              'Cố gắng **không chạm** vào khối và tường. Bạn chỉ được viết **một** đoạn lệnh vòng qua vật cản và dùng nó cho cả hai khối.')
    nguyen_li = ('Robot kết hợp **hai cảm biến làm hai việc khác nhau**. Mắt hồng ngoại dưới gầm đo ánh sáng phản xạ từ mặt sân: nền trắng phản xạ mạnh, vạch đen hấp thụ gần hết, nên robot biết mình lệch trái hay phải so với đường. '
                 'Cảm biến siêu âm phía trước phát một xung âm (tần số khoảng 40 kHz, tai người không nghe được) rồi đo thời gian tiếng vọng quay về: khoảng cách = vận tốc âm × thời gian / 2 '
                 '(âm đi tới vật rồi quay lại, nên chia 2; ở 20 °C âm thanh đi khoảng 343 m/s, tức 1 cm mất khoảng 58 µs cả đi lẫn về).\n\n'
                 'Trong vòng lặp, câu hỏi "**có vật cản không?**" phải đặt **trước** câu hỏi bám vạch: an toàn được ưu tiên. Khi gặp vật cản, robot chạy một đoạn lệnh cố định (**đi vòng theo 3 cạnh hình chữ nhật**) '
                 'vì lúc đó dưới gầm không có đường để bám. Đoạn lệnh kết thúc bằng việc **tìm lại đường**: chạy ngang tới khi mắt giữa thấy đen, đi thêm 4 cm để trục bánh (tâm quay) nằm trên đường, rồi xoay về hướng cũ tới khi mắt giữa lại thấy vạch.\n\n'
                 'Ngưỡng khoảng cách không được quá lớn: siêu âm cũng "thấy" tường cuối sân. Ngưỡng %d cm đủ để robot kịp quay trước khối, mà tường cuối sân chỉ lọt vào ngưỡng khi robot đã qua vạch đích.\n\n'
                 'Nói với học sinh: robot giống người đi bộ vừa nhìn vạch kẻ dưới chân, vừa nhìn phía trước. Thấy vật chắn đường thì bước vòng sang bên, đi qua rồi bước vào lại vạch kẻ.' % KC)
    du_lieu = {
        'tieuDe': 'Dò line qua vật cản 1', 'tieuDeEn': 'Line following with obstacles 1',
        'thuTu': 30,  # vị trí trong chặng (không có mục lục chung)
        'san': SAN, 'robot': 'do-line', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': XUAT_PHAT[0], 'y': XUAT_PHAT[1], 'goc': 0},
        'vung': vungs, 'vatThe': [hop(x, y) for (x, y) in VAT_CAN],
        'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai', 'khoangCach'], 'nguong': NGUONG, 'hienTiaDo': True,
        'deBai': de_bai, 'nguyenLi': nguyen_li, 'mucTieu': muc_tieu, 'sao': sao, 'goiY': goi_y, 'thoiGianToiDa': 150,
    }
    mau = {
        'bai': CHANG + '/' + TEN, 'tenXe': 'Xe ba mắt gầm và siêu âm',
        'giaiThichXe': 'Ba mắt dò line dưới gầm (cách nhau 3 cm, trước trục bánh 4 cm) để bám đường, cộng một cảm biến siêu âm gắn trên giá phía trước để thấy vật cản. '
                       'Con quay giúp các lần quay 90° khi vòng qua vật cản được chính xác.',
        'xe': XE, 'chuongTrinh': MA,
        'giaiThichCode': ('Một vòng lặp chạy tới vạch đích (hai mắt ngoài cùng thấy đen). Mỗi lượt lặp hỏi siêu âm trước: vật cản gần hơn %d cm thì xe vòng qua theo 3 cạnh hình chữ nhật '
                          '(phải 90°, đi %d cm, trái 90°, đi %d cm, trái 90°), chạy chậm sang ngang tới khi mắt giữa thấy đen, đi 4 cm cho trục bánh lên đường rồi xoay phải tới khi mắt giữa thấy đen lần nữa (không quay đúng 90° vì xe có thể dừng lệch đường 1–2 cm, khi đó cả ba mắt đều nằm ngoài vạch và xe đứng yên). '
                          'Không có vật cản thì bám vạch bằng ba mắt như bài Ngã ba chữ T. Vật cản thứ hai dùng lại đúng đoạn lệnh đó.') % (KC, NGANG, DOC),
        'sao': 3,
    }
    return du_lieu, mau


if __name__ == '__main__':
    san()
    du_lieu, mau = bai()
    luu_json(os.path.join(SRA, 'thu-thach', CHANG, TEN + '.json'), du_lieu)
    luu_json(os.path.join(SRA, 'code-mau', CHANG, TEN + '.json'), mau)
    print('đã ghi', SAN, CHANG + '/' + TEN)
