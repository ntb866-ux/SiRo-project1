# Sinh 4 bài mùa 2019 của chặng 11 "Luyện đề WRO": đón khách về nhà, pin nào gần hơn (Elementary);
# thu bóng đèn cũ, thay đèn thông minh (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2019.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2019.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, tron, net, chu, tru = W.Ve, W.vung, W.hop, W.san_phang, W.tron, W.net, W.chu, W.tru


def ba_muc(mot, hai, ba):
    """Ba mức gợi ý, xem docs/huong-dan-them-bai.md mục 3b."""
    return [mot, {'noiDung': hai, 'moSauLanThu': 2}, {'noiDung': ba, 'moSauLanThu': 4}]


BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
NAM = 2019
TOI = (44, 44, 50)          # nền tối dưới vật: cảm biến màu nhìn xa lấy trung bình cả nền
MAU = [('RED', '#DC2626', 'đỏ', 'red'), ('YELLOW', '#FACC15', 'vàng', 'yellow'), ('GREEN', '#16C016', 'xanh lá', 'green'), ('BLUE', '#2563EB', 'xanh dương', 'blue')]
CHAN_NHE = {'mass': 60, 'friction': 0.8, 'restitution': 0}


def rgb(hexa):
    return tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))


def nhat(mau, k=0.55):
    """Pha màu với trắng, k là phần trắng."""
    return tuple(int(c * (1 - k) + 255 * k) for c in mau)


# ---------- Elementary 1. Đón khách áo trắng về nhà ----------
def don_khach():
    san = 'wro-2019-pho-bon-tram'
    XB, BUOC, YK = -60, 40, 50                      # bến xe, khoảng cách hai trạm, hàng khách
    COT = [XB + BUOC * i for i in range(1, 5)]
    v = Ve(250, 150, (150, 186, 118))
    v.hop(27, YK + 2, 196, 46, TOI)
    v.hop(0, 0, 250, 34, (92, 98, 110))
    for i in range(-12, 13):
        v.hop(i * 10, -14, 5, 0.8, (236, 236, 236))
    v.hop(-92, 0, 46, 34, (120, 92, 60))
    v.hop(-92, 0, 43, 31, (250, 236, 200))
    v.hop(XB, 0, 1, 34, (250, 214, 90))
    for i, x in enumerate(COT):
        v.hop(x, 23, 20, 8, (92, 98, 110))
        chu(v, x, -27, str(i + 1), (52, 70, 40), 9)
    san_phang(san, 'Phố bốn trạm', 'Một con phố nằm ngang, bốn trạm chờ ở phía trên cách nhau 40 cm. Nhà là ô màu kem ở đầu phố bên trái, bến xe là vạch vàng cạnh nhà. Sân 250 cm × 150 cm có tường.', v.im, 0.2)
    nha = [hop(-96, 38, 26, 18, 14, '#F8FAFC'), hop(-96, 38, 30, 22, 3, '#B91C1C', z0=14), hop(-20, -56, 24, 14, 18, '#93C5FD'), hop(50, -56, 30, 14, 12, '#FCD34D')]

    def ban(trang, mau):
        """trang: trạm (0–3) của hai khách áo trắng; mau: hai khách áo màu ở hai trạm còn lại."""
        con = [i for i in range(4) if i not in trang]
        ds = [tru(COT[t], YK, 4.6, 3.8, '#FFFFFF', W.KEO_DUOC, ('khách áo trắng ở trạm %d' % (t + 1), 'white passenger at stop %d' % (t + 1))) for t in trang]
        return {'vatThe': ds + [tru(COT[t], YK, 4.6, 3.8, MAU[m][1], W.KEO_DUOC, ('khách áo ' + MAU[m][2], MAU[m][3] + ' passenger')) for t, m in zip(con, mau)]}
    ca_hai = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Cả hai khách áo trắng đã về nhà (40 điểm)'}]
    n = len(nha)
    xa = ['-', ['+', ['*', BUOC, BIEN('trạm')], 15], ['*', 15, BIEN('khách')]]
    ct = [GIO, ['toc', 70], ['datBien', 'khách', 0], ['datBien', 'trạm', 1],
          ['lap', 4, [['phai', 90], ['di', BUOC], ['trai', 90], ['di', 24],
                      ['neu', ['mau', 'GIUA', 'WHITE'],
                       [['di', 9], HA, ['lui', 33], ['trai', 90], ['di', xa], GIO, ['lui', xa], ['phai', 90], ['tangBien', 'khách', 1]],
                       [['lui', 24]]],
                      ['tangBien', 'trạm', 1]]]]
    W.luu_wro(NAM, 'e', 1, 'don-khach-ve-nha', san, {
        'tieuDe': 'Đón khách áo trắng về nhà', 'tieuDeEn': 'Take the passengers in white home', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XB, 'y': 0, 'goc': 0}, 'vatThe': nha,
        'bienThe': [ban((0, 2), (3, 0)), ban((1, 3), (1, 2)), ban((2, 3), (0, 3)), ban((0, 1), (2, 1))],
        'vung': {'nha': vung(-92, 0, 43, 31, ten='nhà', tenEn='home', an=True)},
        'diemSo': [{'vatThe': [n, n + 1], 'vung': 'nha', 'diem': 20}, {'vatThe': [n + 2, n + 3], 'vung': 'nha', 'diem': -20}],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Bạn lái chiếc taxi tự hành trên phố. Có **bốn trạm**, mỗi trạm một người đứng. **Hai người áo trắng** muốn về nhà. **Hai người áo màu** đã tới đúng nơi cần đến, đừng đụng vào họ.\n\n'
                 'Hãy chở cả hai khách áo trắng về **ô nhà** màu kem ở đầu phố. Mỗi khách về nhà được **20 điểm**, chở nhầm người áo màu thì bị trừ 20 điểm. Mỗi lần bấm Chạy, mọi người lại **đổi trạm**.\n\n'
                 '**Số đo**: xe đứng ở bến (vạch vàng), mũi chỉ lên. Trạm 1 cách bến **40 cm** về bên phải, trạm sau cách trạm trước **40 cm**. Khách đứng cách giữa đường **50 cm** về phía trên. Tâm ô nhà ở bên trái bến, cách bến **32 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** ở đầu tay: từ giữa đường, đi về phía khách **24 cm** thì thấy rõ màu áo, đi thêm **9 cm** thì khách nằm gọn trong lồng. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Vì sao cảm biến nhận ra màu trắng?** Ánh sáng trắng gồm nhiều màu trộn lại. Áo trắng **phản xạ** gần hết cả ba phần đỏ, lục, lam. Áo đỏ chỉ phản xạ phần đỏ và **hấp thụ** hai phần kia. Cảm biến đo ba phần đó: cả ba cùng mạnh thì là trắng.\n\n'
                    '**Quãng đường về nhà** tỉ lệ thuận với số thứ tự của trạm, vì các trạm cách đều nhau. Xe biết mình ở trạm thứ mấy thì tính được đường về, không cần đo lại.\n\n'
                    '**Người vào trước ngồi trong cùng.** Khách thứ nhất phải vào sâu trong nhà để chừa chỗ cho khách thứ hai. Hai khách vì vậy đi hai quãng khác nhau, dù về cùng một nhà.\n\n'
                    'Nói với học sinh: lên xe buýt, người vào trước ngồi vào ghế trong cùng thì người sau mới có chỗ. Ngồi ngay cửa là kẹt cả hàng.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Đưa được ít nhất một khách áo trắng về nhà (20 điểm)'}],
        'sao': [
            {'moTa': 'Đưa được ít nhất một khách áo trắng về nhà'},
            {'moTa': 'Cả hai khách áo trắng về nhà, khách áo màu còn đứng nguyên chỗ', 'dieuKien': ca_hai + [{'loai': 'vatTheConNguyen', 'vatThe': [n + 2, n + 3]}]},
            {'moTa': 'Cả hai khách áo trắng về nhà, có vòng lặp, tối đa 28 khối', 'dieuKien': ca_hai + [CAN_LAP, khoi_toi_da(28)]},
        ],
        'goiY': ba_muc('Làm trọn **một khách** trước. Xe chạy dọc phố thì khách đứng ở phía nào của xe? Lúc đó cảm biến đang nhìn vào khách hay nhìn dọc phố? Xe phải làm gì thì mới thấy màu áo?',
                       'Ở mỗi trạm, xe tự hỏi: áo này có phải màu trắng không? Không phải thì quay lại phố, đi trạm sau. Phải thì chở về. Đón khách ở trạm 1 và ở trạm 4 thì đường về nhà dài khác nhau, nên xe phải luôn biết mình đang ở **trạm thứ mấy**. Con số đó đổi lúc nào?',
                       'Khách không đi theo xe? Xem lồng ở trên cao hay dưới thấp lúc xe tiến vào, và lúc xe lùi ra. Khách thứ hai không vào được nhà thì xem khách thứ nhất có chừa chỗ không. Trạm sau bị lệch thì xem xe có quay lại đúng trạm vừa đón không.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Taxi có lồng và cảm biến màu', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu trên mũi nhìn chúc xuống, thấy màu áo trước khi lồng trùm lên.',
        'xe': W.xe_long('#f59e0b', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp ghé lần lượt bốn trạm. Khối "nếu" chỉ chở người áo trắng. Biến "trạm" cho biết quãng đường về nhà, biến "khách" chừa chỗ cho người sau.',
        'sao': 3,
    })


# ---------- Elementary 2. Lấy viên pin nào? ----------
def doi_pin():
    san = 'wro-2019-tram-sac'
    A = 45                                          # cạnh ô phố
    CX, CY = [-90, -45, 0, 45, 90], [-45, 0, 45]
    v = Ve(240, 160, (150, 186, 118))
    for y in CY:
        v.hop(0, y, 212, 24, (122, 128, 140))
    for x in CX:
        v.hop(x, 0, 24, 114, (122, 128, 140))
    for y in CY:
        for i in range(4):
            v.hop(CX[i] + A / 2, y, 12, 0.8, (240, 240, 240))
    for x in CX:
        for y in (-A / 2, A / 2):
            v.hop(x, y, 0.8, 12, (240, 240, 240))
    v.hop(-90, 0, 23, 23, (20, 20, 24))
    v.hop(-90, 0, 21, 21, (244, 244, 246))
    v.hop(90, 0, 23, 23, (20, 110, 60))
    v.hop(90, 0, 20, 20, (190, 240, 200))
    d = [(91.5, 7), (86, -1), (89.5, -1), (88, -7), (94, 1.5), (90.5, 1.5)]
    v.d.polygon([v.p(*p) for p in d], fill=(20, 110, 60))
    PIN = [(-90, 45), (0, -45)]
    for i, (x, y) in enumerate(PIN):
        tron(v, x, y, 7, (250, 214, 90))
        chu(v, x + (-19 if i == 0 else 0), y + (0 if i == 0 else -19), 'AB'[i], (52, 70, 40), 9)
    san_phang(san, 'Khu phố và trạm sạc', 'Đường phố kẻ thành lưới ô vuông cạnh 45 cm. Bến xe ở giữa cạnh trái, trạm sạc ở giữa cạnh phải. Viên pin A ngay phía trên bến xe, viên pin B ở giữa đường dưới. Hai rào chắn chặn hai đoạn đường. Sân 240 cm × 160 cm có tường.', v.im, 0.2)
    vat = [tru(x, y, 4.4, 3.8, m, W.KEO_DUOC, ('pin ' + t, 'battery ' + t)) for (x, y), m, t in zip(PIN, ('#0F172A', '#0F172A'), 'AB')]
    vat += [dict(hop(-A / 2, 0, 3, 18, 6, '#F8FAFC', dict(CHAN_NHE)), ten='rào chắn giữa phố', tenEn='middle barrier'),
            dict(hop(-90 + A / 2, 45, 3, 18, 6, '#F8FAFC', dict(CHAN_NHE)), ten='rào chắn cạnh pin A', tenEn='barrier next to battery A')]
    mau_nha = ['#FCA5A5', '#93C5FD', '#FCD34D', '#C4B5FD', '#6EE7B7', '#FDBA74', '#F9A8D4', '#A5B4FC']
    vat += [hop(CX[i % 4] + A / 2, (-1 if i < 4 else 1) * A / 2, 12, 12, (12, 18, 9, 15, 16, 10, 20, 12)[i], mau_nha[i]) for i in range(8)]
    toi = [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Một viên pin nằm trong trạm sạc'}]
    ve_ben = [{'loai': 'dungTrongVung', 'vung': 'ben'}, W.KHONG_CHAM, {'loai': 'vatTheConNguyen', 'vatThe': [2, 3]}]
    ct = [GIO, ['toc', 60], ['di', 45], ['phai', 90], ['di', 45], ['trai', 90], ['di', 28], HA, ['di', 107], ['trai', 90], ['di', 28], GIO,
          ['lui', 28], ['trai', 90], ['di', 135], ['phai', 90], ['di', 45], ['trai', 90], ['di', 45]]
    W.luu_wro(NAM, 'e', 2, 'lay-vien-pin-nao', san, {
        'tieuDe': 'Lấy viên pin nào?', 'tieuDeEn': 'Which battery is the better pick?', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': -90, 'y': 0, 'goc': 90}, 'vatThe': vat,
        'vung': {'sac': vung(90, 0, 20, 20, ten='trạm sạc', tenEn='charging station', an=True), 'ben': vung(-90, 0, 21, 21, ten='bến xe', tenEn='depot', an=True)},
        'diemSo': [{'vatThe': [0, 1], 'vung': 'sac', 'diem': 20}],
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Trạm sạc xe buýt điện đang thiếu pin. Trong phố có **hai viên pin** A và B giống hệt nhau, trạm chỉ cần **một viên**. Hãy chọn một viên, chở tới **trạm sạc** (ô xanh có tia chớp) rồi quay về **bến xe** (ô trắng).\n\n'
                 'Pin A nằm **sát** bến xe. Pin B xa hơn nhiều. Vậy lấy viên nào thì **cả chuyến đi** ngắn hơn? Hãy tính trên giấy trước khi lập trình.\n\n'
                 'Hai **rào chắn trắng** đang chặn đường: đừng làm chúng xê dịch. Đừng đụng vào các ngôi nhà.\n\n'
                 '**Số đo**: đường phố là lưới ô vuông, mỗi cạnh **45 cm**. Xe đứng ở bến, mũi chỉ sang phải. Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Gần xe chưa chắc gần đường.** Cả chuyến gồm ba chặng: bến tới pin, pin tới trạm, trạm về bến. Phải cộng cả ba rồi mới so sánh.\n\n'
                    'Viên nào nằm trong **ngõ cụt** thì xe vào rồi phải quay ra, nên đoạn ngõ đó tính hai lần. Viên nào nằm sẵn trên đường tới trạm thì không tốn thêm đoạn nào.\n\n'
                    '**Khoảng cách trong thành phố** không phải đường chim bay. Xe chỉ đi theo phố nên quãng đường là số cạnh ô cộng lại. Rào chắn bắt xe đi vòng thì phải cộng cả các cạnh của đoạn vòng.\n\n'
                    '**Đi ngắn thì tốn ít điện.** Khi xe chạy đều, động cơ sinh công để thắng **lực cản**. Công bằng lực cản nhân quãng đường, nên đường dài gấp đôi thì tốn năng lượng gần gấp đôi. Xe điện thật cũng tìm đường theo cách này.\n\n'
                    'Nói với học sinh: bạn mua bánh trên đường đi học. Tiệm gần nhà nhất chưa chắc giúp bạn đi ít nhất, phải cộng cả đường tới trường rồi mới so.',
        'mucTieu': toi,
        'sao': [
            {'moTa': 'Một viên pin nằm trong trạm sạc'},
            {'moTa': 'Xe về lại bến, không chạm nhà, hai rào chắn còn nguyên chỗ', 'dieuKien': toi + ve_ben},
            {'moTa': 'Xe về lại bến và cả chuyến đi không quá 535 cm', 'dieuKien': toi + [ve_ben[0], {'loai': 'quangDuongToiDa', 'cm': 535}]},
        ],
        'goiY': ba_muc('Lấy bút tô đường đi cho từng viên pin: bến, pin, trạm sạc, rồi về bến. Đường nào ngắn hơn? Sau đó chỉ làm đoạn đầu: từ bến tới lúc pin đi theo xe. Pin chui vào lồng được khi lồng ở trên cao hay dưới thấp?',
                       'Chia đường ngắn hơn thành từng đoạn thẳng, ghi độ dài lên từng đoạn. Ở mỗi góc phố, đứng vào chỗ xe: xe rẽ bên trái hay bên phải **của nó**?',
                       'Xe dừng sớm hơn quãng bạn đặt? Nó đang đụng cái gì, hoặc đang tì vào viên pin. Lấy hụt pin hay đặt pin quá trạm? Khi pin nằm trong lồng, trục bánh còn cách pin một đoạn. Trừ đoạn đó ở đúng chỗ nào trên đường đi?'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe chở pin có lồng', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp rẽ đúng 90° ở từng góc phố.',
        'xe': W.xe_long('#16a34a'), 'chuongTrinh': ct,
        'giaiThichCode': 'Xe lấy pin B vì nó nằm sẵn trên đường tới trạm sạc. Lúc về, xe đi lại đúng các đoạn phố đó theo thứ tự ngược.',
        'sao': 3,
    })


# ---------- Junior 1. Thu bóng đèn cũ: suy luận loại trừ ----------
def thu_den():
    san = 'wro-2019-ngoi-nha-bon-phong'
    XP, YP = 55, 50                                 # tâm phòng = chỗ đặt bóng đèn
    PHONG = [(1, 1, 1), (1, -1, 2), (-1, 1, 0), (-1, -1, 3)]     # bên phải: vàng, xanh lá; bên trái: đỏ, xanh dương
    v = Ve(200, 180, (232, 224, 208))
    for i in range(-10, 10):
        for j in range(-9, 9):
            if (i + j) % 2:
                v.hop(i * 10 + 5, j * 10 + 5, 10, 10, (226, 217, 199))
    for sx, sy, m in PHONG:
        c = rgb(MAU[m][1])
        v.hop(sx * XP, sy * YP, 48, 44, c)
        v.hop(sx * XP, sy * YP, 45, 41, nhat(c))
        v.hop(sx * XP, sy * YP, 26, 32, (130, 130, 130))        # xám vừa: nhìn từ 27 cm, sàn trống đọc khoảng 37, có bóng đen thì khoảng 24 (ngưỡng đen là 30)
    v.hop(0, 51, 34, 36, (30, 30, 34))
    v.hop(0, 51, 31, 33, (170, 174, 182))
    v.hop(0, 0, 26, 26, (30, 30, 34))
    v.hop(0, 0, 24, 24, (250, 250, 250))
    san_phang(san, 'Ngôi nhà bốn phòng', 'Hành lang ở giữa nhà. Bên phải có phòng vàng (trên) và phòng xanh lá (dưới), bên trái có phòng đỏ (trên) và phòng xanh dương (dưới). Thùng rác là ô xám ở giữa phía trên. Sân 200 cm × 180 cm có tường.', v.im, 0.2)
    tuong = [dict(hop(sx * 27, sy * 52, 2.4, 34, 9, '#E5E7EB', {'mass': 100, 'friction': 0.9, 'restitution': 0}), ten='vách %s %s' % (d, p), tenEn='%s %s wall' % (de, pe))
             for sx, p, pe in ((1, 'bên phải', 'right'), (-1, 'bên trái', 'left')) for sy, d, de in ((1, 'trên', 'upper'), (-1, 'dưới', 'lower'))]
    ban = [{'vatThe': [tru(XP, a * YP, 4.6, 3.8, '#111111', W.KEO_DUOC, ('bóng đèn cũ bên phải', 'old right bulb')),
                       tru(-XP, b * YP, 4.6, 3.8, '#111111', W.KEO_DUOC, ('bóng đèn cũ bên trái', 'old left bulb'))]} for a, b in ((1, -1), (-1, 1), (-1, -1), (1, 1))]
    ca_hai = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Cả hai bóng đèn cũ nằm trong thùng rác (40 điểm)'}]
    b = BIEN('bên')
    sau = ['+', 34, ['*', 6, b]]
    ct = [GIO, ['toc', 60], ['datBien', 'bên', 1],
          ['lap', 2, [['phai', ['*', 90, b]], ['di', XP], ['trai', ['*', 90, b]], ['di', 27],
                      ['neu', ['mau', 'GIUA', 'BLACK'], [['di', 6], HA, ['lui', 33]],
                       [['lui', 27], ['phai', 180], ['di', 33], HA, ['lui', 33], ['phai', 180]]],
                      ['trai', ['*', 90, b]], ['di', XP], ['phai', ['*', 90, b]], ['di', sau], GIO, ['lui', sau], ['datBien', 'bên', ['*', -1, b]]]]]
    W.luu_wro(NAM, 'j', 1, 'thu-bong-den-cu', san, {
        'tieuDe': 'Thu bóng đèn cũ', 'tieuDeEn': 'Collect the old light bulbs', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': tuong, 'bienThe': ban,
        'vung': {'rac': vung(0, 51, 31, 33, ten='thùng rác', tenEn='trash area', an=True), 'giua': vung(0, 0, 24, 24, ten='ô xuất phát', tenEn='start area', an=True)},
        'diemSo': [{'vatThe': [4, 5], 'vung': 'rac', 'diem': 20}],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Ngôi nhà sắp thay đèn mới, nhưng còn **hai bóng đèn cũ** màu đen. Hãy bỏ cả hai vào **thùng rác** (ô xám viền đen). Mỗi bóng được **20 điểm**.\n\n'
                 '**Manh mối**: bên **phải** nhà có đúng **một** bóng cũ, nằm ở phòng **vàng** hoặc phòng **xanh lá**. Bên **trái** cũng có đúng **một** bóng cũ, nằm ở phòng **đỏ** hoặc phòng **xanh dương**. Mỗi lần bấm Chạy, chỗ nằm lại thay đổi.\n\n'
                 'Vậy phải ngó vào mấy phòng thì biết chắc cả hai bóng ở đâu? Đừng làm xê dịch bốn **vách tường**, và cuối cùng hãy về **ô xuất phát**.\n\n'
                 '**Số đo**: xe đứng giữa nhà, mũi chỉ lên. Trục của hai phòng mỗi bên cách xe **55 cm**. Bóng đèn cách hành lang **50 cm**, lên hoặc xuống. Tâm thùng rác cách ô xuất phát **51 cm** về phía trên.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** ở đầu tay: từ giữa hành lang, đi về phía bóng **27 cm** thì biết có bóng đen hay chỉ là sàn xám, đi thêm **6 cm** thì bóng nằm trong lồng. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Suy luận loại trừ.** Biết chắc bóng nằm ở một trong hai phòng. Phòng này **không có** thì phòng kia **phải có**. Một câu hỏi có hoặc không cho đúng **1 bit** thông tin. Hãy đếm xem cả nhà có mấy khả năng, rồi xem cần ít nhất mấy câu hỏi.\n\n'
                    'Vì vậy "không thấy" cũng là một câu trả lời có ích, không phải là lỗi.\n\n'
                    '**Vì sao thấy được màu đen?** Vật đen **hấp thụ** gần hết ánh sáng chiếu vào, còn sàn xám **phản xạ** được gần một nửa. Cảm biến nhận về rất ít ánh sáng thì báo đen.\n\n'
                    '**Hai bên đối xứng.** Soi gương nửa nhà bên phải thì được nửa nhà bên trái: quãng đường giữ nguyên, chiều quay đổi ngược. Riêng thùng rác dùng chung cho cả hai bóng, nên bóng vào trước phải chừa chỗ cho bóng vào sau.\n\n'
                    'Ngoài đời, bóng đèn cũ không được vứt chung với rác thường. Bóng huỳnh quang có một ít **thủy ngân** độc nên phải thu gom riêng.\n\n'
                    'Nói với học sinh: bạn giấu viên kẹo trong một trong hai bàn tay. Tôi mở tay trái thấy trống, thế là biết ngay kẹo ở tay phải.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Bỏ được ít nhất một bóng đèn cũ vào thùng rác (20 điểm)'}],
        'sao': [
            {'moTa': 'Bỏ được ít nhất một bóng đèn cũ vào thùng rác'},
            {'moTa': 'Bỏ được cả hai, bốn vách còn nguyên chỗ, xe về ô xuất phát',
             'dieuKien': ca_hai + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2, 3]}, {'loai': 'dungTrongVung', 'vung': 'giua'}]},
            {'moTa': 'Bỏ được cả hai, có vòng lặp, tối đa 28 khối', 'dieuKien': ca_hai + [CAN_LAP, khoi_toi_da(28)]},
        ],
        'goiY': ba_muc('Bóng đổi chỗ mỗi lần bấm Chạy, nên đứng chờ ở một phòng thì có thể chờ mãi. Làm bên phải trước: xe ngó vào phòng vàng và không thấy bóng nào. Vậy bóng ở đâu?',
                       'Dù bóng ở phòng trên hay phòng dưới, lấy xong thì xe nên trở về cùng một chỗ, cùng một hướng. Vì sao? Sang bên trái, bạn nhìn mọi thứ như trong gương: điều gì giữ nguyên, điều gì đổi ngược?',
                       'Lấy được bóng mà vẫn 0 điểm? Từ hành lang, thùng rác nằm ở phía nào của xe, và lúc rời thùng bóng có ở lại không? Không thấy bóng đen dù nó ở đó thì xem xe đã dừng đúng chỗ nhìn rõ chưa. Bóng thứ hai không vào hẳn thùng thì xem bóng thứ nhất nằm sâu hay nằm ngay miệng thùng.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe thu gom có lồng và cảm biến màu', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu trên mũi nhìn chúc xuống sàn phòng: thấy đen là có bóng đèn cũ.',
        'xe': W.xe_long('#0f766e', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp lo một bên nhà. Phòng trên không có bóng thì xe sang thẳng phòng dưới mà không hỏi lại. Biến "bên" đổi dấu để quay ngược chiều ở bên kia.',
        'sao': 3,
    })


# ---------- Junior 2. Lắp đèn thông minh: bảng tọa độ trong danh sách ----------
def lap_den():
    san = 'wro-2019-lap-den'
    Y0 = -20                                        # hành lang (gốc tọa độ của học sinh)
    X, Y = [-70, -20, 25, 75], [55, 80, 60, 40]     # tọa độ phòng đỏ, vàng, xanh lá, xanh dương so với chỗ xuất phát
    v = Ve(210, 190, (232, 224, 208))
    v.hop(0, Y0 - 52, 210, 46, TOI)
    v.hop(0, Y0, 210, 24, (206, 198, 180))
    for x in range(-100, 101, 10):
        v.hop(x, Y0, 0.4 if x % 50 else 1, 6 if x % 50 else 12, (150, 140, 120))
    for i in range(4):
        c = rgb(MAU[i][1])
        net(v, [(X[i], Y0), (X[i], Y0 + Y[i])], (206, 198, 180), 16)
        v.hop(X[i], Y0 + Y[i], 34, 26, c)
        v.hop(X[i], Y0 + Y[i], 31, 23, nhat(c, 0.35))
        v.hop(X[i], Y0 + Y[i], 18, 18, (250, 250, 250))
    for i in range(3):
        x = 40 * i - 40
        v.hop(x, Y0 - 50, 10, 10, (72, 72, 80))
    tron(v, 0, Y0, 5, (250, 214, 90))
    san_phang(san, 'Ngôi nhà chờ lắp đèn', 'Kho đèn mới ở phía dưới có ba ngăn cách nhau 40 cm. Phía trên là bốn phòng đỏ, vàng, xanh lá, xanh dương, xa gần khác nhau. Hành lang nằm ngang ở giữa có vạch chia 10 cm. Sân 210 cm × 190 cm có tường.', v.im, 0.2)

    def ban(den):
        """den[i]: số phòng (0–3) của bóng đèn ở ngăn i"""
        return {'vatThe': [tru(40 * i - 40, Y0 - 50, 4.6, 3.8, MAU[m][1], W.KEO_DUOC, ('đèn ' + MAU[m][2], MAU[m][3] + ' light')) for i, m in enumerate(den)],
                'diemSo': [{'vatThe': i, 'vung': 'p%d' % m, 'diem': 20} for i, m in enumerate(den)]}
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba đèn nằm đúng phòng (60 điểm)'}]
    xet = [['datBien', 'phòng', 3]]
    for i in (2, 1, 0):
        xet = [['neu', ['mau', 'GIUA', MAU[i][0]], [['datBien', 'phòng', i]], xet]]
    sau = ['-', ['dsLay', 'Y', BIEN('phòng')], 17]
    ct = [['dsMoi', 'X']] + [['dsThem', 'X', x] for x in X] + [['dsMoi', 'Y']] + [['dsThem', 'Y', y] for y in Y] + [
        GIO, ['toc', 70], ['datBien', 'đang ở', 0], ['datBien', 'ngăn', -40],
        ['lap', 3, [['goi', 'tới x', BIEN('ngăn')], ['phai', 180], ['di', 24]] + xet + [['di', 9], HA, ['lui', 33], ['phai', 180],
                    ['goi', 'tới x', ['dsLay', 'X', BIEN('phòng')]], ['di', sau], GIO, ['lui', sau], ['tangBien', 'ngăn', 40]]],
        ['dinhNghia', 'tới x', [['phai', 90], ['di', ['-', BIEN('a'), BIEN('đang ở')]], ['trai', 90], ['datBien', 'đang ở', BIEN('a')]], ['a']]]
    W.luu_wro(NAM, 'j', 2, 'lap-den-thong-minh', san, {
        'tieuDe': 'Lắp đèn thông minh', 'tieuDeEn': 'Install the smart lights', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': Y0, 'goc': 0}, 'vatThe': [], 'bienThe': [ban(t) for t in ((2, 0, 3), (1, 3, 0), (3, 2, 1), (0, 1, 2))],
        'vung': {'p%d' % i: vung(X[i], Y0 + Y[i], 18, ten='phòng ' + MAU[i][2], tenEn=MAU[i][3] + ' room', an=True) for i in range(4)},
        'diemSo': [], 'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Đèn thông minh đã về kho! Mỗi đèn thuộc về **phòng cùng màu**. Hãy mang **ba đèn** từ kho phía dưới lên đặt vào **ô trắng** trong đúng phòng. Mỗi đèn đúng phòng được **20 điểm**.\n\n'
                 'Mỗi lần bấm Chạy, ba đèn trong kho lại **đổi màu và đổi chỗ**, và luôn có một phòng không có đèn mới.\n\n'
                 'Lấy chỗ xe xuất phát làm **gốc tọa độ**, x tăng sang phải, y tăng lên trên. Tâm các phòng (cm):\n\n'
                 '- phòng 0, **đỏ**: x = **−70**, y = **55**\n- phòng 1, **vàng**: x = **−20**, y = **80**\n- phòng 2, **xanh lá**: x = **25**, y = **60**\n- phòng 3, **xanh dương**: x = **75**, y = **40**\n\n'
                 'Ba ngăn kho ở x = **−40, 0, 40**, cách hành lang **50 cm** về phía dưới. Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** ở đầu tay: từ giữa hành lang, đi về phía kho **24 cm** thì thấy rõ màu đèn, đi thêm **9 cm** thì đèn nằm gọn trong lồng. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Tọa độ là địa chỉ.** Mỗi điểm trên mặt phẳng ứng với đúng một cặp số (x, y). Muốn đi từ x hiện tại tới x mới thì đi một đoạn bằng **x mới − x cũ**: dương là sang phải, âm là sang trái. Ở đây các phòng nằm không đều nên không có công thức nào như "40 × số phòng". Phải **tra bảng**.\n\n'
                    '**Danh sách là một cái bảng.** Nó giữ nhiều con số theo thứ tự, đánh số từ **0**, trùng với số phòng trong đề. Đổi nhà khác thì chỉ cần đổi bảng, chương trình giữ nguyên. Robot giao hàng và máy in 3D cũng chạy theo bảng tọa độ.\n\n'
                    '**Vị trí của xe tính ở đâu?** Quãng đường của xe tính ở trục bánh, còn đèn nằm trong lồng, phía trước trục. Vì vậy quãng xe đi ngắn hơn quãng đèn cần tới.\n\n'
                    '**Đèn LED tiết kiệm điện thế nào?** Bóng dây tóc nung nóng sợi vonfram tới khoảng 2500 °C, hơn 90 % điện năng biến thành nhiệt. Trong LED, electron rơi xuống mức năng lượng thấp hơn và phát ra ánh sáng trực tiếp, nên cùng độ sáng chỉ tốn chừng 1/6 đến 1/8 điện. Đèn **thông minh** còn tự tắt khi không có người.\n\n'
                    'Nói với học sinh: người đưa thư không nhớ mặt từng nhà. Họ đọc tên, tra địa chỉ trong sổ, rồi đi tới đó.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Ít nhất một đèn nằm đúng phòng (20 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một đèn nằm đúng phòng'},
            {'moTa': 'Cả ba đèn nằm đúng phòng', 'dieuKien': du},
            {'moTa': 'Cả ba đèn đúng phòng, tra tọa độ từ danh sách và có khối tự tạo',
             'dieuKien': du + [CAN_LAP, W.can(['lists_getIndex'], 'lấy một mục trong danh sách', 'get an item from a list'), CAN_KHOI_RIENG]},
        ],
        'goiY': ba_muc('Chỉ lấy **một đèn** trước. Kho nằm ở phía nào của hành lang, xe phải nhìn về đâu? Đèn chui vào lồng được khi lồng ở trên cao hay dưới thấp? Lùi ra mà đèn đi theo xe là xong bước này.',
                       'Người đưa thư cần một **quyển sổ địa chỉ** và biết **mình đang đứng ở đâu**. Trong bài này, quyển sổ ghi những con số nào? Màu đèn vừa nhìn thấy giúp tra sổ ra sao? Biết chỗ đứng và chỗ cần tới thì tính ra quãng đi ngang thế nào?',
                       'Đèn đầu đúng, đèn sau lệch ngang? Xem sau mỗi lần đi ngang, xe có ghi lại chỗ đứng mới không. Đèn vào đúng phòng mà quá sâu thì nhớ rằng đèn ở trước trục bánh. Vào nhầm sang phòng bên cạnh thì xem dòng đầu tiên của sổ mang số mấy.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe lắp đèn: lồng và cảm biến màu', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu trên mũi nhìn chúc xuống nên thấy màu đèn trước khi lồng trùm lên.',
        'xe': W.xe_long('#1d4ed8', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Hai danh sách X, Y là bảng địa chỉ của bốn phòng. Màu đèn đổi thành số phòng, số phòng tra ra tọa độ. Khối "tới x" đi một đoạn bằng x mới trừ x cũ.',
        'sao': 3,
    })


for f in (don_khach, doi_pin, thu_den, lap_den):
    f()
