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
Ve, vung, hop, san_phang, goi_y, tron, net, chu, tru, tam = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru, W.tam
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
                 '**Cảm biến laze** gắn bên **trái** xe, trước trục bánh **6 cm**, nhìn sang phố. Chỗ trống thì số đo lớn hơn **45 cm**, ngang thân cây thì số đo khoảng **28 cm**.\n\n'
                 '**Số đo**: xe chạy dọc vỉa hè, cách giữa phố **36 cm**. Mũi xe ở trước trục bánh **13 cm**. Bánh xe quay một vòng thì xe đi **20 cm**. Đừng đụng vào bốn cây còn đứng.',
        'nguyenLi': '**Vì sao phải đẩy vào giữa?** Thân cây đều từ đầu tới cuối nên **trọng tâm** nằm ở chính giữa. Lực đẩy có đường tác dụng đi qua trọng tâm thì vật chỉ **tịnh tiến**. Đẩy lệch thì lực tạo ra **mô-men** quanh trọng tâm: mô-men = lực × khoảng cách từ trọng tâm tới đường tác dụng của lực. Có mô-men thì cây quay và trượt khỏi mũi xe.\n\n'
                    '**Tìm điểm giữa mà không biết chiều dài.** Ghi số vòng bánh lúc laze bắt đầu thấy cây (đầu) và lúc hết thấy cây (cuối). Điểm giữa là **trung bình cộng**: (đầu + cuối) : 2. Lấy số vòng bánh hiện tại trừ đi điểm giữa, nhân với 20 cm, ta được quãng đường phải lùi để laze đứng ngang giữa cây.\n\n'
                    '**Vì sao bớt 6 cm?** Laze ở trước trục bánh 6 cm, mà xe lại quay quanh điểm giữa hai bánh. Vì vậy lùi ít hơn 6 cm thì trục bánh mới ngang giữa thân cây.\n\n'
                    'Nói với học sinh: đặt cây thước trên bàn rồi lấy một ngón tay đẩy. Đẩy ở giữa thì thước đi thẳng, đẩy ở một đầu thì thước xoay.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 4, 'vung': 'bai', 'moTa': 'Thân cây nằm trên bãi cỏ'}],
        'sao': [
            {'moTa': 'Đẩy thân cây sang bãi cỏ'},
            {'moTa': 'Xe lùi về vỉa hè, không đụng cây đứng', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'viaHe'}, W.KHONG_CHAM]},
            {'moTa': 'Dùng biến để tìm điểm giữa, tối đa 12 khối', 'dieuKien': [CAN_BIEN, khoi_toi_da(12)]},
        ],
        'goiY': goi_y('Cho xe chạy dọc vỉa hè và nhìn số đo của laze. Số đo đổi thế nào khi xe tới đầu cây, rồi khi qua khỏi cây?',
                      'Chạy; chờ đến khi khoảng cách < 45 thì ghi số vòng bánh vào biến **đầu**; chờ đến khi khoảng cách > 45 thì ghi vào biến **cuối**; dừng.',
                      'Điểm giữa là (đầu + cuối) : 2 vòng. Xe đã đi quá điểm đó (số vòng hiện tại − điểm giữa) vòng, mỗi vòng 20 cm.',
                      'Lùi **20 × (số vòng bánh − (đầu + cuối) : 2) − 6**, quay trái 90, đi tới **54**, lùi **54**.'),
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
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Đi tới **24 cm** thì **cảm biến màu** thấy rõ món hàng, đi thêm **9 cm** thì món hàng nằm gọn trong lồng.',
        'nguyenLi': '**Vị trí là tọa độ.** Lối giữa phố giống một **trục số**. Đi từ tọa độ x tới tọa độ n thì độ dời là **n − x**: dương là sang phải, âm là sang trái. Nhờ vậy một khối *tới (n)* đưa xe đến bất kì chỗ nào.\n\n'
                    '**Biến nhớ chỗ trống kế tiếp.** Mỗi khu có một biến giữ tọa độ của chỗ còn trống. Giao xong một món thì cộng thêm 20. Món thứ hai cùng loại tự động vào chỗ bên cạnh, không đè lên món thứ nhất. Kho hàng thật cũng quản lí ngăn chứa như vậy.\n\n'
                    '**Giá trị báo hiệu.** Trước khi đọc màu, đặt đích = 999, một tọa độ không có trên sân. Nếu sau ba khối "nếu" mà đích vẫn là 999 thì món này không thuộc khu nào, đó là máy phát điện. Xe chỉ việc lùi ra.\n\n'
                    '**Màu và ánh sáng.** Vật đỏ phản xạ ánh sáng đỏ và hấp thụ phần còn lại. Cảm biến đo ba phần đỏ, lục, lam dội về rồi so để gọi tên màu.\n\n'
                    'Nói với học sinh: bạn xếp vở lên kệ của ba lớp. Đặt xong một quyển thì dán mũi tên sang ô kế bên, quyển sau cứ theo mũi tên mà đặt.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Giao đúng ít nhất hai món (40 điểm)'}],
        'sao': [
            {'moTa': 'Giao đúng ít nhất hai món hàng'},
            {'moTa': 'Giao đúng cả ba món, máy phát điện còn nguyên chỗ', 'dieuKien': du},
            {'moTa': 'Như sao 2, có vòng lặp và khối tự tạo, trong 210 giây', 'dieuKien': du + [CAN_LAP, W.CAN_KHOI_RIENG, {'loai': 'thoiGianDuoi', 'giay': 210}]},
        ],
        'goiY': goi_y('Với mỗi món hàng, xe phải trả lời hai câu hỏi: món này của khu nào, và khu đó còn trống chỗ nào?',
                      'Khối **tới (n)**: quay phải 90, đi tới **n − x**, quay trái 90, đặt x = n. Lấy hàng: đi 24, đọc màu, đi 9, hạ lồng, lùi 33.',
                      'Ba biến **bệnh viện** = −60, **trường học** = −10, **nhà ở** = 40. Thấy màu đỏ thì đặt đích = bệnh viện rồi tăng bệnh viện thêm 20. Hai màu kia cũng vậy.',
                      'Đặt đích = 999 trước khi đọc màu. Nếu đích < 999: lấy hàng, tới (đích), phải 180, đi 33, giơ lồng, lùi 33, phải 180. Không thì lùi 24. Lặp 4 lần, mỗi lần tăng cột thêm 40.'),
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
                 'Mỗi đoạn phố dài **22 cm**. Từ làn xe đẩy lên **22 cm** thì hộp sỏi vào giữa đoạn 1. Đẩy lên **88 cm** thì tuyết vào kho.',
        'nguyenLi': '**Số nhị phân** chỉ có hai chữ số 0 và 1, hợp với những thứ có hai trạng thái như đen và trắng. Chữ số bên trái có giá trị gấp đôi chữ số bên phải: 10 trong hệ nhị phân là 1 × 2 + 0 = **2**.\n\n'
                    '**Đọc từng chữ số.** Bắt đầu với mã = 0. Mỗi ô: nhân mã với 2, nếu ô trắng thì cộng 1. Gặp trắng rồi đen: 0 × 2 + 1 = 1, rồi 1 × 2 + 0 = 2. Cách này đọc được mã dài bao nhiêu ô cũng được, chỉ cần đổi số lần lặp.\n\n'
                    '**Từ số thành quãng đường.** Mỗi đoạn dài 22 cm nên quãng đẩy là **22 × mã**. Kho tuyết nằm sau đoạn 3, giống như "đoạn 4", nên mã 0 đổi thành 4: 22 × 4 = 88 cm.\n\n'
                    '**Vì sao rải sỏi?** Băng có hệ số ma sát rất nhỏ nên bánh xe dễ trượt. Hạt sỏi cứng và nhám, ấn xuống mặt băng làm tăng **ma sát**, nhờ đó lốp bám được. Ô trắng và ô đen phân biệt được vì ô trắng phản xạ nhiều ánh sáng hơn.\n\n'
                    'Nói với học sinh: hai bàn tay, tay trái đáng 2 điểm, tay phải đáng 1 điểm. Giơ hay không giơ từng tay thì báo được bốn số: 0, 1, 2, 3.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Được ít nhất 20 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 20 điểm'},
            {'moTa': 'Xong cả bốn phố, ba thanh rào còn nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}]},
            {'moTa': 'Xong cả bốn phố, có vòng lặp và biến, tối đa 17 khối', 'dieuKien': du + [CAN_LAP, CAN_BIEN, khoi_toi_da(17)]},
        ],
        'goiY': goi_y('Hai ô gạch có mấy cách ghép đen trắng? Viết ra giấy từng cách, kèm con số và quãng đường phải đẩy.',
                      'Đọc mã: đặt mã = 0. **Lặp 2 lần**: đi 10; đặt mã = 2 × mã; nếu độ sáng > 50 thì tăng mã thêm 1. Sau đó đi 20 để tới trước phố.',
                      'Đẩy: quay trái 90, đi tới **22 × mã**, lùi **22 × mã**, quay phải 90. Mã bằng 1, 2, 3 đều dùng chung công thức này.',
                      'Mã 0 thì đẩy 88 cm, tức là 22 × 4. Vậy **nếu mã = 0 thì đặt mã = 4** trước khi quay trái. Bọc tất cả trong **lặp lại 4 lần**.'),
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
                 'Robot có **cánh tay mang lồng**, động cơ cổng **C**: **80** là giơ lên, **0** là hạ xuống. Tâm lồng ở trước trục bánh **17 cm**. Đừng đụng vào các cây thông.',
        'nguyenLi': '**Đi bao nhiêu thì về bấy nhiêu.** Robot không biết trước xe ở đâu, nên không thể viết sẵn quãng đường. Nó đi từng bước 20 cm và đếm số bước. Tiến rồi lùi cùng một quãng thì **độ dời** bằng 0, tức là robot về đúng làn xe, dù **quãng đường** đã đi dài hay ngắn. Quãng lùi là 20 × số bước + 9.\n\n'
                    '**Lặp đến khi.** "Lặp 3 lần" dùng khi biết trước số lần. Ở đây số lần do cảm biến quyết định, nên dùng vòng lặp có điều kiện dừng: lặp cho đến khi thấy màu đỏ.\n\n'
                    '**Vì sao xe mắc kẹt?** Bánh xe đẩy mặt đường về phía sau, mặt đường đẩy lại xe về phía trước (định luật III Newton). Lực đẩy lại đó là **ma sát nghỉ**, không thể lớn hơn hệ số ma sát × lực ép. Trên tuyết hệ số này nhỏ, nên bánh quay tít mà xe đứng yên. Robot chạy trên đường đã dọn nên bám tốt và kéo được.\n\n'
                    'Nói với học sinh: bạn đi tìm bạn mình trên cầu thang tối, vừa lên vừa đếm bậc. Gặp rồi thì đếm đủ chừng đó bậc là xuống tới nơi.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Kéo được ít nhất một xe về ô đỗ (20 điểm)'}],
        'sao': [
            {'moTa': 'Kéo ít nhất một xe về ô đỗ'},
            {'moTa': 'Kéo cả ba xe về ô đỗ, không đụng cây thông', 'dieuKien': du + [W.KHONG_CHAM]},
            {'moTa': 'Kéo cả ba xe, có lặp đến khi và biến, tối đa 19 khối', 'dieuKien': du + [W.can('controls_whileUntil', 'lặp đến khi', 'repeat until'), CAN_BIEN, khoi_toi_da(19)]},
        ],
        'goiY': goi_y('Nếu xe luôn kẹt ở chỗ thứ nhất thì chương trình thế nào? Bây giờ chỗ kẹt thay đổi, con số nào trong chương trình phải đổi theo?',
                      'Tìm xe: đặt **bước** = 0. **Lặp đến khi** thấy màu đỏ: đi 20, tăng bước thêm 1. Nhớ giơ lồng lên trước để cảm biến nhìn thấy.',
                      'Lấy xe: đi 9, hạ lồng, lùi **9 + 20 × bước**. Robot đã về làn xe, dù xe kẹt ở chỗ nào.',
                      'Đỗ xe: quay phải 180, đi 16, giơ lồng, lùi 16. Sang phố kế: quay trái 90, đi 40, quay trái 90. Bọc tất cả trong **lặp lại 3 lần**.'),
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
