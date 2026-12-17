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

with open(os.path.join(GOC, 'thu-thach', CHANG, 'chang.json'), 'w', encoding='utf-8') as f:
    json.dump({
        'thuTu': 110,
        'ten': 'Chặng 9 · Nhiệm vụ thám hiểm và cứu hộ',
        'tenEn': 'Stage 9 · Exploration and rescue missions',
        'moTa': ('Ba nhiệm vụ có cốt truyện: lấy mẫu băng trên sao Hỏa, tìm đường vòng khi đường sạt lở, tự lái trong hang ngầm '
                 'để tìm ba lô cứu hộ. Bài cuối ghép mọi thứ đã học: vòng lặp, rẽ nhánh, hai cảm biến và bút vẽ.'),
        'moTaEn': ('Three story missions: collect ice on Mars, detour around a landslide, drive alone through a cave to find a '
                   'rescue backpack. The last one combines everything: loops, decisions, two sensors and the pen.'),
        'moKhoaTuanTu': False,
    }, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('Đã sinh 3 sân, 3 bài, 3 code mẫu trong', CHANG)
