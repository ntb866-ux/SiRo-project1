# Sinh 5 bài của chặng 12 "Luyện thi Sáng tạo Robotics": hành khách bí ẩn, chuyến nào cũng chở khách (chung kết R2);
# đẩy hàng cấm, cân hàng bằng đòn bẩy, kho hàng thông minh (vòng loại mô phỏng).
# Chạy: python3 scripts/san/tao-bai-sang-tao-robotics.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/sang-tao-robotics.json.
#
# Chỉ lấy Ý TƯỞNG nhiệm vụ của đề thi. Đề bài, sân, số đo và luật chấm đều tự viết.
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, tam, san_phang, goi_y, net, chu, tru, tron = W.Ve, W.vung, W.hop, W.tam, W.san_phang, W.goi_y, W.net, W.chu, W.tru, W.tron
BIEN, GIO, HA, CAN_LAP, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.khoi_toi_da
CHANG = '14-sang-tao-robotics'
NEN_TOI, LOI, LUOI = (44, 44, 50), (206, 210, 216), (226, 229, 233)
CAN_LAP_DEN = W.can(['controls_whileUntil'], 'lặp cho đến khi', 'repeat until')
# Bốn màu cảm biến màu nhìn xa đọc chắc trên nền tối
MAU = [('RED', '#E11D48', 'đỏ', 'red'), ('GREEN', '#16C016', 'xanh lá', 'green'),
       ('BLUE', '#2563EB', 'xanh dương', 'blue'), ('YELLOW', '#FACC15', 'vàng', 'yellow')]
RGB = [tuple(int(m[1][i:i + 2], 16) for i in (1, 3, 5)) for m in MAU]


def luu(so, ten, san, bai, mau):
    ma = '%s/%02d-%s' % (CHANG, so, ten)
    for thu in ('thu-thach', 'code-mau'):
        os.makedirs(os.path.join(W.k.k.GOC, thu, CHANG), exist_ok=True)
    W.k.luu_bai(ma, san, dict(bai, thuTu=10 * so, cheDo='nang-cao', hienTiaDo=False,
                              nguonGoc='Lấy ý từ một nhiệm vụ bảng R2 của cuộc thi Sáng tạo Robotics toàn quốc 2026. Đề bài, sân và luật chấm tự viết.'),
                dict(mau, sao=3))


def khach(m, x, y):
    return tru(x, y, 4.6, 3.6, MAU[m][1], W.KEO_DUOC, ('khách ' + MAU[m][2], MAU[m][3] + ' passenger'))


def doi_mau(bien):
    """Bốn màu thành số 0–3 (đỏ, xanh lá, xanh dương, vàng) bằng ba khối "nếu … không thì" lồng nhau."""
    xet = [['datBien', bien, 3]]
    for i in (2, 1, 0):
        xet = [['neu', ['mau', 'GIUA', MAU[i][0]], [['datBien', bien, i]], xet]]
    return xet


# ---------- 1. Hành khách bí ẩn: tìm kiếm tuần tự ----------
def hanh_khach_bi_an():
    san = 'str-ga-trung-tam'
    X0, O, YK = -66, 36, 45
    COT = [X0 + O * i for i in range(5)]
    v = Ve(210, 150, LUOI)
    v.hop(0, YK + 3, 210, 46, NEN_TOI)
    v.hop(0, 0, 210, 26, LOI)
    v.hop(X0, YK, 13, 13, (250, 204, 21))
    v.hop(X0, YK, 10.5, 10.5, NEN_TOI)
    for i, c in enumerate(COT[1:]):
        v.hop(c, YK, 9, 9, (72, 72, 80))
        chu(v, c, -20, str(i + 1), (90, 96, 108), 7)
    v.hop(X0 - 20, 0, 25, 25, (22, 130, 70))
    v.hop(X0 - 20, 0, 22, 22, (187, 230, 200))
    v.hop(X0, 0, 15, 15, (240, 244, 248))
    chu(v, X0 - 20, -20, 'GA', (22, 110, 60), 7)
    san_phang(san, 'Ga trung tâm', 'Bên trái là ga trung tâm (ô xanh lá nhạt). Phía trước chỗ xe đứng có thẻ chỉ định màu trong khung vàng. Dọc lối đi về bên phải có bốn trạm, mỗi trạm một hành khách. Sân 210 cm × 150 cm có tường.', v.im, 0.2)

    def ban(chon, tram, khac):
        """chon: màu được gọi; tram: trạm (1–4) của khách đó; khac: màu ở ba trạm còn lại"""
        vat = [khach(chon, COT[tram], YK)]
        vat += [khach(m, COT[t], YK) for t, m in zip([t for t in (1, 2, 3, 4) if t != tram], khac)]
        vat.append(dict(tru(X0, YK, 4.6, 3.6, MAU[chon][1], {'mass': 100, 'friction': 0.9, 'restitution': 0}, ('thẻ chỉ định', 'call card'))))
        return {'vatThe': vat}
    ds = [ban(0, 3, (1, 2, 3)), ban(3, 2, (2, 0, 1)), ban(2, 4, (3, 1, 0)), ban(1, 1, (0, 3, 2)), ban(3, 4, (1, 0, 2))]
    ct = [GIO, ['toc', 70], ['di', 21]] + doi_mau('cần') + [
        ['lui', 21], ['datBien', 'thấy', -1], ['datBien', 'trạm', 0],
        ['lapDen', ['=', BIEN('thấy'), BIEN('cần')], [['phai', 90], ['di', O], ['trai', 90], ['tangBien', 'trạm', 1], ['di', 21]] + doi_mau('thấy') + [['lui', 21]]],
        ['di', 28], HA, ['lui', 28], ['trai', 90], ['di', ['*', O, BIEN('trạm')]], GIO, ['lui', 17]]
    dung = {'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'ga', 'moTa': 'Đúng hành khách được gọi về tới ga'}
    luu(1, 'hanh-khach-bi-an', san, {
        'tieuDe': 'Hành khách bí ẩn', 'tieuDeEn': 'The mystery passenger',
        'viTriBatDau': {'x': X0, 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ds, 'soDo': ['mauGiua', 'quangDuong', 'thoiGian'],
        'vung': {'ga': vung(X0 - 20, 0, 23, ten='ga trung tâm', tenEn='central station', an=True)},
        'deBai': 'Ga trung tâm vừa phát một **thẻ chỉ định** màu (trong khung vàng, ngay trước xe). Ở bốn trạm dọc đường có **bốn hành khách** bốn màu khác nhau. Hãy tìm hành khách **cùng màu với thẻ** và đón về **ga** (ô xanh lá nhạt bên trái).\n\n'
                 'Mỗi lần bấm Chạy, màu thẻ và chỗ đứng của các hành khách lại **đổi**. Đừng đụng vào những người không được gọi.\n\n'
                 '**Số đo**: xe đứng ở lối đi, nhìn thẳng vào thẻ. Bốn trạm nằm bên phải, cách nhau **36 cm**. Thẻ và các hành khách đều cách lối đi **45 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (động cơ cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** đọc rõ khi xe đi tới **21 cm**, đi thêm **7 cm** thì khách nằm trong lồng.',
        'nguyenLi': '**Tìm kiếm tuần tự.** Xe không biết trước khách đứng ở đâu, nên hỏi lần lượt từng trạm: "có phải bạn không?". Gặp đúng thì dừng. May thì tìm 1 lần, xui thì 4 lần, trung bình (1 + 2 + 3 + 4) : 4 = **2,5 lần**. Khối "lặp cho đến khi" hợp với việc này, vì ta biết **điều kiện dừng** mà không biết trước **số lần**.\n\n'
                    '**Hai biến, hai việc.** Biến **cần** nhớ màu của thẻ từ đầu đến cuối. Biến **trạm** đếm xe đã qua bao nhiêu trạm. Lúc về, quãng đường là **36 × trạm**, không cần đoán.\n\n'
                    '**Cảm biến màu** phát ánh sáng trắng rồi đo phần đỏ, lục, lam dội lại. Vật đỏ hấp thụ lục và lam, vật vàng phản xạ cả đỏ lẫn lục. Đổi màu thành số thì xe so sánh hai màu bằng một phép "=".\n\n'
                    'Nói với học sinh: bạn ra sân bay đón người lạ, tay cầm bảng tên. Bạn nhìn từng người đi ra, so với bảng, đúng người thì thôi không nhìn nữa.',
        'mucTieu': [dung],
        'sao': [
            {'moTa': 'Đón đúng hành khách về ga'},
            {'moTa': 'Ba hành khách còn lại vẫn đứng nguyên chỗ', 'dieuKien': [{'loai': 'vatTheConNguyen', 'vatThe': [1, 2, 3]}]},
            {'moTa': 'Dùng khối "lặp cho đến khi", xong trong 100 giây', 'dieuKien': [CAN_LAP_DEN, {'loai': 'thoiGianDuoi', 'giay': 100}]},
        ],
        'goiY': goi_y('Xe phải nhớ điều gì sau khi nhìn thẻ? Nhớ bằng cách nào khi thẻ đã ở xa?',
                      'Đi 21 rồi đổi màu thành số bằng các khối nếu: đỏ là 0, xanh lá là 1, xanh dương là 2, còn lại là 3. Cất vào biến **cần**, rồi lùi 21.',
                      'Đặt **thấy** = −1, **trạm** = 0. **Lặp cho đến khi thấy = cần**: quay phải 90, đi 36, quay trái 90, tăng trạm 1, đi 21, đọc màu vào biến **thấy**, lùi 21.',
                      'Ra khỏi vòng lặp là xe đang đứng trước đúng người: đi 28, hạ lồng, lùi 28, quay trái 90, đi **36 × trạm**, giơ lồng, lùi 17.'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe đón khách: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn chúc xuống, thấy màu trước khi lồng trùm lên.',
        'xe': W.xe_long('#0f766e', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "cần" giữ màu của thẻ. Vòng lặp đi từng trạm tới khi màu thấy được bằng màu cần tìm. Biến "trạm" cho biết phải về bao xa.',
    })


# ---------- 2. Chuyến nào cũng chở khách: chu trình hoán vị ----------
def chuyen_nao_cung_cho():
    san = 'str-bon-dia-diem'
    COT, Y = [-60, -20, 20, 60], 45
    TEN = ['TRIỂN LÃM', 'SÂN BÓNG', 'SÂN BAY', 'BẾN TÀU']
    v = Ve(190, 160, LUOI)
    v.hop(0, Y + 5, 190, 48, NEN_TOI)
    v.hop(0, 0, 190, 26, LOI)
    for i, c in enumerate(COT):
        v.hop(c, Y, 9, 9, (72, 72, 80))
        v.hop(c, -Y, 25, 25, (90, 96, 108))
        v.hop(c, -Y, 22, 22, RGB[i])
        chu(v, c, -Y - 21, TEN[i], (70, 76, 88), 3.6)
        chu(v, c, Y + 22, str(i), (226, 229, 233), 7)
        net(v, [(c, -13), (c, 13)], (190, 194, 202), 0.5)
    san_phang(san, 'Bốn địa điểm trong thành phố', 'Hàng trên là chỗ khách chờ ở bốn địa điểm, hàng dưới là ô trả khách cùng cột: đỏ, xanh lá, xanh dương, vàng. Các cột cách nhau 40 cm, lối đi ở giữa. Sân 190 cm × 160 cm có tường.', v.im, 0.2)

    def ban(p):
        """p[c]: màu (cũng là số cột đích) của khách đang chờ ở cột c"""
        return {'vatThe': [khach(m, COT[p.index(m)], Y) for m in range(4)]}
    ds = [ban(p) for p in ([1, 3, 0, 2], [2, 3, 1, 0], [2, 0, 3, 1], [3, 2, 0, 1], [3, 0, 1, 2])]
    dich, o = BIEN('đích'), BIEN('ô')
    ct = [GIO, ['toc', 70], ['datBien', 'ô', 0],
          ['lap', 4, [['di', 21]] + doi_mau('đích') + [['di', 7], HA, ['lui', 28], ['phai', 90], ['di', ['*', 40, ['-', dich, o]]], ['phai', 90],
                      ['di', 28], GIO, ['lui', 28], ['phai', 180], ['datBien', 'ô', dich]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 120, 'moTa': 'Cả bốn khách tới đúng nơi (120 điểm)'}]
    luu(2, 'chuyen-nao-cung-cho-khach', san, {
        'tieuDe': 'Chuyến nào cũng chở khách', 'tieuDeEn': 'No empty trips',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ds, 'soDo': ['mauGiua', 'quangDuong', 'thoiGian'],
        'vung': {'o%d' % i: vung(c, -Y, 22, ten='ô ' + MAU[i][2], tenEn=MAU[i][3] + ' square', an=True) for i, c in enumerate(COT)},
        'diemSo': [{'vatThe': m, 'vung': 'o%d' % i, 'diem': 30 if m == i else 15} for m in range(4) for i in range(4)],
        'deBai': 'Bốn hành khách đang chờ ở bốn địa điểm, nhưng **không ai** đứng ở nơi mình muốn tới. Màu của khách cho biết nơi cần đến: **đỏ** cột 0, **xanh lá** cột 1, **xanh dương** cột 2, **vàng** cột 3.\n\n'
                 'Đón khách ở hàng trên, trả khách ở **ô cùng màu** hàng dưới. Đúng nơi được **30 điểm**, nhầm nơi được **15 điểm**. Mỗi lần bấm Chạy, khách lại đổi chỗ.\n\n'
                 'Xăng có hạn! Muốn đủ 3 sao thì xe đi không quá **790 cm**. Hãy nghĩ xem: trả khách xong, xe nên đón ai tiếp theo?\n\n'
                 '**Số đo**: các cột cách nhau **40 cm**. Hàng khách chờ và hàng ô trả khách đều cách lối đi **45 cm**. Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Đi tới **21 cm** thì cảm biến đọc rõ màu, đi thêm **7 cm** thì khách nằm trong lồng.',
        'nguyenLi': '**Đi theo vòng khép kín.** Trả khách ở cột nào thì cột đó cũng đang có người chờ, vậy đón luôn người đó. Người này lại dẫn xe tới cột kế tiếp. Sau bốn chuyến, xe trở về đúng cột ban đầu. Trong toán học, đó là một **chu trình** của phép hoán vị.\n\n'
                    '**Vì sao tiết kiệm?** Nếu làm lần lượt cột 0, 1, 2, 3 thì sau mỗi lần trả khách, xe phải chạy **không tải** về cột kế tiếp. Đi theo chu trình thì mọi đoạn chạy ngang đều có khách. Ngoài đời, xe tải và máy bay chở hàng cũng cố có hàng cho **chiều về**.\n\n'
                    '**Độ dời có dấu.** Từ cột *ô* tới cột *đích*, độ dời là 40 × (đích − ô). Số dương thì sang phải, số âm thì xe lùi sang trái. Mỗi chuyến xe quay 90° + 90° + 180° = **360°**, nên đầu chuyến nào cũng nhìn lên.\n\n'
                    '**Quãng đường và độ dời khác nhau.** Sau bốn chuyến, tổng độ dời ngang bằng **0** vì xe về chỗ cũ, nhưng quãng đường thì không bằng 0.\n\n'
                    'Nói với học sinh: bốn bạn ngồi nhầm ghế của nhau. Bạn A đứng dậy tới ghế của mình thì bạn B đang ngồi đó phải đứng dậy tới ghế của B, cứ thế đến khi ai cũng đúng ghế.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Được ít nhất 60 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 60 điểm'},
            {'moTa': 'Cả bốn khách tới đúng nơi', 'dieuKien': du},
            {'moTa': 'Cả bốn khách đúng nơi, xe đi không quá 790 cm', 'dieuKien': du + [{'loai': 'quangDuongToiDa', 'cm': 790}]},
        ],
        'goiY': goi_y('Lấy bốn tờ giấy màu xếp lệch chỗ rồi chơi thử. Trả khách xong bạn đang đứng ở cột nào? Ở cột đó còn ai không?',
                      'Đón khách: đi 21, đổi màu thành số vào biến **đích** (0, 1, 2, 3), đi 7, hạ lồng, lùi 28.',
                      'Trả khách: quay phải 90, đi **40 × (đích − ô)**, quay phải 90, đi 28, giơ lồng, lùi 28, quay phải 180.',
                      'Trả xong thì đặt **ô = đích**: xe đang ở cột đó và đón luôn người đang chờ. **Lặp 4 lần**, không cần quay lại cột cũ.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe buýt: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa đọc màu áo của khách.',
        'xe': W.xe_long('#c2410c', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp đón người ở cột đang đứng và chở tới cột của người đó. Dòng "đặt ô = đích" làm chuyến sau bắt đầu ngay tại nơi vừa trả khách.',
    })


# ---------- 3. Đẩy hàng cấm vào hộp cách li: lực truyền qua vật trung gian ----------
def day_hang_cam():
    san = 'str-hop-cach-li'
    LAN, YG, DG, YH, YB = [-70, -20, 30], 41, 32, 60, 83      # làn; tâm gậy; dài gậy; món hàng; tâm hộp
    v = Ve(240, 210, LUOI)
    v.hop(-20, 58, 170, 94, NEN_TOI)
    v.hop(0, 0, 240, 26, LOI)
    for i, x in enumerate(LAN):
        for j in range(6):
            v.hop(x - 15 + j * 6, 52, 3, 1.6, (250, 204, 21))
        v.hop(x, YB, 20, 18, (120, 60, 66))
        chu(v, x, -20, str(i + 1), (90, 96, 108), 7)
        v.hop(x, 0, 15, 15, (240, 244, 248))
    san_phang(san, 'Trạm soi chiếu', 'Ba làn hàng. Mỗi làn có một cây gậy, một món hàng ở trước đầu gậy, rồi tới hộp cách li mở miệng xuống dưới. Vạch vàng đứt là ranh giới vùng nguy hiểm. Sân 240 cm × 210 cm có tường.', v.im, 0.2)
    vat = []
    for x in LAN:
        vat += [hop(x - 9, YB, 1.6, 18, 8, '#94A3B8'), hop(x + 9, YB, 1.6, 18, 8, '#94A3B8'), hop(x, YB + 9.8, 19.6, 1.6, 8, '#94A3B8')]
    n = len(vat)

    def ban(sach):
        """sach: làn có hàng an toàn, hai làn kia là hàng cấm"""
        gay, mon, diem = [], [], []
        for i, x in enumerate(LAN):
            an = i == sach
            gay.append(dict(hop(x, YG, 5, DG, 6.5, '#16C016' if an else '#E11D48', {'mass': 30, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.9}),
                            ten='gậy %d' % (i + 1), tenEn='rod %d' % (i + 1)))
            mon.append(dict(hop(x, YH, 5, 5, 6, '#86EFAC' if an else '#7F1D1D', {'mass': 20, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.9}),
                            ten='món hàng %d' % (i + 1), tenEn='item %d' % (i + 1)))
            diem.append({'vatThe': n + 3 + i, 'vung': ('cho%d' if an else 'hop%d') % (i + 1), 'diem': 20})
            if an:
                diem.append({'vatThe': n + 3 + i, 'vung': 'hop%d' % (i + 1), 'diem': -20})
        return {'vatThe': gay + mon, 'diemSo': diem}
    ds = [ban(i) for i in (1, 0, 2)]
    vg = {}
    for i, x in enumerate(LAN):
        vg['hop%d' % (i + 1)] = vung(x, YB, 16.5, 17, ten='hộp cách li %d' % (i + 1), tenEn='isolation box %d' % (i + 1), an=True)
        vg['cho%d' % (i + 1)] = vung(x, YH, 6, ten='chỗ chờ %d' % (i + 1), tenEn='waiting spot %d' % (i + 1), an=True)
        vg['nguy%d' % (i + 1)] = vung(x, 68, 40, 58, ten='vùng nguy hiểm %d' % (i + 1), tenEn='danger zone %d' % (i + 1), an=True)
    ct = [['toc', 50], ['lap', 3, [['neu', ['mau', 'GIUA', 'RED'], [['di', 35], ['lui', 35]]], ['phai', 90], ['di', 50], ['trai', 90]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba làn xử lí đúng (60 điểm)'}]
    luu(3, 'day-hang-cam', san, {
        'tieuDe': 'Đẩy hàng cấm vào hộp cách li', 'tieuDeEn': 'Push banned goods into the isolation box',
        'viTriBatDau': {'x': LAN[0], 'y': 0, 'goc': 0}, 'vatThe': vat, 'bienThe': ds, 'vung': vg, 'soDo': ['mauGiua', 'quangDuong', 'thoiGian'],
        'deBai': 'Máy soi vừa kiểm tra ba món hàng. Làn có **gậy đỏ** là **hàng cấm**, làn có **gậy xanh lá** là **hàng an toàn**. Hãy đẩy hàng cấm vào **hộp cách li** ở cuối làn, còn hàng an toàn thì **để yên**.\n\n'
                 'Hàng cấm nguy hiểm nên xe **không được chạm** vào nó và mũi xe không được vượt **vạch vàng**. Hãy đẩy vào **đuôi gậy**, đầu gậy sẽ đẩy món hàng. Mỗi lần bấm Chạy, hàng an toàn lại đổi làn.\n\n'
                 'Mỗi làn xử lí đúng được **20 điểm**. Đẩy nhầm hàng an toàn vào hộp thì bị **trừ 20 điểm**.\n\n'
                 '**Số đo** (tính từ chỗ xe đứng): mũi xe ở trước trục bánh **13 cm**, đuôi gậy cách **25 cm**, gậy dài **32 cm**, vạch vàng cách **52 cm**. Tâm món hàng cách **60 cm**, tâm hộp cách **83 cm**. Ba làn cách nhau **50 cm**. Đứng ở lối đi, **cảm biến màu** đã đọc được màu gậy.',
        'nguyenLi': '**Lực truyền qua cây gậy.** Xe đẩy đuôi gậy, đầu gậy đẩy món hàng. Theo **định luật III Newton**, ở mỗi chỗ chạm có một cặp lực bằng nhau và ngược chiều: gậy đẩy hàng tới thì hàng đẩy lại gậy. Nhờ gậy cứng nên xe, gậy và hàng đi **cùng một quãng đường**.\n\n'
                    '**Tính quãng đẩy.** Từ 13 tới 25 là 12 cm chạy không. Sau đó hàng đi từ 60 tới 83, tức 23 cm. Xe cần đi 12 + 23 = **35 cm**.\n\n'
                    '**Vì sao gậy không xoay?** Xe đẩy đúng giữa đuôi gậy, lực đi qua trọng tâm nên không có mômen làm xoay. Đẩy lệch thì gậy quay ngang và trượt khỏi món hàng.\n\n'
                    '**Giữ khoảng cách để an toàn.** Người ta gắp vật nóng bằng kẹp dài, robot dò mìn có cánh tay dài. Với nguồn phóng xạ nhỏ, đứng xa gấp đôi thì lượng tia nhận được chỉ còn một phần tư.\n\n'
                    'Nói với học sinh: dép rơi dưới gầm giường, bạn lấy cây chổi đẩy ra. Tay bạn không chạm dép, nhưng lực của tay vẫn tới được chiếc dép.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Được ít nhất 40 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 40 điểm'},
            {'moTa': 'Cả ba làn đúng, xe không vượt vạch vàng, không đụng hộp',
             'dieuKien': du + [{'loai': 'khongVaoVung', 'vung': ['nguy1', 'nguy2', 'nguy3'], 'moTa': 'Xe không vào vùng nguy hiểm'}, W.KHONG_CHAM]},
            {'moTa': 'Cả ba làn đúng, có vòng lặp, tối đa 9 khối', 'dieuKien': du + [CAN_LAP, khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Vẽ làn 1 ra giấy và ghi các số 13, 25, 60, 83. Xe chạy bao xa thì mũi mới chạm gậy?',
                      'Chạm gậy sau 25 − 13 = 12 cm. Món hàng còn phải đi 83 − 60 = 23 cm. Cộng lại rồi đi, sau đó lùi đúng bằng ngần ấy.',
                      'Trước khi đẩy phải hỏi: **nếu** cảm biến thấy **đỏ** thì đi 35 rồi lùi 35. Không thấy đỏ thì bỏ qua.',
                      'Sang làn kế: quay phải 90, đi 50, quay trái 90. **Lặp 3 lần** tất cả các bước.'),
        'thoiGianToiDa': 100,
    }, {
        'tenXe': 'Xe an ninh: mũi phẳng, cảm biến màu nhìn xa',
        'giaiThichXe': 'Mũi xe phẳng đẩy vào đuôi gậy. Cảm biến màu ở mũi nhìn thẳng ra trước để đọc màu gậy.',
        'xe': {'sa': [{'loai': 'mauXa', 'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [W.XE_GYRO], 'son': {'khung': '#1d4ed8'}}, 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp xử lí một làn: thấy gậy đỏ mới đẩy tới 35 cm rồi lùi về. Lệnh sang làn dùng chung cho cả hai trường hợp.',
    })


# ---------- 4. Cân hàng bằng đòn bẩy ----------
def can_hang():
    san = 'str-can-don-bay'
    PX, D, YC, YQ, A = [-80, -20, 40], 60, 45, -45, 7       # trục cân; khoảng cách hai cân; hàng cân; hàng quả cân; cánh tay đòn của kiện hàng
    v = Ve(230, 150, LUOI)
    v.hop(0, 0, 230, 26, LOI)
    for i, x in enumerate(PX):
        v.hop(x, YC, 54, 14, (250, 250, 250))
        for s in range(-3, 4):
            net(v, [(x + s * A, YC - 7), (x + s * A, YC - (3 if s else 0))], (185, 28, 28) if s else (60, 60, 66), 0.6)
        chu(v, x - A, YC - 13, 'x%d' % (i + 1), (185, 28, 28), 7)
        tron(v, x, YQ, 5, (250, 214, 90))
        v.hop(x, 0, 15, 15, (240, 244, 248))
    san_phang(san, 'Trạm cân hàng', 'Ba cái cân đòn ở hàng trên, mỗi cân có một kiện hàng bên trái. Vạch đỏ trên sàn cách nhau 7 cm, vạch xám là trục cân. Hàng dưới có ba quả cân màu vàng, thẳng cột với trục của từng cân. Sân 230 cm × 150 cm có tường.', v.im, 0.2)
    vat = []
    for i, x in enumerate(PX):
        cung = {'mass': 0, 'friction': 0.5, 'restitution': 0}
        # giá đỡ sau lưng đòn + trục nằm ngang (hinge) cao 6 cm + đòn treo thấp hơn trục nên tự về cân bằng
        vat.append({'type': 'compound', 'position': [0, 0, 0], 'ten': 'cân %d' % (i + 1), 'tenEn': 'scale %d' % (i + 1), 'objects': [
            {'type': 'box', 'position': [x, YC + 6, 4], 'size': [3, 2, 8], 'color': '#475569', 'physicsOptions': cung},
            {'type': 'hinge', 'position': [0, -5, 2], 'size': [6, 1, 0], 'rotation': [90, 0, 0], 'hide': True, 'physicsOptions': False, 'objects': [
                {'type': 'box', 'position': [0, 4.5, 0], 'rotation': [-90, 0, 0], 'size': [50, 5, 1], 'color': '#E3B778',
                 'physicsOptions': {'mass': 700, 'friction': 1, 'restitution': 0, 'dampLinear': 0.2, 'dampAngular': 0.9}}]}]})
    # hai cọc chặn hai bên đòn: đòn nghiêng thì kiện hàng trườn dần xuống nếu không có cọc
    coc = [hop(x - A - 2.6, YC + 1 + s * 3.3, 0.8, 0.8, 6, '#475569') for x in PX for s in (-1, 1)]
    cao = [1.5, 3, 4.5]
    vat += [dict(hop(x - A, YC + 1, 4, 7.4, h, '#DC6B3F', {'mass': 30 * (i + 1), 'friction': 1, 'restitution': 0}, z0=2.1), ten='kiện hàng %d' % (i + 1), tenEn='parcel %d' % (i + 1))
            for i, (x, h) in enumerate(zip(PX, cao))]
    vat += [dict(hop(x, YQ, 3.4, 3.4, 3.5, '#EAB308', dict(W.NANG_DUOC, friction=1)), magnetic=True, ten='quả cân %d' % (i + 1), tenEn='weight %d' % (i + 1)) for i, x in enumerate(PX)]
    vat += coc
    i_ = BIEN('i')
    ct = [['dongCoToi', 'C', 60, 850], ['datBien', 'i', 1],
          ['lap', 3, [['phai', 180], ['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 30],
                      ['trai', 90], ['di', ['*', A, i_]], ['trai', 90], ['di', 30], ['dongCoToi', 'C', 60, 740], ['dungDongCo', 'D'], ['nghi', 0.5],
                      ['dongCoToi', 'C', 60, 850], ['lui', 30], ['phai', 90], ['di', ['-', D, ['*', A, i_]]], ['trai', 90], ['tangBien', 'i', 1]]]]
    can = [{'loai': 'canThangBang', 'vatThe': i, 'saiSo': 1.2} for i in range(3)]
    luu(4, 'can-hang-bang-don-bay', san, {
        'tieuDe': 'Cân hàng bằng đòn bẩy', 'tieuDeEn': 'Weigh parcels with a lever',
        'viTriBatDau': {'x': PX[0], 'y': 0, 'goc': 0}, 'vatThe': vat, 'soDo': ['quangDuong', 'thoiGian'],
        'vung': {'can%d' % (i + 1): vung(x + A * (i + 1), YC, 2.4, 4, ten='vị trí thăng bằng %d' % (i + 1), tenEn='balance point %d' % (i + 1), an=True) for i, x in enumerate(PX)},
        'deBai': 'Kho hàng có ba **cái cân đòn**. Trên mỗi cân, một **kiện hàng** đang đè đầu trái chúi xuống. Hãy đặt **một quả cân** (vàng) vào bên phải để đòn cân **nằm ngang**.\n\n'
                 'Ba quả cân nặng **bằng nhau**. Kiện **x1** nặng bằng **1** quả cân, kiện **x2** bằng **2** quả, kiện **x3** bằng **3** quả. Mỗi cân chỉ có một quả cân, vậy bạn thay đổi được điều gì?\n\n'
                 '**Số đo**: vạch đỏ trên sàn cách nhau **7 cm**, vạch xám là **trục cân**. Kiện hàng nào cũng nằm cách trục **7 cm** về bên trái. Hai cân cạnh nhau cách **60 cm**. Từ lối đi, hàng cân ở phía trước, hàng quả cân ở phía sau, đều cách **45 cm**. Xe đứng thẳng hàng với trục của cân 1.\n\n'
                 'Xe có **nam châm điện** ở trước trục bánh **15 cm**, nên đi tới **30 cm** là vừa tầm. **Động cơ C** nâng hạ: góc **360** là chạm quả cân trên sàn, góc **740** là vừa trên mặt đòn cân, góc **850** là cao nhất. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả.',
        'nguyenLi': '**Quy tắc đòn bẩy.** Tác dụng làm quay của một lực gọi là **mômen lực**, bằng lực nhân với **cánh tay đòn**: M = F × d. Đòn cân nằm ngang khi mômen hai bên bằng nhau: F₁ × d₁ = F₂ × d₂.\n\n'
                    '**Áp dụng.** Bên trái: kiện nặng gấp *i* lần quả cân, cách trục 7 cm. Bên phải: một quả cân, cách trục *d*. Ta có i × 7 = 1 × d, nên **d = 7 × i**: 7 cm, 14 cm, 21 cm. Kiện nặng gấp ba thì quả cân đứng xa gấp ba. Đây là đại lượng **tỉ lệ thuận**.\n\n'
                    '**Vì sao chỉ một công thức?** Ba cái cân giống hệt nhau, chỉ khác số *i*. Biến *i* tăng 1 sau mỗi vòng lặp nên một đoạn chương trình dùng cho cả ba. Sang cân kế tiếp, xe đi nốt phần còn lại: 60 − 7 × i.\n\n'
                    '**Vì sao đòn cân tự đứng yên?** Đòn treo thấp hơn trục quay, nên trọng tâm nằm dưới trục. Lệch một chút thì trọng lực kéo nó về, giống con lắc. Vì vậy đặt lệch vài milimét thì đòn chỉ hơi nghiêng.\n\n'
                    'Nói với học sinh: chơi bập bênh với em nhỏ, bạn nặng hơn nên phải ngồi gần trục, còn em ngồi tận đầu ván thì hai bên mới cân.',
        'mucTieu': [can[0]],
        'sao': [
            {'moTa': 'Cân 1 thăng bằng'},
            {'moTa': 'Cả ba cân thăng bằng', 'dieuKien': can},
            {'moTa': 'Cả ba cân thăng bằng, có vòng lặp và biến, tối đa 24 khối',
             'dieuKien': can + [CAN_LAP, W.can(['math_change', 'variables_set'], 'biến (đặt hoặc tăng)', 'variable (set or change)'), khoi_toi_da(24)]},
        ],
        'goiY': goi_y('Lấy thước kẻ gác lên bút chì, đặt 2 đồng xu một bên và 1 đồng xu bên kia. Đồng xu lẻ phải đứng gần hay xa bút chì hơn?',
                      'Trái: số lần nặng × 7. Phải: 1 × d. Hai bên bằng nhau thì d bằng bao nhiêu với x1, x2, x3?',
                      'Lấy quả cân: quay phải 180, đi 30, C tới 360, D 100 %, C tới 850, lùi 30. Đặt: quay trái 90, đi **7 × i**, quay trái 90, đi 30, C tới 740, dừng D, nghỉ 0,5 giây, C tới 850, lùi 30.',
                      'Sang cân kế: quay phải 90, đi **60 − 7 × i**, quay trái 90, tăng i thêm 1. Đặt i = 1 ở đầu và **lặp 3 lần**. Nhớ nâng C tới 850 trước khi chạy.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe đặt quả cân: nam châm điện trên thanh trượt',
        'giaiThichXe': 'Động cơ cổng C kéo thanh trượt lên xuống, cổng D bật nam châm điện hút quả cân bằng thép. Con quay giúp quay đúng 90°.',
        'xe': W.xe_nang('#7c3aed'), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến i vừa là số thứ tự của cân, vừa là số lần kiện hàng nặng hơn quả cân. Quả cân đặt cách trục 7 × i nên mômen hai bên bằng nhau.',
    })


# ---------- 5. Kho hàng thông minh: nhận mã, dò line, đếm ngã rẽ ----------
def kho_thong_minh():
    san = 'str-kho-thong-minh'
    Y0, XK, YK, X0, XM = -45, [-55, -20, 15, 50], 0, -108, -90    # vạch chính; ngã rẽ; kiện hàng; xuất phát; thẻ mã
    R, XC, YT = 30, 62, 32                                       # cua trái: bắt đầu ở XC; vạch ngang cuối ở y = YT
    XT = XC + R
    v = Ve(250, 150, (250, 250, 248))
    DEN = (20, 20, 20)
    v.hop(XT, YT + 19, 26, 30, (22, 130, 70))
    v.hop(XT, YT + 19, 23, 27, (187, 230, 200))
    v.hop(X0, Y0, 30, 30, (37, 99, 205))
    v.hop(X0, Y0, 27, 27, (250, 250, 248))
    for i, x in enumerate(XK):
        net(v, [(x, Y0), (x, YK - 12)], DEN, 3)
        tron(v, x, YK, 7, MAU_NHAT[i])
        v.hop(x, Y0, 3, 16, DEN)
        chu(v, x, YK + 14, str(i + 1), (90, 96, 108), 8)
    net(v, [(X0, Y0), (XC, Y0)], DEN, 3)
    for g in range(0, 181):
        a = math.radians(g / 2)
        tron(v, XC + R * math.sin(a), Y0 + R - R * math.cos(a), 1.5, DEN)
    net(v, [(XT, Y0 + R), (XT, YT)], DEN, 3)
    v.hop(XT, YT, 16, 3, DEN)
    v.hop(XM, Y0, 16, 16, (210, 214, 220))
    san_phang(san, 'Kho hàng thông minh', 'Vạch đen chạy từ ô xuất phát bên trái, qua thẻ mã rồi qua bốn ngã rẽ, mỗi ngã rẽ dẫn lên một kiện hàng. Cuối đường vạch rẽ lên trạm trung chuyển màu xanh lá nhạt. Sân 250 cm × 150 cm có tường.', v.im, 0.2)
    kien = [tru(x, YK, 4.6, 3.6, '#C2410C', W.KEO_DUOC, ('kiện hàng %d' % (i + 1), 'parcel %d' % (i + 1))) for i, x in enumerate(XK)]
    ds = []
    for m in (2, 0, 3, 1):
        ds.append({'vatThe': [tam(XM, Y0, 16, 16, MAU[m][1])],
                   'diemSo': [{'vatThe': j, 'vung': 'tram', 'diem': 40 if j == m else -40} for j in range(4)]
                             + [{'vatThe': j, 'vung': 'ke%d' % (j + 1), 'diem': 10} for j in range(4) if j != m]})
    T, P, k = ['<', ['sang', 'TRAI'], 50], ['<', ['sang', 'PHAI'], 50], BIEN('mã')
    ma = [['datBien', 'mã', 4]]
    for i in (2, 1, 0):
        ma = [['neu', ['mau', 'GIUA', MAU[i][0]], [['datBien', 'mã', i + 1]], ma]]
    ct = [GIO, ['toc', 50], ['di', 14]] + ma + [
        ['di', 14], ['goi', 'qua vạch', k], ['trai', 90], ['di', 28], HA, ['lui', 28], ['phai', 90], ['goi', 'qua vạch', ['-', 5, k]], GIO, ['lui', 25],
        ['dinhNghia', 'qua vạch', [['lap', BIEN('n'), [['lapDen', ['va', T, P], [['neu', T, [['banh', -10, 40]], [['neu', P, [['banh', 40, -10]], [['banh', 35, 35]]]]]]], ['dung'], ['di', 7]]]], ['n']]]
    du = [{'loai': 'diemToiThieu', 'diem': 70, 'moTa': 'Đúng kiện tới trạm, ba kiện kia còn trên kệ (70 điểm)'}]
    luu(5, 'kho-hang-thong-minh', san, {
        'tieuDe': 'Kho hàng thông minh', 'tieuDeEn': 'The smart warehouse',
        'viTriBatDau': {'x': X0, 'y': Y0, 'goc': 90}, 'vatThe': kien, 'bienThe': ds, 'soDo': ['mauGiua', 'doSangTrai', 'doSangPhai', 'thoiGian'],
        'vung': dict({'ke%d' % (i + 1): vung(x, YK, 10, ten='kệ %d' % (i + 1), tenEn='shelf %d' % (i + 1), an=True) for i, x in enumerate(XK)},
                     tram=vung(XT, YT + 19, 24, 28, ten='trạm trung chuyển', tenEn='transfer hub', an=True)),
        'diemSo': [],
        'deBai': 'Kho hàng vừa nhận một đơn. **Thẻ màu** trên vạch cho biết **mã** của kiện cần lấy: **đỏ** là 1, **xanh lá** là 2, **xanh dương** là 3, **vàng** là 4. Mỗi lần bấm Chạy, mã lại đổi.\n\n'
                 'Hãy **đọc thẻ**, chạy theo **vạch đen** tới **ngã rẽ có số bằng mã**, rẽ lên lấy kiện hàng, rồi theo vạch đưa nó tới **trạm trung chuyển** (ô xanh lá nhạt).\n\n'
                 'Đúng kiện tới trạm được **40 điểm**, nhầm kiện bị **trừ 40 điểm**. Mỗi kiện khác còn trên kệ được **10 điểm**.\n\n'
                 '**Số đo**: đi tới **14 cm** thì cảm biến màu dưới gầm nằm trên thẻ, đi thêm **14 cm** là ra khỏi thẻ. Có bốn ngã rẽ, thêm vạch ngang trước trạm là **năm vạch ngang**. Kiện hàng cách ngã rẽ **45 cm** về bên trái.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Hai **mắt dò line** nằm hai bên vạch, ở trước trục bánh **7 cm**.',
        'nguyenLi': '**Mã là một con số, con số là một vị trí.** Đổi màu thẻ thành số *mã*, rồi đếm đủ *mã* vạch ngang là tới nơi. Bưu điện cũng làm vậy: mã bưu chính là con số, máy đọc số rồi gạt thư vào đúng ngăn.\n\n'
                    '**Tổng không đổi.** Cả đường có 5 vạch ngang. Lấy hàng ở vạch thứ *mã* thì còn **5 − mã** vạch nữa là tới trạm. Vì mã + (5 − mã) = 5, một chương trình đúng cho cả bốn mã.\n\n'
                    '**Hai mắt, ba tình huống.** Vạch đen hấp thụ ánh sáng nên mắt nào ở trên vạch thì đo được số nhỏ. Mắt trái tối: xe lệch phải, lái sang trái. Mắt phải tối: lái sang phải. **Cả hai cùng tối**: đang ở vạch ngang, đếm thêm một.\n\n'
                    '**Vì sao đi thêm 7 cm sau mỗi vạch?** Mắt nằm trước trục bánh 7 cm. Đi thêm 7 cm thì trục bánh tới đúng ngã rẽ, quay 90° là nhìn thẳng vào nhánh. Bước này cũng đưa mắt ra khỏi vạch ngang để không đếm một vạch hai lần.\n\n'
                    'Nói với học sinh: bạn đi thang bộ tìm lớp ở tầng 3. Bạn không cần biết mỗi tầng cao bao nhiêu mét, chỉ cần đếm đủ số tầng.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Đưa đúng kiện hàng tới trạm (từ 40 điểm)'}],
        'sao': [
            {'moTa': 'Đưa đúng kiện hàng tới trạm'},
            {'moTa': 'Đúng kiện, ba kiện kia vẫn trên kệ', 'dieuKien': du},
            {'moTa': 'Dùng mắt dò line và khối tự tạo, xong trong 70 giây',
             'dieuKien': [W.can('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)'), W.CAN_KHOI_RIENG, {'loai': 'thoiGianDuoi', 'giay': 70}]},
        ],
        'goiY': goi_y('Chia thành bốn việc: đọc mã, tới ngã rẽ, lấy hàng, tới trạm. Hai việc nào giống nhau?',
                      'Đọc mã: đi 14, dùng các khối nếu để đặt **mã** = 1, 2, 3 hoặc 4, rồi đi thêm 14 cho mắt ra khỏi thẻ.',
                      'Khối tự tạo **qua vạch (n)**: lặp n lần { lặp cho đến khi sáng trái < 50 **và** sáng phải < 50: dò line; dừng; đi 7 }. Dò line: trái tối thì chạy bánh −10, 40; phải tối thì 40, −10; không thì 35, 35.',
                      'Giơ lồng, đọc mã, **qua vạch (mã)**, quay trái 90, đi 28, hạ lồng, lùi 28, quay phải 90, **qua vạch (5 − mã)**, giơ lồng, lùi 25.'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe kho: lồng, hai mắt dò line, cảm biến màu dưới gầm',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng, động cơ cổng C. Dưới gầm có cảm biến màu ở giữa để đọc thẻ, hai mắt dò line hai bên cách nhau 6 cm để bám vạch rộng 3 cm.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'doLine', 'x': -3, 'z': 7}, {'loai': 'mau', 'x': 0, 'z': 4}, {'loai': 'doLine', 'x': 3, 'z': 7}],
               'tren': [W.XE_GYRO], 'co': {'loai': 'tay', 'doan': 1, 'dau': 'long'}, 'son': {'khung': '#ca8a04'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Khối "qua vạch (n)" dò line cho tới khi đếm đủ n vạch ngang. Gọi nó hai lần, với mã và với 5 − mã, là đi hết con đường.',
    })


MAU_NHAT = [(253, 205, 211), (187, 240, 187), (191, 214, 254), (254, 240, 170)]

if __name__ == '__main__':
    hanh_khach_bi_an()
    chuyen_nao_cung_cho()
    day_hang_cam()
    can_hang()
    kho_thong_minh()
