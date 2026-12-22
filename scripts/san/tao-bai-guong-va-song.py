# Sinh 2 bài hình học trong vật lí: tia sáng gặp gương (góc phản xạ) và đo bề rộng con sông (tam giác đồng dạng).
# Chạy: python3 scripts/san/tao-bai-guong-va-song.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/guong-va-song.json.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k2 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k2)
Ve, vung, hop, san_phang, luu_bai, goi_y = k2.Ve, k2.vung, k2.hop, k2.san_phang, k2.luu_bai, k2.goi_y
khoi_toi_da, chu, net, tron, XE_GYRO = k2.khoi_toi_da, k2.chu, k2.net, k2.tron, k2.XE_GYRO


def hop_xoay(x, y, rong, dai, cao, mau, goc, vat_li=False, **them):
    """goc: hướng của cạnh `dai`, 0 = lên trên, 90 = sang phải."""
    return hop(round(x, 2), round(y, 2), rong, dai, cao, mau, vat_li, rotationMode='degrees', rotation=[0, goc, 0], **them)


def vach(x0, y0, x1, y1, day, cao, mau):
    """Vạch màu mỏng trên mặt sân, nối hai điểm."""
    return hop_xoay((x0 + x1) / 2, (y0 + y1) / 2, day, round(math.hypot(x1 - x0, y1 - y0), 2), cao, mau,
                    round(math.degrees(math.atan2(x1 - x0, y1 - y0)), 3), castShadows=False, receiveShadows=False)


# ---------- 1. Định luật phản xạ ánh sáng ----------
def guong():
    san = 'ban-quang-hoc'
    YG, DAI = -50, 100           # mặt gương, khoảng cách từ điểm tới tới tấm pin
    v = Ve(220, 180, (244, 247, 250))
    v.luoi(10, (228, 234, 240), 0.3)
    v.hop(0, YG - 20, 220, 40, (226, 232, 238))
    v.hop(0, YG - 1.5, 200, 3, (126, 192, 226))
    for x in range(-100, 100, 6):          # nét gạch chéo sau gương, như hình vẽ trong sách
        net(v, [(x, YG - 8), (x + 5, YG - 3)], (150, 164, 178), 0.6)
    for y in range(YG + 2, 86, 8):         # pháp tuyến
        v.hop(0, y + 2, 0.8, 4.5, (120, 134, 150))
    R = 52                                 # thước đo góc, 0 độ ở pháp tuyến
    o = v.p(0, YG)
    v.d.arc([o[0] - R * v.k, o[1] - R * v.k, o[0] + R * v.k, o[1] + R * v.k], 190, 350, fill=(120, 134, 150), width=3)
    for g in range(-80, 81, 5):
        s, c = math.sin(math.radians(g)), math.cos(math.radians(g))
        r1 = R + (4 if g % 10 == 0 else 2)
        net(v, [(R * s, YG + R * c), (r1 * s, YG + r1 * c)], (120, 134, 150), 0.5)
        if g % 10 == 0 and g:
            chu(v, (R + 8) * s, YG + (R + 8) * c, str(abs(g)), (96, 110, 128), 3.6)
    chu(v, 3, 84, 'pháp tuyến', (96, 110, 128), 4, 'lm')
    chu(v, 46, YG - 15, 'gương phẳng', (70, 120, 150), 5)
    san_phang(san, 'Bàn quang học', 'Hình vẽ tia sáng gặp gương phẳng, nhìn từ trên xuống: gương nằm ngang phía dưới, pháp tuyến thẳng đứng ở giữa, thước đo góc 0° tại pháp tuyến. Sân 220 cm × 180 cm có tường.', v.im, 0.2)

    guong_dung = [hop(x, YG - 2, 62, 3, 3, '#9ED8F0', castShadows=False, receiveShadows=False) for x in (-62, 62)]

    def ban(i):
        s, c = math.sin(math.radians(i)), math.cos(math.radians(i))
        dich = {'x': round(-DAI * s, 1), 'y': round(YG + DAI * c, 1)}
        den = [hop_xoay(112 * s, YG + 112 * c, 10, 13, 7, '#37474F', i, 'fixed'),
               hop_xoay(104 * s, YG + 104 * c, 7, 3, 5, '#FFD54F', i, 'fixed')]
        pin = [hop_xoay(-DAI * s, YG + DAI * c, 20, 20, 0.1, '#1E4E9C', -i, castShadows=False, receiveShadows=False),
               hop_xoay(-115 * s, YG + 115 * c, 20, 2, 12, '#1E4E9C', -i, 'fixed')]
        # Dời vạch đỏ sang bên nửa bề rộng: mép robot gặp trước nằm đúng trên tia tới
        lx, ly = 0.7 * c, -0.7 * s
        return {'vatThe': [vach(3 * s + lx, YG + 3 * c + ly, 102 * s + lx, YG + 102 * c + ly, 1.2, 0.1, '#E02020')] + den + pin,
                'vung': {'pin': dich, 'giuaPin': dich}}

    luu_bai('06-gyro/03-tia-sang-gap-guong', san, {
        'tieuDe': 'Tia sáng gặp gương', 'tieuDeEn': 'A light ray meets a mirror', 'thuTu': 550,
        'soDo': ['quayThan', 'mauGiua'],
        'viTriBatDau': {'x': 0, 'y': YG, 'goc': 0},
        'vatThe': guong_dung,
        'bienThe': [ban(35), ban(50), ban(25), ban(43)],
        'vung': {'pin': vung(-57, 32, 18, ten='tấm pin mặt trời', tenEn='solar panel', an=True),
                 'giuaPin': vung(-57, 32, 12, ten='giữa tấm pin', tenEn='middle of the solar panel', an=True)},
        'deBai': 'Mặt sân là hình vẽ một **gương phẳng** nhìn từ trên xuống. Đèn ở bên phải chiếu một **tia sáng đỏ** tới gương. Robot đứng đúng **điểm tới**, chỗ tia sáng chạm gương, mũi nhìn dọc theo **pháp tuyến** (đường đứt nét vuông góc với gương).\n\n'
                 'Robot hãy đóng vai tia sáng: đi theo **tia phản xạ** một đoạn **100 cm** để tới **tấm pin mặt trời** màu xanh.\n\n'
                 'Mỗi lần bấm Chạy, đèn chiếu từ một **góc khác**. Vì vậy robot phải tự **đo góc tới** rồi mới tính được hướng đi. Dưới mũi xe có mắt nhìn màu, và khối **góc quay** cho biết robot đã quay bao nhiêu độ từ lúc xuất phát.',
        'nguyenLi': '**Định luật phản xạ ánh sáng**: tia phản xạ nằm trong mặt phẳng chứa tia tới và pháp tuyến, và **góc phản xạ bằng góc tới**, i′ = i. Cả hai góc đều đo từ **pháp tuyến**, không đo từ mặt gương.\n\n'
                    'Robot bắt đầu ở hướng pháp tuyến, tức là 0°. Nó quay phải cho tới khi thấy tia đỏ, lúc đó góc quay chính là **góc tới i**. Từ tia tới, quay trái i độ thì về lại pháp tuyến, quay thêm i độ nữa thì tới tia phản xạ. Tổng cộng phải quay trái **2 × i**.\n\n'
                    'Vì sao hai góc bằng nhau? Theo **nguyên lí Fermat**, ánh sáng đi theo đường mất ít thời gian nhất. Trong mọi đường từ đèn chạm gương rồi tới tấm pin, đường có hai góc bằng nhau là **ngắn nhất**.\n\n'
                    'Xe đang quay thì không dừng ngay được, nên góc đo hơi lớn hơn thật. Quay càng chậm thì phần trễ này càng nhỏ. Lệch 1° ở gương thành lệch khoảng 1,7 cm sau 100 cm.\n\n'
                    'Nói với học sinh: ném quả bóng xiên xuống sàn, bóng nảy lên ở phía bên kia và cũng xiên như vậy. Ném gần thẳng đứng thì nảy gần thẳng đứng, ném xiên nhiều thì nảy xiên nhiều.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'pin', 'moTa': 'Đi theo tia phản xạ và dừng trên tấm pin'}],
        'sao': [
            {'moTa': 'Dừng trên tấm pin mặt trời'},
            {'moTa': 'Đo góc chính xác: dừng ngay giữa tấm pin (lệch tối đa 6 cm)', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giuaPin'}]},
            {'moTa': 'Tối đa 7 khối lệnh', 'dieuKien': [khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Nhìn thước đo góc trên sân: tia tới nằm ở vạch bao nhiêu độ? Tia phản xạ phải nằm ở vạch nào phía bên kia pháp tuyến?',
                      'Cho robot **quay phải mãi** thật chậm, **chờ đến khi** thấy màu đỏ thì dừng. Lúc này khối **góc quay** đang cho biết góc tới i. Từ đây về pháp tuyến phải quay bao nhiêu, rồi quay thêm bao nhiêu nữa?',
                      'Lời giải 7 khối: đặt tốc độ 15; quay phải mãi; chờ đến khi thấy đỏ; dừng; đặt tốc độ 50; quay trái **(góc quay × 2)**; đi tới 100 cm.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe mắt màu dưới mũi',
        'giaiThichXe': 'Một cảm biến màu dưới mũi xe quét thành vòng cung khi xe quay tại chỗ, nên bắt gặp tia đỏ. Con quay trên nắp đo góc đã quay.',
        'xe': {'sa': [], 'duoi': [{'loai': 'mau', 'x': 0}], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#c62828'}},
        'chuongTrinh': [['toc', 15], ['xoay', 'PHAI'], ['cho', ['mau', 'GIUA', 'RED']], ['dung'], ['toc', 50], ['trai', ['*', ['goc'], 2]], ['di', 100]],
        'giaiThichCode': 'Quay phải thật chậm từ pháp tuyến tới tia đỏ: góc đã quay là góc tới i. Quay trái 2 × i, nghĩa là về pháp tuyến rồi thêm đúng một góc i nữa sang phía bên kia, rồi đi 100 cm.',
        'sao': 3,
    })


# ---------- 2. Tam giác đồng dạng: đo bề rộng con sông ----------
def con_song():
    san = 'bo-song'
    YB, XA, XC, XD, YX = -35, -60, 30, 60, -50     # mép nước bên này; đèn, cọc, robot theo x; vạch xe chạy
    v = Ve(200, 200, (96, 165, 205))
    for i, y in enumerate(range(YB + 6, 100, 11)):
        for x in range(-100 + (i % 2) * 13, 100, 26):
            v.d.arc([*v.p(x, y + 3), *v.p(x + 9, y - 3)], 200, 340, fill=(140, 195, 225), width=3)
    v.hop(0, (YB - 100) / 2, 200, YB + 100, (203, 214, 160))
    v.hop(0, YB - 1, 200, 2, (170, 150, 110))
    v.hop((XD - 130 + XD) / 2 + 2, YX - 1, 138, 22, (255, 249, 219))      # thước
    nau = (150, 118, 70)
    for c in range(0, 131, 5):
        x = XD - c
        if c:                                       # chừa vạch số 0: robot dò bóng cọc ngay trên đường đó
            v.hop(x, YX - 9, 0.7, 6 if c % 10 == 0 else 3.5, nau)
        if c % 20 == 0 and c:
            chu(v, x, YX - 16, str(c), (120, 95, 60), 5)
    chu(v, XD + 9, YX - 8, '0', (120, 95, 60), 5)
    for a, b, s in ((XA, XC, '90 cm'), (XC, XD, '30 cm')):
        v.hop((a + b) / 2, YB - 3.6, b - a - 3, 0.6, (110, 90, 60))
        chu(v, (a + b) / 2 - (12 if a == XA else 0), YB - 7.4, s, (90, 72, 45), 3.6)
    for x in (XA, XC, XD):
        v.hop(x, YB - 3.6, 0.7, 4, (110, 90, 60))
    san_phang(san, 'Bờ sông', 'Con sông chảy ngang, bờ bên này ở phía dưới có thước xentimét, số 0 ở bên phải. Sân 200 cm × 200 cm có tường.', v.im, 0.2)

    def ban(w):
        yb = YB + w
        n = math.hypot(XC - XA, w)
        ux, uy = (XC - XA) / n, -w / n               # hướng tia sáng từ đèn qua cọc
        x1 = XD + 16
        lx, ly = uy / 2, -ux / 2                     # dời bóng một chút để chỗ mắt màu bắt đầu thấy đen nằm đúng trên tia sáng
        vat = [hop(0, (yb + 100) / 2, 200, 100 - yb, 0.2, '#A9C47F', False, castShadows=False, receiveShadows=False),
               hop(XA, yb, 9, 9, 3, '#8D6E63'), hop(XA, yb, 5, 5, 12, '#F5F5F5', z0=3), hop(XA, yb, 6, 6, 4, '#FFD54F', False, z0=15),
               vach(XA, yb, XC, YB, 0.8, 0.15, '#FFE88A'),
               vach(XC + 2 * ux + lx, YB + 2 * uy + ly, x1 + lx, YB + (x1 - XC) / ux * uy + ly, 2, 0.12, '#141414')]
        o = {'x': XD - w, 'y': YX}
        return {'vatThe': vat, 'vung': {'dung': o, 'sat': o}}

    luu_bai('03-cam-bien-mau/12-do-be-rong-con-song', san, {
        'tieuDe': 'Đo bề rộng con sông', 'tieuDeEn': 'Measure the width of a river', 'thuTu': 560,
        'soDo': ['tien', 'mauGiua'],
        'viTriBatDau': {'x': XD, 'y': YX, 'goc': 180},
        'vatThe': [hop(XC - 1, YB, 2, 2, 14, '#C62828')],
        'bienThe': [ban(81), ban(114), ban(66), ban(96)],
        'vung': {'dung': vung(XD - 81, YX, 16, 24, ten='đúng bề rộng sông trên thước', tenEn='right river width on the ruler', an=True),
                 'sat': vung(XD - 81, YX, 9, 24, ten='sát bề rộng thật', tenEn='very close to the true width', an=True),
                 'song': vung(0, (YB + 100) / 2, 200, 100 - YB, ten='dòng sông', tenEn='the river', an=True)},
        'deBai': 'Kĩ sư cần biết **con sông rộng bao nhiêu** để làm cầu, nhưng robot **không được xuống nước**. Mỗi lần bấm Chạy, sông rộng một kiểu.\n\n'
                 'Sát mép nước bờ bên kia có một **ngọn đèn**. Bờ bên này có một **cọc đỏ** ở mép nước, lệch sang phải **90 cm** so với đèn. Đèn chiếu vào cọc, cọc đổ một **bóng đen** dài trên bờ.\n\n'
                 'Robot đứng cách cọc **30 cm** về bên phải, cách mép nước **15 cm**, lưng quay về phía sông. Hãy cho robot đi ra xa sông tới khi gặp **bóng của cọc**, đo quãng đường đó, rồi **tính** bề rộng con sông.\n\n'
                 'Báo kết quả trên cây thước vàng: trở về chỗ xuất phát (số **0**), quay phải và đi đúng số xentimét bằng **bề rộng sông**.',
        'nguyenLi': 'Ánh sáng **truyền thẳng**, nên đèn, cọc và bóng của cọc nằm trên cùng **một đường thẳng**. Đường này tạo ra hai tam giác vuông. Tam giác lớn nằm trên sông, có hai cạnh góc vuông là **bề rộng sông** và **90 cm**. Tam giác nhỏ nằm trên bờ, có hai cạnh góc vuông là **khoảng cách từ mép nước tới bóng** và **30 cm**.\n\n'
                    'Hai góc ở cọc là hai góc **đối đỉnh** nên bằng nhau, vì vậy hai tam giác **đồng dạng**: các cạnh tương ứng tỉ lệ với nhau. Vì 90 : 30 = **3**, bề rộng sông gấp 3 lần khoảng cách từ mép nước tới bóng.\n\n'
                    'Robot xuất phát cách mép nước 15 cm, nên khoảng cách đó là **15 cộng quãng đường robot đi**. Ví dụ đi 12 cm thì gặp bóng: sông rộng (15 + 12) × 3 = **81 cm**.\n\n'
                    'Nhân 3 thì **sai số cũng nhân 3**: đo lệch 1 cm trên bờ thành lệch 3 cm trên sông. Vì vậy robot nên đi từng bước nhỏ 1 cm. Người đo đạc ngày xưa cũng làm thế này, chỉ dùng cọc và dây, và truyền thuyết kể rằng Thales đã đo khoảng cách tới tàu ngoài biển bằng tam giác.\n\n'
                    'Nói với học sinh: tấm ảnh nhỏ và tấm ảnh phóng to 3 lần có cùng hình dạng. Đo một cây trên ảnh nhỏ được 2 cm thì biết ngay trên ảnh lớn nó cao 6 cm, không cần đo ảnh lớn.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dung', 'moTa': 'Dừng ở đúng bề rộng sông trên thước (sai không quá 8 cm)'},
                    {'loai': 'khongVaoVung', 'vung': 'song', 'moTa': 'Không xuống nước'}],
        'sao': [
            {'moTa': 'Báo đúng bề rộng con sông'},
            {'moTa': 'Đo sát: sai không quá 4,5 cm', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'sat'}]},
            {'moTa': 'Tối đa 7 khối lệnh', 'dieuKien': [khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Vẽ ra giấy: đèn, cọc, bóng cọc và mép nước. Bạn thấy hai tam giác nào có hình dạng giống nhau? Tam giác lớn gấp mấy lần tam giác nhỏ?',
                      'Tạo biến **d** = 15 (robot đang cách mép nước 15 cm). **Lặp lại cho đến khi** thấy màu đen { đi tới 1 cm, tăng **d** thêm 1 }. Lúc này **d** là cạnh của tam giác nhỏ.',
                      'Lời giải 7 khối: đặt **d** = 15; **lặp cho đến khi** thấy đen { đi tới 1; tăng **d** thêm 1 }; lùi **(d − 15)**; quay phải 90; đi tới **(d × 3)** cm.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe mắt màu dưới gầm',
        'giaiThichXe': 'Một cảm biến màu dưới gầm, đúng giữa hai bánh, nên quãng đường xe đi cũng là quãng đường mắt đi. Con quay trên nắp giúp xe đi thẳng và quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#00695c'}},
        'chuongTrinh': [['datBien', 'd', 15], ['lapDen', ['mau', 'GIUA', 'BLACK'], [['di', 1], ['tangBien', 'd', 1]]],
                        ['lui', ['-', ['bien', 'd'], 15]], ['phai', 90], ['di', ['*', ['bien', 'd'], 3]]],
        'giaiThichCode': 'Biến d là khoảng cách từ mép nước, lúc đầu là 15. Đi từng bước 1 cm và cộng vào d cho tới khi gặp bóng cọc. Lùi về chỗ cũ, quay phải rồi đi d × 3 cm dọc cây thước, vì tam giác trên sông lớn gấp 3 lần tam giác trên bờ.',
        'sao': 3,
    })


if __name__ == '__main__':
    guong()
    con_song()
