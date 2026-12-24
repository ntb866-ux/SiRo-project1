# Sinh 4 bài mùa 2023 của chặng 11 "Luyện đề WRO": dò cá voi bằng siêu âm, nhấc rác khỏi hầm tàu (Elementary);
# kéo cáp quang theo biển màu, xoay giàn pin mặt trời (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2023.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2023.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, goi_y, tron, net, chu, tru, tam = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru, W.tam
BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
NAM = 2023
CAN_BIEN = W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable')
VAT_NANG = {'mass': 100, 'friction': 0.8, 'restitution': 0}


def song_bien(v, rong, dai, mau):
    """Vân sóng: các cung nhỏ rải đều trên nền nước."""
    for h, y in enumerate(range(int(-dai / 2) + 8, int(dai / 2), 14)):
        for x in range(int(-rong / 2) + 6 + (h % 2) * 12, int(rong / 2), 24):
            net(v, [(x + t, y + 1.1 * math.sin(t * 0.78)) for t in range(9)], mau, 0.5)


# ---------- Elementary 1. Dò cá voi bằng tiếng vọng ----------
def do_ca_voi():
    san = 'wro-2023-vinh-ca-voi'
    X0, YL, BUOC, XA = -60, -15, 35, 37             # chỗ xuất phát, làn xe, khoảng cách hai vòng tròn, cá voi cách làn xe
    XV = X0 - 37                                    # tâm vùng ngắm cá voi
    v = Ve(230, 130, (74, 148, 196))
    song_bien(v, 230, 130, (92, 164, 208))
    v.hop(XV, YL, 24, 24, (20, 60, 130))
    v.hop(XV, YL, 21, 21, (150, 206, 232))
    # hình cá voi vẽ trên vùng ngắm: thân tròn, đuôi chẻ đôi, tia nước
    tron(v, XV - 1.5, YL - 1, 5.2, (40, 82, 140))
    v.hop(XV - 1.5, YL + 3, 12, 4, (150, 206, 232))
    v.d.polygon([v.p(XV + a, YL + b) for a, b in ((1, -4), (7, 2.5), (4.2, 4), (7.2, 3.6), (9.4, 5), (8.6, 1.6), (3.5, -5.5))], fill=(40, 82, 140))
    tron(v, XV - 4.2, YL - 0.6, 0.6, (240, 244, 248))
    for a in (-2.4, 0, 2.4):
        net(v, [(XV - 2, YL + 3), (XV - 2 + a, YL + 6.5)], (240, 248, 252), 0.6)
    v.hop(X0, YL, 20, 20, (240, 244, 248))
    for i in range(1, 5):
        x = X0 + BUOC * i
        net(v, [(x, YL), (x, YL + XA - 9)], (128, 188, 222), 0.6)
        tron(v, x, YL + XA, 7, (240, 244, 248))
        tron(v, x, YL + XA, 6, (110, 176, 214))
        chu(v, x, YL - 9, str(i), (232, 242, 250), 7)
    net(v, [(X0 + 10, YL), (X0 + 4 * BUOC, YL)], (128, 188, 222), 0.6)
    san_phang(san, 'Vịnh cá voi', 'Vịnh biển 230 cm × 130 cm có tường. Ô trắng là chỗ xuất phát, bên trái nó là vùng ngắm cá voi viền xanh đậm. Bốn vòng tròn trắng cách nhau 35 cm nằm phía trên lối đi.', v.im, 0.2)
    SH = [(X0 + 1.5 * BUOC, -48, '#F472B6'), (X0 + 2.5 * BUOC, -48, '#FB923C'), (X0 + 3.5 * BUOC, -48, '#A78BFA')]
    san_ho = [dict(tru(x, y, 5, 6, m, dict(VAT_NANG), ('san hô %d' % (i + 1), 'coral %d' % (i + 1)))) for i, (x, y, m) in enumerate(SH)]
    ca = lambda i: [tru(X0 + BUOC * i, YL + XA, 4.8, 4, '#1E293B', W.KEO_DUOC, ('cá voi', 'whale'))]
    trong = [{'loai': 'vatTheTrongVung', 'vatThe': 3, 'vung': 'ngam', 'moTa': 'Cá voi nằm trong vùng ngắm'}]
    ct = [GIO, ['toc', 60], ['datBien', 'n', 0],
          ['lapDen', ['<', ['kc'], 45], [['di', BUOC], ['tangBien', 'n', 1]]],
          ['trai', 90], ['di', XA - 17], HA, ['lui', XA - 17], ['trai', 90], ['di', ['+', 20, ['*', BUOC, BIEN('n')]]], GIO, ['lui', 20]]
    W.luu_wro(NAM, 'e', 1, 'do-ca-voi', san, {
        'tieuDe': 'Dò cá voi bằng tiếng vọng', 'tieuDeEn': 'Find the whale by its echo', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': X0, 'y': YL, 'goc': 90}, 'vatThe': san_ho, 'bienThe': [{'vatThe': ca(i)} for i in (3, 1, 4, 2)],
        'vung': {'ngam': vung(XV, YL, 21, ten='vùng ngắm cá voi', tenEn='whale watching area', an=True),
                 'nha': vung(X0, YL, 20, ten='ô trắng xuất phát', tenEn='white start square', an=True)},
        'hienTiaDo': True, 'soDo': ['khoangCach', 'quangDuong', 'thoiGian'],
        'deBai': 'Một chú **cá voi** lạc vào vịnh và nằm ở **một trong bốn vòng tròn trắng**. Mỗi lần bấm Chạy, nó lại ở vòng khác. Hãy tìm cá voi rồi đưa nó về **vùng ngắm cá voi** (ô viền xanh đậm bên trái ô xuất phát). Đừng làm đổ **san hô**.\n\n'
                 'Xe nhìn sang **phải**. **Cảm biến siêu âm** gắn ở hông **trái**, nên khi chạy dọc lối đi nó luôn nhìn về phía các vòng tròn. Ngang vòng có cá voi, nó đọc khoảng **30 cm**. Ngang vòng trống, nó thấy tường phía xa và đọc khoảng **74 cm**.\n\n'
                 '**Số đo**: vòng 1 cách chỗ xuất phát **35 cm**, các vòng cách nhau **35 cm**. Tâm vòng tròn cách lối đi **37 cm**.\n\n'
                 'Xe có **cánh tay mang lồng**, động cơ cổng **C**: **80** là giơ, **0** là hạ. Tâm lồng ở trước trục bánh **17 cm**. Khi xe đã quay mặt về bên trái ở ô xuất phát, đi thêm **20 cm** là cá voi nằm giữa vùng ngắm. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Tiếng vọng đo khoảng cách.** Cảm biến phát ra một tiếng siêu âm rồi đợi tiếng dội lại. Âm đi tới vật và quay về nên quãng đường gấp đôi khoảng cách: d = v × t : 2. Trong không khí âm đi khoảng 340 m/s, nên vật cách 30 cm thì tiếng vọng về sau chưa tới 0,002 giây.\n\n'
                    '**Nhiều loài cá voi cũng làm vậy.** Cá voi có răng, cá heo phát tiếng lách cách rồi nghe tiếng dội để tìm mồi trong nước tối. Trong nước biển âm đi khoảng 1500 m/s, nhanh hơn trong không khí hơn 4 lần.\n\n'
                    '**Đếm để nhớ đường về.** Xe không biết trước cá voi ở đâu, nên cũng không biết trước mình sẽ đi bao xa. Các vòng cách đều nhau, vì vậy quãng đường đã đi **tỉ lệ thuận** với số vòng đã ghé. Không đếm thì tìm được cá voi mà lại quên đường về.\n\n'
                    'Nói với học sinh: bạn bịt mắt đi dọc hành lang, vừa đi vừa gõ tường, tới chỗ nghe tiếng khác thì dừng. Muốn quay lại đúng chỗ cũ, bạn phải đếm bước chân lúc đi.',
        'mucTieu': trong,
        'sao': [
            {'moTa': 'Đưa cá voi vào vùng ngắm'},
            {'moTa': 'San hô còn nguyên, xe thả cá voi rồi lùi về ô trắng', 'dieuKien': [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}, {'loai': 'dungTrongVung', 'vung': 'nha'}]},
            {'moTa': 'Dùng cảm biến khoảng cách và biến, tối đa 16 khối', 'dieuKien': [W.can(['sra_khoang_cach'], 'khoảng cách', 'distance'), CAN_BIEN, khoi_toi_da(16)]},
        ],
        'goiY': ['Bịt mắt đi dọc hành lang có bốn cửa, chỉ một cửa đang mở. Nhờ đâu bạn biết mình vừa tới cửa mở? Muốn quay về chỗ cũ, bạn phải nhớ điều gì từ lúc đi?',
                 {'noiDung': 'Chia việc thành ba đoạn: **tìm**, **bắt**, **đưa về**. Lúc tìm, robot ghé từng vòng và nghe xem có cá voi không. Nó cần giữ lại **con số nào** để biết đường về dài bao nhiêu? Lúc bắt, nhớ rằng cảm biến ở **hông trái**, còn lồng ở **mũi** xe. Nghe thấy cá voi rồi thì mũi xe đang nhìn về đâu?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Lồng trùm hụt? Muốn trùm từ trên xuống thì lúc tới gần, lồng phải đang ở trên cao. Vẽ xe nhìn từ trên xuống: tâm vòng cách lối đi 37 cm, tâm lồng đã nhô sẵn 17 cm trước trục bánh. Trục bánh chỉ còn phải đi phần nào? Trùm được mà cá voi lạc chỗ? Vừa trùm xong, xe đang đứng ngoài lối đi. Nó phải trở lại đâu rồi mới chạy về?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe dò cá voi: siêu âm bên hông và lồng',
        'giaiThichXe': 'Cảm biến siêu âm bắt ở giá bên trái, nhìn ngang ra hông xe nên quét được các vòng tròn khi xe chạy dọc lối đi. Cánh tay ở mũi mang lồng, động cơ cổng C.',
        'xe': dict(W.xe_long('#0369a1'), sa=[{'gia': 'trai', 'loai': 'sieuAm', 'u': 0, 'goc': 0, 'cao': 5}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp đi từng đoạn 35 cm tới khi siêu âm thấy vật gần hơn 45 cm, biến n đếm số đoạn. Xe quay trái, hạ lồng trùm cá voi, kéo về lối đi, rồi dùng n để tính quãng đường về vùng ngắm.',
        'sao': 3,
    })


# ---------- Elementary 2. Nhấc rác khỏi hầm tàu ----------
def rac_tau():
    san = 'wro-2023-cang-tai-che'
    C, YH = [-50, 10], 45                           # cột của hai tàu; hầm tàu ở y = 45, khu tái chế ở y = −45
    MAU = [('#16A34A', (22, 163, 74), 'xanh lá', 'green'), ('#EAB308', (234, 179, 8), 'vàng', 'yellow')]
    v = Ve(200, 150, (190, 196, 204))
    v.hop(0, 52, 200, 46, (84, 156, 202))
    for x in range(-94, 96, 24):
        net(v, [(x + t, 69 + 1.1 * math.sin(t * 0.78)) for t in range(9)], (120, 182, 220), 0.5)
    v.hop(0, 28.5, 200, 1.6, (120, 126, 136))
    for c, (_, m, _, _) in zip(C, MAU):
        v.d.polygon([v.p(*d) for d in ((c - 20, YH + 10), (c + 16, YH + 10), (c + 25, YH), (c + 16, YH - 10), (c - 20, YH - 10))], fill=(70, 76, 88))
        v.d.polygon([v.p(*d) for d in ((c - 18, YH + 8), (c + 15, YH + 8), (c + 22, YH), (c + 15, YH - 8), (c - 18, YH - 8))], fill=(150, 112, 84))
        v.hop(c - 13, YH, 5, 11, (236, 238, 240))
        v.hop(c, -YH, 17, 17, m)
        v.hop(c, -YH, 14, 14, tuple(int(a * 0.35 + 255 * 0.65) for a in m))
        net(v, [(c, 0), (c + 30, 0), (c + 30, -YH), (c + 11, -YH)], (222, 226, 232), 1)
    v.hop(C[0], 0, 18, 18, (240, 244, 248))
    san_phang(san, 'Cảng tái chế', 'Phía trên là mặt nước với hai con tàu, phía dưới là hai khu tái chế màu xanh lá và vàng, mỗi khu có hàng rào chắn phía trên. Hai cột cách nhau 60 cm. Sân 200 cm × 150 cm có tường.', v.im, 0.2)
    vat = [dict(hop(c, YH, 3.4, 3.4, 3.5, m[0], dict(W.NANG_DUOC)), magnetic=True, ten='rác ' + m[2], tenEn=m[3] + ' waste') for c, m in zip(C, MAU)]
    for c, m in zip(C, MAU):
        vat.append(dict(hop(c, -YH + 13, 20, 3, 4, '#F8FAFC', {'mass': 40, 'friction': 0.5, 'restitution': 0}), ten='hàng rào ' + m[2], tenEn=m[3] + ' fence'))
    for c in C:                                     # thành hầm cao 1,2 cm quanh khối rác
        for dx, dy, r, d in ((-2.7, 0, 0.6, 6), (2.7, 0, 0.6, 6), (0, -2.7, 4.8, 0.6), (0, 2.7, 4.8, 0.6)):
            vat.append(hop(c + dx, YH + dy, r, d, 1.2, '#334155', castShadows=False))
    vg = {'k%d' % (i + 1): vung(c, -YH, 14, ten='khu tái chế ' + m[2], tenEn=m[3] + ' recycling area', an=True) for i, (c, m) in enumerate(zip(C, MAU))}
    vao = lambda i: {'loai': 'vatTheTrongVung', 'vatThe': i, 'vung': 'k%d' % (i + 1), 'moTa': 'Rác %s nằm trong khu %s' % (MAU[i][2], MAU[i][2])}
    ct = [['dongCoToi', 'C', 60, 850], ['toc', 60],
          ['lap', 2, [['goi', 'lấy rác'], ['phai', 90], ['di', 30], ['phai', 90], ['di', 45], ['phai', 90], ['goi', 'đặt rác'],
                      ['phai', 90], ['di', 45], ['phai', 90], ['di', 30], ['trai', 90]]],
          ['dinhNghia', 'lấy rác', [['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 30]]],
          ['dinhNghia', 'đặt rác', [['di', 15], ['dongCoToi', 'C', 60, 360], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 15]]]]
    W.luu_wro(NAM, 'e', 2, 'nhac-rac-khoi-ham-tau', san, {
        'tieuDe': 'Nhấc rác khỏi hầm tàu', 'tieuDeEn': "Lift the waste out of the ship's hold", 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': C[0], 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': vg,
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Hai con tàu về cảng, mỗi tàu chở một **khối rác** trong **hầm tàu**. Hãy đưa khối **xanh lá** vào khu tái chế xanh lá, khối **vàng** vào khu tái chế vàng.\n\n'
                 'Hầm tàu có **thành cao 1,2 cm**. Kéo ngang thì khối rác vấp vào thành và lật nghiêng, nên phải **nhấc thẳng lên** ít nhất **3 cm** rồi mới lùi ra. Khu tái chế có **hàng rào** chắn phía trên, phải **đi vòng** vào từ bên phải. Đừng đụng đổ hàng rào.\n\n'
                 '**Số đo** (từ chỗ xe đứng): khối rác ở phía trước **45 cm**, khu tái chế ở phía sau **45 cm**, cùng một cột. Lối đi vòng ở bên phải cột **30 cm**. Tàu thứ hai và khu tái chế của nó giống hệt, dời sang phải **60 cm**.\n\n'
                 'Nam châm ở trước trục bánh **15 cm**. **Động cơ C** nâng hạ nam châm: **360°** là chạm nắp khối rác trên sàn, **850°** là cao nhất. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Lúc xuất phát, động cơ C ở góc **0°**, nam châm đang ở thấp nhất.',
        'nguyenLi': '**Vì sao phải nhấc?** Kéo ngang thì thành hầm chặn phần dưới của khối, còn nam châm kéo phần trên. Hai lực ngược chiều đặt ở hai độ cao khác nhau tạo ra **moment** làm khối lật nghiêng, dễ tuột khỏi nam châm. Nhấc lên cao hơn thành thì không còn gì cản. Động cơ C quay từ 360° tới 850° là 490°, mỗi vòng 360° lên 2,51 cm, vậy khối rác lên 490 : 360 × 2,51 ≈ **3,4 cm**, cao hơn thành hầm 1,2 cm.\n\n'
                    '**Đi vòng không phải là đi phí.** Đường thẳng ngắn nhất từ tàu tới khu tái chế bị rào chắn. Đường ngắn nhất xe **đi được** là đường gấp khúc men theo các cạnh của hình chữ nhật. Robot trong kho hàng cũng tìm đường vòng quanh kệ như vậy.\n\n'
                    '**Dời hình.** Tàu thứ hai cùng khu của nó là hình thứ nhất **dời sang phải 60 cm**. Phép dời giữ nguyên mọi độ dài và góc quay. Nếu cuối mỗi lượt xe đứng đúng chỗ bắt đầu nhưng dời 60 cm, vẫn nhìn lên, thì chạy lại y nguyên là xong tàu thứ hai.\n\n'
                    'Nói với học sinh: lấy quả trứng ra khỏi vỉ, bạn không kéo ngang mà nhấc thẳng lên. Muốn vào nhà có cổng đóng thì đi vòng sang cửa bên.',
        'mucTieu': [dict(vao(0))],
        'sao': [
            {'moTa': 'Đưa rác xanh lá vào đúng khu'},
            {'moTa': 'Cả hai khối đúng khu, đã nhấc cao ít nhất 3 cm, hàng rào còn nguyên chỗ',
             'dieuKien': [vao(0), vao(1), {'loai': 'vatTheNhacCao', 'vatThe': 0, 'cao': 3}, {'loai': 'vatTheNhacCao', 'vatThe': 1, 'cao': 3}, {'loai': 'vatTheConNguyen', 'vatThe': [2, 3]}]},
            {'moTa': 'Cả hai khối đúng khu, có vòng lặp và khối tự tạo', 'dieuKien': [vao(0), vao(1), CAN_LAP, CAN_KHOI_RIENG]},
        ],
        'goiY': ['Dùng hai ngón tay gắp cục tẩy ra khỏi hộp bút rồi đặt sang hộp khác. Kể từng việc tay bạn làm. Việc nào phải xong rồi tay mới được rời đi?',
                 {'noiDung': 'Chia một chuyến thành ba phần: **lấy**, **đi vòng**, **đặt**. Lúc lấy, nam châm phải ở trên cao rồi mới tới gần, nếu không nó đụng vào khối rác. Lúc đi vòng, hãy vẽ đường lên giấy: khu tái chế ở **sau lưng** chỗ xuất phát. Tới mỗi khúc gấp, xoay tờ giấy cho mũi xe hướng lên rồi mới chọn quay trái hay quay phải.',
                  'moSauLanThu': 2},
                 {'noiDung': 'Rác tuột giữa đường, hoặc bị kéo theo khi xe rời khu tái chế? Kể lại từng việc của nam châm: chạm, hút, nhấc, rồi tới nơi thì làm ngược lại thế nào. Nam châm dừng lệch khỏi khối rác? Nó nhô ra trước trục bánh 15 cm, cả lúc lấy lẫn lúc đặt. Tàu bên phải sai mà tàu bên trái đúng? Xem lúc xong chuyến đầu, xe đứng ở đâu và mũi xe chỉ về phía nào.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe cẩu rác có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 90°.',
        'xe': W.xe_nang('#15803d'), 'chuongTrinh': ct,
        'giaiThichCode': 'Hai khối tự tạo lo việc lấy và đặt. Vòng lặp lo đường đi: vòng sang phải, xuống dưới, vào khu tái chế, rồi đi lên tới cột tàu kế tiếp. Mỗi lượt kết thúc ở chỗ cách chỗ đầu đúng 60 cm nên lặp lại được.',
        'sao': 3,
    })


# ---------- Junior 1. Kéo cáp quang: đọc biển, nhớ, rồi mới chở ----------
def cap_quang():
    san = 'wro-2023-cap-quang'
    X0, BUOC, YT, YK = -76, 32, 45, 40              # chỗ xuất phát; khoảng cách trạm; trạm và kho cách lối đi
    v = Ve(210, 130, (58, 124, 160))
    song_bien(v, 210, 130, (74, 140, 176))
    v.hop(X0, 0, 26, 104, (176, 182, 190))
    v.hop(X0, 0, 20, 20, (240, 244, 248))
    for y in (YK, -YK):
        tron(v, X0, y, 6, (120, 126, 136))
        tron(v, X0, y, 5, (206, 210, 216))
    net(v, [(X0 + 13, 0), (X0 + 4 * BUOC + 12, 0)], (44, 44, 50), 14)
    for i in range(1, 5):
        x = X0 + BUOC * i
        v.hop(x, YT, 20, 20, (30, 41, 59))
        v.hop(x, YT, 17, 17, (203, 213, 225))
        net(v, [(x, 8), (x, YT - 11)], (92, 158, 192), 0.6)
        chu(v, x, -15, str(i), (226, 236, 244), 7)
    san_phang(san, 'Trạm cáp quang dưới biển', 'Bến cảng xám bên trái, bốn trạm nối số 1 đến 4 cách nhau 32 cm nằm phía trên lối đi màu tối. Trên lối đi, trước mỗi trạm có một biển màu. Sân 210 cm × 130 cm có tường.', v.im, 0.2)
    VANG, LAM, XAM = '#FACC15', '#2563EB', '#8A8F98'
    chinh = [tru(X0, YK, 4.8, 3.2, VANG, W.KEO_DUOC, ('cuộn cáp', 'cable reel')),
             dict(hop(X0, -YK, 4, 4, 3.4, LAM, dict(W.KEO_DUOC)), castShadows=False, receiveShadows=False, ten='máy chủ', tenEn='server'),
             dict(hop(X0 + 1.5 * BUOC, -42, 14, 3, 6, '#DC2626', dict(VAT_NANG)), ten='phao chắn 1', tenEn='barrier 1'),
             dict(hop(X0 + 3.5 * BUOC, -42, 14, 3, 6, '#DC2626', dict(VAT_NANG)), ten='phao chắn 2', tenEn='barrier 2')]
    ban = []
    for cap, may in ((3, 1), (2, 4), (4, 3), (1, 2)):
        mau = lambda i: VANG if i == cap else LAM if i == may else XAM
        x = lambda i: X0 + BUOC * i
        ban.append({'vatThe': [tam(x(i) + 4, 0, 9, 9, mau(i)) for i in range(1, 5)],
                    'vung': {'tramCap': {'x': x(cap), 'y': YT}, 'tramMay': {'x': x(may), 'y': YT}}})
    vao = [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'tramCap', 'moTa': 'Cuộn cáp vào đúng trạm có biển vàng'},
           {'loai': 'vatTheTrongVung', 'vatThe': 1, 'vung': 'tramMay', 'moTa': 'Máy chủ vào đúng trạm có biển xanh dương'}]
    di_tram = ['*', BUOC, BIEN('trạm')]
    ct = [GIO, ['toc', 70], ['datBien', 'i', 0],
          ['lap', 4, [['tangBien', 'i', 1], ['di', BUOC], ['neu', ['mau', 'GIUA', 'YELLOW'], [['datBien', 'cáp', BIEN('i')]]],
                      ['neu', ['mau', 'GIUA', 'BLUE'], [['datBien', 'máy', BIEN('i')]]]]],
          ['lui', 4 * BUOC], ['goi', 'chở', -90, BIEN('cáp')], ['goi', 'chở', 90, BIEN('máy')],
          ['dinhNghia', 'chở', [['phai', BIEN('góc')], ['di', YK - 17], HA, ['lui', YK - 17], ['trai', BIEN('góc')], ['di', di_tram], ['trai', 90], ['di', YT - 17], GIO,
                                ['lui', YT - 17], ['phai', 90], ['lui', di_tram]], ['góc', 'trạm']]]
    W.luu_wro(NAM, 'j', 1, 'keo-cap-quang', san, {
        'tieuDe': 'Kéo cáp quang dưới biển', 'tieuDeEn': 'Lay the undersea fibre cable', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': X0, 'y': 0, 'goc': 90}, 'vatThe': chinh, 'bienThe': ban,
        'vung': {'tramCap': vung(X0 + BUOC, YT, 17, ten='trạm biển vàng', tenEn='yellow-sign station', an=True),
                 'tramMay': vung(X0 + 2 * BUOC, YT, 17, ten='trạm biển xanh dương', tenEn='blue-sign station', an=True)},
        'hienTiaDo': False, 'soDo': ['mauGiua', 'quangDuong', 'thoiGian'],
        'deBai': 'Hai bờ biển sắp nối Internet với nhau. Hãy đưa **cuộn cáp vàng** tới trạm có **biển vàng** và **máy chủ xanh dương** tới trạm có **biển xanh dương**. Đừng đụng hai **phao chắn đỏ**.\n\n'
                 'Bốn trạm nằm phía trên lối đi, biển màu nằm **trên lối đi**, trước mỗi trạm. Hai trạm có biển xám là trạm không dùng. Mỗi lần bấm Chạy, các biển lại **đổi chỗ**. Đường đi dài, nên hãy đọc biển **một lần** rồi nhớ.\n\n'
                 '**Số đo**: xe nhìn sang phải. Đi **32 cm** là tới trước trạm 1, các trạm cách nhau **32 cm**. Khi xe dừng đúng trước trạm, **cảm biến màu** dưới gầm nằm ngay trên biển. Trạm cách lối đi **45 cm**. Cuộn cáp ở bên trái chỗ xuất phát, máy chủ ở bên phải, mỗi thứ cách **40 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Thu thập trước, hành động sau.** Phần đầu chỉ đọc biển và nhớ. Phần sau không cần nhìn biển nữa, chỉ dùng điều đã nhớ để tính đường đi. Cách dò lần lượt từ đầu đến cuối gọi là **tìm kiếm tuần tự**.\n\n'
                    '**Hai việc giống nhau.** Lấy cáp và lấy máy chủ có cùng các bước, chỉ khác phía phải quay và trạm phải tới. Quay phải một góc âm chính là quay trái, nên hai phía cũng chỉ là hai con số khác nhau.\n\n'
                    '**Vì sao gọi là cáp quang?** Sợi thuỷ tinh mảnh dẫn **ánh sáng** thay cho dòng điện. Ánh sáng đi trong lõi, gặp lớp vỏ có chiết suất nhỏ hơn dưới góc tới đủ lớn thì **phản xạ toàn phần**, không lọt ra ngoài. Nhờ vậy tín hiệu đi hàng chục kilômét mới cần khuếch đại. Phần lớn dữ liệu giữa các châu lục đi qua cáp dưới đáy biển.\n\n'
                    'Nói với học sinh: đi siêu thị, bạn đọc bảng chỉ dẫn xem sữa ở dãy mấy, bánh ở dãy mấy, ghi ra giấy, rồi mới đẩy xe đi lấy. Không ai chạy qua lại để đọc bảng từng món.',
        'mucTieu': [vao[0]],
        'sao': [
            {'moTa': 'Cuộn cáp vào đúng trạm'},
            {'moTa': 'Cả cuộn cáp và máy chủ vào đúng trạm, phao chắn còn nguyên', 'dieuKien': vao + [{'loai': 'vatTheConNguyen', 'vatThe': [2, 3]}]},
            {'moTa': 'Đủ cả hai, có vòng lặp và khối tự tạo, trong 150 giây', 'dieuKien': vao + [CAN_LAP, CAN_KHOI_RIENG, {'loai': 'thoiGianDuoi', 'giay': 150}]},
        ],
        'goiY': ['Đi qua bốn tấm biển một lần rồi che hết lại. Bạn cần ghi gì ra giấy để vẫn chở đúng hai món hàng?',
                 {'noiDung': 'Khi đi qua các trạm, robot cần luôn biết mình đang ở trạm thứ mấy. Gặp biển vàng thì nó ghi lại điều gì? Chuyến chở cáp và chuyến chở máy chủ giống nhau ở đâu, khác nhau ở **hai điều** nào?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Hàng nằm lệch lên phía trên trạm? Vừa trùm được hàng thì xe đã rời lối đi. Nó phải trở lại đâu rồi mới chạy dọc các trạm? Nhớ thêm tâm lồng ở trước trục bánh 17 cm, cả lúc lấy lẫn lúc đặt. Hàng vào sai trạm? Nếu lệch luôn một trạm thì xem lúc nào robot đếm, trước hay sau khi tới biển.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe kéo cáp: lồng và cảm biến màu dưới gầm',
        'giaiThichXe': 'Cảm biến màu ở dưới gầm nhìn xuống lối đi để đọc biển. Cánh tay ở mũi mang lồng, động cơ cổng C, để kéo cuộn cáp và máy chủ.',
        'xe': dict(W.xe_long('#ca8a04'), gam=[{'loai': 'mau', 'x': 0, 'z': 4}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Phần đầu đi qua bốn biển và nhớ số trạm vào "cáp" và "máy". Khối "chở" nhận góc quay về phía kho và số trạm, tự lấy hàng, đưa tới trạm rồi trở về chỗ xuất phát.',
        'sao': 3,
    })


# ---------- Junior 2. Xoay ba giàn pin về phía Mặt Trời ----------
def gian_pin():
    san = 'wro-2023-gian-pin'
    LAN, YP, MUI, NUA, DAI = [-50, 0, 50], 40, 13, 5, 26     # làn xe; hàng trục; mũi xe trước trục bánh; nửa bề ngang mũi; chiều dài cần
    R = [8, 12, 16]                                          # từ trục giàn pin tới mép trái mũi xe
    TR = [x - NUA - r for x, r in zip(LAN, R)]
    v = Ve(190, 160, (222, 196, 140))
    for i in range(-9, 10):
        v.hop(i * 10, 0, 0.3, 160, (214, 187, 130))
    v.hop(0, 0, 150, 26, (206, 208, 212))
    for i, (x, t, r) in enumerate(zip(LAN, TR, R)):
        v.hop(x, 0, 18, 18, (240, 244, 248))
        net(v, [(x, 9), (x, YP - 1)], (240, 244, 248), 0.6)
        d = 30 * math.sqrt(0.5)
        net(v, [(t, YP), (t + d, YP + d)], (234, 88, 12), 1.0)
        net(v, [(t, YP), (t - d * 0.8, YP + d * 0.8)], (250, 204, 21), 1.2)
        net(v, [(t, YP - 6), (t + r, YP - 6)], (185, 28, 28), 0.8)
        for s in (t, t + r):
            net(v, [(s, YP - 7.5), (s, YP - 4.5)], (185, 28, 28), 0.8)
        chu(v, x, -17, str(i + 1), (120, 92, 40), 7)
    tron(v, -84, 72, 9, (253, 186, 36))
    tron(v, -84, 72, 7, (254, 224, 71))
    san_phang(san, 'Trang trại điện mặt trời', 'Ba giàn pin nằm phía trên, ba ô trắng trên lối đi phía dưới cách nhau 50 cm. Vạch cam chỉ hướng cần xoay tới, vạch vàng chỉ hướng tia nắng. Sân 190 cm × 160 cm có tường.', v.im, 0.2)
    vat = []
    for i, t in enumerate(TR):
        # đế cố định + trục đứng (hinge) + cần xoay; tấm pin chỉ để nhìn, đứng dọc theo cần
        vat.append({'type': 'compound', 'position': [0, 0, 0], 'ten': 'giàn pin %d' % (i + 1), 'tenEn': 'solar panel %d' % (i + 1), 'objects': [
            {'type': 'cylinder', 'position': [t, YP, 0.5], 'size': [1, 5], 'color': '#475569', 'physicsOptions': {'mass': 0, 'friction': 0.5, 'restitution': 0}},
            {'type': 'hinge', 'position': [0, 0, 3], 'size': [2, 1, 0], 'rotation': [0, 0, 0], 'hide': True, 'physicsOptions': False, 'objects': [
                {'type': 'compound', 'objects': [
                    {'type': 'box', 'position': [DAI / 2 - 1, 0, 0], 'size': [DAI, 2, 3.4], 'color': '#EA580C',
                     'physicsOptions': {'mass': 60, 'friction': 0.2, 'restitution': 0, 'dampLinear': 0.95, 'dampAngular': 0.95}},
                    {'type': 'box', 'position': [1 - DAI / 2, 0, 6.4], 'size': [22, 0.8, 9], 'color': '#1E3A8A', 'physicsOptions': False},
                    {'type': 'box', 'position': [1 - DAI / 2, 0, 6.4], 'size': [20.6, 0.9, 7.6], 'color': '#3B82F6', 'physicsOptions': False}]}]}]})
    g = (DAI / 2 - 1) * math.sqrt(0.5)
    vg = {'g%d' % (i + 1): vung(round(t + g, 2), round(YP + g, 2), 2.6, ten='hướng đón nắng %d' % (i + 1), tenEn='sunny direction %d' % (i + 1), an=True) for i, t in enumerate(TR)}
    vao = [{'loai': 'vatTheTrongVung', 'vatThe': i, 'vung': 'g%d' % (i + 1), 'moTa': 'Giàn pin %d xoay đúng 45° về phía Mặt Trời' % (i + 1)} for i in range(3)]
    ct = [['toc', 40], ['datBien', 'r', 8], ['lap', 3, [['di', ['+', 26, BIEN('r')]], ['lui', ['+', 26, BIEN('r')]], ['phai', 90], ['di', 50], ['trai', 90], ['tangBien', 'r', 4]]]]
    W.luu_wro(NAM, 'j', 2, 'xoay-gian-pin', san, {
        'tieuDe': 'Xoay giàn pin đón nắng', 'tieuDeEn': 'Turn the solar panels to the Sun', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': LAN[0], 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': vg,
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Buổi sáng, Mặt Trời ở góc **trên bên trái** sân. Ba **giàn pin** đang đứng sai hướng. Hãy đẩy **cần cam** để mỗi giàn xoay đúng **45°**, nằm dọc theo **vạch cam** vẽ trên sân. Khi đó tia nắng (vạch vàng) chiếu vuông góc vào mặt pin.\n\n'
                 'Mỗi giàn quay quanh một trục đứng ở đầu trái của cần. Xe đẩy cần từ phía dưới lên bằng **mũi phẳng**.\n\n'
                 '**Số đo**: ba ô trắng cách nhau **50 cm**, xe bắt đầu ở ô 1. Từ ô trắng đi tới **26 cm** thì mũi xe **vừa chạm** cần. Mỗi giàn có vạch đỏ ghi khoảng cách từ **trục** tới **mép trái của mũi xe**: giàn 1 là **8 cm**, giàn 2 là **12 cm**, giàn 3 là **16 cm**.\n\n'
                 'Chạm rồi thì phải đẩy thêm bao nhiêu để cần xoay 45°? Đẩy thiếu hay đẩy quá đều lệch hướng nắng, mỗi giàn chỉ được lệch tối đa **8°**. Xoay xong nhớ lùi xe ra.',
        'nguyenLi': '**Tam giác vuông.** Trục, chỗ cần lúc đầu và mép mũi xe tạo thành một tam giác vuông. Cạnh nằm ngang là khoảng cách *r* từ trục tới mép mũi xe, cạnh đứng là đoạn đẩy *d*. Hai cạnh đó quyết định góc xoay: tan(góc) = d : r. Riêng góc 45° thì tam giác có dạng đặc biệt, thử vẽ ra để thấy.\n\n'
                    '**Ba tam giác đồng dạng.** Đẩy càng xa trục thì phải đẩy càng dài mới được cùng một góc. Bù lại, **lực** cần dùng nhỏ hơn: moment lực bằng lực nhân cánh tay đòn. Vì vậy tay nắm cửa luôn ở xa bản lề.\n\n'
                    '**Vì sao ba giàn xoay cùng một góc?** Mặt Trời ở rất xa nên các tia nắng tới sân coi như **song song**.\n\n'
                    '**Vì sao phải vuông góc với nắng?** Cùng một tấm pin, quay nghiêng đi góc θ so với hướng đón thẳng thì phần nắng hứng được chỉ còn cos θ. Lệch 45° thì còn khoảng 71 %, lệch 60° còn một nửa.\n\n'
                    'Nói với học sinh: cầm quyển vở hứng mưa. Giơ mặt vở thẳng về phía mưa bay tới thì ướt nhiều nhất, quay cạnh vở về phía mưa thì gần như không ướt.',
        'mucTieu': [vao[0]],
        'sao': [
            {'moTa': 'Xoay đúng giàn pin 1'},
            {'moTa': 'Xoay đúng cả ba giàn pin', 'dieuKien': vao},
            {'moTa': 'Cả ba giàn đúng, dùng vòng lặp và biến, tối đa 9 khối', 'dieuKien': vao + [CAN_LAP, CAN_BIEN, khoi_toi_da(9)]},
        ],
        'goiY': ['Vẽ giàn 1 lên giấy ô vuông. Nối ba điểm: trục, chỗ mũi xe vừa chạm cần, chỗ mũi xe khi cần đã xoay xong. Đó là tam giác gì? Hai cạnh góc vuông dài thế nào so với nhau?',
                 {'noiDung': 'Ba giàn chỉ khác nhau **một con số**, và con số đó thay đổi đều từ giàn này sang giàn kia. Robot nên nhớ con số nào, và sau mỗi giàn thì sửa nó ra sao?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Cần xoay thiếu hoặc quá? Quãng xe đi gồm hai đoạn: từ ô trắng tới lúc vừa chạm, rồi đoạn đẩy. Bạn đã tính đủ hai đoạn chưa? Giàn 1 đúng mà giàn 2 sai thì xem đoạn đẩy ở giàn 2 có còn là số của giàn 1 không.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe đẩy cần mũi phẳng', 'giaiThichXe': 'Mũi xe phẳng đẩy vào cần cam của giàn pin. Con quay giữ cho xe đi thẳng và quay đúng 90°.',
        'xe': W.xe_mui_phang('#7c3aed'), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến r là khoảng cách từ trục tới mép mũi xe, cũng là đoạn phải đẩy. Mỗi giàn xa thêm 4 cm nên cuối vòng lặp r tăng 4.',
        'sao': 3,
    })


for f in (do_ca_voi, rac_tau, cap_quang, gian_pin):
    f()
