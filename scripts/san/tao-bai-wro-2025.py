# Sinh 4 bài mùa 2025 của chặng 11 "Luyện đề WRO": đưa vệ tinh lên quỹ đạo, dọn rác vũ trụ (Elementary);
# đưa mẫu đá về bốn phòng thí nghiệm, chở nước trên Sao Hỏa (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2025.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2025.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, math, os, random

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
vung, hop, san_phang, goi_y, tron, net, chu, tru = W.vung, W.hop, W.san_phang, W.goi_y, W.tron, W.net, W.chu, W.tru
BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
NAM = 2025
MAU = [('RED', '#DC2626', 'đỏ', 'red'), ('YELLOW', '#FACC15', 'vàng', 'yellow'), ('GREEN', '#16C016', 'xanh lá', 'green'), ('BLUE', '#2563EB', 'xanh dương', 'blue')]
GIU_YEN = {'mass': 60, 'friction': 0.8, 'restitution': 0}


def rgb(ma, dam=1.0, nen=(20, 22, 36)):
    return tuple(round(int(ma[i:i + 2], 16) * dam + n * (1 - dam)) for i, n in zip((1, 3, 5), nen))


def bau_troi(rong, dai, hat):
    """Nền trời đêm rải sao."""
    v, r = W.Ve(rong, dai, (20, 22, 36)), random.Random(hat)
    for _ in range(int(rong * dai / 130)):
        tron(v, r.uniform(-rong / 2, rong / 2), r.uniform(-dai / 2, dai / 2), r.choice((0.25, 0.3, 0.5)), r.choice(((150, 156, 180), (96, 102, 128))))
    return v


def dat_sao_hoa(rong, dai, hat):
    """Nền đất Sao Hỏa có hố va chạm mờ."""
    v, r = W.Ve(rong, dai, (178, 98, 66)), random.Random(hat)
    for _ in range(int(rong * dai / 420)):
        x, y, b = r.uniform(-rong / 2, rong / 2), r.uniform(-dai / 2, dai / 2), r.uniform(1.5, 6)
        tron(v, x, y, b, (166, 88, 58))
        tron(v, x + b * 0.12, y - b * 0.12, b * 0.78, (186, 106, 73))
    return v


def nhan_mau(m, bien, gia_tri):
    return ['neu', ['mau', 'GIUA', m], [['datBien', b, g] for b, g in zip(bien, gia_tri)]]


# ---------- Elementary 1. Đưa vệ tinh lên quỹ đạo: màu quyết định độ cao ----------
def ve_tinh():
    san = 'wro-2025-quy-dao'
    COT, YX, YV, BUOC = [-50, -25, 0, 25, 50], -65, -25, 22
    quy = [YV + BUOC * (i + 1) for i in range(4)]
    v = bau_troi(200, 180, 5)
    tron(v, 0, -290, 222, (38, 96, 168))
    tron(v, 0, -290, 219, (52, 128, 200))
    for x, y, r in ((-46, -84, 15), (-30, -80, 9), (40, -82, 13), (56, -86, 10)):
        tron(v, x, y, r, (86, 156, 92))
    v.hop(0, YV, 124, 17, (44, 44, 50))
    for c in COT:
        v.hop(c, YV, 9, 9, (74, 74, 84))
        v.hop(c, YV, 7.4, 7.4, (44, 44, 50))
    for i, (_, h, _, _) in enumerate(MAU):
        v.hop(0, quy[i], 170, 17, rgb(h, 0.8))
        v.hop(0, quy[i], 170, 14.6, rgb(h, 0.34))
        for s in (-1, 1):
            chu(v, s * 77, quy[i], str(i + 1), rgb(h, 0.95), 8)
    san_phang(san, 'Bốn quỹ đạo quanh Trái Đất', 'Trái Đất ở phía dưới, bốn quỹ đạo màu xếp chồng lên trên: đỏ, vàng, xanh lá, xanh dương. Hai quỹ đạo cạnh nhau cách nhau 22 cm. Hàng nền xám có năm chỗ đỗ vệ tinh cách nhau 25 cm. Sân 200 cm × 180 cm có tường.', v.im, 0.2)

    def dat(cot):
        return [tru(COT[c], YV, 4.6, 3.6, h, W.KEO_DUOC, ('vệ tinh ' + t, e + ' satellite')) for c, (_, h, t, e) in zip(cot, MAU)]
    ban = [{'vatThe': dat(c)} for c in ((3, 0, 4, 1), (1, 4, 2, 0), (4, 2, 0, 3))]
    vg = {'q%d' % (i + 1): vung(0, quy[i], 170, 17, ten='quỹ đạo ' + m[2], tenEn=m[3] + ' orbit', an=True) for i, m in enumerate(MAU)}
    du = [{'loai': 'diemToiThieu', 'diem': 80, 'moTa': 'Cả bốn vệ tinh đúng quỹ đạo (80 điểm)'}]
    day = ['*', BUOC, BIEN('bậc')]
    ct = [GIO, ['toc', 70],
          ['lap', 5, [['di', 14], ['datBien', 'bậc', 0]] + [nhan_mau(m[0], ['bậc'], [i + 1]) for i, m in enumerate(MAU)] +
           [['neu', ['>', BIEN('bậc'), 0], [['di', 9], HA, ['di', BIEN('đẩy')], GIO, ['lui', BIEN('đẩy')], ['lui', 9]]],
            ['lui', 14], ['phai', 90], ['di', 25], ['trai', 90]]]]
    ct[2][2].insert(6, ['datBien', 'đẩy', day])
    W.luu_wro(NAM, 'e', 1, 've-tinh-len-quy-dao', san, {
        'tieuDe': 'Đưa vệ tinh lên quỹ đạo', 'tieuDeEn': 'Send satellites into orbit', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': YX, 'goc': 0}, 'vatThe': [], 'bienThe': ban, 'vung': vg,
        'diemSo': [{'vatThe': i, 'vung': 'q%d' % (i + 1), 'diem': 20} for i in range(4)],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Bốn vệ tinh đang chờ bay lên trời! Hãy đẩy **mỗi vệ tinh** lên **quỹ đạo cùng màu**. Mỗi vệ tinh đúng quỹ đạo được **20 điểm**.\n\n'
                 'Hàng xám có **năm chỗ đỗ** nhưng chỉ có **bốn vệ tinh**. Mỗi lần bấm Chạy, vệ tinh lại đổi chỗ và **chỗ trống** cũng đổi.\n\n'
                 'Tính từ dưới lên, quỹ đạo số **1** màu **đỏ**, số **2** màu **vàng**, số **3** màu **xanh lá**, số **4** màu **xanh dương**.\n\n'
                 '**Số đo**: xe đứng ngay dưới chỗ đỗ đầu tiên bên trái, các chỗ đỗ cách nhau **25 cm**. Quỹ đạo 1 cao hơn hàng vệ tinh **22 cm**, mỗi quỹ đạo tiếp theo cao thêm **22 cm** nữa.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ) và **cảm biến màu** nhìn chúc xuống. Đi tới **14 cm** thì thấy rõ màu vệ tinh. Đi thêm **9 cm** thì vệ tinh nằm trong lồng, sát trước mũi xe. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Độ cao theo số thứ tự.** Các quỹ đạo cách đều nhau nên quãng đẩy **tỉ lệ thuận** với số thứ tự của quỹ đạo. Một công thức dùng cho cả bốn. Mũi xe còn cách vệ tinh khoảng 2 cm lúc hạ lồng, nên vệ tinh dừng thấp hơn chính giữa quỹ đạo 2 cm. Quỹ đạo rộng 17 cm nên sai số đó không sao.\n\n'
                    '**Chỗ trống cũng là thông tin.** Không thấy màu nào cũng là một câu trả lời, và robot cần một cách để ghi lại câu trả lời đó. Robot không tự quên: điều nó nhớ ở chỗ đỗ trước vẫn còn nguyên cho tới khi bạn cho nó nhớ điều mới.\n\n'
                    '**Vì sao vệ tinh không rơi?** Trọng lực luôn kéo vệ tinh về phía Trái Đất. Nhưng vệ tinh bay ngang rất nhanh, nên trong lúc nó rơi xuống thì mặt đất cũng cong đi. Nó rơi mãi mà không chạm đất. Càng lên cao trọng lực càng yếu nên vệ tinh bay **chậm hơn**: ở độ cao 400 km khoảng 7,7 km/s, còn ở 35 786 km chỉ khoảng 3,1 km/s.\n\n'
                    'Nói với học sinh: quay một viên bi buộc dây quanh đầu. Tay bạn kéo dây vào, viên bi lại muốn bay thẳng ra, nên nó chạy vòng tròn. Trọng lực chính là sợi dây vô hình đó.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Ít nhất hai vệ tinh đúng quỹ đạo (40 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất hai vệ tinh đúng quỹ đạo'},
            {'moTa': 'Cả bốn vệ tinh đúng quỹ đạo', 'dieuKien': du},
            {'moTa': 'Cả bốn vệ tinh, có vòng lặp, tối đa 28 khối', 'dieuKien': du + [CAN_LAP, khoi_toi_da(28)]},
        ],
        'goiY': ['Bạn xách túi lên nhà bạn mình ở tầng 3. Mỗi tầng cao như nhau, vậy muốn biết phải leo bao nhiêu bậc thì bạn cần biết con số nào? Với vệ tinh, điều gì cho robot biết con số đó?',
                 {'noiDung': 'Làm trọn **một chỗ đỗ** trước đã: tới chỗ nhìn rõ, hỏi màu, đẩy vệ tinh tới đúng quỹ đạo, về lại hàng đỗ. Chạy đúng một chỗ rồi hãy nghĩ tới cả hàng. Màu cho biết vệ tinh thuộc quỹ đạo **thứ mấy**. Từ số thứ mấy đó, robot tính ra quãng đẩy thế nào? Gặp chỗ trống thì số đó nên là mấy?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Vệ tinh không nhúc nhích? Robot chỉ nhìn màu **đúng lúc được hỏi**. Lúc hỏi, xe đã tới chỗ nhìn rõ chưa, và ở mỗi chỗ đỗ nó có hỏi lại không? Lấy được vệ tinh mà thả sai quỹ đạo? Nhớ rằng vệ tinh nằm trong lồng, ở trước trục bánh. Xe lệch dần khỏi hàng? Ở mỗi chỗ đỗ, đoạn xe lùi về có bằng tổng các đoạn xe đã tiến lên không?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe phóng vệ tinh: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy vệ tinh trước khi lồng trùm lên.',
        'xe': W.xe_long('#1565c0', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Biến "bậc" là số thứ tự quỹ đạo, bằng 0 khi chỗ đỗ trống. Quãng đẩy tính bằng 22 × bậc. Lùi đúng quãng vừa đẩy thì xe về lại hàng.',
        'sao': 3,
    })


# ---------- Elementary 2. Dọn rác vũ trụ: hướng và khoảng cách ----------
def don_rac():
    san = 'wro-2025-rac-vu-tru'
    RAC = [(40, 70), (120, 55), (-90, 80)]          # (góc quay phải, khoảng cách) tính từ chỗ xe
    dau = lambda g, r: (round(r * math.sin(math.radians(g)), 2), round(r * math.cos(math.radians(g)), 2))
    v = bau_troi(220, 180, 9)
    for r in (80, 60, 40):
        tron(v, 0, 0, r + 0.4, (70, 92, 140))
        tron(v, 0, 0, r - 0.4, (22, 26, 44))
    for g in range(0, 360, 30):
        net(v, [dau(g, 30), dau(g, 84)], (42, 52, 84), 0.4)
    v.hop(0, 0, 58, 58, (96, 108, 130))
    v.hop(0, 0, 55, 55, (216, 222, 230))
    for g, r in RAC:
        tron(v, *dau(g, r), 7, (250, 170, 60))
        tron(v, *dau(g, r), 5.8, (52, 54, 68))
    NGUOI, CHAN = [(82, 62), (-45, 62)], (0, 58)
    for g, r in NGUOI:
        tron(v, *dau(g, r), 8, (120, 124, 134))
    v.hop(*CHAN, 34, 9, (120, 124, 134))
    san_phang(san, 'Vùng không gian quanh trạm', 'Trạm vũ trụ là ô vuông sáng 58 cm ở giữa sân. Ba mảnh rác nằm trong ba vòng cam. Các vòng tròn cách trạm 40, 60, 80 cm, các tia cách nhau 30°. Sân 220 cm × 180 cm có tường.', v.im, 0.2)
    vat = [tru(*dau(g, r), 4.6, 3, m, W.KEO_DUOC, ('mảnh rác %d' % (i + 1), 'debris %d' % (i + 1))) for i, ((g, r), m) in enumerate(zip(RAC, ('#9CA3AF', '#C08457', '#94A3B8')))]
    for i, (g, r) in enumerate(NGUOI):
        vat.append(tru(*dau(g, r), 6, 8, '#F8FAFC', dict(GIU_YEN), ('phi hành gia %d' % (i + 1), 'astronaut %d' % (i + 1))))
        vat.append(tru(*dau(g, r), 4.6, 3.6, '#F59E0B', {'mass': 5, 'friction': 0.9, 'restitution': 0}, ('mũ phi hành gia %d' % (i + 1), 'helmet %d' % (i + 1)), z0=8))
    vat.append(dict(hop(*CHAN, 26, 2.4, 6, '#DC2626', dict(GIU_YEN)), ten='tấm chắn', tenEn='barrier'))
    ca_ba = [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Đem cả ba mảnh rác về trạm (30 điểm)'}]
    x, g = BIEN('xa'), BIEN('góc')
    ct = [GIO, ['toc', 60]] + [['goi', 'lấy rác', a, r] for a, r in RAC] + [
        ['dinhNghia', 'lấy rác', [['phai', g], ['di', ['-', x, 17]], HA, ['lui', ['-', x, 21]], GIO, ['lui', 4], ['trai', g]], ['góc', 'xa']]]
    W.luu_wro(NAM, 'e', 2, 'don-rac-vu-tru', san, {
        'tieuDe': 'Dọn rác vũ trụ', 'tieuDeEn': 'Clean up space debris', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': vat, 'vung': {'tram': vung(0, 0, 58, ten='trạm vũ trụ', tenEn='space station', an=True)},
        'diemSo': [{'vatThe': [0, 1, 2], 'vung': 'tram', 'diem': 10}],
        'hienTiaDo': False, 'soDo': ['quayThan', 'thoiGian'],
        'deBai': 'Ba **mảnh rác vũ trụ** đang trôi quanh trạm. Hãy kéo cả ba về **trạm** (ô vuông sáng ở giữa). Mỗi mảnh về tới trạm được **10 điểm**.\n\n'
                 'Ngoài kia còn **hai phi hành gia** áo trắng và **tấm chắn đỏ**. Đừng đụng vào họ!\n\n'
                 'Ra-đa đo từ giữa trạm, lúc xe nhìn thẳng lên trên:\n\n'
                 '- **Mảnh 1**: quay phải **40°**, cách **70 cm**\n- **Mảnh 2**: quay phải **120°**, cách **55 cm**\n- **Mảnh 3**: quay trái **90°**, cách **80 cm**\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng ở trước trục bánh **17 cm**. Khi trả rác, giơ lồng sớm một chút để mảnh rác nằm cách tâm trạm hơn **20 cm**, kẻo lúc quay xe hất nó đi. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Hướng và khoảng cách là đủ.** Muốn chỉ một chỗ trên mặt phẳng thì cần hai con số. Bản đồ ô vuông dùng (x, y), còn ra-đa dùng **góc** và **khoảng cách**. Cách thứ hai hợp với xe hơn: xe quay đúng góc rồi đi thẳng.\n\n'
                    '**Một việc, ba lần dùng.** Ba mảnh rác chỉ khác nhau hai con số, còn các bước thì giống hệt. Quay trái cũng là quay phải một góc **âm**, nên mảnh bên trái không phải là trường hợp đặc biệt.\n\n'
                    '**Rác vũ trụ nguy hiểm vì nhanh.** Ở quỹ đạo thấp, mảnh rác bay khoảng 7,7 km/s. Động năng tăng theo **bình phương** tốc độ, nên một mảnh kim loại nhỏ cũng đục thủng được vỏ tàu. Ngoài đó gần như không có không khí cản, nên theo **quán tính** rác cứ bay mãi, có khi hàng trăm năm.\n\n'
                    'Nói với học sinh: bạn bịt mắt bạn mình rồi chỉ đường "quay phải một chút, đi năm bước". Chỉ hai thông tin đó là bạn ấy tới nơi.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 10, 'moTa': 'Đem ít nhất một mảnh rác về trạm (10 điểm)'}],
        'sao': [
            {'moTa': 'Đem ít nhất một mảnh rác về trạm'},
            {'moTa': 'Đem về cả ba, phi hành gia và tấm chắn còn nguyên chỗ', 'dieuKien': ca_ba + [{'loai': 'vatTheConNguyen', 'vatThe': [3, 4, 5, 6, 7]}]},
            {'moTa': 'Đem về cả ba, dùng khối tự tạo, tối đa 14 khối', 'dieuKien': ca_ba + [CAN_KHOI_RIENG, khoi_toi_da(14)]},
        ],
        'goiY': ['Chỉ đường cho một bạn bị bịt mắt đi lấy chiếc ghế rồi mang về đúng chỗ đang đứng. Bạn cần nói với bạn ấy hai thông tin nào?',
                 {'noiDung': 'Ba mảnh rác lấy theo **cùng một cách**, chỉ khác hai con số. Viết cách lấy đó ra giấy, chừa trống hai chỗ. Lấy xong một mảnh, xe phải đứng ở đâu, mũi xe chỉ về phía nào thì hai con số của mảnh kế tiếp mới còn đúng?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Mảnh rác không theo xe về? Lúc tới gần thì lồng phải ở trên cao, trùm xuống rồi xe mới lùi. Nhớ rằng tâm lồng đã nhô ra trước trục bánh, nên trục bánh không cần đi hết khoảng cách tới mảnh rác. Mảnh rác bị hất văng khi xe quay ở giữa trạm? Muốn nó nằm lại xa tâm hơn một chút thì phải giơ lồng trước hay sau khi xe về hẳn tới tâm?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe dọn rác có lồng trên cánh tay', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp quay đúng hướng của từng mảnh rác.',
        'xe': W.xe_long('#e65100'), 'chuongTrinh': ct,
        'giaiThichCode': 'Khối "lấy rác" nhận góc và khoảng cách. Góc −90 nghĩa là quay trái 90°. Sau mỗi lần gọi, xe về giữa trạm và nhìn lại hướng ban đầu.',
        'sao': 3,
    })


# ---------- Junior 1. Bốn phòng thí nghiệm ở bốn góc: hai dấu cộng trừ ----------
def mau_da():
    san = 'wro-2025-phong-thi-nghiem'
    XL, YL, XM = 75, 40, [-30, 0, 30]
    O = [(x, s * YL) for x in XM for s in (1, -1)]  # 6 chỗ, đúng thứ tự xe đi khảo sát
    LAB = [(-1, 1), (1, 1), (-1, -1), (1, -1)]      # đỏ, vàng, xanh lá, xanh dương: (ngang, dọc)
    v = dat_sao_hoa(220, 140, 3)
    v.hop(0, 0, 190, 22, (200, 128, 92))
    for s in (1, -1):
        v.hop(0, s * YL, 92, 34, (44, 44, 50))
        for x in XM:
            tron(v, x, s * YL, 6, (92, 92, 102))
            tron(v, x, s * YL, 5, (44, 44, 50))
    luc = lambda x, y, r: [v.p(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)]
    for (n, d), m in zip(LAB, MAU):
        v.d.polygon(luc(n * XL, d * YL, 15), fill=(232, 232, 236))
        v.d.polygon(luc(n * XL, d * YL, 13), fill=rgb(m[1]))
    san_phang(san, 'Căn cứ khảo sát Sao Hỏa', 'Bốn phòng thí nghiệm hình lục giác ở bốn góc: đỏ trên trái, vàng trên phải, xanh lá dưới trái, xanh dương dưới phải. Hai bãi đá xám trên và dưới có sáu chỗ lấy mẫu, lối đi ở giữa. Sân 220 cm × 140 cm có tường.', v.im, 0.2)
    da = [dict(hop(a * 51, b * 24, 6, 5, 5, '#7C2D12', dict(GIU_YEN)), ten='tảng đá %d' % (i + 1), tenEn='rock %d' % (i + 1)) for i, (a, b) in enumerate(((-1, 1), (1, 1), (-1, -1), (1, -1)))]

    def dat(cho):
        return [tru(*O[c], 4.6, 3.6, h, W.KEO_DUOC, ('mẫu đá ' + t, e + ' sample')) for c, (_, h, t, e) in zip(cho, MAU)]
    ban = [{'vatThe': dat(c)} for c in ((3, 0, 4, 1), (5, 2, 0, 3), (1, 4, 2, 5))]
    vg = {'lab%d' % (i + 1): vung(n * XL, d * YL, 21, ten='phòng ' + m[2], tenEn=m[3] + ' lab', an=True) for i, ((n, d), m) in enumerate(zip(LAB, MAU))}
    du = [{'loai': 'diemToiThieu', 'diem': 60, 'moTa': 'Cả bốn mẫu đá đúng phòng (60 điểm)'}]
    n, d, b, x = BIEN('ngang'), BIEN('dọc'), BIEN('bên'), BIEN('x')
    qua = ['-', ['*', XL, n], x]
    ct = [GIO, ['toc', 70], ['datBien', 'x', XM[0]], ['datBien', 'bên', 1],
          ['lap', 3, [['lap', 2, [['di', 14], ['datBien', 'ngang', 0]] + [nhan_mau(m[0], ['ngang', 'dọc'], l) for m, l in zip(MAU, LAB)] +
                      [['neu', ['=', n, 0], [['lui', 14]], [['di', 10], HA, ['lui', 24], ['goi', 'giao mẫu']]], ['phai', 180], ['datBien', 'bên', ['*', -1, b]]]],
                      ['phai', 90], ['di', 30], ['trai', 90], ['tangBien', 'x', 30]]],
          ['dinhNghia', 'giao mẫu', [['phai', ['*', 90, b]], ['di', qua], ['trai', ['*', 90, d]], ['di', 23], GIO, ['lui', 23],
                                     ['phai', ['*', 90, d]], ['lui', qua], ['trai', ['*', 90, b]]], []]]
    W.luu_wro(NAM, 'j', 1, 'mau-da-sao-hoa', san, {
        'tieuDe': 'Đưa mẫu đá Sao Hỏa về phòng thí nghiệm', 'tieuDeEn': 'Bring Mars samples to the labs', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XM[0], 'y': 0, 'goc': 0}, 'vatThe': da, 'bienThe': ban, 'vung': vg,
        'diemSo': [{'vatThe': 4 + i, 'vung': 'lab%d' % (i + 1), 'diem': 15} for i in range(4)],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Các nhà khoa học trên Sao Hỏa cần **bốn mẫu đá**. Hãy đưa mỗi mẫu về **phòng thí nghiệm cùng màu**. Mỗi mẫu đúng phòng được **15 điểm**.\n\n'
                 'Có **sáu chỗ lấy mẫu**, ba ở trên và ba ở dưới lối đi, nhưng chỉ bốn chỗ có đá. Mỗi lần bấm Chạy, đá lại nằm **chỗ khác**.\n\n'
                 'Bốn phòng ở bốn góc: **đỏ** trên trái, **vàng** trên phải, **xanh lá** dưới trái, **xanh dương** dưới phải. Đừng xô lệch bốn **tảng đá nâu**.\n\n'
                 '**Số đo**: gốc tọa độ ở giữa sân, xe đứng ở x = **−30**, nhìn lên trên. Các chỗ lấy mẫu ở x = **−30, 0, 30**, các phòng ở x = **−75** và **75**. Tất cả đều cách lối đi **40 cm** về phía trên hoặc phía dưới.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Từ lối đi, tới **14 cm** thì **cảm biến màu** thấy rõ mẫu đá, đi thêm **9 cm** thì mẫu nằm trong lồng. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Hai dấu chỉ bốn góc.** Mỗi phòng ứng với một cặp số: *ngang* là −1 (trái) hoặc 1 (phải), *dọc* là 1 (trên) hoặc −1 (dưới). Hai lựa chọn nhân hai lựa chọn là **4 góc**. Đó cũng là bốn góc phần tư của mặt phẳng tọa độ.\n\n'
                    '**Dấu cho biết chiều.** Độ dời bằng hoành độ đích trừ hoành độ đang đứng. Kết quả dương là sang phải, âm là sang trái. Góc quay cũng có dấu: quay trái một góc âm chính là quay phải. Nhờ dấu, bốn phòng không cần bốn đoạn chương trình riêng.\n\n'
                    '**Đường về là đường đi viết ngược.** Muốn về chỗ cũ, làm các bước theo thứ tự ngược lại và đổi chiều từng bước: tới thành lùi, trái thành phải.\n\n'
                    '**Vì sao phải lấy mẫu đá?** Đất Sao Hỏa có màu đỏ gạch vì chứa **sắt oxit**, giống gỉ sắt. Màu của đá cho biết nó phản xạ ánh sáng nào, từ đó đoán được khoáng chất bên trong. Có loại khoáng chỉ hình thành khi có nước, nên mẫu đá kể lại quá khứ của hành tinh.\n\n'
                    'Nói với học sinh: để chỉ một góc lớp học, bạn chỉ cần trả lời hai câu: trái hay phải, trên hay dưới.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Ít nhất hai mẫu đá đúng phòng (30 điểm)'}],
        'sao': [
            {'moTa': 'Ít nhất hai mẫu đá đúng phòng'},
            {'moTa': 'Cả bốn mẫu đá đúng phòng, các tảng đá nâu còn nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2, 3]}]},
            {'moTa': 'Cả bốn mẫu, có vòng lặp và khối tự tạo, tối đa 45 khối', 'dieuKien': du + [CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da(45)]},
        ],
        'goiY': ['Chỉ một góc lớp học mà chỉ được trả lời hai câu có hai lựa chọn. Bạn hỏi hai câu nào? Bốn phòng thí nghiệm có chỉ được bằng cách đó không?',
                 {'noiDung': 'Làm trọn **một mẫu đá** trước đã. Nhìn màu xong, robot cần biết hai điều: phòng ở **bên nào** và ở **phía nào**. Quãng đường tới phòng còn tùy xe đang đứng ở cột nào. Muốn tính quãng đó thì lấy số nào trừ số nào?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Mẫu đá không theo xe? Xem lồng đang cao hay thấp lúc tới gần mẫu, và lúc chở đi. Xe đi lạc sau khi giao mẫu đầu tiên? Đường về là đường đi viết ngược: bước cuối làm trước, mọi chiều đều đổi. Lấy mẫu ở hàng dưới mới lạc? Lúc đó mũi xe chỉ xuống dưới, nên bên phải của xe là bên nào của sân?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 330,
    }, {
        'tenXe': 'Xe lấy mẫu: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy mẫu đá trước khi lồng trùm lên.',
        'xe': W.xe_long('#f9a825', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Màu đổi thành hai số "ngang" và "dọc". Khối "giao mẫu" dùng hai số đó để tính quãng đường và chiều quay, rồi quay về chỗ cũ. Biến "bên" cho biết xe đang nhìn lên hay nhìn xuống.',
        'sao': 3,
    })


# ---------- Junior 2. Chở nước: đo bằng siêu âm, nhấc qua thành bể ----------
DI_BE, THANH = 30, 0.8


def cho_nuoc():
    san = 'wro-2025-tram-nuoc'
    YB = DI_BE + 15                                 # bể cách tâm sân; nam châm trước trục bánh 15 cm
    v = dat_sao_hoa(220, 140, 8)
    v.hop(0, 0, 200, 20, (204, 134, 98))
    v.hop(0, 0, 20, 2 * YB, (204, 134, 98))
    tron(v, 0, 0, 17, (222, 160, 122))
    for s in (1, -1):
        tron(v, 0, s * YB, 14, (72, 146, 92))
        tron(v, 0, s * YB, 12.4, (120, 186, 120))
        v.hop(0, s * YB, 9, 9, (70, 160, 220))
        for i in range(6):
            v.hop(s * (60 + i * 7), 0, 0.8, 14, (150, 82, 56))
    san_phang(san, 'Trạm nước Sao Hỏa', 'Hai tháp nước ở bên phải và bên trái, xa gần thay đổi mỗi lần chạy, dưới chân mỗi tháp có một thùng nước. Hai bể chứa trong nhà kính ở phía trên và phía dưới. Sân 220 cm × 140 cm có tường.', v.im, 0.2)
    vat = []
    for s in (1, -1):                               # thành bể: bốn thanh cố định
        for x, y, r, d in ((0, 5, 11, 1), (0, -5, 11, 1), (5, 0, 1, 9), (-5, 0, 1, 9)):
            vat.append(dict(hop(x, s * YB + y, r, d, THANH, '#E5E7EB'), ten='thành bể', tenEn='tank rim'))
    for i, (x, y) in enumerate(((38, 34), (-38, 34), (38, -34), (-38, -34))):
        vat.append(dict(hop(x, y, 7, 6, 5, '#7C2D12', dict(GIU_YEN)), ten='tảng đá %d' % (i + 1), tenEn='rock %d' % (i + 1)))
    THAP = 5                                        # tâm thùng cách mặt tháp 5 cm

    def dat(phai, trai):
        r = []
        for s, kc, t, e in ((1, phai, 'phải', 'right'), (-1, trai, 'trái', 'left')):
            r.append(dict(hop(s * kc, 0, 3.4, 3.4, 3.5, '#38BDF8', dict(W.NANG_DUOC)), magnetic=True, ten='thùng nước bên ' + t, tenEn=e + ' water tank'))
            r.append(dict(hop(s * (kc + THAP + 4), 0, 8, 16, 16, '#64748B'), ten='tháp nước bên ' + t, tenEn=e + ' water tower'))
        return r
    ban = [{'vatThe': dat(*c)} for c in ((78, 92), (90, 76), (84, 80), (76, 87))]   # dưới 74 cm chùm siêu âm lướt qua trên thùng, chỉ thấy tháp
    trong = [{'loai': 'vatTheTrongVung', 'vatThe': 12, 'vung': 'beDuoi', 'moTa': 'Thùng nước bên phải nằm trong bể dưới'},
             {'loai': 'vatTheTrongVung', 'vatThe': 14, 'vung': 'beTren', 'moTa': 'Thùng nước bên trái nằm trong bể trên'}]
    c = BIEN('xa')
    ct = [['dongCoToi', 'C', 60, 590], ['toc', 60],
          ['lap', 2, [['phai', 90], ['datBien', 'xa', ['kc']], ['di', c], ['dongCoToi', 'C', 60, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 60, 590], ['lui', c],
                      ['phai', 90], ['di', DI_BE], ['dongCoToi', 'C', 60, 370], ['dungDongCo', 'D'], ['nghi', 0.5], ['dongCoToi', 'C', 60, 590], ['lui', DI_BE]]]]
    W.luu_wro(NAM, 'j', 2, 'cho-nuoc-sao-hoa', san, {
        'tieuDe': 'Chở nước cho nhà kính Sao Hỏa', 'tieuDeEn': 'Carry water to the Mars greenhouses', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': vat, 'bienThe': ban,
        'vung': {'beTren': vung(0, YB, 9, ten='bể trên', tenEn='upper tank', an=True), 'beDuoi': vung(0, -YB, 9, ten='bể dưới', tenEn='lower tank', an=True)},
        'hienTiaDo': False, 'soDo': ['quayThan', 'thoiGian'],
        'deBai': 'Rau trong hai **nhà kính** trên Sao Hỏa sắp héo! Dưới chân mỗi **tháp nước** có một thùng nước màu xanh. Hãy đặt thùng **bên phải** vào **bể phía dưới**, thùng **bên trái** vào **bể phía trên**.\n\n'
                 'Mỗi lần bấm Chạy, hai tháp đứng **xa gần khác nhau**. Bạn phải dùng **cảm biến siêu âm** để đo.\n\n'
                 '**Số đo**: xe đứng giữa sân. Khi xe nhìn thẳng về phía tháp, siêu âm đo khoảng cách tới **mặt trước thùng nước**. Đi đúng bằng số đó thì nam châm nằm ngay trên giữa thùng. Từ giữa sân đi **%d cm** về phía bể thì nam châm nằm ngay trên lòng bể.\n\n'
                 '**Động cơ C** nâng hạ nam châm: quay **360°** thì lên **2,51 cm**, cao nhất **590°**. Ở góc **360°**, nam châm chạm nắp thùng đang nằm trên sàn. **Động cơ D** là nam châm: chạy 100 %% là hút, dừng là nhả. Lúc xuất phát, động cơ C ở góc **0°**, nam châm đang ở thấp nhất.\n\n'
                 'Thành bể cao **0,8 cm**. Phải nâng ít nhất tới góc nào thì đáy thùng mới qua được thành bể?' % DI_BE,
        'nguyenLi': '**Đo bằng tiếng vọng.** Cảm biến phát một xung siêu âm rồi chờ tiếng vọng. Âm đi tới thùng nước rồi quay về nên quãng đường âm chạy gấp đôi khoảng cách: **d = v × t : 2**. Trên Trái Đất v khoảng 340 m/s. Trên Sao Hỏa không khí rất loãng và lạnh, âm chỉ chạy khoảng **240 m/s**, nên cảm biến mang từ Trái Đất lên phải chỉnh lại công thức. Trong giả lập này số đo đã được chỉnh sẵn.\n\n'
                    '**Vì sao đi đúng bằng số đo?** Tâm nam châm nhô ra trước cảm biến khoảng 1,7 cm, bằng nửa bề rộng thùng. Khi cảm biến tới chỗ mặt trước thùng thì nam châm tới đúng giữa thùng.\n\n'
                    '**Số đo thay đổi khi xe đi.** Càng tới gần tháp, số đo càng nhỏ. Tới nơi rồi mới đo thì không còn biết mình đã đi bao xa. Muốn về đúng chỗ cũ, robot phải giữ lại con số của lúc xuất phát.\n\n'
                    '**Nâng qua thành bể.** Độ cao nâng lên **tỉ lệ thuận** với góc quay của động cơ C. Biết 360° lên được bao nhiêu xentimét thì tính được góc cần quay thêm để lên cao hơn thành bể. Nên nâng dư một chút, vì thùng có thể hơi nghiêng.\n\n'
                    '**Khối lượng và trọng lượng.** Thùng nước trên Sao Hỏa vẫn có **khối lượng** như trên Trái Đất, nhưng **trọng lượng** P = m × g nhỏ hơn, vì g ở đó chỉ khoảng **3,7 m/s²** so với 9,8 m/s². Thùng 1 kg nặng 9,8 N ở đây, còn trên đó chỉ nặng 3,7 N.\n\n'
                    'Nói với học sinh: bạn đứng trước vách núi và hét to. Tiếng vọng về càng muộn thì vách núi càng xa. Còn lên Sao Hỏa, chiếc cặp nặng 5 kg xách nhẹ như chưa tới 2 kg, dù sách vở bên trong vẫn đủ.',
        'mucTieu': [trong[0]],
        'sao': [
            {'moTa': 'Đặt được thùng nước bên phải vào bể dưới'},
            {'moTa': 'Đủ hai thùng đúng bể, các tảng đá còn nguyên chỗ', 'dieuKien': trong + [{'loai': 'vatTheConNguyen', 'vatThe': [8, 9, 10, 11]}]},
            {'moTa': 'Đủ hai thùng, dùng vòng lặp và biến, tối đa 18 khối',
             'dieuKien': trong + [CAN_LAP, W.can(['variables_set'], 'đặt biến', 'set a variable'), khoi_toi_da(18)]},
        ],
        'goiY': ['Đứng nhìn một bức tường và đoán xem cách bao nhiêu bước, rồi quay lưng lại đoán tiếp. Lúc nào bạn đoán được? Robot cũng vậy: nó phải nhìn về đâu thì mới đo được tháp nước?',
                 {'noiDung': 'Mỗi lượt chạy tháp đứng xa gần khác nhau, nên quãng đi không viết sẵn được. Robot phải giữ con số nào để đi tới, rồi còn quay về đúng giữa sân? Và nó phải lấy con số đó **vào lúc nào**?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Xe đứng im mãi ở chân tháp? Nam châm còn thấp hơn nắp thùng thì nó đâm vào hông thùng rồi kẹt lại. Trước khi xe đi tới, nam châm nên ở cao hay thấp? Thùng nước vướng thành bể? Tính từ lúc nam châm chạm nắp thùng, động cơ C phải quay thêm bao nhiêu độ để lên 0,8 cm. Không về đúng giữa sân? Xe đã đi thì số đo cũng đổi, nên xem robot giữ con số đo được lúc nào.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 180,
    }, {
        'tenXe': 'Xe chở nước: nam châm điện và siêu âm',
        'giaiThichXe': 'Thanh trượt ở mũi mang nam châm điện, động cơ C đưa lên xuống, cổng D cấp điện cho nam châm. Siêu âm ở phía trên nhìn thấy thùng nước dưới chân tháp.',
        'xe': dict(W.xe_nang('#00838f'), sa=[{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 10.6}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp chở một thùng: quay về phía tháp, đo và cất vào biến "xa", tới lấy, lùi đúng "xa", quay về phía bể, đặt. Hai vòng lặp quay đủ 360°.',
        'sao': 3,
    })


for f in (ve_tinh, don_rac, mau_da, cho_nuoc):
    f()
