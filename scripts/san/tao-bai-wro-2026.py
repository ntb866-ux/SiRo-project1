# Sinh 4 bài mùa 2026 của chặng 11 "Luyện đề WRO": nối dây loa, xếp nốt nhạc (Elementary);
# dựng lại ba tháp cổ, quét đường lát gạch (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2026.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2026.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os, random

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, goi_y, tron, net, chu, tru = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru
BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
NAM = 2026


# ---------- Elementary 1. Nối dây loa: hai bên đối xứng ----------
def noi_day_loa():
    san = 'wro-2026-san-khau'
    YS, YD, XD, XC, XL = 40, -45, 35, 70, 66      # hàng thiết bị, hàng xe, ô đặt, cuộn dây, loa
    v = Ve(210, 140, (92, 98, 110))
    for i in range(-10, 11):
        v.hop(i * 10, 0, 0.3, 140, (84, 90, 102))
    v.hop(0, 45, 210, 50, (139, 94, 60))
    for j in range(5):
        v.hop(0, 24 + j * 10, 210, 0.4, (118, 78, 48))
    for x, m in ((-80, (214, 88, 160)), (-40, (88, 170, 214)), (40, (240, 176, 60)), (80, (120, 200, 120))):
        tron(v, x, 0, 9, tuple(int(c * 0.35 + 92 * 0.65) for c in m))
    for s in (-1, 1):
        net(v, [(s * 9, YS), (s * (XL - 8), YS)], (60, 60, 66), 1.2)
        v.hop(s * XD, YS, 17, 17, (196, 200, 206))
        v.hop(s * XD, YS, 14, 14, (226, 229, 233))
        tron(v, s * XC, YD, 6, (250, 214, 90))
    v.hop(0, YD, 26, 26, (70, 120, 210))
    v.hop(0, YD, 23, 23, (92, 98, 110))
    san_phang(san, 'Sân khấu ngoài trời', 'Sân khấu gỗ ở phía trên, hai loa hai bên, ampli ở giữa. Ô xám giữa ampli và mỗi loa là chỗ đặt cuộn dây. Sân 210 cm × 140 cm có tường, trái phải đối xứng qua trục dọc giữa sân.', v.im, 0.2)
    den, vat_nang = '#1F2937', {'mass': 100, 'friction': 0.8, 'restitution': 0}
    vat = [tru(s * XC, YD, 4.6, 3, m, W.KEO_DUOC, ('cuộn dây ' + t, e + ' cable')) for s, m, t, e in ((1, '#E11D48', 'phải', 'right'), (-1, '#0EA5E9', 'trái', 'left'))]
    vat += [dict(hop(s * XL, YS, 12, 10, 20, den, dict(vat_nang)), ten='loa ' + t, tenEn=e + ' speaker') for s, t, e in ((1, 'phải', 'right'), (-1, 'trái', 'left'))]
    vat.append(dict(hop(0, YS, 16, 10, 10, '#374151', dict(vat_nang)), ten='ampli', tenEn='amplifier'))
    dat = lambda s, t, e: vung(s * XD, YS, 14, ten='ô xám bên ' + t, tenEn=e + ' grey square', an=True)
    ca_hai = [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Đặt đúng cả hai cuộn dây (30 điểm)'}]
    ct = [GIO, ['toc', 60], ['datBien', 'bên', 1],
          ['lap', 2, [['phai', ['*', 90, BIEN('bên')]], ['di', 53], HA, ['lui', 18], ['trai', ['*', 90, BIEN('bên')]], ['di', 68], GIO, ['lui', 68],
                      ['trai', ['*', 90, BIEN('bên')]], ['di', 35], ['phai', ['*', 90, BIEN('bên')]], ['datBien', 'bên', ['*', -1, BIEN('bên')]]]]]
    W.luu_wro(NAM, 'e', 1, 'noi-day-loa', san, {
        'tieuDe': 'Nối dây loa cho sân khấu', 'tieuDeEn': 'Wire up the stage speakers', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': YD, 'goc': 0}, 'vatThe': vat, 'vung': {'phai': dat(1, 'phải', 'right'), 'trai': dat(-1, 'trái', 'left')},
        'diemSo': [{'vatThe': 0, 'vung': 'phai', 'diem': 15}, {'vatThe': 1, 'vung': 'trai', 'diem': 15}],
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Buổi diễn sắp bắt đầu mà loa chưa có dây! Hãy mang **hai cuộn dây** vào hai **ô xám** nằm giữa ampli và loa. Mỗi cuộn đặt đúng ô được **15 điểm**. Đừng đụng vào **loa** và **ampli**.\n\n'
                 'Cuộn **đỏ** nằm bên phải, đặt vào ô xám bên phải. Cuộn **xanh** nằm bên trái, đặt vào ô xám bên trái.\n\n'
                 '**Số đo** (tính từ chỗ xe đứng): cuộn dây ở ngang xe, cách **70 cm**. Ô xám cách trục giữa sân **35 cm** và cao hơn hàng xe **85 cm**.\n\n'
                 'Xe có **cánh tay mang lồng**, động cơ cổng **C**: quay tới góc **80** là giơ lên, góc **0** là hạ xuống trùm lấy cuộn dây. Tâm lồng ở trước trục bánh xe **17 cm**. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.\n\n'
                 'Hai bên sân khấu giống nhau như soi gương. Bạn có phải viết hai lần không?',
        'nguyenLi': 'Sân khấu có **trục đối xứng** là đường dọc giữa sân. Phép đối xứng trục giữ nguyên mọi **độ dài** nhưng **đổi chiều quay**: quay phải soi gương thành quay trái. Vì vậy đường đi bên trái có cùng các số xentimét với bên phải, chỉ các góc quay đổi dấu.\n\n'
                    'Quay phải một góc **âm** chính là quay trái. Vì vậy một con số bằng 1 hoặc −1 là đủ để ghi nhớ đang làm bên nào.\n\n'
                    '**Trục bánh và lồng không ở cùng một chỗ.** Vị trí xe tính ở trục bánh, còn cuộn dây nằm trong lồng, ở phía trước trục. Vì vậy quãng trục bánh đi luôn khác quãng cuộn dây cần tới đúng bằng đoạn đó.\n\n'
                    'Ngoài đời, dây loa nối thành mạch kín cho **dòng điện** từ ampli chạy qua cuộn dây trong loa. Cuộn dây nằm trong từ trường nên bị lực từ đẩy ra hút vào, làm rung màng loa và phát ra âm thanh.\n\n'
                    'Nói với học sinh: đứng trước gương, bạn giơ tay phải thì người trong gương giơ tay bên kia. Tay giơ cao bằng nhau, chỉ khác bên.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 15, 'moTa': 'Đặt đúng ít nhất một cuộn dây (15 điểm)'}],
        'sao': [
            {'moTa': 'Đặt đúng ít nhất một cuộn dây'},
            {'moTa': 'Đặt đúng cả hai, loa và ampli còn nguyên chỗ', 'dieuKien': ca_hai + [{'loai': 'vatTheConNguyen', 'vatThe': [2, 3, 4]}]},
            {'moTa': 'Đặt đúng cả hai, chỉ viết một lần cho hai bên (vòng lặp), tối đa 18 khối', 'dieuKien': ca_hai + [CAN_LAP, khoi_toi_da(18)]},
        ],
        'goiY': ['Đứng trước gương rồi quay sang phải, đi ba bước. Người trong gương làm gì? Điều gì giữ nguyên, điều gì đổi?',
                 {'noiDung': 'Làm xong **một bên** trước đã, đặt cuộn dây rồi cho xe về đúng chỗ xuất phát, mũi xe chỉ lên như lúc đầu. Từ đó làm bên kia: những con số nào dùng lại được, và những lần quay nào phải đổi chiều? Khi cả hai bên đã đúng, hãy nghĩ cách để khỏi viết hai lần.',
                  'moSauLanThu': 2},
                 {'noiDung': 'Cuộn dây nằm lệch khỏi ô xám? Lúc lồng đang giữ cuộn dây thì cuộn dây ở trước trục bánh 17 cm, theo đúng hướng mũi xe. Đánh dấu chỗ trục bánh dừng ở mỗi lần: lúc trùm lấy, lúc kéo về đúng cột, lúc đẩy tới ô. Đụng loa? Xem lúc rời ô xám xe đi tiếp về phía trước hay lùi lại. Bên kia làm sai? Xem trước khi bắt đầu, xe đã đứng đúng chỗ cũ chưa.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe kéo dây có lồng trên cánh tay', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp quay đúng 90°.',
        'xe': W.xe_long('#8e24aa'), 'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp chạy hai lần, mỗi lần một bên. Biến "bên" bằng 1 rồi −1 làm mọi góc quay đổi chiều, còn quãng đường giữ nguyên.',
        'sao': 3,
    })


# ---------- Elementary 2. Xếp nốt nhạc theo màu ----------
def xep_not_nhac():
    san = 'wro-2026-khuong-nhac'
    COT, YN = [-60, -20, 20, 60], 50
    MAU = [('RED', '#DC2626', 'đỏ', 'red'), ('YELLOW', '#FACC15', 'vàng', 'yellow'), ('GREEN', '#16C016', 'xanh lá', 'green'), ('BLUE', '#2563EB', 'xanh dương', 'blue')]
    v = Ve(200, 160, (240, 238, 232))
    v.hop(0, YN + 4, 200, 52, (44, 44, 50))        # nền tối: cảm biến màu nhìn xa lấy trung bình cả nền, nền sáng làm nhạt màu nốt
    v.hop(0, 0, 200, 26, (222, 222, 224))
    for i in range(5):
        v.hop(0, -YN - 14 + i * 7, 190, 0.6, (120, 110, 160))
    for c, (_, hexa, ten, _) in zip(COT, MAU):
        rgb = tuple(int(hexa[i:i + 2], 16) for i in (1, 3, 5))
        v.hop(c, YN, 9, 9, (70, 70, 78))
        v.hop(c, -YN, 21, 21, (90, 90, 96))
        v.hop(c, -YN, 18, 18, rgb)
        net(v, [(c + 13, -YN - 5), (c + 13, -YN + 13)], (120, 110, 160), 0.9)
        tron(v, c + 11.5, -YN - 5, 2.4, (120, 110, 160))
        net(v, [(c, -13), (c, 13)], (200, 200, 204), 0.5)
    san_phang(san, 'Khuông nhạc bốn màu', 'Hàng trên có bốn ô nốt nhạc, hàng dưới là khuông nhạc với bốn ô màu: đỏ, vàng, xanh lá, xanh dương. Bốn cột cách nhau 40 cm, lối đi ở giữa. Sân 200 cm × 160 cm có tường.', v.im, 0.2)

    def not_nhac(thu_tu):
        """thu_tu[i]: cột (0–3) của nốt màu thứ i"""
        return [tru(COT[c], YN, 4.6, 3.6, h, W.KEO_DUOC, ('nốt ' + t, e + ' note')) for c, (_, h, t, e) in zip(thu_tu, MAU)]
    ban = [{'vatThe': not_nhac(t)} for t in ((2, 0, 3, 1), (1, 3, 0, 2), (3, 2, 1, 0), (0, 2, 1, 3))]
    vg = {'o%d' % (i + 1): vung(c, -YN, 18, ten='ô ' + m[2], tenEn=m[3] + ' square', an=True) for i, (c, m) in enumerate(zip(COT, MAU))}
    du = [{'loai': 'diemToiThieu', 'diem': 80, 'moTa': 'Cả bốn nốt đúng ô màu (80 điểm)'}]
    xet = [['datBien', 'đích', 3]]
    for i in (2, 1, 0):
        xet = [['neu', ['mau', 'GIUA', MAU[i][0]], [['datBien', 'đích', i]], xet]]
    ct = [GIO, ['toc', 70], ['datBien', 'ô', 0], ['datBien', 'cột', 0],
          ['lap', 4, [['goi', 'tới cột', BIEN('cột')], ['di', 24]] + xet + [['di', 9], HA, ['lui', 33], ['goi', 'tới cột', BIEN('đích')],
                      ['phai', 180], ['di', 36], GIO, ['lui', 36], ['phai', 180], ['tangBien', 'cột', 1]]],
          ['dinhNghia', 'tới cột', [['phai', 90], ['di', ['*', 40, ['-', BIEN('n'), BIEN('ô')]]], ['trai', 90], ['datBien', 'ô', BIEN('n')]], ['n']]]
    W.luu_wro(NAM, 'e', 2, 'xep-not-nhac', san, {
        'tieuDe': 'Xếp nốt nhạc lên khuông', 'tieuDeEn': 'Put the notes on the staff', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ban, 'vung': vg,
        'diemSo': [{'vatThe': i, 'vung': 'o%d' % (i + 1), 'diem': 20} for i in range(4)],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Bài hát có bốn nốt nhạc màu, nhưng chúng bị xáo trộn! Hãy đưa **mỗi nốt** từ hàng trên xuống **ô cùng màu** trên khuông nhạc ở hàng dưới. Mỗi nốt đúng ô được **20 điểm**.\n\n'
                 'Mỗi lần bấm Chạy, bốn nốt lại **đổi chỗ**. Bốn ô trên khuông thì không đổi. Từ trái sang phải: **đỏ** (cột 0), **vàng** (cột 1), **xanh lá** (cột 2), **xanh dương** (cột 3).\n\n'
                 '**Số đo**: các cột cách nhau **40 cm**. Xe đứng ở lối giữa, ngay cột 0. Hàng nốt nhạc cách lối giữa **50 cm** về phía trước, khuông nhạc cách **50 cm** về phía sau.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** ở đầu tay nhìn chúc xuống: đi tới **24 cm** thì nó thấy rõ màu nốt nhạc, đi thêm **9 cm** thì nốt nằm gọn trong lồng. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Vị trí là một con số.** Đánh số bốn cột 0, 1, 2, 3 như trên trục số. Độ dời là số cột đích **trừ** số cột đang đứng. Kết quả **dương** là sang phải, **âm** là sang trái, bằng **0** là đứng yên. Một phép trừ dùng cho mọi trường hợp.\n\n'
                    '**Cảm biến màu làm việc thế nào?** Nó chiếu ánh sáng trắng rồi đo phần đỏ, lục, lam dội về. Vật đỏ hấp thụ lục và lam, chỉ phản xạ đỏ. Vật vàng phản xạ cả đỏ lẫn lục.\n\n'
                    '**Đổi màu thành số.** Mỗi màu ứng với đúng một cột. Đổi được màu thành số cột rồi thì chương trình chỉ còn làm toán, không cần nhớ màu nữa. Nhờ vậy 24 cách xáo trộn đều dùng chung một chương trình.\n\n'
                    'Nói với học sinh: bạn đang ở tầng 3 và muốn xuống tầng 1. Lấy 1 − 3 = −2: đi 2 tầng, dấu trừ nghĩa là đi xuống.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Ít nhất hai nốt đúng ô màu (40 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất hai nốt đúng ô màu'},
            {'moTa': 'Cả bốn nốt đúng ô màu', 'dieuKien': du},
            {'moTa': 'Cả bốn nốt đúng, có vòng lặp và khối tự tạo, trong 210 giây', 'dieuKien': du + [CAN_LAP, CAN_KHOI_RIENG, {'loai': 'thoiGianDuoi', 'giay': 210}]},
        ],
        'goiY': ['Bạn đang ở tầng 3, thang máy hỏi bạn muốn tới tầng mấy. Nó tính số tầng phải đi và đi lên hay đi xuống bằng cách nào? Robot đi giữa các cột nhạc có giống vậy không?',
                 {'noiDung': 'Đưa đúng **một nốt** trước đã, rồi mới nghĩ tới bốn nốt. Lấy nốt xong, robot cần biết hai con số: nốt này phải tới cột nào, và xe đang ở cột nào. Con số thứ nhất lấy từ đâu? Con số thứ hai thay đổi lúc nào?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Nốt rơi trước hoặc quá ô trên khuông? Lúc xe lùi, nốt nằm trong lồng, **phía trước** trục bánh 17 cm. Muốn nốt tới hàng khuông thì trục bánh phải lùi qua lối giữa bao xa? Nốt đầu đúng mà các nốt sau lệch cột? Mỗi lần xe sang cột khác, robot có sửa lại điều nó nhớ về chỗ đang đứng không? Cột kế tiếp không phải lúc nào cũng nằm bên phải.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 260,
    }, {
        'tenXe': 'Xe xếp nốt nhạc: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa nằm trên mũi, nhìn chúc xuống nên thấy nốt nhạc trước khi lồng trùm lên.',
        'xe': W.xe_long('#5e35b1', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "cột" là nốt đang lấy, "đích" là cột có màu đó, "ô" là cột xe đang đứng. Khối "tới cột" tính quãng đường bằng 40 × (n − ô), số âm thì xe lùi.',
        'sao': 3,
    })


# ---------- Junior 1. Dựng lại ba tháp cổ: sáu lối toả tia, đế cao dần ----------
def dung_thap():
    san = 'wro-2026-thap-co'
    XA, BAC = 45, 0.42                              # khối đá cách tâm sân; mỗi bậc đế cao 0,42 cm = 60° của động cơ C
    dau = lambda g, r: (round(r * math.sin(math.radians(g)), 2), round(r * math.cos(math.radians(g)), 2))
    v = Ve(140, 140, (150, 186, 118))
    for i in range(-7, 7):
        for j in range(-7, 7):
            if (i + j) % 2:
                v.hop(i * 10 + 5, j * 10 + 5, 10, 10, (144, 180, 112))
    DINH, DE = [60, 300, 180], [240, 120, 0]        # hướng của đỉnh và đế tháp 1, 2, 3
    for g in range(0, 360, 60):
        net(v, [(0, 0), dau(g, XA)], (216, 200, 166), 13)
    tron(v, 0, 0, 14, (216, 200, 166))
    for i in range(3):
        tron(v, *dau(DE[i], XA), 9, (240, 140, 40))
        tron(v, *dau(DE[i], XA), 7.4, (252, 226, 170))
        tron(v, *dau(DINH[i], XA), 7, (178, 160, 124))
        for g in (DE[i], DINH[i]):
            chu(v, *dau(g, XA + 13.5), str(i + 1), (74, 58, 36), 7)
    san_phang(san, 'Khu ba tháp cổ', 'Sáu lối đi dài bằng nhau toả ra từ giữa sân, hai lối cạnh nhau lệch 60°. Đỉnh tháp (nền nâu) và đế tháp (nền viền cam) xen kẽ nhau, đỉnh số nào nằm đối diện đế số đó. Sân 140 cm × 140 cm có tường.', v.im, 0.2)
    vat = []
    for i, (m, t, e) in enumerate((('#EAB308', 'vàng', 'yellow'), ('#DC2626', 'đỏ', 'red'), ('#2563EB', 'xanh', 'blue'))):
        vat.append(dict(hop(*dau(DINH[i], XA), 3.4, 3.4, 3.5, m, dict(W.NANG_DUOC)), magnetic=True, rotationMode='degrees', rotation=[0, DINH[i], 0],
                        ten='đỉnh tháp %d (%s)' % (i + 1, t), tenEn='tower top %d (%s)' % (i + 1, e)))
    for i in range(3):
        vat.append(dict(hop(*dau(DE[i], XA), 6, 5.6, round(BAC * (i + 1), 2), '#D6C08E', {'mass': 100, 'friction': 0.9, 'restitution': 0}), rotationMode='degrees',
                        rotation=[0, DE[i], 0], ten='đế tháp %d' % (i + 1), tenEn='tower base %d' % (i + 1)))
    for g, h in ((30, 12), (90, 6), (150, 9), (210, 5), (270, 10), (330, 7)):
        x, y = dau(g, 58)
        vat += [hop(x, y, 8, 8, 2, '#9CA3AF'), tru(x, y, 5.5, h, '#D6D3C8', 'fixed', ('cột đá cổ', 'old column'), z0=2)]
    i = BIEN('i')
    lay = [['di', 30], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 850], ['lui', 30]]
    dat = [['di', 30], ['dongCoToi', 'C', 60, ['+', 360, ['*', 60, i]]], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 850], ['lui', 30]]
    ct = [['dongCoToi', 'C', 60, 850], ['datBien', 'i', 1], ['lap', 3, [['phai', 60]] + lay + [['phai', 180]] + dat + [['tangBien', 'i', 1]]]]
    thap = [{'loai': 'thapDung', 'vatThe': [3 + n, n], 'saiSo': 3, 'moTa': 'Đỉnh %d đứng trên đế %d' % (n + 1, n + 1)} for n in range(3)]
    W.luu_wro(NAM, 'j', 1, 'dung-lai-thap-co', san, {
        'tieuDe': 'Dựng lại ba tháp cổ', 'tieuDeEn': 'Rebuild three ancient towers', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': {'giua': vung(0, 0, 20, ten='giữa sân', tenEn='centre', an=True)},
        'hienTiaDo': False, 'soDo': ['quayThan', 'thoiGian'],
        'deBai': 'Ba ngọn tháp cổ bị gãy: **đỉnh tháp** văng ra xa, chỉ còn **đế tháp** ở chỗ cũ. Hãy đặt đỉnh số **1, 2, 3** lên đúng đế số **1, 2, 3**. Đỉnh phải đứng thẳng, và đừng làm xê dịch đế.\n\n'
                 'Sáu lối đi toả ra từ giữa sân, hai lối cạnh nhau lệch **60°**. Đỉnh số nào nằm **đối diện** đế số đó. Xe đứng giữa sân, nhìn lên đế số 3. Quay phải 60° là nhìn thấy đỉnh số 1.\n\n'
                 'Từ giữa sân đi thẳng **30 cm** thì nam châm ở ngay trên đỉnh hoặc ngay trên đế. **Động cơ C** nâng hạ nam châm: quay **360°** thì lên **2,51 cm**, cao nhất là **850°**. Ở góc **360°**, nam châm chạm nắp đỉnh tháp đang nằm trên sàn. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả. Lúc xuất phát, động cơ C ở góc **0°**, nam châm đang ở thấp nhất.\n\n'
                 'Đế 1 có **1 bậc**, đế 2 có **2 bậc**, đế 3 có **3 bậc**, mỗi bậc cao **0,42 cm**. Trước khi lập trình, hãy tính: đặt lên từng đế thì động cơ C dừng ở góc nào?',
        'nguyenLi': '**Mỗi bậc thêm một góc bằng nhau.** Bánh răng quay một vòng thì thanh trượt lên một đoạn bằng chu vi bánh răng. Vì vậy độ cao **tỉ lệ thuận** với góc quay, và các bậc cao bằng nhau thì góc thêm vào cũng bằng nhau. Góc dừng là một **hàm bậc nhất** của số bậc.\n\n'
                    '**Đường đi lặp lại nhờ đối xứng.** Đỉnh và đế cùng số **đối xứng qua tâm sân**, còn sáu lối đi chia đều một vòng. Nhờ vậy, đứng ở tâm thì ba tháp trông giống hệt nhau, chỉ xoay đi một góc.\n\n'
                    '**Vì sao tháp đứng vững?** Trọng lực đặt ở **trọng tâm**. Khi đường thẳng đứng qua trọng tâm còn rơi vào trong mặt tựa thì vật không đổ. Đặt lệch ra mép đế thì trọng tâm ra ngoài mặt tựa và đỉnh tháp lật xuống.\n\n'
                    '**Nhả trước, nhấc lên sau.** Nam châm điện mất gần hết từ tính khi ngắt dòng. Còn điện mà nâng lên thì nó kéo đỉnh tháp theo.\n\n'
                    'Nói với học sinh: bạn đặt cốc nước lên bậc thang. Bậc cao hơn thì tay giơ cao hơn đúng một bậc, và phải đặt vào giữa bậc thì cốc mới không rơi.',
        'mucTieu': [thap[0]],
        'sao': [
            {'moTa': 'Dựng xong tháp số 1'},
            {'moTa': 'Dựng đủ ba tháp, đế không xê dịch, xe về giữa sân, không chạm cột đá',
             'dieuKien': thap + [{'loai': 'vatTheConNguyen', 'vatThe': [3, 4, 5]}, {'loai': 'dungTrongVung', 'vung': 'giua'}, W.KHONG_CHAM]},
            {'moTa': 'Dựng đủ ba tháp, dùng vòng lặp và biến, tối đa 18 khối',
             'dieuKien': thap + [CAN_LAP, W.can(['variables_set', 'math_change'], 'biến (đặt hoặc tăng)', 'a variable'), khoi_toi_da(18)]},
        ],
        'goiY': ['Bạn chồng ba cốc giấy lên ba bậc thang khác nhau. Lần nào tay cũng làm y như nhau, chỉ có một thứ đổi. Đó là gì, và nó đổi đều hay không đều?',
                 {'noiDung': 'Dựng xong tháp 1 rồi cho xe dừng ở giữa sân. Từ hướng đang nhìn, xe phải quay bao nhiêu để thấy đỉnh số 2? Góc đó có giống lúc đầu không? Nếu giống thì cả ba tháp dùng chung một cách làm, chỉ khác độ cao đặt.',
                  'moSauLanThu': 2},
                 {'noiDung': 'Đỉnh tháp rơi hoặc bị nhấc theo nam châm? Nam châm nhả lúc đỉnh còn lơ lửng thì đỉnh rơi, chưa nhả mà đã nâng thì đỉnh đi theo. Mỗi bậc cao 0,42 cm ứng với bao nhiêu độ của động cơ C? Cộng thêm số bậc của **đúng** đế đang đặt.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 180,
    }, {
        'tenXe': 'Xe dựng tháp có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Con quay giúp quay đúng 60° và 180°.',
        'xe': W.xe_nang('#c2410c'), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp dựng một tháp: quay 60° tới đỉnh, lấy, quay nửa vòng tới đế, đặt. Biến i là số tháp, cũng là số bậc của đế, nên góc đặt là 360 + 60 × i.',
        'sao': 3,
    })


# ---------- Junior 2. Quét đường lát gạch ----------
def quet_duong():
    san = 'wro-2026-duong-gach'
    RONG, DAI = 48, 60                              # khu lát gạch
    v = Ve(150, 170, (150, 186, 118))
    v.hop(0, 0, RONG + 3, DAI + 3, (236, 110, 170))
    v.hop(0, 0, RONG, DAI, (196, 120, 104))
    rd = random.Random(7)
    for h in range(15):
        for c in range(-1, 6):
            x0, x1 = max(-24, c * 9.6 - 24 + (h % 2) * 4.8), min(24, (c + 1) * 9.6 - 24 + (h % 2) * 4.8)
            if x1 - x0 > 0.8:
                m = rd.choice([(186, 92, 82), (198, 106, 92), (176, 84, 78), (206, 120, 100)])
                v.hop((x0 + x1) / 2, -28 + h * 4, x1 - x0 - 0.6, 3.4, m)
    v.hop(0, 36, RONG + 3, 9, (122, 162, 92))
    v.hop(0, -62, 60, 24, (190, 194, 200))
    v.hop(35, 0, 9, 40, (206, 208, 212))
    v.hop(0, 58, 60, 10, (206, 208, 212))
    san_phang(san, 'Đường lát gạch cổ', 'Khu lát gạch 48 cm × 60 cm viền hồng ở giữa sân, bãi cỏ phía trên là chỗ dồn đất. Rào đỏ sát bên phải, rào trắng phía trên. Sân 150 cm × 170 cm có tường.', v.im, 0.2)

    def dat(hat):
        r, ds = random.Random(hat), []
        while len(ds) < 10:
            x, y = r.uniform(-20, 20), r.uniform(-20, 22)
            if all((x - a) ** 2 + (y - b) ** 2 > 64 for a, b in ds):
                ds.append((round(x, 1), round(y, 1)))
        return [dict(hop(x, y, 3, 3, 2.6, '#3F2A1D', {'mass': 10, 'friction': 0.6, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.6}),
                     castShadows=False, receiveShadows=False, ten='cục đất %d' % (i + 1), tenEn='dirt clump %d' % (i + 1)) for i, (x, y) in enumerate(ds)]
    giu = {'mass': 60, 'friction': 0.8, 'restitution': 0}
    rao = [dict(hop(35, 0, 2, 30, 6, '#DC2626', dict(giu)), ten='rào đỏ', tenEn='red barrier'), dict(hop(0, 58, 44, 2, 6, '#F8FAFC', dict(giu)), ten='rào trắng', tenEn='white barrier'),
           dict(hop(-36, 20, 4, 4, 8, '#16A34A', dict(giu)), ten='chim vẹt đá', tenEn='stone parrot')]
    GIU = {'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}
    ct = [['toc', 60], ['lap', 5, [['di', 72], ['lui', 72], ['phai', 90], ['di', 9.5], ['trai', 90]]]]
    W.luu_wro(NAM, 'j', 2, 'quet-duong-lat-gach', san, {
        'tieuDe': 'Quét đường lát gạch cổ', 'tieuDeEn': 'Sweep the old brick road', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': -19, 'y': -54, 'goc': 0}, 'vatThe': rao, 'bienThe': [{'vatThe': dat(h)} for h in (3, 11, 26, 40)],
        'vung': {'duong': vung(0, 0, RONG, DAI, ten='đường lát gạch', tenEn='brick road', an=True)},
        'diemSo': [{'vatThe': list(range(3, 13)), 'vung': 'duong', 'ngoai': True, 'diem': 2}],
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Con đường lát gạch cổ bị **mười cục đất** phủ lên. Hãy dùng **mũi xe** đẩy hết đất ra khỏi khu gạch (viền hồng). Mỗi cục ra khỏi đường được **2 điểm**.\n\n'
                 'Mỗi lần bấm Chạy, đất rơi ở **chỗ khác**, nên không thể nhắm từng cục. Phải tìm cách đi sao cho quét **hết mặt đường**.\n\n'
                 'Quanh đường có **rào đỏ** (bên phải), **rào trắng** (phía trên) và **chim vẹt đá** (bên trái). Đừng làm chúng xê dịch.\n\n'
                 '**Số đo**: đường rộng **48 cm**, dài **60 cm**. Xe đứng dưới mép trái của đường, trục bánh cách mép dưới **24 cm**. Mũi xe ở trước trục bánh **13 cm** và quét được một vệt rộng khoảng **10 cm**. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi.',
        'nguyenLi': '**Quét phủ kín.** Không biết đất ở đâu thì chia mặt đường thành các **làn** song song rồi đi hết từng làn. Cách này chắc chắn không sót, dù đất rơi thế nào. Máy cắt cỏ và robot hút bụi đời mới cũng chạy như vậy.\n\n'
                    '**Mấy làn là đủ?** Lấy bề rộng đường chia cho bề rộng vệt quét. Kết quả lẻ thì phải làm tròn **lên**, vì làm tròn xuống sẽ còn một dải chưa quét. Hai làn nên cách nhau hơi **ít hơn** bề rộng vệt quét, để vệt sau chồng lên vệt trước một chút.\n\n'
                    '**Đẩy bao xa?** Cục đất chuyển động khi lực đẩy của mũi xe lớn hơn **ma sát** với mặt gạch. Xe dừng thì ma sát làm nó dừng gần như ngay. Vậy mũi xe phải đi quá mép trên một chút, nhưng đừng quá xa kẻo tới rào trắng.\n\n'
                    'Nói với học sinh: lau bảng thì bạn kéo khăn từng vệt sát nhau từ trái sang phải. Quẹt lung tung thì lâu hơn mà vẫn còn sót chữ.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 12, 'moTa': 'Đẩy ít nhất sáu cục đất ra khỏi đường (12 điểm)'}],
        'sao': [
            {'moTa': 'Đẩy ít nhất sáu cục đất ra khỏi đường'},
            {'moTa': 'Sạch cả mười cục đất (20 điểm)', 'dieuKien': [{'loai': 'diemToiThieu', 'diem': 20}]},
            {'moTa': 'Rào và chim vẹt còn nguyên chỗ, có vòng lặp, tối đa 7 khối', 'dieuKien': [GIU, CAN_LAP, khoi_toi_da(7)]},
        ],
        'goiY': ['Lau bảng sao cho không sót chữ nào mà mắt nhắm. Bạn kéo khăn thế nào? Khăn rộng bằng một gang tay thì phải kéo mấy lần mới hết bảng?',
                 {'noiDung': 'Quét sạch **một làn** rồi dừng lại nhìn. Xe đang đứng ở đâu, mũi xe chỉ về phía nào? Muốn làn thứ hai quét y như làn thứ nhất thì xe phải làm gì trước?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Còn sót đất giữa hai làn? So khoảng cách giữa hai làn với bề rộng vệt quét. Còn sót ở mép trên? Đo từ trục bánh tới mép trên của đường, rồi nhớ rằng mũi xe đi trước trục bánh. Rào trắng bị xô thì quãng đó đang thừa.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe quét mũi phẳng', 'giaiThichXe': 'Không cần cánh tay hay cảm biến khoảng cách, chỉ dùng thanh ngang ở mũi để đẩy đất. Con quay giữ cho các làn song song.',
        'xe': W.xe_mui_phang('#00897b'), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp quét một làn rồi dịch sang phải 9,5 cm. Năm làn phủ hết 48 cm bề rộng đường.',
        'sao': 3,
    })


for f in (noi_day_loa, xep_not_nhac, dung_thap, quet_duong):
    f()
