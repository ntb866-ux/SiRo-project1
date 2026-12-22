# Sinh 12 bài lấy ý tưởng từ các challenge trong giáo trình robot của CMU Robotics Academy (EV3, V5, SPIKE, LEGO CS & AI,
# Arduino, Jetson). Chỉ giữ tinh thần: đề, sân, số đo, cốt truyện và luật chấm tự viết.
# Chạy: python3 scripts/san/tao-12-bai-cmu.py   (cần Pillow, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/12-bai-cmu.json.
# Mô hình: Quaternius Cute Monsters (CC0), Kenney Nature Kit và Car Kit (CC0), có sẵn trong public/models.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k)
Ve, vung, hop, mo_hinh, san_phang, luu_bai, goi_y = k.Ve, k.vung, k.hop, k.mo_hinh, k.san_phang, k.luu_bai, k.goi_y
tam, tron, net, chu, khoi_toi_da, xe_gon = k.tam, k.tron, k.net, k.chu, k.khoi_toi_da, k.xe_gon
CAN_LAP, SA_MUI, XE_GYRO, XE_GON = k.CAN_LAP, k.SA_MUI, k.XE_GYRO, k.XE_GON
THAM_HIEM = '11-nhiem-vu-tham-hiem/'
CAN_KHOI_RIENG = {'loai': 'dungKhoi', 'khoi': ['procedures_callnoreturn'], 'tenKhoi': 'tự tạo', 'tenKhoiEn': 'your own block'}
KHONG_CHAM = {'loai': 'khongChamTuong'}


def can(khoi, ten, ten_en):
    return {'loai': 'dungKhoi', 'khoi': khoi, 'tenKhoi': ten, 'tenKhoiEn': ten_en}


def huong(goc, cm, x=0, y=0):
    """Điểm cách (x, y) một đoạn cm theo hướng goc."""
    return round(x + cm * math.sin(math.radians(goc)), 1), round(y + cm * math.cos(math.radians(goc)), 1)


# ---------- 1. Mời bánh từng bạn: chia đều một vòng ----------
def moi_banh():
    san = 'san-choi-tron'
    v = Ve(150, 150, (190, 222, 172))
    tron(v, 0, 0, 62, (247, 233, 200))
    tron(v, 0, 0, 24, (255, 249, 230))
    BAN = [('Panda', 'gấu trúc', 'the panda'), ('Chicken', 'gà', 'the chicken'), ('Pig', 'heo', 'the pig'), ('Penguin', 'cánh cụt', 'the penguin'), ('Deer', 'nai', 'the deer')]
    vat = []
    for i, (tep, ten, en) in enumerate(BAN):
        g = 72 * (i + 1)
        x, y = huong(g, 50)
        tron(v, x, y, 10, (255, 205, 178))
        net(v, [huong(g, 20), huong(g, 38)], (226, 190, 140), 1)
        vat.append(dict(mo_hinh('Quaternius - Cute Monsters/%s.glb' % tep, x, y, 13, 8, g + 180, False, 'Idle'), ten=ten, tenEn=en, tuSang=1))
    san_phang(san, 'Sân chơi tròn', 'Năm chỗ ngồi chia đều quanh một vòng tròn bán kính 50 cm, sân 150 cm × 150 cm có tường. Gốc tọa độ (0, 0) ở tâm vòng.', v.im, 0.2)
    luu_bai('01-di-chuyen/09-moi-banh-tung-ban', san, {
        'tieuDe': 'Mời bánh từng bạn', 'tieuDeEn': 'Snack time for every friend', 'thuTu': 45,
        'soDo': ['quayThan'],
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': {'giua': vung(0, 0, 30, ten='giữa vòng tròn', tenEn='middle of the circle', an=True)},
        'deBai': 'Giờ ăn nhẹ! **Năm bạn** ngồi thành vòng tròn, **cách đều nhau**. Robot đứng giữa vòng, đang nhìn về phía bạn **nai**.\n\n'
                 'Hãy cho robot **quay phải** lần lượt tới từng bạn: gấu trúc, gà, heo, cánh cụt, rồi nai. Nhìn đúng bạn nào thì kêu **bíp** và đứng yên **1 giây** cho bạn đó lấy bánh. Robot chỉ quay tại chỗ, không đi đâu cả.\n\n'
                 'Trước khi lập trình, hãy tính: giữa hai bạn ngồi cạnh nhau là **bao nhiêu độ**?',
        'nguyenLi': 'Quay hết một vòng là **360°**. Năm bạn ngồi cách đều chia vòng đó thành năm góc bằng nhau, mỗi **góc ở tâm** là 360° : 5 = **72°**. Góc này không phụ thuộc vòng tròn to hay nhỏ: ngồi gần hay ngồi xa, robot vẫn quay 72°.\n\n'
                    'Hai bánh quay ngược chiều nhau cùng tốc độ thì điểm giữa hai bánh đứng yên, nên robot xoay tại chỗ. Con quay (gyro) đo **vận tốc góc** rất nhiều lần mỗi giây và cộng dồn lại thành góc đã quay.\n\n'
                    'Sai số cũng cộng dồn. Mỗi lần quay thiếu 2° thì sau năm lần đã thiếu 10°. Vì vậy bạn cuối cùng là bạn cho biết robot quay chuẩn tới đâu.\n\n'
                    'Nói với học sinh: cắt cái bánh sinh nhật tròn cho năm bạn, miếng nào cũng bằng nhau. Mỗi lần quay, robot đi qua đúng một miếng bánh.',
        'mucTieu': [{'loai': 'nhinTungVat', 'vatThe': [0, 1, 2, 3, 4], 'saiSo': 14, 'giay': 0.5, 'maxLech': 15, 'moTa': 'Quay mặt mời đủ năm bạn theo thứ tự'}],
        'sao': [
            {'moTa': 'Mời đủ năm bạn'},
            {'moTa': 'Nhìn thẳng từng bạn, lệch không quá 6°, đủ 1 giây', 'dieuKien': [{'loai': 'nhinTungVat', 'vatThe': [0, 1, 2, 3, 4], 'saiSo': 6, 'giay': 0.9}]},
            {'moTa': 'Dùng vòng lặp, tối đa 4 khối', 'dieuKien': [CAN_LAP, khoi_toi_da(4)]},
        ],
        'goiY': goi_y('Robot nhìn hết một vòng là bao nhiêu độ? Vòng đó chia cho mấy bạn?',
                      '360 : 5 = **72**. Với một bạn, robot làm ba việc: quay, kêu bíp, đợi. Với bạn kế tiếp có gì khác không?',
                      '**Lặp lại 5 lần** { quay phải 72, bíp, chờ 1 giây }.'),
        'thoiGianToiDa': 60,
    }, dict(XE_GON, xe=xe_gon('#ef6c00'), chuongTrinh=[['lap', 5, [['phai', 72], ['bip'], ['nghi', 1]]]],
            giaiThichCode='Năm bạn cách đều nên lần nào cũng quay 360 : 5 = 72°. Ba việc quay, bíp, đợi lặp lại y hệt cho từng bạn.', sao=3))


# ---------- 2. Len rừng gạt ổ sâu: cung tròn bằng hai bánh khác tốc độ ----------
def len_rung():
    san = 'rung-len-loi'
    R, YC = 25, [-75, -25, 25, 75]
    v = Ve(140, 250, (134, 176, 110))
    for i in range(-7, 7):
        if i % 2:
            v.hop(i * 10 + 5, 0, 10, 250, (128, 169, 104))
    diem = []
    for i, y in enumerate(YC):
        ben = -1 if i % 2 == 0 else 1
        diem += [(ben * R * math.sin(math.radians(g)), y - R * math.cos(math.radians(g))) for g in range(0, 181, 5)]
    net(v, diem, (222, 205, 170), 13)
    for i, y in enumerate(YC):
        ben = -1 if i % 2 == 0 else 1
        net(v, [(0, y), (ben * (R - 7), y)], (120, 70, 40), 0.7)
        chu(v, ben * 11, y + 4, 'R = 25', (90, 50, 25), 3.2)
    san_phang(san, 'Khu rừng len lối', 'Bốn cây thẳng hàng, cách nhau 50 cm, lối mòn uốn quanh từng cây theo nửa đường tròn bán kính 25 cm. Sân 140 cm × 250 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    o, vg, vp = [], {}, []
    for i, y in enumerate(YC):
        x = -R if i % 2 == 0 else R
        o.append({'type': 'cylinder', 'position': [x, y, 1], 'size': [2, 6], 'color': '#7C2D12', 'physicsOptions': False, 'castShadows': False, 'receiveShadows': False,
                  'ten': 'ổ sâu %d' % (i + 1), 'tenEn': 'nest %d' % (i + 1)})
        vg['o%d' % (i + 1)] = vung(x, y, 14, ten='ổ sâu %d' % (i + 1), tenEn='nest %d' % (i + 1), an=True)
        vp.append({'vung': 'o%d' % (i + 1), 'vatThe': i})
    vg['cua'] = vung(0, 100, 26, 24, ten='bìa rừng (ô xanh)', tenEn='forest edge (green)', mau='xanh')
    cay = [hop(0, y, 5, 5, 14, '#6D4C41') for y in YC] + [mo_hinh('Kenny.nl - Nature/tree_default.glb', 0, y, 25, 15, 40 * i, False) for i, y in enumerate(YC)]
    luu_bai('03-hieu-chinh/09-len-rung-gat-o-sau', san, {
        'tieuDe': 'Len rừng gạt ổ sâu', 'tieuDeEn': 'Weave through the forest', 'thuTu': 610,
        'soDo': ['vongTrai', 'vongPhai', 'quayThan'],
        'viTriBatDau': {'x': 0, 'y': -100, 'goc': 270}, 'vatThe': o + cay, 'vung': vg, 'vatPham': vp,
        'deBai': 'Bốn cây trong rừng, mỗi cây có một **ổ sâu** (cục nâu) nằm bên cạnh. Robot phải len lỏi giữa các cây theo lối mòn, **cán qua cả bốn ổ sâu** từ dưới lên rồi dừng ở **bìa rừng** (ô xanh). Nhớ đừng đụng vào cây.\n\n'
                 'Quanh mỗi cây, lối mòn là **nửa đường tròn bán kính 25 cm**: cây thứ nhất vòng bên trái, cây thứ hai vòng bên phải, rồi lại trái, rồi lại phải.\n\n'
                 'Bánh xe lăn một vòng được **20 cm**. Hai bánh cách nhau **11,4 cm**. Hãy tính: đi hết nửa đường tròn, bánh **phía ngoài** lăn mấy vòng, bánh **phía trong** lăn mấy vòng? Rồi dùng khối **quay bánh trái … bánh phải … vòng**.',
        'nguyenLi': 'Khi xe vòng quanh một tâm, hai bánh vẽ hai nửa đường tròn **đồng tâm** nhưng khác bán kính. Điểm giữa hai bánh cách cây 25 cm, nên bánh ngoài cách cây 25 + 5,7 = **30,7 cm**, bánh trong cách 25 − 5,7 = **19,3 cm**.\n\n'
                    'Nửa chu vi là π·r. Bánh ngoài đi 3,14 × 30,7 ≈ 96,4 cm, tức 96,4 : 20 ≈ **4,8 vòng**. Bánh trong đi 3,14 × 19,3 ≈ 60,6 cm, tức khoảng **3,0 vòng**. Hai bánh phải đi hết quãng của mình **trong cùng một thời gian**, nên bánh ngoài quay nhanh hơn.\n\n'
                    'Xe ô tô thật cũng vậy: lúc vào cua, bánh ngoài phải lăn nhiều hơn bánh trong. Bộ **vi sai** giữa hai bánh cho phép chúng quay khác tốc độ, nếu không thì lốp sẽ bị kéo lê.\n\n'
                    'Nói với học sinh: hai bạn nắm tay nhau đi vòng quanh cột cờ. Bạn ở ngoài phải bước nhiều hơn, bạn ở trong bước ít hơn, mà cả hai vẫn đi ngang hàng nhau.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['o1', 'o2', 'o3', 'o4'], 'theoThuTu': True, 'moTa': 'Cán qua bốn ổ sâu theo thứ tự'},
                    {'loai': 'dungTrongVung', 'vung': 'cua', 'moTa': 'Dừng ở bìa rừng'}],
        'sao': [
            {'moTa': 'Gạt hết bốn ổ sâu, ra tới bìa rừng'},
            {'moTa': 'Không đụng cây nào', 'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không đụng cây hay tường'}]},
            {'moTa': 'Đi bằng cung tròn, dùng vòng lặp, tối đa 3 khối', 'dieuKien': [CAN_LAP, khoi_toi_da(3)]},
        ],
        'goiY': goi_y('Vòng bên trái cây thứ nhất, bánh nào ở phía ngoài? Bánh đó đi quãng đường dài hơn hay ngắn hơn?',
                      'Nửa đường tròn dài 3,14 × bán kính. Bánh ngoài: 3,14 × 30,7 : 20. Bánh trong: 3,14 × 19,3 : 20.',
                      'Lặp lại 2 lần { quay bánh trái **4,82** bánh phải **3,03** vòng; quay bánh trái **3,03** bánh phải **4,82** vòng }.'),
        'thoiGianToiDa': 90,
    }, dict(XE_GON, xe=xe_gon('#33691e'),
            chuongTrinh=[['lap', 2, [['quayBanh', 4.82, 3.03, 'VONG'], ['quayBanh', 3.03, 4.82, 'VONG']]]],
            giaiThichCode='Khối thứ nhất vòng bên trái một cây: bánh trái ở ngoài nên lăn 4,82 vòng, bánh phải 3,03 vòng. Khối thứ hai đổi vai hai bánh để vòng bên phải cây kế tiếp. Bốn cây là hai lần lặp.',
            sao=3))


# ---------- 3. Vườn cây có vật cản: đi từng bước, thấy vật thì vòng ----------
def vuon_vat_can():
    DAI, NGANG = 140, 50
    x, y, g, moc = -80, -58, 0, []
    for cm, quay in ((DAI, 90), (NGANG, 90), (DAI, -150), (DAI, 90), (NGANG, 90), (DAI, 0)):
        moc.append((x, y, g))
        x, y = x + cm * math.sin(math.radians(g)), y + cm * math.cos(math.radians(g))
        g += quay
    loi = [moc[0], moc[2], moc[3], moc[5]]              # bốn lối dọc hàng cây: điểm đầu và hướng
    cuoi = [huong(h, DAI, a, b) for a, b, h in loi]
    HANG = [((-55, 12), 0), None]
    tam2 = huong(30, 70, *loi[2][:2])
    HANG[1] = ((tam2[0] + 25 * math.cos(math.radians(30)), tam2[1] - 25 * math.sin(math.radians(30))), 30)
    cay = [mo_hinh('Kenny.nl - Nature/tree_fat.glb', *huong(h, t, *c), 17.2, 15, (37 * n) % 90 if h == 0 else 30)
           for c, h in HANG for n, t in enumerate((-48, -24, 0, 24, 48))]
    MAU = ['#C2410C', '#7C3AED', '#0369A1', '#B91C1C']

    def ban(*ds):
        """ds: (lối thứ mấy, cách đầu lối bao nhiêu cm)"""
        vat = []
        for i, (l, t) in enumerate(ds):
            a, b, h = loi[l - 1]
            vat.append(dict(hop(*huong(h, t, a, b), 10, 8, 12, MAU[i]), rotationMode='degrees', rotation=[0, h % 90, 0]))
        return {'vatThe': vat}
    vg = {'tram%d' % (i + 1): vung(*c, 18, ten='cuối lối %d' % (i + 1), tenEn='end of lane %d' % (i + 1), mau='vang') for i, c in enumerate(cuoi[:3])}
    vg['kho'] = vung(*cuoi[3], 22, ten='nhà kho (ô xanh)', tenEn='barn (green)', mau='xanh')
    vg['giua2'] = vung(*huong(30, 70, *loi[2][:2]), 70, 60, ten='lối 3', tenEn='lane 3', an=True)
    ne = [['trai', 90], ['di', 20], ['phai', 90], ['di', 60], ['phai', 90], ['di', 20], ['trai', 90], ['tangBien', 'bước', 3]]
    luu_bai('03-cam-bien-cham-khoang-cach/53-vuon-cay-co-vat-can', 'vuon-cay-hang-xien', {
        'tieuDe': 'Vườn cây có vật cản', 'tieuDeEn': 'The orchard with obstacles', 'thuTu': 620,
        'soDo': ['khoangCach', 'quayThan'], 'hienTiaDo': True,
        'viTriBatDau': {'x': -80, 'y': -58, 'goc': 0}, 'vatThe': cay, 'vung': vg,
        'bienThe': [ban((1, 70), (3, 80)), ban((2, 75), (4, 70)), ban((1, 95), (2, 55), (4, 90)), ban((2, 55), (3, 95)), ban((1, 60), (3, 75), (4, 60))],
        'deBai': 'Bạn đã biết đường đi quanh hai hàng cây: lối dọc dài **140 cm**, lối vòng đầu hàng **50 cm**, giữa hai hàng quay trái **150°**. Hôm nay có người để quên **thùng hàng** trên lối đi, **mỗi lượt ở một chỗ khác**, có lối bị chặn, có lối không.\n\n'
                 'Hãy đi hết bốn lối, tới ba **ô vàng** ở cuối các lối 1, 2, 3 theo thứ tự rồi dừng ở **nhà kho** (ô xanh). Gặp thùng thì **vòng tránh**: phía ngoài, xa hàng cây, lúc nào cũng trống. Mỗi lối có nhiều nhất một thùng.\n\n'
                 'Gợi ý cách nghĩ: đừng đi một mạch 140 cm. Chia mỗi lối thành **7 bước, mỗi bước 20 cm**, và trước mỗi bước thì nhìn trước.',
        'nguyenLi': 'Khối "đi tới 140" là lệnh **vòng hở**: robot nhắm mắt đi cho hết quãng, không nhìn gì. Chia thành bảy bước 20 cm và đo khoảng cách trước mỗi bước thì robot có **phản hồi** từ môi trường, gọi là điều khiển **vòng kín**. Bước càng ngắn, robot phản ứng càng kịp, nhưng đi càng chậm.\n\n'
                    'Chọn ngưỡng phải tính tới bước đi. Mỗi bước dài 20 cm mà chỉ thấy vật ở 15 cm thì đã muộn: bước trước đó còn chưa thấy, bước này đã đâm vào. Ngưỡng phải **lớn hơn một bước**, nên chọn 25 cm.\n\n'
                    'Đường vòng tránh là ba cạnh hình chữ nhật: ra ngoài 20, đi song song 60, trở vào 20. Hai đoạn 20 ngược hướng nhau nên **triệt tiêu**, độ dời còn lại đúng 60 cm dọc lối đi, bằng **3 bước**. Nhờ cộng 3 vào biến đếm, robot vẫn biết mình đang ở đâu.\n\n'
                    'Nói với học sinh: bạn đi trên vỉa hè, đếm 7 ô gạch thì tới cổng trường. Giữa đường có xe đậu, bạn bước xuống lòng đường, đi qua 3 ô rồi bước lên. Bạn vẫn đếm tiếp từ ô đó, không đếm lại từ đầu.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['tram1', 'tram2', 'tram3'], 'theoThuTu': True, 'moTa': 'Tới cuối lối 1, 2, 3 theo thứ tự'},
                    {'loai': 'dungTrongVung', 'vung': 'kho', 'moTa': 'Dừng ở nhà kho'}],
        'sao': [
            {'moTa': 'Đi hết bốn lối rồi về nhà kho'},
            {'moTa': 'Không đụng thùng hay cây nào', 'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không đụng thùng, cây hay tường'}]},
            {'moTa': 'Gom việc đi dọc một lối thành khối tự tạo, tối đa 21 khối', 'dieuKien': [CAN_KHOI_RIENG, khoi_toi_da(21)]},
        ],
        'goiY': goi_y('Làm cho một lối trước. Robot cần nhớ con số nào để biết đã tới cuối lối, kể cả khi vừa vòng tránh?',
                      'Biến **bước** bắt đầu từ 0. **Lặp lại đến khi** bước > 6 { **nếu** khoảng cách < 25 thì vòng tránh, **không thì** đi tới 20 và tăng bước thêm 1 }.',
                      'Vòng tránh: trái 90, đi 20, phải 90, đi 60, phải 90, đi 20, trái 90. Đoạn 60 cm bằng mấy bước? Tăng biến **bước** thêm chừng đó.',
                      'Gom phần trên thành khối **đi dọc lối**. Chương trình chính: **lặp lại 2 lần** { đi dọc lối, phải 90, đi 50, phải 90, đi dọc lối, trái 150 }.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe vườn cây có siêu âm',
        'giaiThichXe': 'Siêu âm ở mũi nhìn dọc lối đi để thấy thùng hàng. Con quay giữ cho mỗi lần quay đúng 90°, vì đường vòng tránh có bốn lần quay.',
        'xe': {'sa': [dict(SA_MUI, loai='sieuAm')], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#558b2f'}},
        'chuongTrinh': [['lap', 2, [['goi', 'đi dọc lối'], ['phai', 90], ['di', NGANG], ['phai', 90], ['goi', 'đi dọc lối'], ['trai', 150]]],
                        ['dinhNghia', 'đi dọc lối', [['datBien', 'bước', 0], ['lapDen', ['>', ['bien', 'bước'], 6], [['neu', ['<', ['kc'], 25], ne, [['di', 20], ['tangBien', 'bước', 1]]]]]]]],
        'giaiThichCode': 'Khối "đi dọc lối" đi bảy bước 20 cm. Trước mỗi bước nó đo khoảng cách. Thấy thùng gần hơn 25 cm thì đi vòng ba cạnh hình chữ nhật và tính là 3 bước. Chương trình chính là đường đi quanh hai hàng cây như bài trước.',
        'sao': 3,
    }, anh='san/vuon-cay-hang-xien/thumb-vat-can.png')


# ---------- 4. Đi tuần quanh kho ----------
def di_tuan():
    san = 'kho-hang-dem'
    C = 45
    v = Ve(230, 230, (203, 209, 218))
    v.luoi(23, (194, 200, 210))
    net(v, [(-C, -C), (-C, C), (C, C), (C, -C), (-C, -C), (-C, 0)], (250, 226, 150), 14)
    for a, b in ((-C, -C), (-C, C), (C, C), (C, -C)):
        tron(v, a, b, 7, (250, 226, 150))
    san_phang(san, 'Kho hàng ban đêm', 'Một nhà kho vuông giữa sân, đường tuần tra vuông cạnh 90 cm bao quanh. Sân 230 cm × 230 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    kho = [hop(0, 0, 52, 52, 14, '#CBD5E1'), hop(0, 0, 56, 56, 3, '#475569', False, z0=14), hop(0, 0, 30, 30, 5, '#64748B', False, z0=17), hop(0, -26.2, 16, 1, 10, '#334155', False)]
    CANH = [(-C, -C, 0), (-C, C, 90), (C, C, 180), (C, -C, 270)]

    def ban(canh, t, den=None):
        """Vật lạ ở cạnh thứ mấy, cách đầu cạnh t cm. den: giây vật mới được đẩy ra (lúc đó xe đã đi qua chỗ này rồi)."""
        a, b, h = CANH[canh - 1]
        x, y = huong(h, t, a, b)
        kq = {'vatThe': [hop(x, y, 14, 14, 13, '#DC2626')]}
        x2, y2 = huong(h, t - 37, a, b)
        kq['vung'] = {'truocVat': dict(zip(('x', 'y'), (x2, y2)))}
        if den:
            xa = huong(h - 90, 62, x, y)
            kq['chuyenDong'] = [{'vatThe': len(kho), 'diem': [[0, *xa, 0], [den, *xa, 0], [den + 4, x, y, 0]]}]
        return kq
    luu_bai('03-cam-bien-cham-khoang-cach/54-di-tuan-quanh-kho', san, {
        'tieuDe': 'Đi tuần quanh kho', 'tieuDeEn': 'Night patrol around the warehouse', 'thuTu': 610,
        'soDo': ['khoangCach', 'quangDuong'], 'hienTiaDo': True,
        'viTriBatDau': {'x': -C, 'y': -C, 'goc': 0}, 'vatThe': kho,
        'vung': {'truocVat': vung(0, 0, 26, ten='chỗ ngay trước vật lạ', tenEn='spot right before the object', an=True)},
        'bienThe': [ban(2, 55), ban(3, 62), ban(4, 50), ban(1, 60, 24), ban(2, 62, 32)],
        'deBai': 'Robot làm **bảo vệ ban đêm**. Nó đi vòng quanh nhà kho theo đường vàng, một hình vuông cạnh **90 cm**, hết vòng này tới vòng khác.\n\n'
                 'Bất cứ lúc nào, một **thùng đỏ** lạ có thể xuất hiện trên đường tuần tra. Có khi nó nằm sẵn, có khi robot đi hết một vòng rồi nó mới hiện ra. Thấy thùng ở gần phía trước thì robot **dừng ngay**, không được đụng vào.\n\n'
                 'Bạn không biết trước robot sẽ đi bao nhiêu vòng. Vậy vòng lặp phải dừng nhờ **điều gì**?',
        'nguyenLi': 'Có ba kiểu lặp. **Lặp n lần** dùng khi biết trước số lần. **Lặp mãi** dùng khi không bao giờ dừng. **Lặp đến khi** dùng khi biết **dấu hiệu dừng** mà không biết lúc nào nó tới. Bảo vệ đi tuần là kiểu thứ ba.\n\n'
                    'Dấu hiệu phải được hỏi thường xuyên. Nếu trong vòng lặp là "đi 90 rồi quay", robot chỉ nhìn đường **một lần mỗi cạnh** và sẽ húc vào thùng ở giữa cạnh. Chia cạnh thành sáu bước **15 cm** thì mỗi cạnh nó nhìn sáu lần. Trong kĩ thuật, việc hỏi cảm biến đều đặn gọi là **lấy mẫu**, và phải lấy mẫu nhanh hơn sự việc xảy ra.\n\n'
                    'Siêu âm đo thời gian tiếng vang đi về. Vật cách 25 cm thì âm đi 50 cm, mất 0,5 : 340 ≈ 1,5 phần nghìn giây. So với một bước đi gần một giây thì coi như tức thì.\n\n'
                    'Nói với học sinh: bạn chơi nhạc và ghế, đi vòng quanh ghế không biết bao nhiêu vòng. Bạn vừa đi vừa lắng nghe. Nhạc tắt là dừng, chứ không đợi đi hết vòng.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'truocVat', 'moTa': 'Dừng ngay trước thùng đỏ'},
                    {'loai': 'khongChamTuong', 'moTa': 'Không đụng thùng, nhà kho hay tường'}],
        'sao': [
            {'moTa': 'Phát hiện thùng lạ và dừng ngay trước nó'},
            {'moTa': 'Mũi xe còn cách thùng từ 6 đến 27 cm', 'dieuKien': [{'loai': 'khoangCachCuoi', 'tu': 6, 'den': 27}]},
            {'moTa': 'Dùng "lặp lại đến khi", tối đa 7 khối', 'dieuKien': [can('controls_whileUntil', 'lặp lại đến khi', 'repeat until'), khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Nếu robot đi một mạch 90 cm, lúc nó đang ở giữa cạnh thì ai canh chừng phía trước?',
                      'Đi từng bước 15 cm. Dùng biến **bước** để đếm. Đủ **6** bước là tới góc: quay phải 90 và đếm lại từ 0.',
                      '**Lặp lại đến khi** khoảng cách < 25 { **nếu** bước = 6 thì { quay phải 90, đặt bước = 0 }, đi tới 15, tăng bước thêm 1 }. Nhớ đặt bước = 0 trước vòng lặp.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe tuần tra có siêu âm',
        'giaiThichXe': 'Siêu âm ở mũi canh phía trước. Con quay giữ đường tuần tra vuông vức qua nhiều vòng.',
        'xe': {'sa': [dict(SA_MUI, loai='sieuAm')], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#263238'}},
        'chuongTrinh': [['datBien', 'bước', 0],
                        ['lapDen', ['<', ['kc'], 25], [['neu', ['=', ['bien', 'bước'], 6], [['phai', 90], ['datBien', 'bước', 0]]], ['di', 15], ['tangBien', 'bước', 1]]]],
        'giaiThichCode': 'Mỗi lần lặp đi một bước 15 cm. Đủ sáu bước là hết cạnh 90 cm thì quay phải và đếm lại. Trước mỗi bước, vòng lặp hỏi siêu âm một lần, thấy vật gần hơn 25 cm thì thoát ra và xe đứng yên.',
        'sao': 3,
    })


# ---------- 5. Tay dò công tắc trên cao ----------
def cong_tac_tren_cao():
    san = 'nha-may-den'
    v = Ve(150, 210, (214, 219, 226))
    v.luoi(15, (204, 210, 218))
    v.hop(-20, 0, 24, 210, (190, 199, 211))
    YT = [-35, 10, 55]
    for y in YT:
        v.hop(8, y, 30, 24, (250, 232, 180))
    X, XH = -20, -2             # làn xe chạy, tim hộp đèn (đầu tay với tới khi xe quay phải)
    san_phang(san, 'Nhà máy đèn', 'Hành lang chạy dọc, bên phải có ba hộp đèn treo trên giá, cách nhau 45 cm. Sân 150 cm × 210 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    def ban(*cao):
        vat = [hop(XH, y, 9, 14, 3, '#475569', z0=c, ten='hộp đèn %d' % (i + 1), tenEn='light box %d' % (i + 1)) for i, (y, c) in enumerate(zip(YT, cao))]
        for y, c in zip(YT, cao):
            vat += [hop(22, y, 5, 14, c + 3, '#94A3B8'), hop((XH + 22) / 2 + 2, y, 20 + 2 - 4.5, 3, 2, '#94A3B8', z0=c + 1)]
        return {'vatThe': vat}
    luu_bai(THAM_HIEM + '12-tay-do-cong-tac-tren-cao', san, {
        'tieuDe': 'Tay dò công tắc trên cao', 'tieuDeEn': 'Feel for the switch above', 'thuTu': 700,
        'cheDo': 'nang-cao',
        'viTriBatDau': {'x': X, 'y': -80, 'goc': 0},
        'vung': {'cuoi': vung(X, 55, 24, 24, ten='trước hộp đèn thứ ba', tenEn='in front of the third box', an=True)},
        'bienThe': [ban(8, 10.5, 9), ban(10.5, 8, 11), ban(9, 11, 8.5), ban(11, 9.5, 10)],
        'deBai': 'Nhà máy có **ba hộp đèn** treo bên phải hành lang, cách nhau **45 cm**. Hộp đầu tiên cách xe **45 cm**. Muốn bật đèn thì đẩy tay từ dưới lên **chạm đáy hộp**.\n\n'
                 'Mỗi lượt, các hộp treo **cao thấp khác nhau** nên không thể ghi sẵn góc nâng tay. May là đầu cánh tay có một **công tắc chạm**: nó bị nhấn đúng lúc tay đụng hộp.\n\n'
                 'Với mỗi hộp: chạy tới ngang hộp, **quay phải 90**, nâng tay từ từ (động cơ **C**, 30 %) **đến khi công tắc bị nhấn** thì dừng tay, hạ tay về **0 độ**, rồi quay trái 90 để đi tiếp.',
        'nguyenLi': 'Lệnh "nâng tay tới 40 độ" là làm theo **số nhớ sẵn**. Hộp thấp hơn thì tay đẩy cong giá, hộp cao hơn thì tay chưa tới. Lệnh "nâng **đến khi** công tắc bị nhấn" là làm theo **phản hồi**: tay tự tìm ra độ cao, dù hộp treo ở đâu.\n\n'
                    'Bên trong công tắc hành trình là hai lá kim loại. Bình thường chúng hở nhau, mạch **hở**, không có dòng điện. Con lăn bị đẩy vào thì hai lá chạm nhau, mạch **kín**, bộ điều khiển đọc được tín hiệu "đang bị nhấn".\n\n'
                    'Đầu tay chuyển động trên **cung tròn** quanh khớp vai. Tay dài 7 cm nâng góc α thì đầu tay lên cao thêm 7 × sin α. Lúc α nhỏ, tay nâng thêm vài độ là lên cao thấy rõ. Lúc gần thẳng đứng, nâng thêm nhiều độ mà hầu như không cao hơn.\n\n'
                    'Vì sao phải nâng chậm? Từ lúc công tắc đóng tới lúc động cơ dừng có một khoảng trễ. Quay càng nhanh thì trong khoảng đó tay ép vào hộp càng mạnh. Thang máy, máy in 3D, cửa cuốn đều dùng công tắc hành trình để biết đã chạm mốc.\n\n'
                    'Nói với học sinh: bạn vào phòng tối, giơ tay sờ dọc tường tìm công tắc đèn. Bạn không biết nó cao bao nhiêu, nhưng đụng tới là biết ngay.',
        'mucTieu': [{'loai': 'batDenBangTay', 'vatThe': [0, 1, 2], 'moTa': 'Bật sáng đủ ba hộp đèn'}],
        'sao': [
            {'moTa': 'Bật sáng ba hộp đèn'},
            {'moTa': 'Công tắc bị nhấn thì tay dừng ngay, xe không đụng giá đèn', 'dieuKien': [{'loai': 'khongEpCongTac', 'giay': 0.6}, KHONG_CHAM]},
            {'moTa': 'Dùng vòng lặp, tối đa 8 khối', 'dieuKien': [CAN_LAP, khoi_toi_da(8)]},
        ],
        'goiY': goi_y('Khối "quay động cơ tới góc" cần biết trước góc. Ở đây có biết không? Khối nào cho động cơ chạy mãi rồi bạn tự ra lệnh dừng?',
                      '**Chạy động cơ C ở 30 %**, **chờ đến khi** cảm biến chạm đang bị nhấn, **dừng động cơ C**. Rồi quay động cơ C tới góc 0.',
                      '**Lặp lại 3 lần** { đi tới 45; quay phải 90; chạy động cơ C 30 %; chờ đến khi bị nhấn; dừng động cơ C; động cơ C tới 0; quay trái 90 }.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe có công tắc ở đầu cánh tay',
        'giaiThichXe': 'Cánh tay một đoạn ở mũi, động cơ cổng C nâng hạ. Đầu tay bắt công tắc hành trình, con lăn nhô lên trên nên bị nhấn khi tay đụng vật từ dưới lên. Con quay giữ cho xe quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'tay', 'doan': 1, 'dau': 'congTac'}, 'son': {'khung': '#fbc02d'}},
        'chuongTrinh': [['lap', 3, [['di', 45], ['phai', 90], ['dongCo', 'C', 30], ['cho', ['cham']], ['dungDongCo', 'C'], ['dongCoToi', 'C', 50, 0], ['trai', 90]]]],
        'giaiThichCode': 'Ba hộp cách đều nên lặp ba lần. Phần hay nhất là ba khối giữa: cho tay chạy lên, đợi công tắc bị nhấn, dừng tay. Tay dừng ở góc nào là do hộp treo cao hay thấp, chương trình không cần biết.',
        'sao': 3,
    })


# ---------- 6. Tập thể dục qua gương ----------
def tap_the_duc():
    san = 'phong-tap-guong'
    v = Ve(150, 170, (233, 226, 240))
    for i in range(-7, 8):
        v.hop(i * 10, 0, 0.5, 170, (222, 213, 232))
    v.hop(0, 20, 150, 2.5, (150, 200, 225))
    v.hop(0, 20, 150, 0.8, (235, 250, 255))
    tron(v, 0, -20, 20, (210, 198, 224))
    tron(v, 0, 60, 20, (210, 198, 224))
    chu(v, 52, 26, 'GƯƠNG', (90, 140, 170), 4)
    san_phang(san, 'Phòng tập có gương', 'Hai thảm tròn đối xứng nhau qua một vạch gương. Robot đứng thảm dưới, huấn luyện viên đứng thảm trên. Sân 150 cm × 170 cm có tường.', v.im, 0.2)
    mot = [[45, 60], [45, 0], [315, 60], [315, 0], [0, 0]]
    luu_bai(THAM_HIEM + '13-tap-the-duc-qua-guong', san, {
        'tieuDe': 'Tập thể dục qua gương', 'tieuDeEn': 'Mirror workout', 'thuTu': 710,
        'cheDo': 'nang-cao', 'soDo': ['quayThan'],
        'viTriBatDau': {'x': 0, 'y': -20, 'goc': 0}, 'vatThe': [],
        'huanLuyenVien': {'x': 0, 'y': 60, 'nhip': 1.5},
        'vung': {'tham': vung(0, -20, 30, ten='thảm tập', tenEn='exercise mat', an=True)},
        'deBai': 'Robot **huấn luyện viên** màu tím đứng đối diện và tập mẫu, lặp đi lặp lại. Robot của bạn phải tập theo **như soi gương**: huấn luyện viên quay về phía nào của phòng thì robot của bạn cũng quay về **phía đó**.\n\n'
                 'Hãy quan sát trước khi viết chương trình. Một lượt tập có **năm động tác**:\n\n'
                 '1. quay chéo **45 độ** về một bên và **giơ tay 60 độ**\n2. giữ nguyên hướng, **hạ tay** về 0 độ\n3. quay sang bên kia, giơ tay 60 độ\n4. hạ tay về 0 độ\n5. quay về nhìn thẳng, tay ở 0 độ\n\n'
                 'Tập **hai lượt**. Mỗi động tác giữ yên ít nhất nửa giây. Cánh tay ở cổng **C**. Bên nào trước thì bạn tự nhìn nhé.',
        'nguyenLi': '**Gương phẳng** tạo ảnh đối xứng với vật qua mặt gương: khoảng cách từ ảnh tới gương bằng khoảng cách từ vật tới gương, còn chiều **trước sau** bị đảo. Vì vật và ảnh quay mặt vào nhau nên bên phải của người này đối diện bên trái của người kia.\n\n'
                    'Nếu huấn luyện viên quay **trái** 45° (theo người nó) thì robot của bạn phải quay **phải** 45° (theo người mình). Góc bằng nhau, chiều quay ngược nhau. Nhìn từ trên xuống, hai robot luôn đối xứng qua vạch gương.\n\n'
                    'Từ góc +45° sang góc −45° phải quay bao nhiêu? Không phải 45 mà là 45 + 45 = **90°**, vì phải quay về giữa rồi quay thêm chừng đó nữa.\n\n'
                    'Hai lần giơ tay giống hệt nhau, nên gom "giơ, giữ, hạ" thành **khối tự tạo**. Lập trình viên gọi việc bỏ chi tiết riêng, giữ phần chung là **trừu tượng hoá**.\n\n'
                    'Nói với học sinh: bạn đánh răng trước gương, giơ tay cầm bàn chải. Người trong gương giơ tay cùng phía với bạn, nhưng nếu bạn đó bước ra ngoài thì đó lại là tay còn lại.',
        'mucTieu': [{'loai': 'chuoiTuThe', 'tuThe': mot, 'saiSo': 12, 'giay': 0.25, 'moTa': 'Tập đúng một lượt năm động tác'}],
        'sao': [
            {'moTa': 'Tập đúng một lượt'},
            {'moTa': 'Tập đúng cả hai lượt, đứng yên trên thảm', 'dieuKien': [{'loai': 'chuoiTuThe', 'tuThe': mot * 2, 'saiSo': 12, 'giay': 0.25, 'moTa': 'Tập đúng hai lượt'}, {'loai': 'dungTrongVung', 'vung': 'tham'}]},
            {'moTa': 'Có vòng lặp và khối tự tạo, tối đa 10 khối', 'dieuKien': [CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da(10)]},
        ],
        'goiY': goi_y('Đứng lên và tập theo huấn luyện viên trên màn hình. Bạn quay về bên phải hay bên trái của bạn trước?',
                      'Động tác 1 là quay **phải** 45. Từ bên phải sang bên trái phải quay **trái 90**, không phải 45.',
                      'Tạo khối **vươn tay**: { động cơ C tới 60, chờ 0,5 giây, động cơ C tới 0, chờ 0,5 giây }.',
                      '**Lặp lại 2 lần** { phải 45, vươn tay, trái 90, vươn tay, phải 45 }.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe tập thể dục', 'giaiThichXe': 'Cánh tay một đoạn, động cơ cổng C. Con quay để quay đúng góc qua nhiều động tác.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'tay', 'doan': 1, 'dau': None}, 'son': {'khung': '#ec407a'}},
        'chuongTrinh': [['lap', 2, [['phai', 45], ['goi', 'vươn tay'], ['trai', 90], ['goi', 'vươn tay'], ['phai', 45]]],
                        ['dinhNghia', 'vươn tay', [['dongCoToi', 'C', 50, 60], ['nghi', 0.5], ['dongCoToi', 'C', 50, 0], ['nghi', 0.5]]]],
        'giaiThichCode': 'Huấn luyện viên quay trái theo người nó, nên robot quay phải. Khối "vươn tay" dùng cho cả hai bên. Ba góc quay +45, −90, +45 cộng lại bằng 0 nên hết một lượt robot lại nhìn thẳng.',
        'sao': 3,
    })


# ---------- 7. Giao hàng lên ba bệ cao thấp ----------
def giao_hang():
    san = 'kho-ba-be'
    v = Ve(140, 240, (222, 226, 232))
    v.luoi(20, (212, 217, 224))
    v.hop(0, 0, 24, 240, (198, 206, 216))
    Y, GOC_C = [-70, -20, 30], [430, 510, 590]
    BE = [round((c - 10 - 360) / 360 * math.pi * 0.8, 2) for c in GOC_C]       # bánh răng Ø 0,8 cm: một vòng nâng 2,51 cm
    for y in Y:
        v.hop(0, y, 100, 14, (198, 206, 216))
        v.hop(-35, y, 12, 12, (255, 224, 178))
    for y, c in zip(Y, GOC_C):
        chu(v, 57, y, 'C = %d' % c, (60, 70, 85), 4)
    san_phang(san, 'Kho ba bệ', 'Lối chính chạy dọc giữa kho, ba thùng thép bên trái, ba bệ cao thấp bên phải, hàng cách nhau 50 cm. Sân 140 cm × 240 cm có tường.', v.im, 0.2)
    thung = [{'type': 'box', 'position': [-35, y, 1.75], 'size': [3.4, 3.4, 3.5], 'color': m, 'magnetic': True, 'physicsOptions': {'mass': 30, 'friction': 0.6, 'restitution': 0},
              'ten': 'thùng %d' % (i + 1), 'tenEn': 'crate %d' % (i + 1)} for i, (y, m) in enumerate(zip(Y, ('#C62828', '#1565C0', '#2E7D32')))]
    be = [hop(36, y, 5.6, 14, h, '#F9A825') for y, h in zip(Y, BE)]
    vg = {'be%d' % (i + 1): vung(36, y, 5.6, 14, ten='bệ %d' % (i + 1), tenEn='platform %d' % (i + 1), an=True) for i, y in enumerate(Y)}
    vg['bai'] = vung(0, 80, 25, ten='bãi đỗ (ô xanh)', tenEn='parking square (green)', mau='xanh')
    giao = [['trai', 90], ['di', 20], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 20], ['phai', 180], ['di', 20],
            ['dongCoToi', 'C', 60, ['bien', 'độ']], ['dungDongCo', 'D'], ['dongCoToi', 'C', 60, 850], ['lui', 20], ['trai', 90]]
    luu_bai(THAM_HIEM + '14-giao-hang-ba-be', san, {
        'tieuDe': 'Giao hàng lên ba bệ', 'tieuDeEn': 'Three deliveries, three platforms', 'thuTu': 720,
        'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': -70, 'goc': 0}, 'vatThe': thung + be, 'vung': vg,
        'deBai': 'Kho có **ba thùng thép** ở bên trái lối đi. Mỗi thùng phải giao sang **bệ vàng** đối diện ở bên phải. Ba bệ **cao thấp khác nhau**. Giao xong cả ba thì về đỗ ở **ô xanh**.\n\n'
                 'Các hàng cách nhau **50 cm**, robot đang đứng ở hàng thứ nhất. Ở mỗi hàng, đi từ giữa lối **20 cm** sang trái thì nam châm ở ngay trên thùng, đi **20 cm** sang phải thì ở ngay trên bệ.\n\n'
                 '**Động cơ C** nâng hạ nam châm: **360°** là chạm nắp thùng nằm trên sàn, **850°** là cao nhất. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả. Số ghi cạnh mỗi bệ là góc C để thùng vừa chạm bệ: **430, 510, 590**.\n\n'
                 'Ba lần giao giống nhau, chỉ khác **một con số**. Bạn viết ba lần, hay viết một lần?',
        'nguyenLi': 'Đây là cấu trúc **khối có tham số**. Phần giống nhau nằm trong khối "giao hàng", phần khác nhau (độ cao bệ) đưa vào từ ngoài. Giống công thức trong vật lí: P = m·g viết một lần, đổi m thì dùng cho mọi vật.\n\n'
                    'Số 430, 510, 590 từ đâu ra? Bánh răng đường kính 0,8 cm quay một vòng 360° thì thanh trượt lên 3,14 × 0,8 ≈ 2,5 cm. Mỗi **80°** ứng với gần **0,56 cm**. Bệ sau cao hơn bệ trước chừng đó nên số tăng đều 80, độ cao **tỉ lệ thuận** với góc quay.\n\n'
                    'Nhấc thùng 30 g lên 3,4 cm cần công A = P·h ≈ 0,3 N × 0,034 m ≈ **0,01 J**. Đặt lên bệ càng cao thì thùng giữ lại càng nhiều **thế năng**. Phải nâng quá mép bệ **trước khi** tới gần, vì lực đẩy ngang vào thành bệ chỉ làm thùng rơi.\n\n'
                    'Nói với học sinh: mẹ nhờ bạn cất ba hộp sữa lên ba ngăn tủ. Việc cất hộp nào cũng vậy, chỉ khác "ngăn mấy". Mẹ chỉ cần nói tên ngăn, không dạy lại cách cất.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': i, 'vung': 'be%d' % (i + 1), 'moTa': 'Thùng %d nằm trên bệ %d' % (i + 1, i + 1)} for i in range(3)],
        'sao': [
            {'moTa': 'Giao đủ ba thùng lên ba bệ'},
            {'moTa': 'Về đỗ ở ô xanh, xe không chạm bệ', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'bai'}, KHONG_CHAM]},
            {'moTa': 'Viết việc giao hàng một lần thành khối tự tạo, tối đa 20 khối', 'dieuKien': [CAN_KHOI_RIENG, khoi_toi_da(20)]},
        ],
        'goiY': goi_y('Làm cho hàng thứ nhất trước. Kể lại bằng lời: sang trái lấy, nâng cao, sang phải, hạ xuống, nhả, nâng lên, về giữa.',
                      'Lấy hàng: trái 90, đi 20, C tới 360, D 100 %, C tới 850, lùi 20. Sang bệ: quay phải **180**, đi 20, C tới **430**, dừng D, C tới 850, lùi 20, trái 90.',
                      'Gom cả đoạn đó thành khối **giao hàng** có tham số **độ**, thay số 430 bằng **độ**. Trước khi đi lấy thùng đầu tiên, nhớ nâng C lên 850 cho nam châm khỏi húc thùng.',
                      'Chương trình chính 7 khối: C tới 850, giao hàng (430), đi 50, giao hàng (510), đi 50, giao hàng (590), đi 50.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe nâng có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện, nâng cao tối đa 6 cm. Động cơ C đưa nam châm lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 90° và 180°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'truot', 'dau': 'namCham'}, 'son': {'khung': '#f57f17'}},
        'chuongTrinh': [['dongCoToi', 'C', 60, 850], ['goi', 'giao hàng', 430], ['di', 50], ['goi', 'giao hàng', 510], ['di', 50], ['goi', 'giao hàng', 590], ['di', 50],
                        ['dinhNghia', 'giao hàng', giao, ['độ']]],
        'giaiThichCode': 'Khối "giao hàng" lấy thùng bên trái, quay nửa vòng, đặt lên bệ bên phải rồi về giữa lối. Tham số "độ" là góc của động cơ C khi thùng vừa chạm mặt bệ. Chương trình chính chỉ còn gọi khối ba lần với ba số.',
        'sao': 3,
    })


# ---------- 8. Mang thuốc qua mê cung ----------
def me_cung_thuoc():
    san = 'me-cung-benh-vien'
    N, O = 4, 45
    P = lambda c, h: (round((c - 1.5) * O, 1), round((h - 1.5) * O, 1))
    v = Ve(N * O, N * O, (236, 242, 246))
    for c in range(N):
        for h in range(N):
            nen = (205, 235, 215) if (c, h) == (3, 3) else (255, 232, 204) if (c, h) == (0, 1) else (228, 236, 242) if (c + h) % 2 else (240, 245, 248)
            v.hop(*P(c, h), O - 0.6, O - 0.6, nen)
    x, y = P(3, 3)
    v.hop(x, y, 5, 16, (220, 38, 38))
    v.hop(x, y, 16, 5, (220, 38, 38))
    san_phang(san, 'Mê cung bệnh viện', 'Sân 180 cm × 180 cm chia 4 × 4 ô, mỗi ô 45 cm. Kho thuốc ở ô màu cam, phòng cấp cứu ở góc trên bên phải. Tường trong do bài dựng.', v.im, 0.2)
    thong = [((0, 0), (0, 1)), ((0, 1), (0, 2)), ((0, 2), (0, 3)), ((0, 3), (1, 3)), ((1, 3), (1, 2)), ((1, 2), (1, 1)), ((1, 1), (2, 1)), ((2, 1), (3, 1)),
             ((0, 0), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (3, 0)), ((3, 0), (3, 1)), ((3, 1), (3, 2)), ((3, 2), (3, 3)), ((2, 3), (2, 2)), ((1, 3), (2, 3))]
    mo = {frozenset(t) for t in thong}
    tuong = []
    for c in range(N):
        for h in range(N):
            if c < N - 1 and frozenset(((c, h), (c + 1, h))) not in mo:
                tuong.append(hop(P(c, h)[0] + O / 2, P(c, h)[1], 2, O + 2, 9, '#5C8AA8'))
            if h < N - 1 and frozenset(((c, h), (c, h + 1))) not in mo:
                tuong.append(hop(P(c, h)[0], P(c, h)[1] + O / 2, O + 2, 2, 9, '#5C8AA8'))
    x0, y0 = P(0, 0)
    thuoc = {'type': 'box', 'position': [x0, y0 + 45, 1.75], 'size': [3.4, 3.4, 3.5], 'color': '#DC2626', 'magnetic': True,
             'physicsOptions': {'mass': 30, 'friction': 0.6, 'restitution': 0}, 'ten': 'hộp thuốc', 'tenEn': 'medicine box'}
    luu_bai(THAM_HIEM + '15-mang-thuoc-qua-me-cung', san, {
        'tieuDe': 'Mang thuốc qua mê cung', 'tieuDeEn': 'Carry the medicine through the maze', 'thuTu': 730,
        'cheDo': 'nang-cao', 'soDo': ['quangDuong', 'quayThan'],
        'viTriBatDau': {'x': x0, 'y': y0, 'goc': 0}, 'vatThe': [thuoc] + tuong,
        'vung': {'capCuu': vung(*P(3, 3), 24, ten='phòng cấp cứu (dấu cộng đỏ)', tenEn='emergency room (red cross)', an=True)},
        'deBai': 'Robot đứng ở góc dưới bên trái của bệnh viện. **Hộp thuốc đỏ** ở ngay ô phía trên. Hãy lấy hộp thuốc, mang qua mê cung và đặt vào **phòng cấp cứu** có dấu cộng đỏ ở góc trên bên phải.\n\n'
                 'Mỗi ô rộng **45 cm**. Đi tới **30 cm** thì nam châm ở ngay trên hộp thuốc. **Động cơ C**: 360° là chạm nắp hộp, **600°** là nhấc hộp lên khỏi sàn. **Động cơ D**: chạy 100 % là hút, dừng là nhả. Nhớ nâng C lên 600° trước khi đi lấy hộp.\n\n'
                 'Bệnh nhân đang chờ nên đường **càng ngắn càng tốt**. Hãy vẽ mê cung ra giấy và tìm **hai đường** khác nhau trước khi chọn.',
        'nguyenLi': 'Đường ngay trước mặt trông tự nhiên nhất: lấy thuốc rồi đi tiếp. Nhưng nó vòng vèo qua mười ô, khoảng **435 cm**. **Lùi lại** chỗ xuất phát rồi đi dọc hành lang dưới chỉ khoảng **315 cm**. Muốn biết đường nào ngắn phải **đếm hết** cả hai, không đoán theo cảm giác.\n\n'
                    'Máy tính tìm đường ngắn nhất bằng **tìm kiếm theo chiều rộng**: ghi số 0 vào ô đích, số 1 vào các ô cạnh nó, số 2 vào các ô kế tiếp, loang dần như vết dầu. Ô xuất phát mang số nào thì đó là số bước ít nhất.\n\n'
                    'Mang đồ thì phải nghĩ tới **tầm vươn**. Hộp thuốc nằm trước trục bánh 15 cm. Khi robot quay tại chỗ, hộp quét một vòng tròn bán kính hơn 15 cm, vì vậy phải quay ở **giữa ô**. Cũng vì hộp ở phía trước, robot phải dừng sớm hơn tâm phòng 15 cm.\n\n'
                    'Nói với học sinh: bạn bưng khay cơm đi giữa các dãy bàn. Bạn chọn lối ít phải lách, và lúc xoay người thì nhớ rằng cái khay cũng xoay theo.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'capCuu', 'moTa': 'Hộp thuốc nằm trong phòng cấp cứu'}],
        'sao': [
            {'moTa': 'Đưa được hộp thuốc tới phòng cấp cứu'},
            {'moTa': 'Không chạm tường', 'dieuKien': [KHONG_CHAM]},
            {'moTa': 'Đi đường ngắn nhất: không quá 350 cm', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': 350}]},
        ],
        'goiY': goi_y('Lấy hộp thuốc xong, robot có bắt buộc phải đi tiếp lên trên không?',
                      'Lấy hộp: C tới 600, đi 30, C tới 360, D 100 %, C tới 600. Sau đó **lùi 30** là về lại tâm ô xuất phát.',
                      'Hành lang dưới dài ba ô, tức 3 × 45 = 135 cm. Đoạn đi lên cũng ba ô, nhưng hộp nằm trước xe 15 cm nên chỉ đi 135 − 15 = **120** cm.',
                      'Cả bài: C 600, đi 30, C 360, D 100 %, C 600, lùi 30, phải 90, đi 135, trái 90, đi 120, C 360, dừng D, C 600.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe nâng có nam châm điện',
        'giaiThichXe': 'Thanh trượt mang nam châm điện ở mũi. Nhấc hộp lên khỏi sàn thì hộp không cọ sàn và không bị văng khi quay. Con quay giúp đi giữa hành lang.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'truot', 'dau': 'namCham'}, 'son': {'khung': '#0097a7'}},
        'chuongTrinh': [['dongCoToi', 'C', 60, 600], ['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 600], ['lui', 30], ['phai', 90], ['di', 135],
                        ['trai', 90], ['di', 120], ['dongCoToi', 'C', 60, 360], ['dungDongCo', 'D'], ['dongCoToi', 'C', 60, 600]],
        'giaiThichCode': 'Lấy hộp thuốc rồi lùi về ô xuất phát, đi dọc hành lang dưới ba ô, rẽ lên ba ô nữa. Đoạn cuối bớt 15 cm vì hộp thuốc nằm trước trục bánh 15 cm.',
        'sao': 3,
    })


# ---------- 9. Dò line đúng bốn vòng bánh ----------
def do_line_bon_vong():
    san = 'duong-chay-tron'
    R = 42
    v = Ve(150, 150, (250, 250, 248))
    tron(v, 0, 0, 66, (238, 226, 214))
    tron(v, 0, 0, 58, (250, 250, 248))
    tron(v, 0, 0, 26, (214, 236, 214))
    tron(v, 0, 0, R + 1.5, (20, 20, 20))
    tron(v, 0, 0, R - 1.5, (250, 250, 248))
    tron(v, 0, 0, 26, (214, 236, 214))
    chu(v, 0, 0, '4 vòng', (110, 150, 115), 6)
    san_phang(san, 'Đường chạy tròn', 'Vạch đen rộng 3 cm hình tròn bán kính 42 cm trên nền trắng, sân 150 cm × 150 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    g = 80 / 41.4                                   # góc ở tâm (rad) khi trục bánh đi hết 80 cm trên cung bán kính 41,4 cm
    x, y = -41.4 * math.cos(g), 41.4 * math.sin(g)
    o = lambda s: {'dich': {'x': round(s * x, 1), 'y': round(y, 1)}, 'dungCho': {'x': round(s * x, 1), 'y': round(y, 1)}}
    T, PH = (['<', ['sang', m], 50] for m in ('TRAI', 'PHAI'))
    tb = ['>=', ['+', ['vongBanh', 'TRAI'], ['vongBanh', 'PHAI']], 8]
    luu_bai('09-do-line-nang-cao/do-line-bon-vong-banh', san, {
        'tieuDe': 'Dò line đúng bốn vòng bánh', 'tieuDeEn': 'Follow the line for four wheel turns', 'thuTu': 670,
        'soDo': ['vongTrai', 'vongPhai', 'doSangTrai', 'doSangPhai'], 'nguong': 50, 'hienTiaDo': False,
        'viTriBatDau': {'x': -R, 'y': 0, 'goc': 0},
        'bienThe': [{'vung': o(1)}, {'viTriBatDau': {'x': R, 'y': 0, 'goc': 0}, 'vung': o(-1)}],
        'vung': {'dich': vung(0, 0, 26, ten='chỗ cách xuất phát 80 cm dọc theo vạch', tenEn='point 80 cm along the line', an=True),
                 'dungCho': vung(0, 0, 11, ten='đúng 80 cm dọc theo vạch', tenEn='exactly 80 cm along the line', an=True)},
        'deBai': 'Huấn luyện viên điền kinh dặn robot: "Chạy theo vạch đen, hết đúng **bốn vòng bánh xe** thì dừng." Bánh lăn một vòng được **20 cm**, vậy robot phải đi **80 cm** dọc theo vạch. Trên vạch không có dấu hiệu gì để biết chỗ dừng.\n\n'
                 'Trong động cơ có **bộ đếm vòng**. Khối "số vòng bánh trái (phải) đã lăn" cho biết bánh đó đã quay bao nhiêu vòng từ lúc bấm Chạy.\n\n'
                 'Dưới gầm có hai **mắt dò line**, mỗi mắt lệch 3 cm sang một bên vạch. Có lượt robot chạy **vòng sang phải**, có lượt **vòng sang trái**.\n\n'
                 'Nhìn bảng số đo khi chạy: hai bánh có lăn bằng nhau không? Vậy nên tin bánh nào?',
        'nguyenLi': 'Bộ đếm vòng (encoder) là đĩa nam châm gắn sau động cơ, quay qua một cảm biến từ. Mỗi lần cực từ lướt qua là một xung điện, đếm xung thì biết trục quay bao nhiêu. Quãng đường s = số vòng × chu vi bánh.\n\n'
                    'Trên đường cong, hai bánh vẽ hai cung **đồng tâm**. Vạch có bán kính 42 cm, bánh ngoài đi cung bán kính khoảng 47 cm, bánh trong 36 cm. Khi tâm xe đi 80 cm thì bánh ngoài lăn khoảng **4,5 vòng**, bánh trong chỉ **3,5 vòng**.\n\n'
                    'Chỉ đọc bánh ngoài thì dừng sớm, chỉ đọc bánh trong thì dừng muộn. **Trung bình cộng** của hai bánh đúng bằng quãng đường của điểm giữa xe, dù đường cong về phía nào. Trung bình bằng 4 tức là **tổng bằng 8**.\n\n'
                    'Cách tính vị trí từ số vòng bánh gọi là **odometry**. Đồng hồ quãng đường của ô tô cũng đếm vòng quay như vậy.\n\n'
                    'Nói với học sinh: hai bạn khoác tay nhau đi vòng quanh sân. Bạn ngoài bước 45 bước, bạn trong 35 bước. Hỏi hai bạn đã đi bao xa thì lấy số ở giữa: 40 bước.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng gần chỗ đủ bốn vòng bánh'}, can('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light')],
        'sao': [
            {'moTa': 'Dò line rồi dừng gần chỗ đủ bốn vòng'},
            {'moTa': 'Dừng đúng 80 cm, sai không quá 5 cm', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'dungCho'}]},
            {'moTa': 'Đọc số vòng của cả hai bánh, tối đa 7 khối', 'dieuKien': [dict(can('sra_vong_banh', 'số vòng bánh đã lăn', 'wheel turns'), toiThieu=2), khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Phần dò line bạn đã biết. Ở bài này, "lặp lại đến khi" phải đợi điều gì thay cho vạch ngang?',
                      'Thử dừng khi bánh trái > 4 vòng, chạy cả hai chiều. Chiều nào robot dừng sớm, chiều nào dừng muộn? Vì sao?',
                      'Lấy cả hai bánh: dừng khi **số vòng bánh trái + số vòng bánh phải > 8**.',
                      '**Lặp lại đến khi** (trái + phải > 8) { **nếu** sáng trái < 50 thì chạy bánh 0, 35; **không thì nếu** sáng phải < 50 thì chạy bánh 35, 0; **không thì** chạy bánh 30, 30 }, rồi **dừng**.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe dò line hai mắt', 'giaiThichXe': 'Hai mắt dò line dưới gầm nằm hai bên vạch, cách nhau 6 cm, nên vạch 3 cm lọt giữa hai mắt khi xe đi đúng. Bộ đếm vòng có sẵn trong động cơ.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'doLine', 'x': -3, 'z': 7}, {'loai': 'doLine', 'x': 3, 'z': 7}], 'tren': [XE_GYRO], 'son': {'khung': '#d32f2f'}},
        'chuongTrinh': [['lapDen', ['>'] + tb[1:], [['neu', T, [['banh', 0, 35]], [['neu', PH, [['banh', 35, 0]], [['banh', 30, 30]]]]]]], ['dung']],
        'giaiThichCode': 'Mắt nào thấy đen thì lái về phía đó. Vòng lặp dừng khi tổng số vòng của hai bánh vượt 8, tức là trung bình mỗi bánh 4 vòng, bằng 80 cm của điểm giữa xe.',
        'sao': 3,
    })


# ---------- 10. Camera tìm ô đỗ ----------
def camera_do_xe():
    san = 'bai-xe-co-bien'
    YL, XO, Y0, Y1 = -38, [-42, -2, 38, 78], 14, 60
    v = Ve(230, 150, (112, 119, 130))
    v.hop(0, YL, 230, 40, (98, 105, 116))
    for i in range(-10, 11, 2):
        v.hop(i * 11, YL, 9, 1, (236, 236, 236))
    for x in XO:
        for a in (-18, 18):
            v.hop(x + a, (Y0 + Y1) / 2, 1.4, Y1 - Y0, (245, 245, 245))
        v.hop(x, Y1, 36, 1.4, (245, 245, 245))
    san_phang(san, 'Bãi xe có biển màu', 'Bãi xe bốn ô rộng 36 cm, mỗi ô có một tấm biển trên cột ở cuối ô. Lối chạy ngang phía dưới. Sân 230 cm × 150 cm có tường.', v.im, 0.2)
    XE = ['sedan', 'taxi', 'van']

    def ban(trong):
        vat, j = [], 0
        for i, x in enumerate(XO):
            ranh = i == trong
            vat += [hop(x, Y1 + 5, 30, 4, 8, '#9CA3AF'), hop(x, Y1 + 5, 15, 1.5, 13, '#16A34A' if ranh else '#DC2626', False, z0=9)]
            if not ranh:
                vat.append(mo_hinh('Kenny.nl - Cars/%s.glb' % XE[j], x, 38, 12, 9, 180 * (j % 2)))
                j += 1
        x = XO[trong]
        return {'vatThe': vat, 'vung': {'oTrong': {'x': x}, 'giuaO': {'x': x}}}
    luu_bai(THAM_HIEM + '16-camera-tim-o-do', san, {
        'tieuDe': 'Camera tìm ô đỗ trống', 'tieuDeEn': 'Camera finds the free parking spot', 'thuTu': 740,
        'soDo': ['cameraXanhLa', 'khoangCach'],
        'viTriBatDau': {'x': -96, 'y': YL, 'goc': 90},
        'vung': {'oTrong': vung(0, 36, 34, 30, ten='ô trống (biển xanh lá)', tenEn='free spot (green sign)', an=True),
                 'giuaO': vung(0, 36, 8, 24, ten='giữa ô trống', tenEn='middle of the free spot', an=True)},
        'bienThe': [ban(i) for i in range(4)],
        'deBai': 'Bãi xe có bốn ô. Ô đã có xe thì biển **đỏ**, ô còn trống thì biển **xanh lá**. Mỗi lượt ô trống nằm ở một chỗ khác.\n\n'
                 'Xe có một **camera** gắn bên hông trái, nhìn sang dãy ô đỗ. Khối "camera: vị trí ngang của màu xanh lá" cho biết tấm biển xanh nằm ở đâu trong ảnh: **50** là mép phải, **0** là chính giữa, **−50** là mép trái, **100** là không thấy.\n\n'
                 'Hãy chạy dọc bãi, **dừng khi biển xanh ở chính giữa ảnh** (lúc đó xe đứng ngang ô trống), quay trái 90 rồi chạy vào ô. Siêu âm ở mũi giúp dừng trước bức tường cuối ô.',
        'nguyenLi': 'Camera là **buồng tối** có thấu kính. Ánh sáng đi thẳng từ tấm biển qua thấu kính tới cảm biến ảnh. Biển nằm đúng trên **trục chính** thì ảnh ở giữa khung hình. Biển lệch sang một bên thì ảnh lệch theo. Vì vậy "biển ở giữa ảnh" cũng có nghĩa là "camera đang ở ngay trước tấm biển".\n\n'
                    'Máy tính không hiểu "tấm biển". Nó xét từng điểm ảnh: phần đỏ, lục, lam bao nhiêu, có phải xanh lá không. Rồi nó lấy **trung bình** vị trí ngang của mọi điểm xanh lá. Con số đó chính là chỗ giữa của tấm biển.\n\n'
                    'Dừng thế nào cho trúng? Từ lúc camera chụp tới lúc bánh đứng hẳn mất một khoảng thời gian, xe chạy lố s = v·t cộng quãng trượt khi phanh. Có hai cách bớt lố: chạy **chậm lại**, hoặc ra lệnh dừng **sớm hơn** một chút.\n\n'
                    'Xe ô tô tự đỗ cũng tìm ô như vậy: chạy ngang dãy xe, cảm biến bên hông dò chỗ trống, rồi mới đánh lái vào.\n\n'
                    'Nói với học sinh: bạn ngồi xe buýt nhìn ra cửa sổ bên hông, chờ tiệm bánh. Tiệm hiện ở mép kính phía trước, trôi dần tới giữa kính. Đúng lúc nó ở giữa kính thì bạn đang ở ngay trước cửa tiệm.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'oTrong', 'moTa': 'Đỗ vào ô có biển xanh lá'}, can('sra_camera_lech', 'camera: vị trí ngang của màu', 'camera: sideways position')],
        'sao': [
            {'moTa': 'Đỗ vào đúng ô trống nhờ camera'},
            {'moTa': 'Đỗ giữa ô, lệch không quá 4 cm, không chạm xe nào', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giuaO'}, KHONG_CHAM]},
            {'moTa': 'Tối đa 8 khối', 'dieuKien': [khoi_toi_da(8)]},
        ],
        'goiY': goi_y('Khi xe chạy sang phải, tấm biển xanh trong ảnh trôi về phía nào? Nó bắt đầu từ mép nào?',
                      'Biển xuất hiện ở mép phải (gần 50) rồi giảm dần về 0. Vậy **chạy tới mãi**, **chờ đến khi** vị trí của màu xanh lá < 2.',
                      'Xe hay chạy lố? **Đặt tốc độ 30 %** trước khi chạy.',
                      'Lời giải 8 khối: đặt tốc độ 30; chạy tới mãi; chờ đến khi (camera xanh lá < 2); dừng; quay trái 90; chạy tới mãi; chờ đến khi (khoảng cách < 13); dừng.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe có camera bên hông',
        'giaiThichXe': 'Camera OV2640 gắn bên hông trái, ngay trên trục bánh, nên khi biển ở giữa ảnh thì trục bánh cũng ngang tâm ô. Siêu âm ở mũi đo khoảng cách tới tường cuối ô. Con quay giữ xe chạy thẳng.',
        'xe': {'sa': [dict(SA_MUI, loai='sieuAm'), {'gia': 'trai', 'loai': 'camera', 'u': 0, 'goc': 0, 'cao': 9}], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#1565c0'}},
        'chuongTrinh': [['toc', 30], ['chay'], ['cho', ['<', ['camera', 'GREEN'], 2]], ['dung'], ['trai', 90], ['chay'], ['cho', ['<', ['kc'], 13]], ['dung']],
        'giaiThichCode': 'Biển xanh hiện ở mép phải của ảnh rồi trôi dần vào giữa. Số đo xuống dưới 2 thì xe đứng ngang ô trống. Quay trái, chạy vào tới khi siêu âm báo còn 13 cm.',
        'sao': 3,
    })


# ---------- 11. Hút bụi ban đêm ----------
def hut_bui_dem():
    san = 'phong-ngu'
    v = Ve(160, 160, (205, 176, 140))
    for i in range(-8, 8):
        v.hop(i * 10 + 5, 0, 0.5, 160, (190, 160, 124))
        for j in range(-2, 3):
            v.hop(i * 10, j * 34 + (i % 3) * 11, 10, 0.5, (190, 160, 124))
    v.hop(0, 0, 60, 60, (120, 144, 176))
    v.hop(0, 0, 54, 54, (146, 170, 200))
    san_phang(san, 'Phòng ngủ', 'Phòng 160 cm × 160 cm sàn gỗ, giường ở giữa, có tường. Gốc tọa độ (0, 0) ở tâm phòng.', v.im, 0.2)
    giuong = [hop(0, 0, 34, 46, 7, '#A1887F'), hop(0, -3, 31, 38, 4, '#E3F2FD', False, z0=7), hop(0, 16, 24, 9, 4, '#FFFFFF', False, z0=7.5), hop(0, 24, 36, 3, 18, '#8D6E63')]
    BUI = [(-46, -12), (-46, 25), (-16, 46), (20, 46), (46, 16), (46, -20), (16, -46), (-20, -46)]
    bui = [{'type': 'cylinder', 'position': [x, y, 0.5], 'size': [1, 7], 'color': '#6B7280', 'physicsOptions': False, 'castShadows': False, 'receiveShadows': False} for x, y in BUI]
    vg = {'bui%d' % (i + 1): vung(x, y, 24, ten='đám bụi %d' % (i + 1), tenEn='dust patch %d' % (i + 1), an=True) for i, (x, y) in enumerate(BUI)}
    luu_bai(THAM_HIEM + '17-hut-bui-ban-dem', san, {
        'tieuDe': 'Hút bụi ban đêm', 'tieuDeEn': 'The night-time vacuum', 'thuTu': 750,
        'soDo': ['sangPhong', 'khoangCach', 'thoiGian'],
        'viTriBatDau': {'x': -46, 'y': -46, 'goc': 0}, 'vatThe': bui + giuong, 'vung': vg,
        'vatPham': [{'vung': 'bui%d' % (i + 1), 'vatThe': i} for i in range(8)],
        'denPhong': [[0, 4], [16, 23]],
        'bienThe': [{'denPhong': d} for d in ([[0, 4], [16, 23]], [[0, 2], [10, 16], [28, 34]], [[0, 6], [22, 30]], [[6, 12], [25, 31]])],
        'ketThucSauGiay': 75,
        'deBai': 'Robot hút bụi chạy quanh phòng ngủ, dọn **tám đám bụi** nằm dọc bốn bức tường. Nhưng chủ nhà dặn: "**Đèn sáng là tôi còn thức, đừng chạy ồn. Đèn tắt hẵng làm.**"\n\n'
                 'Trong đêm, chủ nhà còn dậy bật đèn vài lần, **mỗi đêm một giờ khác**. Đèn bật thì robot **đứng yên**, đèn tắt lại làm tiếp. Sau **75 giây** trời sáng và robot tự tắt.\n\n'
                 'Trên mạch chủ có **cảm biến ánh sáng**. Khối "độ sáng phòng" cho số từ 0 (tối đen) tới 100 (rất sáng). Bấm Chạy rồi xem bảng số đo: đèn sáng là khoảng bao nhiêu, đèn tắt là khoảng bao nhiêu?\n\n'
                 'Siêu âm ở mũi giúp robot biết sắp tới tường để **quay phải 90**.',
        'nguyenLi': 'Cảm biến ánh sáng là một linh kiện bán dẫn. Mỗi hạt ánh sáng (photon) đủ năng lượng rơi vào sẽ giải phóng một electron. Phòng càng sáng thì càng nhiều electron tự do, dòng điện càng lớn, con số đọc được càng cao.\n\n'
                    'Số đo lúc nào cũng nhấp nháy vài đơn vị. Vì vậy đặt **ngưỡng** ở khoảng giữa hai mức: sáng khoảng 86, tối khoảng 5, chọn **50**. Đặt ngưỡng 85 thì chỉ một chút dao động cũng làm robot đổi ý liên tục.\n\n'
                    'Robot có hai câu hỏi, câu nào hỏi trước? "Đèn có đang sáng không?" quan trọng hơn, vì nó quyết định **có làm việc hay không**. Chỉ khi tối mới cần hỏi tiếp "phía trước có tường không?". Đó là hai khối **nếu** lồng nhau.\n\n'
                    'Đèn đường tự bật lúc chập tối cũng làm đúng việc này, chỉ ngược lại: tối thì bật, sáng thì tắt.\n\n'
                    'Nói với học sinh: trò "Bà Ba ngủ chưa?". Bà nhắm mắt thì các bạn rón rén đi, bà mở mắt thì tất cả đứng im. Phải nhìn mắt bà suốt, không phải chỉ nhìn một lần lúc bắt đầu.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': list(vg), 'theoThuTu': False, 'moTa': 'Hút hết tám đám bụi'}],
        'sao': [
            {'moTa': 'Hút hết tám đám bụi trước khi trời sáng'},
            {'moTa': 'Đứng yên mỗi khi đèn sáng, không chạm tường hay giường', 'dieuKien': [{'loai': 'nghiKhiDenSang', 'giay': 2}, KHONG_CHAM]},
            {'moTa': 'Có đọc độ sáng phòng, tối đa 6 khối', 'dieuKien': [can('sra_sang_phong', 'độ sáng phòng (%)', 'room brightness'), khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Làm robot chạy vòng quanh phòng trước, chưa cần để ý tới đèn: gặp tường thì quay phải, không thì chạy tới.',
                      'Bây giờ bọc phần đó trong một khối **nếu … không thì**: tối thì làm phần trên, sáng thì làm gì?',
                      '**Lặp mãi** { **nếu** độ sáng phòng < 50 thì { **nếu** khoảng cách < 20 thì quay phải 90, **không thì** chạy tới mãi }, **không thì** dừng lại }.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe hút bụi',
        'giaiThichXe': 'Siêu âm ở mũi để thấy tường. Cảm biến ánh sáng có sẵn trên mạch chủ. Con quay giữ xe chạy song song với tường.',
        'xe': {'sa': [dict(SA_MUI, loai='sieuAm')], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#37474f'}},
        'chuongTrinh': [['lapMai', [['neu', ['<', ['sangPhong'], 50], [['neu', ['<', ['kc'], 20], [['phai', 90]], [['chay']]]], [['dung']]]]]],
        'giaiThichCode': 'Câu hỏi ngoài cùng là đèn: sáng thì dừng. Tối thì mới hỏi tới tường: gần tường thì quay phải, không thì chạy tới. Vòng lặp mãi hỏi lại hai câu này nhiều lần mỗi giây.',
        'sao': 3,
    })


# ---------- 12. Đèn hiệu Morse ----------
def den_morse():
    san = 'bien-dem'
    v = Ve(160, 160, (38, 66, 104))
    for i, y in enumerate(range(-74, 80, 12)):
        for x in range(-80 + (i % 2) * 14, 80, 28):
            v.d.arc([*v.p(x, y + 3), *v.p(x + 9, y - 3)], 200, 340, fill=(66, 98, 140), width=3)
    tron(v, 0, 10, 27, (222, 200, 150))
    tron(v, 0, 10, 21, (134, 160, 100))
    net(v, [(0, -80), (0, 10)], (222, 200, 150), 16)
    san_phang(san, 'Biển đêm', 'Mỏm đất nhô ra biển, đỉnh mỏm ở (0, 10). Sân 160 cm × 160 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    # Nhịp của bảng chú thích trên sân: một ô vuông là một đơn vị
    u, x = 3.2, -70
    for i, chu_cai in enumerate(('S', 'O', 'S')):
        chu(v, x + (8 if chu_cai == 'S' else 17.6), 62, chu_cai, (235, 240, 250), 5)
        for _ in range(3):
            d = u if chu_cai == 'S' else 3 * u
            v.hop(x + d / 2, 52, d, 4, (255, 224, 102))
            x += d + u
        x += 2 * u
    v.im.save(os.path.join(k.k.GOC, 'san', san, 'nen.png'))
    tau = dict(mo_hinh('Quaternius - Ships/BoatWSail.glb', 52, 14, 20, 26, 200, False), ten='tàu cứu hộ', tenEn='rescue ship', tuSang=0.5)
    luu_bai(THAM_HIEM + '18-den-hieu-morse', san, {
        'tieuDe': 'Đèn hiệu Morse', 'tieuDeEn': 'Morse code signal lamp', 'thuTu': 760,
        'viTriBatDau': {'x': 0, 'y': -50, 'goc': 0}, 'vatThe': [tau],
        'vung': {'dinh': vung(0, 10, 24, ten='đỉnh mỏm đất', tenEn='top of the headland', mau='vang')},
        'deBai': 'Bộ đàm hỏng, trời tối, ngoài khơi có tàu cứu hộ. Robot phải chạy **60 cm** ra **đỉnh mỏm đất** (ô vàng) rồi dùng **đèn báo** trên nắp phát tín hiệu cầu cứu **SOS** bằng mã Morse.\n\n'
                 '- **S** là ba nháy **ngắn** (tích tích tích)\n- **O** là ba nháy **dài** (tè tè tè)\n\n'
                 'Nhịp chuẩn: nháy ngắn dài **1 đơn vị**, nháy dài **3 đơn vị**. Nghỉ giữa hai nháy trong một chữ là **1 đơn vị**, nghỉ giữa hai chữ là **3 đơn vị**. Hãy chọn một đơn vị là **0,4 giây**.\n\n'
                 'Dùng khối **sáng đèn báo … giây** và khối **chờ … giây**. Khung dưới sân cho biết người trên tàu đọc được gì.',
        'nguyenLi': 'Mã Morse gửi tin bằng tín hiệu chỉ có hai trạng thái: **sáng** và **tắt**. Thông tin nằm ở **độ dài** của mỗi lần sáng và mỗi lần tắt. Vì vậy khoảng nghỉ cũng là một phần của tin: quên nghỉ thì ba nháy ngắn dính thành một nháy dài, S biến thành T.\n\n'
                    'Người nhận không biết trước đơn vị của bạn dài bao nhiêu. Họ so các nháy với nhau: nháy nào dài gấp ba thì là "tè". Điều quan trọng là **tỉ lệ 1 : 3**, không phải số giây.\n\n'
                    'Chọn đơn vị 0,4 giây vì mắt người giữ lại hình ảnh khoảng 0,1 giây (sự lưu ảnh). Nháy và nghỉ ngắn hơn mức đó thì mắt thấy sáng liên tục.\n\n'
                    'Đèn từ xa vẫn nhanh: ánh sáng đi 300 000 km mỗi giây, tàu cách 3 km thấy nháy sau 1 phần trăm nghìn giây. Cáp quang ngày nay cũng gửi dữ liệu bằng cách bật tắt ánh sáng, chỉ khác là hàng tỉ lần mỗi giây.\n\n'
                    'Nói với học sinh: hai bạn ở hai nhà đối diện, tối cầm đèn pin. Quy ước trước: nháy ngắn, nháy dài là gì. Không cần nói mà vẫn hiểu nhau.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dinh', 'moTa': 'Ra tới đỉnh mỏm đất'}, {'loai': 'tinMorse', 'tin': 'SOS'}],
        'sao': [
            {'moTa': 'Tàu cứu hộ đọc được SOS'},
            {'moTa': 'Đúng nhịp chuẩn', 'dieuKien': [{'loai': 'nhipMorse'}]},
            {'moTa': 'Gom một chữ thành khối tự tạo, tối đa 9 khối', 'dieuKien': [CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Vỗ tay thử SOS theo nhịp trước. Bạn có nghỉ giữa hai chữ không? Nghỉ đó dài hơn hay ngắn hơn nghỉ giữa hai nháy?',
                      'Chữ S: **lặp lại 3 lần** { sáng đèn báo 0,4 giây, chờ 0,4 giây }. Chữ O chỉ khác đúng một số: sáng **1,2** giây.',
                      'Sau nháy cuối của một chữ đã có sẵn 0,4 giây nghỉ. Giữa hai chữ cần 1,2 giây, vậy chờ **thêm 0,8** giây.',
                      'Tạo khối **phát chữ** có tham số **dài**: lặp 3 lần { sáng đèn báo **dài** giây, chờ 0,4 }. Chính: đi 60, phát chữ 0,4, chờ 0,8, phát chữ 1,2, chờ 0,8, phát chữ 0,4.'),
        'thoiGianToiDa': 90,
    }, dict(XE_GON, tenXe='Xe có đèn báo', giaiThichXe='Con quay giúp đi thẳng ra mỏm đất. Đèn báo nằm trên nắp mạch chủ, sáng kèm tiếng bíp.', xe=xe_gon('#d84315'),
            chuongTrinh=[['di', 60], ['goi', 'phát chữ', 0.4], ['nghi', 0.8], ['goi', 'phát chữ', 1.2], ['nghi', 0.8], ['goi', 'phát chữ', 0.4],
                         ['dinhNghia', 'phát chữ', [['lap', 3, [['nhayDen', ['bien', 'dài']], ['nghi', 0.4]]]], ['dài']]],
            giaiThichCode='Khối "phát chữ" phát ba nháy, tham số "dài" cho biết mỗi nháy sáng bao lâu: 0,4 giây là chữ S, 1,2 giây là chữ O. Giữa hai chữ chờ thêm 0,8 giây để đủ 3 đơn vị.', sao=3))


if __name__ == '__main__':
    moi_banh(); len_rung(); vuon_vat_can(); di_tuan(); cong_tac_tren_cao(); tap_the_duc()
    giao_hang(); me_cung_thuoc(); do_line_bon_vong(); camera_do_xe(); hut_bui_dem(); den_morse()
