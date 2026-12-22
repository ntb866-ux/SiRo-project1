# Sinh 4 bài đợt 4 của chặng 10 "Sân thi robot": chuột mê cung, đẩy bóng sang sân bạn, rượt đuổi trên vạch,
# bàn gom hàng. Mỗi bài có sân, tệp bài và code mẫu.
# Chạy: python3 scripts/san/tao-bai-san-thi-4.py   (chạy luôn ba script đợt trước vì dùng chung hàm)
#
# Chỉ theo tinh thần thể lệ; bố cục, cỡ sân và luật chấm là thiết kế riêng.
# Nguồn tham khảo và cách dạy: docs/bai-san-thi-robot.md.
import collections, importlib.util, math, os, random

DAY = os.path.dirname(os.path.abspath(__file__))
_mo_ta = importlib.util.spec_from_file_location('san_thi_3', os.path.join(DAY, 'tao-bai-san-thi-3.py'))
S3 = importlib.util.module_from_spec(_mo_ta)
_mo_ta.loader.exec_module(S3)
San, vung, tru, khoi, luu, hop, tam = S3.San, S3.vung, S3.tru, S3.khoi, S3.luu, S3.hop, S3.tam
CHANG, PX, GYRO, TRANG, DEN, LAP = S3.CHANG, S3.PX, S3.GYRO, S3.TRANG, S3.DEN, S3.LAP
MAT_SIEU_AM, BIEN = S3.MAT_SIEU_AM, S3.S2.BIEN
KHOI_RIENG = ['procedures_defnoreturn', 'procedures_callnoreturn']
XANH_XP = (37, 99, 205)

# ===========================================================================
# Bài 16. Chuột mê cung: loang nước tìm đường ngắn nhất tới 4 ô giữa
# ===========================================================================
N16, O16, HAT16 = 8, 40, 1095                     # số ô mỗi cạnh, cạnh ô (cm), hạt giống
GIUA16 = {(3, 3), (3, 4), (4, 3), (4, 4)}
HUONG4 = [(0, 1), (1, 0), (0, -1), (-1, 0)]       # lên, phải, xuống, trái


def canh(a, b):
    return frozenset((a, b))


def ke(o, h):
    return (o[0] + HUONG4[h][0], o[1] + HUONG4[h][1])


def me_cung_16(hat):
    """Cây khung ngoài bốn ô giữa, một cửa vào giữa, rồi phá thêm vài tường để có vòng kín. Trả về tập lối thông."""
    r, noi = random.Random(hat), set()
    for a in GIUA16:
        for h in range(4):
            if ke(a, h) in GIUA16:
                noi.add(canh(a, ke(a, h)))
    da, ngan = {(0, 0)} | GIUA16, [(0, 0)]
    while ngan:
        o = ngan[-1]
        k = [b for b in (ke(o, h) for h in range(4)) if 0 <= b[0] < N16 and 0 <= b[1] < N16 and b not in da]
        if not k:
            ngan.pop()
            continue
        b = r.choice(k)
        da.add(b)
        noi.add(canh(o, b))
        ngan.append(b)
    cua = [(a, ke(a, h)) for a in GIUA16 for h in range(4) if ke(a, h) not in GIUA16]
    noi.add(canh(*r.choice(cua)))
    con = [canh((x, y), (x + dx, y + dy)) for x in range(N16) for y in range(N16) for dx, dy in ((0, 1), (1, 0)) if x + dx < N16 and y + dy < N16]
    con = [e for e in con if e not in noi and not e & GIUA16]
    noi.update(r.sample(con, r.randint(4, 9)))
    return noi


def loang(noi):
    """Số bước còn lại từ mỗi ô tới bốn ô giữa"""
    d, hang = {g: 0 for g in GIUA16}, collections.deque(sorted(GIUA16))
    while hang:
        o = hang.popleft()
        for h in range(4):
            b = ke(o, h)
            if canh(o, b) in noi and b not in d:
                d[b] = d[o] + 1
                hang.append(b)
    return d


def bam_tay(noi, ben):
    """Bám tay phải (1) hoặc trái (-1) từ góc có tới được giữa không"""
    o, h, da = (0, 0), 0, set()
    while (o, h) not in da:
        da.add((o, h))
        if o in GIUA16:
            return True
        h = next(q % 4 for q in (h + ben, h, h - ben, h + 2) if canh(o, ke(o, q % 4)) in noi)
        o = ke(o, h)
    return False


def tuong_16(noi):
    """Tường giữa hai ô không thông nhau, các đoạn thẳng hàng nối liền thành một tấm"""
    ds, nua, day, cao, mau = [], N16 * O16 / 2, 2, 10, '#B4463C'
    for i in range(1, N16):
        for doc in (True, False):
            dau = None
            for j in range(N16 + 1):
                kin = j < N16 and canh(*(((i - 1, j), (i, j)) if doc else ((j, i - 1), (j, i)))) not in noi
                if kin and dau is None:
                    dau = j
                if not kin and dau is not None:
                    c, g, l = i * O16 - nua, (dau + j) / 2 * O16 - nua, (j - dau) * O16 + day
                    ds.append(hop(c, g, day, l, cao, mau) if doc else hop(g, c, l, day, cao, mau))
                    dau = None
    for t in ds:
        t['ten'], t['tenEn'] = 'tường mê cung', 'maze wall'
    return ds


noi16 = me_cung_16(HAT16)
buoc16 = loang(noi16)
assert not bam_tay(noi16, 1) and not bam_tay(noi16, -1)
o, h, duong16 = (0, 0), None, []                  # đường ngắn nhất: [(số ô, hướng), …]
while o not in GIUA16:
    ds = [q for q in range(4) if canh(o, ke(o, q)) in noi16 and buoc16[ke(o, q)] == buoc16[o] - 1]
    assert len(ds) == 1                           # chỉ có một đường ngắn nhất
    if ds[0] == h:
        duong16[-1][0] += 1
    else:
        h = ds[0]
        duong16.append([1, h])
    o = ke(o, h)
SO_BUOC16 = buoc16[(0, 0)]
lenh16 = []
for i, (n, h) in enumerate(duong16):
    re = ((duong16[i + 1][1] - h + 1) % 4 - 1) * 90 if i + 1 < len(duong16) else 0
    lenh16.append(['goi', 'tới', n, re])
print('  chuột mê cung: ngắn nhất %d ô, các chặng %s' % (SO_BUOC16, [l[2:] for l in lenh16]))
for r in range(N16 - 1, -1, -1):
    print('   ', ' '.join('%3d' % buoc16[(c, r)] for c in range(N16)))

s = San(N16 * O16, N16 * O16, (247, 247, 244))
s.o(0, 0, 2 * O16, 2 * O16, fill=(253, 224, 130))
s.o(-140, -140, O16, O16, fill=(207, 224, 250))
for i in range(1, N16):
    v = i * O16 - N16 * O16 / 2
    s.d.line([s.p(v, -160), s.p(v, 160)], fill=(222, 222, 218), width=2)
    s.d.line([s.p(-160, v), s.p(160, v)], fill=(222, 222, 218), width=2)
s.luu('chuot-me-cung', 'Mê cung chuột 8 × 8',
      'Sân 320 cm × 320 cm chia 8 × 8 ô, mỗi ô 40 cm. Xuất phát ở góc dưới bên trái (ô xanh). Đích là bốn ô vàng ở giữa, chỉ có một cửa vào. '
      'Có nhiều đường tới đích, dài ngắn khác nhau.')
luu('thu-thach', '16-chuot-me-cung', {
    'tieuDe': 'Chuột mê cung', 'tieuDeEn': 'Micromouse maze', 'thuTu': 160,
    'san': 'chuot-me-cung', 'anhBai': 'san/chuot-me-cung/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': -140, 'y': -140, 'goc': 0}, 'vatThe': tuong_16(noi16),
    'vung': {'dich': vung(0, 0, 80, 80, 'bốn ô vàng ở giữa', 'the four yellow cells')},
    'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'], 'thoiGianToiDa': 240,
    'deBai': ('Cho xe chạy từ góc mê cung vào **bốn ô vàng ở giữa** bằng **đường ngắn nhất**.\n\n'
              'Mê cung có 8 × 8 ô, mỗi ô **40 cm**. Có nhiều đường tới giữa, nhưng chỉ một đường ngắn nhất. Bám một tay vào tường thì xe đi mãi quanh ngoài, không bao giờ vào được giữa.\n\n'
              'Cách tìm đường, làm trên giấy trước:\n\n'
              '- Ghi số **0** vào bốn ô vàng.\n'
              '- Ô nào thông với ô số 0 thì ghi **1**, ô nào thông với ô số 1 thì ghi **2**, cứ thế cho hết mê cung.\n'
              '- Từ ô xuất phát, luôn đi sang ô có số **nhỏ hơn 1 đơn vị**.'),
    'nguyenLi': ('**Loang nước (flood fill).** Tưởng tượng rót nước vào đích. Nước lan mỗi lúc một ô, con số trong ô là lúc nước tới, cũng là **số bước ít nhất** từ ô đó về đích. '
                 'Đi ngược dòng nước thì mỗi bước đều gần đích thêm đúng một ô, nên đường tìm được chắc chắn ngắn nhất. Trong tin học cách này tên là tìm kiếm theo chiều rộng.\n\n'
                 '**Vì sao bám tay vào tường lại thua?** Cách bám tay chỉ chắc thắng khi mọi bức tường nối liền với tường ngoài. Ở đây tường quanh đích đứng tách riêng, tay bạn sờ hết tường ngoài mà không chạm được nó.\n\n'
                 '**Chuột thật làm thế nào?** Robot chuột chưa biết bản đồ. Lượt đầu nó chạy chậm, gặp tường nào thì ghi vào bản đồ rồi tính lại các con số. Khi đã biết đường ngắn nhất, nó chạy lượt thứ hai thật nhanh. '
                 'Bài này là lượt thứ hai: bản đồ đã có, bạn tính đường.\n\n'
                 'Nói với học sinh: đổ nước vào đích, nước lan ra từng ô. Đi ngược dòng nước là tới đích.'),
    'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich'}],
    'sao': [
        {'moTa': 'Vào được bốn ô giữa'},
        {'moTa': 'Không chạm tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
        {'moTa': 'Đi đường ngắn nhất, xong trong 75 giây', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': SO_BUOC16 * O16 + 30}, {'loai': 'thoiGianDuoi', 'giay': 75}]},
    ],
    'goiY': [
        'In hoặc vẽ lại mê cung ra giấy rồi điền số từ bốn ô vàng ra ngoài. Ô xuất phát sẽ mang số mấy?',
        {'noiDung': 'Ô xuất phát mang số **%d**. Tô đường đi theo các số giảm dần, rồi chia thành từng đoạn thẳng: đi mấy ô, rẽ bên nào.' % SO_BUOC16, 'moSauLanThu': 1},
        {'noiDung': ('Tạo khối riêng **tới (ô, góc)**: đi tới 40 × ô, rồi quay phải góc. Góc âm là quay trái. Chương trình chính chỉ còn một dãy lệnh "tới". '
                     'Đoạn đầu tiên: đi thẳng %d ô rồi rẽ phải.' % duong16[0][0]), 'moSauLanThu': 2},
    ],
})
luu('code-mau', '16-chuot-me-cung', {
    'bai': CHANG + '/16-chuot-me-cung', 'tenXe': 'Xe chuột: con quay giữ hướng',
    'giaiThichXe': 'Đã có bản đồ nên xe chỉ cần đi đúng số ô và quay đúng 90°. Con quay giữ cho xe chạy giữa lối đi rộng 40 cm.',
    'xe': {'sa': [MAT_SIEU_AM], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#455a64'}},
    'chuongTrinh': [['toc', 60]] + lenh16 + [['dinhNghia', 'tới', [['di', ['*', O16, BIEN('ô')]], ['phai', BIEN('góc')]], ['ô', 'góc']]],
    'giaiThichCode': 'Khối "tới" đi một số ô rồi quay phải (góc âm là quay trái). Mỗi dòng của chương trình chính là một đoạn thẳng trên đường ngắn nhất, dài %d ô.' % SO_BUOC16,
    'sao': 3,
})

# ===========================================================================
# Bài 17. Đẩy bóng sang sân bạn: bóng vàng đẩy đi, bóng xanh giữ lại
# ===========================================================================
LAN17, Y_BONG17, Y_XP17 = [-60, -20, 20, 60], -30, -80
s = San(240, 220, (232, 240, 247))
s.o(0, 65, 240, 90, fill=(253, 236, 214))
s.o(0, 20, 240, 4, fill=DEN)
s.o(LAN17[0], Y_XP17, 32, 32, outline=XANH_XP, width=PX)
s.luu('san-day-bong', 'Sân đẩy bóng',
      'Sân 240 cm × 220 cm. Vạch đen ngang chia sân: nửa dưới màu xanh nhạt là sân nhà, nửa trên màu cam nhạt là sân bạn. Bốn quả bóng nằm thành hàng ngang trên sân nhà.')
BONG17 = {'V': ('#FACC15', 'bóng vàng', 'yellow ball'), 'X': ('#2563EB', 'bóng xanh', 'blue ball')}
BONG17_VL = {'mass': 50, 'friction': 0.5, 'restitution': 0.2, 'dampLinear': 0.4, 'dampAngular': 0.4}
NHA17, BAN17 = vung(0, -46, 240, 128), vung(0, 64, 240, 92)
bien_the_17 = []
for mau, lech in (('VXVV', (0, 4, -3, 2)), ('XVVX', (3, -2, 4, 0)), ('VVXV', (-3, 0, 2, 4)), ('XVXV', (2, 3, 0, -3))):
    vt, vg = [], {}
    for i, (m, l) in enumerate(zip(mau, lech)):
        mau_bong, ten, ten_en = BONG17[m]
        vt.append({'type': 'sphere', 'position': [LAN17[i], Y_BONG17 + l, 5.5], 'size': [11, 0, 0], 'color': mau_bong, 'physicsOptions': dict(BONG17_VL),
                   'ten': '%s %d' % (ten, i + 1), 'tenEn': '%s %d' % (ten_en, i + 1)})
        vg['cho%d' % (i + 1)] = BAN17 if m == 'V' else NHA17
    bien_the_17.append({'vatThe': vt, 'vung': vg, 'diemSo': [{'vatThe': [i for i in range(4) if mau[i] == 'V'], 'vung': 'sanBan', 'diem': 1},
                                                              {'vatThe': [i for i in range(4) if mau[i] == 'X'], 'vung': 'sanBan', 'diem': -2}]})
v17 = {'cho%d' % (i + 1): dict(bien_the_17[0]['vung']['cho%d' % (i + 1)], ten='sân đúng của bóng %d' % (i + 1), tenEn='correct side for ball %d' % (i + 1), an=True) for i in range(4)}
v17['sanBan'] = dict(BAN17, ten='sân bạn', tenEn='opponent side', an=True)
v17['cam'] = vung(0, 66, 240, 88, 'sân bạn', 'opponent side')
MOI_BONG = [{'loai': 'vatTheTrongVung', 'vatThe': [i], 'vung': 'cho%d' % (i + 1), 'moTa': 'Bóng %d nằm đúng sân' % (i + 1)} for i in range(4)]
luu('thu-thach', '17-day-bong', {
    'tieuDe': 'Đẩy bóng sang sân bạn', 'tieuDeEn': 'Push the balls to the other side', 'thuTu': 170,
    'san': 'san-day-bong', 'anhBai': 'san/san-day-bong/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': LAN17[0], 'y': Y_XP17, 'goc': 0}, 'vung': v17, 'vatThe': [], 'bienThe': bien_the_17, 'diemSo': bien_the_17[0]['diemSo'],
    'hienTiaDo': False, 'thoiGianToiDa': 180,
    'deBai': ('Dọn sân nhà: đẩy **bóng vàng** qua vạch đen sang sân bạn, còn **bóng xanh** thì để yên.\n\n'
              '- Mỗi bóng vàng sang sân bạn: **+1 điểm**.\n'
              '- Mỗi bóng xanh lọt sang sân bạn: **−2 điểm**.\n\n'
              'Mỗi lần bấm Chạy, thứ tự màu của bốn quả bóng lại đổi. Xe không được chạy sang sân bạn.\n\n'
              'Số đo: bốn quả bóng nằm trên bốn làn, cách nhau **40 cm**. Xe đang đứng ở làn ngoài cùng bên trái. '
              'Từ chỗ xuất phát đi tới 20 cm là mũi xe sát bóng, chưa chạm. Xe có **cảm biến màu nhìn xa** và một **mắt dò line** ở mũi.'),
    'nguyenLi': ('**Biết việc nào không nên làm.** Đẩy bừa cả bốn quả thì bóng xanh trừ mất nhiều điểm hơn phần được. Xe phải **nhận biết trước, hành động sau**: tới gần, nhìn màu, rồi mới quyết định đẩy hay bỏ qua.\n\n'
                 '**Bóng tự lăn tiếp.** Xe dừng ở vạch, bóng vẫn giữ vận tốc theo quán tính và lăn sang sân bạn. Bóng chậm dần vì ma sát lăn và lực cản.\n\n'
                 '**Làm lại từ cùng một chỗ.** Đẩy hay không đẩy thì xe cũng lùi về đúng hàng xuất phát. Nhờ vậy một vòng lặp dùng được cho cả bốn làn.\n\n'
                 'Nói với học sinh: dọn phòng thì phải nhìn xem món nào là rác, món nào còn dùng, rồi mới bỏ đi.'),
    'mucTieu': [{'loai': 'diemToiThieu', 'diem': 1}],
    'sao': [
        {'moTa': 'Được ít nhất 1 điểm'},
        {'moTa': 'Cả bốn bóng nằm đúng sân', 'dieuKien': MOI_BONG},
        {'moTa': 'Cả bốn bóng đúng sân, xe không sang sân bạn, dùng vòng lặp và cảm biến màu, trong 90 giây',
         'dieuKien': MOI_BONG + [{'loai': 'khongVaoVung', 'vung': 'cam', 'moTa': 'Xe không chạy sang sân bạn'}, khoi(LAP, 'lặp lại', 'a loop'),
                                 khoi(['sra_mau_thay', 'sra_thay_mau'], 'cảm biến màu', 'colour sensor'), {'loai': 'thoiGianDuoi', 'giay': 90}]},
    ],
    'goiY': [
        'Làm một làn trước: chạy tới gần bóng, dừng, nhìn màu. Nếu là vàng thì làm gì? Nếu không thì làm gì?',
        {'noiDung': ('Đi tới 20. **Nếu** thấy vàng: chạy tiếp tới khi mắt dò line thấy vạch đen, dừng, lùi 88. **Không thì** lùi 20. '
                     'Cả hai trường hợp xe đều về đúng hàng xuất phát.'), 'moSauLanThu': 1},
        {'noiDung': 'Sang làn kế tiếp: quay phải 90, đi 40, quay trái 90. Đặt tất cả vào **lặp lại 4 lần**. Cuối chương trình **đợi 2 giây** cho bóng cuối cùng lăn xong.', 'moSauLanThu': 2},
    ],
})
luu('code-mau', '17-day-bong', {
    'bai': CHANG + '/17-day-bong', 'tenXe': 'Xe đẩy bóng: cảm biến màu nhìn xa và mắt dò line',
    'giaiThichXe': 'Cảm biến màu nhìn xa ở giá mũi đọc màu bóng trước khi chạm. Mắt dò line ở mũi thấy vạch giữa sân. Mũi xe phẳng để đẩy bóng.',
    'xe': {'sa': [dict(MAT_SIEU_AM, loai='mauXa')], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#00838f'}},
    'chuongTrinh': [['toc', 80], ['lap', 4, [['di', 20],
                                ['neu', ['mau', 'CONG2', 'YELLOW'], [['chay'], ['cho', ['<', ['sang', 'GIUA'], 30]], ['dung'], ['lui', 88]], [['lui', 20]]],
                                ['phai', 90], ['di', 40], ['trai', 90]]], ['nghi', 2]],
    'giaiThichCode': 'Mỗi làn: tới gần bóng, nhìn màu. Bóng vàng thì đẩy tới vạch rồi lùi về, bóng khác thì lùi về ngay. Sau đó sang làn bên phải.',
    'sao': 3,
})

# ===========================================================================
# Bài 18. Rượt đuổi trên vạch: dò line nhanh hơn xe trước để đuổi kịp
# ===========================================================================
R18, NET18 = 35, 5       # vạch 5 cm: lệch vào trong 5 cm mắt mới lạc sang mép kia (3 cm thì đôi lúc xe lạc)
DOAN18 = [('thang', 20), ('cua', R18, 90), ('thang', 110), ('cua', R18, 90), ('thang', 40), ('cua', R18, 90), ('thang', 110), ('cua', R18, 90), ('thang', 20)]
TIM18 = S3.S2.T.tim_duong((-90, 0), DOAN18)
DAI18 = sum(math.dist(a[:2], b[:2]) for a, b in zip(TIM18, TIM18[1:]))
s = San(240, 180, (250, 250, 248))
r = NET18 / 2 * PX
for x, y, _ in TIM18:
    a, b = s.p(x, y)
    s.d.ellipse([a - r, b - r, a + r, b + r], fill=DEN)
s.luu('duong-dua-kin', 'Đường đua khép kín', 'Sân 240 cm × 180 cm nền trắng, một vạch đen rộng 5 cm khép kín hình chữ nhật bo góc, dài %.0f cm. Hai xe chạy cùng chiều kim đồng hồ.' % DAI18)


KEO18 = 17                                        # xe trước chạy trước thùng tròn chừng này (cm)


def xe_truoc(v):
    """Các điểm [giây, x, y, góc] của thùng tròn (vật 0, ở nửa vòng phía trước) và xe kéo nó (vật 1), chạy đều v cm/s"""
    kq, n = [], len(TIM18) - 1
    for vat, lech in ((0, 0), (1, round(KEO18 * n / DAI18))):
        ds = []
        for k in range(65):
            i = n // 2 + lech + round(k * n / 64)
            x, y, h = TIM18[i % n]
            ds.append([round(k * DAI18 / 64 / v, 3), round(x, 2), round(y, 2), round(h + 360 * (i // n) + 180, 1)])
        kq.append({'vatThe': vat, 'diem': ds, 'lap': True})
    return kq


V18 = [10, 12, 14]
luu('thu-thach', '18-ruot-duoi', {
    'tieuDe': 'Rượt đuổi trên vạch', 'tieuDeEn': 'Line-following pursuit', 'thuTu': 180,
    'san': 'duong-dua-kin', 'anhBai': 'san/duong-dua-kin/thumb.png', 'robot': 'co-ban', 'cheDo': 'co-ban',
    'viTriBatDau': {'x': -90 + NET18 / 2, 'y': -12, 'goc': 0},
    # Thùng tròn dội siêu âm về từ mọi hướng; thân xe ở khúc cua nằm xiên thì sóng dội đi hướng khác, xe sau không thấy
    'vatThe': [tru(90, 0, 10, 10, '#F59E0B', 'fixed', ('thùng tròn sau xe trước', 'round barrel behind the car ahead')),
               {'type': 'model', 'position': [90, -KEO18, 5], 'rotationMode': 'degrees', 'rotation': [0, 0, 0], 'modelURL': 'models/Kenny.nl - Cars/race.glb', 'modelScale': 10,
                'physicsOptions': 'fixed', 'receiveShadows': False, 'castShadows': False, 'ten': 'xe trước', 'tenEn': 'car ahead'}],
    'chuyenDong': xe_truoc(V18[0]), 'bienThe': [{'chuyenDong': xe_truoc(v)} for v in V18],
    'vung': {'moc1': vung(0, 55, 30, 30, 'mốc 1', 'checkpoint 1'), 'moc2': vung(90, 0, 30, 30, 'mốc 2', 'checkpoint 2')},
    'soDo': ['khoangCach', 'thoiGian'], 'hienKhe': True, 'hienTiaDo': False, 'thoiGianToiDa': 120,
    'deBai': ('Hai xe chạy cùng chiều trên một đường khép kín dài khoảng **%s m**, lúc đầu cách nhau **nửa vòng**. Xe trước kéo theo một **thùng tròn**. Hãy bám vạch thật nhanh để **đuổi kịp** cái thùng, rồi dừng lại, đừng đâm vào.\n\n'
              'Mỗi lần bấm Chạy, xe trước chạy với một tốc độ khác: 10, 12 hoặc 14 cm mỗi giây.\n\n'
              'Xe có một **mắt dò line** nằm đúng trên **mép phải** của vạch và **siêu âm** ở mũi để thấy xe trước.\n\n'
              'Trước khi chạy, thử tính: nếu xe bạn chạy 30 cm/s thì bao lâu đuổi kịp?') % ('%.1f' % (DAI18 / 100)).replace('.', ','),
    'nguyenLi': ('**Chuyển động đuổi nhau.** Trong mỗi giây, khoảng cách giữa hai xe ngắn lại một đoạn bằng **hiệu hai tốc độ**. Vậy:\n\n'
                 'thời gian đuổi kịp = khoảng cách lúc đầu ÷ (tốc độ xe sau − tốc độ xe trước)\n\n'
                 'Ví dụ cách nhau 260 cm, xe bạn 30 cm/s, xe trước 10 cm/s: 260 ÷ 20 = 13 giây. Hai xe nhanh bằng nhau thì hiệu bằng 0, không bao giờ đuổi kịp.\n\n'
                 '**Tốc độ tương đối.** Ngồi trên xe trước nhìn lại, bạn thấy xe sau tiến tới với tốc độ 20 cm/s chứ không phải 30 cm/s. Chuyển động nhanh hay chậm phụ thuộc vào chỗ đứng quan sát.\n\n'
                 '**Vì sao có thùng tròn?** Siêu âm chỉ thấy vật khi sóng dội về đúng cảm biến. Ở khúc cua, đuôi xe trước nằm xiên nên sóng dội sang bên, giống ánh sáng gặp gương đặt nghiêng. Mặt tròn thì luôn có một chỗ quay thẳng về phía xe bạn.\n\n'
                 '**Lái tỉ lệ.** Độ sáng 50 là đúng mép vạch. Lệch bao nhiêu thì bẻ lái bấy nhiêu, nên xe chạy nhanh mà không lắc.\n\n'
                 'Nói với học sinh: hai bạn chạy quanh sân trường. Bạn nhanh hơn chỉ gần thêm được phần mình chạy hơn mỗi giây.'),
    'mucTieu': [{'loai': 'quaCacVung', 'vung': ['moc1', 'moc2'], 'theoThuTu': True, 'moTa': 'Chạy theo vạch, cùng chiều xe trước'}, {'loai': 'duoiKip', 'khe': 14}],
    'sao': [
        {'moTa': 'Đuổi kịp xe trước'},
        {'moTa': 'Không đâm vào xe trước, xong trong 60 giây', 'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không đâm vào xe trước'}, {'loai': 'thoiGianDuoi', 'giay': 60}]},
        {'moTa': 'Dùng mắt dò line và siêu âm, đuổi kịp trong 30 giây',
         'dieuKien': [khoi('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)'), khoi('sra_khoang_cach', 'khoảng cách siêu âm', 'ultrasonic distance'), {'loai': 'thoiGianDuoi', 'giay': 30}]},
    ],
    'goiY': [
        'Mắt thấy trắng nghĩa là xe lệch sang phải, phải lái sang trái. Mắt thấy đen thì ngược lại. Làm cho xe chạy hết một vòng trước đã.',
        {'noiDung': '**Lặp lại cho đến khi** khoảng cách < 12: đặt lệch = độ sáng giữa − 50, rồi chạy bánh trái = 50 − 0,6 × lệch, bánh phải = 50 + 0,6 × lệch. Ra khỏi vòng lặp thì **dừng**.', 'moSauLanThu': 1},
        {'noiDung': 'Đuổi mãi không kịp thì so tốc độ: xe bạn phải nhanh hơn 14 cm/s. Lái bật/tắt ở 20 % thường chậm hơn mức đó.', 'moSauLanThu': 2},
    ],
})
LECH = BIEN('lệch')
luu('code-mau', '18-ruot-duoi', {
    'bai': CHANG + '/18-ruot-duoi', 'tenXe': 'Xe rượt đuổi: mắt dò line và siêu âm ở mũi',
    'giaiThichXe': 'Mắt dò line ở giữa mũi, nằm trên mép phải của vạch. Siêu âm ở giá mũi thấy thùng tròn sau xe trước.',
    'xe': {'sa': [MAT_SIEU_AM], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#1565c0'}},
    'chuongTrinh': [['lapDen', ['<', ['kc'], 12], [['datBien', 'lệch', ['-', ['sang', 'GIUA'], 50]], ['banh', ['-', 50, ['*', 0.6, LECH]], ['+', 50, ['*', 0.6, LECH]]]]], ['dung']],
    'giaiThichCode': 'Bám mép phải của vạch bằng lái tỉ lệ ở tốc độ 50 %. Siêu âm thấy thùng tròn gần hơn 12 cm thì dừng.',
    'sao': 3,
})

# ===========================================================================
# Bài 19. Bàn gom hàng: có hạn giờ, chọn kiện nào chở trước để được nhiều điểm nhất
# ===========================================================================
X_COT19, KHO19, GIO19 = -70, (-85, 90), 75         # cột xe chạy dọc; kho: tâm x, rộng; hạn giờ (giây)
HANG19 = [(-75, -5, 2), (-30, 95, 4), (15, -15, 1), (60, 65, 5)]    # (y, x, điểm)
MAU19 = {1: '#9A6B3F', 2: '#16A34A', 4: '#2563EB', 5: '#DC2626'}
Y_NHA19 = HANG19[0][0]
s = San(260, 200, (244, 240, 230))
s.o(KHO19[0], 0, KHO19[1], 200, fill=(214, 236, 218))
for y, x, d in HANG19:
    s.d.line([s.p(X_COT19, y), s.p(x, y)], fill=(205, 198, 182), width=3)
    s.tron(x, y, 9, outline=(150, 140, 120), width=3)
s.o(X_COT19, Y_NHA19, 32, 32, outline=XANH_XP, width=PX)
s.luu('ban-gom-hang', 'Bàn gom hàng',
      'Bàn 260 cm × 200 cm có thành. Dải xanh lá bên trái là kho. Bốn kiện hàng nằm ở bốn hàng ngang, xa gần khác nhau, mỗi màu một số điểm. Ô vuông xanh dương là nhà của xe.')
KIEN19 = [tru(x, y, 4.6, 4, MAU19[d], S3.NAN_VL, ('kiện %d điểm' % d, '%d-point parcel' % d)) for y, x, d in HANG19]
KHO = vung(KHO19[0], 0, KHO19[1], 200, 'kho', 'store')
luu('thu-thach', '19-ban-gom-hang', {
    'tieuDe': 'Bàn gom hàng', 'tieuDeEn': 'Cargo table', 'thuTu': 190,
    'san': 'ban-gom-hang', 'anhBai': 'san/ban-gom-hang/thumb.png', 'robot': 'co-ban', 'cheDo': 'nang-cao',
    'viTriBatDau': {'x': X_COT19, 'y': Y_NHA19, 'goc': 90},
    'vung': {'kho': KHO, 'nha': vung(X_COT19, Y_NHA19, 32, 32, 'nhà của xe', 'home box')}, 'vatThe': KIEN19,
    'diemSo': [{'vatThe': i, 'vung': 'kho', 'diem': d} for i, (_, _, d) in enumerate(HANG19)],
    'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'], 'ketThucSauGiay': GIO19, 'thoiGianToiDa': GIO19 + 10,
    'deBai': ('Trận đấu chỉ có **%d giây**. Hãy kéo các **kiện hàng** về **kho** (dải xanh lá), rồi đưa xe về **nhà** (ô vuông xanh dương) trước khi hết giờ.\n\n'
              'Mỗi kiện một số điểm:\n\n'
              '- **Đỏ**: 5 điểm, hàng thứ tư, cách cột xe chạy 135 cm.\n'
              '- **Xanh dương**: 4 điểm, hàng thứ hai, cách 165 cm.\n'
              '- **Xanh lá**: 2 điểm, hàng đầu tiên, cách 65 cm.\n'
              '- **Nâu**: 1 điểm, hàng thứ ba, cách 55 cm.\n\n'
              'Các hàng cách nhau **45 cm**. Không đủ giờ để lấy hết, nên phải chọn.\n\n'
              'Xe đứng ở nhà, mũi quay sang phải. **Cánh tay mang lồng** ở mũi dùng động cơ cổng **C**: quay tới góc **80** là giơ lên, góc **0** là hạ xuống trùm lấy kiện hàng.') % GIO19,
    'nguyenLi': ('**Điểm trên mỗi giây.** Kiện nhiều điểm chưa chắc đáng lấy nếu ở quá xa. Hãy đo thời gian lấy từng kiện (cả lúc đổi hàng), rồi chia: điểm ÷ giây. Kiện có tỉ số lớn thì ưu tiên.\n\n'
                 '**Hạn giờ làm thay đổi lựa chọn.** Bốn kiện đều lấy được, nhưng tổng thời gian vượt hạn giờ. Phải bỏ một kiện sao cho mất ít điểm nhất mà đủ giờ về nhà. Trong toán học đây là **bài toán cái túi**: túi chỉ chứa được chừng đó, chọn món nào để đáng giá nhất.\n\n'
                 '**Vì sao lồng kéo được hàng?** Kiện hàng chịu ma sát với mặt bàn. Khi xe lùi, thanh lồng phía trước đẩy kiện hàng bằng một lực lớn hơn ma sát nên nó trượt theo.\n\n'
                 'Nói với học sinh: đi siêu thị chỉ có 2 phút, được lấy gì thì lấy. Bạn sẽ chạy tới kệ nào trước?'),
    'mucTieu': [{'loai': 'diemToiThieu', 'diem': 2}],
    'sao': [
        {'moTa': 'Được ít nhất 2 điểm'},
        {'moTa': 'Ít nhất 6 điểm và về nhà trước khi hết giờ', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 6}, {'loai': 'dungTrongVung', 'vung': 'nha'}]},
        {'moTa': 'Ít nhất 11 điểm, về nhà, dùng khối riêng',
         'dieuKien': [{'loai': 'diemToiThieu', 'diem': 11}, {'loai': 'dungTrongVung', 'vung': 'nha'}, khoi(KHOI_RIENG, 'khối riêng tự tạo', 'your own block')]},
    ],
    'goiY': [
        'Lấy một kiện trước: giơ lồng, đi tới (khoảng cách trừ 17 cm), hạ lồng, lùi về đúng chừng đó, giơ lồng. Xem mất bao nhiêu giây.',
        {'noiDung': 'Tạo khối riêng **lấy (xa)** gồm bốn lệnh: đi tới xa, hạ lồng, lùi xa, giơ lồng. Đổi hàng: quay trái 90, đi 45, quay phải 90.', 'moSauLanThu': 1},
        {'noiDung': ('Lập bảng: kiện nào, bao nhiêu giây, bao nhiêu điểm mỗi giây. Kiện **nâu** có tỉ số thấp nhất. Bỏ nó, đi thẳng từ hàng thứ hai lên hàng thứ tư (90 cm). '
                     'Tốc độ 80 % là đủ giờ. Về nhà bằng cách quay trái 90, lùi 135, quay phải 90.'), 'moSauLanThu': 2},
    ],
})


def di_hang(tu, den):
    """Đang ở cột dọc, mũi quay sang phải: đổi từ hàng y = tu sang hàng y = den"""
    return [] if tu == den else [['trai', 90], ['di' if den > tu else 'lui', abs(den - tu)], ['phai', 90]]


ct, y = [['dongCoToi', 'C', 100, 80], ['toc', 80]], Y_NHA19
for yk, x, d in [k for k in HANG19 if k[2] > 1]:        # bỏ kiện 1 điểm: không đủ giờ
    ct += di_hang(y, yk) + [['goi', 'lấy', x - X_COT19 - 17]]
    y = yk
ct += di_hang(y, Y_NHA19) + [['dinhNghia', 'lấy', [['di', BIEN('xa')], ['dongCoToi', 'C', 100, 0], ['lui', BIEN('xa')], ['dongCoToi', 'C', 100, 80]], ['xa']]]
luu('code-mau', '19-ban-gom-hang', {
    'bai': CHANG + '/19-ban-gom-hang', 'tenXe': 'Xe gom hàng có lồng trên cánh tay',
    'giaiThichXe': 'Cánh tay ở mũi mang lồng, động cơ cổng C nâng hạ. Hạ lồng trùm lên kiện hàng rồi lùi thì kiện hàng bị kéo theo.',
    'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [GYRO], 'co': {'loai': 'tay', 'doan': 1, 'dau': 'long', 'mau': True}, 'son': {'khung': '#ef6c00'}},
    'chuongTrinh': ct, 'giaiThichCode': 'Khối "lấy" đi tới kiện hàng, hạ lồng, kéo về cột xe chạy rồi giơ lồng. Chương trình lấy kiện 2, 4 và 5 điểm, bỏ kiện 1 điểm vì tốn giờ mà ít điểm, rồi lùi về nhà.', 'sao': 3,
})
print('Đã sinh 4 bài đợt 4')
