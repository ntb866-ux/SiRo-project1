# Sinh 6 bài mùa 2022 của chặng 11 "Luyện đề WRO":
#   Elementary sân 1 (vườn nhà): đưa bọ rùa ra khỏi lối đi, chỉ cắt cỏ cao
#   Elementary sân 2 (vườn rau): chở cỏ dại với pin có hạn, bật ba trạm bơm
#   Junior (nhà máy gặp nạn): đánh dấu người lên bản đồ, dập lửa đúng phòng
# Chạy: python3 scripts/san/tao-bai-wro-2022.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2022.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, os
from PIL import Image, ImageDraw

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, tron, net, chu, tru = W.Ve, W.vung, W.hop, W.san_phang, W.tron, W.net, W.chu, W.tru


def ba_muc(mot, hai, ba):
    """Ba mức gợi ý, xem docs/huong-dan-them-bai.md mục 3b."""
    return [mot, {'noiDung': hai, 'moSauLanThu': 2}, {'noiDung': ba, 'moSauLanThu': 4}]


BIEN, GIO, HA, CAN_LAP, CAN_KHOI_RIENG, khoi_toi_da = W.BIEN, W.GIO, W.HA, W.CAN_LAP, W.CAN_KHOI_RIENG, W.khoi_toi_da
NAM = 2022
CO_NHAT, CO_DAM, DAT, LOI = (156, 194, 122), (148, 187, 114), (139, 104, 74), (224, 208, 172)
GIU = {'mass': 60, 'friction': 0.8, 'restitution': 0}
CAN_NEU = W.can(['controls_if'], 'nếu', 'if')


def vat(o, ten, ten_en, **them):
    return dict(o, ten=ten, tenEn=ten_en, castShadows=False, receiveShadows=False, **them)


def bai_co(rong, dai, o=10):
    """Nền cỏ kẻ ô nhạt."""
    v = Ve(rong, dai, CO_NHAT)
    for i in range(int(rong / o)):
        for j in range(int(dai / o)):
            if (i + j) % 2:
                v.hop(-rong / 2 + (i + 0.5) * o, -dai / 2 + (j + 0.5) * o, o, o, CO_DAM)
    return v


# ---------- Elementary 1. Bọ rùa: đi quá một chút rồi lùi lại ----------
def bo_rua():
    san, C, NGOAI, RAO = 'wro-2022-vuon-bo-rua', 30, 45, 57
    v = bai_co(140, 140)
    v.hop(0, 0, 2 * NGOAI, 2 * NGOAI, LOI)
    v.hop(0, 0, 30, 30, CO_NHAT)
    for x, y, m in ((-7, -7, (236, 72, 153)), (7, -6, (250, 204, 21)), (0, 7, (168, 85, 247))):
        tron(v, x, y, 4, m)
        tron(v, x, y, 1.6, (255, 246, 214))
    v.hop(-C, -C, 24, 24, (70, 120, 210))
    v.hop(-C, -C, 21, 21, LOI)
    san_phang(san, 'Vườn nhà có lối đi vuông', 'Lối đi màu cát chạy vòng quanh bồn hoa, tim lối đi là hình vuông cạnh 60 cm. Bên ngoài là cỏ, rồi tới bốn hàng rào trắng. Sân 140 cm × 140 cm có tường.', v.im, 0.2)
    # Ảnh dán lên trụ bọ rùa: một phần tư bên phải là mặt trên có chấm đen, phần còn lại là thân đỏ
    im = Image.new('RGB', (512, 128), (220, 38, 38))
    d = ImageDraw.Draw(im)
    d.rectangle([446, 0, 449, 127], fill=(24, 24, 27))
    d.rectangle([384, 0, 511, 30], fill=(24, 24, 27))
    for x, y in ((420, 58), (476, 58), (420, 94), (476, 94)):
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=(24, 24, 27))
    im.save(os.path.join(W.k.k.GOC, 'san', san, 'bo-rua.png'))
    quay = lambda x, y, n: (x, y) if not n else quay(y, -x, n - 1)
    vt, vg = [], {}
    for i in range(4):
        vt.append(dict(tru(*quay(-C, 6, i), 5, 3, '#DC2626', W.KEO_DUOC, ('bọ rùa %d' % (i + 1), 'ladybug %d' % (i + 1))),
                       imageType='cylinder', imageURL='san-robot-ao/san/%s/bo-rua.png' % san, rotationMode='degrees', rotation=[0, 90 * i, 0]))
        x, y = quay(-C, 51.5, i)
        vg['co%d' % (i + 1)] = vung(x, y, 9 if i % 2 else 34, 34 if i % 2 else 9, ten='bãi cỏ %d' % (i + 1), tenEn='lawn %d' % (i + 1), an=True)
    for i in range(4):
        x, y = quay(-C, RAO + 0.75, i)
        vt.append(vat(hop(x, y, 1.5 if i % 2 else 34, 34 if i % 2 else 1.5, 4, '#F8FAFC', dict(GIU)), 'hàng rào %d' % (i + 1), 'fence %d' % (i + 1)))
    ca_bon = [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Đưa cả bốn con bọ rùa ra bãi cỏ (20 điểm)'}]
    W.luu_wro(NAM, 'e', 1, 'dua-bo-rua-ra-co', san, {
        'tieuDe': 'Đưa bọ rùa ra bãi cỏ', 'tieuDeEn': 'Move the ladybugs to the grass', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': -C, 'y': -C, 'goc': 0}, 'vatThe': vt, 'vung': dict(vg, nha=vung(-C, -C, 14, ten='ô xuất phát', tenEn='start square', an=True)),
        'diemSo': [{'vatThe': i, 'vung': 'co%d' % (i + 1), 'diem': 5} for i in range(4)],
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Bốn con **bọ rùa** đang bò trên lối đi, xe làm vườn chạy qua sẽ cán phải chúng. Hãy dùng **mũi xe** đẩy từng con ra **bãi cỏ** bên ngoài lối đi. Mỗi con được **5 điểm**.\n\n'
                 'Xe đi một vòng theo lối đi hình vuông rồi về ô xuất phát. Mỗi cạnh có một con bọ rùa nằm giữa đường.\n\n'
                 '**Số đo**: đường giữa lối đi là hình vuông cạnh **60 cm**. Mép ngoài lối đi cách đường giữa **15 cm**, hàng rào trắng cách đường giữa **27 cm**. Quãng đường xe đi tính ở **trục hai bánh**. Mũi xe ở trước trục bánh **13 cm**, bọ rùa rộng **5 cm**.\n\n'
                 'Bọ rùa phải nằm **trọn** trên cỏ, nhưng đừng ép nó vào **hàng rào**. Xe phải đi bao nhiêu xentimét thì vừa?',
        'nguyenLi': '**Xa bao nhiêu thì vừa?** Trục bánh tới góc vuông thì mũi xe đã ở phía trước. Muốn bọ rùa ra hẳn khỏi lối đi, mũi xe phải vượt qua mép ngoài. Muốn không ép nó vào rào, giữa mũi xe và rào phải còn đủ chỗ cho cả con bọ rùa. Hai điều kiện đó cho một **khoảng** quãng đường dùng được, không phải một con số duy nhất.\n\n'
                    '**Quãng đường khác độ dời.** Quãng đường là tổng mọi đoạn đã đi. Độ dời chỉ tính từ chỗ đầu tới chỗ cuối, có kể chiều. Xe có đứng đúng góc vuông hay không là do độ dời quyết định.\n\n'
                    '**Vì sao bọ rùa dừng lại khi xe lùi?** Mũi xe chỉ đẩy được, không kéo được. Khi xe rời ra, bọ rùa chỉ còn chịu lực **ma sát** với cỏ, lực này ngược chiều chuyển động nên nó dừng gần như ngay.\n\n'
                    'Nói với học sinh: bạn bước 6 bước tới, 1 bước lui. Chân bạn đã bước 7 lần, nhưng bạn chỉ cách chỗ cũ 5 bước.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 10, 'moTa': 'Đưa ít nhất hai con bọ rùa ra bãi cỏ (10 điểm)'}],
        'sao': [
            {'moTa': 'Đưa ít nhất hai con bọ rùa ra bãi cỏ'},
            {'moTa': 'Đưa đủ bốn con, hàng rào còn nguyên chỗ', 'dieuKien': ca_bon + [{'loai': 'vatTheConNguyen', 'vatThe': [4, 5, 6, 7]}]},
            {'moTa': 'Đưa đủ bốn con, về ô xuất phát, có vòng lặp, tối đa 5 khối', 'dieuKien': ca_bon + [{'loai': 'dungTrongVung', 'vung': 'nha'}, CAN_LAP, khoi_toi_da(5)]},
        ],
        'goiY': ba_muc('Làm một cạnh trước. Đi đúng 60 cm thì con bọ rùa nằm ở đâu, đã ra hẳn khỏi lối đi chưa?',
                       'Vẽ một cạnh lên giấy ô li: trục bánh, mũi xe, bọ rùa, mép lối đi, hàng rào. Trục bánh phải ở đâu thì bọ rùa ra hết trên cỏ? Đẩy xong, trục bánh có đang ở đúng góc vuông để rẽ không?',
                       'Con đầu ra cỏ mà các con sau bị trượt? Xem chỗ xe rẽ: nó có nằm giữa lối đi không? Bọ rùa bị ép vào rào thì quãng đi quá dài, còn chạm lối đi thì quá ngắn. Cả hai mép đều tính từ **mũi xe**, không tính từ trục bánh.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe làm vườn mũi phẳng', 'giaiThichXe': 'Bài này chỉ cần thanh ngang ở mũi để đẩy. Con quay giúp quay đúng 90°.',
        'xe': W.xe_mui_phang('#2e7d32'), 'chuongTrinh': [['toc', 50], ['lap', 4, [['di', 65], ['lui', 5], ['phai', 90]]]],
        'giaiThichCode': 'Đi 65 cm để đẩy bọ rùa qua hẳn mép lối đi, lùi 5 cm để trục bánh về đúng góc vuông, rồi quay sang cạnh kế tiếp.',
        'sao': 3,
    })


# ---------- Elementary 2. Chỉ cắt cỏ cao: siêu âm đặt cao, lưỡi cắt ở giữa ----------
def cat_co():
    san, YL, YX = 'wro-2022-bai-co-cao', 30, -10     # hàng luống, hàng xe
    XL = [-60, -30, 0, 30, 60]
    v = bai_co(230, 110)
    v.hop(0, YX, 210, 30, LOI)
    for i, x in enumerate(XL):
        v.hop(x, YL, 15, 15, (112, 82, 58))
        v.hop(x, YL, 13, 13, DAT)
        chu(v, x, YX - 10, str(i + 1), (150, 128, 88), 5)
    san_phang(san, 'Năm luống cây', 'Năm luống đất cách nhau 30 cm ở phía trên, lối đi màu cát ở phía dưới. Luống nào cũng có một gốc cây, có gốc mọc cỏ cao, có gốc nở hoa thấp. Sân 230 cm × 110 cm có tường.', v.im, 0.2)
    G = 2.4                                         # bề rộng gốc, cao 3,5

    def ban(co):
        hoa = [i for i in range(5) if i not in co]
        nhe = {'mass': 12, 'friction': 0.6, 'restitution': 0}
        vt = [vat(hop(XL[i], YL, G, G, 8, '#16A34A', dict(nhe), z0=3.5), 'ngọn cỏ ở luống %d' % (i + 1), 'grass top in bed %d' % (i + 1)) for i in co]
        vt += [vat(hop(XL[i], YL, G, G, 2.5, '#EC4899', dict(nhe), z0=3.5), 'bông hoa ở luống %d' % (i + 1), 'flower in bed %d' % (i + 1)) for i in hoa]
        vt += [vat(hop(x, YL, G, G, 3.5, '#4D7C0F'), 'gốc %d' % (i + 1), 'stump %d' % (i + 1)) for i, x in enumerate(XL)]
        return {'vatThe': vt, 'vung': {'c%d' % (n + 1): {'x': XL[i], 'y': YL} for n, i in enumerate(co)}}
    du = [{'loai': 'diemToiThieu', 'diem': 21, 'moTa': 'Cắt đủ ba ngọn cỏ cao (21 điểm)'}, {'loai': 'vatTheConNguyen', 'vatThe': [3, 4], 'moTa': 'Hai bông hoa còn nguyên trên gốc'}]
    ct = [['dongCoToi', 'C', 60, 500], ['lap', 5, [['neu', ['<', ['kc'], 40], [['di', 27], ['lui', 27]]], ['phai', 90], ['di', 30], ['trai', 90]]]]
    W.luu_wro(NAM, 'e', 2, 'chi-cat-co-cao', san, {
        'tieuDe': 'Chỉ cắt cỏ cao', 'tieuDeEn': 'Cut only the tall grass', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XL[0], 'y': YX, 'goc': 0}, 'vatThe': [], 'bienThe': [ban(c) for c in ((0, 2, 3), (1, 2, 4), (0, 1, 4), (1, 3, 4))],
        'vung': {'c%d' % (n + 1): vung(XL[n], YL, 4, 5, ten='gốc cỏ %d' % (n + 1), tenEn='grass stump %d' % (n + 1), an=True) for n in range(3)},
        'diemSo': [{'vatThe': n, 'vung': 'c%d' % (n + 1), 'ngoai': True, 'diem': 7} for n in range(3)],
        'hienTiaDo': True, 'soDo': ['khoangCach', 'thoiGian'],
        'deBai': 'Năm luống cây, **ba luống có cỏ mọc cao**, **hai luống có hoa thấp**. Hãy cắt ngọn cỏ rơi khỏi gốc, và **đừng đụng vào hoa**. Mỗi ngọn cỏ rơi khỏi gốc được **7 điểm**.\n\n'
                 'Mỗi lần bấm Chạy, cỏ và hoa **đổi chỗ**, nên xe phải tự nhận ra.\n\n'
                 '**Số đo**: gốc nào cũng cao **3,5 cm**. Cỏ cao tới **11,5 cm**, hoa chỉ cao tới **6 cm**. Các luống cách nhau **30 cm**, xe đứng cách hàng luống **40 cm**.\n\n'
                 'Xe có **cảm biến siêu âm** gắn ở độ cao **10,6 cm** và **lưỡi cắt** trước mũi. Lưỡi không tự chạy: xe tiến vào luống thì lưỡi đẩy ngọn cỏ rơi khỏi gốc. **Động cơ C** nâng lưỡi: góc 0° thì đáy lưỡi cách sàn **1 cm**, cứ quay **360°** lưỡi lên thêm **2,51 cm**. Lưỡi phải cao hơn gốc cây. Nên quay C tới góc nào?',
        'nguyenLi': '**Cảm biến cao thì chỉ thấy vật cao.** Siêu âm phát ra một chùm sóng gần như nằm ngang, gặp vật thì dội về. Thời gian đi và về nhân với tốc độ âm thanh (khoảng 343 m/s) rồi chia đôi là khoảng cách. Ở độ cao 10,6 cm, chùm sóng gặp ngọn cỏ 11,5 cm nên dội về sớm. Nó bay qua phía trên bông hoa 6 cm và tới tận tường sau, nên số đo lớn hẳn.\n\n'
                    '**Tính độ cao lưỡi cắt.** Lưỡi lên cao đều theo góc quay: góc tăng gấp đôi thì phần nâng thêm cũng gấp đôi. Nhớ cộng độ cao có sẵn lúc góc bằng 0. Lưỡi chỉ cần cao hơn gốc một chút, nên có nhiều góc dùng được.\n\n'
                    '**Vì sao ngọn rơi mà gốc đứng yên?** Lưỡi chỉ đẩy vào ngọn. Lực đẩy lớn hơn **ma sát** giữa ngọn và gốc nên ngọn trượt đi. Khi trọng tâm của ngọn ra ngoài mặt gốc, trọng lực làm nó đổ xuống.\n\n'
                    'Nói với học sinh: bạn giơ tay ngang trán rồi đi qua lớp. Tay chạm người lớn, còn em bé thì chui lọt bên dưới.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 14, 'moTa': 'Cắt ít nhất hai ngọn cỏ (14 điểm)'}],
        'sao': [
            {'moTa': 'Cắt ít nhất hai ngọn cỏ'},
            {'moTa': 'Cắt đủ ba ngọn cỏ, hai bông hoa còn nguyên', 'dieuKien': du},
            {'moTa': 'Cắt đủ, hoa còn nguyên, có vòng lặp và khối nếu, tối đa 12 khối', 'dieuKien': du + [CAN_LAP, CAN_NEU, khoi_toi_da(12)]},
        ],
        'goiY': ba_muc('Bật "Hiện tia đo" và kéo xe tới trước từng luống. Số đo trước cỏ và trước hoa khác nhau thế nào?',
                       'Ở mỗi luống, xe hỏi một câu rồi chọn: cắt hay đi tiếp. Nó phải đứng ở đâu khi hỏi? Còn lưỡi cắt: lập bảng góc quay và độ cao lưỡi, rồi tìm độ cao vượt qua gốc mà vẫn chạm ngọn cỏ.',
                       'Xe bỏ qua cỏ mà lại lao vào hoa? Có cỏ thì sóng dội về sớm hay muộn, số đo lớn hay nhỏ? Gốc cây cũng bị đẩy đi thì lưỡi còn thấp. Các luống sau bị lệch thì xem cắt xong xe đã lùi về đúng hàng chưa.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe cắt cỏ có lưỡi nâng hạ',
        'giaiThichXe': 'Thanh trượt ở mũi mang một đầu thép làm lưỡi cắt, động cơ C đưa lên xuống. Siêu âm gắn cao 10,6 cm nên chỉ thấy cỏ cao. Con quay giúp quay đúng 90°.',
        'xe': dict(W.xe_nang('#558b2f'), sa=[{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 10.6}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Đặt lưỡi cắt một lần ở đầu chương trình. Trước mỗi luống, khối "nếu" hỏi siêu âm: gần thì là cỏ cao, đi tới cắt rồi lùi về. Xa thì là hoa, bỏ qua.',
        'sao': 3,
    })


# ---------- Elementary 3. Chở cỏ dại với pin có hạn: so sánh phương án ----------
def cho_co_dai():
    san, S, XC, GAN, XA, Y = 'wro-2022-vuon-rau', -60, [-90, -30, 30], -60, 90, 36
    v = bai_co(240, 110)
    v.hop(0, 0, 232, 30, LOI)
    for i, x in enumerate(XC):
        v.hop(x, Y, 26, 20, DAT)
        for j in range(4):
            v.hop(x, Y - 7.5 + 5 * j, 26, 0.6, (122, 88, 60))
        chu(v, x + 8.5, 19, 'ABC'[i], (110, 92, 60), 5)
    for x, m, d in ((GAN, (176, 132, 84), '9'), (XA, (120, 78, 40), '12')):
        v.hop(x, -Y, 40, 22, (92, 60, 32))
        v.hop(x, -Y, 38, 20, m)
        chu(v, x + 14.5, -Y - 5.5, d, (255, 240, 205), 5)
    v.hop(S, 0, 22, 22, (70, 120, 210))
    v.hop(S, 0, 19, 19, LOI)
    for x in range(-90, 91, 30):
        v.hop(x, 0, 0.5, 6, (168, 146, 104))
    san_phang(san, 'Vườn rau và hai thùng ủ', 'Ba luống có cỏ dại A, B, C ở phía trên. Phía dưới có thùng ủ gần (9 điểm) và thùng ủ xa (12 điểm). Lối đi ở giữa có vạch chia 30 cm. Sân 240 cm × 110 cm có tường.', v.im, 0.2)
    vt = [tru(x, Y, 4.6, 3.6, '#DC2626', W.KEO_DUOC, ('cỏ dại ' + 'ABC'[i], 'weed ' + 'ABC'[i])) for i, x in enumerate(XC)]
    diem = lambda n: {'loai': 'diemToiThieu', 'diem': n}
    # chở(cỏ, thùng): từ x đang đứng tới cột cỏ, lấy, tới cột thùng, thả
    cho = ['dinhNghia', 'chở', [['goi', 'tới', BIEN('cỏ')], ['di', 19], HA, ['lui', 19], ['goi', 'tới', BIEN('thùng')], ['phai', 180], ['di', 19], GIO, ['lui', 19], ['phai', 180]], ['cỏ', 'thùng']]
    toi = ['dinhNghia', 'tới', [['phai', 90], ['di', ['-', BIEN('nơi'), BIEN('x')]], ['trai', 90], ['datBien', 'x', BIEN('nơi')]], ['nơi']]
    ct = [GIO, ['toc', 70], ['datBien', 'x', S], ['goi', 'chở', -90, -60], ['goi', 'chở', -30, 81], ['goi', 'chở', 30, 93], cho, toi]
    W.luu_wro(NAM, 'e', 3, 'cho-co-dai-tiet-kiem-pin', san, {
        'tieuDe': 'Chở cỏ dại, tiết kiệm pin', 'tieuDeEn': 'Haul the weeds, save the battery', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': S, 'y': 0, 'goc': 0}, 'vatThe': vt,
        'vung': {'gan': vung(GAN, -Y, 38, 20, ten='thùng ủ gần', tenEn='near compost bin', an=True), 'xa': vung(XA, -Y, 38, 20, ten='thùng ủ xa', tenEn='far compost bin', an=True)},
        'diemSo': [{'vatThe': [0, 1, 2], 'vung': 'gan', 'diem': 9}, {'vatThe': [0, 1, 2], 'vung': 'xa', 'diem': 12}],
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Ba cây **cỏ dại A, B, C** mọc trong vườn rau. Hãy chở chúng vào thùng ủ phân. **Thùng gần** được **9 điểm** một cây, **thùng xa** được **12 điểm** một cây.\n\n'
                 'Pin chỉ đủ cho xe đi tổng cộng **580 cm**, tính cả lúc lùi. Hãy tìm cách được ít nhất **33 điểm** mà không hết pin. Cây nào vào thùng nào, và chở cây nào trước?\n\n'
                 '**Số đo**: xe đứng ở lối đi giữa, vị trí **x = −60**. Cỏ dại A ở **−90**, B ở **−30**, C ở **30**. Thùng gần ở **−60**, thùng xa ở **90**. Cỏ dại và thùng ủ đều cách lối đi giữa **36 cm**. Thùng rộng 38 cm, nên thả lệch nhau vài xentimét cho hai cây khỏi đụng nhau.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Lập bảng trước khi chạy.** Mỗi chuyến có một phần cố định là các đoạn đi vào và lùi ra, giống nhau ở mọi cách chọn. Phần thay đổi là đi dọc lối, bằng tổng các **khoảng cách trên trục số** |x₂ − x₁|.\n\n'
                    '**Hai đầu mút.** Tính trước hai cách cực đoan: tất cả vào thùng xa và tất cả vào thùng gần. Một cách nhiều điểm nhưng tốn pin, một cách tiết kiệm nhưng ít điểm. Cách cần tìm nằm ở giữa.\n\n'
                    '**Thứ tự cũng quan trọng.** Cùng một cách chia cây, đổi thứ tự chở thì quãng đi không giữa hai chuyến cũng đổi. Hãy thử vài thứ tự rồi so với 580 cm.\n\n'
                    'Tìm cách tốt nhất khi tài nguyên có hạn gọi là bài toán **tối ưu**. Xe giao hàng ngày nào cũng giải bài này.\n\n'
                    'Nói với học sinh: bạn có 20 nghìn để mua quà vặt. Không mua món đắt nhất cho cả ba lần được, nên phải chọn lần nào mua món rẻ.',
        'mucTieu': [dict(diem(27), moTa='Chở cả ba cây cỏ dại vào thùng ủ (27 điểm)')],
        'sao': [
            {'moTa': 'Chở cả ba cây cỏ dại vào thùng ủ'},
            {'moTa': 'Được ít nhất 33 điểm', 'dieuKien': [diem(33)]},
            {'moTa': 'Được ít nhất 33 điểm và đi không quá 580 cm', 'dieuKien': [diem(33), {'loai': 'quangDuongToiDa', 'cm': 580}]},
        ],
        'goiY': ba_muc('Chở **một cây** trước. Xe đứng ở −60, cây A ở −90: đi bao xa, về phía nào của xe? Cây nằm bên nào của lối đi, thùng nằm bên nào? Cây chui vào lồng được khi lồng ở trên cao hay dưới thấp?',
                       'Vẽ trục số, ghi A, B, C và hai thùng lên đó. Muốn đủ điểm thì mấy cây phải vào thùng xa? Lập bảng: mỗi cách chọn một dòng, cộng quãng đường của từng chuyến. Đừng quên đoạn đi không từ thùng về cây kế tiếp.',
                       'Xe hết pin giữa chừng? So quãng thật với bảng của bạn xem thiếu đoạn nào, thường là đoạn vào và lùi ra ở mỗi cây, mỗi thùng. Cây thứ hai đẩy cây thứ nhất ra khỏi thùng thì xem hai cây có bị thả đúng một chỗ không.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe chở cỏ có lồng trên cánh tay', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C nâng hạ. Con quay giúp quay đúng 90° và 180°.',
        'xe': W.xe_long('#6d4c41'), 'chuongTrinh': ct,
        'giaiThichCode': 'Khối "chở" nhận hai số: cột có cỏ và cột có thùng. Muốn thử phương án khác chỉ cần đổi thứ tự và các con số ở ba lần gọi. Hai cây vào thùng xa thả ở 81 và 93 để không đụng nhau.',
        'sao': 3,
    })


# ---------- Elementary 4. Bật trạm bơm: đẩy cao mới lật ----------
def tram_bom():
    san, XT, YT, YX, B, H = 'wro-2022-tram-bom', [-40, 0, 40], 26, -14, 6, 10
    v = bai_co(210, 110)
    v.hop(0, YX, 190, 30, LOI)
    for i, x in enumerate(XT):
        v.hop(x, YT + 5, 22, 28, (148, 163, 184))
        v.hop(x, YT + 5, 20, 26, (203, 213, 225))
        v.hop(x, YT, 7, 7, (100, 116, 139))
        net(v, [(x, YT + 19), (x, 55)], (56, 140, 214), 2.4)
        chu(v, x, YX - 10, str(i + 1), (150, 128, 88), 5)
    san_phang(san, 'Ba trạm bơm nước', 'Ba bệ xám cách nhau 40 cm, mỗi bệ có một trụ công tắc đen, mặt xanh lá quay về phía xe. Sau mỗi bệ có hàng rào trắng. Sân 210 cm × 110 cm có tường.', v.im, 0.2)
    # Ảnh sáu mặt của trụ (3 × 2 ô): mặt nhìn về phía xe màu xanh lá, các mặt khác đen
    im = Image.new('RGB', (384, 256), (38, 42, 50))
    d = ImageDraw.Draw(im)
    d.rectangle([128, 128, 255, 255], fill=(120, 255, 150))
    d.ellipse([172, 166, 212, 222], fill=(20, 90, 190))
    d.polygon([(192, 138), (176, 180), (208, 180)], fill=(20, 90, 190))
    im.save(os.path.join(W.k.k.GOC, 'san', san, 'tru.png'))
    vt = [vat(hop(x, YT, B, B, H, '#FFFFFF', {'mass': 40, 'friction': 0.8, 'restitution': 0}), 'trụ bơm %d' % (i + 1), 'pump switch %d' % (i + 1),
              imageType='all', imageURL='san-robot-ao/san/%s/tru.png' % san) for i, x in enumerate(XT)]
    vt += [vat(hop(x, YT + 20, 24, 1.5, 5, '#F8FAFC', dict(GIU)), 'hàng rào %d' % (i + 1), 'fence %d' % (i + 1)) for i, x in enumerate(XT)]
    lat = lambda i: [{'loai': 'vatTheNhacCao', 'vatThe': i, 'cao': 0.5, 'moTa': 'Trụ %d đã lật qua cạnh đáy' % (i + 1)},
                     {'loai': 'vatTheTrongVung', 'vatThe': i, 'vung': 'be%d' % (i + 1), 'moTa': 'Trụ %d nằm trên bệ' % (i + 1)}]
    du = lat(0) + lat(1) + lat(2)
    W.luu_wro(NAM, 'e', 4, 'bat-ba-tram-bom', san, {
        'tieuDe': 'Bật ba trạm bơm nước', 'tieuDeEn': 'Switch on three water pumps', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XT[0], 'y': YX, 'goc': 0}, 'vatThe': vt,
        'vung': {'be%d' % (i + 1): vung(x, YT + 9.5, 12, 8, ten='bệ %d' % (i + 1), tenEn='base %d' % (i + 1), an=True) for i, x in enumerate(XT)},
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Vườn hết nước vì ba trạm bơm đang tắt. Mỗi trạm có một **trụ công tắc** màu đen, mặt **xanh lá** quay về phía xe. Hãy **đẩy đổ** trụ ra phía sau để mặt xanh lá ngửa lên trên, máy bơm sẽ chạy.\n\n'
                 'Trụ phải **lật** nằm xuống bệ, không phải trượt đi. Đừng đẩy nó đụng vào **hàng rào trắng** phía sau.\n\n'
                 '**Số đo**: trụ cao **10 cm**, đáy vuông cạnh **6 cm**. Ba trụ cách nhau **40 cm**. Từ trục bánh xe tới tâm trụ là **40 cm**, còn đầu đẩy nhô ra phía trước nên chạm trụ sớm hơn. Trụ đã lật mà xe còn tiến nhiều thì trụ bị đẩy ra khỏi bệ.\n\n'
                 'Trước mũi xe có một **đầu đẩy** nâng hạ bằng **động cơ C**: góc **0** là thấp nhất (gần sàn), góc **850** là cao nhất (khoảng 7 cm). Hãy thử đẩy thấp và đẩy cao, xem trụ làm gì khác nhau.',
        'nguyenLi': '**Trượt hay lật?** Khi đẩy, có hai việc tranh nhau. Muốn **trượt**, lực đẩy phải thắng ma sát: F = μP. Muốn **lật** quanh cạnh đáy phía sau, **mô-men** của lực đẩy phải thắng mô-men của trọng lực: F × h = P × 3 (3 cm là nửa đáy). Việc nào cần lực nhỏ hơn thì xảy ra trước.\n\n'
                    'Suy ra trụ lật khi độ cao đẩy **h > 3 : μ**. Hệ số ma sát μ ở đây khoảng 0,8. Hãy tính xem phải đẩy cao hơn bao nhiêu, rồi so với độ cao của đầu đẩy ở hai góc ghi trong đề.\n\n'
                    '**Khi nào nó tự đổ nốt?** Lúc nghiêng, trọng tâm bị nâng lên dần. Khi trọng tâm vượt qua phía trên cạnh đáy, trọng lực đổi vai: đang giữ trụ đứng thì quay sang kéo nó đổ. Từ đó không cần đẩy nữa.\n\n'
                    'Khung bài chấm "đã lật" bằng đúng ý đó: nó đo xem tâm trụ có vồng lên ít nhất 0,5 cm trước khi nằm xuống không. Trụ trượt thì tâm không lên cao.\n\n'
                    'Nói với học sinh: muốn đẩy đổ một chồng sách thì đẩy ở quyển trên cùng. Đẩy quyển dưới cùng thì cả chồng chỉ trượt trên bàn.',
        'mucTieu': lat(0),
        'sao': [
            {'moTa': 'Lật được trụ bơm số 1'},
            {'moTa': 'Lật đủ ba trụ, hàng rào còn nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [3, 4, 5]}]},
            {'moTa': 'Lật đủ ba trụ, có vòng lặp, tối đa 8 khối', 'dieuKien': du + [CAN_LAP, khoi_toi_da(8)]},
        ],
        'goiY': ba_muc('Để góc C bằng 0 rồi đẩy thử một trụ. Nó đổ hay chỉ trượt? Bạn sẽ đẩy một cái tủ cao ở chỗ nào để nó đổ?',
                       'Dựng hộp sữa lên bàn, lấy một ngón tay đẩy ở sát đáy rồi đẩy ở gần đỉnh. Chỗ đẩy nào làm hộp đổ? Robot đổi chỗ đẩy bằng cách nào, và phải đổi trước hay sau khi chạm trụ?',
                       'Trụ đổ rồi mà chưa được tính, hoặc đụng hàng rào? Xe đẩy quá sâu. Trụ chưa đổ hẳn thì tiến thêm một chút. Trụ thứ hai bị lệch thì xem sau trụ thứ nhất xe đã trở về đúng hàng, đúng hướng chưa.'),
        'thoiGianToiDa': 100,
    }, {
        'tenXe': 'Xe thợ bơm có đầu đẩy nâng hạ', 'giaiThichXe': 'Thanh trượt ở mũi mang đầu đẩy bằng thép, động cơ C đưa lên xuống nên chọn được độ cao đẩy. Con quay giúp quay đúng 90°.',
        'xe': W.xe_nang('#0277bd'), 'chuongTrinh': [['dongCoToi', 'C', 60, 850], ['lap', 3, [['di', 28], ['lui', 28], ['phai', 90], ['di', 40], ['trai', 90]]]],
        'giaiThichCode': 'Đầu đẩy lên cao nhất một lần ở đầu chương trình. Mỗi vòng lặp đẩy đổ một trụ rồi sang trụ bên cạnh.',
        'sao': 3,
    })


def nen_nha_may(rong, dai):
    v = Ve(rong, dai, (214, 218, 224))
    for i in range(int(rong / 20) + 1):
        v.hop(-rong / 2 + i * 20, 0, 0.4, dai, (202, 207, 214))
    for j in range(int(dai / 20) + 1):
        v.hop(0, -dai / 2 + j * 20, rong, 0.4, (202, 207, 214))
    return v


# ---------- Junior 1. Đánh dấu người bị nạn lên bản đồ tỉ lệ 1 : 2 ----------
def danh_dau():
    san, X0, YN, YO = 'wro-2022-ban-do-cuu-nan', -60, 42, -50
    XP, XO, XT = [X0 + 40 * i for i in range(4)], [X0 + 20 * i for i in range(4)], [X0 + 90, X0 + 115]
    v = nen_nha_may(250, 140)
    v.hop(0, 43, 160, 44, (92, 100, 114))
    v.hop(0, 0, 250, 24, (236, 239, 243))
    v.hop((XO[0] + XO[3]) / 2, YO, 84, 24, (30, 64, 110))
    for i in range(4):
        v.hop(XP[i], 43, 37, 41, (112, 121, 136))
        chu(v, XP[i], 28, str(i), (226, 232, 240), 6)
        v.hop(XO[i], YO, 18, 18, (191, 219, 254))
        chu(v, XO[i] - 5.5, YO + 5.5, str(i), (30, 64, 110), 3.5)
        v.hop(XP[i], 0, 0.6, 8, (148, 156, 168))
    for x in XT:
        v.hop(x, YO, 12, 12, (250, 204, 21))
        v.hop(x, YO, 9.5, 9.5, (254, 243, 199))
    san_phang(san, 'Nhà máy và tấm bản đồ', 'Bốn phòng 0, 1, 2, 3 ở phía trên, cách nhau 40 cm. Phía dưới bên trái là bản đồ với bốn ô cách nhau 20 cm, bên phải là hai thẻ vàng. Hành lang trắng ở giữa. Sân 250 cm × 140 cm có tường.', v.im, 0.2)
    vt = [tru(x, YO, 4.6, 3, '#F59E0B', W.KEO_DUOC, ('thẻ ' + t, e + ' tag')) for x, t, e in zip(XT, ('thứ nhất', 'thứ hai'), ('first', 'second'))]
    vt += [hop(X0 - 20 + 40 * i, 43, 1.5, 42, 9, '#64748B') for i in range(5)]

    def ban(p):
        ng = []
        for i, (c, d, m) in zip(p, ((13, 6, '#2563EB'), (11, 5, '#DB2777'))):
            ng.append(vat(tru(XP[i], YN, d, c, m, 'fixed', ('người ở phòng %d' % i, 'person in room %d' % i)), 'người ở phòng %d' % i, 'person in room %d' % i))
            ng.append(vat(tru(XP[i], YN, d * 0.8, 3, '#FCD9B6', False, ('đầu', 'head'), z0=c), 'đầu', 'head'))
        return {'vatThe': ng, 'vung': {'a': {'x': XO[p[0]], 'y': YO}, 'b': {'x': XO[p[1]], 'y': YO}}}
    du = [{'loai': 'diemToiThieu', 'diem': 38, 'moTa': 'Đánh dấu đúng cả hai người (38 điểm)'}]
    ct = [GIO, ['toc', 70], ['datBien', 'x', 0], ['dsMoi', 'người'],
          ['lap', 4, [['neu', ['<', ['kc'], 45], [['dsThem', 'người', BIEN('x')]]], ['goi', 'tới', ['+', BIEN('x'), 40]]]],
          ['datBien', 'thẻ', 90],
          ['moi', 'p', 'người', [['goi', 'tới', BIEN('thẻ')], ['phai', 90], ['di', 33], HA, ['lui', 33], ['trai', 90],
                                 ['goi', 'tới', ['/', BIEN('p'), 2]], ['phai', 90], ['di', 33], GIO, ['lui', 33], ['trai', 90], ['tangBien', 'thẻ', 25]]],
          ['dinhNghia', 'tới', [['di', ['-', BIEN('nơi'), BIEN('x')]], ['datBien', 'x', BIEN('nơi')]], ['nơi']]]
    W.luu_wro(NAM, 'j', 1, 'danh-dau-nguoi-len-ban-do', san, {
        'tieuDe': 'Đánh dấu người bị nạn lên bản đồ', 'tieuDeEn': 'Mark the trapped people on the map', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': X0, 'y': 0, 'goc': 90}, 'vatThe': vt, 'bienThe': [ban(p) for p in ((0, 2), (1, 3), (0, 1), (2, 3))],
        'vung': {k: vung(XO[i], YO, 17, ten='ô bản đồ của người thứ ' + t, tenEn=e + ' person on the map', an=True) for i, (k, t, e) in enumerate((('a', 'nhất', 'first'), ('b', 'hai', 'second')))},
        'diemSo': [{'vatThe': [0, 1], 'vung': 'a', 'diem': 19}, {'vatThe': [0, 1], 'vung': 'b', 'diem': 19}],
        'hienTiaDo': True, 'soDo': ['khoangCach', 'quangDuong', 'thoiGian'],
        'deBai': 'Nhà máy gặp nạn, có **hai người** kẹt trong bốn phòng. Đội cứu hộ ở ngoài cần biết họ ở phòng nào. Hãy tìm hai người, rồi đặt **hai thẻ vàng** vào đúng ô trên **bản đồ**. Mỗi thẻ đúng ô được **19 điểm**.\n\n'
                 'Mỗi lần bấm Chạy, hai người lại ở **phòng khác**.\n\n'
                 '**Số đo**: gọi chỗ xe xuất phát là **x = 0**, mũi xe hướng theo chiều x tăng. Phòng 0, 1, 2, 3 ở **x = 0, 40, 80, 120**. Bản đồ vẽ theo **tỉ lệ 1 : 2**, nên các ô của nó ở **x = 0, 20, 40, 60**. Hai thẻ vàng ở **x = 90** và **x = 115**. Hàng bản đồ và thẻ cách hành lang **50 cm** về bên phải xe.\n\n'
                 '**Siêu âm** gắn bên trái xe, nhìn thẳng vào phòng. Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Tỉ lệ bản đồ là phép nhân.** Tỉ lệ 1 : 2 nghĩa là 1 cm trên bản đồ ứng với 2 cm ngoài thật. Hai đại lượng này **tỉ lệ thuận**, nên một phép tính dùng được cho mọi phòng.\n\n'
                    '**Siêu âm nhận ra người thế nào?** Phòng trống thì sóng bay tới tận tường sau, số đo lớn. Có người thì sóng dội về sớm, số đo nhỏ hẳn. Chọn ngưỡng ở khoảng giữa hai số đó là chắc nhất.\n\n'
                    '**Ghi trước, làm sau.** Xe đi hết bốn phòng và ghi lại chỗ có người, rồi mới đi đặt thẻ. Tách "đo" khỏi "hành động" làm chương trình dễ sửa, và có ba người thì cũng không phải viết lại.\n\n'
                    '**Độ dời có dấu.** Độ dời bằng chỗ cần tới trừ chỗ đang đứng. Kết quả âm thì xe lùi, nên không cần quay đầu.\n\n'
                    'Nói với học sinh: bạn vẽ sơ đồ lớp trên giấy, 1 cm trên giấy là 1 m ngoài lớp. Bàn cách cửa 4 m thì chấm bút cách cửa 4 cm.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 19, 'moTa': 'Đánh dấu đúng ít nhất một người (19 điểm)'}],
        'sao': [
            {'moTa': 'Đánh dấu đúng ít nhất một người'},
            {'moTa': 'Đánh dấu đúng cả hai người', 'dieuKien': du},
            {'moTa': 'Đúng cả hai, có vòng lặp và danh sách, trong 120 giây',
             'dieuKien': du + [CAN_LAP, W.can(['lists_create_with', 'lists_setIndex'], 'danh sách', 'a list'), {'loai': 'thoiGianDuoi', 'giay': 120}]},
        ],
        'goiY': ba_muc('Chạy xe dọc hành lang và nhìn số đo siêu âm. Trước phòng có người và phòng trống, số đo khác nhau bao nhiêu? Thẻ vàng mới là vật phải chở, còn người thì để yên. Thẻ nằm bên nào của xe?',
                       'Đội cứu hộ đi hết bốn phòng rồi mới dán thẻ lên bản đồ. Đi qua mỗi phòng, họ ghi gì vào sổ, và chỉ ghi khi nào? Con số ghi trong sổ và chỗ dán thẻ trên bản đồ liên hệ với nhau thế nào?',
                       'Thẻ vào nhầm ô? Lấy vị trí thật của người, đổi theo tỉ lệ bản đồ trên giấy, rồi so với chỗ xe dừng. Lấy thẻ thứ hai mà không có gì thì xem xe có quay lại đúng chỗ thẻ thứ nhất không. Xe đi sai hẳn thì xem nó có ghi lại chỗ đứng sau mỗi lần đi.'),
        'thoiGianToiDa': 180,
    }, {
        'tenXe': 'Xe trinh sát có siêu âm bên trái và lồng',
        'giaiThichXe': 'Siêu âm gắn bên trái nhìn vào phòng khi xe chạy dọc hành lang. Cánh tay ở mũi mang lồng để kéo thẻ. Con quay giữ hướng.',
        'xe': dict(W.xe_long('#c62828'), sa=[{'gia': 'trai', 'u': 1.5, 'goc': 0, 'cao': 9}]), 'chuongTrinh': ct,
        'giaiThichCode': 'Phần một đi qua bốn phòng và ghi x của phòng có người vào danh sách. Phần hai lấy từng mục p ra, kéo một thẻ tới ô p : 2 trên bản đồ. Biến "thẻ" tăng 25 để lần sau lấy thẻ thứ hai.',
        'sao': 3,
    })


# ---------- Junior 2. Dập lửa đúng phòng: tìm tuần tự, đủ thì dừng ----------
def dap_lua():
    san, XP, YL, YB = 'wro-2022-dap-lua', [-60, -20, 20, 60], 52, -36
    v = nen_nha_may(240, 150)
    v.hop(0, 48, 162, 54, (92, 100, 114))
    for i, x in enumerate(XP):
        v.hop(x, 48, 37, 51, (44, 44, 50))
        v.hop(x, 34, 20, 14, (58, 62, 74))
        chu(v, x + 13, 27, str(i + 1), (148, 163, 184), 5)
        v.hop(x, YB, 13, 13, (56, 140, 214))
        v.hop(x, YB, 10.5, 10.5, (219, 234, 254))
    v.hop(0, 0, 240, 0.8, (180, 187, 197))
    san_phang(san, 'Nhà máy bốn phòng', 'Bốn phòng nền tối ở phía trên, cách nhau 40 cm. Đối diện mỗi phòng, ở phía dưới, có một bình nước xanh dương. Hành lang ở giữa. Sân 240 cm × 150 cm có tường.', v.im, 0.2)
    vt = [tru(x, YB, 4.6, 3.6, '#2563EB', W.KEO_DUOC, ('bình nước %d' % (i + 1), 'water bottle %d' % (i + 1))) for i, x in enumerate(XP)]
    vt += [hop(-80 + 40 * i, 48, 1.5, 52, 9, '#64748B') for i in range(5)]

    def ban(lua, nguoi):
        vs = [vat(tru(XP[i], YL, 6, 7, '#DC2626', dict(GIU), ('đám cháy ở phòng %d' % (i + 1), 'fire in room %d' % (i + 1))), 'đám cháy ở phòng %d' % (i + 1), 'fire in room %d' % (i + 1)) for i in lua]
        vs.append(vat(tru(XP[nguoi], YL, 6, 9, '#FACC15', dict(GIU), ('người', 'person')), 'người ở phòng %d' % (nguoi + 1), 'person in room %d' % (nguoi + 1)))
        return {'vatThe': vs, 'diemSo': [{'vatThe': [0, 1, 2, 3], 'vung': 'p%d' % (i + 1), 'diem': 15 if i in lua else -3} for i in range(4)]}
    ds = [ban((0, 2), 1), ban((1, 2), 0), ban((0, 1), 2), ban((1, 3), 2)]
    du = [{'loai': 'diemToiThieu', 'diem': 30, 'moTa': 'Mỗi phòng cháy có một bình nước, không phí bình nào (30 điểm)'}]
    ct = [GIO, ['toc', 70], ['datBien', 'đã dập', 0],
          ['lapDen', ['=', BIEN('đã dập'), 2], [
              ['di', 26], ['datBien', 'cháy', 0], ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'cháy', 1]]], ['lui', 26],
              ['neu', ['=', BIEN('cháy'), 1], [['phai', 180], ['di', 19], HA, ['lui', 19], ['phai', 180], ['di', 18], GIO, ['lui', 18], ['tangBien', 'đã dập', 1]]],
              ['phai', 90], ['di', 40], ['trai', 90]]]]
    W.luu_wro(NAM, 'j', 2, 'dap-lua-dung-phong', san, {
        'tieuDe': 'Dập lửa đúng phòng', 'tieuDeEn': 'Put out the right fires', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': XP[0], 'y': 0, 'goc': 0}, 'vatThe': vt, 'bienThe': ds,
        'vung': {'p%d' % (i + 1): vung(x, 48, 37, 51, ten='phòng %d' % (i + 1), tenEn='room %d' % (i + 1), an=True) for i, x in enumerate(XP)},
        'diemSo': ds[0]['diemSo'],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'quangDuong', 'thoiGian'],
        'deBai': 'Nhà máy có **hai phòng cháy** (cột **đỏ**), một phòng có **người** (cột **vàng**), một phòng trống. Hãy đưa **một bình nước** vào **mỗi phòng cháy**. Đúng phòng được **15 điểm**, đưa nước vào phòng không cháy bị **trừ 3 điểm**.\n\n'
                 'Mỗi lần bấm Chạy, đám cháy ở **phòng khác**. Dập xong đám thứ hai thì **dừng**, không đi xem các phòng còn lại.\n\n'
                 '**Số đo**: bốn phòng cách nhau **40 cm**, xe đứng ở hành lang trước phòng 1. Cột lửa cách hành lang **52 cm** về phía trước. Đối diện mỗi phòng có một bình nước, cách hành lang **36 cm** về phía sau.\n\n'
                 'Xe có **cánh tay mang lồng** (cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** ở đầu tay thấy rõ vật khi vật cách trục bánh **26 cm**. Lúc xuất phát lồng đang hạ. Lồng đang hạ thì vật không chui vào được. Hạ lồng xuống đúng chỗ có vật thì lồng trùm lấy vật và kéo vật theo xe, giơ lồng thì vật ở lại chỗ đó.',
        'nguyenLi': '**Tìm kiếm tuần tự.** Xem lần lượt từng phòng, gặp phòng cháy thì xử lí. Biết trước có đúng hai đám cháy, nên đủ hai là dừng được. May thì xong sau hai phòng, xui mới phải xem cả bốn. Số phòng phải xem không biết trước, chỉ biết khi nào thì đủ.\n\n'
                    '**Nhìn rồi nhớ.** Cảm biến chỉ thấy màu khi xe đang ở gần cột lửa. Lùi ra lấy nước là không thấy nữa. Vì vậy điều vừa thấy phải được ghi nhớ ngay lúc đó, rồi mới quyết định.\n\n'
                    '**Nước dập lửa thế nào?** Lửa cần ba thứ: chất cháy, khí oxygen và nhiệt độ đủ cao. Nước hoá hơi thu rất nhiều nhiệt, khoảng 2,3 triệu jun cho mỗi kilôgam, nên vật cháy nguội xuống dưới nhiệt độ cháy. Hơi nước còn đẩy bớt không khí ra xa. Cháy xăng dầu hoặc cháy điện thì **không** được dùng nước.\n\n'
                    'Nói với học sinh: bạn mất hai chiếc bút trong bốn ngăn kéo. Tìm đủ hai chiếc rồi thì không cần mở ngăn còn lại.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 12, 'moTa': 'Dập được ít nhất một đám cháy (12 điểm trở lên)'}],
        'sao': [
            {'moTa': 'Dập được ít nhất một đám cháy'},
            {'moTa': 'Dập cả hai đám cháy, không phí bình nước nào', 'dieuKien': du},
            {'moTa': 'Dập cả hai, không đụng cột lửa và người, dùng khối "lặp cho đến khi"',
             'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [9, 10, 11]}, W.can(['controls_whileUntil'], 'lặp cho đến khi', 'repeat until')]},
        ],
        'goiY': ba_muc('Làm **một phòng** trước. Lúc xuất phát xe nhìn vào phòng 1, nhưng cột lửa còn quá xa để thấy màu: xe phải đứng ở đâu mới nhìn rõ? Bình nước ở phía ngược lại, vậy nhìn xong thì xe làm gì?',
                       'Xe cần nhớ hai điều khác nhau: **phòng này** có cháy không, và **đã dập** được mấy đám. Quay lưng đi lấy nước thì xe không còn thấy phòng nữa, nên phải nhớ. Điều nào phải xoá đi khi sang phòng mới, điều nào phải giữ?',
                       'Bình nước không đi theo xe? Xem lồng ở đâu lúc tiến vào bình. Phòng trống cũng bị đưa nước vào thì xem xe có còn nhớ kết quả của phòng trước không. Bình đụng cột lửa thì nhớ rằng bình ở trước trục bánh.'),
        'thoiGianToiDa': 200,
    }, {
        'tenXe': 'Xe chữa cháy: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng để kéo bình nước, động cơ cổng C. Cảm biến màu nhìn xa trên mũi phân biệt lửa đỏ với người áo vàng. Con quay giúp quay đúng 90° và 180°.',
        'xe': W.xe_long('#d84315', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp xem một phòng. Biến "cháy" nhớ màu vừa nhìn thấy, biến "đã dập" đếm số đám cháy đã xử lí. Đếm đủ hai thì vòng lặp dừng.',
        'sao': 3,
    })


for f in (bo_rua, cat_co, cho_co_dai, tram_bom, danh_dau, dap_lua):
    f()
