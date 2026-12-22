# Sinh 5 bài của chặng 14 "Luyện đề MakeX", mùa 2026:
#   Inspire: phát vòng từ chồng vòng, giải mã địa chỉ gói tin; Starter: quay kim giải mã, đổi chỗ khối dữ liệu;
#   Explorer: chọn việc trong 30 giây tự động.
# Chạy: python3 scripts/san/tao-bai-makex-2026.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/makex-2026.json.
#
# Chỉ lấy Ý TƯỞNG nhiệm vụ của đề MakeX. Đề bài, sân, số đo và luật chấm đều tự viết, không chép chữ hay ảnh sân.
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, goi_y, tron, net, chu, tru, tam = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru, W.tam
BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
CHANG, NAM = '16-luyen-de-makex', 2026
CAN_BIEN = W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable')
MAU = [('RED', '#DC2626', 'đỏ', 'red'), ('YELLOW', '#FACC15', 'vàng', 'yellow'), ('GREEN', '#16C016', 'xanh lá', 'green'), ('BLUE', '#2563EB', 'xanh dương', 'blue')]
NEN, LUOI, VACH = (38, 42, 54), (48, 53, 67), (222, 228, 238)       # sân tối, vạch sáng


def rgb(hexa):
    return tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))


def huong(goc, r):
    return round(r * math.sin(math.radians(goc)), 2), round(r * math.cos(math.radians(goc)), 2)


def nen(rong, dai):
    v = Ve(rong, dai, NEN)
    v.luoi(10, LUOI, 0.3)
    return v


def luu(so, ten, hang, san, bai, mau):
    ma = '%s/%d-%s' % (CHANG, NAM, ten)
    for thu in ('thu-thach', 'code-mau'):
        os.makedirs(os.path.join(W.k.k.GOC, thu, CHANG), exist_ok=True)
    W.k.luu_bai(ma, san, dict(bai, thuTu=10 * so, nguonGoc='Lấy ý từ một nhiệm vụ của đề MakeX %s %d. Đề bài, sân và luật chấm tự viết.' % (hang, NAM)), mau)


# ---------- 1. Inspire: phát vòng từ chồng vòng (ngăn xếp) ----------
def phat_vong():
    san = 'makex-2026-chong-vong'
    DAY, XA, YC = 1.394, 65, 38.5                     # bề dày vòng (200° của động cơ C), tâm sân tới góc, tâm sân tới chồng
    THU = [MAU[0], MAU[1], MAU[3], MAU[2]]          # từ trên xuống: đỏ, vàng, xanh dương, xanh lá
    v = nen(140, 140)
    v.hop(0, 0, 25, 25, (70, 78, 98))
    net(v, [(0, 0), (0, YC)], VACH, 1.2)
    v.hop(0, YC, 11, 11, VACH)
    v.hop(0, YC, 9.6, 9.6, NEN)
    for i, m in enumerate(THU):
        g = 45 + 90 * i
        x, y = huong(g, XA)
        net(v, [huong(g, 14), huong(g, XA - 14)], VACH, 1.2)
        v.hop(x, y, 27, 27, rgb(m[1]))
        v.hop(x, y, 25, 25, tuple(int(c * 0.35 + n * 0.65) for c, n in zip(rgb(m[1]), NEN)))
        v.hop(x, y, 8, 8, VACH)
        v.hop(x, y, 7, 7, rgb(m[1]))
    san_phang(san, 'Sân chồng vòng', 'Xe đứng ở ô giữa. Chồng bốn vòng ở phía trên, bốn góc sân là bốn khu phát màu đỏ, vàng, xanh dương, xanh lá theo chiều kim đồng hồ. Sân 140 cm × 140 cm có tường.', v.im, 0.2)
    thep = {'mass': 30, 'friction': 0.6, 'restitution': 0}
    vat = [dict(hop(0, YC, 3.2, 3.2, DAY, m[1], dict(thep), z0=round(DAY * (3 - i), 3)), magnetic=True, ten='vòng ' + m[2], tenEn=m[3] + ' ring') for i, m in enumerate(THU)]
    for i, m in enumerate(THU):
        x, y = huong(45 + 90 * i, 86)
        vat += [tru(x, y, 6, 1.5, m[1], 'fixed', ('đế trụ', 'tower base')), tru(x, y, 3, 9, m[1], 'fixed', ('trụ ' + m[2], m[3] + ' tower'), z0=1.5)]
    vg = {}
    for i, m in enumerate(THU):
        x, y = huong(45 + 90 * i, XA)
        vg['khu%d' % (i + 1)] = vung(x, y, 25, ten='khu ' + m[2], tenEn=m[3] + ' zone', an=True)
        vg['tam%d' % (i + 1)] = vung(x, y, 7, ten='ô tâm ' + m[2], tenEn=m[3] + ' centre', an=True)
    diem = [{'vatThe': i, 'vung': 'khu%d' % (i + 1), 'diem': 10} for i in range(4)] + [{'vatThe': i, 'vung': 'tam%d' % (i + 1), 'diem': 40} for i in range(4)]
    i = BIEN('i')
    ct = [['dongCoToi', 'C', 60, 850], ['datBien', 'i', 1],
          ['lap', 4, [['di', 23], ['dongCoToi', 'C', 60, ['-', 870, ['*', 200, i]]], ['dongCo', 'D', 100], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 23],
                      ['phai', ['-', ['*', 90, i], 45]], ['di', 50], ['dongCoToi', 'C', 60, 80], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 50],
                      ['trai', ['-', ['*', 90, i], 45]], ['tangBien', 'i', 1]]]]
    luu(1, 'i1-phat-vong-tu-chong', 'Inspire', san, {
        'tieuDe': 'Phát vòng từ chồng vòng', 'tieuDeEn': 'Deliver rings from the stack', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': vg, 'diemSo': diem,
        'hienTiaDo': False, 'soDo': ['quayThan', 'thoiGian'],
        'deBai': 'Robot là người đưa thư. Bốn **vòng thép** nằm **chồng lên nhau** ở phía trước xe. Từ trên xuống dưới: **đỏ, vàng, xanh dương, xanh lá**. Hãy đưa mỗi vòng về **khu cùng màu** ở góc sân.\n\n'
                 '**Tính điểm**: vòng nằm trong khu đúng màu được **10 điểm**. Vòng nằm trúng **ô nhỏ ở tâm** khu được **50 điểm**.\n\n'
                 '**Số đo** (xe ở giữa sân): đi thẳng **23 cm** thì nam châm ở ngay trên chồng vòng. Bốn khu nằm ở hướng **45°, 135°, 225°, 315°** tính theo chiều kim đồng hồ từ hướng ban đầu, theo thứ tự đỏ, vàng, xanh dương, xanh lá. Từ giữa sân đi **50 cm** thì nam châm ở ngay trên ô tâm.\n\n'
                 '**Động cơ C** nâng hạ nam châm, cao nhất là **850**. Khi chồng còn **4 vòng**, nam châm hút được vòng trên cùng ở góc **670**. Bớt một vòng thì phải hạ thấp thêm **200**. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả. Thả vòng xuống sàn ở góc **80**.',
        'nguyenLi': '**Ngăn xếp: vào sau, ra trước.** Chồng vòng chỉ cho lấy cái trên cùng. Vòng đặt xuống cuối cùng lại được lấy ra đầu tiên. Khoa học máy tính gọi cách cất này là **ngăn xếp** (stack). Nút "hoàn tác" cũng là một ngăn xếp: việc làm sau cùng được gỡ ra trước.\n\n'
                    '**Độ cao giảm đều.** Mỗi vòng dày 1,4 cm. Bánh răng quay 360° thì thanh trượt đi 2,51 cm, nên một vòng ứng với 360 × 1,4 : 2,51 ≈ **200°**. Lượt lấy thứ i, góc động cơ C là **870 − 200 × i**: 670, 470, 270, 70. Đây là hàm bậc nhất có hệ số âm.\n\n'
                    '**Hướng tăng đều.** Bốn góc sân cách nhau 90°, nên khu thứ i ở hướng **90 × i − 45**.\n\n'
                    '**Vì sao nam châm không nhấc cả chồng?** Lực hút giảm rất nhanh theo khoảng cách. Vòng thứ hai cách nam châm thêm 1,4 cm nên lực hút lên nó không thắng nổi trọng lượng.\n\n'
                    'Nói với học sinh: chồng đĩa trong bếp. Đĩa rửa xong sau cùng nằm trên cùng, và được lấy ra dùng đầu tiên.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 10, 'moTa': 'Ít nhất một vòng về đúng khu (10 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một vòng về đúng khu'},
            {'moTa': 'Cả bốn vòng trúng ô tâm (200 điểm)', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 200}]},
            {'moTa': 'Đủ 200 điểm, dùng vòng lặp và biến, tối đa 20 khối', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 200}, CAN_LAP, CAN_BIEN, khoi_toi_da(20)]},
        ],
        'goiY': goi_y('Vòng nào lấy được trước? Kể bằng lời một chuyến: tới chồng, hạ, hút, nâng, lùi, quay, đi, hạ, nhả, nâng, về chỗ cũ.',
                      'Vòng đỏ: C tới 850; đi 23; C tới **670**; D 100 %; chờ 0,5; C tới 850; lùi 23; phải 45; đi 50; C tới **80**; dừng D; chờ 0,5; C tới 850; lùi 50; trái 45.',
                      'Vòng vàng: chỉ đổi hai số. Góc C là 670 − 200 = 470, góc quay là 45 + 90 = 135. Vòng sau nữa thì sao?',
                      '**Lặp 4 lần** với biến i từ 1: hạ C tới **870 − 200 × i**, quay **90 × i − 45**. Cuối vòng lặp tăng i thêm 1.'),
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe đưa thư có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng hướng từng góc sân.',
        'xe': W.xe_nang('#0f766e'), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến i là lượt lấy. Mỗi lượt chồng thấp đi một vòng nên góc C giảm 200, còn khu phát nằm xa thêm 90° nên góc quay tăng 90.',
        'sao': 3,
    })


# ---------- 2. Inspire: giải mã địa chỉ (mã dịch, đồng hồ 4 số) ----------
def giai_ma():
    san = 'makex-2026-ma-dich'
    COT, YN = [-60, -20, 20, 60], 50
    v = nen(200, 160)
    v.hop(0, 0, 200, 26, (104, 112, 132))
    v.hop(COT[0], YN, 24, 24, (120, 100, 40))
    v.hop(COT[0], YN, 21, 21, NEN)
    chu(v, COT[0], YN + 19, 'KHÓA', (250, 214, 90), 5)
    for n, (c, m) in enumerate(zip(COT, MAU)):
        net(v, [(c, -13), (c, 13)], VACH, 0.5)
        if n:
            v.hop(c, YN, 9, 9, (70, 70, 78))
            chu(v, c, YN + 19, 'GÓI %d' % n, VACH, 5)
        v.hop(c, -YN, 21, 21, VACH)
        v.hop(c, -YN, 18.6, 18.6, (70, 78, 98))
        chu(v, c, -YN - 18, str(n), VACH, 8)
        tron(v, 86, 9 - 6 * n, 2.4, rgb(m[1]))          # bảng màu – số ở mép phải
        chu(v, 92, 9 - 6 * n, str(n), (255, 255, 255), 4)
    san_phang(san, 'Trạm giải mã', 'Hàng trên có thẻ khóa ở cột 0 và ba gói tin ở cột 1, 2, 3. Hàng dưới là bốn hộp thư đánh số 0, 1, 2, 3. Các cột cách nhau 40 cm, lối đi ở giữa. Sân 200 cm × 160 cm có tường.', v.im, 0.2)

    ban = []
    for khoa, dia_chi in ((1, (2, 0, 3)), (2, (3, 1, 0)), (3, (0, 2, 1)), (2, (1, 3, 2))):
        m = MAU[khoa]
        vat = [tru(COT[0], YN, 4.6, 3.6, m[1], 'fixed', ('thẻ khóa ' + m[2], m[3] + ' key'))]
        for j, d in enumerate(dia_chi):
            m = MAU[(d + khoa) % 4]
            vat.append(tru(COT[j + 1], YN, 4.6, 3.6, m[1], W.KEO_DUOC, ('gói %d (%s)' % (j + 1, m[2]), 'packet %d (%s)' % (j + 1, m[3]))))
        ban.append({'vatThe': vat, 'diemSo': [{'vatThe': j + 1, 'vung': 'hop%d' % d, 'diem': 20} for j, d in enumerate(dia_chi)]})
    vg = {'hop%d' % n: vung(c, -YN, 18, ten='hộp thư %d' % n, tenEn='mailbox %d' % n, an=True) for n, c in enumerate(COT)}
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả ba gói vào đúng hộp thư (60 điểm)'}]
    xet = [['datBien', 'số', 3]]
    for n in (2, 1, 0):
        xet = [['neu', ['mau', 'GIUA', MAU[n][0]], [['datBien', 'số', n]], xet]]
    ct = [GIO, ['toc', 70], ['datBien', 'ô', 0], ['datBien', 'cột', 1], ['di', 24], ['goi', 'đọc số'], ['datBien', 'khóa', BIEN('số')], ['lui', 24],
          ['lap', 3, [['goi', 'tới cột', BIEN('cột')], ['di', 24], ['goi', 'đọc số'], ['di', 9], HA, ['lui', 33],
                      ['datBien', 'hộp', ['-', BIEN('số'), BIEN('khóa')]], ['neu', ['<', BIEN('hộp'), 0], [['tangBien', 'hộp', 4]]],
                      ['goi', 'tới cột', BIEN('hộp')], ['phai', 180], ['di', 36], GIO, ['lui', 36], ['phai', 180], ['tangBien', 'cột', 1]]],
          ['dinhNghia', 'đọc số', xet],
          ['dinhNghia', 'tới cột', [['phai', 90], ['di', ['*', 40, ['-', BIEN('n'), BIEN('ô')]]], ['trai', 90], ['datBien', 'ô', BIEN('n')]], ['n']]]
    luu(2, 'i2-giai-ma-dia-chi', 'Inspire', san, {
        'tieuDe': 'Giải mã địa chỉ gói tin', 'tieuDeEn': 'Decode the packet address', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ban, 'vung': vg, 'diemSo': ban[0]['diemSo'],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Ba **gói tin** phải về đúng **hộp thư** số 0, 1, 2, 3 ở hàng dưới. Màu của gói cho biết địa chỉ, nhưng người gửi đã **mã hóa** để kẻ gian không đọc được. Mỗi gói đúng hộp được **20 điểm**.\n\n'
                 '**Bảng màu và số**: đỏ = **0**, vàng = **1**, xanh lá = **2**, xanh dương = **3**.\n\n'
                 '**Cách người gửi mã hóa**: lấy số hộp thư **cộng** với số của **thẻ khóa**. Quá 3 thì quay lại từ 0, giống kim đồng hồ chỉ có bốn số. Ví dụ thẻ khóa là 2, hộp thư là 3: đếm thêm hai bước 3 → 0 → **1**, nên gói mang màu vàng.\n\n'
                 'Bạn phải làm **ngược lại** để tìm hộp thư. Mỗi lần bấm Chạy, thẻ khóa và các gói lại **đổi màu**.\n\n'
                 '**Số đo**: các cột cách nhau **40 cm**. Xe đứng ở lối giữa, ngay cột 0, trước mặt là **thẻ khóa** (thẻ gắn chặt, không mang đi). Hàng gói cách lối giữa **50 cm** về phía trước, hàng hộp thư cách **50 cm** về phía sau.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Đi tới **24 cm** thì cảm biến màu thấy rõ màu, đi thêm **9 cm** thì gói nằm gọn trong lồng.',
        'nguyenLi': '**Mã dịch chuyển.** Cộng cùng một số khóa vào mọi địa chỉ là cách mã hóa mang tên Caesar, vị tướng La Mã dịch mỗi chữ cái đi 3 chỗ. Muốn giải mã thì làm phép tính ngược: **trừ** khóa.\n\n'
                    '**Phép tính trên đồng hồ.** Chỉ có bốn số 0, 1, 2, 3 xếp thành vòng tròn. Trừ mà ra số âm thì cộng thêm 4, tức là đi đủ một vòng. Ví dụ màu vàng (1), khóa 2: 1 − 2 = −1, thêm 4 được **3**. Toán học gọi đây là phép tính **theo môđun 4**. Đồng hồ treo tường tính theo môđun 12: 10 giờ thêm 5 tiếng là 3 giờ.\n\n'
                    '**Mã này có an toàn không?** Không. Chỉ có 4 khóa nên kẻ gian thử hết trong chốc lát. Mã trên điện thoại ngày nay có số khóa nhiều tới mức mọi máy tính cộng lại cũng không thử hết được.\n\n'
                    '**Cảm biến màu** chiếu ánh sáng trắng rồi đo phần đỏ, lục, lam dội về. Chương trình đổi màu thành số, từ đó về sau chỉ làm toán.\n\n'
                    'Nói với học sinh: hai bạn hẹn nhau "cứ nói giờ thì cộng thêm 2". Nghe "7 giờ", bạn tự trừ 2 là biết 5 giờ, còn người nghe lén thì tới muộn.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Ít nhất một gói vào đúng hộp thư (20 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một gói vào đúng hộp thư'},
            {'moTa': 'Cả ba gói vào đúng hộp thư', 'dieuKien': du},
            {'moTa': 'Cả ba gói đúng, có vòng lặp và khối tự tạo, trong 200 giây', 'dieuKien': du + [CAN_LAP, CAN_KHOI_RIENG, {'loai': 'thoiGianDuoi', 'giay': 200}]},
        ],
        'goiY': goi_y('Làm ra giấy trước. Khóa là xanh lá (2), gói màu xanh dương (3): hộp thư số mấy? Gói màu đỏ (0) thì sao?',
                      'Đọc màu thành số là việc phải làm **bốn lần** (thẻ khóa và ba gói). Tạo khối riêng **đọc số** gồm các khối nếu, kết quả cất vào biến **số**.',
                      'Đi 24, đọc số, đặt **khóa** = số, lùi 24. Với mỗi gói: đặt **hộp** = số − khóa, **nếu hộp < 0 thì tăng hộp thêm 4**.',
                      'Lấy gói: đi 24, đọc số, đi 9, hạ lồng, lùi 33. Đặt gói: phải 180, đi 36, giơ lồng, lùi 36, phải 180. Khối **tới cột (n)**: phải 90, đi 40 × (n − ô), trái 90, đặt ô = n.'),
        'thoiGianToiDa': 260,
    }, {
        'tenXe': 'Xe đưa thư: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa nằm trên mũi, nhìn chúc xuống nên thấy thẻ khóa và gói tin trước khi lồng trùm lên.',
        'xe': W.xe_long('#4338ca', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Khối "đọc số" đổi màu thành số từ 0 đến 3. Đọc thẻ khóa một lần, rồi với mỗi gói lấy số của gói trừ khóa, âm thì cộng 4, ra số hộp thư.',
        'sao': 3,
    })


# ---------- 3. Starter: quay kim giải mã (tiếp tuyến, góc ở tâm) ----------
def quay_kim():
    san = 'makex-2026-kim-giai-ma'
    R, PHI, LAY, DAI = 22, -40, 20, 26              # bán kính đường xe chạy, hướng của điểm chạm kim, đoạn lấy đà, chiều dài kim
    px, py = huong(PHI, R)
    dx, dy = huong(PHI + 90, LAY)
    bd = {'x': round(px - dx, 2), 'y': round(py - dy, 2), 'goc': PHI + 90}
    v = nen(130, 130)
    tron(v, 0, 0, 41, VACH)
    tron(v, 0, 0, 39.8, NEN)
    tron(v, 0, 0, R + 0.5, (250, 204, 21))
    tron(v, 0, 0, R - 0.5, NEN)
    net(v, [(bd['x'], bd['y']), (px, py)], (250, 204, 21), 1)
    for g, m in ((0, None), (90, MAU[0]), (180, MAU[2]), (270, MAU[3])):
        net(v, [huong(g, 27), huong(g, 39)], rgb(m[1]) if m else VACH, 7)
        x, y = huong(g, 50)
        chu(v, x, y, '%d°' % g, rgb(m[1]) if m else VACH, 7)
    v.hop(bd['x'], bd['y'], 11, 11, VACH)
    san_phang(san, 'Mặt đồng hồ giải mã', 'Kim cam quay quanh trục ở tâm sân, lúc đầu chỉ lên trên (0°). Vòng vàng bán kính 22 cm là đường xe chạy. Bốn vạch ngoài ghi 0°, 90° (đỏ), 180° (xanh lá), 270° (xanh dương). Sân 130 cm × 130 cm có tường.', v.im, 0.2)
    vat = [{'type': 'compound', 'position': [0, 0, 0], 'ten': 'kim giải mã', 'tenEn': 'decoder pointer', 'objects': [
        {'type': 'cylinder', 'position': [0, 0, 0.5], 'size': [1, 5], 'color': '#475569', 'physicsOptions': {'mass': 0, 'friction': 0.5, 'restitution': 0}},
        {'type': 'hinge', 'position': [0, 0, 3], 'size': [2, 1, 0], 'rotation': [0, 0, 0], 'hide': True, 'physicsOptions': False, 'objects': [
            {'type': 'compound', 'objects': [
                {'type': 'box', 'position': [0, DAI / 2 - 1, 0], 'size': [2, DAI, 3.4], 'color': '#EA580C',
                 'physicsOptions': {'mass': 60, 'friction': 0.2, 'restitution': 0, 'dampLinear': 0.95, 'dampAngular': 0.99999}}]}]}]}]
    ban = []
    for g, m in ((90, MAU[0]), (180, MAU[2]), (270, MAU[3])):
        x, y = huong(g, DAI / 2 - 1)
        ban.append({'vatThe': [dict(tam(bd['x'], bd['y'], 8, 8, m[1]), ten='thẻ ' + m[2], tenEn=m[3] + ' tag')], 'vung': {'dich': {'x': x, 'y': y}}})
    x, y = huong(90, DAI / 2 - 1)
    dung = {'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'dich', 'moTa': 'Kim chỉ đúng góc ghi trên thẻ'}
    chon = ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'góc', 90]], [['neu', ['mau', 'GIUA', 'GREEN'], [['datBien', 'góc', 180]], [['datBien', 'góc', 270]]]]]
    ct = [['toc', 40], chon, ['di', 20], ['goc0'], ['banh', 34, 20], ['cho', ['>', ['goc'], ['-', BIEN('góc'), 5]]], ['dung'], ['lui', 15]]
    luu(3, 's1-quay-kim-giai-ma', 'Starter', san, {
        'tieuDe': 'Quay kim giải mã', 'tieuDeEn': 'Turn the decoder pointer', 'cheDo': 'nang-cao',
        'viTriBatDau': bd, 'vatThe': vat, 'bienThe': ban,
        'vung': {'dich': vung(x, y, 5, ten='góc ghi trên thẻ', tenEn='angle on the tag', an=True)},
        'hienTiaDo': False, 'soDo': ['mauGiua', 'quayThan', 'thoiGian'],
        'deBai': 'Trạm thu tín hiệu có một **kim cam** quay quanh trục ở tâm sân, lúc đầu chỉ **0°** (hướng lên trên). Xe đang đứng trên một **thẻ màu**. Hãy đọc thẻ rồi đẩy kim quay **theo chiều kim đồng hồ** tới đúng góc:\n\n'
                 '**đỏ** là **90°**, **xanh lá** là **180°**, **xanh dương** là **270°**. Mỗi lần bấm Chạy, thẻ lại **đổi màu**.\n\n'
                 '**Số đo**: đi thẳng **20 cm** thì mũi xe **vừa chạm** kim. Lúc đó xe nằm trên **vòng tròn vàng** bán kính **22 cm** và hướng xe **tiếp xúc** với vòng tròn. Chạy tiếp theo vòng tròn thì mũi xe đẩy kim quay theo.\n\n'
                 'Hai bánh xe cách nhau **11,4 cm**, xe chạy vòng về bên phải. Bánh nào phải chạy nhanh hơn, và nhanh gấp mấy lần?\n\n'
                 'Kim chỉ được lệch khoảng **10°**. Đẩy xong nhớ **lùi xe ra** để không chạm kim.',
        'nguyenLi': '**Hai bánh đi hai vòng tròn đồng tâm.** Xe chạy trên vòng bán kính 22 cm. Bánh trái ở phía ngoài đi vòng bán kính 22 + 5,7 = 27,7 cm. Bánh phải ở phía trong đi vòng bán kính 22 − 5,7 = 16,3 cm. Hai bánh đi hết vòng trong cùng thời gian, nên tốc độ tỉ lệ với bán kính: 27,7 : 16,3 = **1,7**. Đặt bánh trái 34 %, bánh phải 20 % là đúng tỉ số đó.\n\n'
                    '**Xe quay bao nhiêu, kim quay bấy nhiêu.** Trên đường tròn, hướng xe luôn vuông góc với bán kính (**tiếp tuyến**). Bán kính quay 90° thì hướng xe cũng quay 90°. Vì vậy con quay hồi chuyển trên xe đo được luôn góc của kim, dù xe không nhìn thấy kim.\n\n'
                    '**Quán tính.** Ra lệnh dừng rồi, kim và xe còn trôi thêm một chút. Muốn dừng ở 90° thì ra lệnh sớm vài độ.\n\n'
                    '**Độ dài cung** xe đi: π × 22 × góc : 180. Góc 90° là 34,6 cm, góc 270° là 103,7 cm.\n\n'
                    'Nói với học sinh: hai bạn nắm tay đi vòng quanh cột cờ. Bạn phía ngoài phải bước nhanh hơn thì hai người mới thẳng hàng.',
        'mucTieu': [dung],
        'sao': [
            {'moTa': 'Kim chỉ đúng góc ghi trên thẻ'},
            {'moTa': 'Kim chỉ đúng góc, xe không chạm tường, xong trong 45 giây', 'dieuKien': [W.KHONG_CHAM, {'loai': 'thoiGianDuoi', 'giay': 45}]},
            {'moTa': 'Dùng khối đọc góc quay và biến, tối đa 14 khối', 'dieuKien': [W.can(['sra_goc_quay'], 'góc quay', 'heading angle'), CAN_BIEN, khoi_toi_da(14)]},
        ],
        'goiY': goi_y('Có hai việc: đổi màu thẻ thành một góc, rồi quay kim tới góc đó. Làm việc thứ hai trước với góc 90°.',
                      'Đi 20, đặt lại góc quay về 0, cho bánh trái chạy **34 %**, bánh phải **20 %**. Xe chạy vòng và đẩy kim. Khi nào thì dừng?',
                      'Dùng khối **chờ đến khi góc quay > góc − 5**, rồi dừng, rồi lùi 15.',
                      'Đầu chương trình: nếu thấy đỏ thì đặt **góc** = 90; không thì nếu thấy xanh lá, đặt góc = 180; không thì góc = 270.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe quay kim có mắt màu dưới gầm',
        'giaiThichXe': 'Cảm biến màu dưới gầm đọc thẻ ngay chỗ xuất phát. Con quay hồi chuyển đo góc xe đã quay, cũng là góc của kim. Mũi phẳng đẩy kim.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [W.XE_GYRO], 'son': {'khung': '#b45309'}}, 'chuongTrinh': ct,
        'giaiThichCode': 'Đọc thẻ và cất góc vào biến. Bánh trái nhanh gấp 1,7 lần bánh phải nên xe chạy đúng vòng tròn 22 cm, chờ con quay đo đủ góc thì dừng và lùi ra.',
        'sao': 3,
    })


# ---------- 4. Starter: đổi chỗ khối dữ liệu (biến tạm, hoán vị) ----------
def doi_cho():
    san = 'makex-2026-doi-khoi'
    COT, Y0, YK = [-60, -30, 0, 30, 60], -20, 25
    XANH, DO = '#2563EB', '#DC2626'
    v = nen(170, 110)
    v.hop(-45, YK, 50, 22, (30, 58, 118))
    v.hop(0, YK, 20, 22, (70, 78, 98))
    v.hop(45, YK, 50, 22, (112, 34, 40))
    v.hop(0, Y0, 140, 14, (70, 78, 98))
    for n, c in enumerate(COT):
        v.hop(c, YK, 11, 11, VACH)
        v.hop(c, YK, 9.4, 9.4, NEN)
        net(v, [(c, Y0), (c, YK - 6)], VACH, 0.5)
        chu(v, c, Y0 - 15, str(n), VACH, 7)
    for x, s in ((-45, 'KHO'), (45, 'TRẠM')):
        chu(v, x, YK + 17, s, VACH, 6)
    san_phang(san, 'Kho và trạm trao đổi', 'Năm ô thẳng hàng đánh số 0 đến 4, cách nhau 30 cm. Ô 0, 1 là kho; ô 2 để trống; ô 3, 4 là trạm trao đổi. Lối đi của xe ở phía dưới. Sân 170 cm × 110 cm có tường.', v.im, 0.2)
    vat = [dict(hop(COT[n], YK, 3.4, 3.4, 3.5, m, dict(W.NANG_DUOC)), magnetic=True, ten='khối %s %d' % (t, s), tenEn='%s cube %d' % (e, s))
           for n, m, t, e, s in ((0, DO, 'đỏ', 'red', 1), (1, DO, 'đỏ', 'red', 2), (3, XANH, 'xanh', 'blue', 1), (4, XANH, 'xanh', 'blue', 2))]
    vg = {'o%d' % n: vung(c, YK, 10, ten='ô %d' % n, tenEn='slot %d' % n, an=True) for n, c in enumerate(COT)}
    diem = [{'vatThe': [2, 3], 'vung': 'o%d' % n, 'diem': 30} for n in (0, 1)] + [{'vatThe': [0, 1], 'vung': 'o%d' % n, 'diem': 20} for n in (3, 4)]
    toi = lambda t: [['phai', 90], ['di', ['*', 30, ['-', BIEN(t), BIEN('ô')]]], ['trai', 90], ['datBien', 'ô', BIEN(t)], ['di', 30]]
    chuyen = toi('từ') + [['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 30]] + \
        toi('đến') + [['dongCoToi', 'C', 60, 360], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 30]]
    ct = [['toc', 70], ['dongCoToi', 'C', 60, 850], ['datBien', 'ô', 0]] + [['goi', 'chuyển', a, b] for a, b in ((0, 2), (3, 0), (1, 3), (4, 1), (2, 4))] + \
        [['dinhNghia', 'chuyển', chuyen, ['từ', 'đến']]]
    du = [{'loai': 'diemToiThieu', 'diem': 100, 'moTa': 'Hai khối xanh ở kho, hai khối đỏ ở trạm (100 điểm)'}]
    luu(4, 's2-doi-cho-khoi-du-lieu', 'Starter', san, {
        'tieuDe': 'Đổi chỗ khối dữ liệu', 'tieuDeEn': 'Swap the data cubes', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': Y0, 'goc': 0}, 'vatThe': vat, 'vung': vg, 'diemSo': diem,
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Dữ liệu bị để lẫn! Hai **khối đỏ** của đội bạn đang nằm trong **kho** của mình (ô 0 và 1). Hai **khối xanh** của mình lại nằm ở **trạm trao đổi** (ô 3 và 4). Hãy **đổi chỗ** chúng.\n\n'
                 '**Tính điểm**: mỗi khối xanh về kho được **30 điểm**, mỗi khối đỏ sang trạm được **20 điểm**. Khối cùng màu thì ở ô nào trong khu cũng được.\n\n'
                 '**Mỗi ô chỉ chứa một khối**, và xe chỉ mang được **một khối** mỗi lần. May là **ô 2** đang trống.\n\n'
                 '**Số đo**: năm ô cách nhau **30 cm**. Xe đứng ở lối đi, ngay cột 0. Đi thẳng **30 cm** thì nam châm ở ngay trên ô. **Động cơ C** nâng hạ nam châm: **850** là cao nhất, **360** là vừa chạm nắp khối trên sàn. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả.\n\n'
                 'Trước khi lập trình, lấy đồng xu ra thử: cần ít nhất **mấy lần chuyển**?',
        'nguyenLi': '**Muốn đổi chỗ phải có chỗ tạm.** Hai cốc đầy nước cam và sữa, muốn đổi cho nhau thì cần cốc thứ ba. Trong lập trình cũng vậy: đổi giá trị hai biến a và b phải dùng **biến tạm**. Viết "a = b" rồi "b = a" thì giá trị cũ của a đã mất.\n\n'
                    '**Đổi từng cặp tốn 6 lần chuyển**: mỗi cặp 3 lần (ra ô tạm, sang chỗ mới, từ ô tạm về). **Nối hai cặp thành một vòng thì chỉ cần 5**: khối đỏ thứ nhất ra ô tạm, rồi mỗi lần chuyển đều đưa một khối thẳng tới chỗ cuối cùng của nó, vào đúng ô vừa trống.\n\n'
                    '**Vì sao không thể ít hơn 5?** Bốn khối đều phải rời chỗ, nên cần ít nhất 4 lần. Lần chuyển đầu tiên chỉ có thể vào ô 2, mà ô 2 không phải chỗ cuối cùng của khối nào, nên khối đó phải chuyển thêm lần nữa: 4 + 1 = **5**.\n\n'
                    '**Khối tự tạo có hai tham số** "chuyển (từ, đến)" gói 19 lệnh vào một cái tên. Nhờ vậy ta nghĩ về cách đổi chỗ, không phải về động cơ.\n\n'
                    'Nói với học sinh: trò chơi xếp hình trượt 15 ô cũng chỉ chơi được vì có một ô trống.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Ít nhất một khối xanh về kho (30 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất một khối xanh về kho'},
            {'moTa': 'Đổi chỗ xong cả bốn khối (100 điểm)', 'dieuKien': du},
            {'moTa': 'Đủ 100 điểm, có khối tự tạo, đường đi không quá 1150 cm', 'dieuKien': du + [CAN_KHOI_RIENG, {'loai': 'quangDuongToiDa', 'cm': 1150}]},
        ],
        'goiY': goi_y('Ô nào đang trống? Chuyển một khối vào đó thì ô nào trống tiếp theo, và khối nào nên vào ô vừa trống?',
                      'Lấy khối ở trước mặt: C tới 850; đi 30; C tới 360; D 100 %; C tới 850; lùi 30. Đặt: đi 30; C tới 360; dừng D; chờ 0,5; C tới 850; lùi 30.',
                      'Tạo khối **chuyển (từ, đến)**. Sang cột n: phải 90, đi 30 × (n − ô), trái 90, đặt ô = n. Đi số âm thì xe lùi.',
                      'Năm lần chuyển: **0 → 2, 3 → 0, 1 → 3, 4 → 1, 2 → 4**.'),
        'thoiGianToiDa': 300,
    }, {
        'tenXe': 'Xe chuyển khối có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 90°.',
        'xe': W.xe_nang('#1d4ed8'), 'chuongTrinh': ct,
        'giaiThichCode': 'Khối "chuyển (từ, đến)" lấy khối ở ô "từ", đặt vào ô "đến". Khối đỏ đầu tiên ra ô tạm số 2, sau đó mỗi lần chuyển lấp đúng ô vừa trống.',
        'sao': 3,
    })


# ---------- 5. Explorer: 30 giây tự động (chọn việc theo điểm trên giây) ----------
def ba_muoi_giay():
    san = 'makex-2026-30-giay'
    # hướng, quãng xe phải đi, điểm, màu
    VIEC = [(0, 65, 40, '#FACC15', 'vàng', 'yellow'), (60, 25, 20, '#16A34A', 'xanh lá', 'green'), (120, 50, 15, '#DC2626', 'đỏ', 'red'),
            (180, 30, 20, '#2563EB', 'xanh dương', 'blue'), (240, 85, 30, '#9333EA', 'tím', 'purple'), (300, 20, 10, '#F97316', 'cam', 'orange')]
    v = nen(240, 240)
    tron(v, 0, 0, 13, (70, 78, 98))
    vat, vg, diem = [], {}, []
    for i, (g, s, d, m, t, e) in enumerate(VIEC):
        net(v, [huong(g, 14), huong(g, s + 8)], VACH, 0.8)
        x, y = huong(g, s + 16)
        tron(v, x, y, 9, rgb(m))
        tron(v, x, y, 7.8, tuple(int(c * 0.4 + n * 0.6) for c, n in zip(rgb(m), NEN)))
        chu(v, *huong(g, s + 16), str(d), VACH, 6)
        chu(v, *(a + b for a, b in zip(huong(g, 21), huong(g + 90, 9))), str(s), (250, 214, 90), 4.5)
        x0, y0 = huong(g, 21)
        vat.append(dict(hop(x0, y0, 5, 5, 4, m, {'mass': 30, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.8}), rotationMode='degrees', rotation=[0, g, 0],
                        ten='vệ tinh ' + t, tenEn=e + ' satellite'))
        vg['v%d' % (i + 1)] = vung(x, y, 13, ten='quỹ đạo ' + t, tenEn=e + ' orbit', an=True)
        diem.append({'vatThe': i, 'vung': 'v%d' % (i + 1), 'diem': d})
    san_phang(san, 'Sáu quỹ đạo', 'Xe đứng giữa sân, sáu vệ tinh màu quanh xe cách nhau 60°. Vòng tròn cùng màu ở cuối mỗi đường là quỹ đạo, ghi số điểm. Số vàng cạnh đường là số xentimét xe phải đi. Sân 240 cm × 240 cm có tường.', v.im, 0.2)
    ct = [['di', 65], ['lui', 65], ['phai', 60], ['di', 25], ['lui', 25], ['phai', 120], ['di', 30], ['lui', 30]]
    luu(5, 'x1-ba-muoi-giay-tu-dong', 'Explorer', san, {
        'tieuDe': 'Ba mươi giây tự động', 'tieuDeEn': 'Thirty autonomous seconds', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': vg, 'diemSo': diem, 'ketThucSauGiay': 30,
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Trận đấu mở màn bằng phần **tự động**: robot tự chạy, không ai được điều khiển, và đúng **30 giây** là hết giờ. Quanh xe có sáu **vệ tinh**. Đẩy vệ tinh nằm gọn vào **quỹ đạo cùng màu** thì được số điểm ghi trong vòng tròn.\n\n'
                 + '\n'.join('**%d°** · %s: xe đi **%d cm**, được **%d điểm**.\n' % (g, t, s, d) for g, s, d, m, t, e in VIEC) +
                 '\nGóc tính theo chiều kim đồng hồ từ hướng xe lúc đầu. Đẩy đúng số xentimét đó thì vệ tinh nằm giữa quỹ đạo. Muốn đẩy cái tiếp theo, xe phải **lùi về giữa sân** rồi quay.\n\n'
                 '**Không đủ giờ để làm hết.** Bạn chọn vệ tinh nào, và làm theo thứ tự nào?',
        'nguyenLi': '**Điểm trên giây.** Có giới hạn thời gian thì không so điểm mà so **điểm chia cho thời gian**. Vệ tinh tím được 30 điểm nhưng cả đi lẫn về dài 170 cm. Vệ tinh xanh lá chỉ 20 điểm mà cả đi lẫn về có 50 cm, nên mỗi giây bỏ ra đáng giá hơn.\n\n'
                    '**Mỗi việc đều có phần thời gian cố định.** Dù đường ngắn, xe vẫn phải tăng tốc, phanh lại, lùi về và quay. Vì thế vệ tinh gần nhất chưa chắc là món hời nhất.\n\n'
                    '**Việc cuối cùng không cần đường về.** Hết giờ thì xe đứng đâu cũng được. Vì vậy cùng một nhóm vệ tinh, đổi thứ tự là đổi tổng thời gian.\n\n'
                    '**Bài toán cái túi.** Chọn đồ bỏ vào túi có sức chứa giới hạn sao cho tổng giá trị lớn nhất là một bài toán nổi tiếng của toán và tin học. Ở đây cái túi là 30 giây.\n\n'
                    'Nói với học sinh: còn 10 phút là nộp bài kiểm tra. Bạn làm hai câu dễ mỗi câu 2 điểm trước, hay lao vào câu khó 3 điểm mà có khi không kịp xong?',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Được ít nhất 30 điểm trong 30 giây'}],
        'sao': [
            {'moTa': 'Được ít nhất 30 điểm trong 30 giây'},
            {'moTa': 'Được ít nhất 60 điểm', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 60}]},
            {'moTa': 'Được ít nhất 80 điểm', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 80}]},
        ],
        'goiY': goi_y('Chạy thử một vệ tinh rồi xem bảng số đo: đi và về mất bao nhiêu giây? Lập bảng sáu dòng: điểm, thời gian, điểm chia thời gian.',
                      'Vàng (40 điểm) đáng làm dù ở xa. Đỏ và tím thì xa mà điểm trên giây thấp. Trong ba vệ tinh gần, hai cái nào nhiều điểm hơn?',
                      'Vàng, xanh lá, xanh dương là 40 + 20 + 20 = **80 điểm**. Đi 65, lùi 65, phải 60, đi 25, lùi 25, phải 120, đi 30.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe đẩy vệ tinh mũi phẳng', 'giaiThichXe': 'Mũi xe phẳng đẩy vệ tinh đi thẳng. Con quay giúp quay đúng 60° và 120°.',
        'xe': W.xe_mui_phang('#334155'), 'chuongTrinh': ct,
        'giaiThichCode': 'Ba vệ tinh có điểm trên giây cao nhất là vàng, xanh lá, xanh dương, tổng 80 điểm. Hướng của chúng là 0°, 60°, 180° nên xe chỉ quay về một phía.',
        'sao': 3,
    })


for f in (phat_vong, giai_ma, quay_kim, doi_cho, ba_muoi_giay):
    f()
