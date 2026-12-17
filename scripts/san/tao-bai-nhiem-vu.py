# Sinh chặng 9 "Nhiệm vụ thám hiểm và cứu hộ" (thư mục thu-thach/11-nhiem-vu-tham-hiem):
# 3 sân, 3 bài, 3 code mẫu. Chạy: python3 scripts/san/tao-bai-nhiem-vu.py
#
# Ba bài có cốt truyện, dựng theo tinh thần các challenge của giáo trình lập trình robot giáo dục
# của CMU Robotics Academy (Search for Ice / Ice Sample Collection, Detour Detection / Washed Out
# Roadway, Subterranean Challenge). Đề gốc không công khai: sân, số đo và luật chấm là thiết kế
# riêng của Sân Robot Ảo.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
# Mắt dò line TCRT5000 đọc độ sáng hồng ngoại ≈ 4 + 86·max(R,G,B)/255 (%), nên mọi hình vẽ trên
# nền mà xe không được "thấy" đều giữ kênh màu lớn nhất dưới ~120.
import json, os, random
from PIL import Image, ImageDraw

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
CHANG = '11-nhiem-vu-tham-hiem'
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


def luu_san(ten, anh, ten_san, mo_ta):
    thu_muc = os.path.join(GOC, 'san', ten)
    os.makedirs(thu_muc, exist_ok=True)
    anh.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    anh.resize((200, 200)).save(os.path.join(thu_muc, 'thumb.png'), optimize=True)
    world = {
        'worldName': 'custom', 'tenSan': ten_san, 'moTaSan': mo_ta,
        'options': {
            'imageURL': 'san-robot-ao/san/%s/nen.png' % ten, 'groundType': 'box', 'imageScale': 2,
            'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5,
            'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0,
            'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
        },
    }
    with open(os.path.join(thu_muc, 'world.json'), 'w', encoding='utf-8') as f:
        json.dump(world, f, ensure_ascii=False, indent=2)
        f.write('\n')


def nen_hat(mau, bien_do, hat=4000, seed=1):
    """Nền một màu có lấm tấm sỏi đá (sáng tối lệch ±bien_do)"""
    rd = random.Random(seed)
    anh = Image.new('RGB', (N, N), mau)
    d = ImageDraw.Draw(anh)
    for _ in range(hat):
        x, y = rd.uniform(0, N), rd.uniform(0, N)
        r = rd.uniform(2, 9)
        k = rd.uniform(-bien_do, bien_do)
        c = tuple(max(0, min(255, int(m + k))) for m in mau)
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    return anh, d


def hop(x, y, rong, dai, cao, mau, vat_li='fixed'):
    return {'type': 'box', 'position': [round(x, 2), round(y, 2), round(cao / 2, 3)], 'size': [round(rong, 2), round(dai, 2), cao],
            'color': mau, 'physicsOptions': vat_li, 'castShadows': False, 'receiveShadows': False}


def tam(x, y, rong, dai, mau):
    """Tấm mỏng nằm trên mặt sân (mảng băng, ba lô): không có vật lí, cảm biến nhìn thấy"""
    return hop(x, y, rong, dai, 0.2, mau, False)


GYRO = {'loai': 'gyro', 'x': -3, 'z': 3.95}

# ===========================================================================
# Bài 1. Thu mẫu băng trên sao Hỏa (vòng lặp + cảm biến ánh sáng phản xạ)
# ===========================================================================
anh, d = nen_hat((78, 50, 40), 14, seed=7)
# vệt bánh xe tự hành chạy dọc đường khảo sát x = 0 (tối hơn nền, mắt dò line không nhầm)
for x in (-9, 9):
    a, b = p(x - 1.5, 100), p(x + 1.5, -100)
    d.rectangle([a[0], a[1], b[0], b[1]], fill=(58, 38, 31))
# bãi đáp ở dưới: vòng tròn mờ
cx, cy = p(0, -85)
d.ellipse([cx - 75, cy - 75, cx + 75, cy + 75], outline=(110, 78, 60), width=4)
luu_san('sao-hoa', anh, 'Đồng bằng sao Hỏa',
        'Sân 200 cm × 200 cm, nền đá bazan sẫm màu như bề mặt sao Hỏa. Xe tự hành xuất phát ở bãi đáp phía dưới, '
        'đi dọc đường khảo sát ở giữa sân.')

BANG = {'rong': 30, 'dai': 12}
BIEN_THE_BANG = [[-50, 0, 55], [-35, 25, 70], [-60, 5, 40], [-25, 20, 65]]
BD1 = {'x': 0, 'y': -85, 'goc': 0}


def vung_bang(ys):
    return {'bang%d' % (i + 1): {'x': 0, 'y': y, 'rong': BANG['rong'] + 6, 'dai': BANG['dai'] + 6} for i, y in enumerate(ys)}


luu('thu-thach', '01-thu-mau-bang-sao-hoa', {
    'tieuDe': 'Thu mẫu băng trên sao Hỏa',
    'tieuDeEn': 'Collect ice samples on Mars',
    'thuTu': 10,
    'san': 'sao-hoa',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD1,
    'vung': {k: dict(v, ten='mảng băng %s' % k[-1], tenEn='ice patch %s' % k[-1], mau='lam')
             for k, v in vung_bang(BIEN_THE_BANG[0]).items()},
    'bienThe': [{'vung': vung_bang(ys), 'vatThe': [tam(0, y, BANG['rong'], BANG['dai'], '#E0F2FE') for y in ys]}
                for ys in BIEN_THE_BANG],
    'soDo': ['doSangGiua'],
    'nguong': 60,
    'deBai': ('Xe tự hành vừa đáp xuống một đồng bằng trên **sao Hỏa**. Ảnh chụp từ vệ tinh cho thấy dọc đường khảo sát '
              'có **3 mảng băng** nằm lẫn trong đất đá sẫm màu, nhưng không biết chính xác chúng ở đâu: '
              'mỗi lần bấm Chạy, vị trí các mảng băng lại khác.\n\n'
              'Hãy cho xe đi dọc đường khảo sát, **dừng lại trên từng mảng băng** và đứng yên **2 giây** để khoan lấy mẫu, '
              'rồi đi tiếp tới mảng sau. Lấy đủ 3 mẫu thì xong.\n\n'
              'Xe có một **mắt dò line dưới gầm**, đúng giữa hai bánh. Mắt này đo **độ sáng phản xạ** của mặt đất ngay bên dưới.'),
    'nguyenLi': ('**Băng sáng, đá tối: suất phản chiếu (albedo).** Mỗi bề mặt hắt lại một phần ánh sáng chiếu tới nó. '
                 'Phần hắt lại đó gọi là suất phản chiếu, hay albedo (tiếng Latinh *albus* là "trắng"). Đá bazan sẫm trên sao Hỏa '
                 'chỉ hắt lại khoảng 15–25 % ánh sáng, băng và tuyết hắt lại 50–90 %.\n\n'
                 'Mắt dò line có một **đèn hồng ngoại** chiếu xuống đất và một **tranzito quang** đo ánh sáng dội lên. '
                 'Trên đá, số đo khoảng 30; trên băng, số đo gần 100. Chọn một **ngưỡng** ở giữa (60) là phân biệt được.\n\n'
                 '**Vì sao phải dùng vòng lặp?** Ba lần lấy mẫu giống hệt nhau: đi, chờ thấy băng, dừng, khoan 2 giây. '
                 'Viết một lần rồi lặp 3 lần thì chương trình ngắn, sửa một chỗ là đúng cả ba. '
                 'Chú ý: sau khi khoan xong, xe vẫn đang đứng trên băng. Phải **đợi ra khỏi băng** (số đo tụt xuống) '
                 'rồi mới chờ mảng băng kế tiếp, nếu không xe sẽ "thấy băng" ngay tại chỗ và dừng mãi một chỗ.\n\n'
                 'Chuyện thật: năm 2008, tàu đổ bộ Phoenix của NASA đào một rãnh trên sao Hỏa và thấy những cục trắng sáng. '
                 'Bốn ngày sau chúng biến mất: đó là băng nước thăng hoa.\n\n'
                 'Nói với học sinh: mặc áo trắng ngoài nắng thấy mát hơn áo đen, vì áo trắng hắt ánh sáng đi. '
                 'Cảm biến của xe "nhìn" xuống đất và biết chỗ nào hắt nhiều ánh sáng: chỗ đó là băng.'),
    # Xe cần ~0,3 s để dừng hẳn sau khối "dừng", nên "khoan 2 giây" chấm bằng đứng yên ≥ 1,5 giây
    'mucTieu': [
        {'loai': 'dungLaiTrongCacVung', 'vung': ['bang1', 'bang2', 'bang3'], 'giay': 1.5, 'theoThuTu': True,
         'moTa': 'Khoan đủ 2 giây trên cả 3 mảng băng'},
        {'loai': 'dungKhoi', 'khoi': ['sra_do_sang', 'sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'cảm biến màu',
         'tenKhoiEn': 'colour sensor', 'moTa': 'Dùng mắt dò line để tìm băng'},
    ],
    'sao': [
        {'moTa': 'Khoan đủ 2 giây trên cả 3 mảng băng'},
        {'moTa': 'Không chạm tường sân, xong trong 45 giây',
         'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': 45}]},
        {'moTa': 'Dùng vòng lặp, tối đa 7 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['controls_repeat_ext', 'controls_repeat', 'controls_whileUntil'],
                       'tenKhoi': 'vòng lặp', 'tenKhoiEn': 'loop'},
                      {'loai': 'soKhoiToiDa', 'khoi': 7}]},
    ],
    'goiY': [
        'Bấm Chạy vài lần với khối **chạy tới mãi** và nhìn biểu đồ độ sáng: trên đất đá số đo khoảng bao nhiêu, trên băng khoảng bao nhiêu?',
        {'noiDung': ('Lấy một mẫu: **chạy tới mãi**, **đợi đến khi** độ sáng > 60, **dừng**, **đợi 2 giây**. '
                     'Trước khi chờ mảng tiếp theo, xe phải ra khỏi mảng băng đang đứng: **đợi đến khi** độ sáng < 40.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 6 khối: **lặp lại 3 lần** { chạy tới mãi; đợi đến khi độ sáng < 40; đợi đến khi độ sáng > 60; '
                     'dừng; đợi 2 giây }.'),
         'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 90,
})
luu('code-mau', '01-thu-mau-bang-sao-hoa', {
    'bai': CHANG + '/01-thu-mau-bang-sao-hoa',
    'tenXe': 'Xe tự hành một mắt dưới gầm',
    'giaiThichXe': ('Một mắt dò line dưới gầm, đúng giữa hai bánh: thấy băng là tâm xe đang trên băng, dừng ngay là xe đứng '
                    'giữa mảng băng. Con quay giúp xe đi thẳng.'),
    'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'doLine', 'x': 0, 'z': 0}], 'tren': [GYRO], 'son': {'khung': '#b45309'}},
    'chuongTrinh': [['lap', 3, [['chay'], ['cho', ['<', ['sang', 'GIUA'], 40]], ['cho', ['>', ['sang', 'GIUA'], 60]],
                                ['dung'], ['nghi', 2]]]],
    'giaiThichCode': ('Lặp 3 lần: chạy tới, chờ ra khỏi chỗ sáng (lần đầu xe đang trên đất nên qua ngay), chờ gặp băng, '
                      'dừng và khoan 2 giây.'),
    'sao': 3,
})

# ===========================================================================
# Bài 2. Đường vòng sau sạt lở (rẽ nhánh nếu … thì … không thì, cảm biến siêu âm)
# ===========================================================================
X_CHINH, X_VONG = -37.5, 12.5          # đường chính, đường vòng
Y_BD, Y_N1, Y_N2, Y_LANG = -85, -60, 5, 70
Y_DA1, Y_DA2 = (Y_N1 + Y_N2) / 2, (Y_N2 + Y_LANG) / 2
ROAD = 30
anh, d = nen_hat((92, 130, 70), 10, hat=2500, seed=3)
nhua, dat = (96, 99, 104), (150, 118, 82)
d.rectangle(chu_nhat(X_CHINH, 0, ROAD, 200), fill=nhua)                                  # đường chính
d.rectangle(chu_nhat(X_VONG, (Y_N1 + Y_LANG) / 2, ROAD, Y_LANG - Y_N1 + ROAD), fill=dat)  # đường đất vòng
for y in (Y_N1, Y_N2, Y_LANG):                                                            # ngõ nối
    d.rectangle(chu_nhat((X_CHINH + X_VONG) / 2, y, X_VONG - X_CHINH, ROAD), fill=dat)
d.rectangle(chu_nhat(X_CHINH, 0, ROAD, 200), outline=None, fill=None)
for y in range(-100, 100, 10):                                                            # vạch giữa đường
    d.rectangle(chu_nhat(X_CHINH, y + 2.5, 1.2, 5), fill=(220, 220, 210))
# làng ở trên: vài mái nhà
for i, (x, y) in enumerate([(-80, 80), (-80, 55), (60, 85), (80, 60), (60, 35)]):
    d.rectangle(chu_nhat(x, y, 16, 12), fill=(180, 70, 50) if i % 2 == 0 else (200, 150, 60))
# suối chảy ngang ở bên phải (trang trí)
for k in range(0, 200, 2):
    y = -100 + k
    x = 70 + 8 * ((k // 20) % 2)
    d.ellipse(chu_nhat(x, y, 10, 4), fill=(70, 130, 190))
luu_san('duong-sat-lo', anh, 'Đường về làng sau mưa lũ',
        'Sân 200 cm × 200 cm. Đường nhựa chạy dọc bên trái sân về làng ở phía trên; bên phải là đường đất vòng, '
        'nối với đường chính ở ba ngã rẽ.')


def da_sat_lo(y):
    return [hop(X_CHINH, y, 34, 14, 12, '#7C5A3A'), hop(X_CHINH - 6, y + 1, 14, 10, 16, '#6B4A2E'),
            hop(X_CHINH + 8, y - 1, 12, 9, 14, '#8D6E4E')]


XA = 900   # dời vùng cấm ra ngoài sân khi đoạn đường đó bị chặn (khi ấy đi đường vòng là đúng)
V1 = {'x': X_VONG, 'y': Y_DA1, 'rong': 30, 'dai': 30}
V2 = {'x': X_VONG, 'y': Y_DA2, 'rong': 30, 'dai': 30}
bien_the_2 = []
for chan1, chan2 in [(False, False), (True, False), (False, True), (True, True)]:
    bien_the_2.append({
        'vatThe': (da_sat_lo(Y_DA1) if chan1 else []) + (da_sat_lo(Y_DA2) if chan2 else []),
        'vung': {'vong1': dict(V1, x=XA) if chan1 else V1, 'vong2': dict(V2, x=XA) if chan2 else V2},
    })
BD2 = {'x': X_CHINH, 'y': Y_BD, 'goc': 0}
DOAN = Y_N2 - Y_N1
DUONG_VONG = [['phai', 90], ['di', X_VONG - X_CHINH], ['trai', 90], ['di', DOAN], ['trai', 90], ['di', X_VONG - X_CHINH], ['phai', 90]]

luu('thu-thach', '02-duong-vong-sau-sat-lo', {
    'tieuDe': 'Đường vòng sau sạt lở',
    'tieuDeEn': 'Detour after the landslide',
    'thuTu': 20,
    'san': 'duong-sat-lo',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD2,
    'vung': {
        'nga1': {'ten': 'ngã rẽ 1', 'tenEn': 'junction 1', 'x': X_CHINH, 'y': Y_N1, 'rong': 26, 'dai': 26, 'mau': 'vang'},
        'nga2': {'ten': 'ngã rẽ 2', 'tenEn': 'junction 2', 'x': X_CHINH, 'y': Y_N2, 'rong': 26, 'dai': 26, 'mau': 'vang'},
        'lang': {'ten': 'cổng làng', 'tenEn': 'village gate', 'x': X_CHINH, 'y': Y_LANG, 'rong': 30, 'dai': 30, 'mau': 'xanh'},
        'vong1': dict(V1, ten='đường vòng 1 (khi đường chính thông)', tenEn='detour 1 (while the main road is clear)', an=True),
        'vong2': dict(V2, ten='đường vòng 2 (khi đường chính thông)', tenEn='detour 2 (while the main road is clear)', an=True),
    },
    'bienThe': bien_the_2,
    'hienTiaDo': True,
    'deBai': ('Sau trận mưa lũ, xe cứu trợ phải chở hàng **về làng** (ô xanh ở trên). Đường chính có hai đoạn có thể đã bị '
              '**đất đá sạt lở** chắn ngang, nhưng không ai biết đoạn nào: mỗi lần bấm Chạy, đường bị chặn ở chỗ khác '
              '(có lần không bị chặn, có lần bị chặn cả hai).\n\n'
              'Tới mỗi **ngã rẽ** (ô vàng), xe dùng **cảm biến siêu âm** nhìn về phía trước. Đường phía trước thông thì đi thẳng. '
              'Bị chặn thì rẽ phải vào **đường đất vòng**, đi qua đoạn sạt lở rồi quay về đường chính ở ngã rẽ kế tiếp.\n\n'
              'Đường đất xấu và chậm, nên chỉ đi vòng khi thật sự cần. Số đo: xe xuất phát cách ngã rẽ 1 là 25 cm, '
              'hai ngã rẽ (và ngã rẽ 2 với cổng làng) cách nhau 65 cm, đường vòng cách đường chính 50 cm.'),
    'nguyenLi': ('**Siêu âm đo khoảng cách bằng tiếng vang.** Cảm biến phát một chuỗi xung âm thanh tần số 40 kHz (tai người chỉ '
                 'nghe tới khoảng 20 kHz), rồi đo thời gian chờ tiếng vang dội về. Âm thanh đi trong không khí khoảng '
                 '**343 m/s**, đi tới vật rồi quay lại, nên khoảng cách = vận tốc × thời gian ÷ 2. Đống đất cách 15 cm thì tiếng '
                 'vang về sau chưa tới một phần nghìn giây. Dơi và cá heo cũng "nhìn" bằng tiếng vang như vậy.\n\n'
                 '**Rẽ nhánh.** Khối "nếu … thì … không thì" cho xe hai cách làm, chọn một tuỳ theo điều kiện lúc đó. '
                 'Câu hỏi ở mỗi ngã rẽ giống nhau ("phía trước gần hơn 40 cm không?"), nên đặt khối nếu vào trong **vòng lặp 2 lần**: '
                 'một khối quyết định dùng được cho cả hai ngã rẽ.\n\n'
                 '**Chọn ngưỡng.** Đường thông thì siêu âm đo được từ 70 cm trở lên (tới đống đất ở xa hơn hoặc tới tường sân); '
                 'bị chặn thì chỉ khoảng 15–20 cm. Ngưỡng nằm giữa hai nhóm số, ví dụ 40 cm, là an toàn.\n\n'
                 'Nói với học sinh: giống bạn hét vào vách núi rồi đếm xem bao lâu thì nghe tiếng vọng lại. Vách càng xa, tiếng vọng càng lâu.'),
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'lang', 'moTa': 'Xe dừng ở cổng làng'},
    ],
    'sao': [
        {'moTa': 'Xe dừng ở cổng làng'},
        {'moTa': 'Không chạm đất đá hay tường, chỉ đi đường vòng khi đường chính bị chặn',
         'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không chạm đất đá hay tường'},
                      {'loai': 'khongVaoVung', 'vung': 'vong1'}, {'loai': 'khongVaoVung', 'vung': 'vong2'}]},
        {'moTa': 'Dùng vòng lặp và khối "nếu … thì … không thì", tối đa 12 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['controls_repeat_ext', 'controls_repeat'], 'tenKhoi': 'vòng lặp', 'tenKhoiEn': 'loop'},
                      {'loai': 'dungKhoi', 'khoi': 'controls_if', 'tenKhoi': '"nếu … thì … không thì"', 'tenKhoiEn': '"if … then … else"'},
                      {'loai': 'soKhoiToiDa', 'khoi': 12}]},
    ],
    'goiY': [
        'Bật "Hiện tia đo của cảm biến" rồi chạy thử tới ngã rẽ 1: khi đường thông và khi bị chặn, siêu âm đo được bao nhiêu cm?',
        {'noiDung': ('Đi 25 cm tới ngã rẽ 1. Ở ngã rẽ: **nếu** khoảng cách phía trước < 40 **thì** đi đường vòng '
                     '(quay phải 90, đi 50, quay trái 90, đi 65, quay trái 90, đi 50, quay phải 90), **không thì** đi tới 65 cm. '
                     'Sau đó xe đứng ở ngã rẽ 2, làm lại y hệt.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 11 khối: đi tới 25 cm; **lặp lại 2 lần** { nếu khoảng cách < 40 thì [7 khối đường vòng] '
                     'không thì [đi tới 65 cm] }.'),
         'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 90,
})
luu('code-mau', '02-duong-vong-sau-sat-lo', {
    'bai': CHANG + '/02-duong-vong-sau-sat-lo',
    'tenXe': 'Xe cứu trợ có siêu âm mũi',
    'giaiThichXe': 'Một siêu âm trên giá phía mũi nhìn thẳng về trước, con quay để đi thẳng và quay đúng 90°.',
    'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#c62828'}},
    'chuongTrinh': [['di', Y_N1 - Y_BD], ['lap', 2, [['neu', ['<', ['kc'], 40], DUONG_VONG, [['di', DOAN]]]]]],
    'giaiThichCode': ('Tới ngã rẽ 1, lặp 2 lần: phía trước gần hơn 40 cm (đất đá chắn) thì đi đường vòng sang phải rồi về '
                      'đường chính ở ngã rẽ kế tiếp, không thì đi thẳng 65 cm.'),
    'sao': 3,
})

# ===========================================================================
# Bài 3. Thám hiểm hang ngầm (bài cuối khóa: vòng lặp + rẽ nhánh + 2 cảm biến + bút vẽ bản đồ)
# ===========================================================================
O = 50     # cạnh ô hang
DAY = 3    # tường đá dày


def tam_o(c, r):
    return (-75 + c * O, -75 + r * O)


# Mỗi phiên bản là một đường hầm không rẽ nhánh đi qua các ô (cột, hàng), ô đầu (0,0) là bãi xuất phát,
# ô (0,1) là cửa hầm. Ô cuối có ba lô cứu hộ.
DUONG_HAM = [
    [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3), (2, 3)],
    [(0, 0), (0, 1), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3), (3, 2)],
    [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (1, 2), (2, 2), (2, 3), (3, 3), (3, 2), (3, 1), (2, 1)],
]


def tuong_ham(duong):
    noi = set()
    for a, b in zip(duong, duong[1:]):
        noi.add(frozenset((a, b)))
    ds = []
    for c in range(4):
        for r in range(4):
            if c < 3 and frozenset(((c, r), (c + 1, r))) not in noi:      # cạnh đứng giữa (c,r) và (c+1,r)
                x, y = tam_o(c, r)
                ds.append(hop(x + O / 2, y, DAY, O + DAY, 14, '#57534E'))
            if r < 3 and frozenset(((c, r), (c, r + 1))) not in noi:      # cạnh ngang giữa (c,r) và (c,r+1)
                x, y = tam_o(c, r)
                ds.append(hop(x, y + O / 2, O + DAY, DAY, 14, '#57534E'))
    # ô không thuộc đường hầm: lấp đá (khối thấp, chỉ để nhìn cho rõ là đá liền)
    trong = set(duong)
    for c in range(4):
        for r in range(4):
            if (c, r) not in trong:
                x, y = tam_o(c, r)
                ds.append(hop(x, y, O - DAY, O - DAY, 10, '#44403C'))
    return ds


anh, d = nen_hat((52, 50, 56), 10, hat=5000, seed=11)
# cửa hầm: khung nét đứt màu vàng sẫm (kênh lớn nhất ≤ 120 để mắt dò line không nhầm với ba lô)
x, y = tam_o(0, 1)
for k in range(8):
    a = -22 + k * 6
    for (u1, v1, u2, v2) in [(a, 22, a + 3, 22), (a, -22, a + 3, -22), (22, a, 22, a + 3), (-22, a, -22, a + 3)]:
        d.rectangle(chu_nhat(x + (u1 + u2) / 2, y + (v1 + v2) / 2, max(abs(u2 - u1), 1.2), max(abs(v2 - v1), 1.2)), fill=(120, 105, 30))
luu_san('hang-ngam', anh, 'Hang ngầm',
        'Sân 200 cm × 200 cm chia 4 × 4 ô hang, mỗi ô 50 cm, nền đá tối. Tường đá dựng theo từng nhiệm vụ. '
        'Bãi xuất phát ở góc dưới trái, cửa hầm ngay phía trên.')

BD3 = {'x': -75, 'y': -75, 'goc': 0}
CUA = tam_o(0, 1)


def ba_lo(duong):
    x, y = tam_o(*duong[-1])
    return x, y


bien_the_3 = []
for duong in DUONG_HAM:
    bx, by = ba_lo(duong)
    bien_the_3.append({
        'vatThe': tuong_ham(duong) + [tam(bx, by, 30, 30, '#F97316')],
        'vung': {'baLo': {'x': bx, 'y': by, 'rong': 46, 'dai': 46}},
    })
bx, by = ba_lo(DUONG_HAM[0])

luu('thu-thach', '03-tham-hiem-hang-ngam', {
    'tieuDe': 'Thám hiểm hang ngầm',
    'tieuDeEn': 'Subterranean rescue',
    'thuTu': 30,
    'san': 'hang-ngam',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD3,
    'vung': {
        'cuaHam': {'ten': 'cửa hầm', 'tenEn': 'tunnel entrance', 'x': CUA[0], 'y': CUA[1], 'rong': 30, 'dai': 30, 'an': True},
        'baLo': {'ten': 'ba lô cứu hộ', 'tenEn': 'rescue backpack', 'x': bx, 'y': by, 'rong': 46, 'dai': 46, 'an': True},
    },
    'bienThe': bien_the_3,
    'hienTiaDo': True,
    'thoiGianToiDa': 180,
    'deBai': ('**Bài cuối khóa.** Một nhóm thám hiểm bị kẹt trong hang ngầm và để lại một **ba lô cứu hộ màu cam** ở cuối đường hầm. '
              'Trong hang không có sóng vô tuyến, không có ánh sáng, đội cứu hộ không lái xe từ xa được. Xe phải **tự đi**.\n\n'
              'Nhiệm vụ có ba phần:\n\n'
              '1. **Đặt trạm tiếp sóng:** đi vào **cửa hầm** (ô có khung nét đứt ngay phía trên bãi xuất phát), đứng yên ở đó '
              '**2 giây** để thả trạm phát sóng, giữ liên lạc với bên ngoài.\n'
              '2. **Tự lái trong hầm:** đường hầm quanh co, mỗi lần bấm Chạy là một hang khác. Xe dùng **siêu âm** để biết phía trước '
              'có vách đá không và tự chọn hướng rẽ. Hầm không có ngã ba, nên ở mỗi khúc quanh chỉ có một lối đi tiếp.\n'
              '3. **Tìm ba lô và vẽ bản đồ:** xe dùng **mắt dò line dưới gầm** để nhận ra ba lô màu cam sáng trên nền đá tối và '
              'dừng ngay trên nó. **Hạ bút** trong lúc đi để vẽ bản đồ đường hầm cho đội cứu hộ.\n\n'
              'Không được chạm vách đá.'),
    'nguyenLi': ('**Chia bài toán lớn thành phần nhỏ.** Nhiệm vụ này ghép mọi thứ đã học: đi đúng quãng (vào cửa hầm), '
                 'đợi (thả trạm), vòng lặp, rẽ nhánh, hai cảm biến và bút vẽ. Kĩ sư làm robot thật cũng làm như vậy: '
                 'chia ra từng phần, làm cho chạy được phần 1, thử, rồi mới thêm phần 2. Cách làm này gọi là **lặp cải tiến**.\n\n'
                 '**Vì sao cần trạm tiếp sóng?** Sóng vô tuyến (wifi, sóng điện thoại) là sóng điện từ. Đất đá, nhất là đá ẩm, '
                 'hấp thụ và chặn sóng này, nên chỉ cần vào sâu vài mét là mất sóng. Thả trạm ở cửa hầm thì trạm vẫn thấy được bên '
                 'ngoài và vẫn "nói chuyện" được với xe ở gần. Cuộc thi robot thám hiểm dưới lòng đất của DARPA (2018–2021) yêu cầu '
                 'robot tự thả những trạm như thế dọc đường đi.\n\n'
                 '**Hai cảm biến, hai việc.** Siêu âm đo khoảng cách bằng tiếng vang nên **không cần ánh sáng**: trong hang tối vẫn '
                 'dùng được. Mắt dò line tự mang đèn hồng ngoại nên cũng không cần ánh sáng ngoài. Ba lô cam hắt lại nhiều hồng ngoại '
                 '(số đo ~90), đá tối hắt ít (~20).\n\n'
                 '**Thuật toán tự lái.** Lặp cho tới khi thấy ba lô: chạy tới khi vách gần hoặc thấy ba lô; dừng; nếu chưa thấy ba lô '
                 'thì quay phải nhìn thử, bên phải cũng là vách thì quay lại 180° sang trái. Hầm không rẽ nhánh nên quy tắc này '
                 'luôn tìm được đường, dù hang có hình gì.\n\n'
                 'Nói với học sinh: bịt mắt đi trong hành lang, bạn đưa tay ra trước, đụng tường thì xoay người thử bên phải, '
                 'bên phải cũng là tường thì quay hẳn sang trái. Xe của bạn "đưa tay" bằng tiếng vang.'),
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'baLo', 'moTa': 'Tìm thấy ba lô: xe dừng trên ba lô cứu hộ'},
    ],
    'sao': [
        {'moTa': 'Tìm thấy ba lô cứu hộ'},
        {'moTa': 'Đặt trạm tiếp sóng (đứng yên 2 giây ở cửa hầm), không chạm vách đá',
         'dieuKien': [{'loai': 'dungLaiTrongCacVung', 'vung': ['cuaHam'], 'giay': 1.5, 'moTa': 'Đứng yên 2 giây ở cửa hầm'},
                      {'loai': 'khongChamTuong', 'moTa': 'Không chạm vách đá'}]},
        {'moTa': 'Vẽ bản đồ đường hầm (hạ bút), dùng cả siêu âm lẫn mắt dò line, tối đa 14 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['sra_ha_but', 'penDown'], 'tenKhoi': 'hạ bút', 'tenKhoiEn': 'pen down'},
                      {'loai': 'dungKhoi', 'khoi': 'sra_khoang_cach', 'tenKhoi': 'khoảng cách siêu âm', 'tenKhoiEn': 'ultrasonic distance'},
                      {'loai': 'dungKhoi', 'khoi': ['sra_do_sang', 'sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'mắt dò line', 'tenKhoiEn': 'line sensor'},
                      {'loai': 'soKhoiToiDa', 'khoi': 14}]},
    ],
    'goiY': [
        ('Làm từng phần. Phần 1: **hạ bút**, đi tới 50 cm, đợi 2 giây. Chạy thử. Phần 2: tự lái tới khúc quanh đầu tiên: '
         '**chạy tới mãi**, **đợi đến khi** khoảng cách < 12, **dừng**. Chạy thử, rồi mới thêm phần 3.'),
        {'noiDung': ('Ở khúc quanh: **quay phải 90**; **nếu** khoảng cách < 30 (bên phải cũng là vách) **thì** **quay trái 180**. '
                     'Bọc cả phần chạy và phần quay trong **lặp lại cho đến khi** độ sáng > 60. '
                     'Khi chờ vách, chờ luôn cả ba lô: đợi đến khi (khoảng cách < 12) **hoặc** (độ sáng > 60).'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 11 khối: hạ bút; đi tới 50; đợi 2 giây; **lặp lại cho đến khi** độ sáng > 60 { chạy tới mãi; '
                     'đợi đến khi khoảng cách < 12 hoặc độ sáng > 60; dừng; **nếu** độ sáng < 60 **thì** { quay phải 90; '
                     '**nếu** khoảng cách < 30 **thì** quay trái 180 } }.'),
         'moSauLanThu': 2},
    ],
})
luu('code-mau', '03-tham-hiem-hang-ngam', {
    'bai': CHANG + '/03-tham-hiem-hang-ngam',
    'tenXe': 'Xe thám hiểm: siêu âm, mắt gầm, bút vẽ',
    'giaiThichXe': ('Siêu âm trên giá mũi để thấy vách đá, một mắt dò line dưới gầm giữa hai bánh để thấy ba lô, '
                    'bút vẽ để vẽ bản đồ, con quay để quay đúng góc.'),
    'xe': {'but': True, 'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [],
           'gam': [{'loai': 'doLine', 'x': 0, 'z': 4}], 'tren': [GYRO], 'son': {'khung': '#37474f'}},
    'chuongTrinh': [
        ['but'], ['di', 50], ['nghi', 2],
        ['lapDen', ['>', ['sang', 'GIUA'], 60], [
            ['chay'],
            ['cho', ['hoac', ['<', ['kc'], 12], ['>', ['sang', 'GIUA'], 60]]],
            ['dung'],
            ['neu', ['<', ['sang', 'GIUA'], 60], [['phai', 90], ['neu', ['<', ['kc'], 30], [['trai', 180]]]]],
        ]],
    ],
    'giaiThichCode': ('Hạ bút, vào cửa hầm và đứng 2 giây thả trạm. Rồi lặp cho tới khi thấy ba lô: chạy tới khi vách gần '
                      'hoặc thấy ba lô, dừng; chưa thấy ba lô thì quay phải, bên phải cũng là vách thì quay sang trái.'),
    'sao': 3,
})

# ===========================================================================
# Đợt 2 (bài 4–6): thứ tự trong chặng theo thứ tự unit của giáo trình gốc:
# hút bụi (cảm biến số) 4, tòa nhà sập (cảm biến tương tự) 6, băng 10, đường vòng 20, một vòng đua 25, hang ngầm 30.
# Xe có siêu âm giá mũi: cảm biến nằm trước điểm giữa hai bánh F = 13,5 cm (đo trên sân).
# ===========================================================================
F_SA = 13.5

# ---------------------------------------------------------------------------
# Bài 4. Robot hút bụi (cảm biến chạm: tín hiệu số)
# ---------------------------------------------------------------------------
anh = Image.new('RGB', (N, N), (196, 160, 118))       # sàn gỗ
d = ImageDraw.Draw(anh)
for k in range(0, 200, 12):                           # ván gỗ
    d.line([p(-100, 100 - k), p(100, 100 - k)], fill=(176, 140, 100), width=3)
    for j in range(-100, 100, 50):
        x = j + (k * 7) % 50
        d.line([p(x, 100 - k), p(x, 88 - k)], fill=(176, 140, 100), width=2)
d.rectangle(chu_nhat(-87.5, 0, 25, 200), fill=(120, 130, 140))   # hành lang ngoài phòng
luu_san('phong-khach', anh, 'Phòng khách sàn gỗ',
        'Sân 200 cm × 200 cm lát sàn gỗ. Phòng khách chiếm phần bên phải, giới hạn bởi tường trái, tường dưới và ghế sofa ở trên.')

X_TRAI, Y_DUOI = -75, -90
BD4 = {'x': -62.5, 'y': -72, 'goc': 0}
TRAN_SOFA = [30, 50, 70]                 # mép dưới ghế sofa (mặt robot đâm vào), đổi theo phiên bản


def phong(tran):
    return [hop(X_TRAI - 2, 5, 4, 190, 14, '#9E9E9E'),                       # tường trái
            hop(12.5, Y_DUOI - 2, 175, 4, 14, '#9E9E9E'),                   # tường dưới
            hop(12.5, tran + 10, 175, 20, 10, '#1E3A8A'),                   # ghế sofa
            hop(12.5, tran + 22, 175, 6, 22, '#172554')]                    # lưng ghế


def bui(tran):
    return {
        'bui1': {'x': -62.5, 'y': round((Y_DUOI + tran) / 2, 1), 'rong': 18, 'dai': 18},
        'bui2': {'x': -12.5, 'y': tran - 20, 'rong': 18, 'dai': 18},
        'bui3': {'x': 37.5, 'y': round((Y_DUOI + tran) / 2 + 10, 1), 'rong': 18, 'dai': 18},
        'bui4': {'x': 62.5, 'y': Y_DUOI + 22, 'rong': 18, 'dai': 18},
    }


luu('thu-thach', '04-robot-hut-bui', {
    'tieuDe': 'Robot hút bụi',
    'tieuDeEn': 'Robot vacuum',
    'thuTu': 4,
    'san': 'phong-khach',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD4,
    'vung': {k: dict(v, ten='vết bụi %s' % k[-1], tenEn='dust spot %s' % k[-1], mau='#78350F')
             for k, v in bui(TRAN_SOFA[0]).items()},
    'bienThe': [{'vatThe': phong(t), 'vung': bui(t)} for t in TRAN_SOFA],
    'hienTiaDo': True,
    'thoiGianToiDa': 200,
    'deBai': ('Robot hút bụi phải dọn sạch **phòng khách**: đi qua cả **4 vết bụi** (ô nâu). Robot không có bản đồ, không biết phòng dài bao nhiêu: '
              'ghế sofa mỗi ngày bị kê ở một chỗ khác (mỗi lần bấm Chạy là một chỗ).\n\n'
              'Robot chỉ có **công tắc chạm** ở tấm cản phía mũi. Hãy cho robot đi kiểu **cắt cỏ**: chạy thẳng tới khi đâm vào ghế hay tường, '
              'lùi một chút, quay sang làn bên cạnh (mỗi làn rộng 25 cm), rồi chạy ngược lại. Pin chỉ đủ cho robot đi **6 làn**.\n\n'
              'Robot xuất phát ở góc dưới trái của phòng, mũi chỉ lên.'),
    'nguyenLi': ('**Công tắc chạm là cảm biến số.** Bên trong tấm cản có một công tắc hành trình: hai lá kim loại được lò xo giữ tách nhau. '
                 'Tấm cản bị ép thì hai lá chạm nhau, dòng điện đi qua, mạch đọc được **1** ("đang chạm"); thả ra thì lò xo đẩy tách, mạch đọc **0**. '
                 'Chỉ có hai giá trị, không có "chạm một nửa", nên gọi là tín hiệu **số** (digital). Robot hút bụi thật cũng có tấm cản như vậy '
                 'phía trước, đâm vào chân bàn là biết.\n\n'
                 '**Lực tương tác.** Khi tấm cản ép vào ghế, ghế cũng ép lại tấm cản một lực bằng như vậy, ngược chiều (định luật III Newton). '
                 'Chính lực ghế ép lại đó nén lò xo và đóng công tắc.\n\n'
                 '**Đi kiểu cắt cỏ.** Hai làn liền nhau ngược chiều: làn đi lên thì cuối làn quay phải, làn đi xuống thì cuối làn quay trái. '
                 'Một lượt lặp gồm một làn lên và một làn xuống, nên 6 làn là **lặp 3 lần**. Robot không cần biết phòng dài bao nhiêu, '
                 'vì công tắc báo khi nào hết làn.\n\n'
                 'Nói với học sinh: đi trong phòng tối, bạn giơ tay ra trước, chạm tường thì biết tới nơi. Tay bạn chỉ báo "chạm" hay "chưa chạm".'),
    'mucTieu': [
        {'loai': 'quaCacVung', 'vung': ['bui1', 'bui2', 'bui3', 'bui4'], 'theoThuTu': False, 'moTa': 'Đi qua cả 4 vết bụi'},
        {'loai': 'dungKhoi', 'khoi': 'sra_dang_cham', 'tenKhoi': 'cảm biến chạm', 'tenKhoiEn': 'touch sensor', 'moTa': 'Dùng công tắc chạm'},
    ],
    'sao': [
        {'moTa': 'Đi qua cả 4 vết bụi, có dùng công tắc chạm'},
        {'moTa': 'Dọn xong trong 120 giây',
         'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 120}]},
        {'moTa': 'Dùng vòng lặp, tối đa 16 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['controls_repeat_ext', 'controls_repeat'], 'tenKhoi': 'vòng lặp', 'tenKhoiEn': 'loop'},
                      {'loai': 'soKhoiToiDa', 'khoi': 16}]},
    ],
    'goiY': [
        'Một làn: **chạy tới mãi**, **đợi đến khi** cảm biến chạm đang bị nhấn, **dừng**, **lùi 5 cm**. Chạy thử xem robot dừng ở đâu.',
        {'noiDung': ('Sang làn bên phải sau khi đi lên: **quay phải 90**, **đi tới 25**, **quay phải 90**. '
                     'Sau khi đi xuống thì sang phải bằng **quay trái 90**, **đi tới 25**, **quay trái 90**.'),
         'moSauLanThu': 1},
        {'noiDung': ('Lời giải 15 khối: **lặp lại 3 lần** { chạy tới mãi; đợi đến khi đang chạm; dừng; lùi 5; quay phải 90; đi tới 25; quay phải 90; '
                     'chạy tới mãi; đợi đến khi đang chạm; dừng; lùi 5; quay trái 90; đi tới 25; quay trái 90 }.'),
         'moSauLanThu': 2},
    ],
})
MOT_LAN = [['chay'], ['cho', ['cham']], ['dung'], ['lui', 5]]
luu('code-mau', '04-robot-hut-bui', {
    'bai': CHANG + '/04-robot-hut-bui',
    'tenXe': 'Robot hút bụi có tấm cản',
    'giaiThichXe': 'Công tắc chạm có tấm cản dưới mũi xe, con quay để quay đúng 90° ở cuối mỗi làn.',
    'xe': {'sa': [], 'duoi': [{'loai': 'cham', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#455a64'}},
    'chuongTrinh': [['lap', 3, MOT_LAN + [['phai', 90], ['di', 25], ['phai', 90]] + MOT_LAN + [['trai', 90], ['di', 25], ['trai', 90]]]],
    'giaiThichCode': 'Lặp 3 lần: đi lên tới khi đâm ghế, lùi, sang làn phải; đi xuống tới khi đâm tường, lùi, sang làn phải.',
    'sao': 3,
})

# ---------------------------------------------------------------------------
# Bài 5. Khảo sát tòa nhà sập (siêu âm: tín hiệu tương tự)
# ---------------------------------------------------------------------------
anh, d = nen_hat((150, 146, 138), 18, hat=3000, seed=5)
for y in range(-100, 100, 25):                       # vạch gạch lát đường phố
    d.line([p(-100, y), p(100, y)], fill=(135, 131, 124), width=2)
luu_san('khu-pho-dong-dat', anh, 'Khu phố sau động đất',
        'Sân 200 cm × 200 cm, nền đường lát gạch xám. Các tòa nhà đổ sập dựng theo từng lượt chạy.')
BD5 = {'x': -60, 'y': -80, 'goc': 0}
# (mặt tòa A phía bắc, mặt tòa B phía đông, mặt tòa C phía nam)
BIEN_THE_NHA = [(0, 40, -70), (20, 60, -55), (40, 20, -80)]


def nha_sap(x0, x1, y0, y1, seed):
    rd = random.Random(seed)
    ds = [hop((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, 12, '#8D8D8D')]
    for _ in range(4):        # gạch vụn chồng trên đỉnh (lùi vào trong, không lấn ra mặt trước)
        w, h = rd.uniform(8, 16), rd.uniform(8, 16)
        cx, cy = rd.uniform(x0 + w / 2 + 3, x1 - w / 2 - 3), rd.uniform(y0 + h / 2 + 3, y1 - h / 2 - 3)
        ds.append({**hop(cx, cy, w, h, rd.uniform(4, 9), rd.choice(['#A1887F', '#795548', '#9E9E9E'])),
                   'position': [round(cx, 2), round(cy, 2), 14]})
    return ds


def vung_nha(yA, xB, yC, d0, d1):
    """vùng mà điểm giữa hai bánh phải nằm trong khi siêu âm đo d0…d1 cm tới mặt tòa nhà"""
    rA = yA - F_SA          # vị trí khi đo 0 cm
    yHang = yA - F_SA - 10  # hàng ngang robot đi sang tòa B (dừng ở 10 cm)
    rB = xB - F_SA
    xCot = xB - F_SA - 10
    rC = yC + F_SA
    return {
        'A': {'x': BD5['x'], 'y': round(rA - (d0 + d1) / 2, 2), 'rong': 16, 'dai': d1 - d0},
        'B': {'x': round(rB - (d0 + d1) / 2, 2), 'y': yHang, 'rong': d1 - d0, 'dai': 16},
        'C': {'x': xCot, 'y': round(rC + (d0 + d1) / 2, 2), 'rong': 16, 'dai': d1 - d0},
    }


def vung_bt5(bt):
    rong = {'gan' + k: v for k, v in vung_nha(*bt, 3, 25).items()}
    hep = {'dung' + k: v for k, v in vung_nha(*bt, 7.5, 12.5).items()}
    return {**rong, **hep}


ten_nha = {'A': ('tòa nhà phía bắc', 'north building'), 'B': ('tòa nhà phía đông', 'east building'), 'C': ('tòa nhà phía nam', 'south building')}
vung5 = {}
for k, v in vung_bt5(BIEN_THE_NHA[0]).items():
    t = ten_nha[k[-1]]
    if k.startswith('gan'):
        vung5[k] = dict(v, ten='trước ' + t[0], tenEn='in front of the ' + t[1], an=True)
    else:
        vung5[k] = dict(v, ten='cách ' + t[0] + ' 8–12 cm', tenEn='8–12 cm from the ' + t[1], an=True)
luu('thu-thach', '05-khao-sat-toa-nha-sap', {
    'tieuDe': 'Khảo sát tòa nhà sập',
    'tieuDeEn': 'Inspect the collapsed buildings',
    'thuTu': 6,
    'san': 'khu-pho-dong-dat',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD5,
    'vung': vung5,
    'bienThe': [{'vatThe': nha_sap(-95, -20, yA, yA + 35, 1) + nha_sap(xB, xB + 35, -40, 95, 2) + nha_sap(-30, 95, -98, yC, 3),
                 'vung': vung_bt5((yA, xB, yC))} for (yA, xB, yC) in BIEN_THE_NHA],
    'hienTiaDo': True,
    'soDo': True,
    'deBai': ('Sau trận động đất, ba tòa nhà trong khu phố bị sập. Người vào gần rất nguy hiểm, nên xe khảo sát vào trước để **chụp ảnh từng tòa**.\n\n'
              'Xe xuất phát ở góc dưới trái, mũi chỉ lên. Lần lượt: chạy tới **tòa phía bắc**, dừng **cách tường 8–12 cm** (gần để ảnh rõ, '
              'nhưng không chạm vì tường có thể đổ thêm), đứng yên **2 giây** để chụp ảnh, rồi **quay phải 90°** để nhìn sang tòa kế tiếp '
              '(phía đông), làm y như vậy, rồi tới tòa phía nam.\n\n'
              'Khoảng cách tới mỗi tòa thay đổi theo lượt chạy. Xe có **cảm biến siêu âm** ở mũi.'),
    'nguyenLi': ('**Cảm biến tương tự (analog).** Công tắc chạm chỉ báo 0 hoặc 1. Siêu âm thì báo một **số đo liên tục**: 31,4 cm; 12,0 cm; 8,7 cm… '
                 'Số đo thay đổi dần theo khoảng cách thật, nên gọi là tín hiệu **tương tự** (giống như, tương ứng với đại lượng thật). '
                 'Nhờ vậy xe biết được "còn bao xa", không phải đâm vào mới biết, và dừng được ở một khoảng chọn trước.\n\n'
                 '**Vì sao xe dừng hơi quá?** Chương trình đọc cảm biến từng lần, mỗi lần cách nhau một chút, và xe đang chạy còn có **quán tính**: '
                 'sau lệnh dừng, xe trôi thêm vài mm đến hơn 1 cm. Đặt ngưỡng 10 cm thì xe đứng ở khoảng 8,7 cm. Muốn dừng đúng hơn thì giảm tốc độ '
                 'hoặc chọn ngưỡng lớn hơn một chút.\n\n'
                 '**Vòng lặp.** Ba lần khảo sát giống nhau: chạy, chờ gần, dừng, chụp, quay phải. Viết một lần, lặp 3 lần.\n\n'
                 'Nói với học sinh: công tắc chạm như hỏi "tới chưa?" và chỉ nghe "chưa… chưa… rồi!". Siêu âm như hỏi "còn bao xa?" và nghe "30 cm… 20 cm… 10 cm".'),
    'mucTieu': [
        {'loai': 'dungLaiTrongCacVung', 'vung': ['ganA', 'ganB', 'ganC'], 'giay': 1.5, 'theoThuTu': True,
         'moTa': 'Đứng yên chụp ảnh trước cả 3 tòa nhà, theo thứ tự bắc, đông, nam'},
    ],
    'sao': [
        {'moTa': 'Chụp ảnh được cả 3 tòa nhà'},
        {'moTa': 'Không chạm tòa nhà nào',
         'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không chạm tòa nhà nào'}]},
        {'moTa': 'Dừng cách cả 3 tòa 8–12 cm, dùng vòng lặp, tối đa 6 khối lệnh',
         'dieuKien': [{'loai': 'dungLaiTrongCacVung', 'vung': ['dungA', 'dungB', 'dungC'], 'giay': 1.5,
                       'moTa': 'Dừng cách cả 3 tòa 8–12 cm'},
                      {'loai': 'dungKhoi', 'khoi': ['controls_repeat_ext', 'controls_repeat'], 'tenKhoi': 'vòng lặp', 'tenKhoiEn': 'loop'},
                      {'loai': 'soKhoiToiDa', 'khoi': 6}]},
    ],
    'goiY': [
        'Bật "Hiện tia đo của cảm biến" và chạy thử **chạy tới mãi**: số cm trên tia đỏ giảm dần khi xe tới gần tòa nhà.',
        {'noiDung': 'Một tòa: **chạy tới mãi**, **đợi đến khi** khoảng cách < 10, **dừng**, **đợi 2 giây**, **quay phải 90**.', 'moSauLanThu': 1},
        {'noiDung': 'Lời giải 6 khối: **lặp lại 3 lần** { chạy tới mãi; đợi đến khi khoảng cách < 10; dừng; đợi 2 giây; quay phải 90 }.', 'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 90,
})
luu('code-mau', '05-khao-sat-toa-nha-sap', {
    'bai': CHANG + '/05-khao-sat-toa-nha-sap',
    'tenXe': 'Xe khảo sát có siêu âm mũi',
    'giaiThichXe': 'Một siêu âm trên giá phía mũi đo khoảng cách tới tường, con quay để quay đúng 90°.',
    'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#f9a825'}},
    'chuongTrinh': [['lap', 3, [['chay'], ['cho', ['<', ['kc'], 10]], ['dung'], ['nghi', 2], ['phai', 90]]]],
    'giaiThichCode': 'Lặp 3 lần: chạy tới khi siêu âm đo dưới 10 cm, dừng, đứng 2 giây chụp ảnh, quay phải nhìn sang tòa kế tiếp.',
    'sao': 3,
})

# ---------------------------------------------------------------------------
# Bài 6. Một vòng đường đua (dò line liên tục bằng 3 mắt)
# ---------------------------------------------------------------------------
anh = Image.new('RGB', (N, N), (245, 245, 242))
d = ImageDraw.Draw(anh)
AX, AY, RR, NET = 70, 55, 35, 2      # nửa rộng, nửa cao, bán kính góc, bề rộng vạch (cm)
d.rounded_rectangle([*p(-AX, AY), *p(AX, -AY)], radius=RR * PX, outline=(20, 20, 20), width=NET * PX)
X_VACH = -30
d.rectangle(chu_nhat(X_VACH, -AY, 4, 14), fill=(20, 20, 20))          # vạch xuất phát / về đích
for k in range(6):                                                    # ô cờ trang trí cạnh vạch (xa đường)
    d.rectangle(chu_nhat(X_VACH - 4 + (k % 2) * 4, -AY - 12 - (k // 2) * 4, 4, 4), fill=(60, 60, 60))
luu_san('duong-dua-vong', anh, 'Đường đua một vòng',
        'Sân 200 cm × 200 cm nền trắng, đường đua khép kín vẽ vạch đen rộng 2 cm (hình chữ nhật 140 × 110 cm bo góc bán kính 35 cm). '
        'Vạch xuất phát đen dày 4 cm cắt ngang đường ở cạnh dưới.')
BD6 = {'x': X_VACH + 15, 'y': -AY, 'goc': 90}
luu('thu-thach', '06-mot-vong-duong-dua', {
    'tieuDe': 'Một vòng đường đua',
    'tieuDeEn': 'One lap of the track',
    'thuTu': 25,
    'san': 'duong-dua-vong',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD6,
    'vung': {
        'kt1': {'ten': 'cạnh phải', 'tenEn': 'right side', 'x': AX, 'y': 0, 'rong': 24, 'dai': 24, 'an': True},
        'kt2': {'ten': 'cạnh trên', 'tenEn': 'top side', 'x': 0, 'y': AY, 'rong': 24, 'dai': 24, 'an': True},
        'kt3': {'ten': 'cạnh trái', 'tenEn': 'left side', 'x': -AX, 'y': 0, 'rong': 24, 'dai': 24, 'an': True},
        'dich': {'ten': 'vạch về đích', 'tenEn': 'finish line', 'x': X_VACH - 4, 'y': -AY, 'rong': 14, 'dai': 16, 'an': True},
    },
    'soDo': ['doSangTrai', 'doSangGiua', 'doSangPhai'],
    'nguong': 50,
    'thoiGianToiDa': 90,
    'deBai': ('Xe đứng trên đường đua ngay sau **vạch xuất phát**, mũi hướng sang phải. Hãy cho xe **dò line chạy đúng một vòng** '
              '(ngược chiều kim đồng hồ) rồi **dừng ngay ở vạch xuất phát**.\n\n'
              'Vạch xuất phát là một thanh đen dày cắt ngang đường: chỉ ở đó **cả mắt trái lẫn mắt phải** cùng thấy đen. '
              'Xe có **3 mắt dò line** dưới gầm, cách nhau 3 cm.'),
    'nguyenLi': ('**Điều khiển phản hồi.** Dò line là một vòng lặp chạy liên tục: đọc cảm biến, so với điều mong muốn ("vạch ở giữa"), '
                 'sửa bánh xe, rồi lại đọc. Kết quả của lần sửa trước quay lại thành dữ liệu cho lần sau, nên gọi là **phản hồi** '
                 '(tiếng Anh *feedback*: "cho ăn ngược lại"), hay **điều khiển vòng kín**. Máy điều hòa giữ nhiệt độ phòng, người đi xe đạp giữ thăng bằng '
                 'cũng làm theo vòng lặp này.\n\n'
                 '**Rẽ nhánh liên tục.** Khác bài đường vòng (chỉ quyết định hai lần ở hai ngã rẽ), ở đây xe quyết định vài chục lần mỗi giây: '
                 'mắt trái thấy đen thì lệch phải, rẽ trái; mắt phải thấy đen thì rẽ phải; không thì đi thẳng.\n\n'
                 '**Nhận ra vạch về đích.** Vạch đường chỉ rộng 2 cm nên không bao giờ cùng lúc nằm dưới mắt trái và mắt phải (cách nhau 6 cm). '
                 'Chỉ thanh xuất phát dày và rộng mới làm cả hai mắt cùng đen: đó là điều kiện thoát vòng lặp. '
                 'Xe xuất phát sau vạch, nên phải đi hết một vòng mới gặp lại nó.\n\n'
                 'Nói với học sinh: đi xe đạp trên lề đường hẹp, thấy bánh lệch trái thì bạn lái sang phải một chút, lệch phải thì lái sang trái. '
                 'Mắt nhìn, tay sửa, liên tục, không bao giờ ngừng.'),
    'mucTieu': [
        {'loai': 'quaCacVung', 'vung': ['kt1', 'kt2', 'kt3'], 'theoThuTu': True, 'moTa': 'Chạy hết một vòng theo đường đua'},
        {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở vạch xuất phát'},
    ],
    'sao': [
        {'moTa': 'Chạy đúng một vòng, dừng ở vạch xuất phát'},
        {'moTa': 'Dùng ít nhất 2 mắt dò line',
         'dieuKien': [{'loai': 'dungCamBien', 'toiThieu': 2}]},
        {'moTa': 'Xong một vòng trong 40 giây',
         'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 40}]},
    ],
    'goiY': [
        'Bắt đầu với bài dò line 3 mắt đã làm: rẽ trái khi mắt trái thấy đen, rẽ phải khi mắt phải thấy đen, không thì đi thẳng.',
        {'noiDung': ('Thay "lặp mãi" bằng **lặp lại cho đến khi** (độ sáng trái < 50) **và** (độ sáng phải < 50). '
                     'Sau vòng lặp thêm **dừng**.'), 'moSauLanThu': 1},
        {'noiDung': ('Lời giải: lặp lại cho đến khi trái < 50 và phải < 50 { nếu trái < 50 thì chạy bánh trái -15, phải 30; '
                     'không thì nếu phải < 50 thì chạy bánh trái 30, phải -15; không thì chạy bánh 30, 30 }; dừng.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '06-mot-vong-duong-dua', {
    'bai': CHANG + '/06-mot-vong-duong-dua',
    'tenXe': 'Xe đua ba mắt dò line',
    'giaiThichXe': 'Ba mắt dò line dưới gầm cách nhau 3 cm (trái, giữa, phải), cách điểm giữa hai bánh 4 cm về phía mũi.',
    'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'doLine', 'x': -3, 'z': 4}, {'loai': 'doLine', 'x': 0, 'z': 4},
                                         {'loai': 'doLine', 'x': 3, 'z': 4}], 'tren': [GYRO], 'son': {'khung': '#2e7d32'}},
    'chuongTrinh': [
        ['lapDen', ['va', ['<', ['sang', 'TRAI'], 50], ['<', ['sang', 'PHAI'], 50]], [
            ['neu', ['<', ['sang', 'TRAI'], 50], [['banh', -15, 30]],
             [['neu', ['<', ['sang', 'PHAI'], 50], [['banh', 30, -15]], [['banh', 30, 30]]]]]]],
        ['dung'],
    ],
    'giaiThichCode': 'Dò line bật/tắt bằng hai mắt ngoài; khi cả hai mắt ngoài cùng thấy đen (vạch xuất phát) thì thoát vòng lặp và dừng.',
    'sao': 3,
})

with open(os.path.join(GOC, 'thu-thach', CHANG, 'chang.json'), 'w', encoding='utf-8') as f:
    json.dump({
        'thuTu': 110,
        'ten': 'Chặng 9 · Nhiệm vụ thám hiểm và cứu hộ',
        'tenEn': 'Stage 9 · Exploration and rescue missions',
        'moTa': ('Sáu nhiệm vụ có cốt truyện: robot hút bụi, khảo sát tòa nhà sập, lấy mẫu băng trên sao Hỏa, tìm đường vòng khi '
                 'đường sạt lở, chạy một vòng đường đua, tự lái trong hang ngầm tìm ba lô cứu hộ. Bài cuối ghép mọi thứ đã học: '
                 'vòng lặp, rẽ nhánh, hai cảm biến và bút vẽ.'),
        'moTaEn': ('Six story missions: robot vacuum, inspect collapsed buildings, collect ice on Mars, detour around a landslide, '
                   'one lap of a track, drive alone through a cave to find a rescue backpack. The last one combines everything: '
                   'loops, decisions, two sensors and the pen.'),
        'moKhoaTuanTu': False,
    }, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('Đã sinh 7 sân, 6 bài, 6 code mẫu trong', CHANG)
