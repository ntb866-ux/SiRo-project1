# Sinh 4 bài mùa 2020 của chặng 11 "Luyện đề WRO": đẩy cây đổ khỏi phố, giao hàng cứu trợ (Elementary, sau cơn bão);
# đọc mã phố dọn tuyết và rải sỏi, kéo xe mắc kẹt (Junior, sau trận bão tuyết).
# Chạy: python3 scripts/san/tao-bai-wro-2020.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2020.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, os, random

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, tron, net, chu, tru, tam = W.Ve, W.vung, W.hop, W.san_phang, W.tron, W.net, W.chu, W.tru, W.tam


def ba_muc(mot, hai, ba):
    """Ba mức gợi ý, xem docs/huong-dan-them-bai.md mục 3b."""
    return [mot, {'noiDung': hai, 'moSauLanThu': 2}, {'noiDung': ba, 'moSauLanThu': 4}]


BIEN, GIO, HA, CAN_LAP, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.khoi_toi_da
NAM = 2020
CAN_BIEN = W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable')
CAY = 'Kenny.nl - Nature/'
CO, CO_DAM, NHUA, VIA_HE = (150, 190, 120), (142, 182, 112), (74, 78, 86), (196, 198, 202)


def nen_co(rong, dai):
    v = Ve(rong, dai, CO)
    for i in range(-int(rong // 20), int(rong // 20) + 1):
        if i % 2:
            v.hop(i * 10, 0, 10, dai, CO_DAM)
    return v


# ---------- Elementary 1. Cây đổ chắn phố: tìm trọng tâm của thân cây ----------
def cay_do():
    san = 'wro-2020-cay-do'
    YD, U = -36, 6                                  # làn xe trên vỉa hè; laze ở trước trục bánh 6 cm
    v = nen_co(210, 140)
    v.hop(0, 0, 210, 30, NHUA)
    for i in range(-10, 11):
        v.hop(i * 10, 0, 5, 1, (236, 236, 236))
    v.hop(0, YD, 210, 28, VIA_HE)
    for i in range(-10, 11):
        v.hop(i * 10 + 5, YD, 0.4, 28, (176, 178, 184))
    v.hop(0, 34, 190, 34, (188, 206, 128))
    v.hop(0, 34, 187, 31, (170, 200, 116))
    san_phang(san, 'Phố chính sau bão', 'Phố rải nhựa nằm ngang giữa sân, vỉa hè lát đá ở phía dưới, bãi cỏ trống ở phía trên để gom cây đổ. Sân 210 cm × 140 cm có tường.', v.im, 0.2)
    dung = [W.mo_hinh(CAY + t, x, y, 25, 15, g) for t, x, y, g in (('tree_oak.glb', -88, 60, 0), ('tree_default.glb', -30, 61, 40), ('tree_fat.glb', 30, 61, 80), ('tree_oak.glb', 88, 60, 20))]

    def cay(x, dai):
        return [dict(hop(x, 0, dai, 6, 7, '#7B5136', {'mass': 60, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.4}), ten='cây đổ', tenEn='fallen tree')]
    ct = [['toc', 40], ['chay'], ['cho', ['<', ['kc'], 45]], ['datBien', 'đầu', ['vongBanh', 'TRAI']], ['cho', ['>', ['kc'], 45]], ['datBien', 'cuối', ['vongBanh', 'TRAI']], ['dung'],
          ['lui', ['-', ['*', 20, ['-', ['vongBanh', 'TRAI'], ['/', ['+', BIEN('đầu'), BIEN('cuối')], 2]]], U]], ['trai', 90], ['di', 54], ['lui', 54]]
    W.luu_wro(NAM, 'e', 1, 'day-cay-do', san, {
        'tieuDe': 'Đẩy cây đổ khỏi phố', 'tieuDeEn': 'Clear the fallen tree', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': -78, 'y': YD, 'goc': 90}, 'vatThe': dung, 'bienThe': [{'vatThe': cay(*c)} for c in ((-8, 26), (36, 38), (12, 32), (44, 24))],
        'vung': {'bai': vung(0, 34, 190, 34, ten='bãi cỏ', tenEn='meadow', an=True), 'viaHe': vung(0, YD, 210, 18, ten='vỉa hè', tenEn='pavement', an=True)},
        'hienTiaDo': True, 'soDo': ['khoangCach', 'vongTrai', 'thoiGian'],
        'deBai': 'Cơn bão vừa qua làm một **thân cây đổ** nằm chắn giữa phố, xe cứu thương không đi được. Hãy đẩy thân cây sang **bãi cỏ** ở bên kia phố rồi lùi về **vỉa hè**.\n\n'
                 'Mỗi lần bấm Chạy, cây nằm ở **chỗ khác** và **dài ngắn khác nhau**, từ 24 đến 38 cm. Đẩy vào gần một đầu thì cây chỉ xoay đi mà không qua được phố. Phải đẩy vào **giữa thân cây**.\n\n'
                 '**Cảm biến laze** gắn bên **trái** xe, nhìn sang phố. Nó nằm phía trước trục hai bánh **6 cm**. Chỗ trống thì số đo lớn hơn **45 cm**, ngang thân cây thì số đo khoảng **28 cm**.\n\n'
                 '**Số đo**: xe chạy dọc vỉa hè, cách giữa phố **36 cm**. Mũi xe ở trước trục bánh **13 cm**. Bánh xe quay một vòng thì xe đi **20 cm**, và xe luôn đếm được bánh đã lăn bao nhiêu vòng. Đừng đụng vào bốn cây còn đứng.',
        'nguyenLi': '**Vì sao phải đẩy vào giữa?** Thân cây đều từ đầu tới cuối nên **trọng tâm** nằm ở chính giữa. Lực đẩy có đường tác dụng đi qua trọng tâm thì vật chỉ **tịnh tiến**. Đẩy lệch thì lực tạo ra **mô-men** quanh trọng tâm: mô-men = lực × khoảng cách từ trọng tâm tới đường tác dụng của lực. Có mô-men thì cây quay và trượt khỏi mũi xe.\n\n'
                    '**Tìm điểm giữa mà không biết chiều dài.** Đi dọc theo một vật, bạn biết lúc nào mình tới đầu này và lúc nào qua khỏi đầu kia. Điểm giữa cách đều hai vị trí đó, tức là **trung bình cộng** của chúng.\n\n'
                    '**Mắt đo và chỗ quay không trùng nhau.** Laze ở trước trục bánh, còn xe quay quanh điểm giữa hai bánh. Lúc laze ngang giữa cây thì trục bánh chưa ngang giữa cây.\n\n'
                    'Nói với học sinh: đặt cây thước trên bàn rồi lấy một ngón tay đẩy. Đẩy ở giữa thì thước đi thẳng, đẩy ở một đầu thì thước xoay.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 4, 'vung': 'bai', 'moTa': 'Thân cây nằm trên bãi cỏ'}],
        'sao': [
            {'moTa': 'Đẩy thân cây sang bãi cỏ'},
            {'moTa': 'Xe lùi về vỉa hè, không đụng cây đứng', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'viaHe'}, W.KHONG_CHAM]},
            {'moTa': 'Dùng biến để tìm điểm giữa, tối đa 12 khối', 'dieuKien': [CAN_BIEN, khoi_toi_da(12)]},
        ],
        'goiY': ba_muc('Cho xe chạy dọc vỉa hè và nhìn số đo của laze. Số đo đổi thế nào khi xe tới đầu cây, rồi khi qua khỏi cây?',
                       'Bịt mắt, lấy tay men theo cạnh bàn để tìm giữa bàn. Bạn cần để ý **hai lúc** nào? Robot có một con số tăng dần khi bánh lăn. Ở hai lúc đó, nó nên làm gì với con số ấy?',
                       'Xe đi quá xa hoặc quá gần? Con số đếm được là số **vòng**, còn khối đi thì tính bằng **xentimét**. Cây xoay đi thay vì trượt thẳng thì xe đẩy lệch giữa. Lệch cùng một đoạn ở mọi lượt chạy thì nhớ lại: laze có nằm ngay chỗ xe quay không?'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe dọn cây có laze bên trái', 'giaiThichXe': 'Laze gắn ở giá bên trái, nhìn vuông góc với đường chạy nên thấy rõ hai đầu thân cây. Mũi xe phẳng để đẩy. Con quay giữ xe chạy thẳng và quay đúng 90°.',
        'xe': {'sa': [{'gia': 'trai', 'loai': 'laze', 'u': U, 'goc': 0, 'cao': 5}], 'duoi': [], 'gam': [], 'tren': [W.XE_GYRO], 'son': {'khung': '#ef6c00'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Xe chạy ngang qua thân cây và ghi số vòng bánh ở hai đầu cây. Trung bình cộng của hai số là điểm giữa. Xe lùi về đúng điểm đó, quay trái, đẩy cây qua phố rồi lùi về.',
        'sao': 3,
    })


# ---------- Elementary 2. Giao hàng cứu trợ: mỗi khu hai chỗ, chừa máy phát điện ----------
def cuu_tro():
    san = 'wro-2020-cuu-tro'
    COT, YH, B = [-60, -20, 20, 60], 50, 20         # cột hàng; hàng trên và hàng dưới cách lối giữa 50 cm; hai chỗ trong khu cách nhau 20 cm
    KHU = [(-60, 'bệnh viện', 'hospital', 'RED', '#DC2626'), (-10, 'trường học', 'school', 'BLUE', '#2563EB'), (40, 'khu nhà ở', 'homes', 'YELLOW', '#FACC15')]
    v = nen_co(200, 160)
    v.hop(0, YH + 4, 200, 52, (44, 44, 50))        # nền tối để cảm biến màu nhìn xa không bị nhạt màu
    v.hop(0, 0, 200, 28, NHUA)
    for i in range(-10, 11):
        v.hop(i * 10, 0, 5, 0.9, (236, 236, 236))
    for c in COT:
        v.hop(c, YH, 11, 11, (74, 74, 82))
    for x, _, _, _, hexa in KHU:
        rgb = tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))
        v.hop(x + B / 2, -YH, 42, 24, rgb)
        v.hop(x + B / 2, -YH, 39, 21, (240, 241, 244))
        v.hop(x + B / 2, -YH, 0.6, 21, rgb)
        v.hop(x + B / 2, -YH + 24, 11, 5, rgb)
    # biểu tượng ba khu: chữ thập, quyển vở, mái nhà
    y = -YH - 17.5
    v.hop(-50, y, 9, 3, (220, 38, 38)); v.hop(-50, y, 3, 9, (220, 38, 38))
    v.hop(-2.7, y, 5, 7, (37, 99, 235)); v.hop(2.7, y, 5, 7, (37, 99, 235))
    v.hop(50, y - 1.5, 8, 5, (202, 138, 4)); v.d.polygon([v.p(44.5, y + 1), v.p(55.5, y + 1), v.p(50, y + 5)], fill=(161, 98, 7))
    san_phang(san, 'Kho cứu trợ và ba khu nhà', 'Hàng trên là kho hàng cứu trợ với bốn chỗ để hàng cách nhau 40 cm. Hàng dưới có ba khu: bệnh viện (viền đỏ), trường học (viền xanh dương), khu nhà ở (viền vàng), mỗi khu hai chỗ cách nhau 20 cm. Con phố ở giữa. Sân 200 cm × 160 cm có tường.', v.im, 0.2)
    HANG = {'R': (0, 'thùng thuốc', 'medicine box'), 'B': (1, 'bình nước', 'water tank'), 'Y': (2, 'pin dự trữ', 'spare battery')}

    def ban(kieu):
        """kieu: 4 chữ, hàng ở bốn cột từ trái sang; G là máy phát điện. Máy phát luôn là vật số 0."""
        g = kieu.index('G')
        vat = [dict(hop(COT[g], YH, 5, 5, 3.8, '#16C016', {'mass': 100, 'friction': 0.8, 'restitution': 0}), ten='máy phát điện', tenEn='generator')]
        diem = []
        for c, k in zip(COT, kieu):
            if k != 'G':
                i, ten, en = HANG[k]
                diem.append({'vatThe': len(vat), 'vung': 'khu%d' % (i + 1), 'diem': 20})
                vat.append(tru(c, YH, 4.6, 3.6, KHU[i][4], W.KEO_DUOC, (ten, en)))
        return {'vatThe': vat, 'diemSo': diem}
    vg = {'khu%d' % (i + 1): vung(x + B / 2, -YH, 39, 21, ten=t, tenEn=e, an=True) for i, (x, t, e, _, _) in enumerate(KHU)}
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba món hàng đúng khu (60 điểm)'}, {'loai': 'vatTheConNguyen', 'vatThe': 0}]
    TEN = ['bệnh viện', 'trường học', 'nhà ở']
    ct = [GIO, ['toc', 70], ['datBien', 'x', COT[0]], ['datBien', 'cột', COT[0]]] + [['datBien', t, k[0]] for t, k in zip(TEN, KHU)]
    ct += [['lap', 4, [['goi', 'tới', BIEN('cột')], ['di', 24], ['datBien', 'đích', 999]] +
            [['neu', ['mau', 'GIUA', k[3]], [['datBien', 'đích', BIEN(t)], ['tangBien', t, B]]] for t, k in zip(TEN, KHU)] +
            [['neu', ['<', BIEN('đích'), 999], [['di', 9], HA, ['lui', 33], ['goi', 'tới', BIEN('đích')], ['phai', 180], ['di', 33], GIO, ['lui', 33], ['phai', 180]], [['lui', 24]]],
             ['tangBien', 'cột', 40]]],
           ['dinhNghia', 'tới', [['phai', 90], ['di', ['-', BIEN('n'), BIEN('x')]], ['trai', 90], ['datBien', 'x', BIEN('n')]], ['n']]]
    W.luu_wro(NAM, 'e', 2, 'giao-hang-cuu-tro', san, {
        'tieuDe': 'Giao hàng cứu trợ', 'tieuDeEn': 'Deliver emergency supplies', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': [ban(b) for b in ('RGBR', 'YYGB', 'GBRY', 'BRBG')], 'vung': vg,
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Sau cơn bão, ba khu trong làng cần hàng gấp. Trong kho có **ba món hàng** và một **máy phát điện** hỏng. Hãy giao mỗi món tới đúng khu, mỗi món **20 điểm**:\n\n'
                 '**Đỏ** là thùng thuốc, giao cho **bệnh viện**. **Xanh dương** là bình nước, giao cho **trường học**. **Vàng** là pin dự trữ, giao cho **khu nhà ở**. **Xanh lá** là máy phát điện, **để yên tại chỗ**.\n\n'
                 'Mỗi lần bấm Chạy, hàng trong kho lại khác, và có khi **hai món cùng loại**. Mỗi khu có **hai chỗ**, chỗ thứ hai ở bên phải chỗ thứ nhất **20 cm**.\n\n'
                 '**Số đo** theo trục ngang, gốc 0 ở giữa sân: bốn cột hàng ở **−60, −20, 20, 60**. Chỗ thứ nhất của bệnh viện ở **−60**, của trường học ở **−10**, của khu nhà ở ở **40**. Xe đứng ở giữa phố, vị trí **−60**. Kho và các khu đều cách giữa phố **50 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Từ giữa phố, đi về phía món hàng **24 cm** thì **cảm biến màu** thấy rõ món hàng, đi thêm **9 cm** thì món hàng nằm gọn trong lồng. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Vị trí là tọa độ.** Lối giữa phố giống một **trục số**. Đi từ tọa độ x tới tọa độ n thì độ dời là **n − x**: dương là sang phải, âm là sang trái. Nhờ vậy chỉ cần một cách đi cho mọi chỗ.\n\n'
                    '**Nhớ chỗ trống kế tiếp.** Mỗi khu đầy lên theo nhịp riêng nên phải nhớ riêng từng khu, và cập nhật sau mỗi lần giao. Kho hàng thật cũng quản lí ngăn chứa như vậy.\n\n'
                    '**Giá trị báo hiệu.** Có một món không thuộc khu nào. Lập trình viên hay dùng một giá trị không thể có thật để đánh dấu "chưa có nơi đến", rồi kiểm tra lại dấu đó trước khi hành động.\n\n'
                    '**Màu và ánh sáng.** Vật đỏ phản xạ ánh sáng đỏ và hấp thụ phần còn lại. Cảm biến đo ba phần đỏ, lục, lam dội về rồi so để gọi tên màu.\n\n'
                    'Nói với học sinh: bạn xếp vở lên kệ của ba lớp. Đặt xong một quyển thì dán mũi tên sang ô kế bên, quyển sau cứ theo mũi tên mà đặt.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Giao đúng ít nhất hai món (40 điểm)'}],
        'sao': [
            {'moTa': 'Giao đúng ít nhất hai món hàng'},
            {'moTa': 'Giao đúng cả ba món, máy phát điện còn nguyên chỗ', 'dieuKien': du},
            {'moTa': 'Như sao 2, có vòng lặp và khối tự tạo, trong 210 giây', 'dieuKien': du + [CAN_LAP, W.CAN_KHOI_RIENG, {'loai': 'thoiGianDuoi', 'giay': 210}]},
        ],
        'goiY': ba_muc('Chỉ giao **một món** trước. Xe đứng ở vị trí −60. Kho nằm phía nào, khu nhà nằm phía nào của phố? Nhìn màu xong, xe biết món này của khu nào. Khu đó ở vị trí mấy, bên trái hay bên phải chỗ xe đang đứng?',
                       'Dán lên cửa mỗi khu một mẩu giấy ghi "chỗ trống kế tiếp ở …". Giao xong một món thì mẩu giấy nào phải sửa? Còn máy phát điện không thuộc khu nào thì làm sao xe biết là phải bỏ qua?',
                       'Món hàng không đi theo xe? Xem lồng ở đâu lúc xe tiến vào, và quãng đi có tính chỗ lồng ở trước trục bánh không. Món thứ hai cùng loại đè lên món thứ nhất thì mẩu giấy của khu đó chưa được sửa. Đi lệch hẳn sau vài món thì xem xe có ghi lại mình đang đứng ở đâu không.'),
        'thoiGianToiDa': 260,
    }, {
        'tenXe': 'Xe giao hàng: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa trên mũi nhìn chúc xuống nên thấy món hàng trước khi lồng trùm lên.',
        'xe': W.xe_long('#c62828', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "x" là chỗ xe đang đứng, "cột" là món đang xét. Mỗi khu có một biến giữ tọa độ chỗ trống kế tiếp. Biến "đích" bằng 999 nghĩa là không giao món này.',
        'sao': 3,
    })


# ---------- Junior 1. Đọc mã nhị phân: dọn tuyết hay rải sỏi ----------
PHO = [-60, -20, 20, 60]


def ma_pho():
    san = 'wro-2020-ma-pho'
    YD, Y0, DOAN = -50, -24, 22                     # làn xe, đầu phố, chiều dài một đoạn phố
    v = Ve(230, 150, (222, 230, 238))
    rd = random.Random(5)
    for _ in range(260):
        tron(v, rd.uniform(-113, 113), rd.uniform(-73, 73), rd.uniform(0.5, 1.6), (236, 241, 246))
    v.hop(0, YD, 230, 26, (92, 98, 110))
    v.hop(0, 56, 160, 30, (190, 60, 60))
    v.hop(0, 56, 157, 27, (244, 247, 250))
    for x in PHO:
        for i, m in enumerate(((104, 124, 150), (88, 106, 130), (72, 90, 114))):
            v.hop(x, Y0 + (i + 0.5) * DOAN, 24, DOAN, m)
            chu(v, x + 9.3, Y0 + (i + 0.5) * DOAN, str(i + 1), (214, 224, 236), 5)
        v.hop(x, -30.5, 24, 13, (92, 98, 110))
        for dx in (-17.5, -7.5):
            v.hop(x + dx, YD, 9.4, 9.4, (250, 204, 60))
            v.hop(x + dx, YD, 8.4, 8.4, (20, 20, 22))
    san_phang(san, 'Bốn con phố sau bão tuyết', 'Bốn con phố dọc cách nhau 40 cm, mỗi phố có ba đoạn dài 22 cm đánh số 1, 2, 3 từ dưới lên. Kho tuyết viền đỏ ở cuối phố. Làn xe ở phía dưới, trước mỗi phố có hai ô gạch mã. Sân 230 cm × 150 cm có tường.', v.im, 0.2)
    rao = [dict(hop(x, 9, 2, 40, 4, m, {'mass': 60, 'friction': 0.8, 'restitution': 0}), ten='rào ' + str(i + 1), tenEn='barrier ' + str(i + 1)) for i, (x, m) in enumerate(((-40, '#DC2626'), (0, '#FACC15'), (40, '#DC2626')))]

    def ban(ma, hat):
        r, vat, diem = random.Random(hat), [], []
        for p, (x, m) in enumerate(zip(PHO, ma)):
            so = lambda: len(rao) + len(vat)
            if m == 0:                              # tuyết: 5 cục rải khắp ba đoạn phố
                diem.append({'vatThe': list(range(so(), so() + 5)), 'vung': 'kho', 'diem': 2})
                for i in range(5):
                    vat.append(dict(hop(round(x + r.uniform(-1.2, 1.2), 1), -20 + i * 12, 3, 3, 2.6, '#FFFFFF', {'mass': 8, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.6}),
                                    castShadows=False, receiveShadows=False, ten='cục tuyết', tenEn='snow lump'))
            else:                                   # sỏi: 2 hộp ở đầu phố
                diem.append({'vatThe': [so(), so() + 1], 'vung': 'p%dd%d' % (p + 1, m), 'diem': 5})
                for dx in (-2.3, 2.3):
                    vat.append(dict(hop(x + dx, -31, 3.6, 3.6, 3, '#64748B' if m != 2 else '#1D4ED8', {'mass': 16, 'friction': 0.6, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.6}),
                                    castShadows=False, receiveShadows=False, ten='hộp sỏi', tenEn='box of gravel'))
        for x, m in zip(PHO, ma):
            for dx, bit in ((-17.5, m // 2), (-7.5, m % 2)):
                if bit:
                    vat.append(tam(x + dx, YD, 8.4, 8.4, '#FFFFFF'))
        return {'vatThe': vat, 'diemSo': diem}
    vg = {'kho': vung(0, 56, 157, 31, ten='kho tuyết', tenEn='snow depot', an=True)}
    for p, x in enumerate(PHO):
        for d in range(3):
            vg['p%dd%d' % (p + 1, d + 1)] = vung(x, Y0 + (d + 0.5) * DOAN, 24, DOAN, ten='phố %d đoạn %d' % (p + 1, d + 1), tenEn='street %d section %d' % (p + 1, d + 1), an=True)
    M = BIEN('mã')
    ct = [['toc', 60], ['lap', 4, [['datBien', 'mã', 0],
          ['lap', 2, [['di', 10], ['datBien', 'mã', ['*', 2, M]], ['neu', ['>', ['sang', 'GIUA'], 50], [['tangBien', 'mã', 1]]]]], ['di', 20],
          ['neu', ['=', M, 0], [['datBien', 'mã', 4]]], ['trai', 90], ['di', ['*', DOAN, M]], ['lui', ['*', DOAN, M]], ['phai', 90]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Xong cả bốn phố (40 điểm)'}]
    W.luu_wro(NAM, 'j', 1, 'doc-ma-don-tuyet', san, {
        'tieuDe': 'Đọc mã phố, dọn tuyết và rải sỏi', 'tieuDeEn': 'Read the code, clear or grit the street', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': PHO[0] - 40, 'y': YD, 'goc': 90}, 'vatThe': rao, 'bienThe': [ban(m, h) for m, h in (((0, 2, 1, 0), 3), ((3, 0, 0, 1), 8), ((1, 3, 2, 0), 12), ((2, 0, 3, 1), 21))], 'vung': vg,
        'hienTiaDo': False, 'soDo': ['doSangGiua', 'quangDuong', 'thoiGian'],
        'deBai': 'Bão tuyết vừa đi qua. Trước mỗi con phố có **hai ô gạch mã**. Ô **đen** là **0**, ô **trắng** là **1**. Đọc theo chiều xe chạy, hai ô ghép thành một **số nhị phân** có hai chữ số:\n\n'
                 '**00** (số 0): phố có tuyết, đẩy hết tuyết lên **kho tuyết** viền đỏ ở cuối phố. **01, 10, 11** (số 1, 2, 3): phố trơn, đẩy **hai hộp sỏi** ở đầu phố tới đúng **đoạn 1, 2 hoặc 3**.\n\n'
                 'Mỗi phố làm xong được **10 điểm**. Mã đổi sau mỗi lần bấm Chạy. Đừng làm xê dịch ba **thanh rào** giữa các phố.\n\n'
                 '**Số đo**: hai phố cạnh nhau cách **40 cm**. Xe đứng trước phố đầu tiên **40 cm**. Đi **10 cm** thì cảm biến màu dưới mũi nằm trên ô thứ nhất, thêm **10 cm** là ô thứ hai, thêm **20 cm** là ngay trước phố.\n\n'
                 'Mỗi đoạn phố dài **22 cm**. Từ làn xe đẩy lên **22 cm** thì hộp sỏi vào giữa đoạn 1. Đẩy lên **88 cm** thì tuyết vào kho. Xe đi vào phố tới đâu thì mũi xe đẩy vật phía trước tới đó.',
        'nguyenLi': '**Số nhị phân** chỉ có hai chữ số 0 và 1, hợp với những thứ có hai trạng thái như đen và trắng. Chữ số bên trái có giá trị gấp đôi chữ số bên phải: 10 trong hệ nhị phân là 1 × 2 + 0 = **2**.\n\n'
                    '**Đọc từng chữ số.** Đọc thêm một chữ số thì phần đã đọc dịch sang trái một hàng. Trong hệ thập phân, đọc 3 rồi đọc 5 thì số 3 thành 30, được 35. Trong hệ nhị phân, mỗi hàng chỉ gấp **đôi** hàng bên phải.\n\n'
                    '**Từ số thành quãng đường.** Các đoạn phố dài bằng nhau, nên quãng đẩy **tỉ lệ thuận** với số của đoạn. Kho tuyết nằm ngay sau đoạn cuối cùng. Nếu đánh số tiếp thì nó là đoạn mấy?\n\n'
                    '**Vì sao rải sỏi?** Băng có hệ số ma sát rất nhỏ nên bánh xe dễ trượt. Hạt sỏi cứng và nhám, ấn xuống mặt băng làm tăng **ma sát**, nhờ đó lốp bám được. Ô trắng và ô đen phân biệt được vì ô trắng phản xạ nhiều ánh sáng hơn.\n\n'
                    'Nói với học sinh: hai bàn tay, tay trái đáng 2 điểm, tay phải đáng 1 điểm. Giơ hay không giơ từng tay thì báo được bốn số: 0, 1, 2, 3.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Được ít nhất 20 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 20 điểm'},
            {'moTa': 'Xong cả bốn phố, ba thanh rào còn nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}]},
            {'moTa': 'Xong cả bốn phố, có vòng lặp và biến, tối đa 17 khối', 'dieuKien': du + [CAN_LAP, CAN_BIEN, khoi_toi_da(17)]},
        ],
        'goiY': ba_muc('Bắt đầu bằng phố đầu tiên. Đọc lại phần Số đo và vẽ ra giấy: xe, ô thứ nhất, ô thứ hai, chỗ rẽ vào phố. Hai ô có mấy cách ghép đen trắng, mỗi cách thì xe phải làm gì ở phố đó?',
                       'Đọc xong ô thứ nhất, robot phải giữ lại điều gì để lúc đọc ô thứ hai vẫn ghép được thành một số? Có con số rồi, quãng đường đẩy liên quan với nó thế nào? Nhìn lại bảng trên giấy của bạn.',
                       'Phố đầu còn sai? Xem lúc hỏi màu, cảm biến có nằm trên ô không. Phố có mã **00** không được điểm thì xem quãng tính ra có hợp với chỗ của kho tuyết không. Phố đầu đúng mà phố sau đẩy quá xa thì xem con số của phố trước đã được xoá chưa.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe ủi tuyết có cảm biến màu dưới mũi', 'giaiThichXe': 'Mũi xe phẳng để đẩy tuyết và sỏi. Cảm biến màu dưới mũi nhìn xuống đọc hai ô gạch mã. Con quay giữ xe đi thẳng và quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [{'loai': 'mau', 'x': 0}], 'gam': [], 'tren': [W.XE_GYRO], 'son': {'khung': '#1565c0'}}, 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp trong đọc hai ô gạch thành số từ 0 đến 3. Mã 0 đổi thành 4 vì kho tuyết ở sau đoạn 3. Quãng đẩy luôn là 22 × mã.',
        'sao': 3,
    })


# ---------- Junior 2. Kéo xe mắc kẹt trong tuyết: đi bao nhiêu bước thì về bấy nhiêu ----------
def keo_xe():
    san = 'wro-2020-xe-mac-ket'
    XP, YD, B = [-60, -20, 20], -26, 20               # ba phố, làn xe, một bước
    YB = YD - 33                                    # bãi đỗ
    CHO = [YD + 26 + B * k for k in (1, 2, 3)]
    v = Ve(200, 160, (222, 230, 238))
    rd = random.Random(9)
    for _ in range(240):
        tron(v, rd.uniform(-98, 98), rd.uniform(-78, 78), rd.uniform(0.5, 1.6), (236, 241, 246))
    v.hop(0, YD, 200, 28, (92, 98, 110))
    for x in XP:
        v.hop(x, 25, 26, 86, (44, 46, 52))
        for y in CHO:
            for s in (-1, 1):
                v.hop(x + s * 11, y, 3, 1, (120, 126, 136))
        v.hop(x, YB, 20, 22, (30, 100, 200))
        v.hop(x, YB, 17.6, 19.6, (120, 166, 226))
        chu(v, x, YB - 1, 'P', (30, 84, 170), 9)
    san_phang(san, 'Ba con phố và bãi đỗ xe', 'Ba con phố dọc cách nhau 40 cm, mỗi phố có ba chỗ xe có thể mắc kẹt, cách nhau 20 cm. Làn xe ở giữa, ba ô đỗ xe chữ P ở phía dưới, thẳng hàng với ba phố. Sân 200 cm × 160 cm có tường.', v.im, 0.2)
    thong = [W.mo_hinh('Kenny.nl - Holiday/treePineSnow.glb', x, y, 24, 15, g) for x, y, g in ((-40, 26, 0), (-40, 58, 40), (0, 26, 70), (0, 58, 20), (44, 30, 10), (72, 52, 50))]
    xe = lambda k: [dict(hop(x, CHO[i], 4.6, 5, 3.4, '#DC2626', W.KEO_DUOC), ten='xe ở phố %d' % (n + 1), tenEn='car in street %d' % (n + 1)) for n, (x, i) in enumerate(zip(XP, k))]
    D = BIEN('bước')
    ct = [GIO, ['toc', 60], ['lap', 3, [['datBien', 'bước', 0], ['lapDen', ['mau', 'GIUA', 'RED'], [['di', B], ['tangBien', 'bước', 1]]],
          ['di', 9], HA, ['lui', ['+', 9, ['*', B, D]]], ['phai', 180], ['di', 16], GIO, ['lui', 16], ['trai', 90], ['di', 40], ['trai', 90]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba xe nằm trong ô đỗ (60 điểm)'}]
    W.luu_wro(NAM, 'j', 2, 'keo-xe-mac-ket', san, {
        'tieuDe': 'Kéo xe mắc kẹt trong tuyết', 'tieuDeEn': 'Tow the cars stuck in the snow', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XP[0], 'y': YD, 'goc': 0}, 'vatThe': thong, 'bienThe': [{'vatThe': xe(k)} for k in ((1, 2, 0), (0, 1, 2), (2, 0, 1), (2, 2, 0))],
        'vung': {'o%d' % (i + 1): vung(x, YB, 18, 20, ten='ô đỗ %d' % (i + 1), tenEn='parking space %d' % (i + 1), an=True) for i, x in enumerate(XP)},
        'diemSo': [{'vatThe': 6 + i, 'vung': 'o%d' % (i + 1), 'diem': 20} for i in range(3)],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'quangDuong', 'thoiGian'],
        'deBai': 'Tuyết rơi dày làm **ba chiếc xe đỏ** mắc kẹt, mỗi phố một chiếc. Hãy kéo từng chiếc về **ô đỗ xe chữ P** thẳng hàng với phố đó. Mỗi xe vào đúng ô được **20 điểm**.\n\n'
                 'Mỗi phố có **ba chỗ** xe có thể mắc kẹt, cách nhau **20 cm**. Mỗi lần bấm Chạy, xe lại kẹt ở chỗ khác. Robot phải tự đi tìm rồi nhớ đường về.\n\n'
                 '**Số đo**: robot đứng trước phố 1, hai phố cạnh nhau cách **40 cm**. Mỗi lần robot tiến một bước **20 cm** thì **cảm biến màu** nhìn rõ chỗ kẹt kế tiếp. Thấy màu đỏ thì đi thêm **9 cm** là xe nằm gọn trong lồng. Ô đỗ cách làn xe **33 cm** về phía sau.\n\n'
                 'Robot có **cánh tay mang lồng**, động cơ cổng **C**: **80** là giơ lên, **0** là hạ xuống. Tâm lồng ở trước trục bánh **17 cm**. Đừng đụng vào các cây thông. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Đi bao nhiêu thì về bấy nhiêu.** Robot không biết trước xe ở đâu, nên không thể viết sẵn quãng đường. Tiến rồi lùi cùng một quãng thì **độ dời** bằng 0, tức là robot về đúng làn xe, dù **quãng đường** đã đi dài hay ngắn. Muốn vậy nó phải nhớ mình đã tiến bao xa.\n\n'
                    '**Lúc nào thì thôi?** Có việc biết trước số lần, như leo ba tầng. Có việc phải làm tới khi gặp một dấu hiệu, như đi tới khi thấy bạn mình. Ở đây cảm biến cho biết dấu hiệu đó.\n\n'
                    '**Vì sao xe mắc kẹt?** Bánh xe đẩy mặt đường về phía sau, mặt đường đẩy lại xe về phía trước (định luật III Newton). Lực đẩy lại đó là **ma sát nghỉ**, không thể lớn hơn hệ số ma sát × lực ép. Trên tuyết hệ số này nhỏ, nên bánh quay tít mà xe đứng yên. Robot chạy trên đường đã dọn nên bám tốt và kéo được.\n\n'
                    'Nói với học sinh: bạn đi tìm bạn mình trên cầu thang tối, vừa lên vừa đếm bậc. Gặp rồi thì đếm đủ chừng đó bậc là xuống tới nơi.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Kéo được ít nhất một xe về ô đỗ (20 điểm)'}],
        'sao': [
            {'moTa': 'Kéo ít nhất một xe về ô đỗ'},
            {'moTa': 'Kéo cả ba xe về ô đỗ, không đụng cây thông', 'dieuKien': du + [W.KHONG_CHAM]},
            {'moTa': 'Kéo cả ba xe, có lặp đến khi và biến, tối đa 19 khối', 'dieuKien': du + [W.can('controls_whileUntil', 'lặp đến khi', 'repeat until'), CAN_BIEN, khoi_toi_da(19)]},
        ],
        'goiY': ba_muc('Từ trước phố, chỗ kẹt thứ ba còn quá xa để nhìn thấy màu. Xe không thấy màu đỏ thì đứng đợi có ích gì không? Nó phải làm gì trước khi nhìn lại lần nữa?',
                       'Bạn lên cầu thang tối tìm bạn mình, vừa lên vừa đếm bậc. Khi nào bạn thôi lên? Con số đếm được dùng để làm gì lúc xuống? Robot tìm xe cũng cần đúng hai điều đó.',
                       'Xe đỏ không đi theo? Xem lồng ở đâu lúc robot tiến vào. Robot không về đúng làn thì cộng lại mọi đoạn nó đã tiến vào phố, kể cả đoạn cuối cùng để lấy xe. Phố đầu đúng mà phố sau lùi quá xa thì xem số đếm của phố trước đã được xoá chưa.'),
        'thoiGianToiDa': 220,
    }, {
        'tenXe': 'Xe cứu hộ: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U để kéo xe, động cơ cổng C. Cảm biến màu nhìn xa trên mũi nhìn chúc xuống mặt đường phía trước để tìm xe đỏ.',
        'xe': W.xe_long('#f9a825', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "bước" đếm số lần đi 20 cm cho tới khi thấy xe đỏ. Lúc kéo về, robot lùi đúng 20 × bước + 9 nên luôn về lại làn xe. Ba phố dùng chung một vòng lặp.',
        'sao': 3,
    })


for f in (cay_do, cuu_tro, ma_pho, keo_xe):
    f()
