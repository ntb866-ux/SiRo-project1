# Sinh 4 bài mùa 2018 của chặng 11 "Luyện đề WRO": chọn quả chín cho siêu thị, đưa thức ăn về đúng nơi (Elementary);
# gieo cây theo dữ liệu đất, chở cây con tránh rào (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2018.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2018.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, itertools, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, tron, net, chu, tru = W.Ve, W.vung, W.hop, W.san_phang, W.tron, W.net, W.chu, W.tru


def ba_muc(mot, hai, ba):
    """Ba mức gợi ý, xem docs/huong-dan-them-bai.md mục 3b."""
    return [mot, {'noiDung': hai, 'moSauLanThu': 2}, {'noiDung': ba, 'moSauLanThu': 4}]


BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
NAM = 2018
DO, VANG, LA, LAM = '#DC2626', '#FACC15', '#16C016', '#2563EB'
TOI = (44, 44, 50)      # nền dưới vật phải tối thì cảm biến màu nhìn xa mới đọc đúng
CAN_BIEN = W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable')


def vat_keo(x, y, mau, ten, ten_en):
    return tru(x, y, 4.6, 3.6, mau, W.KEO_DUOC, (ten, ten_en))


# ---------- Elementary 1. Chọn quả chín cho siêu thị ----------
def chon_qua_chin():
    san, BUOC, YQ = 'wro-2018-sieu-thi', 36, 50
    COT = [-90 + BUOC * i for i in range(5)]
    v = Ve(230, 150, (238, 236, 228))
    v.hop(0, YQ + 4, 230, 42, TOI)
    v.hop(0, 0, 230, 28, (222, 222, 224))
    for i, c in enumerate(COT):
        v.hop(c, YQ, 9, 9, (70, 70, 78))
        net(v, [(c, -14), (c, 14)], (200, 200, 204), 0.5)
        chu(v, c, YQ + 14, str(i + 1), (150, 150, 160), 6)
    v.hop(0, -53, 220, 24, (150, 30, 34))
    v.hop(0, -53, 216, 20, (232, 176, 170))
    for i in range(-5, 6):
        v.hop(i * 20, -69, 10, 6, (200, 50, 50))
        v.hop(i * 20 + 10, -69, 10, 6, (250, 250, 250))
    v.hop(90, 0, 24, 24, (214, 60, 60))
    v.hop(90, 0, 20, 20, (250, 236, 232))
    san_phang(san, 'Kho trái cây và siêu thị', 'Hàng trên (nền tối) có năm chỗ để quả, cách nhau 36 cm. Dải hồng viền đỏ ở phía dưới là siêu thị. Lối đi ở giữa, ô viền đỏ cuối lối đi là đích. Sân 230 cm × 150 cm có tường.', v.im, 0.2)
    KHAC = {'V': (VANG, 'quả méo (vàng)', 'odd-shaped fruit (yellow)'), 'X': (LA, 'quả xanh', 'unripe fruit (green)'), 'L': (LAM, 'quả hỏng (xanh dương)', 'spoiled fruit (blue)')}

    def ban(xep):
        chin = [vat_keo(COT[i], YQ, DO, 'quả chín %d (đỏ)' % (n + 1), 'ripe fruit %d (red)' % (n + 1)) for n, i in enumerate(i for i, c in enumerate(xep) if c == 'D')]
        return {'vatThe': chin + [vat_keo(COT[i], YQ, *KHAC[c]) for i, c in enumerate(xep) if c != 'D']}
    du = [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Cả ba quả chín vào siêu thị (30 điểm)'}]
    ct = [GIO, ['toc', 70], ['lap', 5, [
        ['di', 24],
        ['neu', ['mau', 'GIUA', 'RED'], [['di', 9], HA, ['lui', 33], ['phai', 180], ['di', 36], GIO, ['lui', 36], ['phai', 180]], [['lui', 24]]],
        ['phai', 90], ['di', BUOC], ['trai', 90]]]]
    W.luu_wro(NAM, 'e', 1, 'chon-qua-chin', san, {
        'tieuDe': 'Chọn quả chín cho siêu thị', 'tieuDeEn': 'Pick ripe fruit for the supermarket', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': [ban(b) for b in ('DXDLD', 'VDDXD', 'DDLDV', 'XDVDD')],
        'vung': {'sieuThi': vung(0, -53, 216, 20, ten='siêu thị', tenEn='supermarket', an=True), 'dich': vung(90, 0, 20, ten='ô đích', tenEn='finish square', an=True)},
        'diemSo': [{'vatThe': [0, 1, 2], 'vung': 'sieuThi', 'diem': 10}],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Kho có **năm quả**, trong đó **ba quả chín màu đỏ** bán được ngay. Hãy đưa các quả đỏ xuống **siêu thị** (dải hồng viền đỏ phía dưới). Mỗi quả được **10 điểm**.\n\n'
                 'Quả vàng, xanh lá và xanh dương sẽ được dùng vào việc khác, nên hãy **để yên** tại chỗ. Mỗi lần bấm Chạy, các quả lại **đổi chỗ**.\n\n'
                 '**Số đo**: năm chỗ để quả cách nhau **36 cm**, cách lối đi **50 cm**. Tâm siêu thị cách lối đi **53 cm** về phía dưới. Xe đứng ngay dưới chỗ số 1. Làm xong thì xe dừng ở **ô đích** cuối lối đi, cách chỗ số 5 thêm 36 cm.\n\n'
                 'Xe có **cánh tay mang lồng**, động cơ cổng **C**: góc **80** là giơ, góc **0** là hạ. Tâm lồng ở trước trục bánh **17 cm**. Đi tới **24 cm** thì **cảm biến màu** thấy rõ quả, đi thêm **9 cm** thì quả nằm gọn trong lồng. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Rẽ nhánh.** Xe làm cùng một việc ở cả năm chỗ: tới gần, nhìn, rồi quyết định. Câu hỏi "có phải màu đỏ không?" chỉ có hai câu trả lời, nên chỉ có hai cách làm tiếp.\n\n'
                    '**Đi bao nhiêu thì về bấy nhiêu.** Tiến rồi lùi cùng một quãng thì **độ dời** bằng 0, xe trở lại đúng chỗ cũ. Hai cách làm tiến vào sâu khác nhau, nên quãng lùi cũng khác nhau.\n\n'
                    '**Vì sao màu báo độ chín?** Quả non có nhiều **diệp lục**, chất này phản xạ ánh sáng lục. Khi chín, diệp lục bị phân huỷ và các sắc tố khác lộ ra hoặc được tạo thêm, ví dụ lycopen ở cà chua phản xạ ánh sáng đỏ. Cảm biến đo phần đỏ, lục, lam dội về để nhận ra điều đó. Màu ở bài này là quy ước, ngoài đời có loại quả chín vẫn xanh.\n\n'
                    'Nói với học sinh: bạn đi dọc quầy cà chua. Quả nào đỏ thì bỏ vào giỏ, không đỏ thì đi tiếp.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Ít nhất hai quả chín vào siêu thị (20 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất hai quả chín vào siêu thị'},
            {'moTa': 'Đủ ba quả chín, các quả khác còn nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [3, 4]}]},
            {'moTa': 'Đủ ba quả chín, dừng ở ô đích, có vòng lặp, tối đa 18 khối', 'dieuKien': du + [{'loai': 'dungTrongVung', 'vung': 'dich'}, CAN_LAP, khoi_toi_da(18)]},
        ],
        'goiY': ba_muc('Làm trọn **một quả** trước. Quả nằm ở phía nào của xe khi xe chạy dọc lối đi? Xe phải nhìn về đâu thì mới thấy màu quả? Quả không đỏ thì xe làm gì?',
                       'Tách việc ở **một chỗ** ra trước, bốn chỗ còn lại làm y như vậy. Xét xong một chỗ, xe phải đứng ở đâu và nhìn về hướng nào thì mới sang chỗ kế tiếp mà không bị lệch?',
                       'Tới siêu thị mà vẫn 0 điểm? Nhìn kĩ lúc xe rời chỗ quả: quả có đi theo không. Rồi nhìn lúc xe rời siêu thị: quả có ở lại không, và nằm **trong** dải hồng hay quá ra ngoài. Ở mỗi lúc đó lồng phải ở trên cao hay dưới thấp? Chỗ đầu đúng mà chỗ sau sai thì so vị trí xe trước và sau khi xét một chỗ.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe chọn quả: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy quả trước khi lồng trùm lên.',
        'xe': W.xe_long('#2e7d32', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp xét một chỗ. Quả đỏ thì trùm lồng, kéo xuống siêu thị rồi quay lại lối đi. Không đỏ thì lùi về lối đi. Sau đó sang chỗ kế tiếp.',
        'sao': 3,
    })


# ---------- Elementary 2. Đưa thức ăn về đúng nơi: hướng là một con số ----------
def dung_noi():
    san, RL, RD = 'wro-2018-thuc-an', 50, 53        # bán kính chỗ lấy, chỗ trả
    dau = lambda g, r: (round(r * math.sin(math.radians(g)), 2), round(r * math.cos(math.radians(g)), 2))
    NOI = [(120, LA, 'thức ăn chưa chín', 'unripe food', 'phòng ủ chín', 'ripening room'), (180, VANG, 'thức ăn xấu mã', 'ugly food', 'xưởng chế biến', 'food factory'),
           (240, LAM, 'thức ăn hỏng', 'spoiled food', 'bể khí sinh học', 'biogas plant')]
    v = Ve(170, 170, (232, 230, 222))
    for g in range(0, 360, 60):
        net(v, [(0, 0), dau(g, 50)], (208, 206, 200), 14)
    for g in (-60, 0, 60):
        tron(v, *dau(g, RL), 16, TOI)
        chu(v, *dau(g, RL + 22), str(g).replace('-', '−') + '°', (90, 90, 96), 5)
    for g, m, *_ in NOI:
        rgb = tuple(int(m[i:i + 2], 16) for i in (1, 3, 5))
        tron(v, *dau(g, RD), 14, (90, 90, 96))
        tron(v, *dau(g, RD), 12.6, rgb)
        tron(v, *dau(g, RD), 9.5, tuple((c + 510) // 3 for c in rgb))
        chu(v, *dau(g, RD + 23), '%d°' % g, (90, 90, 96), 5)
    tron(v, 0, 0, 13, (214, 60, 60))
    tron(v, 0, 0, 11, (250, 246, 240))
    san_phang(san, 'Trạm phân loại thức ăn', 'Sáu lối toả ra từ giữa sân. Ba lối trên (−60°, 0°, 60°) có thức ăn trên nền tối. Ba lối dưới: phòng ủ chín xanh lá ở 120°, xưởng chế biến vàng ở 180°, bể khí sinh học xanh dương ở 240°. Sân 170 cm × 170 cm có tường.', v.im, 0.2)
    giu = {'mass': 60, 'friction': 0.8, 'restitution': 0}
    rao = [dict(hop(s * 55, 0, 16, 3, 6, '#F8FAFC', dict(giu)), ten='rào trắng ' + t, tenEn=e + ' white barrier') for s, t, e in ((1, 'phải', 'right'), (-1, 'trái', 'left'))]
    ban = [{'vatThe': [vat_keo(*dau(g, RL), n[1], n[2], n[3]) for g, n in zip(hg, NOI)]} for hg in ((0, 60, -60), (60, -60, 0), (-60, 0, 60), (0, -60, 60))]
    vg = {'noi%d' % i: dict(vung(*dau(n[0], RD), 16, ten=n[4], tenEn=n[5], an=True)) for i, n in enumerate(NOI)}
    vg['giua'] = vung(0, 0, 16, ten='vòng tròn giữa sân', tenEn='centre circle', an=True)
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba món về đúng nơi (60 điểm)'}]
    xet = [['neu', ['mau', 'GIUA', m], [['datBien', 'đích', g]]] for m, g in (('GREEN', 120), ('YELLOW', 180), ('BLUE', 240))]
    ct = [GIO, ['toc', 70], ['datBien', 'hướng', 0], ['datBien', 'kệ', -60],
          ['lap', 3, [['goi', 'quay tới', BIEN('kệ')], ['di', 24]] + xet + [['di', 9], HA, ['lui', 33], ['goi', 'quay tới', BIEN('đích')],
                      ['di', 36], GIO, ['lui', 35.5], ['tangBien', 'kệ', 60]]],
          ['dinhNghia', 'quay tới', [['phai', ['-', BIEN('n'), BIEN('hướng')]], ['datBien', 'hướng', BIEN('n')]], ['n']]]
    W.luu_wro(NAM, 'e', 2, 'thuc-an-dung-noi', san, {
        'tieuDe': 'Đưa thức ăn về đúng nơi', 'tieuDeEn': 'Send each food to the right place', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': rao, 'bienThe': ban, 'vung': vg,
        'diemSo': [{'vatThe': 2 + i, 'vung': 'noi%d' % i, 'diem': 20} for i in range(3)],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Thức ăn không bán được vẫn còn ích, đừng vứt đi! Hãy đưa **ba món** về đúng nơi, mỗi món được **20 điểm**:\n\n'
                 '**Xanh lá** (chưa chín) tới **phòng ủ chín**, hướng **120°**. **Vàng** (xấu mã) tới **xưởng chế biến**, hướng **180°**. **Xanh dương** (đã hỏng) tới **bể khí sinh học**, hướng **240°**.\n\n'
                 'Ba món nằm ở ba lối phía trên, hướng **−60°, 0°, 60°**. Mỗi lần bấm Chạy, chúng lại **đổi chỗ**. Đừng làm xê dịch hai **rào trắng**. Làm xong thì xe đứng ở **vòng tròn giữa sân**.\n\n'
                 '**Hướng** là góc tính từ hướng nhìn lên, quay phải thì tăng. Xe đứng giữa sân, mũi ở hướng 0°. Xe quay được góc bất kì, không chỉ 90°.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ). Từ giữa sân đi **24 cm** thì **cảm biến màu** thấy rõ món ăn, đi thêm **9 cm** thì món ăn nằm trong lồng. Chở tới nơi: đi **36 cm** rồi giơ lồng. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Hướng là một con số.** Muốn biết phải quay bao nhiêu thì so hướng đang nhìn với hướng cần nhìn. Kết quả mang dấu âm nghĩa là quay về phía ngược lại. Muốn so được, xe phải luôn biết mình đang nhìn về đâu.\n\n'
                    '**Màu chỉ là kí hiệu.** Nhìn màu xong, xe chỉ cần nhớ nơi phải tới. Từ đó chương trình làm toán với con số, không cần nhìn màu nữa.\n\n'
                    '**Vì sao đưa về ba nơi này?** Nhiều loại quả vẫn chín tiếp sau khi hái, nhờ khí **etilen** do chính chúng toả ra; phòng ủ giữ khí và nhiệt độ thích hợp. Quả méo vẫn ngon, làm mứt hay nước ép được. Thức ăn hỏng thì vi khuẩn phân huỷ khi **không có oxi**, sinh ra khí **metan** dùng để đun nấu. Đó là chuyển hoá năng lượng hoá học trong thức ăn thành nhiệt.\n\n'
                    'Nói với học sinh: mặt đồng hồ chỉ số 2, muốn tới số 6 thì kim đi 6 − 2 = 4 số. Hướng của xe cũng trừ như vậy.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Ít nhất một món về đúng nơi (20 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một món về đúng nơi'},
            {'moTa': 'Cả ba món đúng nơi, rào trắng còn nguyên, xe về giữa sân', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1]}, {'loai': 'dungTrongVung', 'vung': 'giua'}]},
            {'moTa': 'Cả ba món đúng nơi, có vòng lặp và khối tự tạo', 'dieuKien': du + [CAN_LAP, CAN_KHOI_RIENG]},
        ],
        'goiY': ba_muc('Xe đang nhìn về hướng 60°, muốn nhìn về hướng 180° thì quay bao nhiêu độ, về phía nào? Bạn làm phép tính gì?',
                       'Mỗi món có hai hướng cần nhớ: hướng tới **lấy** và hướng tới **trả**. Hướng nào biết trước, hướng nào phải nhìn màu mới biết? Xe còn phải nhớ thêm một điều nữa thì mới tính được góc quay. Đó là điều gì?',
                       'Món đầu đúng, món sau sai? Sau mỗi lần quay, xe có còn nhìn về hướng 0° nữa không? Hãy đọc to "xe đang nhìn về hướng …" sau từng lần quay và so với xe trên sân.'),
        'thoiGianToiDa': 180,
    }, {
        'tenXe': 'Xe phân loại thức ăn: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng, động cơ cổng C. Cảm biến màu nhìn xa đọc màu món ăn. Con quay giúp quay đúng góc.',
        'xe': W.xe_long('#f9a825', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "kệ" là hướng của món đang lấy, "đích" là hướng của nơi nhận, "hướng" là hướng xe đang nhìn. Khối "quay tới" quay phải n − hướng độ, số âm thì xe quay trái. Đẩy một món tới nơi thì xe đi hụt khoảng nửa cm, nên lúc về chỉ lùi 35,5 để hụt không cộng dồn qua ba món.',
        'sao': 3,
    })


# ---------- Junior 1. Gieo cây theo dữ liệu đất: đọc hết, ghi vào danh sách, rồi mới làm ----------
def du_lieu_dat():
    san, X0, BT, BR, YC = 'wro-2018-du-lieu-dat', -108, 17, 35, 45
    THE = [X0 + BT * (i + 1) for i in range(4)]
    RUONG = [THE[-1] + BR * (i + 1) for i in range(4)]
    v = Ve(250, 140, (196, 186, 150))
    v.hop(0, 0, 250, 30, (214, 206, 176))
    v.hop(X0, 0, 22, 26, (60, 150, 80))
    v.hop(X0, 0, 18, 22, (244, 244, 240))
    v.hop(sum(THE) / 4, 0, BT * 4 + 2, 20, (120, 124, 130))
    for i, c in enumerate(RUONG):
        v.hop(c, YC, 14, 14, (150, 204, 130))
        v.hop(c, -YC - 1, 25, 25, (120, 84, 52))
        for j in range(-2, 3):
            v.hop(c + j * 5, -YC - 1, 1.6, 23, (98, 66, 40))
        v.hop(c, -YC, 17, 17, (168, 126, 84))
        chu(v, c, YC + 14, str(i + 1), (80, 74, 50), 6)
        chu(v, THE[i], 15.5, str(i + 1), (80, 74, 50), 5)
    san_phang(san, 'Cánh đồng có số liệu đất', 'Bên trái là dải bốn thẻ số liệu đất, trắng hoặc đen. Bên phải là bốn thửa ruộng ở hàng dưới, mỗi thửa có một cây con chờ sẵn ở hàng trên. Lối đi nằm ngang ở giữa. Sân 250 cm × 140 cm có tường.', v.im, 0.2)

    def ban(tot):
        """tot: số thứ tự (0–3) của hai thửa màu mỡ. Cây con xếp thửa tốt trước, thửa xấu sau."""
        xau = [i for i in range(4) if i not in tot]
        vat = [vat_keo(RUONG[i], YC, LA, 'cây con số %d' % (i + 1), 'seedling %d' % (i + 1)) for i in list(tot) + xau]
        return {'vatThe': vat + [W.tam(THE[i], 0, 13, 14, '#FFFFFF' if i in tot else '#111111') for i in range(4)]}
    vg = {'ruong%d' % (i + 1): vung(c, -YC, 17, ten='thửa ruộng %d' % (i + 1), tenEn='field %d' % (i + 1), an=True) for i, c in enumerate(RUONG)}
    vg['hang'] = vung(sum(RUONG) / 4, -YC, BR * 3 + 17, 17, ten='hàng ruộng', tenEn='row of fields', an=True)
    ds_ban = []
    for tot in itertools.combinations(range(4), 2):
        b = ban(tot)
        b['diemSo'] = [{'vatThe': n, 'vung': 'ruong%d' % (i + 1), 'diem': 25} for n, i in enumerate(tot)] + [{'vatThe': [2, 3], 'vung': 'hang', 'diem': -25}]
        ds_ban.append(b)
    du = [{'loai': 'diemToiThieu', 'diem': 50, 'moTa': 'Trồng đúng cả hai thửa màu mỡ (50 điểm)'}]
    ct = [GIO, ['toc', 60], ['dsMoi', 'đất'],
          ['lap', 4, [['di', BT], ['dsThem', 'đất', ['sang', 'GIUA']]]],
          ['moi', 'thẻ', 'đất', [['di', BR], ['neu', ['>', BIEN('thẻ'), 50],
              [['trai', 90], ['di', 28], HA, ['lui', 28], ['phai', 180], ['di', 28], GIO, ['lui', 28], ['trai', 90]]]]]]
    W.luu_wro(NAM, 'j', 1, 'gieo-theo-du-lieu-dat', san, {
        'tieuDe': 'Gieo cây theo dữ liệu đất', 'tieuDeEn': 'Plant by the soil data', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': X0, 'y': 0, 'goc': 90}, 'vatThe': [], 'bienThe': ds_ban, 'vung': vg,
        'diemSo': ds_ban[0]['diemSo'], 'hienTiaDo': False, 'soDo': ['doSangGiua', 'thoiGian'],
        'deBai': 'Nông trại đo đất trước khi trồng. Kết quả nằm trên **bốn thẻ** ở đầu lối đi: thẻ **trắng** là đất màu mỡ, thẻ **đen** là đất bạc màu. Thẻ số 1 nói về **thửa ruộng 1**, thẻ số 2 về thửa 2, cứ thế tới 4.\n\n'
                 'Hãy đọc thẻ, rồi chỉ trồng cây con vào các thửa **màu mỡ**. Mỗi cây trồng đúng được **25 điểm**. Trồng vào thửa bạc màu thì **bị trừ 25 điểm**, nên cây con ở đó phải để yên. Mỗi lần bấm Chạy, các thẻ lại **đổi màu**.\n\n'
                 '**Số đo**: xe nhìn sang phải. Thẻ 1 cách xe **17 cm**, các thẻ cách nhau **17 cm**. Thửa 1 cách thẻ 4 **35 cm**, các thửa cách nhau **35 cm**. Cây con nằm phía trên lối đi **45 cm**, thửa ruộng nằm phía dưới **45 cm**.\n\n'
                 'Xe có **mắt dò line** ngay giữa hai bánh để đọc thẻ, và **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ). Tâm lồng ở trước trục bánh **17 cm**, còn mọi khoảng cách ở trên tính từ **trục bánh**. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.\n\n'
                 'Khi tới thửa ruộng thì xe đã đi qua thẻ mất rồi. Xe nhớ bằng cách nào?',
        'nguyenLi': '**Đo trước, làm sau.** Bốn thẻ đọc ở đầu đường, còn việc trồng diễn ra ở phía sau, nên số đo phải được **lưu lại**. Một **danh sách** giữ bốn số đo theo đúng thứ tự. Mục thứ nhất ứng với thửa 1, mục thứ tư ứng với thửa 4: vị trí trong danh sách chính là vị trí trên cánh đồng.\n\n'
                    '**Mắt dò line phân biệt trắng và đen thế nào?** Nó chiếu tia hồng ngoại xuống sàn và đo phần dội về. Mặt trắng phản xạ nhiều, số đo gần 100. Mặt đen hấp thụ gần hết, số đo gần 0. Chọn một **ngưỡng** nằm giữa hai số đó là phân biệt được.\n\n'
                    '**Nông nghiệp chính xác** làm đúng như vậy: máy đo độ ẩm, độ pH, lượng đạm ở từng thửa, lập bản đồ, rồi chỉ gieo và bón ở chỗ cần. Nhờ thế đỡ tốn giống, phân và nước. Trắng và đen ở bài này chỉ là kí hiệu. Đất thật giàu mùn thường có màu **sẫm**.\n\n'
                    'Nói với học sinh: đi chợ thì ghi danh sách ở nhà trước. Ra chợ cứ đọc từng dòng, món nào cần thì mua.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 25, 'moTa': 'Được ít nhất 25 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 25 điểm'},
            {'moTa': 'Trồng đúng cả hai thửa màu mỡ, hai cây còn lại nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [2, 3]}]},
            {'moTa': 'Đủ 50 điểm, dùng danh sách và vòng lặp, tối đa 22 khối',
             'dieuKien': du + [W.can(['lists_create_with', 'lists_repeat'], 'danh sách', 'a list'), W.can(W.k.CAN_LAP['khoi'] + ['controls_forEach'], 'lặp', 'a loop'), khoi_toi_da(22)]},
        ],
        'goiY': ba_muc('Chia làm hai việc: việc 1 là đọc bốn thẻ, việc 2 là trồng cây. Việc 2 cần biết gì từ việc 1?',
                       'Bạn đọc bốn thẻ rồi che lại. Bạn phải ghi ra giấy mấy điều, theo thứ tự nào, để tới thửa thứ ba vẫn biết có trồng hay không? Robot cũng cần một chỗ giữ **đủ cả bốn** kết quả.',
                       'Trồng nhầm thửa? So thẻ thứ mấy với thửa thứ mấy: xe đang nhớ cả bốn thẻ hay chỉ nhớ thẻ cuối? Cây không vào giữa thửa? Quãng xe đi không bằng khoảng cách ghi trong đề, vì tâm lồng ở trước trục bánh.'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe gieo cây: lồng và mắt dò line dưới gầm',
        'giaiThichXe': 'Mắt dò line đặt đúng giữa hai bánh, nên xe dừng ở đâu là đọc thẻ ở đó. Cánh tay ở mũi mang lồng, động cơ cổng C.',
        'xe': dict(W.xe_long('#6d4c41'), gam=[{'loai': 'doLine', 'x': 0, 'z': 0}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp đầu đọc bốn thẻ và ghi độ sáng vào danh sách "đất". Vòng lặp sau đi qua từng thửa, lấy từng mục trong danh sách theo thứ tự. Mục lớn hơn 50 là đất màu mỡ thì trồng.',
        'sao': 3,
    })


# ---------- Junior 2. Chở cây con tránh rào: đường vòng có độ dài 0 hoặc 30 ----------
def tranh_rao():
    san, BC, Y0 = 'wro-2018-nong-trai', 60, -20
    COT, XD = [-90, -30, 30], 90
    YC, YR, YF = Y0 - 45, Y0 + 24, Y0 + 77            # cây con, rào, ruộng
    MAU = [(LA, 'xanh lá', 'green'), (VANG, 'vàng', 'yellow'), (DO, 'đỏ', 'red')]
    v = Ve(250, 170, (176, 204, 140))
    v.hop(0, Y0, 250, 24, (214, 200, 164))
    v.hop(0, Y0 + 45, 250, 18, (200, 214, 164))
    for c, (m, *_) in zip(COT, MAU):
        rgb = tuple(int(m[i:i + 2], 16) for i in (1, 3, 5))
        net(v, [(c, Y0), (c, YF)], (214, 200, 164), 18)
        net(v, [(c + 30, Y0), (c + 30, Y0 + 45)], (214, 200, 164), 18)
        v.hop(c, YF + 2, 34, 28, rgb)
        v.hop(c, YF + 2, 31, 25, (120, 84, 52))
        for j in range(-3, 4):
            v.hop(c + j * 4.4, YF + 2, 1.4, 23, (98, 66, 40))
        v.hop(c, YF, 17, 17, (190, 190, 192))
        v.hop(c, YC, 14, 14, tuple((x + 255) // 2 for x in rgb))
    v.hop(XD, Y0, 24, 24, (60, 150, 80))
    v.hop(XD, Y0, 20, 20, (244, 244, 240))
    san_phang(san, 'Nông trại ba màu', 'Ba cột cách nhau 60 cm. Mỗi cột có cây con ở dưới, lối đi ở giữa, ruộng cùng màu ở trên. Từ lối đi lên ruộng có hai đường, đường thẳng và đường vòng bên phải; một trong hai đường bị rào chắn. Ô trắng viền xanh cuối lối đi là đích. Sân 250 cm × 170 cm có tường.', v.im, 0.2)
    cay = [vat_keo(c, YC, m, 'cây con ' + t, e + ' seedling') for c, (m, t, e) in zip(COT, MAU)]

    def ban(co):
        """co[i] = 1: rào chắn đường thẳng của cột i; 0: rào chắn đường vòng."""
        return {'vatThe': [hop(COT[i] + (0 if co[i] else 30), YR, 24, 4, 11, MAU[i][0], 'fixed', ten='rào ' + MAU[i][1], tenEn=MAU[i][2] + ' barrier') for i in range(3)]}
    vg = {'ruong%d' % i: vung(c, YF, 17, ten='ruộng ' + MAU[i][1], tenEn=MAU[i][2] + ' field', an=True) for i, c in enumerate(COT)}
    vg['dich'] = vung(XD, Y0, 20, ten='ô đích', tenEn='finish square', an=True)
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba cây vào đúng ruộng (60 điểm)'}]
    d = BIEN('vòng')
    ct = [GIO, ['toc', 70], ['lap', 3, [
        ['datBien', 'vòng', 0], ['neu', ['<', ['kc'], 40], [['datBien', 'vòng', 30]]],
        ['phai', 90], ['di', 28], HA, ['lui', 28], ['trai', 90],
        ['di', d], ['trai', 90], ['di', 45], ['trai', 90], ['di', d], ['phai', 90], ['di', 15],
        GIO, ['lui', 15], ['phai', 90], ['di', d], ['trai', 90], ['lui', 45], ['phai', 90], ['di', ['-', BC, d]]]]]
    W.luu_wro(NAM, 'j', 2, 'cho-cay-tranh-rao', san, {
        'tieuDe': 'Chở cây con tránh rào', 'tieuDeEn': 'Carry seedlings around the barriers', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': Y0, 'goc': 90}, 'vatThe': cay, 'bienThe': [ban(b) for b in ((1, 0, 1), (0, 1, 0), (1, 1, 0), (0, 0, 1))], 'vung': vg,
        'diemSo': [{'vatThe': i, 'vung': 'ruong%d' % i, 'diem': 20} for i in range(3)],
        'hienTiaDo': True, 'soDo': ['khoangCach', 'quangDuong', 'thoiGian'],
        'deBai': 'Ba nông trại **xanh lá, vàng, đỏ** đang chờ cây con. Hãy chở mỗi cây từ hàng dưới lên **ô xám** trong ruộng **cùng màu** ở ngay phía trên. Mỗi cây đúng ô được **20 điểm**. Xong việc thì xe dừng ở **ô đích** cuối lối đi.\n\n'
                 'Từ lối đi lên mỗi ruộng có **hai đường**: đường **thẳng** và đường **vòng** bên phải. Một trong hai đường bị **rào** chắn, và mỗi lần bấm Chạy, rào lại **đổi chỗ**. Đường thẳng có rào thì đi vòng, không có rào thì đi thẳng. Đừng chạm rào.\n\n'
                 '**Số đo**: xe nhìn sang phải, đứng ngay cột 1. Các cột cách nhau **60 cm**. Cây con ở phía dưới lối đi **45 cm**, ô xám ở phía trên **77 cm**. Rào rộng **24 cm**, cách lối đi **24 cm**. Đường vòng lệch sang phải **30 cm**, đi lên **45 cm** là đã vượt qua hàng rào.\n\n'
                 'Xe có **cảm biến siêu âm bên hông trái**: khi xe nhìn sang phải thì cảm biến nhìn lên phía ruộng. **Cánh tay mang lồng** ở cổng **C** (80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Cảm biến siêu âm** phát tiếng rất cao rồi chờ tiếng vọng. Sóng đi tới vật rồi quay về, nên khoảng cách = tốc độ âm × thời gian : 2. Âm trong không khí đi khoảng 340 m/s. Đường thẳng có rào thì sóng dội về sớm, số đo nhỏ. Không có rào thì sóng đi tới tận tường, số đo lớn hơn nhiều. Hãy xem hai số đó rồi tự chọn ngưỡng ở giữa.\n\n'
                    '**Đường vòng là cộng các độ dời.** Đoạn sang phải và đoạn sang trái dài bằng nhau mà ngược chiều nên triệt tiêu, chỉ còn các đoạn đi lên. Vì vậy xe tới đúng chỗ dù đường vòng rộng hay hẹp.\n\n'
                    '**Đi thẳng cũng là một đường vòng.** Tưởng tượng đường vòng hẹp dần, hẹp dần tới hết: nó thành đường thẳng. Hai đường đi vì vậy viết chung được một cách, chỉ khác nhau một con số.\n\n'
                    'Nói với học sinh: giữa hành lang có vũng nước, bạn bước sang phải, đi qua, rồi bước lại sang trái. Vũng nước nhỏ thì bước sang ít, vũng lớn thì bước sang nhiều.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Ít nhất một cây vào đúng ruộng (20 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một cây vào đúng ruộng'},
            {'moTa': 'Cả ba cây đúng ruộng, không chạm rào, dừng ở ô đích', 'dieuKien': du + [W.KHONG_CHAM, {'loai': 'dungTrongVung', 'vung': 'dich'}]},
            {'moTa': 'Cả ba cây đúng ruộng, dùng vòng lặp và biến, tối đa 30 khối', 'dieuKien': du + [CAN_LAP, CAN_BIEN, khoi_toi_da(30)]},
        ],
        'goiY': ba_muc('Làm trọn **một cây** trước. Cây con nằm phía nào của lối đi, ruộng nằm phía nào? Lấy một chiếc xe đồ chơi đặt lên hình, tự xoay theo từng bước và đọc to: mũi xe đang chỉ về đâu?',
                       'Có hai đường lên ruộng: đường thẳng và đường vòng qua bên phải rào. Nhờ con số nào mà xe biết đường thẳng có rào hay không? Phải hỏi con số đó lúc xe đang đứng ở đâu, nhìn hướng nào? Biết rồi thì nhớ lại, vì cả lúc lên lẫn lúc về đều cần.',
                       'Xe rẽ sai phía? Trái, phải là của **xe**, không phải của bạn đang nhìn màn hình. Cây không đi theo thì quãng xe đi chưa tính chỗ lồng ở trước trục bánh. Cột đầu đúng, cột sau lệch sang phải thì xem đi vòng xong xe có về đúng cột cũ không.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe chở cây con: lồng và siêu âm bên hông',
        'giaiThichXe': 'Cảm biến siêu âm gắn bên hông trái nên lồng ở mũi không che mất. Cánh tay ở mũi mang lồng, động cơ cổng C.',
        'xe': dict(W.xe_long('#00838f'), sa=[{'gia': 'trai', 'loai': 'sieuAm', 'u': 0, 'goc': 0, 'cao': 6}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "vòng" là độ lệch sang phải: 30 khi đường thẳng có rào, 0 khi không. Mọi cột dùng chung một chuỗi lệnh. Cuối vòng lặp, xe đi 60 − vòng để tới đúng cột kế tiếp.',
        'sao': 3,
    })


for f in (chon_qua_chin, dung_noi, du_lieu_dat, tranh_rao):
    f()
