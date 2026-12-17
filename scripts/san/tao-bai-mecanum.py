# Sinh 3 bài chặng 8 "Xe bánh mecanum" (thư mục thu-thach/10-xe-mecanum) và code mẫu của chúng.
# Chạy: python3 scripts/san/tao-bai-mecanum.py
#
# Sân "luoi-toa-do": 200 × 200 cm, lưới ô 25 cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên.
# Vị trí xe mecanum = điểm giữa 4 bánh (SRA.lechTrucBanh). Xe đo được: rộng 13,8 cm (mép bánh
# đến mép bánh), dài 18,9 cm, từ điểm giữa lùi 9,8 cm tới đuôi, tiến 9,1 cm tới mũi.
import json, math, os

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
CHANG = '10-xe-mecanum'
os.makedirs(os.path.join(GOC, 'thu-thach', CHANG), exist_ok=True)
os.makedirs(os.path.join(GOC, 'code-mau', CHANG), exist_ok=True)


def luu(thu, ten, du_lieu):
    with open(os.path.join(GOC, thu, CHANG, ten + '.json'), 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def hop(x, y, rong, dai, cao, mau, xoay=0):
    v = {'type': 'box', 'position': [round(x, 2), round(y, 2), cao / 2], 'size': [round(rong, 2), round(dai, 2), cao],
         'color': mau, 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}
    if xoay:
        v['rotationMode'] = 'degrees'
        v['rotation'] = [0, xoay, 0]   # GEARS đưa thẳng vào Babylon: trục y là trục đứng
    return v


# Xe của cả chặng: 4 bánh mecanum, con quay để giữ hướng, không cảm biến khác
XE = {'banh': 'mecanum', 'sa': [], 'duoi': [], 'gam': [], 'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
      'son': {'khung': '#6a1b9a'}}
TEN_XE = 'Xe bánh mecanum có con quay'
GIAI_THICH_XE = ('Bốn bánh mecanum, mỗi bánh một motor (A sau trái, B sau phải, C trước trái, D trước phải), '
                 'con quay trên nắp mạch chủ. Con quay giúp khối "đi ngang", "đi theo hướng" giữ thân xe không bị xoay.')

# ---------------------------------------------------------------------------
# Bài 1. Đỗ ngang vào khe hẹp
# ---------------------------------------------------------------------------
# Hai xe đỗ sát lề phải (tường sân x = 100). Khe giữa hai xe dài 26 cm, xe mecanum dài 18,9 cm.
X_XE_DO = 92            # tâm hai xe đỗ (rộng 16: x từ 84 đến 100)
Y_SAU, Y_TRUOC = -5, 21  # mép khe: mũi xe đỏ phía sau, đuôi xe xanh phía trước
Y_DO = (Y_SAU + Y_TRUOC) / 2 + (9.8 - 9.1) / 2   # điểm giữa xe khi xe nằm giữa khe
X_DO = 91               # mép phải bánh cách tường 2 cm
BD1 = {'x': 40, 'y': -70, 'goc': 0}

luu('thu-thach', '01-do-ngang-vao-khe-hep', {
    'tieuDe': 'Đỗ ngang vào khe hẹp',
    'tieuDeEn': 'Slide into a tight parking gap',
    'thuTu': 10,
    'san': 'luoi-toa-do',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD1,
    'vung': {
        'choDo': {'ten': 'khe đỗ', 'tenEn': 'parking gap', 'x': X_XE_DO, 'y': (Y_SAU + Y_TRUOC) / 2,
                  'rong': 16, 'dai': Y_TRUOC - Y_SAU, 'mau': 'vang'},
        'ngayNgan': {'ten': 'giữa khe, sát lề (lệch tối đa 2 cm)', 'tenEn': 'middle of the gap, close to the kerb (2 cm off at most)',
                     'x': X_DO, 'y': round(Y_DO, 2), 'rong': 4, 'dai': 4, 'an': True},
    },
    'vatThe': [
        hop(X_XE_DO, Y_SAU - 20, 16, 40, 12, '#DC2626'),
        hop(X_XE_DO, Y_TRUOC + 20, 16, 40, 12, '#2563EB'),
    ],
    'deBai': ('Hai ô tô (đỏ và xanh) đỗ sát **lề phải** của sân. Giữa chúng có một **khe trống dài 26 cm**, '
              'xe mecanum của bạn dài gần 19 cm.\n\n'
              'Hãy đưa xe vào khe và **đỗ dọc theo lề** như ô tô thật: mũi xe vẫn chỉ lên trên, thân xe nằm gọn giữa hai xe, '
              'không chạm xe nào và không chạm lề.\n\n'
              'Ô tô thường phải lùi tới lùi lui nhiều lần mới vào được khe hẹp. Xe bánh mecanum có cách khác: **đi ngang**.'),
    'nguyenLi': ('**Vì sao bánh mecanum đi ngang được?** Mỗi bánh mecanum có các con lăn nhỏ đặt chéo 45° quanh vành. '
                 'Con lăn quay tự do quanh trục của nó, nên mặt sàn chỉ đẩy được bánh theo **dọc trục con lăn**, tức là '
                 'theo phương chéo 45°. Mỗi bánh vì thế đẩy xe theo một hướng chéo, gồm một phần "tới hoặc lùi" và một phần "sang ngang".\n\n'
                 'Khi đi ngang sang phải, bánh A (sau trái) và D (trước phải) quay tới, bánh B (sau phải) và C (trước trái) quay lùi. '
                 'Phần "tới" của A, D và phần "lùi" của B, C bằng nhau, ngược chiều nên **triệt tiêu nhau**; phần "sang phải" của cả bốn bánh '
                 'cùng chiều nên **cộng lại**. Hợp lực chỉ còn hướng sang phải: đó là **tổng hợp lực** theo quy tắc hình bình hành. '
                 'Các lực lại đặt đối xứng quanh tâm xe nên không làm xe quay.\n\n'
                 'Nói với học sinh: bốn bạn cùng đẩy một cái bàn theo bốn hướng chéo. Hai bạn đẩy chéo lên, hai bạn đẩy chéo xuống, '
                 'phần lên và phần xuống "cãi nhau" hết, chỉ còn phần sang ngang, nên bàn trượt ngang.'),
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'choDo', 'moTa': 'Xe dừng trong khe đỗ'},
    ],
    'sao': [
        {'moTa': 'Xe dừng trong khe đỗ'},
        {'moTa': 'Không chạm xe nào, không chạm lề',
         'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không chạm xe nào, không chạm lề'}]},
        {'moTa': 'Đỗ ngay ngắn: mũi xe chỉ lên (lệch tối đa 5°), xe nằm giữa khe và sát lề',
         'dieuKien': [{'loai': 'huongCuoi', 'goc': 0, 'saiSo': 5}, {'loai': 'dungTrongVung', 'vung': 'ngayNgan'}]},
    ],
    'goiY': [
        'Trước hết đi thẳng lên cho tới khi xe nằm ngang hàng với khe. Mỗi ô lưới là 25 cm, đếm ô để tính quãng đường.',
        {'noiDung': ('Xe xuất phát ở x = 40, khe ở sát lề x = 100. Xe rộng gần 14 cm, muốn mép phải cách lề 2 cm thì tâm xe ở x = 91. '
                     'Dùng khối **đi ngang sang phải … cm** trong nhóm Di chuyển.'),
         'moSauLanThu': 1},
        {'noiDung': 'Lời giải 2 khối: **đi tới 78 cm**, rồi **đi ngang sang phải 51 cm**.', 'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 60,
})
luu('code-mau', '01-do-ngang-vao-khe-hep', {
    'bai': CHANG + '/01-do-ngang-vao-khe-hep',
    'tenXe': TEN_XE, 'giaiThichXe': GIAI_THICH_XE, 'xe': XE,
    'chuongTrinh': [['di', round(Y_DO - BD1['y'], 1)], ['ngang', 'PHAI', X_DO - BD1['x']]],
    'giaiThichCode': 'Đi thẳng lên ngang hàng với khe, rồi đi ngang sang phải vào khe. Thân xe không quay lần nào.',
    'sao': 3,
})

# ---------------------------------------------------------------------------
# Bài 2. Đi chéo qua hành lang
# ---------------------------------------------------------------------------
# Hành lang chạy theo đường chéo y = x của sân, lòng rộng 34 cm, hai vách dày 4 cm nối từ tường sân đến tường sân.
# Xe giữ mũi chỉ lên mà đi chéo thì chiếm (13,8 + 18,9) / √2 ≈ 23,1 cm bề ngang hành lang, mỗi bên còn hở ≈ 5 cm.
RONG_HL, DAY = 34, 4
LECH = (RONG_HL / 2 + DAY / 2) * math.sqrt(2)   # vách nằm trên đường y = x ± LECH
# vách phải: từ (-100 + LECH, -100) tới (100, 100 - LECH)
DAI_VACH = (200 - LECH) * math.sqrt(2)
TAM = (200 - LECH) / 2 - 100
O = 25
BD2 = {'x': -87.5, 'y': -87.5, 'goc': 0}
DICH2 = (87.5, 87.5)
CHEO_O = O * math.sqrt(2)

luu('thu-thach', '02-di-cheo-qua-hanh-lang', {
    'tieuDe': 'Đi chéo qua hành lang',
    'tieuDeEn': 'Drive diagonally down the corridor',
    'thuTu': 20,
    'san': 'luoi-toa-do',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD2,
    'vung': {
        'dich': {'ten': 'ô đích H8', 'tenEn': 'goal cell H8', 'x': DICH2[0], 'y': DICH2[1], 'rong': 25, 'dai': 25, 'mau': 'xanh'},
    },
    'vatThe': [
        hop(-TAM, TAM, DAY, DAI_VACH, 12, '#8D6E63', 45),
        hop(TAM, -TAM, DAY, DAI_VACH, 12, '#8D6E63', 45),
    ],
    'deBai': ('Xe chở một **chồng thùng hàng cao** đứng ở ô **A1** (góc dưới trái). Hãy đưa xe tới ô đích **H8** (góc trên phải) '
              'qua hành lang chạy chéo giữa hai vách gỗ.\n\n'
              'Chồng hàng rất dễ đổ: **thân xe không được quay** (mũi xe luôn chỉ lên trên, lệch tối đa 10°). '
              'Không chạm vách. Xe dừng trong ô đích.'),
    'nguyenLi': ('**Tổng hợp vận tốc.** Khối "đi theo hướng 45°" cho xe vừa đi tới vừa đi sang phải cùng lúc, với hai vận tốc bằng nhau. '
                 'Hai vận tốc vuông góc cộng lại theo quy tắc hình bình hành (ở đây là hình vuông) thành một vận tốc hướng theo đường chéo.\n\n'
                 'Bên trong xe chỉ có **hai bánh** quay: A (sau trái) và D (trước phải); B và C đứng yên. Mỗi bánh đẩy theo phương chéo 45°, '
                 'đúng hướng đường chéo, nên hai bánh là đủ. Vì chỉ một nửa số bánh làm việc, xe đi chéo **chậm hơn**: '
                 'tốc độ chỉ bằng khoảng 0,71 lần khi đi thẳng. Đường chéo một ô vuông cũng dài gấp khoảng 1,41 lần cạnh ô '
                 '(0,71 × 1,41 ≈ 1), nên đi chéo qua một ô mất đúng bằng thời gian đi thẳng một cạnh rồi đi ngang một cạnh. '
                 'Đi chéo không nhanh hơn, nhưng gọn hơn và lách được chỗ hẹp.\n\n'
                 'Nói với học sinh: bạn bước tới một bước và bước sang phải một bước cùng lúc, chân bạn đi theo đường chéo. '
                 'Người lái thuyền qua sông cũng vậy: thuyền chèo thẳng sang bờ bên kia, dòng nước kéo xuôi, thuyền đi chéo.'),
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'dich'},
    ],
    'sao': [
        {'moTa': 'Xe dừng trong ô đích H8'},
        {'moTa': 'Không chạm vách, thân xe không quay quá 10°',
         'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không chạm vách'}, {'loai': 'giuHuong', 'goc': 0, 'saiSo': 10}]},
        {'moTa': 'Chỉ dùng 2 khối lệnh',
         'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 2}]},
    ],
    'goiY': [
        'Xe không được quay, nên khối "quay … độ" không dùng được. Tìm khối **đi theo hướng … ° được … cm** trong nhóm Di chuyển. Hướng tính từ mũi xe: 0 là tới, 90 là sang phải.',
        {'noiDung': ('Từ A1 tới H8 là 7 ô chéo. Đường chéo một ô vuông cạnh 25 cm dài khoảng **35,4 cm** '
                     '(đo bằng thước trên hình vẽ ô vuông, hoặc tính 25 × 1,414). Hướng đi lên phải nằm giữa "tới" (0°) và "sang phải" (90°).'),
         'moSauLanThu': 1},
        {'noiDung': 'Lời giải 1 khối: **đi theo hướng 45 ° được 247,5 cm** (7 × 35,36).', 'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 60,
})
luu('code-mau', '02-di-cheo-qua-hanh-lang', {
    'bai': CHANG + '/02-di-cheo-qua-hanh-lang',
    'tenXe': TEN_XE, 'giaiThichXe': GIAI_THICH_XE, 'xe': XE,
    'chuongTrinh': [['huong', 45, round(7 * CHEO_O, 1)]],
    'giaiThichCode': 'Một khối đi theo hướng 45° (chéo lên bên phải) được 7 đường chéo ô. Chỉ bánh A và D quay, thân xe giữ hướng nhờ con quay.',
    'sao': 3,
})

# ---------------------------------------------------------------------------
# Bài 3. Xe quay phim vòng quanh sân khấu
# ---------------------------------------------------------------------------
# Sân khấu tròn bán kính 20 cm ở tâm sân. Bốn mốc S, E, N, W cách tâm 60 cm.
R = 60
MOC = 24
BD3 = {'x': 0, 'y': -R, 'goc': 0}
CANH8 = 2 * R * math.sin(math.radians(22.5))

luu('thu-thach', '03-vong-quanh-san-khau', {
    'tieuDe': 'Xe quay phim vòng quanh sân khấu',
    'tieuDeEn': 'Camera cart around the stage',
    'thuTu': 30,
    'san': 'luoi-toa-do',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'viTriBatDau': BD3,
    'vung': {
        'S': {'ten': 'mốc Nam (xuất phát)', 'tenEn': 'South mark (start)', 'x': 0, 'y': -R, 'rong': MOC, 'dai': MOC, 'mau': 'vang'},
        'E': {'ten': 'mốc Đông', 'tenEn': 'East mark', 'x': R, 'y': 0, 'rong': MOC, 'dai': MOC, 'mau': 'xanh'},
        'N': {'ten': 'mốc Bắc', 'tenEn': 'North mark', 'x': 0, 'y': R, 'rong': MOC, 'dai': MOC, 'mau': 'xanh'},
        'W': {'ten': 'mốc Tây', 'tenEn': 'West mark', 'x': -R, 'y': 0, 'rong': MOC, 'dai': MOC, 'mau': 'xanh'},
    },
    'vatThe': [
        {'type': 'cylinder', 'position': [0, 0, 4], 'size': [40, 40, 8], 'color': '#F59E0B',
         'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False},
    ],
    'deBai': ('Xe mecanum mang máy quay phim, ống kính gắn ở **mũi xe** và phải **luôn hướng lên trên** (về phía khán đài). '
              'Xe đi một vòng quanh sân khấu tròn ở giữa sân, ngược chiều kim đồng hồ: từ mốc Nam qua mốc **Đông**, mốc **Bắc**, '
              'mốc **Tây** rồi **về lại mốc Nam**.\n\n'
              'Suốt đường đi thân xe không được quay quá 10°, không chạm sân khấu.'),
    'nguyenLi': ('**Chuyển động tịnh tiến trên đường cong.** Một vật chuyển động tịnh tiến khi mọi điểm trên nó đi những đường giống hệt nhau '
                 'và thân vật không xoay. Đường đi không nhất thiết thẳng: cabin của **vòng đu quay** đi theo đường tròn nhưng luôn thẳng đứng, '
                 'đó là tịnh tiến trên quỹ đạo tròn. Xe trong bài cũng vậy: vận tốc đổi hướng liên tục, còn thân xe giữ nguyên hướng.\n\n'
                 'Xe 2 bánh muốn đổi hướng đi thì phải quay thân xe. Xe mecanum đổi hướng đi bằng cách đổi tỉ lệ tốc độ 4 bánh: '
                 'hợp lực của 4 bánh đổi hướng, nhưng mômen (tác dụng làm quay) của chúng quanh tâm xe vẫn cân bằng nên thân không quay. '
                 'Con quay đo góc lệch nhỏ và chỉnh lại.\n\n'
                 'Vòng lặp giúp viết gọn: mỗi lần lặp đi một đoạn thẳng rồi **giảm biến hướng** đi một lượng bằng nhau. '
                 'Giảm 90° mỗi lần (4 đoạn) thì đường đi là hình vuông đứng trên một đỉnh, giảm 45° (8 đoạn) thì là bát giác, gần tròn hơn. '
                 'Tổng các lần đổi hướng luôn là 360°.\n\n'
                 'Nói với học sinh: hãy nhìn cabin đu quay, nó đi một vòng tròn lớn mà người ngồi trong cabin không bao giờ bị lộn ngược.'),
    'mucTieu': [
        {'loai': 'quaCacVung', 'vung': ['E', 'N', 'W'], 'theoThuTu': True},
        {'loai': 'dungTrongVung', 'vung': 'S', 'moTa': 'Về lại mốc Nam'},
    ],
    'sao': [
        {'moTa': 'Qua mốc Đông, Bắc, Tây theo thứ tự và về lại mốc Nam'},
        {'moTa': 'Ống kính luôn hướng lên (thân xe lệch tối đa 10°), không chạm sân khấu',
         'dieuKien': [{'loai': 'giuHuong', 'goc': 0, 'saiSo': 10}, {'loai': 'khongChamTuong', 'moTa': 'Không chạm sân khấu'}]},
        {'moTa': 'Dùng vòng lặp và biến hướng, tối đa 6 khối lệnh',
         'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['controls_repeat_ext', 'controls_repeat']},
                      {'loai': 'dungKhoi', 'khoi': 'math_change', 'tenKhoi': '"thay đổi biến … một lượng …"', 'tenKhoiEn': '"change variable … by …"'},
                      {'loai': 'soKhoiToiDa', 'khoi': 6}]},
    ],
    'goiY': [
        ('Từ mốc Nam tới mốc Đông là đi chéo lên bên phải: hướng 45°. Từ Đông tới Bắc là chéo lên bên trái: hướng -45°. '
         'Mỗi đoạn dài khoảng 85 cm (đường chéo của hình vuông cạnh 60 cm).'),
        {'noiDung': ('Bốn hướng lần lượt là 45, -45, -135, -225. Mỗi lần hướng **giảm 90**. '
                     'Tạo biến "hướng" (nhóm Biến), đặt bằng 45, rồi lặp 4 lần: đi theo hướng (biến hướng) 85 cm, thay đổi biến hướng một lượng -90.'),
         'moSauLanThu': 1},
        {'noiDung': ('Đi bát giác cho tròn hơn: đặt hướng = 67,5; lặp 8 lần: **đi theo hướng** (hướng) được '
                     + ('%.1f' % CANH8).replace('.', ',') + ' cm, **thay đổi** hướng một lượng -45.'),
         'moSauLanThu': 2},
    ],
    'thoiGianToiDa': 90,
})
luu('code-mau', '03-vong-quanh-san-khau', {
    'bai': CHANG + '/03-vong-quanh-san-khau',
    'tenXe': TEN_XE, 'giaiThichXe': GIAI_THICH_XE, 'xe': XE,
    'chuongTrinh': [['datBien', 'hướng', 67.5],
                    ['lap', 8, [['huong', ['bien', 'hướng'], round(CANH8, 1)], ['tangBien', 'hướng', -45]]]],
    'giaiThichCode': ('Đi một hình bát giác quanh sân khấu: 8 đoạn bằng nhau, sau mỗi đoạn hướng đi giảm 45° (quay ngược chiều kim đồng hồ). '
                      'Thân xe không quay, chỉ hướng đi đổi.'),
    'sao': 3,
})
print('Đã sinh 3 bài và 3 code mẫu trong', CHANG)
