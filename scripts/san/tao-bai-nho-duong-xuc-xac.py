# Sinh 2 bài dùng danh sách: nhớ đường quay về (ngăn xếp: vào sau, ra trước) và gieo xúc xắc 20 lần
# (số ngẫu nhiên, bảng đếm, biểu đồ tần suất).
# Chạy: python3 scripts/san/tao-bai-nho-duong-xuc-xac.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/nho-duong-xuc-xac.json.
# Mô hình: Kenney Nature Kit, KayKit Dungeon (CC0), có sẵn trong public/models.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
m = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(m)
Ve, vung, hop, mo_hinh, san_phang, luu_bai, goi_y = m.Ve, m.vung, m.hop, m.mo_hinh, m.san_phang, m.luu_bai, m.goi_y
khoi_toi_da, XE_GYRO, chu, tron, net, tam = m.khoi_toi_da, m.XE_GYRO, m.chu, m.tron, m.net, m.tam


# ---------- 1. Nhớ đường quay về ----------
def nho_duong():
    san, O, Y1 = 'rung-the-mau', 40, -60
    v = Ve(240, 240, (134, 176, 112))
    for i in range(-2, 3):
        v.hop(i * O, 0, 20, 140, (222, 205, 170))
    for i in range(4):
        v.hop(0, Y1 + i * O, 180, 20, (222, 205, 170))
    v.hop(0, -90, 20, 60, (222, 205, 170))
    san_phang(san, 'Khu rừng thẻ màu', 'Các lối mòn trong rừng cắt nhau thành ô vuông 40 cm, sân 240 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    MAU = {'T': '#F2C40F', 'L': '#D92C2C', 'R': '#28A745'}
    cay = []
    for i, x in enumerate((-60, -20, 20, 60)):
        for j, y in enumerate((-80, -40, 0, 40)):
            loai = ['tree_oak.glb', 'tree_default.glb', 'tree_fat.glb'][(i + 2 * j) % 3]
            cay.append(mo_hinh('Kenny.nl - Nature/' + loai, x, y, 16, 14, (i * 70 + j * 130) % 360))

    def ban(day):
        """Thẻ thứ k nằm ở ngã tư thứ k; ngã tư cuối cùng có kho báu."""
        x, y, g, moc = 0, Y1, 0, []
        for c in day:
            moc.append((x, y))
            g += {'T': 0, 'L': -90, 'R': 90}[c]
            x += O * round(math.sin(math.radians(g))); y += O * round(math.cos(math.radians(g)))
        assert len(set(moc + [(x, y)])) == 5 and all(abs(a) <= 80 and -60 <= b <= 60 for a, b in moc + [(x, y)])
        return {'vatThe': [tam(a, b, 14, 14, MAU[c]) for (a, b), c in zip(moc, day)]
                + [mo_hinh('KayKit - Dungeon/coinsLarge.gltf.glb', x, y, 3, 14, 180, False)],
                'vung': dict({'moc%d' % (i + 1): {'x': a, 'y': b} for i, (a, b) in enumerate(moc)}, khoBau={'x': x, 'y': y})}
    ds_ban = [ban(d) for d in ('TRLR', 'LRTL', 'RLLT', 'TLRL', 'RLTR')]
    vg = {'moc%d' % i: vung(0, Y1, 14, ten='thẻ màu %d' % i, tenEn='colour card %d' % i, an=True) for i in range(1, 5)}
    vg['khoBau'] = vung(0, 0, 14, ten='kho báu', tenEn='treasure', an=True)
    vg['nha'] = vung(0, -100, 18, ten='nhà (ô lam)', tenEn='home (blue)', mau='lam')
    n = len(cay)
    luu_bai('03-cam-bien-mau/12-nho-duong-quay-ve', san, {
        'tieuDe': 'Nhớ đường quay về', 'tieuDeEn': 'Remember the way back', 'thuTu': 590,
        'cheDo': 'nang-cao', 'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': -100, 'goc': 0},
        'vatThe': cay, 'bienThe': ds_ban, 'vung': vg,
        # Robot tới mốc sau thì thẻ ở mốc trước biến mất: lúc về không còn thẻ để đọc
        'cong': [{'vung': b, 'vatThe': n + i, 'thongBao': 'Sóc tha mất thẻ số %d rồi!' % (i + 1), 'thongBaoEn': 'A squirrel took card %d!' % (i + 1)}
                 for i, b in enumerate(('moc2', 'moc3', 'moc4', 'khoBau'))],
        'vatPham': [{'vung': 'khoBau', 'vatThe': n + 4}],
        'deBai': 'Robot từ **nhà** (ô lam) vào rừng tìm **kho báu**. Các lối mòn cắt nhau thành ô vuông cạnh **40 cm**. Bốn ngã tư đầu tiên có thẻ màu chỉ đường: **đỏ** là rẽ trái, **xanh lá** là rẽ phải, **vàng** là đi thẳng. Qua đủ bốn thẻ, đi thêm **40 cm** là tới kho báu.\n\n'
                 'Lấy được kho báu rồi, robot phải **quay về nhà bằng đúng lối cũ**. Nhưng robot đi khỏi thẻ nào thì con sóc tha mất thẻ đó, nên lúc về không còn thẻ để đọc. Robot phải **tự nhớ** đường đã đi.\n\n'
                 'Mỗi lần bấm Chạy, đường đi đổi khác. Bài mở ở chế độ khối **Nâng cao**, các khối danh sách nằm trong nhóm **Danh sách**.\n\n'
                 'Trước khi lập trình, hãy đi thử: rẽ phải, đi thẳng, rẽ trái, rồi quay lưng đi ngược về chỗ cũ. Lần rẽ **đầu tiên** lúc về là rẽ bên nào?',
        'nguyenLi': 'Muốn đi ngược một con đường thì phải đổi **hai thứ**. Một là **thứ tự**: ngã rẽ gặp sau cùng lúc đi lại là ngã rẽ gặp đầu tiên lúc về. Hai là **chiều quay**: lúc đi rẽ phải thì lúc về rẽ trái.\n\n'
                    'Trong tin học, cách nhớ "vào sau, ra trước" gọi là **ngăn xếp** (stack). Nút Hoàn tác trên máy tính cũng dùng ngăn xếp: việc làm sau cùng được gỡ ra trước tiên. Ở bài này, mỗi góc quay mới được chèn vào **đầu** danh sách, nên khi đọc danh sách từ đầu tới cuối, robot gặp ngã rẽ gần nhất trước.\n\n'
                    'Trong hình học, mỗi bước "quay góc a rồi đi 40 cm" là một **phép dời hình**. Phép ngược của "làm A rồi làm B" là "gỡ B rồi gỡ A". Về tới nhà thì **độ dời** của cả chuyến bằng 0, dù **quãng đường** đã đi là 400 cm.\n\n'
                    'Nói với học sinh: buổi sáng bạn đi tất rồi mới đi giày. Tối về, bạn phải cởi giày trước rồi mới cởi được tất. Việc làm sau thì gỡ trước.',
        'mucTieu': [{'loai': 'denVung', 'vung': 'khoBau', 'moTa': 'Lấy được kho báu'},
                    {'loai': 'dungTrongVung', 'vung': 'nha', 'moTa': 'Về dừng ở nhà'}],
        'sao': [
            {'moTa': 'Lấy kho báu rồi về tới nhà'},
            {'moTa': 'Nhớ đường bằng danh sách, không đụng cây', 'dieuKien': [
                {'loai': 'dungKhoi', 'khoi': 'lists_setIndex', 'tenKhoi': 'chèn vào danh sách'}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 16 khối lệnh', 'dieuKien': [khoi_toi_da(16)]},
        ],
        'goiY': goi_y('Vẽ một đường đi có ba ngã rẽ ra giấy, ghi "trái" hoặc "phải" ở mỗi ngã. Bây giờ xoay tờ giấy, đi từ cuối về đầu và ghi lại. So hai dãy chữ: thứ tự thế nào, trái phải thế nào?',
                      'Đổi mỗi màu thành một góc: đỏ −90, xanh lá 90, vàng 0, cất vào biến **goc**. Rồi **chèn goc vào vị trí đầu tiên** của danh sách **duong**, và quay phải **goc** độ. Tới kho báu thì quay phải 180 để quay đầu.',
                      'Lúc về: quay phải 180, đi tới 40, rồi **với mỗi thành phần buoc trong danh sách duong** { quay **trái** buoc độ, đi tới 40 cm }. Vì chèn vào đầu, danh sách đã xếp sẵn theo thứ tự lúc về.'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên thẻ khi xe dừng ở ngã tư. Con quay trên nắp giúp xe quay đúng góc, vì cả chuyến có chín lần quay và sai số cộng dồn.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#ef6c00'}},
        'chuongTrinh': [['dsMoi', 'duong'],
                        ['lap', 4, [['di', O],
                                    ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'goc', -90]],
                                     [['neu', ['mau', 'GIUA', 'GREEN'], [['datBien', 'goc', 90]], [['datBien', 'goc', 0]]]]],
                                    ['dsChen', 'duong', ['bien', 'goc']], ['phai', ['bien', 'goc']]]],
                        ['di', O], ['phai', 180], ['di', O],
                        ['moi', 'buoc', 'duong', [['trai', ['bien', 'buoc']], ['di', O]]]],
        'giaiThichCode': 'Lúc đi: ở mỗi ngã tư, đổi màu thành góc quay, chèn góc đó vào đầu danh sách rồi mới quay. Lúc về: quay đầu, đi 40 cm về ngã tư gần nhất, rồi lấy từng góc trong danh sách ra và quay theo chiều ngược lại.',
        'sao': 3,
    })


# ---------- 2. Gieo xúc xắc 20 lần ----------
CHAM = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
        5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}


def xuc_xac():
    san, X0, B, Y0, C = 'bieu-do-xuc-xac', -70, 28, -50, 6
    NAU, KE = (69, 80, 98), (208, 215, 224)
    v = Ve(240, 180, (250, 250, 246))
    for i in range(1, 21):
        v.hop(0, Y0 + i * C, 180, 0.8 if i % 5 == 0 else 0.3, KE)
        if i % 5 == 0:
            chu(v, -97, Y0 + i * C, str(i), NAU, 6)
    for k in range(6):
        v.hop(X0 + k * B, Y0 + 60, 14, 120, (232, 240, 250))
        for i in range(1, 21):
            v.hop(X0 + k * B, Y0 + i * C, 14, 0.8 if i % 5 == 0 else 0.3, KE)
        x, y = X0 + k * B, Y0 - 24
        v.hop(x, y, 17, 17, NAU); v.hop(x, y, 15.6, 15.6, (255, 255, 255))
        for a, b in CHAM[k + 1]:
            tron(v, x + 4.4 * a, y + 4.4 * b, 1.7, (200, 40, 40) if k == 0 else (40, 48, 60))
    v.hop(0, Y0, 182, 0.9, NAU)
    for i in range(23):
        v.hop(-88 + i * 8, Y0 + 20 / 6 * C, 4.5, 0.9, (245, 124, 0))
    chu(v, 95, Y0 + 20 / 6 * C, '20 : 6', (225, 105, 0), 5, 'lm')
    san_phang(san, 'Giấy vẽ biểu đồ xúc xắc', 'Giấy kẻ có sáu cột cho sáu mặt xúc xắc, mỗi vạch ngang là một lần gieo (6 cm). Sân 240 cm × 180 cm có tường.', v.im, 0.2)

    # Hai viên xúc xắc lớn trang trí ở góc: khối trắng, chấm là các tấm mỏng trên ba mặt nhìn thấy
    def vien(x, y, tren, truoc, phai):
        c = 15
        ds = [hop(x, y, c, c, c, '#FAFAFA')]
        for a, b in CHAM[tren]:
            ds.append(hop(x + 4 * a, y + 4 * b, 2.8, 2.8, 0.3, '#C62828' if tren == 1 else '#263238', False, z0=c))
        for a, b in CHAM[truoc]:
            ds.append(hop(x + 4 * a, y - c / 2 - 0.1, 2.8, 0.3, 2.8, '#263238', False, z0=c / 2 + 4 * b - 1.4))
        for a, b in CHAM[phai]:
            ds.append(hop(x + c / 2 + 0.1, y + 4 * a, 0.3, 2.8, 2.8, '#263238', False, z0=c / 2 + 4 * b - 1.4))
        return ds
    luu_bai('02-vong-lap/04-gieo-xuc-xac-20-lan', san, {
        'tieuDe': 'Gieo xúc xắc 20 lần', 'tieuDeEn': 'Roll a die 20 times', 'thuTu': 600,
        'cheDo': 'nang-cao', 'soDo': ['soLanGieo', 'tanSuat'],
        'viTriBatDau': {'x': X0, 'y': Y0, 'goc': 0},
        'vatThe': vien(-108, 76, 5, 3, 6) + vien(106, 74, 1, 2, 4),
        'deBai': 'Khối **số nguyên ngẫu nhiên từ 1 đến 6** (nhóm **Phép toán**) là viên xúc xắc của robot. Hãy cho robot **gieo 20 lần**, **đếm** xem mỗi mặt ra mấy lần, rồi dùng bút vẽ **biểu đồ cột**.\n\n'
                 'Robot đứng ở chân cột của mặt 1, nhìn lên trên. Các cột cách nhau **28 cm**. Mỗi lần ra ứng với **6 cm** chiều cao: mặt nào ra 4 lần thì cột cao 24 cm, không ra lần nào thì không có cột.\n\n'
                 'Kết quả mỗi lượt chạy một khác, nên không thể tính trước. Bảng số đo cho biết robot thật sự đã gieo ra gì, để bạn đối chiếu với cột đã vẽ.\n\n'
                 '**Dự đoán trước khi chạy:** sáu cột có cao bằng nhau không? Vạch cam là mức 20 : 6. Hãy chạy vài lượt và ghi kết quả vào vở.',
        'nguyenLi': 'Mỗi mặt có **xác suất** 1/6, nên gieo 20 lần thì trung bình mỗi mặt ra 20 : 6 ≈ **3,3 lần**. Nhưng đó chỉ là trung bình. **Tần suất** đo được (số lần ra chia cho 20) dao động quanh 1/6: số lần ra của một mặt thường nằm trong khoảng 2 đến 5. Khoảng 15 % số lượt, tức là cứ 6 hay 7 lượt thì một lượt, có ít nhất một mặt **không ra lần nào**.\n\n'
                    'Xúc xắc **không có trí nhớ**. Mặt 6 vừa ra ba lần liền thì lần sau xác suất ra 6 vẫn là 1/6. Gieo càng nhiều, tần suất càng gần 1/6, độ dao động giảm theo 1/√n. Đó là **luật số lớn**.\n\n'
                    'Vật lí dùng chính ý này. Từng phân tử khí chuyển động hỗn loạn, nhưng số phân tử trong bình lớn đến mức áp suất gần như không đổi. Một nguyên tử phóng xạ phân rã lúc nào thì không đoán được, còn chu kì bán rã của cả khối chất thì rất chính xác. Đo một đại lượng nhiều lần rồi lấy trung bình cũng để các sai số ngẫu nhiên bù trừ nhau.\n\n'
                    'Máy tính tạo số ngẫu nhiên bằng một công thức, bắt đầu từ thời gian trên đồng hồ. Vì vậy tên đúng của nó là số **giả ngẫu nhiên**.\n\n'
                    'Nói với học sinh: tung đồng xu 4 lần, ra 4 mặt sấp cũng là chuyện thường. Nhưng tung 1000 lần mà ra 1000 mặt sấp thì chắc chắn đồng xu có vấn đề.',
        'mucTieu': [{'loai': 'bieuDoTanSuat', 'soLan': 20, 'x0': X0, 'buoc': B, 'y0': Y0, 'donVi': C, 'saiSo': 2, 'moTa': 'Gieo đúng 20 lần và vẽ đúng sáu cột'}],
        'sao': [
            {'moTa': 'Gieo đúng 20 lần và vẽ đúng sáu cột'},
            {'moTa': 'Đếm bằng danh sách sáu mục', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'lists_setIndex', 'tenKhoi': 'đặt một mục trong danh sách'}]},
            {'moTa': 'Tối đa 12 khối lệnh', 'dieuKien': [khoi_toi_da(12)]},
        ],
        'goiY': goi_y('Nếu gieo bằng tay, bạn kẻ một bảng sáu ô rồi gạch vào ô của mặt vừa ra. Trong chương trình, cái bảng sáu ô đó là gì?',
                      'Đặt **dem** = danh sách gồm mục **0** lặp lại **6** lần. Lặp 20 lần: đặt **mat** = số ngẫu nhiên từ 1 đến 6, rồi đặt mục số **mat − 1** của **dem** = (mục số **mat − 1** của **dem**) + 1. Phải trừ 1 vì danh sách đánh số từ **0**: mục số 0 dành cho mặt 1. Cũng phải cất số vừa gieo vào biến, vì mỗi lần dùng khối ngẫu nhiên là một lần gieo mới.',
                      'Vẽ: **với mỗi thành phần n trong danh sách dem** { hạ bút, đi tới **n × 6**, nhấc bút, đi lùi **n × 6**, quay phải 90, đi tới 28, quay trái 90 }.'),
        'thoiGianToiDa': 180,
    }, dict(m.k.XE_VE, xe=m.k.xe_ve('#c62828'),
            chuongTrinh=[['dsLap', 'dem', 6, 0],
                         ['lap', 20, [['datBien', 'mat', ['ngauNhien', 1, 6]],
                                      ['dsDat', 'dem', ['-', ['bien', 'mat'], 1], ['+', ['dsLay', 'dem', ['-', ['bien', 'mat'], 1]], 1]]]],
                         ['moi', 'n', 'dem', [['but'], ['di', ['*', ['bien', 'n'], C]], ['nhacBut'], ['lui', ['*', ['bien', 'n'], C]],
                                              ['phai', 90], ['di', B], ['trai', 90]]]],
            giaiThichCode='Danh sách "dem" có sáu ô, lúc đầu đều là 0. Mỗi lần gieo, ô của mặt vừa ra được cộng 1. Danh sách đánh số từ 0 nên ô của mặt 1 là ô số 0, vì vậy có phép trừ 1. Gieo xong, robot lấy từng ô ra, vẽ một cột cao 6 cm cho mỗi lần đếm, rồi lùi về chân cột và sang cột kế tiếp.',
            sao=3))


if __name__ == '__main__':
    nho_duong()
    xuc_xac()
