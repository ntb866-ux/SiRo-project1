# Sinh 6 bài chặng 15 "Luyện đề FIRST LEGO League": lật đá xem sinh vật, lá may mắn, thả máy quay theo đà,
# đòn bẩy nâng cành, gỡ dây leo, trận đấu 2 phút 30 giây.
# Chạy: python3 scripts/san/tao-bai-fll.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/fll.json.
#
# Chỉ lấy Ý TƯỞNG nhiệm vụ. Đề bài, sân, số đo và luật chấm đều tự viết, không chép chữ hay ảnh sân của cuộc thi.
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, mo_hinh, san_phang, goi_y, tron, net, chu, tru, tam = W.Ve, W.vung, W.hop, W.mo_hinh, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru, W.tam
BIEN, GIO, HA, CAN_LAP, khoi_toi_da, KHONG_CHAM = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.khoi_toi_da, W.KHONG_CHAM
CHANG = '17-luyen-de-fll'
CAN_BIEN = W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable')
VAT_NANG = {'mass': 60, 'friction': 0.8, 'restitution': 0}
RUNG, RUNG2, LOI, NEN_TOI = (150, 186, 118), (143, 180, 111), (222, 205, 170), (44, 44, 50)


def luu(ten, thu_tu, mua, nhiem_vu, san, bai, mau):
    for thu in ('thu-thach', 'code-mau'):
        os.makedirs(os.path.join(W.k.k.GOC, thu, CHANG), exist_ok=True)
    W.k.luu_bai('%s/%s' % (CHANG, ten), san, dict(bai, thuTu=thu_tu,
                nguonGoc='Lấy ý từ %s của FIRST LEGO League Challenge mùa %s. Đề bài, sân và luật chấm tự viết.' % (nhiem_vu, mua)), mau)


def nen_rung(rong, dai):
    v = Ve(rong, dai, RUNG)
    for i in range(-int(rong // 20), int(rong // 20) + 1):
        if i % 2:
            v.hop(i * 10, 0, 10, dai, RUNG2)
    return v


def cay(tep, x, y, cao, ti_le=15, xoay=0):
    """Cây trang trí, xe đi xuyên qua được."""
    return mo_hinh('Kenny.nl - Nature/%s.glb' % tep, x, y, cao, ti_le, xoay, False)


# ---------- 1. Lật đá xem sinh vật rồi đặt lại ----------
def lat_da():
    san = 'fll-ba-tang-da'
    COT, YD, YS = [-60, -15, 30], 45, -45
    O_SO = [(75, 0), (30, 1), (-15, 2), (-60, 3)]
    v = nen_rung(200, 150)
    v.hop(0, 0, 200, 26, LOI)
    for i, c in enumerate(COT):
        tron(v, c, YD, 12, (70, 66, 58))
        tron(v, c, YD, 10.5, (88, 84, 74))
        chu(v, c, YD + 18, 'ABC'[i], (70, 90, 50), 7)
    for x, n in O_SO:
        v.hop(x, YS, 24, 24, (240, 248, 240))
        v.hop(x, YS, 21, 21, (70, 130, 180))
        chu(v, x, YS, str(n), (240, 248, 252), 13)
    v.hop(COT[0], 0, 18, 18, (240, 244, 248))
    san_phang(san, 'Ba tảng đá trong rừng', 'Phía trên có ba tảng đá A, B, C cách nhau 45 cm, mỗi tảng nằm trên một vòng đất nâu. Phía dưới có bốn ô báo cáo, từ trái sang phải ghi số 3, 2, 1, 0, cũng cách nhau 45 cm. Sân 200 cm × 150 cm có tường.', v.im, 0.2)
    da = [dict(hop(c, YD, 3.4, 3.4, 3.5, '#94A3B8', dict(W.NANG_DUOC)), magnetic=True, ten='tảng đá ' + 'ABC'[i], tenEn='rock ' + 'ABC'[i]) for i, c in enumerate(COT)]
    trang_tri = [cay('plant_bush', x, 68, 5, 14) for x in (-85, -38, 8, 60)] + [cay('mushroom_redGroup', 88, 40, 4, 14)]
    ban = lambda co: {'vatThe': [tam(COT[i], YD, 3, 3, '#E11D21') for i in co], 'vung': {'dich': {'x': 75 - 45 * len(co)}}}
    n = BIEN('n')
    ct = [['dongCoToi', 'C', 60, 850], ['toc', 60], ['datBien', 'n', 0],
          ['lap', 3, [['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['di', 11],
                      ['neu', ['mau', 'GIUA', 'RED'], [['tangBien', 'n', 1]]],
                      ['lui', 11], ['dongCoToi', 'C', 60, 360], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850],
                      ['lui', 30], ['phai', 90], ['di', 45], ['trai', 90]]],
          ['trai', 90], ['di', ['*', 45, n]], ['trai', 90], ['di', 45]]
    dich = {'loai': 'dungTrongVung', 'vung': 'dich'}
    nhac = [{'loai': 'vatTheNhacCao', 'vatThe': i, 'cao': 2} for i in range(3)]
    luu('2026-m03-lat-da-xem-sinh-vat', 10, '2026–2027', 'nhiệm vụ lật tảng đá', san, {
        'tieuDe': 'Lật đá xem sinh vật', 'tieuDeEn': 'What lives under the rocks?', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': da + trang_tri, 'bienThe': [ban(c) for c in ((0, 2), (1,), (0, 1, 2), (1, 2), ())],
        'vung': {'dich': vung(75, YS, 21, ten='ô ghi đúng số sinh vật', tenEn='square with the right number', an=True)},
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Dưới mỗi **tảng đá** có thể có một **sinh vật** (chấm **đỏ**) hoặc không có gì. Hãy nhấc từng tảng đá lên xem, **đặt lại đúng chỗ cũ**, rồi đỗ vào ô ghi đúng **số sinh vật** bạn đếm được. Mỗi lần bấm Chạy, các sinh vật lại đổi chỗ.\n\n'
                 '**Số đo**: ba tảng đá cách nhau **45 cm**, cách xe **45 cm** về phía trước. Bốn ô báo cáo cách lối đi **45 cm** về phía sau. Sau khi xem đủ ba tảng và đi tiếp 45 cm, xe đứng đúng cột ô số **0**. Từ đó mỗi ô bên trái cách thêm 45 cm và thêm 1 đơn vị.\n\n'
                 'Nam châm ở trước trục bánh **15 cm**. **Động cơ C** nâng hạ: **360°** là chạm nắp đá, **850°** là cao nhất. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả.\n\n'
                 '**Cảm biến màu** ở dưới gầm, trước trục bánh **4 cm**. Nhấc đá xong, đi thêm **11 cm** thì cảm biến nằm đúng trên chỗ đất vừa lộ ra.',
        'nguyenLi': '**Vì sao phải đặt đá lại?** Dưới đá tối, ẩm và mát hơn bên ngoài. Giun, rết, bọ và nấm sống ở đó mất nước rất nhanh khi bị phơi nắng. Nhà sinh học lật đá xem xong luôn đặt lại đúng chỗ, để phép đo không phá thứ đang được đo.\n\n'
                    '**Đi thêm 11 cm.** Nam châm và cảm biến cách nhau 15 − 4 = **11 cm**. Muốn cảm biến tới chỗ nam châm vừa đứng thì xe đi tới đúng 11 cm. Xem xong lùi đúng 11 cm là nam châm về chỗ cũ.\n\n'
                    '**Biến đếm nối với quãng đường.** Mỗi lần thấy đỏ, biến **n** tăng 1. Cuối cùng xe đi sang trái **45 × n** cm. Đó là hàm số bậc nhất y = 45x: số sinh vật tăng 1 thì quãng đường tăng 45 cm.\n\n'
                    '**Nam châm điện** chỉ có từ tính khi có dòng điện chạy qua cuộn dây. Ngắt điện là nhả đá ra.\n\n'
                    'Nói với học sinh: mượn sách thư viện thì đọc xong đặt lại đúng kệ, người sau mới tìm được. Tảng đá là mái nhà của con bọ.',
        'mucTieu': [dich],
        'sao': [
            {'moTa': 'Đỗ vào ô ghi đúng số sinh vật'},
            {'moTa': 'Đã nhấc cả ba tảng đá và đặt lại đúng chỗ', 'dieuKien': [dich] + nhac + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}]},
            {'moTa': 'Có vòng lặp và biến đếm, tối đa 26 khối', 'dieuKien': [dich, CAN_LAP, CAN_BIEN, khoi_toi_da(26)]},
        ],
        'goiY': goi_y('Làm một tảng đá trước: nhấc lên, xem, đặt lại, lùi về lối đi. Phần nào lặp lại y hệt cho tảng thứ hai?',
                      'Nhấc: C tới 850, đi 30, C tới 360, bật D 100 %, C tới 850. Xem: đi 11. Đặt lại: lùi 11, C tới 360, dừng D, chờ 0,5 giây, C tới 850, lùi 30.',
                      'Lúc đang xem: **nếu** cảm biến thấy **đỏ** thì tăng biến **n** thêm 1. Nhớ đặt n = 0 ở đầu chương trình.',
                      'Sang tảng kế: phải 90, đi 45, trái 90. **Lặp 3 lần**. Cuối cùng: trái 90, đi **45 × n**, trái 90, đi 45.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe nhấc đá: nam châm và cảm biến màu dưới gầm',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện: cổng C nâng hạ, cổng D bật nam châm. Cảm biến màu dưới gầm nhìn xuống đất.',
        'xe': dict(W.xe_nang('#4d7c0f'), gam=[{'loai': 'mau', 'x': 0, 'z': 4}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp nhấc một tảng đá, nhích tới 11 cm để nhìn, lùi lại và đặt đá đúng chỗ. Biến n đếm số lần thấy đỏ, rồi thành quãng đường 45 × n.',
        'sao': 3,
    })


# ---------- 2. Lá may mắn: phân biệt bằng độ sáng ----------
def la_may_man():
    san = 'fll-to-la'
    R, RT = 27, 40
    P = [(round(R * math.sin(math.radians(60 * i)), 2), round(R * math.cos(math.radians(60 * i)), 2)) for i in range(6)]
    v = nen_rung(150, 150)
    tron(v, 0, 0, RT + 1.5, (110, 78, 48))
    tron(v, 0, 0, RT, NEN_TOI)
    for x, y in P:
        tron(v, x, y, 4.6, (62, 62, 70))
    tron(v, 0, 0, 11, (90, 72, 56))
    san_phang(san, 'Tổ lá trong rừng', 'Giữa sân là một cái tổ tròn nền tối, bán kính 40 cm, viền nâu. Sáu vật màu xanh lá xếp thành vòng tròn quanh tâm, cách nhau 60 độ. Sân 150 cm × 150 cm có tường.', v.im, 0.2)
    LA, BO = '#86EFAC', '#0CB450'
    li = {'mass': 30, 'friction': 0.6, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.6}

    def ban(bo):
        la = [i for i in range(6) if i != bo]
        return {'vatThe': [tru(*P[bo], 5, 3.6, BO, dict(VAT_NANG), ('bọ muỗm', 'katydid'))]
                + [tru(*P[i], 5, 3.6, LA, dict(li), ('chiếc lá %d' % (j + 1), 'leaf %d' % (j + 1))) for j, i in enumerate(la)]}
    ra = lambda ds: {'loai': 'vatTheRaKhoiVong', 'vatThe': ds, 'tam': [0, 0], 'banKinh': RT, 'moTa': 'Đẩy %s ra khỏi tổ' % ('cả năm chiếc lá' if len(ds) == 5 else 'hai chiếc lá đầu tiên')}
    yen = {'loai': 'vatTheConNguyen', 'vatThe': [0], 'moTa': 'Bọ muỗm còn nguyên chỗ'}
    ct = [GIO, ['toc', 60], ['lap', 6, [['neu', ['>', ['sang', 'GIUA'], 20], [['di', 30], ['lui', 30]]], ['phai', 60]]]]
    luu('2026-m04-la-may-man', 20, '2026–2027', 'nhiệm vụ gỡ lá khỏi tổ', san, {
        'tieuDe': 'Bọ muỗm ngụy trang', 'tieuDeEn': 'The camouflaged katydid', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': [ban(i) for i in (2, 4, 0, 5)], 'vung': {},
        'hienTiaDo': False, 'soDo': ['doSangGiua', 'mauGiua', 'thoiGian'], 'nguong': 20,
        'deBai': 'Trong **tổ** (vòng tròn tối) có sáu vật màu xanh lá. Năm vật là **lá** khô cần dọn. Một vật là con **bọ muỗm** đang giả làm lá. Hãy **đẩy cả năm chiếc lá ra khỏi tổ** mà **không đụng vào bọ muỗm**. Mỗi lần bấm Chạy, con bọ lại đổi chỗ.\n\n'
                 'Cảm biến màu gọi cả hai là **xanh lá**, nên hỏi "thấy màu gì?" thì không phân biệt được. Lá màu nhạt, bọ màu đậm. Hãy nhìn bảng số đo và tìm con số nào **khác nhau** giữa hai vật.\n\n'
                 '**Số đo**: xe đứng ở tâm tổ. Sáu vật cách nhau **60°**, cách trục bánh xe **27 cm**. Tổ có bán kính **40 cm**. Đi tới **30 cm** là mũi xe đẩy lá ra ngoài.',
        'nguyenLi': '**Độ sáng phản xạ.** Cảm biến đo phần ánh sáng **đỏ** dội về từ vật. Xanh nhạt là xanh lá pha thêm nhiều ánh sáng trắng, trong đó có cả đỏ, nên số đo cao. Xanh đậm hấp thụ gần hết ánh sáng đỏ, nên số đo thấp. Cùng gọi là xanh lá nhưng hai con số khác nhau hơn gấp đôi.\n\n'
                    '**Chọn ngưỡng.** Lấy số đo của lá và của bọ, rồi chọn một số ở **khoảng giữa**: (số của lá + số của bọ) : 2. Ngưỡng nằm giữa thì số đo có dao động một chút cũng không nhầm.\n\n'
                    '**Ngụy trang** là kết quả của chọn lọc tự nhiên. Con bọ nào giống lá hơn thì chim khó thấy hơn, sống lâu hơn và để lại nhiều con hơn. Qua rất nhiều thế hệ, cả loài ngày càng giống lá.\n\n'
                    '**Quay đủ vòng.** Sáu vật cách đều nhau nên mỗi lần quay 360 : 6 = 60°.\n\n'
                    'Nói với học sinh: hai người bạn cùng mặc áo xanh. Hỏi "áo màu gì" thì không biết ai là ai, phải hỏi thêm "xanh nhạt hay xanh đậm".',
        'mucTieu': [yen, ra([1, 2])],
        'sao': [
            {'moTa': 'Đẩy được hai chiếc lá đầu tiên ra khỏi tổ, bọ muỗm còn nguyên chỗ'},
            {'moTa': 'Đẩy cả năm chiếc lá ra khỏi tổ', 'dieuKien': [ra([1, 2, 3, 4, 5])]},
            {'moTa': 'Cả năm chiếc lá, có vòng lặp, tối đa 10 khối', 'dieuKien': [ra([1, 2, 3, 4, 5]), CAN_LAP, khoi_toi_da(10)]},
        ],
        'goiY': goi_y('Cho xe quay từng 60° rồi dừng lại, đọc bảng số đo. Ghi lại độ sáng của cả sáu vật. Số nào khác hẳn năm số kia?',
                      'Dọn một chiếc lá: đi 30, lùi 30. Xe về đúng tâm nên sẵn sàng nhìn vật kế tiếp.',
                      'Dùng khối **nếu** độ sáng **>** ngưỡng thì dọn. Ngưỡng là số ở giữa số đo của lá và của bọ.',
                      'Giơ lồng (C tới 80) để không vướng. **Lặp 6 lần** { nếu độ sáng > ngưỡng thì đi 30, lùi 30; quay phải 60 }.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe dọn tổ: cảm biến màu nhìn xa',
        'giaiThichXe': 'Cảm biến màu ở mũi nhìn chúc xuống phía trước. Cánh tay mang lồng luôn giơ cao, xe đẩy lá bằng mũi phẳng.',
        'xe': W.xe_long('#a16207', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Sáu lần, mỗi lần đọc độ sáng của vật trước mặt. Sáng hơn ngưỡng là lá thì đẩy ra rồi lùi về tâm. Tối hơn là bọ thì bỏ qua.',
        'sao': 3,
    })


# ---------- 3. Thả máy quay trượt theo đà ----------
def may_quay():
    san = 'fll-truong-quay'
    LAN, Y0, YP, YV = [-70, -20, 30], -75, -30, -18
    D = [10, 20, 30]
    v = Ve(230, 200, (226, 230, 236))
    for x in LAN:
        v.hop(x, 5, 30, 190, (200, 206, 216))
    v.hop(0, YP, 230, 2.4, (220, 38, 38))
    v.hop(0, YV, 230, 0.6, (30, 41, 59))
    for i, (x, d) in enumerate(zip(LAN, D)):
        v.hop(x, YV + d, 30, 8, (37, 99, 235))
        v.hop(x, YV + d, 28, 6.8, (147, 197, 253))
        chu(v, x, 85, str(i + 1), (90, 100, 120), 9)
        v.hop(x, Y0, 18, 18, (244, 246, 250))
        for t in range(0, 61, 5):
            v.hop(x + 14, YV + t, 2 if t % 10 else 4, 0.4, (90, 100, 120))
    san_phang(san, 'Trường quay ba đường trượt', 'Ba đường trượt dọc cách nhau 50 cm. Vạch đỏ ngang sân là chỗ xe phải phanh. Vạch đen phía trên là số 0 của thước. Trên mỗi đường có một ô xanh: đường 1 cách vạch đen 10 cm, đường 2 cách 20 cm, đường 3 cách 30 cm. Sân 230 cm × 200 cm có tường.', v.im, 0.2)
    xe_quay = {'mass': 40, 'friction': 0.03, 'restitution': 0}
    vat = [dict(hop(x, Y0 + 22, 7, 6, 4, '#1F2937', dict(xe_quay)), ten='máy quay %d' % (i + 1), tenEn='camera %d' % (i + 1)) for i, x in enumerate(LAN)]
    vg = {'o%d' % (i + 1): vung(x, YV + d, 28, 8, ten='ô xanh %d' % (i + 1), tenEn='blue box %d' % (i + 1), an=True) for i, (x, d) in enumerate(zip(LAN, D))}
    vg['cam'] = vung(0, 42, 228, 144, ten='phần sân quá vạch thả', tenEn='area past the release line', an=True)
    vao = [{'loai': 'vatTheTrongVung', 'vatThe': i, 'vung': 'o%d' % (i + 1)} for i in range(3)]
    ct = [['dsMoi', 'tốc độ']] + [['dsThem', 'tốc độ', n] for n in (44, 62, 76)] + [
        ['moi', 'v', 'tốc độ', [['toc', BIEN('v')], ['chay'], ['cho', ['mau', 'GIUA', 'RED']], ['dung'], ['lui', 40], ['toc', 50], ['phai', 90], ['di', 50], ['trai', 90]]]]
    qua = {'loai': 'khongVaoVung', 'vung': 'cam'}
    luu('2023-m08-tha-may-quay', 30, '2023–2024', 'nhiệm vụ thả máy quay trượt trên đường ray', san, {
        'tieuDe': 'Thả máy quay trượt theo đà', 'tieuDeEn': 'Let the camera glide', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': LAN[0], 'y': Y0, 'goc': 0}, 'vatThe': vat, 'vung': vg,
        'hienTiaDo': False, 'soDo': ['tocDo', 'mauGiua', 'thoiGian'],
        'deBai': 'Trường quay có ba **máy quay** đen đặt trên đường trượt rất trơn. Hãy đẩy từng máy lấy đà rồi **phanh lại ở vạch đỏ**, để máy tự trượt tiếp và dừng trong **ô xanh**. Xe không được chạy theo máy qua khỏi vạch đỏ.\n\n'
                 '**Số đo**: ba đường cách nhau **50 cm**. Vạch **đen** là số 0 của thước. Tâm ô xanh cách vạch đen **10 cm** ở đường 1, **20 cm** ở đường 2, **30 cm** ở đường 3. Máy quay được lệch tối đa **4 cm**.\n\n'
                 '**Cảm biến màu** dưới gầm thấy vạch đỏ thì dùng khối **dừng** để phanh gấp. Khối "đi tới … cm" tự giảm tốc từ từ nên máy quay gần như không trượt.\n\n'
                 'Chạy thử đường 1 với tốc độ **44 %** trước. Muốn máy trượt xa **gấp đôi** thì tốc độ có phải gấp đôi không?',
        'nguyenLi': '**Quán tính.** Khi xe phanh, máy quay vẫn giữ vận tốc đang có và rời khỏi mũi xe. Không còn lực đẩy, chỉ còn **lực ma sát** làm nó chậm dần rồi dừng.\n\n'
                    '**Quãng trượt tỉ lệ với bình phương vận tốc.** Lúc rời xe, máy có động năng ½mv². Ma sát μmg lấy hết phần năng lượng đó sau quãng đường s, nên ½mv² = μmgs, suy ra **s = v² : (2μg)**. Khối lượng m triệt tiêu: máy nặng hay nhẹ đều trượt xa như nhau.\n\n'
                    '**Tính tốc độ.** Trượt xa gấp 2 thì v chỉ gấp √2 ≈ 1,41 lần: 44 × 1,41 ≈ **62**. Trượt xa gấp 3 thì v gấp √3 ≈ 1,73 lần: 44 × 1,73 ≈ **76**.\n\n'
                    '**Ngoài đời**: xe chạy nhanh gấp đôi thì quãng đường phanh dài gấp **bốn**. Vì vậy đường trơn phải giảm tốc độ và giữ khoảng cách xa hơn.\n\n'
                    'Nói với học sinh: đẩy cốc nước trên mặt bàn trơn rồi buông tay. Đẩy nhanh hơn một chút là cốc trượt xa hơn rất nhiều.',
        'mucTieu': [vao[0], qua],
        'sao': [
            {'moTa': 'Máy quay 1 dừng trong ô xanh, xe không qua vạch đỏ'},
            {'moTa': 'Cả ba máy quay dừng trong ô xanh', 'dieuKien': vao},
            {'moTa': 'Cả ba máy đúng ô, có vòng lặp, tối đa 16 khối',
             'dieuKien': vao + [W.can(['controls_forEach'] + CAN_LAP['khoi'], 'lặp lại', 'a loop'), khoi_toi_da(16)]},
        ],
        'goiY': goi_y('Dùng khối "đi tới 45 cm" xem máy quay có trượt không. Vì sao nó dừng cùng lúc với xe?',
                      'Đường 1: đặt tốc độ 44, **chạy tới**, **chờ đến khi** thấy **đỏ**, **dừng**. Sau đó lùi 40, đặt tốc độ 50, quay phải 90, đi 50, quay trái 90.',
                      'Đường 2 xa gấp đôi: thử 88 rồi thử 62, so sánh quãng trượt trên thước. Số nào gần đúng? Bình phương từng số lên rồi so với đường 1.',
                      'Tạo danh sách **tốc độ** gồm 44, 62, 76. Dùng khối **với mỗi mục v trong danh sách** để làm cả ba đường.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe đẩy máy quay: mũi phẳng, cảm biến màu dưới gầm',
        'giaiThichXe': 'Mũi xe phẳng đẩy máy quay lấy đà. Cảm biến màu dưới gầm nhìn thấy vạch đỏ để biết lúc phanh.',
        'xe': dict(W.xe_mui_phang('#be123c'), gam=[{'loai': 'mau', 'x': 0, 'z': 4}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Danh sách giữ ba tốc độ. Mỗi lượt, xe chạy tới vạch đỏ rồi phanh gấp cho máy quay trượt đi, lùi về và sang đường kế tiếp.',
        'sao': 3,
    })


# ---------- 4. Đòn bẩy nâng cành ----------
def don_bay():
    san = 'fll-ba-don-bay'
    AN, YB, A, TRUC = [-85, -30, 25], 30, 8, 4            # điểm ấn, hàng đòn bẩy, tay đòn ngắn, chiều cao trục
    v = nen_rung(200, 110)
    v.hop(0, 0, 200, 22, LOI)
    vat = []
    for i, x in enumerate(AN):
        t, L = x + A, A * (i + 2)
        v.hop(x, 0, 18, 18, (240, 244, 248))
        for cm in range(0, L + 1, A):
            v.hop(t + cm, YB - 6, 0.5, 4, (90, 70, 40))
        v.hop(t + L / 2, YB - 6, L, 0.5, (90, 70, 40))
        tron(v, x, YB, 3, (253, 224, 71))
        chu(v, x, -17, str(i + 1), (90, 110, 60), 7)
        vat.append({'type': 'compound', 'position': [0, 0, 0], 'ten': 'đầu đòn bẩy %d' % (i + 1), 'tenEn': 'lever %d' % (i + 1), 'objects': [
            {'type': 'box', 'position': [t, YB, (TRUC - 0.8) / 2], 'size': [1.6, 2.4, TRUC - 0.8], 'color': '#475569', 'physicsOptions': {'mass': 0, 'friction': 0.5, 'restitution': 0}},
            {'type': 'hinge', 'position': [0, 0, TRUC - (TRUC - 0.8) / 2], 'size': [4, 0.6, 0], 'rotation': [90, 0, 0], 'hide': True, 'physicsOptions': False, 'objects': [
                {'type': 'compound', 'objects': [
                    {'type': 'box', 'position': [L, 0, 0], 'rotation': [-90, 0, 0], 'size': [3, 2.4, 1], 'color': '#7C4A21', 'physicsOptions': {'mass': 8, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.2, 'dampAngular': 0.8}},
                    {'type': 'box', 'position': [-(L + 11.5) / 2, 0, 0], 'size': [L + 8.5, 2.4, 1], 'color': '#EA580C', 'physicsOptions': {'mass': 4, 'friction': 0.5, 'restitution': 0}}]}]}]})
    for i, x in enumerate(AN):
        L = A * (i + 2)
        vat.append(hop(x + A + L, YB, 2, 5, round(TRUC - L * 0.1 - 0.5, 2), '#64748B'))
    vat += [cay('tree_oak', x + A * (i + 3) + 6, YB + 13, 20, 16) for i, x in enumerate(AN)]
    san_phang(san, 'Ba đòn bẩy trong rừng', 'Ba đòn bẩy cam nằm ngang ở phía trên. Vòng tròn vàng là chỗ ấn, cách trục 8 cm. Đầu nâu bên phải cách trục 16 cm, 24 cm và 32 cm. Ba ô trắng trên lối đi cách nhau 55 cm. Sân 200 cm × 110 cm có tường.', v.im, 0.2)
    k = BIEN('k')
    ct = [['dongCoToi', 'C', 60, 850], ['toc', 50], ['datBien', 'k', 2],
          ['lap', 3, [['di', 15], ['dongCoToi', 'C', 60, ['-', 618, ['/', 860, k]]], ['dongCoToi', 'C', 60, 850], ['lui', 15], ['phai', 90], ['di', 55], ['trai', 90], ['tangBien', 'k', 1]]]]
    nang = [{'loai': 'vatTheNhacCao', 'vatThe': i, 'cao': 5.2, 'toiDa': 7.2, 'moTa': 'Đầu nâu của đòn bẩy %d lên cao từ 5,2 đến 7,2 cm' % (i + 1)} for i in range(3)]
    luu('2026-m12-don-bay-nang-canh', 40, '2026–2027', 'nhiệm vụ chống đỡ cây cổ thụ', san, {
        'tieuDe': 'Đòn bẩy nâng cành cây', 'tieuDeEn': 'Lever up the old branches', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': AN[0], 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': {},
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Ba cây cổ thụ có cành nặng sắp gãy. Mỗi cây có một **đòn bẩy**. Hãy ấn **đầu cam** (vòng tròn vàng) xuống để **đầu nâu** nâng cành lên khoảng **6 cm**, vừa đủ cho người chăm cây chèn gậy chống. Nâng thấp hơn **5,2 cm** thì chưa đủ, cao hơn **7,2 cm** thì cành bị bẻ gãy.\n\n'
                 '**Số đo**: chỗ ấn luôn cách trục **8 cm**. Đầu nâu cách trục **16 cm** (đòn 1), **24 cm** (đòn 2), **32 cm** (đòn 3). Ba ô trắng cách nhau **55 cm**. Từ ô trắng đi tới **15 cm** thì đầu ấn nằm đúng trên vòng tròn vàng.\n\n'
                 'Xe ấn bằng đầu thanh trượt, **động cơ C**: **850°** là cao nhất, **618°** là vừa chạm đòn bẩy. Từ đó cứ giảm **143°** là ấn xuống thêm **1 cm**. Ấn xong đưa C về 850 rồi mới lùi xe.\n\n'
                 'Ấn cả ba đòn sâu như nhau thì có đúng không?',
        'nguyenLi': '**Đòn bẩy đổi lực lấy quãng đường.** Hai đầu quay cùng một góc quanh trục, nên đầu nào xa trục hơn thì đi được quãng dài hơn, đúng theo tỉ số hai tay đòn. Tay dài gấp **k** lần tay ngắn thì ấn 1 cm, đầu kia lên **k** cm.\n\n'
                    '**Tính độ sâu.** Muốn đầu nâu lên 6 cm thì ấn 6 : k cm. Đòn 1 có k = 2, ấn 3 cm. Đòn 2 có k = 3, ấn 2 cm. Đòn 3 có k = 4, ấn 1,5 cm. Mỗi cm là 143°, nên 6 cm là 860°, và động cơ C phải tới góc **618 − 860 : k**.\n\n'
                    '**Cái giá phải trả.** Quy tắc moment: F₁ × d₁ = F₂ × d₂. Đầu kia lên cao gấp 4 thì phải ấn mạnh gấp 4 lần trọng lượng cành. Công hai bên vẫn bằng nhau, đòn bẩy không cho thêm năng lượng.\n\n'
                    '**Tỉ lệ nghịch.** k tăng thì độ sâu 6 : k giảm, tích của chúng luôn bằng 6.\n\n'
                    'Nói với học sinh: chơi bập bênh, bạn ngồi gần trục nhún một chút thì bạn ở đầu xa đã bay lên cao. Nhưng bạn ngồi gần phải nặng hơn nhiều mới nhấc nổi.',
        'mucTieu': [nang[0]],
        'sao': [
            {'moTa': 'Nâng cành thứ nhất lên khoảng 6 cm'},
            {'moTa': 'Nâng cả ba cành lên khoảng 6 cm', 'dieuKien': nang},
            {'moTa': 'Cả ba cành, có vòng lặp và biến, tối đa 14 khối', 'dieuKien': nang + [CAN_LAP, CAN_BIEN, khoi_toi_da(14)]},
        ],
        'goiY': goi_y('Vẽ đòn 1 ra giấy: chỗ ấn cách trục 8 cm, đầu nâu cách trục 16 cm. Chỗ ấn xuống 1 cm thì đầu nâu lên mấy cm?',
                      'Đòn 1: ấn 3 cm, tức là giảm 3 × 143 = 429 độ. Đưa C tới 850, đi 15, C tới 618 − 429 = **189**, C tới 850, lùi 15.',
                      'Lập bảng k = 2, 3, 4 và độ sâu 6 : k. Đổi độ sâu ra độ bằng cách nhân 143. Bạn thấy 6 × 143 ≈ 860 xuất hiện ở đâu?',
                      'Đặt **k** = 2. **Lặp 3 lần** { đi 15; C tới **618 − 860 : k**; C tới 850; lùi 15; phải 90; đi 55; trái 90; tăng k thêm 1 }.'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe ấn đòn bẩy: thanh trượt nâng hạ',
        'giaiThichXe': 'Thanh trượt ở mũi chạy lên xuống bằng động cơ cổng C. Đầu thanh trượt mang nam châm điện, bài này không bật nam châm, chỉ dùng nó để ấn.',
        'xe': W.xe_nang('#7c2d12'), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến k là tỉ số hai tay đòn, tăng từ 2 đến 4. Góc của động cơ C tính bằng 618 − 860 : k, nên đòn càng dài thì xe ấn càng nông.',
        'sao': 3,
    })


# ---------- 5. Gỡ dây leo: xoắn ốc bằng nửa đường tròn ----------
def go_day():
    san = 'fll-cay-co-thu'
    NUA = [(0, 25, 0), (10, 35, 1), (0, 45, 0), (10, 55, 1)]        # tâm x, bán kính, 0: nửa trên, 1: nửa dưới
    v = nen_rung(200, 170)
    diem = []
    for cx, r, duoi in NUA:
        diem += [(cx + r * math.cos(math.radians(a + 180 * duoi)), r * math.sin(math.radians(a + 180 * duoi))) for a in range(0, 181, 4)]
    net(v, diem, (222, 205, 170), 13)
    net(v, diem, (66, 130, 62), 2)
    v.hop(65, 0, 22, 14, (240, 244, 248))
    v.hop(65, 0, 20, 12, (120, 160, 214))
    san_phang(san, 'Cây cổ thụ bị dây leo quấn', 'Thân cây ở giữa sân. Dây leo quấn thành bốn nửa vòng tròn nối nhau, bán kính 25, 35, 45 và 55 cm, có mười hai mấu dây xanh. Đường dây kết thúc ở ô xanh dương bên phải. Sân 200 cm × 170 cm có tường.', v.im, 0.2)
    vat, vg, vp, ten = [], {}, [], []
    for i, (cx, r, duoi) in enumerate(NUA):
        for j, a in enumerate((30, 90, 150)):
            g, k = math.radians(a + 180 * duoi), i * 3 + j
            x, y = round(cx + r * math.cos(g), 2), round(r * math.sin(g), 2)
            vat.append(dict(tru(x, y, 5, 2.4, '#16A34A', False, ('đoạn dây %d' % (k + 1), 'vine piece %d' % (k + 1)))))
            vg['d%d' % (k + 1)] = vung(x, y, 14, ten='đoạn dây %d' % (k + 1), tenEn='vine piece %d' % (k + 1), an=True)
            vp.append({'vung': 'd%d' % (k + 1), 'vatThe': k})
            ten.append('d%d' % (k + 1))
    vg['cuoi'] = vung(65, 0, 20, 12, ten='ô xanh dương', tenEn='blue box', an=True)
    vat.append(tru(0, 0, 12, 26, '#7C4A21', 'fixed', ('thân cây', 'tree trunk')))
    r = BIEN('r')
    ct = [['toc', 50], ['datBien', 'r', 25], ['lap', 4, [['quayBanh', ['/', ['-', r, 5.7], 6.37], ['/', ['+', r, 5.7], 6.37], 'VONG'], ['tangBien', 'r', 10]]]]
    go = lambda n: {'loai': 'quaCacVung', 'vung': ten[:n], 'theoThuTu': True, 'moTa': 'Gỡ %d mấu dây %stheo đúng thứ tự từ trong ra ngoài' % (n, 'đầu tiên ' if n < 12 else '')}
    vat += [cay('mushroom_tanGroup', -88, 72, 4, 14), cay('plant_bushLarge', 88, 72, 6, 14), cay('plant_bush', -88, -72, 5, 14)]
    luu('2026-m08-go-day-leo', 50, '2026–2027', 'nhiệm vụ gỡ dây leo khỏi thân cây', san, {
        'tieuDe': 'Gỡ dây leo quấn cây', 'tieuDeEn': 'Unwind the vine', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 25, 'y': 0, 'goc': 0}, 'vatThe': vat, 'vatPham': vp, 'vung': vg,
        'hienTiaDo': False, 'soDo': ['vongTrai', 'vongPhai', 'quayThan', 'thoiGian'],
        'deBai': 'Dây leo quấn quanh **thân cây cổ thụ** thành hình xoắn ốc và đang siết chặt nó. Hãy cho xe chạy dọc theo dây, **từ trong ra ngoài**, để gỡ lần lượt **mười hai mấu dây**, rồi dừng ở **ô xanh dương**.\n\n'
                 'Đường xoắn ốc gồm **bốn nửa đường tròn** nối nhau. Bán kính lần lượt là **25, 35, 45, 55 cm**. Xe luôn rẽ về bên **trái**.\n\n'
                 '**Số đo**: hai bánh xe cách nhau **11,4 cm**, nên mỗi bánh cách tâm xe **5,7 cm**. Đường kính bánh là **6,37 cm**. Khối "quay bánh trái … bánh phải … vòng" cho hai bánh lăn số vòng khác nhau và xong cùng lúc.\n\n'
                 'Trên một nửa đường tròn, bánh nào phải lăn nhiều hơn?',
        'nguyenLi': '**Hai bánh đi trên hai đường tròn đồng tâm.** Khi tâm xe vạch nửa đường tròn bán kính r, bánh trái ở phía trong có bán kính **r − 5,7**, bánh phải ở phía ngoài có bán kính **r + 5,7**.\n\n'
                    '**Số π tự biến mất.** Nửa đường tròn bán kính R dài πR. Bánh đường kính d lăn một vòng được πd. Số vòng cần lăn là πR : πd = **R : d**. Vậy bánh trái lăn (r − 5,7) : 6,37 vòng, bánh phải lăn (r + 5,7) : 6,37 vòng.\n\n'
                    '**Xoắn ốc từ các nửa đường tròn.** Mỗi nửa vòng, bán kính tăng 10 cm. Chỗ nối, hai cung có **chung tiếp tuyến** nên xe đi trơn tru, không phải dừng lại quay.\n\n'
                    '**Vì sao phải gỡ dây?** Dây leo quấn chặt ép lên lớp vỏ, nơi có mạch rây đưa chất dinh dưỡng từ lá xuống rễ. Dây còn che nắng của lá cây chủ. Khi gỡ, người ta đi ngược chiều quấn, kéo mạnh thì vỏ cây sẽ rách.\n\n'
                    'Nói với học sinh: hai người nắm tay nhau chạy vòng quanh cột cờ. Người ở ngoài phải chạy nhanh hơn mới giữ được hàng.',
        'mucTieu': [go(6)],
        'sao': [
            {'moTa': 'Gỡ sáu mấu dây đầu tiên theo đúng thứ tự'},
            {'moTa': 'Gỡ hết mười hai mấu dây, không đụng thân cây, dừng ở ô xanh dương', 'dieuKien': [go(12), KHONG_CHAM, {'loai': 'dungTrongVung', 'vung': 'cuoi'}]},
            {'moTa': 'Gỡ hết, có vòng lặp và biến, tối đa 8 khối', 'dieuKien': [go(12), CAN_LAP, CAN_BIEN, khoi_toi_da(8)]},
        ],
        'goiY': goi_y('Lấy compa vẽ nửa đường tròn bán kính 25. Vẽ thêm hai nửa đường tròn cho hai bánh xe. Bán kính của chúng là bao nhiêu?',
                      'Nửa vòng đầu: bánh trái (25 − 5,7) : 6,37 ≈ **3,03** vòng, bánh phải (25 + 5,7) : 6,37 ≈ **4,82** vòng.',
                      'Làm thêm nửa vòng thứ hai với bán kính 35. Hai lần tính khác nhau ở con số nào? Cất con số đó vào biến **r**.',
                      'Đặt **r** = 25. **Lặp 4 lần** { quay bánh trái **(r − 5,7) : 6,37**, bánh phải **(r + 5,7) : 6,37** vòng; tăng r thêm 10 }.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe gỡ dây hai bánh', 'giaiThichXe': 'Xe gọn, chỉ có hai bánh và con quay. Hai bánh cách nhau 11,4 cm.',
        'xe': W.xe_mui_phang('#15803d'), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến r là bán kính của nửa đường tròn đang chạy. Số vòng của mỗi bánh bằng bán kính đường đi của nó chia cho đường kính bánh.',
        'sao': 3,
    })


# ---------- 6. Trận đấu 2 phút 30 giây ----------
def tran_dau():
    san = 'fll-ban-thi-dau'
    LAN = -10
    HAT = [-55, -25, 5]
    v = nen_rung(236, 114)
    v.hop(0, LAN, 236, 20, LOI)
    v.hop(-95, LAN, 20, 20, (240, 244, 248))
    for x, m, n in ((-95, (120, 53, 15), (180, 130, 90)), (65, (3, 105, 161), (186, 230, 253))):
        v.hop(x, 37, 20, 16, m)
        v.hop(x, 37, 17.5, 13.5, n)
        net(v, [(x, 18), (x, 27)], m, 1)
    v.hop(-25, -42, 82, 18, (161, 98, 7))
    v.hop(-25, -42, 79, 15, (120, 84, 50))
    v.hop(95, LAN, 19, 19, (109, 40, 217))
    v.hop(95, LAN, 16, 16, (221, 214, 254))
    for x in HAT + [97]:
        tron(v, x, 28, 5, (222, 205, 170))
    tron(v, 45, 28, 6.5, (221, 214, 254))
    for x, y in ((-75, 8), (25, 8)):
        tron(v, x, y, 5, (240, 248, 240))
    san_phang(san, 'Bàn thi đấu trong rừng', 'Bàn dài 236 cm, rộng 114 cm, có thành bao quanh. Lối đi nằm ngang ở giữa. Phía trên, từ trái sang phải: nắp hầm ủ nâu, ba hạt giống vàng, loài chủ chốt tím, cửa sổ trời xanh, hạt giống thứ tư. Phía dưới là trạm trồng cây màu nâu. Bệ phục hồi màu tím ở cuối lối đi.', v.im, 0.2)
    day = {'mass': 30, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.8}
    vat = [dict(hop(-95, 14, 8, 5, 4, '#92400E', dict(day)), ten='nắp hầm ủ', tenEn='compost hatch')]
    vat += [tru(x, 28, 4.6, 3.6, '#FACC15', W.KEO_DUOC, ('hạt giống %d' % (i + 1), 'seed %d' % (i + 1))) for i, x in enumerate(HAT + [97])]
    vat += [tru(45, 28, 4.6, 3.8, '#7C3AED', W.KEO_DUOC, ('loài chủ chốt', 'keystone species')),
            dict(hop(65, 14, 8, 5, 4, '#0EA5E9', dict(day)), ten='cửa sổ trời', tenEn='skylight'),
            dict(tru(-75, 8, 5, 7, '#A855F7', {'mass': 20, 'friction': 0.8, 'restitution': 0}, ('nhà của nhện', 'spider home'))),
            dict(tru(25, 8, 5, 7, '#F97316', {'mass': 20, 'friction': 0.8, 'restitution': 0}, ('nhà của ốc sên', 'snail home')))]
    vg = {'u': vung(-95, 37, 20, 16, ten='ô ủ phân', tenEn='compost box', an=True), 'tram': vung(-25, -42, 82, 18, ten='trạm trồng cây', tenEn='planting station', an=True),
          'be': vung(95, LAN, 19, 19, ten='bệ phục hồi', tenEn='restoration platform', an=True), 'troi': vung(65, 37, 20, 16, ten='ô cửa sổ trời', tenEn='skylight box', an=True),
          'nhen': vung(-75, 8, 4, ten='chỗ nhà nhện', tenEn='spider spot', an=True), 'oc': vung(25, 8, 4, ten='chỗ nhà ốc sên', tenEn='snail spot', an=True)}
    diem = [{'vatThe': 0, 'vung': 'u', 'diem': 20}, {'vatThe': [1, 2, 3, 4], 'vung': 'tram', 'diem': 10}, {'vatThe': 5, 'vung': 'be', 'diem': 30}, {'vatThe': 6, 'vung': 'troi', 'diem': 20},
            {'vatThe': 7, 'vung': 'nhen', 'ngoai': True, 'diem': -10}, {'vatThe': 8, 'vung': 'oc', 'ngoai': True, 'diem': -10}]
    ct = [['toc', 70], GIO, ['di', 30.5], ['lui', 30.5], ['phai', 90], ['di', 40], ['trai', 90],
          ['lap', 3, [['di', 21], HA, ['lui', 21], ['phai', 180], ['di', 15], GIO, ['lui', 15], ['trai', 90], ['di', 30], ['trai', 90]]],
          ['phai', 90], ['di', 10], ['trai', 90], ['di', 21], HA, ['lui', 21], ['phai', 90], ['di', 33], GIO, ['lui', 13], ['trai', 90], ['di', 30.5], ['lui', 20]]
    d = lambda n: {'loai': 'diemToiThieu', 'diem': n}
    luu('2026-tran-dau-150-giay', 60, '2026–2027', 'thể thức thi 2 phút 30 giây', san, {
        'tieuDe': 'Trận đấu 2 phút 30 giây', 'tieuDeEn': 'The 2.5-minute match', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': -95, 'y': LAN, 'goc': 0}, 'vatThe': vat, 'vung': vg, 'diemSo': diem,
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Trận đấu thật! Xe có đúng **150 giây**. Hết giờ thì dừng và tính điểm ngay. Bàn đấu có nhiều nhiệm vụ, tổng cộng **110 điểm**. Bạn tự chọn làm việc nào, theo thứ tự nào.\n\n'
                 'Đẩy **nắp hầm ủ** (nâu) vào ô nâu: **20 điểm**.\nKéo mỗi **hạt giống** (vàng) vào trạm trồng cây: **10 điểm**.\nĐưa **loài chủ chốt** (tím) lên bệ phục hồi: **30 điểm**.\nĐẩy **cửa sổ trời** (xanh) vào ô xanh: **20 điểm**.\nLàm xê dịch **nhà nhện** hoặc **nhà ốc sên**: **trừ 10 điểm** mỗi nhà.\n\n'
                 '**Số đo** (lối đi là vạch giữa bàn, xe đứng ở x = 0): nắp hầm ủ ở **0**, ba hạt giống ở **40, 70, 100**, loài chủ chốt ở **140**, cửa sổ trời ở **160**, bệ phục hồi ở **190**, hạt giống thứ tư ở **192**. Hạt giống và loài chủ chốt cách lối đi **38 cm** về phía trên. Tâm trạm trồng cây cách lối đi **32 cm** về phía dưới, chỉ nằm dưới ba hạt giống đầu. Nắp hầm và cửa sổ trời cách lối đi **24 cm**, cần đẩy tới **47 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**, mũi xe trước trục bánh **13 cm**.',
        'nguyenLi': '**Điểm chia cho thời gian.** Việc nào đáng làm trước? Hãy tính **điểm mỗi giây**. Đẩy nắp hầm mất khoảng 8 giây được 20 điểm: 2,5 điểm mỗi giây. Kéo một hạt giống mất khoảng 22 giây được 10 điểm: chưa tới 0,5 điểm mỗi giây. Đội mạnh làm việc có tỉ số cao trước, để lỡ hết giờ thì chỉ mất việc ít điểm.\n\n'
                    '**Bỏ bớt cũng là chiến thuật.** Hạt giống thứ tư ở rất xa trạm. Đi lấy nó tốn thời gian của cả một lượt dài mà chỉ được 10 điểm.\n\n'
                    '**Quãng đường là chi phí.** Các việc nằm dọc theo lối đi, nên đi một mạch từ trái sang phải thì không phải quay lại. Kĩ sư lập lịch cho máy trong nhà máy cũng cân hai điều này: giá trị của việc và quãng đường tới việc đó.\n\n'
                    '**Tốc độ có giá của nó.** Chạy nhanh thì xong nhiều việc, nhưng động năng tăng theo bình phương vận tốc nên phanh khó hơn và dễ lệch.\n\n'
                    'Nói với học sinh: làm bài kiểm tra 45 phút, bạn làm câu dễ nhiều điểm trước, câu khó ít điểm để cuối.',
        'mucTieu': [d(30)],
        'sao': [
            {'moTa': 'Được ít nhất 30 điểm trong 150 giây'},
            {'moTa': 'Được ít nhất 70 điểm', 'dieuKien': [d(70)]},
            {'moTa': 'Được ít nhất 100 điểm, nhà nhện và nhà ốc sên còn nguyên chỗ', 'dieuKien': [d(100), {'loai': 'vatTheConNguyen', 'vatThe': [7, 8]}]},
        ],
        'goiY': goi_y('Kẻ bảng ba cột: nhiệm vụ, điểm, số giây bạn đoán. Chia điểm cho số giây rồi xếp hạng.',
                      'Nắp hầm ở ngay trước mặt: đi **30,5** rồi lùi **30,5**. Vì sao? Mũi xe cộng nửa bề dày nắp là 15,5 cm, và 46 − 15,5 = 30,5.',
                      'Một hạt giống: đi 21, hạ lồng, lùi 21, phải 180, đi 15, giơ lồng, lùi 15. Sang hạt kế tiếp: trái 90, đi 30, trái 90. **Lặp 3 lần**.',
                      'Loài chủ chốt: đi 21, hạ lồng, lùi 21, phải 90, đi 33, giơ lồng, lùi 13. Lúc này quay trái 90 là cửa sổ trời ở ngay trước mặt. Xong hết mà còn thời gian thì nhìn đồng hồ rồi quyết định có lấy hạt thứ tư không.'),
        'thoiGianToiDa': 170, 'ketThucSauGiay': 150,
    }, {
        'tenXe': 'Xe thi đấu: lồng và mũi phẳng',
        'giaiThichXe': 'Cánh tay mang lồng kéo được hạt giống và loài chủ chốt, động cơ cổng C. Khi giơ lồng, mũi xe phẳng đẩy được nắp hầm và cửa sổ trời. Một xe làm được mọi nhiệm vụ nên không phải về đổi đồ.',
        'xe': W.xe_long('#1d4ed8'), 'chuongTrinh': ct,
        'giaiThichCode': 'Xe đi một mạch từ trái sang phải: đẩy nắp hầm, lặp ba lần để trồng ba hạt giống, đưa loài chủ chốt lên bệ, rồi lùi lại đẩy cửa sổ trời. Chương trình bỏ qua hạt giống thứ tư và được 100 điểm.',
        'sao': 3,
    })


for f in (lat_da, la_may_man, may_quay, don_bay, go_day, tran_dau):
    f()
