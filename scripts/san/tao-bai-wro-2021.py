# Sinh 4 bài mùa 2021 của chặng 11 "Luyện đề WRO": gỡ bóng đèn hỏng, lắp pin mặt trời (Elementary);
# xếp xe vào bãi, giao pin cho xe điện (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2021.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2021.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, goi_y, tron, net, chu, tru, tam = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru, W.tam
BIEN, GIO, HA, CAN_LAP, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.khoi_toi_da
NAM = 2021
# Đỏ hơi ngả hồng: đỏ cờ #DC2626 khi pha với nền tối thì bị đọc thành "nâu" (Colors.toColor: sắc độ < 45°, độ sáng < 50 %).
DO, VANG, LA, DUONG = '#E11D48', '#FACC15', '#16C016', '#2563EB'
TOI = (44, 44, 50)                                 # nền dưới vật cần đọc màu phải tối
NHE = dict(W.KEO_DUOC, mass=12, friction=0.3)      # vật nhẹ: bánh xe ít trượt khi kéo nhiều lượt nên xe ít trôi
# Bẫy: xe quay TRÁI khi lồng đang giữ vật thì đoạn đi tới sau đó hụt 1 cm; quay phải 270 thì không hụt.
DAT_YEN = {'mass': 100, 'friction': 0.8, 'restitution': 0}


def rgb(hexa):
    return tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))


def dau(tx, ty, g, r):
    """Điểm cách (tx, ty) r cm theo hướng g độ (0 là lên, 90 là phải)."""
    return round(tx + r * math.sin(math.radians(g)), 2), round(ty + r * math.cos(math.radians(g)), 2)


# ---------- Elementary 1. Gỡ bóng đèn hỏng ----------
def go_bong_den():
    san = 'wro-2021-day-den'
    COT, YD, YT = [-62.5 + 25 * i for i in range(6)], 50, -37
    v = Ve(220, 140, (226, 220, 208))
    v.hop(0, YD + 4, 220, 32, TOI)
    for c in COT:
        v.hop(c, YD, 13, 13, (92, 92, 100))
        v.hop(c, YD, 11, 11, (60, 60, 68))
        net(v, [(c, -12), (c, 12)], (196, 188, 172), 0.6)
    net(v, [(-100, 0), (100, 0)], (196, 188, 172), 0.6)
    v.hop(0, YT - 3, 190, 26, (70, 140, 96))
    v.hop(0, YT - 3, 187, 23, (150, 206, 168))
    chu(v, 0, YT - 9, 'TÁI CHẾ', (70, 140, 96), 7)
    san_phang(san, 'Dãy đèn của ngôi nhà', 'Hàng trên có sáu ổ đèn cách nhau 25 cm, hàng dưới là khu tái chế màu xanh lá, lối đi ở giữa. Sân 220 cm × 140 cm có tường.', v.im, 0.2)

    def den(hong):
        """hong: ba cột có bóng đỏ. Vật 0–2 là bóng đỏ, 3–5 là bóng vàng."""
        con = [c for c in range(6) if c not in hong]
        return [tru(COT[c], YD, 4.6, 3.6, DO, W.KEO_DUOC, ('bóng đỏ %d' % (i + 1), 'red bulb %d' % (i + 1))) for i, c in enumerate(hong)] + \
               [tru(COT[c], YD, 4.6, 3.6, VANG, W.KEO_DUOC, ('bóng vàng %d' % (i + 1), 'yellow bulb %d' % (i + 1))) for i, c in enumerate(con)]
    du = [{'loai': 'diemToiThieu', 'diem': 24, 'moTa': 'Cả ba bóng đỏ nằm trong khu tái chế (24 điểm)'}, {'loai': 'vatTheConNguyen', 'vatThe': [3, 4, 5]}]
    ct = [GIO, ['toc', 70],
          ['lap', 6, [['di', 24], ['neu', ['mau', 'GIUA', 'RED'], [['di', 9], HA, ['lui', 33], ['phai', 180], ['di', 20], GIO, ['lui', 20], ['phai', 180]], [['lui', 24]]],
                      ['phai', 90], ['di', 25], ['trai', 90]]]]
    W.luu_wro(NAM, 'e', 1, 'go-bong-den-hong', san, {
        'tieuDe': 'Gỡ bóng đèn hỏng', 'tieuDeEn': 'Remove the broken bulbs', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': [{'vatThe': den(h)} for h in ((0, 2, 5), (1, 2, 4), (0, 3, 4), (1, 3, 5), (3, 4, 5))],
        'vung': {'taiChe': vung(0, YT - 3, 187, 23, ten='khu tái chế', tenEn='recycling area', an=True)},
        'diemSo': [{'vatThe': [0, 1, 2], 'vung': 'taiChe', 'diem': 8}],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Ngôi nhà có **sáu bóng đèn** xếp thành hàng. Ba bóng **đỏ** đã hỏng, ba bóng **vàng** còn tốt. Hãy kiểm tra từng bóng, kéo bóng đỏ về **khu tái chế** màu xanh lá. Mỗi bóng đỏ tới nơi được **8 điểm**. Bóng vàng phải nằm **nguyên chỗ**.\n\n'
                 'Mỗi lần bấm Chạy, bóng hỏng lại nằm ở **ổ khác**, nên xe phải tự nhìn màu.\n\n'
                 '**Số đo**: các ổ đèn cách nhau **25 cm**. Xe đứng ở lối giữa, ngay dưới ổ đầu tiên bên trái. Hàng đèn cách lối giữa **50 cm** về phía trước. Khu tái chế ở phía sau, bắt đầu cách lối giữa **29 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Từ lối giữa đi tới **24 cm** thì **cảm biến màu** thấy rõ bóng đèn, đi thêm **9 cm** thì bóng nằm gọn trong lồng.',
        'nguyenLi': '**Một câu hỏi, hai cách làm.** Với mỗi bóng, xe chỉ hỏi "có thấy màu đỏ không?". Đúng thì kéo đi, sai thì lùi về. Đó là khối **nếu … không thì …**. Cả hai nhánh phải đưa xe về **cùng một chỗ, cùng một hướng**. Nhờ vậy sáu lần lặp giống hệt nhau, dù bóng nào hỏng.\n\n'
                    '**Vì sao cảm biến phân biệt được đỏ và vàng?** Nó chiếu ánh sáng trắng rồi đo phần đỏ, lục, lam dội về. Vật đỏ chỉ phản xạ mạnh ánh sáng đỏ. Vật vàng phản xạ cả đỏ lẫn lục.\n\n'
                    '**Vì sao nên thay đèn cũ?** Đèn sợi đốt cho dòng điện chạy qua dây tóc nóng khoảng 2 500 °C để phát sáng, nên phần lớn điện năng biến thành **nhiệt**. Đèn LED phát sáng nhờ electron đổi mức năng lượng trong chất bán dẫn, ít tỏa nhiệt hơn nhiều. Cùng độ sáng, đèn LED 9 W thay được đèn sợi đốt 60 W.\n\n'
                    'Nói với học sinh: bạn kiểm tra hộp bút, cầm từng cây lên thử. Cây hết mực thì bỏ vào thùng, cây còn viết được thì để lại, rồi sang cây kế tiếp.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 8, 'moTa': 'Đưa ít nhất một bóng đỏ vào khu tái chế (8 điểm)'}],
        'sao': [
            {'moTa': 'Đưa ít nhất một bóng đỏ vào khu tái chế'},
            {'moTa': 'Cả ba bóng đỏ vào khu tái chế, ba bóng vàng còn nguyên chỗ', 'dieuKien': du},
            {'moTa': 'Như sao 2, có vòng lặp và khối nếu, tối đa 20 khối', 'dieuKien': du + [CAN_LAP, W.can(['controls_if'], 'nếu', 'if'), khoi_toi_da(20)]},
        ],
        'goiY': goi_y('Làm với một bóng trước. Tới gần, nhìn màu. Nếu đỏ thì làm gì? Nếu không đỏ thì làm gì?',
                      'Bóng đỏ: đi thêm 9, hạ lồng, lùi 33 (vì 24 + 9 = 33), quay phải 180, đi 20, giơ lồng, lùi 20, quay phải 180. Bóng khác: chỉ lùi 24.',
                      'Xong một bóng thì sang ổ kế tiếp: quay phải 90, đi 25, quay trái 90. Các lệnh này nằm **sau** khối nếu, vì bóng nào cũng cần.',
                      '**Lặp 6 lần** { đi 24, nếu thấy đỏ thì kéo đi, không thì lùi 24, rồi sang ổ kế tiếp }.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe thợ điện: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn chúc xuống nên thấy bóng đèn trước khi lồng trùm lên.',
        'xe': W.xe_long('#00838f', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp kiểm tra một ổ đèn. Thấy đỏ thì kéo bóng về khu tái chế, không thấy đỏ thì lùi về. Cả hai nhánh đều kết thúc ở lối giữa, mặt nhìn lên, nên lệnh sang ổ kế tiếp dùng chung.',
        'sao': 3,
    })


# ---------- Elementary 2. Lắp pin mặt trời theo hướng nắng ----------
def lap_pin():
    san = 'wro-2021-huong-nang'
    XS, XH, XP, RS, RM = -50, 40, -14, 26, 37       # tâm vòng quan sát, tâm nhà, tấm pin; bán kính vòng mặt trời, mặt mái
    v = Ve(190, 120, (166, 200, 140))
    for i in range(-9, 10, 2):
        v.hop(i * 10, 0, 10, 120, (160, 194, 134))
    tron(v, XS, 0, 37, (30, 41, 74))
    tron(v, XS, 0, 36, TOI)
    for n in range(5):
        x, y = dau(XS, 0, 180 + 45 * n, RS)
        tron(v, x, y, 5, (74, 74, 84))
        chu(v, *dau(XS, 0, 180 + 45 * n, RS - 9), str(n), (150, 150, 162), 4)
    net(v, [(XS + 14, 0), (XH - 28, 0)], (222, 205, 170), 12)
    v.hop(XP, 0, 9, 9, (196, 170, 120))
    tron(v, XH, 0, 28.5, (150, 84, 62))
    tron(v, XH, 0, 27, (196, 112, 84))
    for n in range(8):
        net(v, [(XH, 0), dau(XH, 0, 22.5 + 45 * n, 27)], (150, 84, 62), 0.7)
    for n in range(5):
        x, y = dau(XH, 0, 180 + 45 * n, RM)
        v.hop(x, y, 14, 14, (60, 84, 130))
        v.hop(x, y, 12.6, 12.6, (206, 220, 240))
        chu(v, *dau(XH, 0, 180 + 45 * n, 22), str(n), (255, 236, 214), 5)
    san_phang(san, 'Trạm quan sát và ngôi nhà tám mặt mái', 'Bên trái là vòng quan sát với năm vị trí của mặt trời, bên phải là ngôi nhà có năm ô lắp pin. Các hướng cách nhau 45°, đánh số 0 đến 4 như nhau. Sân 190 cm × 120 cm có tường.', v.im, 0.2)
    pin = dict(hop(XP, 0, 4.2, 4.2, 3, '#1D4ED8', dict(W.KEO_DUOC)), ten='tấm pin', tenEn='solar panel')
    ban = []
    for n in range(5):
        x, y = dau(XS, 0, 180 + 45 * n, RS)
        mx, my = dau(XH, 0, 180 + 45 * n, RM)
        ban.append({'vatThe': [tru(x, y, 5.4, 3.6, VANG, dict(DAT_YEN), ('mặt trời', 'sun'))], 'vung': {'huongNang': vung(mx, my, 14)}})
    dung = [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'huongNang'}]
    n = BIEN('n')
    ct = [GIO, ['toc', 60], ['datBien', 'n', 0], ['lapDen', ['mau', 'GIUA', 'YELLOW'], [['phai', 45], ['tangBien', 'n', 1]]],
          ['trai', ['+', 90, ['*', 45, n]]], ['di', 19], HA, ['di', 71], ['phai', ['+', 90, ['*', 45, n]]], ['di', 20], GIO, ['lui', 20]]
    W.luu_wro(NAM, 'e', 2, 'lap-pin-mat-troi', san, {
        'tieuDe': 'Lắp pin mặt trời đúng hướng nắng', 'tieuDeEn': 'Face the solar panel to the sun', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XS, 'y': 0, 'goc': 180}, 'vatThe': [pin], 'bienThe': ban,
        'vung': {'nha': vung(XH, 0, 90, ten='khu nhà', tenEn='house area', an=True), 'huongNang': vung(*dau(XH, 0, 180, RM), 14, ten='ô mái đón nắng', tenEn='sunny roof square', an=True)},
        'hienTiaDo': False, 'soDo': ['mauGiua', 'quayThan', 'thoiGian'],
        'deBai': 'Hãy tìm xem **mặt trời** (cột vàng) đang ở hướng nào, rồi đặt **tấm pin** (khối xanh) vào ô mái **cùng hướng đó** của ngôi nhà.\n\n'
                 'Mỗi lần bấm Chạy, mặt trời ở một trong **năm vị trí** đánh số **0 đến 4**. Vị trí 0 ở ngay trước mũi xe lúc xuất phát. Muốn nhìn vị trí kế tiếp thì quay phải **45°**. Năm ô mái quanh nhà cũng đánh số 0 đến 4 theo đúng các hướng ấy.\n\n'
                 '**Số đo**: xe đứng giữa vòng quan sát, nhìn **xuống dưới**. Tấm pin nằm bên phải sân, cách tâm vòng **36 cm**. Tâm nhà cách tâm vòng **90 cm**. Từ tâm nhà ra giữa mỗi ô mái là **37 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** thấy mặt trời khi xe đứng giữa vòng và nhìn đúng hướng, không cần đi tới.',
        'nguyenLi': '**Vì sao phải quay pin về phía mặt trời?** Cùng một chùm nắng, chiếu **vuông góc** thì dồn vào diện tích nhỏ nhất nên tấm pin nhận nhiều năng lượng nhất. Chiếu nghiêng thì chùm nắng trải rộng ra. Góc giữa tia nắng và đường vuông góc với tấm pin là θ thì công suất nhận được tỉ lệ với **cos θ**: lệch 45° còn khoảng 71 %, lệch 90° thì bằng 0.\n\n'
                    '**Đếm để nhớ hướng.** Xe quay từng nấc 45° cho tới khi thấy vàng, biến **n** đếm số nấc. Tới ngôi nhà, xe không còn thấy mặt trời nữa, nhưng con số n vẫn còn trong bộ nhớ.\n\n'
                    '**Vì sao dùng lại được góc đó ở nhà?** Mặt trời cách ta khoảng 150 triệu km nên các tia nắng tới sân gần như **song song**. Hướng nắng ở vòng quan sát và ở ngôi nhà là một.\n\n'
                    '**Tính góc.** Lúc thấy mặt trời, xe đã quay phải 45 × n độ. Muốn nhìn sang nhà (bên phải sân) thì quay trái **90 + 45 × n** độ. Tới nhà, quay phải đúng chừng đó là xe lại nhìn về hướng nắng.\n\n'
                    'Nói với học sinh: trời lạnh, bạn xòe tay hứng lửa trại. Lòng bàn tay hướng thẳng vào lửa thì ấm nhất, để nghiêng thì bớt ấm.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'nha', 'moTa': 'Đưa tấm pin tới khu nhà'}],
        'sao': [
            {'moTa': 'Đưa tấm pin tới khu nhà, hướng nào cũng được'},
            {'moTa': 'Tấm pin nằm đúng ô mái đón nắng, mặt trời còn nguyên chỗ', 'dieuKien': dung + [{'loai': 'vatTheConNguyen', 'vatThe': 1}]},
            {'moTa': 'Đúng ô đón nắng, dùng lặp đến khi và biến, tối đa 16 khối',
             'dieuKien': dung + [W.can(['controls_whileUntil'], 'lặp đến khi', 'repeat until'), W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable'), khoi_toi_da(16)]},
        ],
        'goiY': goi_y('Xe cần quay mấy nấc 45° mới thấy màu vàng? Mỗi lượt một khác, vậy nên dùng "lặp mấy lần" hay "lặp đến khi"?',
                      'Đặt biến **n** = 0. **Lặp đến khi** thấy màu vàng { quay phải 45, tăng n thêm 1 }.',
                      'Quay trái **90 + 45 × n** thì xe nhìn sang ngôi nhà. Lấy tấm pin: đi 19 (36 − 17), hạ lồng. Đẩy tiếp 71 cm (90 − 19) là trục bánh ở tâm nhà.',
                      'Ở tâm nhà: quay phải **90 + 45 × n**, đi 20 (37 − 17), giơ lồng, lùi 20.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe lắp pin: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn vào chỗ trước mũi để tìm mặt trời. Con quay giúp quay đúng từng nấc 45°.',
        'xe': W.xe_long('#f57c00', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp đến khi quay từng nấc 45° và đếm vào biến n. Xe quay về phía nhà, đẩy tấm pin tới tâm nhà, rồi quay phải 90 + 45 × n để nhìn đúng hướng nắng và đẩy tấm pin ra ô mái.',
        'sao': 3,
    })


# ---------- Junior 1. Xếp xe vào bãi cùng màu ----------
def xep_xe():
    san = 'wro-2021-bai-do'
    YO, Y1, CACH = -30, 14, 16                      # tâm sân quay, xe đầu hàng, khoảng cách hai xe
    BAI = [('RED', DO, 'đỏ', 'red', 90), ('GREEN', LA, 'xanh lá', 'green', 180), ('BLUE', DUONG, 'xanh dương', 'blue', 270)]
    v = Ve(180, 220, (150, 156, 164))
    v.hop(0, 56, 26, 108, TOI)
    for s in (-1, 1):
        net(v, [(s * 11, 4), (s * 11, 108)], (238, 238, 238), 0.7)
    tron(v, 0, YO, 23, (132, 138, 146))
    for _, h, t, _, g in BAI:
        x, y = dau(0, YO, g, 54)
        r, d = (34, 17) if g != 180 else (17, 34)
        v.hop(x, y, r + 1.6, d + 1.6, (245, 245, 245))
        v.hop(x, y, r, d, tuple(int(c * 0.6 + 60) for c in rgb(h)))
        v.hop(x, y, 0.8 if g != 180 else 17, 17 if g != 180 else 0.8, (245, 245, 245))
    san_phang(san, 'Bãi đỗ xe ba màu', 'Sáu xe xếp hàng ở cổng phía trên, cách nhau 16 cm. Ba bãi đỗ nằm bên phải (đỏ), bên trái (xanh dương) và phía dưới (xanh lá) của vòng xoay, mỗi bãi hai chỗ. Sân 180 cm × 220 cm có tường.', v.im, 0.2)
    cot = [tru(x, y, 5, 14, '#F8FAFC', dict(DAT_YEN), ('cột nhà %d' % (i + 1), 'pillar %d' % (i + 1))) for i, (x, y) in enumerate(((-38, 4), (38, 4), (-38, -68), (38, -68)))]

    def hang(tt):
        """tt: màu (0 đỏ, 1 lá, 2 dương) từ đầu hàng tới cuối hàng. Vật 4–5 đỏ, 6–7 lá, 8–9 dương."""
        ds, dem = [None] * 6, [0, 0, 0]
        for i, m in enumerate(tt):
            ds[2 * m + dem[m]] = dict(hop(0, Y1 + CACH * i, 4, 4.8, 3.2, BAI[m][1], dict(NHE)), ten='xe %s %d' % (BAI[m][2], dem[m] + 1), tenEn='%s car %d' % (BAI[m][3], dem[m] + 1))
            dem[m] += 1
        return ds
    vg = {}
    for i, (_, _, t, e, g) in enumerate(BAI):
        x, y = dau(0, YO, g, 54)
        vg['bai%d' % (i + 1)] = vung(x, y, 34 if g != 180 else 17, 17 if g != 180 else 34, ten='bãi ' + t, tenEn=e + ' car park', an=True)
    du = [{'loai': 'diemToiThieu', 'diem': 48, 'moTa': 'Cả sáu xe vào đúng bãi (48 điểm)'}, {'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2, 3]}]
    i, xa, goc = BIEN('i'), BIEN('xa'), BIEN('góc')
    nhanh = lambda ten, g: [['datBien', 'góc', g], ['datBien', 'xa', BIEN(ten)], ['tangBien', ten, -16]]
    ct = [GIO, ['toc', 60], ['datBien', 'i', 0], ['datBien', 'đỏ', 45], ['datBien', 'lá', 45], ['datBien', 'dương', 45],
          ['lap', 6, [['di', ['+', 20, ['*', CACH, i]]],
                      ['neu', ['mau', 'GIUA', 'RED'], nhanh('đỏ', 90), [['neu', ['mau', 'GIUA', 'GREEN'], nhanh('lá', 180), nhanh('dương', 270)]]],
                      ['di', 7], HA, ['lui', ['+', 27, ['*', CACH, i]]], ['phai', goc], ['di', xa], GIO, ['lui', xa], ['trai', goc], ['tangBien', 'i', 1]]]]
    W.luu_wro(NAM, 'j', 1, 'xep-xe-vao-bai', san, {
        'tieuDe': 'Xếp xe vào bãi cùng màu', 'tieuDeEn': 'Park the cars by colour', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': YO, 'goc': 0}, 'vatThe': cot,
        'bienThe': [{'vatThe': hang(t)} for t in ((0, 1, 2, 0, 1, 2), (2, 2, 0, 1, 0, 1), (1, 0, 0, 2, 1, 2), (2, 1, 0, 0, 2, 1), (1, 1, 2, 2, 0, 0))], 'vung': vg,
        'diemSo': [{'vatThe': [4 + 2 * m, 5 + 2 * m], 'vung': 'bai%d' % (m + 1), 'diem': 8} for m in range(3)],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Sáu ô tô đang xếp hàng ở cổng bãi đỗ: hai xe **đỏ** (chạy xăng), hai xe **xanh lá** (chạy điện), hai xe **xanh dương** (lai xăng điện). Hãy đưa **từng xe** vào bãi **cùng màu**. Mỗi xe đúng bãi được **8 điểm**. Đừng đụng bốn **cột nhà** màu trắng.\n\n'
                 'Mỗi lần bấm Chạy, thứ tự xe trong hàng lại **khác**. Mỗi bãi có **hai chỗ**: chỗ xa và chỗ gần.\n\n'
                 '**Số đo** (tính từ tâm vòng xoay, chỗ xe bạn đứng): xe đầu hàng cách **44 cm**, mỗi xe sau xa thêm **16 cm**. Bãi đỏ ở bên phải, bãi xanh lá ở phía sau, bãi xanh dương ở bên trái. Chỗ xa cách tâm **62 cm**, chỗ gần cách **46 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** thấy rõ khi ô tô cách trục bánh **24 cm**, đi thêm **7 cm** thì ô tô nằm gọn trong lồng.\n\n'
                 'Hãy nghĩ trước: hai xe cùng màu mà đỗ cùng một chỗ thì sao?',
        'nguyenLi': '**Quãng đường là hàm bậc nhất.** Xe thứ i trong hàng (đếm từ 0) cách tâm 44 + 16 × i. Trục bánh dừng trước nó 24 cm để đọc màu, nên đi **20 + 16 × i**. Kéo ra thì lùi **27 + 16 × i**, vì đã đi thêm 7 cm.\n\n'
                    '**Mỗi bãi một bộ đếm.** Ba biến *đỏ*, *lá*, *dương* giữ quãng đường tới chỗ trống kế tiếp của từng bãi. Lúc đầu cả ba bằng 62 − 17 = **45**. Đỗ xong một xe thì biến của bãi đó bớt **16**. Phải lấp **chỗ xa trước**, nếu không xe đầu sẽ chặn đường xe sau.\n\n'
                    '**Trạng thái và lệnh tách riêng.** Các khối "nếu" chỉ ghi hai con số *góc* và *xa*. Phần lái xe phía sau dùng chung cho cả ba màu. Thêm một màu thứ tư chỉ cần thêm một nhánh.\n\n'
                    '**Xe điện có gì khác?** Động cơ xăng chỉ biến khoảng một phần ba năng lượng của nhiên liệu thành chuyển động, còn lại thành nhiệt. Động cơ điện đạt khoảng 90 %. Khi phanh, động cơ điện còn chạy ngược thành máy phát và nạp lại một phần năng lượng cho pin.\n\n'
                    'Nói với học sinh: vào rạp phim hàng ghế cụt một đầu, người vào trước phải ngồi tít bên trong. Ngồi ngay ngoài thì người sau hết lối vào.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 16, 'moTa': 'Ít nhất hai xe vào đúng bãi (16 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất hai xe vào đúng bãi'},
            {'moTa': 'Cả sáu xe vào đúng bãi, cột nhà còn nguyên chỗ', 'dieuKien': du},
            {'moTa': 'Như sao 2, có vòng lặp và biến, trong 200 giây',
             'dieuKien': du + [CAN_LAP, W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable'), {'loai': 'thoiGianDuoi', 'giay': 200}]},
        ],
        'goiY': goi_y('Làm với xe đầu hàng trước: tới gần, đọc màu, kéo về tâm, quay về phía bãi, đẩy vào, lùi ra, quay lại.',
                      'Lấy xe thứ i: giơ lồng, đi **20 + 16 × i**, đọc màu, đi 7, hạ lồng, lùi **27 + 16 × i**.',
                      'Trong mỗi nhánh nếu, đặt biến **góc**: đỏ 90, xanh lá 180, xanh dương 270. Rồi quay phải *góc*, đẩy xe, lùi ra, quay trái *góc*.',
                      'Ba biến **đỏ**, **lá**, **dương** bắt đầu bằng 45. Mỗi nhánh đặt *xa* bằng biến của màu đó, rồi tăng biến đó thêm **−16** cho xe sau.'),
        'thoiGianToiDa': 260,
    }, {
        'tenXe': 'Xe kéo ô tô: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn chúc xuống nên thấy màu ô tô trước khi lồng trùm lên.',
        'xe': W.xe_long('#455a64', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến i là thứ tự ô tô trong hàng. Mỗi nhánh nếu ghi góc quay và quãng đường tới chỗ trống của bãi cùng màu, rồi bớt 16 cm cho xe sau. Phần lái xe dùng chung cho cả ba màu.',
        'sao': 3,
    })


# ---------- Junior 2. Giao pin cho xe điện: khảo sát trước, giao sau ----------
def giao_pin():
    san = 'wro-2021-tram-sac'
    COT, YS, YK = [-62.5 + 25 * i for i in range(6)], 34, -40
    v = Ve(220, 140, (168, 174, 182))
    v.hop(0, 0, 210, 30, (96, 102, 112))
    for c in COT:
        v.hop(c, 53, 22, 26, (140, 146, 154))
        for s in (-1, 1):
            v.hop(c + s * 12.5, 48, 0.8, 40, (245, 245, 245))
        v.hop(c, YS, 13, 13, (245, 245, 245))
        v.hop(c, YS, 11.6, 11.6, (190, 196, 204))
    for c in COT[1:4]:
        v.hop(c, YK, 11, 11, (232, 178, 60))
        v.hop(c, YK, 9.4, 9.4, (252, 226, 160))
    chu(v, -62.5, YK, 'KHO', (96, 102, 112), 7)
    san_phang(san, 'Trạm sạc sáu chỗ', 'Sáu ô tô đỗ ở phía trên, cách nhau 25 cm, trước mỗi xe có một thẻ màu trên lối đi và một ô sạc. Kho ba viên pin ở phía dưới, thẳng cột 1, 2, 3. Sân 220 cm × 140 cm có tường.', v.im, 0.2)
    THE = {'g': (LA, 'xanh lá', 'green'), 'b': (DUONG, 'xanh dương', 'blue'), 'r': (DO, 'đỏ', 'red')}
    pin = [dict(hop(COT[1 + i], YK, 3.4, 3.4, 3.2, '#111827', dict(NHE)), ten='viên pin %d' % (i + 1), tenEn='battery %d' % (i + 1)) for i in range(3)]

    def ban(s):
        vat, diem = [], []
        for i, m in enumerate(s):
            h, t, e = THE[m]
            vat += [dict(hop(COT[i], 55, 11, 18, 4.5, h, dict(DAT_YEN), z0=1.5), ten='ô tô %s ở cột %d' % (t, i), tenEn='%s car in column %d' % (e, i)),
                    hop(COT[i], 56, 9, 9, 3, '#1F2937', False, z0=6), tam(COT[i], 0, 11, 11, h)]
            diem.append({'vatThe': [0, 1, 2], 'vung': 'o%d' % i, 'diem': {'g': 10, 'b': 4, 'r': -5}[m]})
        return {'vatThe': vat, 'diemSo': diem}
    du = [{'loai': 'diemToiThieu', 'diem': 24, 'moTa': 'Hai xe điện và một xe lai có pin (24 điểm)'}]
    i, o, pn, n = BIEN('i'), BIEN('ô'), BIEN('pin'), BIEN('n')
    toi = lambda x: ['goi', 'tới cột', x]
    ct = [GIO, ['toc', 70], ['dsMoi', 'xe'],
          ['lap', 6, [['di', 25], ['neu', ['mau', 'GIUA', 'GREEN'], [['dsThem', 'xe', 2]], [['neu', ['mau', 'GIUA', 'BLUE'], [['dsThem', 'xe', 1]], [['dsThem', 'xe', 0]]]]]]],
          ['datBien', 'ô', 5], ['datBien', 'pin', 1], ['datBien', 'mức', 2],
          ['lap', 2, [['datBien', 'i', 0],
                      ['lap', 6, [['neu', ['va', ['=', ['dsLay', 'xe', i], BIEN('mức')], ['<', pn, 4]], [['goi', 'giao pin', i]]], ['tangBien', 'i', 1]]],
                      ['tangBien', 'mức', -1]]],
          ['dinhNghia', 'tới cột', [['di', ['*', 25, ['-', n, o]]], ['datBien', 'ô', n]], ['n']],
          ['dinhNghia', 'giao pin', [toi(pn), ['phai', 90], ['di', 23], HA, ['lui', 23], ['trai', 90], toi(BIEN('xe nào')), ['trai', 90], ['di', 17], GIO, ['lui', 17], ['phai', 90],
                                     ['tangBien', 'pin', 1]], ['xe nào']]]
    xe = W.xe_long('#2e7d32')
    xe['gam'] = [{'loai': 'mau', 'x': 0, 'z': 0}]
    W.luu_wro(NAM, 'j', 2, 'giao-pin-xe-dien', san, {
        'tieuDe': 'Giao pin cho xe điện trước', 'tieuDeEn': 'Batteries for electric cars first', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0] - 25, 'y': 0, 'goc': 90}, 'vatThe': pin, 'bienThe': [ban(s) for s in ('rgbrgb', 'bbrgrg', 'gbrrbg', 'brgbgr', 'ggrbbr')],
        'vung': {'o%d' % k: vung(c, YS, 13, ten='ô sạc cột %d' % k, tenEn='charging square %d' % k, an=True) for k, c in enumerate(COT)},
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Trạm sạc chỉ còn **ba viên pin** mà có **sáu ô tô** đang đỗ. Hãy giao pin sao cho được nhiều điểm nhất. Đặt một viên pin vào ô sạc trước xe **xanh lá** (chạy điện) được **10 điểm**, trước xe **xanh dương** (lai) được **4 điểm**, trước xe **đỏ** (chạy xăng) bị **trừ 5 điểm**.\n\n'
                 'Luôn có hai xe mỗi màu, nhưng mỗi lần bấm Chạy chúng lại **đổi chỗ**. Trên lối đi, trước mỗi xe có một **thẻ cùng màu** để cảm biến dưới gầm đọc.\n\n'
                 'Gặp xe nào giao ngay xe đó thì có thể hết pin trước khi tới xe điện cuối cùng. Hãy **đi xem hết một lượt**, ghi vào **danh sách**, rồi mới giao.\n\n'
                 '**Số đo**: sáu cột đánh số **0 đến 5**, cách nhau **25 cm**. Xe đứng trước cột 0 đúng **25 cm**, nhìn sang phải. Ba viên pin ở cột **1, 2, 3**, cách lối đi **40 cm** về phía dưới. Ô sạc cách lối đi **34 cm** về phía trên.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**.',
        'nguyenLi': '**Thu thập trước, quyết định sau.** Muốn chọn xe đáng giao nhất thì phải biết **đủ cả sáu** xe. Lượt đi đầu ghi mỗi xe thành một con số vào danh sách: 2 là xe điện, 1 là xe lai, 0 là xe xăng. Lượt sau chỉ đọc lại danh sách, không cần cảm biến.\n\n'
                    '**Xét theo mức ưu tiên.** Vòng lặp ngoài cho *mức* bằng 2 rồi 1. Vòng lặp trong dò danh sách, xe nào đúng mức và còn pin thì giao. Đây là thuật toán **tham lam**: luôn lấy món điểm cao nhất còn lại. Ở bài này nó cho kết quả tốt nhất, vì viên pin nào cũng như nhau và mỗi xe chỉ cần một viên.\n\n'
                    '**Danh sách đếm từ 0.** Mục đầu tiên có số thứ tự 0, trùng với số cột trên sân, nên mục thứ i chính là xe ở cột i.\n\n'
                    '**Pin tích trữ năng lượng thế nào?** Khi sạc, ion lithium bị đẩy từ cực dương sang nằm trong cực âm. Khi dùng, chúng tự chạy về, còn electron đi vòng qua dây dẫn làm quay động cơ. Năng lượng (J) = công suất (W) × thời gian (s). Trong ngành điện hay dùng kWh: 1 kWh = 3 600 000 J.\n\n'
                    'Nói với học sinh: bạn có ba vé xem phim mà sáu người muốn đi. Hỏi hết sáu người xem ai thích nhất rồi hãy phát, đừng đưa ngay cho ba người gặp đầu tiên.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 10, 'moTa': 'Được ít nhất 10 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 10 điểm'},
            {'moTa': 'Được điểm cao nhất: hai xe điện và một xe lai có pin (24 điểm)', 'dieuKien': du},
            {'moTa': 'Được 24 điểm, dùng danh sách và vòng lặp, trong 150 giây',
             'dieuKien': du + [CAN_LAP, W.can(['lists_create_with', 'lists_setIndex', 'lists_getIndex'], 'danh sách', 'a list'), {'loai': 'thoiGianDuoi', 'giay': 150}]},
        ],
        'goiY': goi_y('Nếu xe đi từ trái sang và giao ngay cho mọi xe không đỏ, trường hợp nào thì được ít điểm nhất?',
                      'Lượt khảo sát: tạo danh sách trống, **lặp 6 lần** { đi 25, nếu thấy xanh lá thì thêm 2, xanh dương thì thêm 1, còn lại thêm 0 }.',
                      'Lấy pin: tới cột của viên pin, quay phải 90, đi 23, hạ lồng, lùi 23, quay trái 90. Giao: tới cột của ô tô, quay trái 90, đi 17, giơ lồng, lùi 17, quay phải 90. Khối **tới cột (n)**: đi 25 × (n − ô), đặt ô = n.',
                      'Đặt *mức* = 2, **lặp 2 lần** { với i từ 0 đến 5: nếu mục thứ i bằng *mức* **và** *pin* < 4 thì giao pin tới cột i }, rồi giảm *mức* đi 1. Biến *pin* bắt đầu bằng 1 và tăng sau mỗi lần giao.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe giao pin: lồng và mắt màu dưới gầm',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu gắn dưới gầm, ngay giữa hai bánh, đọc thẻ màu trên lối đi.',
        'xe': xe, 'chuongTrinh': ct,
        'giaiThichCode': 'Lượt đầu ghi sáu con số vào danh sách "xe". Sau đó biến "mức" bằng 2 rồi 1: dò danh sách, xe nào đúng mức và còn pin thì gọi khối "giao pin". Khối "tới cột" chạy 25 × (n − ô) cm, số âm thì lùi.',
        'sao': 3,
    })


for f in (go_bong_den, lap_pin, xep_xe, giao_pin):
    f()
