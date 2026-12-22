# Sinh 4 bài chặng 13 "Thi túi đậu tự động" (thư mục 15-thi-tui-dau):
#   mỗi chuyến một túi, bậc cao trước, đúng màu đúng tháp, còn kịp một chuyến nữa không.
# Chạy: python3 scripts/san/tao-bai-tui-dau.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/tui-dau.json.
#
# Chỉ lấy Ý TƯỞNG từ trò chơi mùa 2026–2027 của giải robot. Đề bài, sân, số đo và luật chấm đều tự viết.
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
# Nam châm trước trục bánh 15 cm; cảm biến màu ở đầu cần trước nam châm 2 cm.
import importlib.util, itertools, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, goi_y, tron, net, chu, BIEN = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.BIEN
CAN_LAP, khoi_toi_da, can = W.CAN_LAP, W.khoi_toi_da, W.can
CHANG = '15-thi-tui-dau'
NEN, NEN2 = (206, 210, 216), (214, 218, 224)
# Đỏ ngả hồng và vàng chanh: nhìn ở khoảng cách này độ sáng chỉ chừng 40 %, đỏ cam hay vàng cam sẽ bị đọc thành nâu
DO, VANG, XANH = '#E11D48', '#F5E010', '#2563EB'
TUI = {DO: ('túi đỏ', 'red bag'), VANG: ('túi vàng', 'yellow bag'), XANH: ('túi xanh', 'blue bag')}
CAO = lambda n: round(0.8 * n - 0.1, 2)             # độ cao bậc n (cm): bậc 1 là 0,7; bậc 4 là 3,1
NAP = (0, -35)                                      # tâm vùng nạp khi xe đứng ở giữa sân
CAN_BIEN = can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable')


def nen(rong, dai):
    """Nền ô gạch xám 15 cm."""
    v = Ve(rong, dai, NEN)
    for i in range(-int(rong // 30) - 1, int(rong // 30) + 2):
        for j in range(-int(dai // 30) - 1, int(dai // 30) + 2):
            if (i + j) % 2:
                v.hop(i * 15, j * 15, 15, 15, NEN2)
    return v


def ve_nap(v, x, y):
    v.hop(x, y, 20, 16, (120, 126, 136))
    v.hop(x, y, 17, 13, (178, 184, 194))


def tui(x, y, mau, so, z0=0):
    t, e = TUI[mau]
    return dict(hop(x, y, 4.6, 3.4, 3.5, mau, {'mass': 30, 'friction': 0.6, 'restitution': 0}, z0=z0), magnetic=True, ten='%s %d' % (t, so), tenEn='%s %d' % (e, so))


def gia_cho(x, y, mau, dau=2):
    """Giá chờ ở mép sân và các túi nằm trên đó, theo thứ tự nạp."""
    n = len(mau)
    ds = [tui(round(x + (i - (n - 1) / 2) * 8, 2), y, m, dau + i, 2) for i, m in enumerate(mau)]
    return ds, dict(hop(x, y, max(8 * n + 2, 18), 7, 2, '#6B7280'), ten='giá chờ', tenEn='waiting rack')


def huong(goc, r):
    return round(r * math.sin(math.radians(goc)), 2), round(r * math.cos(math.radians(goc)), 2)


def be(goc, cao, mau, rong=14):
    """Bậc đặt túi nằm trên vòng tròn quanh giữa sân, mép trong cách tâm 33,2 cm."""
    x, y = huong(goc, 36.7)
    return dict(hop(x, y, rong, 7, cao, mau), rotationMode='degrees', rotation=[0, goc, 0])


def cho_dat(goc, ten, ten_en):
    x, y = huong(goc, 35)
    return vung(x, y, 9, ten=ten, tenEn=ten_en, an=True)


def xe(son, mau=False):
    x = W.xe_nang(son)
    if mau:
        x['co']['mau'] = True
    return x


def luu(so, ten, san, bai, mau):
    ma = '%s/%02d-%s' % (CHANG, so, ten)
    for thu in ('thu-thach', 'code-mau'):
        os.makedirs(os.path.join(W.k.k.GOC, thu, CHANG), exist_ok=True)
    W.k.luu_bai(ma, san, dict(bai, thuTu=so * 10, cheDo='nang-cao', tuiPhaiNha=True, hienTiaDo=False,
                              nguonGoc='Lấy ý từ trò chơi mùa 2026–2027 của một giải robot quốc tế cho học sinh THCS. Đề bài, sân và luật chấm tự viết.'), mau)


LAY = [['dongCoToi', 'C', 100, 360], ['dongCo', 'D', 100]]
XE_CHU = 'Thanh trượt ở mũi mang nam châm điện: động cơ C đưa lên xuống, cổng D cấp điện. Túi đậu có miếng sắt mỏng bên trong nên nam châm hút được.'
SO_DO_XE = ('Nam châm ở trước trục bánh xe **15 cm**. **Động cơ C** nâng hạ nam châm: **360°** là chạm nắp túi nằm trên sàn, **850°** là cao nhất. '
            '**Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả.')


# ---------- 1. Mỗi chuyến một túi ----------
def moi_chuyen_mot_tui():
    san = 'tui-dau-o-san'
    XN, D0, B = -28, 42, 6                          # cột xe và vùng nạp; quãng đi chuyến đầu; mỗi chuyến ngắn bớt
    X = [XN + 15 + D0 - B * i for i in range(4)]    # chỗ đặt bốn túi
    v = nen(140, 130)
    ve_nap(v, XN, NAP[1])
    x0, x1 = X[3] - 5, X[0] + 3.5
    v.hop((x0 + x1) / 2, 0, x1 - x0 + 3, 23, (185, 28, 28))
    v.hop((x0 + x1) / 2, 0, x1 - x0, 20, (248, 200, 200))
    san_phang(san, 'Sân túi đậu: ô sàn', 'Vùng nạp xám ở phía dưới bên trái, ô sàn viền đỏ ở bên phải. Giá chờ có các túi đậu nằm ở mép dưới. Sân 140 cm × 130 cm có tường.', v.im, 0.2)
    cho, gia = gia_cho(28, -52, [DO] * 3)
    vat = [tui(XN, NAP[1], DO, 1)] + cho + [gia]
    du = [{'loai': 'diemToiThieu', 'diem': 4, 'moTa': 'Cả bốn túi nằm trong ô sàn (4 điểm)'}]
    d = BIEN('quãng')
    ct = [['toc', 100], ['dongCoToi', 'C', 100, 500], ['datBien', 'quãng', D0],
          ['lap', 4, [['di', 20]] + LAY + [['dongCoToi', 'C', 100, 500], ['lui', 20], ['trai', 90], ['di', d], ['dongCoToi', 'C', 100, 360], ['dungDongCo', 'D'], ['nghi', 0.3],
                      ['dongCoToi', 'C', 100, 500], ['lui', d], ['phai', 90], ['tangBien', 'quãng', -B]]]]
    luu(1, 'moi-chuyen-mot-tui', san, {
        'tieuDe': 'Mỗi chuyến một túi', 'tieuDeEn': 'One bag per trip',
        'viTriBatDau': {'x': XN, 'y': 0, 'goc': 180}, 'vatThe': vat,
        'vung': {'nap': vung(XN, NAP[1], 17, 13, ten='vùng nạp', tenEn='load zone', an=True), 'san': vung((x0 + x1) / 2, 0, x1 - x0, 20, ten='ô sàn', tenEn='floor goal', an=True)},
        'napTui': {'vung': 'nap', 'vatThe': [1, 2, 3]}, 'diemSo': [{'vatThe': [0, 1, 2, 3], 'vung': 'san', 'diem': 1}],
        'ketThucSauGiay': 95, 'soDo': ['thoiGian', 'quangDuong'],
        'deBai': 'Luật thi: mỗi chuyến xe chỉ được mang **một túi đậu**. Hãy chở **bốn túi** từ **vùng nạp** (ô xám) sang **ô sàn** (viền đỏ) trong **95 giây**. Mỗi túi nằm trong ô sàn được **1 điểm**. Túi còn dính nam châm thì chưa có điểm.\n\n'
                 'Vùng nạp lúc nào cũng chỉ có **một túi**. Khi xe đã lấy túi và lùi ra xa, **người nạp** mới đặt túi kế tiếp vào đúng chỗ cũ.\n\n'
                 '**Số đo**: xe đang nhìn xuống vùng nạp, đi tới **20 cm** thì nam châm ở ngay trên túi. Từ chỗ xuất phát, ô sàn ở bên **trái của xe**. Đi về phía đó **42 cm** thì túi nằm sát mép trong cùng của ô.\n\n'
                 + SO_DO_XE + ' Góc **500°** là đủ cao để túi khỏi quệt sàn.\n\n'
                 'Nếu chuyến nào cũng đi 42 cm thì túi thứ hai sẽ gặp chuyện gì?',
        'nguyenLi': '**Việc lặp lại có chu kì.** Lấy, chở, nhả, quay về: xe trở lại đúng chỗ cũ, đúng hướng cũ. Thời gian một vòng gọi là **chu kì** T. Số chuyến làm được trong thời gian t là phần nguyên của t : T. Chu kì 20 giây thì 95 giây được 4 chuyến. Muốn thêm điểm, bạn bớt động tác thừa trong **một** vòng, mọi vòng sau đều nhanh theo. Ví dụ: nâng túi lên 500° là đủ, đừng nâng tới 850°.\n\n'
                    '**Xếp từ trong ra ngoài.** Hai vật không thể ở cùng một chỗ. Túi đầu đặt xa nhất, mỗi túi sau gần hơn **6 cm**: 42, 36, 30, 24. Đây là **dãy số cách đều**, chỉ cần một biến giảm dần là đủ.\n\n'
                    '**Vì sao phải ngắt điện rồi mới nâng?** Nam châm điện chỉ có từ tính khi có dòng điện chạy trong cuộn dây. Còn điện mà nâng lên thì nó mang túi theo.\n\n'
                    'Nói với học sinh: xếp ghế vào hội trường thì xếp hàng trong cùng trước. Xếp hàng ngoài trước là tự chặn lối của mình.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 2, 'moTa': 'Ít nhất hai túi nằm trong ô sàn (2 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất hai túi nằm trong ô sàn'},
            {'moTa': 'Cả bốn túi nằm trong ô sàn', 'dieuKien': du},
            {'moTa': 'Cả bốn túi, có vòng lặp và biến, tối đa 18 khối', 'dieuKien': du + [CAN_LAP, CAN_BIEN, khoi_toi_da(18)]},
        ],
        'goiY': goi_y('Làm một chuyến trước. Kể bằng lời: tới gần, hạ nam châm, hút, nâng, lùi, quay, chở đi, hạ, nhả, nâng, lùi, quay về.',
                      'Lúc đầu nam châm ở thấp, phải nâng C lên **500** trước khi đi tới, kẻo húc đổ túi. Lấy túi: đi 20, C tới 360, D 100 %, C tới 500, lùi 20.',
                      'Đặt túi: quay trái 90, đi 42, C tới 360, dừng D, chờ 0,3 giây, C tới 500, lùi 42, quay phải 90. Xe lại nhìn xuống vùng nạp.',
                      'Đặt biến **quãng** = 42. **Lặp 4 lần** cả chuyến, thay hai số 42 bằng **quãng**, cuối vòng tăng quãng thêm **−6**.'),
        'thoiGianToiDa': 110,
    }, {
        'tenXe': 'Xe chở túi có nam châm điện', 'giaiThichXe': XE_CHU, 'xe': xe('#c62828'), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp là một chuyến và kết thúc ở đúng chỗ xuất phát. Biến "quãng" bắt đầu từ 42, mỗi chuyến bớt 6, nên túi sau nằm ngay trước túi trước.',
        'sao': 3,
    })


# ---------- 2. Bậc cao trước ----------
def bac_cao_truoc():
    san = 'tui-dau-kim-tu-thap'
    GOC = lambda n: 60 + 40 * n                     # góc quay phải từ vùng nạp tới bậc n
    DIEM = {1: 3, 2: 6, 3: 12, 4: 16}
    v = nen(140, 140)
    ve_nap(v, *NAP)
    for n in range(1, 5):
        g = 180 + GOC(n)
        net(v, [huong(g, 14), huong(g, 31)], (150, 156, 166), 0.8)
        chu(v, *huong(g, 47), str(DIEM[n]), (60, 66, 78), 7)
    tron(v, 0, 0, 5, (150, 156, 166))
    san_phang(san, 'Sân túi đậu: bốn bậc', 'Bốn bậc cao dần xếp quanh giữa sân từ trái sang phải, số điểm ghi ở phía sau. Vùng nạp xám ở phía dưới. Sân 140 cm × 140 cm có tường.', v.im, 0.2)
    cho, gia = gia_cho(42, -56, [DO] * 3)
    vat = [tui(*NAP, VANG, 1)] + cho + [gia] + [dict(be(180 + GOC(n), CAO(n), VANG if n == 4 else '#F87171'), ten='bậc %d' % n, tenEn='step %d' % n) for n in range(1, 5)]
    vg = {'bac%d' % n: cho_dat(180 + GOC(n), 'bậc %d' % n, 'step %d' % n) for n in range(1, 5)}
    vg['nap'] = vung(*NAP, 17, 13, ten='vùng nạp', tenEn='load zone', an=True)
    diem = [{'vatThe': [0, 1, 2, 3] if n < 4 else 0, 'vung': 'bac%d' % n, 'diem': DIEM[n]} for n in range(1, 5)]
    b = BIEN('bậc')
    ct = [['toc', 100], ['dongCoToi', 'C', 100, 500], ['datBien', 'bậc', 4],
          ['lap', 3, [['di', 20]] + LAY + [['dongCoToi', 'C', 100, 850], ['lui', 20], ['phai', ['+', 60, ['*', 40, b]]], ['di', 20], ['dongCoToi', 'C', 100, ['+', 355, ['*', 115, b]]],
                      ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['trai', ['+', 60, ['*', 40, b]]], ['tangBien', 'bậc', -1]]]]
    luu(2, 'bac-cao-truoc', san, {
        'tieuDe': 'Bậc cao trước', 'tieuDeEn': 'Top step first',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 180}, 'vatThe': vat, 'vung': vg,
        'napTui': {'vung': 'nap', 'vatThe': [1, 2, 3]}, 'diemSo': diem, 'ketThucSauGiay': 75, 'soDo': ['thoiGian', 'quayThan'],
        'deBai': 'Bốn bậc cho số điểm khác nhau: bậc 1 được **3**, bậc 2 được **6**, bậc 3 được **12**, bậc 4 được **16** điểm. Xe chỉ có **75 giây**, không đủ để đặt cả bốn bậc. Bạn chọn đặt bậc nào trước?\n\n'
                 '**Luật**: mỗi chuyến một túi, mỗi bậc chỉ đủ chỗ cho **một túi**. Bậc 4 (vàng) chỉ nhận **túi vàng**. Túi đầu tiên ở vùng nạp là túi vàng, các túi sau đều đỏ. Túi vàng đặt bậc nào cũng có điểm.\n\n'
                 '**Số đo**: xe ở giữa sân, nhìn xuống vùng nạp. Vùng nạp và cả bốn bậc đều cách như nhau: đi tới **20 cm** là nam châm ở đúng chỗ. Từ hướng vùng nạp, quay phải **100°** là nhìn thấy bậc 1, mỗi bậc kế tiếp thêm **40°**.\n\n'
                 + SO_DO_XE + ' Muốn đặt lên bậc 1, C dừng ở **470°**. Mỗi bậc kế tiếp cao thêm 0,8 cm, tức là thêm **115°**.\n\n'
                 'Hãy viết hai công thức: quay bao nhiêu độ và nâng tới góc nào để tới **bậc n**?',
        'nguyenLi': '**Khi thiếu thời gian, thứ tự quyết định điểm số.** Mỗi chuyến tốn gần như bằng nhau, khoảng 20 giây, nên 75 giây chỉ đủ ba chuyến. Đi từ thấp lên: 3 + 6 + 12 = **21**. Đi từ cao xuống: 16 + 12 + 6 = **34**. Khi các việc tốn thời gian như nhau, hãy làm việc nhiều điểm nhất trước. Cách chọn đó gọi là **thuật toán tham lam**, và ở đây nó cho kết quả tốt nhất.\n\n'
                    '**Hai hàm bậc nhất của cùng một biến.** Góc quay = 60 + 40 × n. Góc của động cơ C = 355 + 115 × n. Thử với n = 1: 100° và 470°. Chỉ cần đổi n là xe biết cả hướng lẫn độ cao.\n\n'
                    '**115° là 0,8 cm vì sao?** Bánh răng quay một vòng 360° đẩy thanh trượt lên 2,51 cm. Vậy 0,8 cm ứng với 360 × 0,8 : 2,51 ≈ 115°.\n\n'
                    '**Đặt càng cao càng tốn công.** Đưa túi 30 g lên thêm 3,1 cm cần công A = P × h ≈ 0,3 N × 0,031 m ≈ **0,009 J**. Phần công đó thành **thế năng** của túi.\n\n'
                    'Nói với học sinh: còn 15 phút là nộp bài mà còn ba câu 3 điểm, 2 điểm và 1 điểm, câu nào cũng làm mất 7 phút. Bạn làm câu nào trước?',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 12, 'moTa': 'Được ít nhất 12 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 12 điểm'},
            {'moTa': 'Được ít nhất 28 điểm', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 28}]},
            {'moTa': 'Được 34 điểm, có vòng lặp và biến', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 34}, CAN_LAP, CAN_BIEN]},
        ],
        'goiY': goi_y('Bấm giờ một chuyến. 75 giây được mấy chuyến? Với chừng đó chuyến, bạn chọn những bậc nào?',
                      'Lấy túi: C tới 500, đi 20, C tới 360, D 100 %, C tới **850**, lùi 20. Phải nâng cao hơn mọi bậc rồi mới tới gần bậc.',
                      'Đặt túi vàng lên bậc 4: quay phải **220**, đi 20, C tới **815**, dừng D, chờ 0,3 giây, C tới 850, lùi 20, quay trái 220.',
                      'Đặt biến **bậc** = 4. **Lặp 3 lần**: thay 220 bằng **60 + 40 × bậc**, thay 815 bằng **355 + 115 × bậc**, cuối vòng tăng bậc thêm **−1**.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe lên bậc có nam châm điện', 'giaiThichXe': XE_CHU + ' Con quay giúp quay đúng góc tới từng bậc.', 'xe': xe('#ef6c00'), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "bậc" đi 4, 3, 2: làm việc nhiều điểm trước. Hai công thức đổi số bậc thành góc quay của xe và góc của động cơ C.',
        'sao': 3,
    })


# ---------- 3. Đúng màu, đúng tháp ----------
def dung_mau_dung_thap():
    san = 'tui-dau-ba-thap'
    THAP = [(DO, 120, 3, 'tháp đỏ', 'red tower'), (VANG, 180, 4, 'tháp vàng', 'yellow tower'), (XANH, 240, 3, 'tháp xanh', 'blue tower')]
    v = nen(140, 140)
    ve_nap(v, *NAP)
    for m, g, _, _, _ in THAP:
        rgb = tuple(int(m[i:i + 2], 16) for i in (1, 3, 5))
        net(v, [huong(180 + g, 14), huong(180 + g, 31)], rgb, 1.4)
        tron(v, *huong(180 + g, 50), 5, rgb)
    tron(v, 0, 0, 5, (150, 156, 166))
    san_phang(san, 'Sân túi đậu: ba tháp màu', 'Tháp đỏ, tháp vàng, tháp xanh xếp quanh giữa sân, tháp vàng cao nhất ở chính giữa. Vùng nạp xám ở phía dưới. Sân 140 cm × 140 cm có tường.', v.im, 0.2)
    thap = [dict(be(180 + g, CAO(n), m, 16), ten=t, tenEn=e) for m, g, n, t, e in THAP]
    mau = [DO, VANG, XANH]

    def ban(tt):
        """tt: thứ tự màu; trong vatThe luôn ghi đỏ, vàng, xanh để chấm, chỗ nằm mới đổi."""
        cho = [NAP + (0,), (38, -56, 2), (46, -56, 2)]
        return {'vatThe': [tui(*cho[tt.index(i)][:2], mau[i], 1, cho[tt.index(i)][2]) for i in range(3)], 'napTui': {'vung': 'nap', 'vatThe': [4 + i for i in tt[1:]]}}
    ds = [ban(t) for t in itertools.permutations(range(3))]
    vat = [dict(hop(42, -56, 18, 7, 2, '#6B7280'), ten='giá chờ', tenEn='waiting rack')] + thap
    vg = {'thap%d' % i: cho_dat(180 + g, t, e) for i, (_, g, _, t, e) in enumerate(THAP)}
    vg['nap'] = vung(*NAP, 17, 13, ten='vùng nạp', tenEn='load zone', an=True)
    ct = [['toc', 100], ['dongCoToi', 'C', 100, 420],
          ['lap', 3, [['di', 18],
                      ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'góc', 120], ['datBien', 'cao', 700]],
                       [['neu', ['mau', 'GIUA', 'BLUE'], [['datBien', 'góc', 240], ['datBien', 'cao', 700]], [['datBien', 'góc', 180], ['datBien', 'cao', 815]]]]],
                      ['di', 2]] + LAY + [['dongCoToi', 'C', 100, 850], ['lui', 20], ['phai', BIEN('góc')], ['di', 20], ['dongCoToi', 'C', 100, BIEN('cao')],
                      ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['trai', BIEN('góc')], ['dongCoToi', 'C', 100, 420]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Cả ba túi đúng tháp (40 điểm)'}]
    luu(3, 'dung-mau-dung-thap', san, {
        'tieuDe': 'Đúng màu, đúng tháp', 'tieuDeEn': 'Right colour, right tower',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 180}, 'vatThe': vat, 'bienThe': ds, 'vung': vg,
        'diemSo': [{'vatThe': 4, 'vung': 'thap0', 'diem': 12}, {'vatThe': 5, 'vung': 'thap1', 'diem': 16}, {'vatThe': 6, 'vung': 'thap2', 'diem': 12}],
        'ketThucSauGiay': 95, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Người nạp đưa **ba túi**: đỏ, vàng, xanh, nhưng mỗi lần bấm Chạy là một **thứ tự khác**. Xe phải tự nhìn màu rồi đặt túi lên **tháp cùng màu**. Tháp đỏ và tháp xanh được **12 điểm**, tháp vàng cao nhất được **16 điểm**. Đặt sai tháp thì không có điểm. Bạn có **95 giây**.\n\n'
                 '**Số đo**: xe ở giữa sân, nhìn xuống vùng nạp. Từ hướng đó, quay phải **120°** là thấy tháp đỏ, **180°** là tháp vàng, **240°** là tháp xanh. Vùng nạp và ba tháp đều cách như nhau: đi tới **20 cm** là nam châm ở đúng chỗ.\n\n'
                 '**Cảm biến màu** ở đầu cần nhìn thẳng xuống, đứng trước nam châm **2 cm**. Vì vậy đi tới **18 cm** thì cảm biến ở ngay trên túi, đi thêm **2 cm** thì tới lượt nam châm. Lúc nhìn màu, để C ở **420°**.\n\n'
                 + SO_DO_XE + ' Đặt lên tháp đỏ và tháp xanh thì C dừng ở **700°**, tháp vàng thì **815°**.',
        'nguyenLi': '**Một câu hỏi về màu, hai con số trả lời.** Ba đường đi chỉ khác nhau ở **góc quay** và **độ cao**. Đọc màu xong, cất hai con số đó vào hai biến *góc* và *cao*. Từ đó về sau, mọi túi dùng chung một dãy lệnh. Người lập trình gọi đây là **tách dữ liệu khỏi thao tác**.\n\n'
                    '**Ba màu chỉ cần hai câu hỏi.** Có đỏ không? Không thì có xanh không? Không nữa thì chắc chắn là vàng. Muốn phân biệt n loại thì cần nhiều nhất n − 1 câu hỏi có hoặc không.\n\n'
                    '**Vì sao phải nhìn gần?** Cảm biến chiếu đèn trắng xuống rồi đo ánh sáng đỏ, lục, lam dội về. Càng xa thì ánh sáng dội về càng yếu, gần theo quy luật **nghịch đảo bình phương khoảng cách**: xa gấp đôi thì chỉ còn khoảng một phần tư. Túi vàng dội cả đỏ lẫn lục, túi đỏ chỉ dội đỏ.\n\n'
                    '**Quay về đúng chỗ cũ.** Quay phải *góc* rồi quay trái *góc* thì tổng bằng 0. Xe lại nhìn xuống vùng nạp, sẵn sàng cho túi sau.\n\n'
                    'Nói với học sinh: người phát thư đọc địa chỉ một lần, rồi việc đạp xe, bấm chuông, đưa thư thì nhà nào cũng như nhau.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 12, 'moTa': 'Ít nhất một túi đúng tháp (12 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một túi đúng tháp'},
            {'moTa': 'Cả ba túi đúng tháp', 'dieuKien': du},
            {'moTa': 'Cả ba túi đúng tháp, có vòng lặp và biến, tối đa 26 khối', 'dieuKien': du + [CAN_LAP, CAN_BIEN, khoi_toi_da(26)]},
        ],
        'goiY': goi_y('Viết ra giấy đường đi cho túi đỏ và cho túi vàng. Hai dãy lệnh khác nhau ở những con số nào?',
                      'Nhìn màu: C tới 420, đi 18, rồi mới hỏi màu. Sau đó đi 2, C tới 360, D 100 %, C tới 850, lùi 20.',
                      '**Nếu** thấy đỏ: góc = 120, cao = 700. **Không thì**, nếu thấy xanh dương: góc = 240, cao = 700. **Không thì**: góc = 180, cao = 815.',
                      'Đặt túi: quay phải **góc**, đi 20, C tới **cao**, dừng D, chờ 0,3 giây, C tới 850, lùi 20, quay trái **góc**, C về 420. **Lặp 3 lần**.'),
        'thoiGianToiDa': 110,
    }, {
        'tenXe': 'Xe nhìn màu có nam châm điện', 'giaiThichXe': XE_CHU + ' Cảm biến màu ở đầu cần nhìn thẳng xuống túi.', 'xe': xe('#1565c0', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Hai khối "nếu" đổi màu túi thành hai con số: góc quay và độ cao. Phần lấy, chở, đặt và quay về dùng chung cho mọi màu.',
        'sao': 3,
    })


# ---------- 4. Còn kịp một chuyến nữa không? ----------
HET, CHUYEN = 105, 33                               # giây: cả lượt thi; một chuyến lâu nhất
CHAM = 26                                           # giây người nạp chậm tay (xe đi đặt túi rồi quay lại mất chừng 16 giây)


def con_kip_khong():
    san = 'tui-dau-canh-gio'
    GOC = [120 + 30 * i for i in range(5)]
    v = nen(140, 140)
    ve_nap(v, *NAP)
    for i, g in enumerate(GOC):
        net(v, [huong(180 + g, 14), huong(180 + g, 31)], (150, 156, 166), 0.8)
        chu(v, *huong(180 + g, 47), str(i + 1), (60, 66, 78), 6)
    v.hop(0, 0, 20, 20, (34, 160, 80))
    v.hop(0, 0, 17, 17, (196, 236, 206))
    san_phang(san, 'Sân túi đậu: canh đồng hồ', 'Năm chỗ đặt cùng độ cao xếp thành vòng cung phía trên, đánh số từ trái sang phải. Ô nghỉ màu xanh ở giữa sân, vùng nạp xám ở phía dưới. Sân 140 cm × 140 cm có tường.', v.im, 0.2)
    cho, gia = gia_cho(42, -56, [DO] * 4)
    vat = [tui(*NAP, DO, 1)] + cho + [gia] + [dict(be(180 + g, CAO(3), '#F87171', 16), ten='chỗ đặt %d' % (i + 1), tenEn='spot %d' % (i + 1)) for i, g in enumerate(GOC)]
    vg = {'cho%d' % (i + 1): cho_dat(180 + g, 'chỗ đặt %d' % (i + 1), 'spot %d' % (i + 1)) for i, g in enumerate(GOC)}
    vg['nap'] = vung(*NAP, 17, 13, ten='vùng nạp', tenEn='load zone', an=True)
    vg['nghi'] = vung(0, 0, 17, ten='ô nghỉ', tenEn='rest square', an=True)
    g = BIEN('góc')
    nap = lambda c: {'napTui': {'vung': 'nap', 'vatThe': [1, 2, 3, 4], 'cho': c}}
    ct = [['dongHo0'], ['toc', 100], ['dongCoToi', 'C', 100, 420], ['datBien', 'góc', GOC[0]],
          ['lapDen', ['>', ['dh'], HET - CHUYEN], [['di', 18], ['cho', ['mau', 'GIUA', 'RED']], ['di', 2]] + LAY + [['dongCoToi', 'C', 100, 850], ['lui', 20], ['phai', g], ['di', 20],
              ['dongCoToi', 'C', 100, 700], ['dungDongCo', 'D'], ['nghi', 0.3], ['dongCoToi', 'C', 100, 850], ['lui', 20], ['trai', g], ['dongCoToi', 'C', 100, 420], ['tangBien', 'góc', 30]]]]
    xong = {'loai': 'xongTrongKhoang', 'tu': HET - CHUYEN, 'den': HET - 0.5, 'moTa': 'Tự dừng trước khi hết giờ, không bỏ phí quá %d giây' % CHUYEN}
    luu(4, 'con-kip-mot-chuyen-khong', san, {
        'tieuDe': 'Còn kịp một chuyến nữa không?', 'tieuDeEn': 'Time for one more trip?',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 180}, 'vatThe': vat, 'vung': vg,
        'bienThe': [nap(c) for c in ([0] * 4, [CHAM] * 4, [0, CHAM, 0, CHAM], [CHAM, 0, CHAM, 0], [1] * 4)],
        'diemSo': [{'vatThe': [0, 1, 2, 3, 4], 'vung': 'cho%d' % i, 'diem': 12} for i in range(1, 6)],
        'ketThucSauGiay': HET, 'soDo': ['thoiGian', 'mauGiua'],
        'deBai': 'Lượt thi dài **105 giây**. Mỗi túi đỏ đặt lên bậc được **12 điểm**. Hãy đặt **càng nhiều túi càng tốt**, nhưng khi hết giờ xe phải **đứng yên trong ô nghỉ** (ô xanh giữa sân) và không còn túi nào dính trên nam châm.\n\n'
                 'Người nạp lúc nhanh lúc chậm. Có túi được đặt ngay, có túi xe phải **đứng chờ**. Mỗi lần bấm Chạy lại khác, nên không thể biết trước được mấy chuyến. Một chuyến mất khoảng **23 giây**, gặp lúc người nạp chậm thì tới **33 giây**.\n\n'
                 '**Số đo**: từ hướng vùng nạp, quay phải **120°** là thấy chỗ đặt số 1, mỗi chỗ kế tiếp thêm **30°**. Mỗi chỗ chỉ đủ cho một túi. Mọi chỗ đều cách như nhau: đi tới **20 cm** là nam châm ở đúng chỗ, C dừng ở **700°**.\n\n'
                 '**Cảm biến màu** ở trước nam châm **2 cm**. Đi tới **18 cm** với C ở **420°** rồi **chờ đến khi thấy màu đỏ**: lúc đó túi đã nằm sẵn. Đi thêm **2 cm** thì lấy túi.\n\n'
                 + SO_DO_XE + '\n\n'
                 'Trước mỗi chuyến, xe phải tự hỏi: thời gian còn lại có đủ không?',
        'nguyenLi': '**Quyết định dựa trên thời gian còn lại.** Còn lại = 105 − đồng hồ. Chỉ đi tiếp khi thời gian còn lại lớn hơn thời gian của **chuyến chậm nhất**, tức là khi đồng hồ chưa quá 105 − 33 = **72**. Lấy trường hợp xấu nhất để tính gọi là chừa **hệ số an toàn**. Tính theo chuyến nhanh 23 giây thì có lượt xe đang giữ túi giữa đường mà hết giờ.\n\n'
                    '**Vì sao "lặp 3 lần" không ổn?** Người nạp nhanh thì đủ giờ cho bốn chuyến, người nạp chậm thì chỉ ba. Số lần lặp thay đổi theo tình huống, nên phải dùng **lặp lại đến khi**. Vòng lặp đếm trước số lần hợp với việc chắc chắn, vòng lặp có điều kiện hợp với việc chưa biết trước.\n\n'
                    '**Đồng hồ trong bộ điều khiển** đếm dao động của một tinh thể **thạch anh**. Mạch của xe dùng tinh thể rung khoảng 40 triệu lần mỗi giây, nên mỗi phút nó chỉ sai vài phần nghìn giây.\n\n'
                    '**Tàu vũ trụ cũng tính như vậy.** Trước khi rời trạm, kĩ sư tính nhiên liệu cho trường hợp xấu nhất. Không đủ thì hoãn, dù chuyến bay bình thường chỉ cần ít hơn.\n\n'
                    'Nói với học sinh: còn 10 phút vào học, đi mua bánh mất 6 phút, hôm nào đông thì 12 phút. Bạn có đi không?',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 24, 'moTa': 'Đặt được ít nhất hai túi (24 điểm)'}],
        'sao': [
            {'moTa': 'Đặt được ít nhất hai túi'},
            {'moTa': 'Đứng trong ô nghỉ trước khi hết giờ, không giữ túi nào', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'nghi'}, {'loai': 'thoiGianDuoi', 'giay': HET - 0.5}]},
            {'moTa': 'Không bỏ phí chuyến nào: tự dừng sau giây %d và trước giây %d' % (HET - CHUYEN, HET), 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'nghi'}, xong]},
        ],
        'goiY': goi_y('Dùng đồng hồ bấm giờ một chuyến nhanh và một chuyến chậm. Chuyến nào quyết định lúc phải dừng?',
                      'Một chuyến: đi 18, **chờ đến khi thấy đỏ**, đi 2, C tới 360, D 100 %, C tới 850, lùi 20, quay phải góc, đi 20, C tới 700, dừng D, chờ 0,3 giây, C tới 850, lùi 20, quay trái góc, C về 420.',
                      'Biến **góc** bắt đầu từ 120, sau mỗi chuyến tăng thêm 30. Nhờ vậy túi sau không đặt chồng lên túi trước.',
                      'Đặt lại đồng hồ ở đầu chương trình. Dùng **lặp lại đến khi đồng hồ > 72** bao quanh cả chuyến. Hết vòng lặp thì xe đang đứng sẵn trong ô nghỉ.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe canh giờ có nam châm điện', 'giaiThichXe': XE_CHU + ' Cảm biến màu ở đầu cần cho biết túi đã được đặt vào vùng nạp chưa.', 'xe': xe('#2e7d32', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp chỉ bắt đầu một chuyến mới khi đồng hồ chưa quá 72 giây, tức là còn ít nhất 33 giây, đủ cho chuyến chậm nhất. Khối "chờ đến khi" đợi người nạp đặt túi.',
        'sao': 3,
    })


for f in (moi_chuyen_mot_tui, bac_cao_truoc, dung_mau_dung_thap, con_kip_khong):
    f()
