# Sinh 10 bài đợt hai, mỗi bài dạy một kĩ năng chưa bài nào khác dạy:
#   gỡ lỗi, tối ưu đường đi, độ dời và Pythagore, đồ thị quãng đường theo thời gian, khối có tham số,
#   số nhị phân, danh sách, trung bình cộng, đo tốc độ, đo chu kì.
# Chạy: python3 scripts/san/tao-10-bai-ki-nang-2.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb của các bài do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/10-bai-ki-nang-2.json.
# Mô hình: Kenney Car Kit (CC0), có sẵn trong public/models.
import importlib.util, json, math, os, subprocess
from PIL import ImageFont

_dd = importlib.util.spec_from_file_location('kn1', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang.py'))
k = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k)
Ve, vung, hop, mo_hinh, san_phang, luu_bai, goi_y = k.Ve, k.vung, k.hop, k.mo_hinh, k.san_phang, k.luu_bai, k.goi_y
khoi_toi_da, CAN_LAP, SA_MUI, XE_GYRO, xe_gon, XE_GON = k.khoi_toi_da, k.CAN_LAP, k.SA_MUI, k.XE_GYRO, k.xe_gon, k.g5.XE_GON
CAN_BIEN = {'loai': 'dungKhoi', 'khoi': ['variables_set', 'math_change'], 'tenKhoi': 'biến (đặt hoặc tăng)'}


def chu(v, x, y, s, mau, cao=8, neo='mm'):
    """Chữ cao chừng `cao` cm, neo giữa tại (x, y)."""
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(cao * v.k * 1.3))
    v.d.text(v.p(x, y), s, fill=mau, font=f, anchor=neo)


def net(v, diem, mau, day):
    v.d.line([v.p(*d) for d in diem], fill=mau, width=int(day * v.k), joint='curve')


def tron(v, x, y, r, mau):
    a, b = v.p(x - r, y + r), v.p(x + r, y - r)
    v.d.ellipse([a[0], a[1], b[0], b[1]], fill=mau)


def ma_bat_dau(ct):
    goc = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/san-robot-ao/core/code-mau.js')
    return subprocess.run(['node', '-e', 'console.log(require(process.argv[1]).xml(JSON.parse(process.argv[2])))', goc, json.dumps(ct)],
                          check=True, capture_output=True, text=True).stdout.strip()


def tam(x, y, rong, dai, mau):
    """Tấm màu mỏng nằm trên mặt sân, cảm biến màu đọc được."""
    return hop(x, y, rong, dai, 0.1, mau, False, castShadows=False, receiveShadows=False)


# ---------- 1. Gỡ lỗi: xe tưới hoa ----------
def go_loi():
    san = 'vuon-hoa'
    y0, c = -76, 36 * math.sqrt(0.5)
    diem = [(-14, y0)]
    for i in range(3):
        diem += [(-14 + c, y0 + (2 * i + 1) * c), (-14, y0 + (2 * i + 2) * c)]
    v = Ve(200, 200, (150, 190, 120))
    for i in range(-10, 11):
        if i % 2:
            v.hop(i * 10, 0, 10, 200, (143, 184, 113))
    net(v, diem, (222, 205, 170), 15)
    for x, y in diem:
        tron(v, x, y, 7.5, (222, 205, 170))
    MAU_HOA = [(229, 57, 53), (251, 140, 0), (253, 216, 53), (142, 36, 170), (236, 64, 122), (30, 136, 229)]
    for i, (x, y) in enumerate(diem[1:]):
        dx = 24 if i % 2 == 0 else -24
        v.hop(x + dx, y, 24, 14, (121, 85, 72))
        for a in (-7, 0, 7):
            for b in (-3, 3):
                for t in range(5):
                    tron(v, x + dx + a + 1.6 * math.cos(t * 1.257), y + b + 1.6 * math.sin(t * 1.257), 1.3, MAU_HOA[i])
                tron(v, x + dx + a, y + b, 1, (255, 249, 196))
    san_phang(san, 'Vườn hoa', 'Lối đi zíc zắc giữa sáu luống hoa, sân 200 cm × 200 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    vg = {'hoa%d' % (i + 1): vung(round(x, 1), round(y, 1), 13, ten='luống hoa %d' % (i + 1), tenEn='flower bed %d' % (i + 1), mau='lam')
          for i, (x, y) in enumerate(diem[1:])}
    dung = [['lap', 3, [['phai', 45], ['di', 36], ['trai', 90], ['di', 36], ['phai', 45]]]]
    luu_bai('02-vong-lap/03-go-loi-xe-tuoi-hoa', san, {
        'tieuDe': 'Tìm ba lỗi của xe tưới hoa', 'tieuDeEn': 'Find three bugs in the watering car', 'thuTu': 30,
        'viTriBatDau': {'x': -14, 'y': y0, 'goc': 0}, 'vung': vg,
        'maBatDau': ma_bat_dau([['lap', 2, [['phai', 45], ['di', 63], ['phai', 90], ['di', 36], ['phai', 45]]]]),
        'deBai': 'Bạn cùng lớp đã viết sẵn chương trình cho **xe tưới hoa**: đi theo lối zíc zắc, ghé đủ **sáu luống hoa** (ô lam) từ dưới lên trên rồi dừng ở luống số 6. Mỗi đoạn đường dài **36 cm**, chỗ ngoặt là góc vuông.\n\n'
                 'Nhưng chương trình có **đúng ba lỗi**: một số bị gõ nhầm, một chỗ quay sai chiều và một số lần lặp sai. Khung đã đủ khối, bạn **không cần thêm hay bớt khối nào**.\n\n'
                 'Bấm Chạy, quan sát xem robot sai **từ chỗ nào đầu tiên**, sửa một lỗi, rồi chạy lại.',
        'nguyenLi': 'Tìm lỗi (debug) là làm một **thí nghiệm khoa học** nhỏ: dự đoán robot sẽ đi thế nào, chạy thử, so sánh, rồi đặt giả thuyết xem khối nào gây ra chỗ khác nhau. Mỗi lượt chỉ sửa **một** chỗ, vì đổi hai thứ cùng lúc thì không biết thứ nào có tác dụng. Trong vật lí, đó là nguyên tắc chỉ thay đổi một đại lượng và giữ nguyên các đại lượng khác.\n\n'
                    'Nên sửa lỗi xuất hiện **sớm nhất** trước. Robot đi theo hướng và vị trí của bước trước, nên một lỗi ở đầu làm mọi bước sau trông đều sai.\n\n'
                    'Có một phép kiểm tra nhanh cho vòng lặp này: sau mỗi vòng, robot phải nhìn lại hướng ban đầu, tức là các góc quay cộng lại bằng 0. Quay phải tính dương, quay trái tính âm: 45 − 90 + 45 = **0°**. Nếu là 45 + 90 + 45 = 180° thì chắc chắn có góc sai chiều.\n\n'
                    'Nói với học sinh: bóng đèn không sáng thì bạn thử thay bóng, rồi mới thử công tắc, rồi mới thử dây. Thay cả ba thứ một lúc thì đèn sáng nhưng bạn không biết cái gì đã hỏng.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['hoa%d' % i for i in range(1, 7)], 'theoThuTu': True, 'moTa': 'Ghé đủ sáu luống hoa theo thứ tự'}],
        'sao': [
            {'moTa': 'Ghé đủ sáu luống hoa theo thứ tự'},
            {'moTa': 'Dừng ở luống hoa 6, mặt nhìn lên trên', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'hoa6'}, {'loai': 'huongCuoi', 'goc': 0, 'saiSo': 10}]},
            {'moTa': 'Vẫn chỉ 6 khối, có vòng lặp', 'dieuKien': [CAN_LAP, khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Robot đi đúng đoạn nào và bắt đầu sai ở đoạn nào? Khối nào điều khiển đoạn sai đầu tiên đó?',
                      'Đoạn thứ nhất dài quá: so số trong khối "đi tới" với 36 cm. Sửa xong thì xem ở chỗ ngoặt robot quay về bên nào.',
                      'Ba chỗ cần sửa: **63** thành **36** (gõ ngược hai chữ số), quay **phải** 90 thành quay **trái** 90, lặp **2** lần thành **3** lần.'),
        'thoiGianToiDa': 90,
    }, dict(XE_GON, xe=xe_gon('#2e7d32'), chuongTrinh=dung,
            giaiThichCode='Mỗi vòng lặp đi một chữ V nằm ngang: quay phải 45°, đi 36 cm tới luống hoa bên phải, quay trái 90°, đi 36 cm tới luống bên trái, rồi quay phải 45° để nhìn lại lên trên. Lặp 3 lần là đủ sáu luống.',
            sao=3))


# ---------- 2. Tối ưu: người đưa báo ----------
def dua_bao():
    san = 'pho-dua-bao'
    v = Ve(200, 200, (139, 181, 116))
    for i in range(-2, 3):
        v.hop(i * 40, 0, 22, 182, (128, 134, 143))
        v.hop(0, i * 40, 182, 22, (128, 134, 143))
    for i in range(-2, 3):
        for j in range(-2, 2):
            for t in (-6, 0, 6):
                v.hop(i * 40, j * 40 + 20 + t, 0.9, 3.4, (238, 238, 238))
                v.hop(j * 40 + 20 + t, i * 40, 3.4, 0.9, (238, 238, 238))
    san_phang(san, 'Khu phố đưa báo', 'Khu phố có 5 đường dọc và 5 đường ngang cách nhau 40 cm, sân 200 cm × 200 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    P = lambda c, h: (c * 40 - 80, h * 40 - 80)
    khach = [(0, 0), (2, 1), (2, 2), (3, 3), (4, 4)]
    vat = []
    for i in range(4):
        for j in range(4):
            x, y = i * 40 - 60, j * 40 - 60
            vat += [hop(x, y, 12, 12, 7, ['#EFE3CF', '#F5D7C4', '#DDE7EE', '#F3E9B8'][(i * 3 + j) % 4]),
                    hop(x, y, 9, 13.5, 2.5, ['#B5483A', '#7B5B4B', '#4F6F8F'][(i + 2 * j) % 3], False, z0=7)]
    ten = 'ABCDE'
    thu_tu = [2, 0, 3, 1, 4]        # tên nhà không gợi ý thứ tự
    vg = {}
    for i, (c, h) in enumerate(khach):
        x, y = P(c, h)
        vg['nha' + ten[thu_tu[i]]] = vung(x, y, 16, ten='nhà ' + ten[thu_tu[i]], tenEn='house ' + ten[thu_tu[i]], mau='vang')
    vg = dict(sorted(vg.items()))
    luu_bai('01-di-chuyen/06-dua-bao-duong-ngan-nhat', san, {
        'tieuDe': 'Đưa báo theo đường ngắn nhất', 'tieuDeEn': 'Shortest newspaper route', 'thuTu': 60,
        'soDo': ['quangDuong'],
        'viTriBatDau': {'x': 0, 'y': -80, 'goc': 0}, 'vatThe': vat, 'vung': vg,
        'deBai': 'Robot đi đưa báo cho **năm nhà** (ô vàng) trong khu phố. Các con đường cách nhau **40 cm**, giữa các con đường là nhà cửa nên robot phải đi theo đường phố.\n\n'
                 'Ghé nhà nào trước cũng được và dừng ở nhà cuối cùng. Nhưng bình của robot có hạn: hãy tìm **thứ tự** sao cho tổng quãng đường **ngắn nhất**. Bảng số đo cho biết robot đã đi bao nhiêu xentimét.\n\n'
                 'Trước khi lập trình, vẽ khu phố ra giấy và thử ít nhất **ba thứ tự** khác nhau. Nhà gần nhất có nên ghé đầu tiên không?',
        'nguyenLi': 'Đây là **bài toán người giao hàng**. Với 5 nhà có 5 × 4 × 3 × 2 × 1 = **120 thứ tự**. Với 10 nhà đã có hơn 3,6 triệu, nên các hãng giao hàng phải dùng máy tính và vẫn chỉ tìm được lời giải gần tốt nhất.\n\n'
                    'Cách nghĩ tự nhiên là "luôn đến nhà gần nhất", gọi là thuật toán **tham lam**. Ở đây cách đó cho 560 cm: robot đi thẳng lên và bỏ sót nhà ở góc dưới trái, cuối cùng phải quay lại rất xa. Lời giải tốt nhất chỉ **400 cm**: chịu đi ngược một đoạn lúc đầu. Lựa chọn tốt nhất ở từng bước chưa chắc cho kết quả tốt nhất cho cả chuyến.\n\n'
                    'Trong phố ô vuông, khoảng cách giữa hai điểm là **số ô ngang cộng số ô dọc**, không phải đường chéo. Quãng đường ngắn hơn thì công thắng ma sát A = F·s cũng nhỏ hơn, robot đỡ tốn pin.\n\n'
                    'Nói với học sinh: đi siêu thị, bạn sắp danh sách theo từng dãy kệ rồi mới đi. Nếu nhớ món nào đi lấy món đó, bạn sẽ đi qua một dãy kệ nhiều lần.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': list(vg), 'theoThuTu': False, 'moTa': 'Đưa báo đủ năm nhà'}],
        'sao': [
            {'moTa': 'Đưa báo đủ năm nhà'},
            {'moTa': 'Quãng đường không quá 500 cm, không đụng nhà nào', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': 500}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Đường ngắn nhất: không quá 415 cm', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': 415}]},
        ],
        'goiY': goi_y('Nhà nào nằm lẻ loi, xa các nhà còn lại? Nếu để nó đến cuối thì chuyện gì xảy ra?',
                      'Bốn nhà nằm dần về phía trên bên phải. Chỉ có một nhà ở góc dưới bên trái. Thử ghé nhà đó **trước**.',
                      'Thứ tự tốt nhất: rẽ trái đi 80 cm tới nhà ở góc dưới trái, lùi 80 cm về chỗ cũ, rồi đi lên 80 cm qua hai nhà, sau đó phải 40, lên 40, phải 40, lên 40.'),
        'thoiGianToiDa': 120,
    }, dict(XE_GON, xe=xe_gon('#c62828'),
            chuongTrinh=[['trai', 90], ['di', 80], ['lui', 80], ['phai', 90], ['di', 80], ['lap', 2, [['phai', 90], ['di', 40], ['trai', 90], ['di', 40]]]],
            giaiThichCode='Ghé nhà lẻ loi ở góc dưới trái trước, lùi về (khỏi phải quay đầu), rồi đi lên qua hai nhà. Hai nhà cuối nằm chéo như bậc thang nên lặp lại 2 lần "phải 40, lên 40". Tổng cộng 400 cm.',
            sao=3))


# ---------- 3. Độ dời, Pythagore: tàu về cảng ----------
def tau_ve_cang():
    san = 'bien-hai-dang'
    v = Ve(200, 200, (79, 151, 196))
    for i, y in enumerate(range(-94, 100, 13)):
        for x in range(-100 + (i % 2) * 14, 100, 28):
            v.d.arc([*v.p(x, y + 3), *v.p(x + 9, y - 3)], 200, 340, fill=(128, 185, 219), width=3)
    A, B, C = (-40, 40), (35, 40), (-40, -60)
    for x, y, r in ((-68, 52, 18), (64, 52, 18), (-5, -10, 0)):
        if r:
            tron(v, x, y, r, (236, 217, 164)); tron(v, x, y, r - 4, (126, 170, 96))
    net(v, [C, A, B], (222, 240, 250), 0.8)
    for x, y in (A, B, C):
        tron(v, x, y, 9, (222, 240, 250)); tron(v, x, y, 7.6, (79, 151, 196))
    chu(v, -50, -8, '100', (240, 250, 255), 5); chu(v, -2, 47, '75', (240, 250, 255), 5)
    san_phang(san, 'Vùng biển hai hải đăng', 'Mặt biển 200 cm × 200 cm có tường, hai đảo hải đăng ở trên. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    vat = []
    for x in (-68, 64):
        vat += [hop(x, 52, 9 - i, 9 - i, 6, '#F5F5F5' if i % 2 else '#D32F2F', z0=6 * i) for i in range(4)] + [hop(x, 52, 4, 4, 3, '#FFD54F', False, z0=24)]
    luu_bai('01-di-chuyen/07-tau-ve-cang-canh-huyen', san, {
        'tieuDe': 'Tàu về cảng theo đường thẳng', 'tieuDeEn': 'Sail straight back to port', 'thuTu': 70,
        'soDo': ['quangDuong', 'quayThan'],
        'viTriBatDau': {'x': C[0], 'y': C[1], 'goc': 0}, 'vatThe': vat,
        'vung': {'haiDang1': vung(*A, 14, ten='phao hải đăng 1', tenEn='lighthouse buoy 1', mau='vang'),
                 'haiDang2': vung(*B, 14, ten='phao hải đăng 2', tenEn='lighthouse buoy 2', mau='vang'),
                 'cang': vung(*C, 18, ten='cảng (ô xanh)', tenEn='port (green)', mau='xanh'),
                 'giuaCang': vung(*C, 9, ten='giữa cảng', tenEn='middle of the port', an=True)},
        'deBai': 'Robot là một con tàu kiểm tra hải đăng. Từ **cảng** (ô xanh), tàu chạy lên **100 cm** tới phao thứ nhất, rồi sang phải **75 cm** tới phao thứ hai.\n\n'
                 'Trời sắp có bão. Từ phao thứ hai, tàu phải **chạy thẳng về cảng**, không vòng lại đường cũ.\n\n'
                 'Hãy **tính** trước hai con số: tàu phải **quay phải bao nhiêu độ**, và chạy **bao nhiêu xentimét**?',
        'nguyenLi': 'Hai chặng đi và đường về tạo thành một **tam giác vuông**. Theo **định lí Pythagore**, đường về dài √(100² + 75²) = √15625 = **125 cm**. Đây là tam giác 3 : 4 : 5 phóng to 25 lần.\n\n'
                    'Góc của tam giác ở phao thứ hai có tan = 100 : 75, nên góc đó khoảng **53°**. Tàu đang nhìn sang phải, muốn nhìn về cảng thì phải quay góc **bù** với nó: 180° − 53° = **127°**.\n\n'
                    'Vật lí phân biệt hai đại lượng. **Quãng đường** là tổng chiều dài đã đi: 100 + 75 + 125 = 300 cm. **Độ dời** là vectơ nối thẳng từ điểm đầu tới điểm cuối. Tới phao thứ hai, quãng đường là 175 cm nhưng độ dời chỉ 125 cm. Về đến cảng, độ dời bằng **0** dù tàu đã chạy 300 cm.\n\n'
                    'Nói với học sinh: từ góc sân trường tới góc đối diện, bạn có thể đi men hai cạnh hoặc cắt chéo qua sân. Cả hai cách đều đến cùng một chỗ, nhưng đi chéo thì ngắn hơn.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['haiDang1', 'haiDang2'], 'theoThuTu': True, 'moTa': 'Ghé hai phao theo thứ tự'},
                    {'loai': 'dungTrongVung', 'vung': 'cang', 'moTa': 'Về dừng ở cảng'}],
        'sao': [
            {'moTa': 'Ghé hai phao rồi về cảng'},
            {'moTa': 'Về thẳng: tổng quãng đường không quá 310 cm', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': 310}]},
            {'moTa': 'Tính chính xác: dừng ngay giữa cảng, tối đa 5 khối', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giuaCang'}, khoi_toi_da(5)]},
        ],
        'goiY': goi_y('Vẽ đường đi ra giấy kẻ ô, tỉ lệ 1 ô là 25 cm. Đường về là cạnh nào của tam giác?',
                      'Đường về là cạnh huyền: √(100² + 75²). Dùng thước đo góc đo góc ở phao thứ hai, rồi lấy 180° trừ đi.',
                      'Lời giải 5 khối: đi 100, quay phải 90, đi 75, **quay phải 127**, **đi 125**.'),
        'thoiGianToiDa': 60,
    }, dict(XE_GON, xe=xe_gon('#1565c0'),
            chuongTrinh=[['di', 100], ['phai', 90], ['di', 75], ['phai', 127], ['di', 125]],
            giaiThichCode='Hai cạnh góc vuông là 100 và 75 cm nên cạnh huyền dài 125 cm. Góc trong tại phao thứ hai khoảng 53°, góc cần quay là 180° − 53° = 127°.',
            sao=3))


# ---------- 4. Đồ thị quãng đường theo thời gian ----------
def do_thi():
    san = 'do-thi-quang-duong'
    DT = [(0, 0), (4, 60), (7, 60), (9, 100), (13, 40)]
    gx, gs = (lambda t: -100 + 12 * t), (lambda s: -60 + s)
    LX = 90
    v = Ve(240, 160, (250, 250, 247))
    for t in range(0, 14):
        v.hop(gx(t), 0, 0.3, 120, (212, 219, 228))
        chu(v, gx(t), -66, str(t), (70, 80, 95), 4)
    for s in range(0, 120, 20):
        v.hop((gx(0) + LX + 14) / 2, gs(s), LX + 14 - gx(0), 0.3, (212, 219, 228))
        chu(v, gx(0) - 8, gs(s), str(s), (70, 80, 95), 4)
    v.hop(LX, 0, 30, 160, (92, 99, 112))
    for s in range(0, 120, 10):
        v.hop(LX + 11, gs(s), 6 if s % 20 else 8, 0.8, (245, 245, 245))
    v.hop(gx(0), 0, 0.9, 124, (50, 60, 75)); v.hop(gx(6.5), gs(0), 160, 0.9, (50, 60, 75))
    net(v, [(gx(t), gs(s)) for t, s in DT], (211, 47, 47), 1.8)
    for t, s in DT:
        tron(v, gx(t), gs(s), 2, (211, 47, 47))
    chu(v, gx(0) + 3, 71, 's (cm)', (50, 60, 75), 5, 'lm'); chu(v, gx(13) + 2, -74, 't (s)', (50, 60, 75), 5, 'rm')
    san_phang(san, 'Đồ thị quãng đường', 'Bên trái là đồ thị vị trí theo thời gian, bên phải là làn chạy có vạch chia cùng thang đo. Sân 240 cm × 160 cm có tường.', v.im, 0.2)
    luu_bai('03-hieu-chinh/06-chay-theo-do-thi', san, {
        'tieuDe': 'Chạy theo đồ thị', 'tieuDeEn': 'Drive the graph', 'thuTu': 60,
        'soDo': ['thoiGian', 'tien', 'tocDo'],
        'viTriBatDau': {'x': LX, 'y': gs(0), 'goc': 0},
        'vatThe': [hop(LX - 22, gs(0), 6, 6, 6, '#FB8C00', False), hop(gx(0), gs(0), 5, 5, 5, '#FB8C00', False)],
        'chuyenDong': [{'vatThe': 0, 'diem': [[t, LX - 22, gs(s), 0] for t, s in DT]}, {'vatThe': 1, 'diem': [[t, gx(t), gs(s), 0] for t, s in DT]}],
        'chuyenDongTheoXe': True,
        'deBai': 'Trên sân có vẽ một **đồ thị**: trục ngang là thời gian t (giây), trục đứng là vị trí s (cm) của robot trên làn chạy bên phải. Thang đo của đồ thị và của làn chạy **bằng nhau**.\n\n'
                 'Hãy cho robot chạy **đúng như đồ thị**. Khi robot bắt đầu lăn bánh, một khối cam chạy dọc đồ thị và một khối cam nữa chạy cạnh làn. Robot phải đi ngang hàng với nó suốt **13 giây**.\n\n'
                 'Đồ thị có bốn đoạn. Với mỗi đoạn, hãy đọc: robot đi mấy xentimét, trong mấy giây, tới hay lùi? Dùng khối **chạy bánh trái … % bánh phải … %** và khối **chờ**. Với xe này, **1 %** cho tốc độ khoảng **0,58 cm/s**.',
        'nguyenLi': 'Trên đồ thị vị trí theo thời gian, **độ dốc là vận tốc**: v = Δs/Δt.\n\n'
                    'Đoạn 1: 60 cm trong 4 s, v = **15 cm/s**. Đoạn 2: nằm ngang, Δs = 0 nên robot **đứng yên**, dù thời gian vẫn trôi. Đoạn 3 dốc hơn: 40 cm trong 2 s, v = **20 cm/s**. Đoạn 4 dốc xuống: −60 cm trong 4 s, v = **−15 cm/s**, dấu trừ nghĩa là chạy **lùi**.\n\n'
                    'Tốc độ xe tỉ lệ với phần trăm công suất, nên muốn 15 cm/s thì đặt 15 : 0,58 ≈ 26 %, muốn 20 cm/s thì đặt khoảng 34 %. Tại các chỗ gãy, đồ thị đòi vận tốc đổi ngay lập tức, nghĩa là gia tốc lớn vô hạn. Robot thật cần một thời gian ngắn để tăng tốc và hãm, nên luôn lệch một chút ở đó.\n\n'
                    'Nói với học sinh: đồ thị này không phải hình con đường. Robot chỉ chạy lên xuống trên một đường thẳng. Đồ thị là cuốn nhật kí ghi "giây này đang ở đâu": dốc đứng là đi nhanh, nằm ngang là đứng nghỉ, dốc xuống là quay về.',
        'mucTieu': [{'loai': 'baoSatVat', 'vatThe': 0, 'saiSo': 12, 'phanTram': 90}],
        'sao': [
            {'moTa': 'Bám đồ thị, lệch không quá 12 cm trong 90 % thời gian'},
            {'moTa': 'Bám sát hơn: lệch không quá 6 cm trong 90 % thời gian', 'dieuKien': [{'loai': 'baoSatVat', 'vatThe': 0, 'saiSo': 6, 'phanTram': 90}]},
            {'moTa': 'Tối đa 9 khối lệnh', 'dieuKien': [khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Lấy ngón tay di theo đồ thị từ trái sang phải và đếm giây. Lúc nào ngón tay đi ngang? Lúc đó robot làm gì?',
                      'Tính vận tốc từng đoạn bằng s chia t, rồi chia cho 0,58 để ra số phần trăm. Đoạn cuối dốc xuống nên số phần trăm là số âm.',
                      'Lời giải 9 khối: chạy bánh 26 26, chờ 4 giây; dừng, chờ 3 giây; chạy bánh 34 34, chờ 2 giây; chạy bánh −26 −26, chờ 4 giây; dừng.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe gọn chỉ có con quay',
        'giaiThichXe': 'Bài chỉ cần hai động cơ chạy đúng tốc độ trong đúng thời gian. Con quay trên nắp để xem bảng số đo, chương trình không dùng tới.',
        'xe': xe_gon('#ef6c00'),
        'chuongTrinh': [['banh', 26, 26], ['nghi', 4], ['dung'], ['nghi', 3], ['banh', 34, 34], ['nghi', 2], ['banh', -26, -26], ['nghi', 4], ['dung']],
        'giaiThichCode': 'Mỗi đoạn của đồ thị thành một cặp "chạy bánh, chờ". Số phần trăm là vận tốc của đoạn đó chia cho 0,58, số giây chờ là bề ngang của đoạn trên trục thời gian.',
        'sao': 3,
    })


# ---------- 5. Khối có tham số: ba đa giác ----------
def da_giac():
    hinh = [(3, 40), (4, 30), (6, 24)]
    X0, B, Y = -75, 60, -15
    buoc = []
    for i, (n, c) in enumerate(hinh):
        buoc += ([['nhac'], ['di', B], ['ha']] if i else []) + [['lap', n, [['di', c], ['trai', 360 / n]]]]
    ve = [['but'], ['lap', ['bien', 'n'], [['di', ['bien', 'canh']], ['trai', ['/', 360, ['bien', 'n']]]]], ['nhacBut']]
    luu_bai('07-but-ve/07-khoi-ve-da-giac', 'luoi-toa-do', {
        'tieuDe': 'Một khối vẽ mọi đa giác', 'tieuDeEn': 'One block draws any polygon', 'thuTu': 70,
        'viTriBatDau': {'x': X0, 'y': Y, 'goc': 90},
        'hinhMau': {'daGiac': {'buoc': buoc}},
        'deBai': 'Trên một hàng ngang có ba hình: **tam giác đều** cạnh **40 cm**, **hình vuông** cạnh **30 cm** và **lục giác đều** cạnh **24 cm**. Góc dưới trái của các hình cách đều nhau **60 cm**. Robot đứng ở góc dưới trái của tam giác, nhìn sang phải.\n\n'
                 'Hãy vẽ cả ba hình. Bạn có thể viết ba đoạn chương trình khác nhau, nhưng có cách gọn hơn: tạo **một khối** tên **đa giác** có hai **đầu vào** là **n** (số cạnh) và **canh** (độ dài cạnh), rồi gọi nó ba lần với các số khác nhau.\n\n'
                 'Để thêm đầu vào: vào nhóm **Khối của tôi**, kéo khối định nghĩa ra, bấm vào **bánh răng** trên khối đó.',
        'nguyenLi': 'Đi hết một vòng quanh đa giác, robot lại nhìn về hướng cũ, nên tổng các góc quay luôn bằng **360°**, dù hình có mấy cạnh. Đa giác đều có n góc quay bằng nhau, nên mỗi góc quay là **360° : n**. Tam giác quay 120°, hình vuông 90°, lục giác 60°.\n\n'
                    'Vì mọi đa giác đều theo **cùng một quy luật**, chỉ khác hai con số, ta viết quy luật một lần và để hai con số đó thành **tham số**. Công thức vật lí cũng như vậy: s = v·t dùng cho cả con kiến và máy bay, chỉ thay giá trị của v và t.\n\n'
                    'Cho n lớn dần thì góc quay nhỏ dần và hình càng giống đường tròn. Archimedes đã dùng đa giác 96 cạnh để tính số π.\n\n'
                    'Nói với học sinh: khối có tham số giống máy pha nước. Bạn chỉ có một cái máy, nhưng chọn vị cam hay vị chanh, cốc to hay cốc nhỏ thì ra ly khác nhau.',
        'mucTieu': [{'loai': 'veGiongMau', 'mau': 'daGiac', 'saiSo': 4, 'phu': 90, 'chinhXac': 90, 'moTa': 'Vẽ chồng khít lên ba đa giác'}],
        'sao': [
            {'moTa': 'Vẽ được ba đa giác, không có nét thừa'},
            {'moTa': 'Tạo khối riêng và gọi nó ít nhất 3 lần', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['procedures_callnoreturn', 'procedures_callreturn'], 'toiThieu': 3, 'tenKhoi': 'gọi khối tự tạo'}]},
            {'moTa': 'Tối đa 10 khối lệnh', 'dieuKien': [khoi_toi_da(10)]},
        ],
        'goiY': goi_y('Viết ba đoạn chương trình vẽ ba hình ra giấy, đặt cạnh nhau. Những con số nào khác nhau, phần nào giống hệt?',
                      'Trong khối **đa giác**: hạ bút, **lặp lại n lần** { đi tới **canh**, quay trái (**360 : n**) }, nhấc bút.',
                      'Lời giải 10 khối: khối **đa giác** như trên (5 khối), chương trình chính: đa giác(3, 40), đi 60, đa giác(4, 30), đi 60, đa giác(6, 24).'),
        'thoiGianToiDa': 150,
    }, dict(k.XE_VE, xe=k.xe_ve('#4527a0'),
            chuongTrinh=[['goi', 'đa giác', 3, 40], ['di', B], ['goi', 'đa giác', 4, 30], ['di', B], ['goi', 'đa giác', 6, 24], ['dinhNghia', 'đa giác', ve, ['n', 'canh']]],
            giaiThichCode='Khối "đa giác" nhận số cạnh n và độ dài cạnh, lặp n lần "đi một cạnh, quay trái 360 : n độ". Chương trình chính gọi khối đó ba lần với ba cặp số, giữa hai lần gọi đi 60 cm khi bút đã nhấc.',
            sao=3), anh='san/luoi-toa-do/thumb-da-giac.png')


# ---------- 6. Số nhị phân ----------
def nhi_phan():
    san = 'pho-nhi-phan'
    X0, YN = -87.5, 42
    v = Ve(240, 150, (232, 236, 226))
    v.hop(X0, -10, 24, 124, (150, 158, 170)); v.hop(0, YN, 200, 22, (150, 158, 170))
    mau = [(239, 154, 154), (255, 204, 128), (255, 245, 157), (165, 214, 167), (128, 222, 234), (144, 202, 249), (206, 147, 216), (244, 143, 177)]
    for i in range(8):
        x = X0 + 25 * i
        v.hop(x, 63, 20, 16, mau[i]); chu(v, x, 63, str(i), (40, 45, 55), 9)
        v.hop(x, YN, 15, 0.8, (236, 239, 243))
    for i, y in enumerate((-35, -10, 15)):
        v.hop(X0, y, 17, 17, (95, 103, 116)); chu(v, X0 + 23, y, str([4, 2, 1][i]), (90, 100, 115), 9)
    san_phang(san, 'Phố số nhà nhị phân', 'Ba ô mật mã ở đường dọc bên trái, tám nhà số 0 đến 7 trên đường ngang phía trên. Sân 240 cm × 150 cm có tường.', v.im, 0.2)
    def ban(so):
        bit = [int(c) for c in format(so, '03b')]
        return {'vatThe': [tam(X0, y, 15, 15, '#111111' if b else '#FFFFFF') for b, y in zip(bit, (-35, -10, 15))],
                'vung': {'nha': {'x': X0 + 25 * so, 'y': YN}}}
    luu_bai('03-cam-bien-mau/10-so-nha-nhi-phan', san, {
        'tieuDe': 'Số nhà viết bằng nhị phân', 'tieuDeEn': 'House number in binary', 'thuTu': 90,
        'soDo': ['mauGiua'],
        'viTriBatDau': {'x': X0, 'y': -60, 'goc': 0},
        'bienThe': [ban(5), ban(3), ban(6), ban(1), ban(4)],
        'vung': {'nha': vung(X0, YN, 18, ten='trước cửa nhà cần tìm', tenEn='in front of the right house', an=True)},
        'deBai': 'Robot giao hàng tới một trong **tám nhà** đánh số **0 đến 7**. Số nhà được ghi bằng **ba ô mật mã** trên đường: ô **đen** là số **1**, ô **trắng** là số **0**. Đây là một số **nhị phân**, chữ số hàng cao đọc trước.\n\n'
                 'Ba ô cách nhau **25 cm**, ô đầu cách robot **25 cm**. Đường ngang cách ô cuối **27 cm**. Nhà số 0 nằm ngay đầu đường ngang, mỗi nhà sau cách nhà trước **25 cm**.\n\n'
                 'Mỗi lần bấm Chạy, mật mã đổi khác. Robot phải tự đọc, tự đổi ra số và dừng **trước đúng nhà**.\n\n'
                 'Ví dụ: đen, trắng, đen là 101 trong hệ nhị phân, bằng 4 + 0 + 1 = **5**.',
        'nguyenLi': 'Hệ thập phân dùng mười chữ số, mỗi hàng gấp 10 lần hàng bên phải. Hệ **nhị phân** chỉ dùng 0 và 1, mỗi hàng gấp **2** lần hàng bên phải: 4, 2, 1. Ba chữ số nhị phân (3 **bit**) viết được 2 × 2 × 2 = **8** số, từ 0 đến 7.\n\n'
                    'Máy tính dùng nhị phân vì trong mạch điện dễ phân biệt hai trạng thái: có điện áp hay không. Mã vạch và đĩa CD cũng vậy, cảm biến chỉ cần biết ánh sáng phản xạ **nhiều** hay **ít**. Ở bài này, ô trắng phản xạ hầu hết ánh sáng, ô đen hấp thụ hầu hết.\n\n'
                    'Khi các chữ số đến **lần lượt**, có một cách đổi rất gọn: mỗi lần đọc thêm một chữ số thì **nhân số đang có với 2** rồi cộng chữ số mới. Với 101: 0 → 0 × 2 + 1 = 1 → 1 × 2 + 0 = 2 → 2 × 2 + 1 = 5.\n\n'
                    'Nói với học sinh: bạn có ba tờ tiền giấy mệnh giá 4 đồng, 2 đồng và 1 đồng. Ô đen là lấy tờ đó, ô trắng là bỏ qua. Cộng lại sẽ ra số nhà, và số nào từ 0 đến 7 cũng ghép được.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'nha', 'moTa': 'Dừng trước đúng nhà'}],
        'sao': [
            {'moTa': 'Dừng trước đúng nhà'},
            {'moTa': 'Đọc mật mã trong vòng lặp và nhớ bằng biến', 'dieuKien': [CAN_LAP, CAN_BIEN]},
            {'moTa': 'Tối đa 9 khối lệnh', 'dieuKien': [khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Trên đường cạnh ba ô có ghi 4, 2, 1. Ô đen thì cộng thêm số đó. Bạn cần một biến để giữ tổng.',
                      'Muốn dùng vòng lặp, hãy làm mỗi lần giống nhau: đi tới 25, đặt **so** = **so × 2**, nếu thấy màu đen thì tăng **so** thêm 1.',
                      'Lời giải 9 khối: đặt **so** = 0; lặp 3 lần { đi 25; đặt so = so × 2; nếu thấy đen thì tăng so thêm 1 }; đi 27; quay phải 90; đi tới (**so × 25**).'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên ô mật mã khi xe dừng ở giữa ô. Con quay trên nắp giúp xe đi thẳng và quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#00796b'}},
        'chuongTrinh': [['datBien', 'so', 0], ['lap', 3, [['di', 25], ['datBien', 'so', ['*', ['bien', 'so'], 2]], ['neu', ['mau', 'GIUA', 'BLACK'], [['tangBien', 'so', 1]]]]],
                        ['di', 27], ['phai', 90], ['di', ['*', ['bien', 'so'], 25]]],
        'giaiThichCode': 'Biến "so" bắt đầu bằng 0. Mỗi ô: nhân "so" với 2, gặp ô đen thì cộng thêm 1. Đọc xong ba ô, "so" là số nhà. Các nhà cách nhau 25 cm nên đi so × 25 cm là tới.',
        'sao': 3,
    })


# ---------- 7. Danh sách: đọc trước, làm sau ----------
def the_lenh():
    san = 'ban-the-lenh'
    v = Ve(240, 240, (240, 241, 235))
    v.luoi(30, (208, 212, 200), 0.6)
    v.hop(0, -60, 26, 120, (170, 178, 190))
    for i in range(-3, 4):
        for j in range(-1, 4):
            tron(v, i * 30, j * 30, 2, (150, 158, 145))
    tron(v, 0, 0, 10, (170, 178, 190))
    YT = [-90, -72, -54, -36]
    for y in YT:
        v.hop(0, y, 16, 16, (120, 128, 142))
    for y, s, m in ((-50, 'trái', (217, 44, 44)), (-68, 'phải', (40, 167, 69)), (-86, 'thẳng', (240, 190, 20))):
        v.hop(40, y, 12, 12, m); chu(v, 50, y, s, (70, 78, 88), 6, 'lm')
    san_phang(san, 'Bàn thẻ lệnh', 'Bốn ô thẻ màu trên đường vào ở phía dưới, bàn cờ ô 30 cm ở phía trên. Sân 240 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở ngã tư đầu bàn cờ.', v.im, 0.2)
    MAU = {'T': '#F2C40F', 'L': '#D92C2C', 'R': '#28A745'}
    def ban(day):
        x = y = g = 0
        for c in day:
            g += {'T': 0, 'L': -90, 'R': 90}[c]
            x += 30 * round(math.sin(math.radians(g))); y += 30 * round(math.cos(math.radians(g)))
        return {'vatThe': [tam(0, yt, 14, 14, MAU[c]) for c, yt in zip(day, YT)], 'vung': {'dich': {'x': x, 'y': y}}}
    luu_bai('03-cam-bien-mau/11-the-lenh-mau', san, {
        'tieuDe': 'Đọc thẻ lệnh rồi mới đi', 'tieuDeEn': 'Read the command cards first', 'thuTu': 100,
        'cheDo': 'nang-cao', 'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': -108, 'goc': 0},
        'bienThe': [ban('RTLT'), ban('LRTR'), ban('TRRT'), ban('TLTR')],
        'vung': {'dich': vung(0, 60, 18, ten='kho báu (chỗ dừng đúng)', tenEn='treasure (correct stop)', an=True)},
        'deBai': 'Robot chạy qua **bốn thẻ màu**, mỗi thẻ là một lệnh: **đỏ** là rẽ trái, **xanh lá** là rẽ phải, **vàng** là đi thẳng. Nhưng lúc đọc thẻ thì **chưa được làm**. Đọc hết bốn thẻ, tới ngã tư đầu bàn cờ, robot mới thực hiện lại các lệnh **theo đúng thứ tự**. Mỗi lệnh: quay theo màu, rồi đi **30 cm**.\n\n'
                 'Thẻ đầu cách robot **18 cm**, các thẻ cách nhau **18 cm**, ngã tư cách thẻ cuối **36 cm**. Mỗi lần bấm Chạy, bộ thẻ đổi khác. Chỗ dừng đúng không được đánh dấu: nếu robot nhớ và làm đúng, nó sẽ tới kho báu.\n\n'
                 'Một biến chỉ giữ được một giá trị, mà ở đây có bốn lệnh. Hãy dùng **danh sách**. Bài mở ở chế độ khối **Nâng cao**, các khối danh sách nằm trong nhóm **Danh sách**.',
        'nguyenLi': '**Danh sách** (list) là một dãy ô nhớ có thứ tự, dài thêm được trong lúc chạy. Đọc thẻ nào thì **thêm vào cuối** danh sách. Lúc thực hiện, vòng lặp "với mỗi mục" lấy ra từ đầu tới cuối, nên lệnh đọc trước được làm trước.\n\n'
                    'Nhờ vậy chương trình tách thành hai giai đoạn: **đọc** và **thực hiện**. Máy tính cũng chạy theo cách này: chương trình được nạp vào bộ nhớ, rồi bộ xử lí lấy từng lệnh ra làm. Bốn thẻ, mỗi thẻ ba khả năng, cho 3⁴ = **81** bộ thẻ khác nhau, nên không thể viết sẵn cho từng trường hợp.\n\n'
                    'Mẹo: cất luôn **góc quay** vào danh sách thay cho màu. Trái là −90, phải là 90, thẳng là 0. Khi thực hiện chỉ cần "quay phải (mục đó)", quay phải −90° chính là quay trái 90°.\n\n'
                    'Nói với học sinh: mẹ dặn bốn món cần mua, bạn ghi lần lượt ra giấy. Tới chợ, bạn đọc tờ giấy từ trên xuống và mua từng món. Danh sách chính là tờ giấy đó.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Làm đúng bốn lệnh và dừng ở kho báu'}],
        'sao': [
            {'moTa': 'Dừng đúng chỗ kho báu'},
            {'moTa': 'Dùng danh sách để nhớ các lệnh', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['lists_setIndex', 'controls_forEach'], 'toiThieu': 2, 'tenKhoi': 'danh sách (thêm mục, lặp qua từng mục)'}]},
            {'moTa': 'Tối đa 12 khối lệnh', 'dieuKien': [khoi_toi_da(12)]},
        ],
        'goiY': goi_y('Đọc một bộ thẻ, viết bốn lệnh ra giấy theo thứ tự rồi tự đi thử bằng bút chì. Bạn đã dùng tờ giấy để làm gì?',
                      'Đặt biến **lenh** = danh sách trống. Lặp 4 lần: đi tới 18; nếu thấy đỏ thì chèn −90 vào **vị trí cuối cùng** của danh sách, không thì nếu thấy xanh lá thì chèn 90, không thì chèn 0.',
                      'Sau khi đi 36 cm tới ngã tư: **với mỗi thành phần buoc trong danh sách lenh** { quay phải **buoc** độ, đi tới 30 cm }.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên thẻ khi xe dừng ở giữa thẻ. Con quay trên nắp giúp xe quay đúng góc.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#5e35b1'}},
        'chuongTrinh': [['dsMoi', 'lenh'],
                        ['lap', 4, [['di', 18], ['neu', ['mau', 'GIUA', 'RED'], [['dsThem', 'lenh', -90]], [['neu', ['mau', 'GIUA', 'GREEN'], [['dsThem', 'lenh', 90]], [['dsThem', 'lenh', 0]]]]]]],
                        ['di', 36], ['moi', 'buoc', 'lenh', [['phai', ['bien', 'buoc']], ['di', 30]]]],
        'giaiThichCode': 'Giai đoạn đọc: mỗi thẻ đổi thành một góc quay (đỏ −90, xanh 90, vàng 0) và thêm vào cuối danh sách. Giai đoạn làm: lấy từng góc trong danh sách ra, quay góc đó rồi đi 30 cm.',
        'sao': 3,
    })


# ---------- 8. Trung bình cộng: giữa phòng ----------
def giua_phong():
    san = 'phong-trong'
    v = Ve(240, 240, (214, 186, 150))
    for i, y in enumerate(range(-120, 120, 12)):
        v.hop(0, y, 240, 0.5, (190, 160, 122))
        for x in range(-120 + (i % 3) * 24, 121, 72):
            v.hop(x, y + 6, 0.5, 12, (190, 160, 122))
    san_phang(san, 'Phòng trống sàn gỗ', 'Sàn gỗ 240 cm × 240 cm có tường, vách ngăn do bài dựng. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    def ban(tren, phai, duoi, trai):
        cx, cy, r, d = (phai - trai) / 2, (tren - duoi) / 2, phai + trai, tren + duoi
        m = '#CFD8DC'
        return {'vatThe': [hop(cx, tren + 2, r + 8, 4, 12, m), hop(cx, -duoi - 2, r + 8, 4, 12, m), hop(phai + 2, cy, 4, d, 12, m), hop(-trai - 2, cy, 4, d, 12, m)],
                'vung': {'giua': {'x': cx, 'y': cy}, 'dungGiua': {'x': cx, 'y': cy}}}
    luu_bai('03-cam-bien-cham-khoang-cach/10-dung-giua-phong', san, {
        'tieuDe': 'Dừng đúng giữa phòng', 'tieuDeEn': 'Stop in the middle of the room', 'thuTu': 100,
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'bienThe': [ban(85, 60, 40, 95), ban(45, 90, 80, 45), ban(95, 42, 55, 75), ban(55, 85, 90, 40)],
        'vung': {'giua': vung(0, 0, 16, ten='giữa phòng', tenEn='middle of the room', an=True),
                 'dungGiua': vung(0, 0, 7, ten='đúng tâm phòng', tenEn='exact centre of the room', an=True)},
        'deBai': 'Người thợ cần treo một chiếc đèn ở **chính giữa** căn phòng hình chữ nhật, và nhờ robot đánh dấu chỗ đó. Mỗi lần bấm Chạy, phòng có **kích thước khác** và robot đứng ở **một chỗ khác** trong phòng. Tâm phòng không được đánh dấu.\n\n'
                 'Robot chỉ có một mắt **siêu âm** ở mũi. Hãy cho nó đo tới các vách, tính toán, rồi tự đi tới **tâm phòng**.\n\n'
                 'Thử làm với một chiều trước: đo vách phía trước, quay lưng đo vách phía sau. Robot phải đi bao nhiêu để cách đều hai vách?',
        'nguyenLi': 'Gọi khoảng cách tới vách trước là **a**, tới vách sau là **b**. Ở chính giữa, hai khoảng cách bằng nhau và bằng **trung bình cộng** (a + b) : 2. Robot đang cách vách sau b, nên phải đi về phía vách sau một đoạn b − (a + b) : 2 = **(b − a) : 2**. Kết quả âm nghĩa là đi ngược lại, robot sẽ tự lùi.\n\n'
                    'Làm một lần cho chiều dài, một lần cho chiều rộng là tới tâm. Hai chiều vuông góc nhau nên **độc lập**: đi dọc không làm đổi khoảng cách tới hai vách bên. Trong vật lí, ta cũng tách chuyển động ném ngang thành hai phương để tính riêng.\n\n'
                    'Phép trừ còn có một cái lợi. Mắt siêu âm nằm ở mũi chứ không ở tâm xe, nên cả a và b đều thiếu đi cùng một đoạn. Khi lấy b − a, hai phần thiếu đó **triệt tiêu**. Các nhà đo lường gọi đây là phép đo **vi sai**, dùng để khử sai số chung.\n\n'
                    'Nói với học sinh: hai bạn chia kẹo, bạn này 10 viên, bạn kia 4 viên. Chênh nhau 6 viên, nên chỉ cần đưa sang **một nửa phần chênh**, 3 viên, là bằng nhau.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'giua', 'moTa': 'Dừng ở giữa phòng (lệch tối đa 8 cm)'}],
        'sao': [
            {'moTa': 'Dừng ở giữa phòng'},
            {'moTa': 'Đúng tâm phòng (lệch tối đa 3,5 cm), không chạm vách', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'dungGiua'}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 5 khối lệnh', 'dieuKien': [khoi_toi_da(5)]},
        ],
        'goiY': goi_y('Vách trước cách 80, vách sau cách 40. Robot phải đi về phía nào và đi bao nhiêu để cách đều hai vách?',
                      'Đặt **a** = khoảng cách, quay phải 180 độ, lúc này khoảng cách đo được là b. Đi tới (khoảng cách − a) : 2.',
                      'Lời giải 5 khối: **lặp lại 2 lần** { đặt **a** = khoảng cách; quay phải 180; đi tới **((khoảng cách − a) : 2)**; quay phải 90 }.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi, xe quay tại chỗ để đo hai phía đối nhau. Con quay trên nắp giúp quay đúng 180° và 90°.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#6d4c41'}},
        'chuongTrinh': [['lap', 2, [['datBien', 'a', ['kc']], ['phai', 180], ['di', ['/', ['-', ['kc'], ['bien', 'a']], 2]], ['phai', 90]]]],
        'giaiThichCode': 'Đo vách trước và nhớ vào biến a, quay lưng lại đo vách sau, rồi đi một nửa phần chênh lệch: số âm thì xe lùi. Quay 90° và làm lại cho chiều kia của phòng.',
        'sao': 3,
    })


# ---------- 9. Đo tốc độ ----------
def thuoc(v, x0, y, ti_le, cuoi, buoc_so, don_vi):
    """Thước nằm ngang bắt đầu ở x0, mỗi đơn vị dài ti_le cm."""
    v.hop(x0 + cuoi * ti_le / 2, y, cuoi * ti_le + 22, 24, (255, 249, 219))
    for i in range(cuoi + 1):
        dai = i % buoc_so == 0
        v.hop(x0 + i * ti_le, y - 9, 1 if dai else 0.6, 6 if dai else 3.5, (70, 76, 86))
        if dai:
            chu(v, x0 + i * ti_le, y - 17, str(i), (60, 66, 76), 6)
    chu(v, x0 + cuoi * ti_le + 6, y - 17, don_vi, (60, 66, 76), 5, 'lm')


def ban_toc_do():
    san = 'tram-do-toc-do'
    X0, Y0 = -85, -62
    v = Ve(240, 200, (152, 186, 128))
    v.hop(X0, 6, 34, 188, (84, 90, 100))
    for s in (-15, 15):
        v.hop(X0 + s, 6, 1, 188, (240, 240, 240))
    for y in range(-40, 100, 16):
        v.hop(X0, y, 1, 8, (240, 240, 240))
    thuoc(v, X0, Y0, 6, 25, 5, 'cm/s')
    san_phang(san, 'Trạm đo tốc độ', 'Làn xe chạy dọc bên trái, thước tốc độ nằm ngang phía dưới (6 cm trên thước ứng với 1 cm/s). Sân 240 cm × 200 cm có tường.', v.im, 0.2)
    def ban(v0, y):
        x = {'x': X0 + 6 * v0, 'y': Y0}
        return {'chuyenDong': [{'vatThe': 0, 'diem': [[0, X0, y, 180], [round(min(6, (82 - y) / v0), 2), X0, round(y + v0 * min(6, (82 - y) / v0), 1), 180]]}],
                'vung': {'dung': x, 'sat': x}}
    bt = [ban(8, -18), ban(12, -12), ban(15, -20), ban(19, -16)]
    luu_bai('03-cam-bien-cham-khoang-cach/11-sung-ban-toc-do', san, {
        'tieuDe': 'Đo tốc độ xe đang chạy', 'tieuDeEn': 'Measure a moving car\'s speed', 'thuTu': 110,
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'viTriBatDau': {'x': X0, 'y': Y0, 'goc': 0},
        'vatThe': [mo_hinh('Kenny.nl - Cars/race.glb', X0, -18, 8, 9.3, 180)],
        'chuyenDong': bt[0]['chuyenDong'], 'bienThe': bt,
        'vung': {'dung': vung(X0, Y0, 18, 20, ten='đúng tốc độ trên thước', tenEn='right speed on the ruler', an=True),
                 'sat': vung(X0, Y0, 12, 20, ten='sát tốc độ thật', tenEn='very close to the true speed', an=True)},
        'deBai': 'Robot làm **trạm đo tốc độ**. Khi bấm Chạy, một chiếc xe đua ở phía trước chạy **đều** ra xa robot. Mỗi lượt xe chạy một tốc độ khác và xuất phát ở một chỗ khác.\n\n'
                 'Hãy đo xem xe chạy bao nhiêu **cm/s**, rồi báo kết quả bằng cách **quay phải và đi tới đúng số đó** trên cây thước vàng. Trên thước, **1 cm/s** dài **6 cm**. Ví dụ đo được 10 cm/s thì đi 60 cm.\n\n'
                 'Robot có một mắt **siêu âm** ở mũi. Một lần đo chỉ cho biết xe đang ở đâu, chưa cho biết xe chạy nhanh hay chậm.',
        'nguyenLi': '**Tốc độ** là quãng đường đi được trong một đơn vị thời gian: v = Δs : Δt. Robot đứng yên, nên khoảng cách đo được tăng thêm bao nhiêu thì xe đi được bấy nhiêu. Đo lần một được d₁, chờ 2 giây, đo lần hai được d₂, vậy **v = (d₂ − d₁) : 2**.\n\n'
                    'Không cần biết xe xuất phát ở đâu, vì phép trừ đã bỏ vị trí đầu đi. Chờ lâu hơn thì chính xác hơn: siêu âm sai khoảng 0,5 cm, chia cho 2 giây chỉ còn sai 0,25 cm/s, còn chia cho 0,2 giây thì sai tới 2,5 cm/s.\n\n'
                    'Máy bắn tốc độ laze của cảnh sát giao thông làm đúng như vậy, chỉ khác là đo hàng trăm lần trong nửa giây. Máy dùng sóng radar thì theo cách khác, dựa vào **hiệu ứng Doppler**: sóng dội về từ xe đang chạy có tần số thay đổi.\n\n'
                    'Nói với học sinh: bạn chụp hai tấm ảnh một con ốc sên cách nhau một phút. Một tấm ảnh không cho biết ốc bò nhanh hay chậm, nhưng so hai tấm thì bạn đo được ngay.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dung', 'moTa': 'Dừng ở đúng tốc độ trên thước (sai không quá 1,5 cm/s)'}],
        'sao': [
            {'moTa': 'Báo đúng tốc độ của xe'},
            {'moTa': 'Đo sát: sai không quá 1 cm/s', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'sat'}]},
            {'moTa': 'Tối đa 5 khối lệnh', 'dieuKien': [khoi_toi_da(5)]},
        ],
        'goiY': goi_y('Lúc đầu xe cách robot 40 cm, 2 giây sau cách 60 cm. Mỗi giây xe đi được mấy xentimét?',
                      'Đặt **d1** = khoảng cách, chờ 2 giây, đặt **v** = (khoảng cách − d1) : 2.',
                      'Lời giải 5 khối: đặt **d1** = khoảng cách; chờ 2 giây; đặt **v** = (khoảng cách − d1) : 2; quay phải 90; đi tới **v × 6** cm.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi nhìn vào đuôi xe đua. Con quay trên nắp giúp quay đúng 90° để đi dọc cây thước.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#37474f'}},
        'chuongTrinh': [['datBien', 'd1', ['kc']], ['nghi', 2], ['datBien', 'v', ['/', ['-', ['kc'], ['bien', 'd1']], 2]], ['phai', 90], ['di', ['*', ['bien', 'v'], 6]]],
        'giaiThichCode': 'Đo hai lần cách nhau 2 giây, lấy phần tăng thêm chia 2 ra tốc độ. Trên thước mỗi cm/s dài 6 cm nên đi v × 6 cm.',
        'sao': 3,
    })


# ---------- 10. Đo chu kì ----------
def con_lac():
    san = 'san-con-lac'
    X0, Y0, YL, AM = -62, -52, -4, 40
    v = Ve(220, 170, (226, 229, 238))
    v.luoi(20, (211, 215, 228))
    v.hop(X0, YL, 2 * AM + 14, 12, (182, 190, 212)); v.hop(X0, YL, 0.9, 16, (100, 110, 140))
    thuoc(v, X0, Y0, 20, 6, 1, 's')
    for i in range(6):
        v.hop(X0 + 20 * i + 10, Y0 - 9, 0.6, 4.5, (70, 76, 86))
    san_phang(san, 'Sân con lắc', 'Con lắc dao động ngang phía trước robot, thước thời gian nằm ngang phía dưới (20 cm ứng với 1 giây). Sân 220 cm × 170 cm có tường.', v.im, 0.2)
    def ban(T, pha):
        d = [[round(T * i / 24, 3), round(X0 + AM * math.sin(2 * math.pi * i / 24), 2), YL, 0] for i in range(25)]
        o = {'x': X0 + 20 * T, 'y': Y0}
        return {'chuyenDong': [{'vatThe': 0, 'diem': d, 'lap': True, 'lechPha': round(pha * T, 2)}], 'vung': {'dung': o, 'sat': o}}
    bt = [ban(3, 0.6), ban(3.6, 0.1), ban(4.4, 0.8), ban(5, 0.3)]
    luu_bai('03-cam-bien-cham-khoang-cach/12-do-chu-ki-con-lac', san, {
        'tieuDe': 'Đo chu kì con lắc', 'tieuDeEn': 'Time a pendulum', 'thuTu': 120,
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'viTriBatDau': {'x': X0, 'y': Y0, 'goc': 0},
        'vatThe': [hop(X0, YL, 9, 9, 13, '#C99700')],
        'chuyenDong': bt[0]['chuyenDong'], 'bienThe': bt,
        'vung': {'dung': vung(X0, Y0, 14, 20, ten='đúng chu kì trên thước', tenEn='right period on the ruler', an=True),
                 'sat': vung(X0, Y0, 8, 20, ten='sát chu kì thật', tenEn='very close to the true period', an=True)},
        'deBai': 'Trước mặt robot, quả nặng (khối vàng) của một **con lắc** khổng lồ đung đưa qua lại không ngừng. **Chu kì** là thời gian để nó đi hết một lượt: qua giữa, sang một bên, về qua giữa, sang bên kia rồi **trở lại như cũ**. Mỗi lần bấm Chạy, chu kì lại khác.\n\n'
                 'Hãy đo chu kì bằng cảm biến **siêu âm** và **đồng hồ**, rồi báo kết quả bằng cách **quay phải và đi tới đúng số giây đó** trên cây thước vàng. Trên thước, **1 giây** dài **20 cm**.\n\n'
                 'Trong nhóm **Cảm biến** có hai khối: **đặt lại đồng hồ về 0** và **đồng hồ (giây)**. Hãy đếm kĩ: trong một chu kì, quả nặng đi ngang qua mắt robot **mấy lần**?',
        'nguyenLi': 'Dao động **tuần hoàn** lặp lại y hệt sau mỗi khoảng thời gian T, gọi là **chu kì**. Số lần dao động trong một giây là **tần số** f = 1 : T.\n\n'
                    'Quả nặng đi qua vị trí giữa **hai lần** mỗi chu kì: một lần từ trái sang phải, một lần từ phải sang trái. Hai lần đi qua liên tiếp chỉ cách nhau **nửa chu kì**. Muốn đo đủ một chu kì phải đợi tới lần đi qua **thứ ba**, khi nó lại đi cùng chiều như lần đầu. Đây là lỗi hay gặp nhất khi đo con lắc trong phòng thí nghiệm.\n\n'
                    'Với con lắc đơn, chu kì là T = 2π√(l/g), phụ thuộc chiều dài dây chứ không phụ thuộc khối lượng quả nặng. Con lắc có chu kì 3 giây dài khoảng 2,2 m.\n\n'
                    'Muốn đo chính xác hơn, người ta đo 10 chu kì rồi chia 10: sai số khi bấm đồng hồ cũng được chia cho 10.\n\n'
                    'Nói với học sinh: bạn đẩy em bé trên xích đu. Bạn chỉ đẩy khi xích đu trở lại **đúng chỗ tay bạn**. Giữa hai lần đẩy, xích đu đã đi qua điểm thấp nhất hai lần, và khoảng thời gian đó là một chu kì.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dung', 'moTa': 'Dừng ở đúng chu kì trên thước (sai không quá 0,35 giây)'}],
        'sao': [
            {'moTa': 'Báo đúng chu kì của con lắc'},
            {'moTa': 'Đo sát: sai không quá 0,2 giây', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'sat'}]},
            {'moTa': 'Tối đa 8 khối lệnh, có dùng đồng hồ', 'dieuKien': [khoi_toi_da(8), {'loai': 'dungKhoi', 'khoi': 'sra_dat_lai_dong_ho', 'tenKhoi': '"đặt lại đồng hồ về 0"'}]},
        ],
        'goiY': goi_y('Quan sát quả nặng và vỗ tay mỗi khi nó đi qua giữa. Từ tiếng vỗ thứ nhất, tới tiếng vỗ thứ mấy thì đủ một chu kì?',
                      'Khi quả nặng ở trước mặt, khoảng cách nhỏ hơn 60. **Chờ đến khi** ⟨khoảng cách < 60⟩ rồi đặt lại đồng hồ. Sau đó cần thấy nó đi khỏi rồi quay lại, **hai lần**.',
                      'Lời giải 8 khối: chờ ⟨khoảng cách < 60⟩; đặt lại đồng hồ; **lặp lại 2 lần** { chờ ⟨khoảng cách > 60⟩, chờ ⟨khoảng cách < 60⟩ }; đặt **T** = đồng hồ; quay phải 90; đi tới **T × 20** cm.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi, nhìn thẳng vào điểm giữa của con lắc. Con quay trên nắp giúp quay đúng 90° để đi dọc cây thước.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#3949ab'}},
        'chuongTrinh': [['cho', ['<', ['kc'], 60]], ['dongHo0'], ['lap', 2, [['cho', ['>', ['kc'], 60]], ['cho', ['<', ['kc'], 60]]]],
                        ['datBien', 'T', ['dh']], ['phai', 90], ['di', ['*', ['bien', 'T'], 20]]],
        'giaiThichCode': 'Bấm giờ khi quả nặng vừa tới trước mắt. Đợi nó đi khỏi rồi quay lại hai lần, tức là trở lại đúng chỗ và đúng chiều ban đầu. Số giây lúc đó là chu kì, nhân 20 ra số cm trên thước.',
        'sao': 3,
    })


if __name__ == '__main__':
    for f in (go_loi, dua_bao, tau_ve_cang, do_thi, da_giac, nhi_phan, the_lenh, giua_phong, ban_toc_do, con_lac):
        f()
