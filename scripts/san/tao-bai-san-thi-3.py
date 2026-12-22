# Sinh 5 bài đợt 3 của chặng 10 "Sân thi robot": đường đua hai vạch biên, robot chữa cháy, phòng cứu nạn nhân,
# dốc và bập bênh, robot đá bóng. Mỗi bài có sân, tệp bài và code mẫu.
# Chạy: python3 scripts/san/tao-bai-san-thi-3.py   (chạy luôn hai script đợt trước vì dùng chung hàm)
#
# Chỉ theo tinh thần thể lệ; bố cục, cỡ sân và luật chấm là thiết kế riêng.
# Nguồn tham khảo và cách dạy: docs/bai-san-thi-robot.md.
import importlib.util, math, os

DAY = os.path.dirname(os.path.abspath(__file__))
_mo_ta = importlib.util.spec_from_file_location('san_thi_2', os.path.join(DAY, 'tao-bai-san-thi-2.py'))
S2 = importlib.util.module_from_spec(_mo_ta)
_mo_ta.loader.exec_module(S2)
San, vung, tru, khoi, luu, hop, tam = S2.San, S2.vung, S2.tru, S2.khoi, S2.luu, S2.hop, S2.tam
CHANG, PX, GYRO, TRANG, DEN = S2.CHANG, S2.PX, S2.GYRO, S2.TRANG, S2.DEN
MAT_SIEU_AM = {'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}
LAP = ['controls_repeat_ext', 'controls_repeat', 'controls_whileUntil', 'sra_lap_mai']
COT_CUNG = {'mass': 0, 'friction': 1, 'restitution': 0}


def bo_goc(diem, r, buoc=1.0):
    """Đường gấp khúc vuông góc, bo góc bán kính r. Trả về danh sách điểm cách nhau khoảng `buoc` cm"""
    kq = [diem[0]]
    for a, b, c in zip(diem, diem[1:], diem[2:]):
        u = [(b[i] - a[i]) / math.dist(a, b) for i in (0, 1)]
        v = [(c[i] - b[i]) / math.dist(b, c) for i in (0, 1)]
        tam_cung = [b[i] - u[i] * r + v[i] * r for i in (0, 1)]
        n = max(4, int(r * math.pi / 2 / buoc))
        for k in range(n + 1):
            t = math.pi / 2 * k / n
            kq.append(tuple(tam_cung[i] - v[i] * r * math.cos(t) + u[i] * r * math.sin(t) for i in (0, 1)))
    return kq + [diem[-1]]


def ve_duong(s, diem, rong, mau):
    pts = [s.p(*q) for q in diem]
    s.d.line(pts, fill=mau, width=round(rong * PX))
    # Khớp nối 'curve' của PIL để hở kẽ, nên tự lấp mỗi khớp bằng một hình tròn.
    r = rong * PX / 2
    for x, y in pts[1:-1]:
        s.d.ellipse([x - r, y - r, x + r, y + r], fill=mau)


# ===========================================================================
# Bài 11. Đường đua hai vạch biên: chạy giữa hai vạch, hai mắt canh hai bên
# ===========================================================================
LONG11, VACH11 = 20, 4                            # khoảng trắng giữa hai vạch biên và bề rộng vạch (cm)
TIM11 = [(-60, -112), (-60, 85), (30, 85), (30, 15), (100, 15), (100, -50), (-125, -50)]
s = San(300, 240, (206, 214, 206))
duong = bo_goc(TIM11, 30)
ve_duong(s, duong, LONG11 + 20, TRANG)
ve_duong(s, duong, LONG11 + 2 * VACH11, DEN)
ve_duong(s, duong, LONG11, TRANG)
s.o(-60, -114, 20, 3, fill=(37, 99, 205))
s.luu('duong-dua-hai-vach', 'Đường đua hai vạch biên',
      'Sân 300 cm × 240 cm. Đường chạy màu trắng rộng 20 cm, mỗi mép có một vạch đen 4 cm. Đường tự cắt nhau ở một chỗ, chỗ đó không có vạch. '
      'Cuối đường có khối hộp trắng chắn ngang.')
HOP11 = dict(hop(-121, -50, 8, 24, 14, '#F5F5F0'), ten='hộp cuối đường', tenEn='box at the end')
MOC11 = [(-60, 20), (-15, 85), (30, 50), (65, 15), (100, -18), (20, -50)]
v11 = {'moc%d' % (i + 1): vung(x, y, 28, 28, 'mốc %d' % (i + 1), 'checkpoint %d' % (i + 1)) for i, (x, y) in enumerate(MOC11)}
v11['dich'] = vung(-94, -50, 34, 24, 'chỗ dừng trước hộp', 'stop area before the box')
luu('thu-thach', '11-duong-dua-hai-vach', {
    'tieuDe': 'Đường đua hai vạch biên', 'tieuDeEn': 'Race between two edge lines', 'thuTu': 110,
    'san': 'duong-dua-hai-vach', 'anhBai': 'san/duong-dua-hai-vach/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': -60, 'y': -100, 'goc': 0}, 'vung': v11, 'vatThe': [HOP11],
    'hienTiaDo': False, 'thoiGianToiDa': 120,
    'deBai': ('Lái xe chạy **giữa hai vạch đen** từ vạch xuất phát màu xanh tới cuối đường, rồi dừng trước **hộp trắng**, không chạm hộp.\n\n'
              'Lần này không bám theo vạch mà phải **tránh vạch**: vạch là mép đường. Có một chỗ đường tự cắt nhau, ở đó không có vạch, xe cứ đi thẳng qua.\n\n'
              'Số đo: đường rộng 20 cm. Xe có hai **mắt dò line** ở mũi, mỗi mắt lệch 3 cm sang một bên, và **siêu âm** nhìn về trước.'),
    'nguyenLi': ('**Phản hồi khi chạm giới hạn.** Ở giữa đường cả hai mắt thấy trắng, xe không cần sửa gì. Mắt trái thấy đen nghĩa là xe lệch sang trái, phải lái sang phải, và ngược lại. '
                 'Đường không cho biết xe lệch bao nhiêu, chỉ cho biết đã lệch **quá mức**. Vì vậy xe đi hơi lượn qua lại giữa hai vạch.\n\n'
                 '**Vì sao phải lái gắt?** Khi mắt thấy vạch, mũi xe chỉ còn cách mép đường một chút. Bánh phía trong phải quay chậm hẳn, thậm chí quay lùi, để xe đổi hướng kịp.\n\n'
                 '**Chỗ đường cắt nhau.** Không có vạch thì cả hai mắt thấy trắng, chương trình tự hiểu là "đi thẳng". Không cần viết thêm gì.\n\n'
                 'Nói với học sinh: đi xe đạp trên làn đường của mình. Thấy sắp cán vạch bên nào thì lái về phía kia. Đang ở giữa làn thì cứ đi thẳng.'),
    'mucTieu': [{'loai': 'quaCacVung', 'vung': ['moc%d' % (i + 1) for i in range(len(MOC11))], 'theoThuTu': True, 'moTa': 'Chạy hết đường, không đi tắt'},
                {'loai': 'dungTrongVung', 'vung': 'dich'}],
    'sao': [
        {'moTa': 'Chạy hết đường, dừng trước hộp'},
        {'moTa': 'Không chạm hộp, xong trong 60 giây', 'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': 60}]},
        {'moTa': 'Dùng mắt dò line và siêu âm, xong trong 40 giây',
         'dieuKien': [khoi('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)'), khoi('sra_khoang_cach', 'khoảng cách siêu âm', 'ultrasonic distance'),
                      {'loai': 'thoiGianDuoi', 'giay': 40}]},
    ],
    'goiY': [
        'Có ba trường hợp: mắt trái thấy đen, mắt phải thấy đen, cả hai thấy trắng. Mỗi trường hợp cho hai bánh chạy thế nào?',
        {'noiDung': ('**Lặp lại cho đến khi** khoảng cách < 12: **nếu** sáng trái < 50 thì lái sang phải (bánh trái nhanh, bánh phải quay lùi); '
                     '**không thì nếu** sáng phải < 50 thì lái sang trái; **không thì** hai bánh chạy bằng nhau.'), 'moSauLanThu': 1},
        {'noiDung': 'Số đã thử: chạy thẳng 45, 45; lái sang phải 40, -15; lái sang trái -15, 40. Sau vòng lặp nhớ **dừng**.', 'moSauLanThu': 2},
    ],
})
luu('code-mau', '11-duong-dua-hai-vach', {
    'bai': CHANG + '/11-duong-dua-hai-vach', 'tenXe': 'Xe đua: hai mắt dò line hai bên mũi, siêu âm phía trước',
    'giaiThichXe': 'Hai mắt dò line đặt xa nhau hết mức ở mũi để canh hai vạch biên. Siêu âm ở giá mũi thấy hộp trắng ở cuối đường.',
    'xe': {'sa': [MAT_SIEU_AM], 'duoi': [{'loai': 'doLine', 'x': -3}, {'loai': 'doLine', 'x': 3}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#c62828'}},
    'chuongTrinh': [['lapDen', ['<', ['kc'], 12], [['neu', ['<', ['sang', 'TRAI'], 50], [['banh', 40, -15]],
                                                      [['neu', ['<', ['sang', 'PHAI'], 50], [['banh', -15, 40]], [['banh', 45, 45]]]]]]], ['dung']],
    'giaiThichCode': 'Mắt bên nào thấy vạch đen thì lái về bên kia, không thấy vạch thì chạy thẳng. Siêu âm thấy hộp gần hơn 12 cm thì dừng.',
    'sao': 3,
})

# ===========================================================================
# Bài 12. Robot chữa cháy: tìm phòng có nến trong nhà bốn phòng
# ===========================================================================
HL = 20                                           # nửa bề rộng hành lang (cm)
CUA = [-35, 25]                                   # tâm hai hàng cửa (y)
s = San(240, 240, (238, 236, 230))
s.o(0, 0, 2 * HL, 240, fill=(222, 226, 232))
s.o(0, -95, 30, 30, outline=(37, 99, 205), width=PX)
s.luu('nha-bon-phong', 'Nhà bốn phòng',
      'Sân 240 cm × 240 cm là một ngôi nhà có hành lang rộng 40 cm ở giữa và bốn phòng, mỗi bên hai phòng. Mỗi phòng có một cửa rộng 40 cm mở ra hành lang. '
      'Cây nến màu đỏ đứng giữa một vòng tròn trắng trong một phòng, mỗi lượt một phòng khác.')
MAU_TUONG = '#8D6E63'
tuong12 = []
for b in (-1, 1):
    for y1, y2 in ((-120, CUA[0] - 20), (CUA[0] + 20, CUA[1] - 20), (CUA[1] + 20, 120)):
        tuong12.append(hop(b * HL, (y1 + y2) / 2, 2, y2 - y1, 14, MAU_TUONG))
    tuong12.append(hop(b * (HL + 120) / 2, sum(CUA) / 2, 120 - HL, 2, 14, MAU_TUONG))
for t in tuong12:
    t['ten'], t['tenEn'] = 'tường nhà', 'house wall'
# (cửa trái hay phải, hàng cửa, cách tim hành lang, lệch dọc)
NEN = [(-1, 0, 70, 0), (1, 0, 64, 2), (-1, 1, 76, -2), (1, 1, 70, 0), (-1, 1, 64, 2), (1, 0, 78, -1)]
bien_the_12 = []
for b, h, xa, lech in NEN:
    x, y = b * xa, CUA[h] + lech
    vong = dict(tru(x, y, 60, 0.1, '#FFFFFF', False, ('vòng trắng', 'white circle')), receiveShadows=True)
    lua = {'type': 'sphere', 'position': [x, y, 17.5], 'size': [4, 0, 0], 'color': '#FBBF24', 'physicsOptions': False, 'castShadows': False}
    vg = {'nen': vung(x, y, 60, 60)}
    k = 1
    for b2 in (-1, 1):
        for h2 in (0, 1):
            if (b2, h2) != (b, h):
                vg['nham%d' % k] = vung(b2 * 75, CUA[h2], 80, 90)
                k += 1
    bien_the_12.append({'vatThe': [vong, tru(x, y, 5, 16, '#DC2626', 'fixed', ('cây nến', 'candle')), lua], 'vung': vg})
v12 = {'nen': dict(bien_the_12[0]['vung']['nen'], ten='vòng trắng quanh nến', tenEn='white circle around the candle', an=True)}
for k in (1, 2, 3):
    v12['nham%d' % k] = dict(bien_the_12[0]['vung']['nham%d' % k], ten='phòng không có nến', tenEn='room without the candle', an=True)
luu('thu-thach', '12-chua-chay', {
    'tieuDe': 'Robot chữa cháy', 'tieuDeEn': 'Firefighting robot', 'thuTu': 120,
    'san': 'nha-bon-phong', 'anhBai': 'san/nha-bon-phong/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': 0, 'y': -95, 'goc': 0}, 'vatThe': tuong12, 'vung': v12, 'bienThe': bien_the_12, 'hienTiaDo': False, 'thoiGianToiDa': 150,
    'deBai': ('Một trong bốn phòng đang có **cây nến** cháy. Hãy cho xe tìm đúng phòng, chạy vào **vòng tròn trắng** quanh cây nến và **đứng yên 2 giây** để quạt tắt lửa. '
              'Đừng chạm vào nến.\n\n'
              'Mỗi lần bấm Chạy, nến ở một phòng khác.\n\n'
              'Số đo: xe xuất phát giữa hành lang, mũi chỉ lên. Đi tới **60 cm** là đứng giữa hai cửa đầu tiên, đi thêm **60 cm** nữa là đứng giữa hai cửa sau. '
              'Phòng trống thì từ giữa hành lang đo tới tường cuối phòng khoảng 100 cm. Xe có **siêu âm** ở mũi.'),
    'nguyenLi': ('**Tìm bằng cách đo chỗ khác thường.** Biết trước phòng trống sâu bao nhiêu thì chỉ cần đứng ở cửa đo một lần: số đo ngắn hơn hẳn nghĩa là có vật đứng trong phòng. Không cần vào từng phòng.\n\n'
                 '**Lính cứu hoả thật** và robot chữa cháy thật còn dùng cảm biến hồng ngoại. Lửa nóng phát rất nhiều hồng ngoại. Cường độ nhận được giảm theo **bình phương khoảng cách**: xa gấp đôi thì yếu đi bốn lần. '
                 'Trên sân ảo, nến là một cái cột nên ta tìm bằng siêu âm.\n\n'
                 '**Vì sao quạt tắt được lửa?** Lửa cần chất cháy, khí oxi và nhiệt. Gió thổi hơi nến đang cháy ra xa bấc và làm nguội, thiếu một trong ba thứ là lửa tắt.\n\n'
                 'Nói với học sinh: tìm bạn chơi trốn tìm, bạn chỉ cần đứng ở cửa ngó vào từng phòng, không phải đi hết phòng.'),
    'mucTieu': [{'loai': 'dungLaiTrongCacVung', 'vung': ['nen'], 'giay': 1.5, 'moTa': 'Đứng yên 2 giây trong vòng trắng quanh nến'}],
    'sao': [
        {'moTa': 'Dập được nến'},
        {'moTa': 'Không chạm tường, không chạm nến, không vào nhầm phòng',
         'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'khongVaoVung', 'vung': ['nham1', 'nham2', 'nham3'], 'moTa': 'Không vào nhầm phòng'}]},
        {'moTa': 'Dùng siêu âm và vòng lặp, tối đa 16 khối, trong 60 giây',
         'dieuKien': [khoi('sra_khoang_cach', 'khoảng cách siêu âm', 'ultrasonic distance'), khoi(LAP, 'lặp lại', 'a loop'), {'loai': 'soKhoiToiDa', 'khoi': 16}, {'loai': 'thoiGianDuoi', 'giay': 60}]},
    ],
    'goiY': [
        'Đi 60 cm rồi quay trái 90, xem khoảng cách là bao nhiêu khi phòng có nến và khi phòng trống. Chọn một ngưỡng ở giữa.',
        {'noiDung': ('Ngưỡng 80 cm là vừa. Nhìn phòng bên trái, chưa thấy nến thì quay phải 180 để nhìn phòng bên phải. '
                     'Vẫn chưa thấy thì quay trái 90, đi tới 60, quay trái 90 để nhìn phòng bên trái kế tiếp.'), 'moSauLanThu': 1},
        {'noiDung': ('Khung chương trình: đi 60; trái 90; **lặp lại cho đến khi** (khoảng cách < 80) { phải 180; **nếu** khoảng cách > 80 thì { trái 90; đi 60; trái 90 } }. '
                     'Ra khỏi vòng lặp là đang nhìn thẳng vào nến: chạy tới cho đến khi khoảng cách < 12, dừng, nghỉ 2 giây.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '12-chua-chay', {
    'bai': CHANG + '/12-chua-chay', 'tenXe': 'Xe chữa cháy: siêu âm ở mũi',
    'giaiThichXe': 'Siêu âm ở giá mũi đo xem phòng sâu bao nhiêu. Con quay giúp quay đúng 90° và 180° trong hành lang hẹp.',
    'xe': {'sa': [MAT_SIEU_AM], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#d32f2f'}},
    'chuongTrinh': [['di', 60], ['trai', 90],
                    ['lapDen', ['<', ['kc'], 80], [['phai', 180], ['neu', ['>', ['kc'], 80], [['trai', 90], ['di', 60], ['trai', 90]]]]],
                    ['chay'], ['cho', ['<', ['kc'], 12]], ['dung'], ['nghi', 2]],
    'giaiThichCode': 'Đứng ở cửa đo độ sâu của phòng. Chưa thấy vật gần hơn 80 cm thì nhìn sang phòng đối diện, rồi đi tới hàng cửa kế tiếp. Thấy nến thì chạy vào, dừng cách 12 cm và đứng yên 2 giây.',
    'sao': 3,
})

# ===========================================================================
# Bài 13. Phòng cứu nạn nhân: hạ lồng, kéo nạn nhân về đúng khu
# ===========================================================================
s = San(220, 220)
s.o(-85, 0, 50, 220, fill=(198, 236, 206))
s.o(85, 0, 50, 220, fill=(250, 206, 204))
s.d.line([s.p(0, -75), s.p(0, 95)], fill=(214, 220, 228), width=2)
s.o(0, -90, 32, 32, outline=(37, 99, 205), width=PX)
s.luu('phong-cuu-nan', 'Phòng cứu nạn nhân',
      'Sân 220 cm × 220 cm nền trắng. Dải xanh lá nhạt bên trái là khu an toàn, dải đỏ nhạt bên phải là khu cấp cứu. '
      'Hai nạn nhân là hai khối tròn thấp màu xanh lá hoặc đỏ, nằm trên đường mờ giữa sân.')
NAN = {'X': ('#16A34A', 'nạn nhân xanh', 'green victim', -85), 'D': ('#DC2626', 'nạn nhân đỏ', 'red victim', 85)}
NAN_VL = {'mass': 40, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.6}
BT13 = [('XD', -25, 35), ('DX', -35, 30), ('DD', -20, 40), ('XX', -30, 45)]
bien_the_13 = []
for mau, y1, y2 in BT13:
    vt, vg = [], {}
    for i, y in enumerate((y1, y2)):
        m, ten, ten_en, x = NAN[mau[i]]
        vt.append(tru(0, y, 4.6, 4, m, NAN_VL, ('%s %d' % (ten, i + 1), '%s %d' % (ten_en, i + 1))))
        vg['khu%d' % (i + 1)] = vung(x, 0, 50, 220)
    bien_the_13.append({'vatThe': vt, 'vung': vg})
v13 = {'khu%d' % i: dict(bien_the_13[0]['vung']['khu%d' % i], ten='khu đúng của nạn nhân %d' % i, tenEn='correct area for victim %d' % i, an=True) for i in (1, 2)}
H = S2.BIEN('hướng')
luu('thu-thach', '13-cuu-nan-nhan', {
    'tieuDe': 'Phòng cứu nạn nhân', 'tieuDeEn': 'Victim rescue room', 'thuTu': 130,
    'san': 'phong-cuu-nan', 'anhBai': 'san/phong-cuu-nan/thumb.png', 'robot': 'co-ban', 'cheDo': 'nang-cao',
    'viTriBatDau': {'x': 0, 'y': -90, 'goc': 0}, 'vung': v13, 'vatThe': [], 'bienThe': bien_the_13, 'thoiGianToiDa': 200,
    'deBai': ('Trong phòng có **hai nạn nhân** nằm trên đường giữa sân. Hãy đưa từng người về đúng khu:\n\n'
              '- Nạn nhân **xanh lá** (bị nhẹ): về **khu an toàn** bên trái.\n'
              '- Nạn nhân **đỏ** (bị nặng): về **khu cấp cứu** bên phải.\n\n'
              'Mỗi lần bấm Chạy, màu và chỗ nằm của hai người lại đổi.\n\n'
              'Xe có một **cánh tay mang lồng** ở mũi, động cơ cổng **C**: quay tới góc **80** là giơ lồng lên, quay tới góc **0** là hạ xuống. '
              'Hạ lồng trùm lên nạn nhân thì xe đi đâu, nạn nhân đi theo đó. **Cảm biến màu nhìn xa** phía trước thấy được màu nạn nhân.'),
    'nguyenLi': ('**Phân loại rồi mới hành động.** Cứu hộ thật cũng làm vậy: người đến trước gắn thẻ màu cho từng nạn nhân, đỏ là cần cấp cứu ngay, xanh lá là còn tự đi được. Đội sau nhìn thẻ mà đưa đi.\n\n'
                 '**Vì sao dùng lồng mà không đẩy?** Khi đẩy bằng mũi phẳng, xe quay là vật văng ra. Lồng chặn vật cả bốn phía nên xe đi lùi hay quay thì vật vẫn đi theo. '
                 'Khi xe quay, thanh lồng đẩy vật về phía tâm quay. Lực đó làm vật chuyển động tròn cùng với xe, gọi là **lực hướng tâm**.\n\n'
                 '**Nhớ màu vào biến.** Lúc đã áp sát, nạn nhân khuất dưới cảm biến nên không đọc màu được nữa. Phải đọc màu khi còn ở xa rồi cất vào biến: 1 là rẽ phải, −1 là rẽ trái.\n\n'
                 'Nói với học sinh: úp cái cốc lên viên bi rồi kéo cốc đi. Viên bi phải đi theo, kể cả khi bạn rẽ ngang.'),
    'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': [0], 'vung': 'khu1', 'moTa': 'Nạn nhân thứ nhất nằm đúng khu'}],
    'sao': [
        {'moTa': 'Cứu đúng nạn nhân thứ nhất'},
        {'moTa': 'Cứu đúng cả hai nạn nhân', 'dieuKien': [{'loai': 'vatTheTrongVung', 'vatThe': [1], 'vung': 'khu2', 'moTa': 'Nạn nhân thứ hai nằm đúng khu'}]},
        {'moTa': 'Cả hai nạn nhân, dùng vòng lặp và cảm biến màu, trong 120 giây',
         'dieuKien': [{'loai': 'vatTheTrongVung', 'vatThe': [1], 'vung': 'khu2', 'moTa': 'Nạn nhân thứ hai nằm đúng khu'}, khoi(LAP, 'lặp lại', 'a loop'),
                      khoi(['sra_mau_thay', 'sra_thay_mau'], 'cảm biến màu', 'colour sensor'), {'loai': 'thoiGianDuoi', 'giay': 120}]},
    ],
    'goiY': [
        ('Làm một nạn nhân trước. Giơ lồng lên, chạy chậm tới khi cảm biến thấy đỏ **hoặc** xanh lá rồi dừng. Đọc màu ngay lúc này.'),
        {'noiDung': ('Đi thêm 16 cm cho nạn nhân chạm vào mũi xe, rồi hạ lồng (động cơ C quay tới góc 0). Áp sát như vậy thì lần nào nạn nhân cũng nằm đúng một chỗ dưới lồng.'), 'moSauLanThu': 1},
        {'noiDung': ('Đặt biến hướng = 1 nếu thấy đỏ, = −1 nếu không. Quay phải (90 × hướng), đi 65, giơ lồng, lùi 65, quay phải (−90 × hướng). '
                     'Xe lại ở giữa sân, mũi chỉ lên. Đặt tất cả vào **lặp lại 2 lần**.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '13-cuu-nan-nhan', {
    'bai': CHANG + '/13-cuu-nan-nhan', 'tenXe': 'Xe cứu hộ có lồng trên cánh tay',
    'giaiThichXe': 'Cánh tay ở mũi xe mang một cái lồng hình chữ U, động cơ cổng C nâng hạ. Cảm biến màu nhìn xa nằm ngay trên mũi, nhìn chúc xuống để thấy nạn nhân.',
    'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [GYRO], 'co': {'loai': 'tay', 'doan': 1, 'dau': 'long', 'mau': True}, 'son': {'khung': '#f9a825'}},
    'chuongTrinh': [['dongCoToi', 'C', 50, 80],
                    ['lap', 2, [['toc', 30], ['chay'], ['cho', ['hoac', ['mau', 'GIUA', 'RED'], ['mau', 'GIUA', 'GREEN']]], ['dung'],
                                ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'hướng', 1]], [['datBien', 'hướng', -1]]],
                                ['di', 16], ['dongCoToi', 'C', 50, 0], ['toc', 50],
                                ['phai', ['*', 90, H]], ['di', 65], ['dongCoToi', 'C', 50, 80], ['lui', 65], ['phai', ['*', -90, H]]]]],
    'giaiThichCode': 'Thấy nạn nhân thì dừng, nhớ màu vào biến hướng, áp sát rồi hạ lồng. Quay về phía khu đúng, kéo tới nơi, giơ lồng, lùi về giữa sân và tìm người thứ hai.',
    'sao': 3,
})

# ===========================================================================
# Bài 14. Dốc và bập bênh
# ===========================================================================
CAO14 = 8                                          # độ cao sàn cầu (cm)
XAM, XAM2 = '#C9CED6', '#DADFE5'


def tam_doc(tam_x, tam_y, huong, thap, cao, goc_doc, rong, mau):
    """Tấm phẳng dày 1 cm nghiêng goc_doc độ, chân dốc (mặt trên cao `thap`) ở điểm (tam_x, tam_y), đi lên theo `huong`
    ('N' lên trên, 'E' sang phải, 'W' sang trái) tới độ cao `cao`"""
    a = math.radians(goc_doc)
    dai = (cao - thap) / math.sin(a)
    d = dai / 2 * math.cos(a) + 0.5 * math.sin(a)
    z = thap + dai / 2 * math.sin(a) - 0.5 * math.cos(a)
    ux, uy = {'N': (0, 1), 'E': (1, 0), 'W': (-1, 0)}[huong]
    return {'type': 'box', 'position': [tam_x + ux * d, tam_y + uy * d, z],
            'size': [rong, dai, 1] if huong == 'N' else [dai, rong, 1],
            'rotation': [-goc_doc, 0, 0] if huong == 'N' else [0, 0, goc_doc if huong == 'E' else -goc_doc],
            'color': mau, 'physicsOptions': dict(COT_CUNG), 'receiveShadows': True, 'castShadows': True}


def bap_benh(x, y, dai, truc, lech, khoi_luong):
    """Tấm ván dài `dai` cm quay quanh trục ở (x, y) cao `truc` cm; ván lệch `lech` cm về bên trái nên lúc đầu chúi về trái"""
    return {'type': 'compound', 'position': [0, 0, 0], 'objects': [
        {'type': 'box', 'position': [x, y, truc / 2 - 0.6], 'size': [5, 30, truc - 1.2], 'color': '#5B6472', 'physicsOptions': dict(COT_CUNG)},
        {'type': 'hinge', 'position': [0, 0, truc / 2 + 0.6], 'size': [40, 1, 0], 'rotation': [90, 0, 0], 'hide': True, 'physicsOptions': False, 'objects': [
            {'type': 'box', 'position': [-lech, 0, 0], 'rotation': [-90, 0, 0], 'size': [dai, 40, 1], 'color': '#E3B778',
             'physicsOptions': {'mass': khoi_luong, 'friction': 1, 'restitution': 0, 'dampLinear': 0.1, 'dampAngular': 0.5}}]}]}


XC, YC = -120, 25                                  # tâm sàn cầu 44 × 44 cm
XB = 18                                            # trục bập bênh
s = San(320, 240)
s.o(-120, -96, 30, 36, outline=(37, 99, 205), width=PX)
s.o(124, YC, 40, 50, outline=(22, 130, 70), width=PX)
s.o(126, YC, 14, 14, fill=(220, 38, 38))
s.luu('doc-bap-benh', 'Dốc và bập bênh',
      'Sân 320 cm × 240 cm. Xe leo một con dốc lên sàn cầu cao 8 cm, rẽ phải, xuống dốc bên kia, đi qua tấm ván bập bênh rồi tới ô đích. '
      'Trên sàn cầu và ở ô đích có một ô vuông đỏ.')


def vat14(doc_len):
    c, xa = CAO14, CAO14 / math.tan(math.radians(doc_len))
    xx = CAO14 / math.tan(math.radians(10))
    return [tam_doc(XC, YC - 22 - xa, 'N', 0, c, doc_len, 40, XAM),
            {'type': 'box', 'position': [XC, YC, c / 2], 'size': [44, 44, c], 'color': XAM2, 'physicsOptions': dict(COT_CUNG)},
            dict(tam(XC, YC + 5, 14, 14, '#DC2626'), position=[XC, YC + 5, c + 0.05], size=[14, 14, 0.1]),
            tam_doc(XC + 22 + xx, YC, 'W', 0, c, 10, 40, XAM),
            bap_benh(XB, YC, 90, 6, 3, 400),
            tam_doc(XB - 49.5 - 1.3 / math.tan(math.radians(9)), YC, 'E', 0, 1.3, 9, 40, XAM)]


BT14 = [(7, -96), (9, -86), (11, -102)]           # (góc dốc lên, chỗ xuất phát)
luu('thu-thach', '14-doc-bap-benh', {
    'tieuDe': 'Dốc và bập bênh', 'tieuDeEn': 'Ramp and seesaw', 'thuTu': 140,
    'san': 'doc-bap-benh', 'anhBai': 'san/doc-bap-benh/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': XC, 'y': BT14[0][1], 'goc': 0},
    'vung': {'cau': vung(XC, YC, 40, 40, 'sàn cầu', 'bridge deck'), 'vanTrai': vung(XB - 28, YC, 24, 36, 'nửa đầu bập bênh', 'first half of the seesaw'),
             'vanPhai': vung(XB + 24, YC, 24, 36, 'nửa sau bập bênh', 'second half of the seesaw'), 'dich': vung(124, YC, 40, 50, 'ô đích', 'finish box')},
    'vatThe': [], 'bienThe': [{'viTriBatDau': {'x': XC, 'y': y, 'goc': 0}, 'vatThe': vat14(g)} for g, y in BT14],
    'soDo': ['quangDuong', 'thoiGian'], 'thoiGianToiDa': 120,
    'deBai': ('Vượt chướng ngại: leo **dốc** lên sàn cầu, **rẽ phải** trên sàn, xuống dốc bên kia, chạy qua tấm ván **bập bênh** rồi dừng ở **ô đích** màu xanh.\n\n'
              'Cầu và ván không có lan can, lệch hướng là rơi. Mỗi lần bấm Chạy, độ dốc và chỗ xuất phát lại đổi.\n\n'
              'Giữa sàn cầu có một **ô vuông đỏ**, ở ô đích cũng vậy. **Cảm biến màu** nằm dưới gầm, ngay giữa hai bánh, nên thấy đỏ là lúc xe đứng đúng chỗ.\n\n'
              'Số đo: sàn cầu cao 8 cm, dốc lên từ 7 đến 11 độ.'),
    'nguyenLi': ('**Lực kéo khi lên dốc.** Trọng lực P của xe tách thành hai phần: một phần ép xe vào mặt dốc (P·cos α), một phần kéo xe tụt xuống dọc theo dốc (P·sin α). '
                 'Động cơ phải thắng phần kéo tụt đó. Dốc 7° thì phần này bằng 12 % trọng lượng, dốc 11° thì 19 %.\n\n'
                 '**Ma sát giữ bánh không trượt.** Bánh chỉ đẩy được xe khi ma sát đủ lớn. Dốc càng đứng thì lực ép càng nhỏ, bánh càng dễ trượt.\n\n'
                 '**Bập bênh là đòn bẩy.** Trước khi tới trục, trọng lượng xe đè đầu ván bên này xuống. Vừa qua trục, mô-men đổi chiều nên ván lật sang bên kia. Chạy quá nhanh thì xe lao khỏi ván khi ván chưa kịp hạ.\n\n'
                 '**Vì sao phải dùng ô đỏ?** Chỗ xuất phát đổi, độ dốc cũng đổi, nên quãng đường bánh lăn tới giữa sàn cầu mỗi lần một khác.\n\n'
                 'Nói với học sinh: đẩy xe đạp lên dốc nặng hơn đẩy trên đường bằng, vì dốc luôn muốn kéo xe tụt lại. Đi qua bập bênh thì tới giữa ván phải đi chậm.'),
    'mucTieu': [{'loai': 'quaCacVung', 'vung': ['cau', 'vanTrai', 'vanPhai'], 'theoThuTu': True, 'moTa': 'Qua cầu rồi qua bập bênh'}, {'loai': 'dungTrongVung', 'vung': 'dich'}],
    'sao': [
        {'moTa': 'Qua cầu, qua bập bênh, dừng ở ô đích'},
        {'moTa': 'Xong trong 60 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 60}]},
        {'moTa': 'Dùng cảm biến màu, tối đa 11 khối', 'dieuKien': [khoi(['sra_mau_thay', 'sra_thay_mau'], 'cảm biến màu', 'colour sensor'), {'loai': 'soKhoiToiDa', 'khoi': 11}]},
    ],
    'goiY': [
        'Chia làm hai chặng: từ chỗ xuất phát tới ô đỏ trên cầu, và từ cầu tới ô đỏ ở đích. Hai chặng giống nhau ở chỗ nào?',
        {'noiDung': '**Chạy tới mãi**, **đợi đến khi** cảm biến màu thấy đỏ, **dừng**. Đang ở giữa sàn cầu thì **quay phải 90**.', 'moSauLanThu': 1},
        {'noiDung': 'Quay xong xe vẫn đứng trên ô đỏ cũ, nên phải **đi tới 15** để ra khỏi ô rồi mới chạy tới mãi và đợi thấy đỏ lần thứ hai. Tốc độ 50 là vừa.', 'moSauLanThu': 2},
    ],
})
luu('code-mau', '14-doc-bap-benh', {
    'bai': CHANG + '/14-doc-bap-benh', 'tenXe': 'Xe vượt chướng ngại: cảm biến màu dưới gầm',
    'giaiThichXe': 'Cảm biến màu ở dưới gầm, giữa hai bánh, thấy ô đỏ trên cầu và ở đích. Con quay giữ xe chạy thẳng trên dốc và trên ván.',
    'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [GYRO], 'son': {'khung': '#6a1b9a'}},
    'chuongTrinh': [['toc', 50], ['chay'], ['cho', ['mau', 'GIUA', 'RED']], ['dung'], ['phai', 90], ['di', 15], ['chay'], ['cho', ['mau', 'GIUA', 'RED']], ['dung']],
    'giaiThichCode': 'Chạy tới khi thấy ô đỏ trên cầu thì dừng và quay phải. Đi 15 cm để ra khỏi ô cũ, rồi chạy qua bập bênh tới ô đỏ ở đích.',
    'sao': 3,
})

# ===========================================================================
# Bài 15. Robot đá bóng: vòng ra sau bóng rồi sút vào gôn trống
# ===========================================================================
Y_VACH, Y_GON15 = 20, 80
s = San(200, 240, (120, 178, 116))
for k in range(-5, 5, 2):
    s.o(0, k * 24 + 12, 200, 24, fill=(110, 168, 106))
s.o(0, (Y_GON15 + 120) / 2, 90, 120 - Y_GON15, fill=(224, 238, 250))
s.o(0, Y_GON15, 200, 1.5, fill=(250, 250, 248))
s.o(0, Y_VACH, 200, 4, fill=DEN)
s.luu('san-bong', 'Sân bóng mini', 'Sân 200 cm × 240 cm. Gôn trống rộng 90 cm ở phía trên, hai cột gôn màu trắng. Vạch đen ngang sân là vạch sút, xe không được vượt qua.')
BONG_VL = {'mass': 50, 'friction': 0.5, 'restitution': 0.2, 'dampLinear': 0.25, 'dampAngular': 0.25}
GON15 = [dict(tru(b * 47, Y_GON15, 4, 20, '#F8FAFC', 'fixed', ('cột gôn', 'goal post'))) for b in (-1, 1)]
BT15 = [(0, 0, -48), (-14, 2, -55), (14, 4, -42), (8, 0, -58)]                 # (x xe và bóng, y xe, y bóng)
D_BONG = 11
luu('thu-thach', '15-da-bong', {
    'tieuDe': 'Robot đá bóng', 'tieuDeEn': 'Soccer robot', 'thuTu': 150,
    'san': 'san-bong', 'anhBai': 'san/san-bong/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': 0, 'y': 0, 'goc': 180},
    'vung': {'gon': vung(0, (Y_GON15 + 120) / 2, 90, 120 - Y_GON15, 'gôn', 'goal'), 'cam': vung(0, (Y_VACH + 120) / 2, 200, 120 - Y_VACH, 'phần sân sau vạch sút', 'area past the kick line')},
    'vatThe': GON15,
    'bienThe': [{'viTriBatDau': {'x': x, 'y': y, 'goc': 180},
                 'vatThe': [{'type': 'sphere', 'position': [x, yb, D_BONG / 2], 'size': [D_BONG, 0, 0], 'color': '#F97316', 'physicsOptions': dict(BONG_VL), 'ten': 'quả bóng', 'tenEn': 'ball'}]}
                for x, y, yb in BT15],
    'hienTiaDo': False, 'thoiGianToiDa': 90,
    'deBai': ('Sút **bóng** vào **gôn trống** ở phía trên sân.\n\n'
              'Xe đang đứng **giữa bóng và gôn**, mũi quay về phía bóng. Đẩy ngay thì bóng lăn ra xa gôn, nên phải **vòng ra sau bóng** rồi mới sút.\n\n'
              'Luật: xe không được vượt qua **vạch đen**. Bóng phải tự lăn phần đường còn lại (60 cm) vào gôn.\n\n'
              'Mỗi lần bấm Chạy, chỗ của xe và của bóng lại đổi. Bóng có đường kính 11 cm. Xe có **siêu âm** và một **mắt dò line** ở mũi.'),
    'nguyenLi': ('**Lực và hướng chuyển động.** Bóng lăn theo hướng của lực đẩy. Muốn bóng đi về phía gôn thì xe phải đứng ở phía đối diện, để bóng nằm giữa xe và gôn.\n\n'
                 '**Quán tính.** Xe dừng ở vạch nhưng bóng không gắn vào xe, nên bóng giữ vận tốc đang có và lăn tiếp. '
                 'Bóng chậm dần vì ma sát lăn và lực cản không khí. Vận tốc lúc rời xe càng lớn thì bóng lăn càng xa.\n\n'
                 '**Năng lượng.** Động năng của bóng là ½·m·v². Nhanh gấp đôi thì năng lượng gấp bốn.\n\n'
                 'Nói với học sinh: muốn sút về phía gôn, bạn phải chạy ra sau quả bóng. Chân dừng lại rồi mà bóng vẫn lăn.'),
    'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': [2], 'vung': 'gon', 'moTa': 'Bóng nằm trong gôn'}],
    'sao': [
        {'moTa': 'Bóng vào gôn'},
        {'moTa': 'Xe không vượt vạch đen', 'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'cam', 'moTa': 'Xe không vượt vạch đen'}]},
        {'moTa': 'Xe không vượt vạch, dùng siêu âm và mắt dò line, trong 45 giây',
         'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'cam', 'moTa': 'Xe không vượt vạch đen'}, khoi('sra_khoang_cach', 'khoảng cách siêu âm', 'ultrasonic distance'),
                      khoi('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)'), {'loai': 'thoiGianDuoi', 'giay': 45}]},
    ],
    'goiY': [
        'Vẽ ra giấy: gôn, xe, bóng. Muốn bóng đi lên thì xe phải ở phía dưới bóng.',
        {'noiDung': ('Chạy tới khi khoảng cách < 12 rồi dừng: bóng luôn ở đúng một chỗ trước mũi xe. Từ đó đi vòng: phải 90, đi 25, trái 90, đi 60, trái 90, đi 25, trái 90.'), 'moSauLanThu': 1},
        {'noiDung': ('Sút: đặt tốc độ 100, **chạy tới mãi**, **đợi đến khi** độ sáng giữa < 30, **dừng**. Thêm **đợi 5 giây** ở cuối để bóng lăn tới gôn trước khi chấm.'), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '15-da-bong', {
    'bai': CHANG + '/15-da-bong', 'tenXe': 'Xe đá bóng: siêu âm và mắt dò line ở mũi',
    'giaiThichXe': 'Siêu âm ở giá mũi tìm bóng. Mắt dò line ở mũi thấy vạch sút màu đen. Mũi xe phẳng để đẩy bóng.',
    'xe': {'sa': [MAT_SIEU_AM], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#1565c0'}},
    'chuongTrinh': [['chay'], ['cho', ['<', ['kc'], 12]], ['dung'], ['phai', 90], ['di', 25], ['trai', 90], ['di', 60], ['trai', 90], ['di', 25], ['trai', 90],
                    ['toc', 100], ['chay'], ['cho', ['<', ['sang', 'GIUA'], 30]], ['dung'], ['nghi', 5]],
    'giaiThichCode': 'Tới gần bóng thì dừng, đi vòng ra phía sau, quay mũi về gôn, tăng tốc rồi dừng ở vạch đen cho bóng tự lăn vào gôn.',
    'sao': 3,
})
print('Đã sinh 5 bài đợt 3')
