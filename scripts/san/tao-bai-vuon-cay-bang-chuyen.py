# Sinh hai bài lấy ý từ các thử thách robot vườn cây và kiểm hàng (sân, đề và số liệu tự làm):
#   đi dọc hai bên hai hàng cây, hàng thứ hai đặt xiên 30°; đếm hàng lỗi trên băng chuyền bằng cảm biến màu.
# Chạy: python3 scripts/san/tao-bai-vuon-cay-bang-chuyen.py   (cần Pillow, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/vuon-cay-bang-chuyen.json.
# Mô hình cây: Kenney Nature Kit (CC0), có sẵn trong public/models.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k2 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k2)
Ve, vung, hop, mo_hinh, san_phang, luu_bai, goi_y = k2.Ve, k2.vung, k2.hop, k2.mo_hinh, k2.san_phang, k2.luu_bai, k2.goi_y
khoi_toi_da, CAN_LAP, XE_GYRO, xe_gon, XE_GON, chu, net, tron = k2.khoi_toi_da, k2.CAN_LAP, k2.XE_GYRO, k2.xe_gon, k2.XE_GON, k2.chu, k2.net, k2.tron


# ---------- 1. Góc bù: đi dọc hai bên hai hàng cây ----------
def vuon_cay():
    san = 'vuon-cay-hang-xien'
    DAI, NGANG, NGHIENG = 140, 50, 30       # cm, cm, độ
    # Đường đi mẫu: hai hình chữ U giống nhau, chữ U thứ hai xoay đi 30°
    x, y, goc, diem = -80, -58, 0, [(-80, -58)]
    for cm, quay in ((DAI, 90), (NGANG, 90), (DAI, -150), (DAI, 90), (NGANG, 90), (DAI, 0)):
        x, y = x + cm * math.sin(math.radians(goc)), y + cm * math.cos(math.radians(goc))
        goc += quay
        diem.append((x, y))
    giua = lambda i, j: ((diem[i][0] + diem[j][0]) / 2, (diem[i][1] + diem[j][1]) / 2)
    a, b = math.sin(math.radians(NGHIENG)), math.cos(math.radians(NGHIENG))
    # Tim của mỗi hàng cây (giữa hai lối đi) và hướng của hàng
    hang = [((-55, 12), (0, 1)), ((giua(3, 4)[0] + NGANG / 2 * b, giua(3, 4)[1] - NGANG / 2 * a), (a, b))]
    doc = lambda h, t: (h[0][0] + t * h[1][0], h[0][1] + t * h[1][1])

    v = Ve(240, 220, (150, 190, 116))
    for i in range(-12, 12):
        if i % 2:
            v.hop(i * 10 + 5, 0, 10, 220, (142, 182, 108))
    net(v, diem, (222, 205, 170), 17)
    for d in diem:
        tron(v, *d, 8.5, (222, 205, 170))
    for h in hang:
        net(v, [doc(h, -57), doc(h, 57)], (124, 88, 62), 17)
        for t in (-57, 57):
            tron(v, *doc(h, t), 8.5, (124, 88, 62))
    # Góc nghiêng của hàng hai: đường thẳng đứng nét đứt và cung 30°
    gx, gy = doc(hang[1], -84)
    net(v, [(gx, gy), doc(hang[1], -57)], (178, 34, 34), 0.9)
    for i in range(12):
        v.hop(gx, gy + 3 + i * 5, 0.9, 3, (178, 34, 34))
    cung = [(gx + 24 * math.sin(math.radians(g)), gy + 24 * math.cos(math.radians(g))) for g in range(0, NGHIENG + 1, 2)]
    net(v, cung, (178, 34, 34), 0.9)
    chu(v, gx - 10, gy + 8, '30°', (150, 20, 20), 5)
    chu(v, -55, -74, 'HÀNG 1', (70, 60, 40), 4.5)
    chu(v, *doc(hang[1], 89), 'HÀNG 2', (70, 60, 40), 4.5)
    for n, (i, j) in enumerate(((0, 1), (2, 3), (3, 4), (5, 6)), 1):
        chu(v, *giua(i, j), str(n), (60, 45, 25), 8)
    san_phang(san, 'Vườn cây có hàng xiên', 'Hai hàng cây ăn quả, hàng thứ hai nghiêng 30° so với hàng thứ nhất, sân 240 cm × 220 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    cay = [mo_hinh('Kenny.nl - Nature/tree_fat.glb', round(doc(h, t)[0], 1), round(doc(h, t)[1], 1), 25.3, 22, (37 * n) % 90 if h is hang[0] else NGHIENG)
           for h in hang for n, t in enumerate((-48, -24, 0, 24, 48))]
    vg = {}
    for n, (i, j) in enumerate(((0, 1), (2, 3), (3, 4), (5, 6)), 1):
        gm = giua(i, j)
        vg['tram%d' % n] = vung(round(gm[0], 1), round(gm[1], 1), 14, ten='trạm %d' % n, tenEn='station %d' % n, mau='vang')
    vg['kho'] = vung(round(diem[-1][0], 1), round(diem[-1][1], 1), 20, ten='nhà kho (ô xanh)', tenEn='barn (green)', mau='xanh')

    luu_bai('01-di-chuyen/08-di-doc-hang-cay-xien', san, {
        'tieuDe': 'Đi dọc hàng cây xiên', 'tieuDeEn': 'Drive along the slanted tree row', 'thuTu': 630,
        'soDo': ['quayThan', 'quangDuong'],
        'viTriBatDau': {'x': -80, 'y': -58, 'goc': 0}, 'vatThe': cay, 'vung': vg,
        'deBai': 'Robot là máy kéo đi kiểm tra vườn cây. Vườn có **hai hàng cây**, robot phải đi dọc **cả hai bên** của mỗi hàng, qua **trạm 1, 2, 3, 4** (ô vàng) theo thứ tự rồi dừng ở **nhà kho** (ô xanh).\n\n'
                 'Hàng 1 thẳng đứng. Hàng 2 bị trồng **xiên 30°** so với hàng 1 (góc màu đỏ trên sân). Lối đi dọc mỗi bên hàng cây dài **140 cm**, lối vòng qua đầu hàng dài **50 cm** và vuông góc với hàng cây.\n\n'
                 'Đi hết hai bên hàng 1, robot đang nhìn **xuống dưới**. Hãy tính xem nó phải quay **trái bao nhiêu độ** để chạy song song với hàng 2.',
        'nguyenLi': 'Robot muốn chạy dọc một hàng cây thì hướng của nó phải **song song** với hàng cây đó. Hướng được đo bằng góc so với phương thẳng đứng trên sân: hàng 1 là 0°, hàng 2 là 30°.\n\n'
                    'Khi đi xuống hết hàng 1, robot nhìn về hướng 180°. Hướng cần có là 30°. Góc phải quay là hiệu của hai hướng: 180° − 30° = **150°**, quay sang trái. Góc 150° và góc 30° **kề bù** nhau, vì ghép lại được một góc bẹt 180°. Hay nhầm nhất là quay đúng 30°, tức là lấy góc của hàng cây thay cho góc quay của robot.\n\n'
                    'Hàng 2 chỉ là hàng 1 được **xoay đi 30°**. Phép quay giữ nguyên độ dài và góc, nên đường đi quanh hàng 2 vẫn là 140, rẽ 90°, 50, rẽ 90°, 140. Vì vậy cùng một đoạn chương trình dùng được cho cả hai hàng.\n\n'
                    'Máy kéo tự lái ngoài đồng cũng làm như vậy: lưu hướng của luống đầu tiên, rồi giữ mọi luống sau song song với nó nhờ định vị vệ tinh.\n\n'
                    'Nói với học sinh: bạn đi thẳng một mạch thì góc quay là 0°, quay đầu đi ngược lại là 180°. Ở đây bạn gần như quay đầu, chỉ thiếu 30° nữa, nên quay 150°.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['tram1', 'tram2', 'tram3', 'tram4'], 'theoThuTu': True, 'moTa': 'Qua bốn trạm theo thứ tự'},
                    {'loai': 'dungTrongVung', 'vung': 'kho', 'moTa': 'Dừng ở nhà kho'}],
        'sao': [
            {'moTa': 'Đi dọc hai bên hai hàng cây rồi về nhà kho'},
            {'moTa': 'Không đụng cây nào', 'dieuKien': [{'loai': 'khongChamTuong', 'moTa': 'Không đụng cây hay tường'}]},
            {'moTa': 'Nhận ra phần lặp lại: tối đa 7 khối, có vòng lặp', 'dieuKien': [CAN_LAP, khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Làm xong hàng 1 trước: lên 140, vòng qua đầu hàng, xuống 140. Lúc đó robot nhìn về hướng nào?',
                      'Nếu quay trái 180° thì robot nhìn thẳng lên trên. Hàng 2 nghiêng sang phải 30° so với hướng đó, vậy phải quay ít hơn 180° bao nhiêu?',
                      'Quay trái **150°**. Đường đi quanh hàng 2 giống hệt hàng 1: đi 140, quay phải 90, đi 50, quay phải 90, đi 140.',
                      'Lời giải 7 khối: **lặp lại 2 lần** { đi tới 140, quay phải 90, đi tới 50, quay phải 90, đi tới 140, quay trái 150 }.'),
        'thoiGianToiDa': 120,
    }, dict(XE_GON, xe=xe_gon('#c62828'),
            chuongTrinh=[['lap', 2, [['di', DAI], ['phai', 90], ['di', NGANG], ['phai', 90], ['di', DAI], ['trai', 180 - NGHIENG]]]],
            giaiThichCode='Mỗi vòng lặp đi một hình chữ U quanh một hàng cây. Cuối chữ U thứ nhất robot nhìn xuống dưới, quay trái 180° − 30° = 150° thì hướng của nó song song với hàng 2. Lần quay cuối cùng ở nhà kho là thừa nhưng không ảnh hưởng, đổi lại chương trình chỉ còn 7 khối.',
            sao=3))


# ---------- 2. Đếm theo sự kiện: kiểm hàng trên băng chuyền ----------
def bang_chuyen():
    san = 'xuong-kiem-hang'
    X0, Y0, YB, O = -60, -34, -5, 22        # chỗ robot, tim băng chuyền, cm trên thước cho mỗi hàng lỗi
    XM, XT, TOC = -103, 103, 16             # máy đóng gói, thùng xe, tốc độ băng (cm/s)
    DO, XANH = '#D92C2C', '#28A745'
    v = Ve(240, 150, (214, 219, 226))
    v.luoi(20, (201, 207, 216))
    v.hop(0, YB, 206, 15, (62, 68, 78))
    for i in range(-10, 11):
        v.hop(i * 10, YB, 0.8, 15, (84, 91, 103))
    v.hop(X0, (Y0 + YB) / 2, 9, 14, (250, 204, 21))
    for i in range(7):
        v.hop(X0 + i * O, Y0, 15, 17, (255, 249, 219) if i else (236, 239, 243))
        chu(v, X0 + i * O, Y0 - 16, str(i), (60, 66, 76), 8)
    chu(v, X0 + 3 * O, Y0 - 30, 'SỐ HÀNG LỖI', (110, 118, 130), 5)
    san_phang(san, 'Xưởng kiểm hàng', 'Băng chuyền chạy ngang từ máy đóng gói bên trái sang thùng hàng bên phải, hàng ô đánh số 0 đến 6 ở phía dưới. Sân 240 cm × 150 cm có tường.', v.im, 0.2)

    nen = [hop(XM, YB, 28, 22, 22, '#3F51B5'), hop(XM, YB, 20, 15, 5, '#FFC107', False, z0=22),
           hop(XT, YB, 28, 22, 22, '#8D6E63'), hop(XT, YB, 24, 18, 3, '#6D4C41', False, z0=22),
           hop(0, YB + 8.5, 178, 1.2, 1.6, '#9AA3AF'), hop(0, YB - 8.5, 178, 1.2, 1.6, '#9AA3AF')]
    for x, m in ((-50, '#F57C00'), (-10, '#0288D1'), (30, '#7B1FA2'), (62, '#F57C00')):      # kệ hàng phía sau
        nen += [hop(x, 52, 28, 14, 10, '#B0BEC5'), hop(x - 6, 52, 11, 10, 9, m, False, z0=10), hop(x + 7, 52, 9, 9, 7, '#CFA06B', False, z0=10)]

    def ban(day, khe):
        """day: 'D14 X8 …' = màu và bề dài từng món; khe: khoảng trống (cm) sau mỗi món."""
        mon = [(DO if s[0] == 'D' else XANH, int(s[1:])) for s in day.split()]
        vat, cd, t = [], [], 0.2
        for i, (mau, dai) in enumerate(mon):
            vat.append(hop(XM, YB, dai, 10, 10, mau))
            t2 = t + (XT - XM) / TOC
            cd.append({'vatThe': len(nen) + i, 'lap': True,
                       'diem': [[0, XM, YB, 0], [round(t, 2), XM, YB, 0], [round(t2, 2), XT, YB, 0], [60, XT, YB, 0]]})
            if i + 1 < len(mon):
                t += (dai / 2 + khe[i] + mon[i + 1][1] / 2) / TOC
        cuoi = t + (X0 - XM + mon[-1][1] / 2) / TOC      # giây món cuối đi khỏi mắt màu
        assert cuoi < 18.5, cuoi
        o = {'x': X0 + O * sum(m == DO for m, _ in mon), 'y': Y0}
        return {'vatThe': vat, 'chuyenDong': cd, 'vung': {'dung': o, 'giua': o}}

    bt = [ban('X10 D8 D18 X12 D10 X16', [14, 12, 24, 12, 30]),
          ban('D16 X8 X14 D8 X10 X12 X8', [20, 12, 12, 26, 14, 12]),
          ban('D8 D8 D16 X10 D12 D18', [12, 16, 24, 12, 14]),
          ban('X12 X18 D18 X8 D8 D10 D14', [12, 18, 14, 12, 12, 12]),
          ban('X8 X14 X10 D18 X16', [30, 12, 26, 20])]
    luu_bai('03-cam-bien-mau/12-kiem-hang-bang-chuyen', san, {
        'tieuDe': 'Kiểm hàng trên băng chuyền', 'tieuDeEn': 'Quality control on the conveyor', 'thuTu': 640,
        'soDo': ['mauGiua', 'thoiGian'],
        'viTriBatDau': {'x': X0, 'y': Y0, 'goc': 0}, 'vatThe': nen, 'bienThe': bt,
        'vung': {'dung': vung(X0, Y0, 16, 18, ten='ô ghi đúng số hàng lỗi', tenEn='tile with the right number of defects', an=True),
                 'giua': vung(X0, Y0, 8, 18, ten='giữa ô', tenEn='middle of the tile', an=True)},
        'deBai': 'Robot làm nhân viên **kiểm hàng**. Khi bấm Chạy, băng chuyền đưa từng món hàng đi ngang trước mũi robot. Hàng **xanh lá** là đạt, hàng **đỏ** là **lỗi**.\n\n'
                 'Hãy **đếm số hàng lỗi**, rồi báo kết quả: **quay phải** và đi tới ô ghi đúng con số đó. Robot đang đứng ở ô số 0, mỗi ô cách nhau **22 cm**. Ví dụ có 3 món lỗi thì đi 66 cm.\n\n'
                 'Mỗi lượt chạy, số món, thứ tự, **độ dài** từng món và khoảng cách giữa chúng đều khác. Món cuối cùng luôn đi qua trước giây thứ **20**, nên tới lúc đó robot có thể ngừng đếm.\n\n'
                 'Robot có một cảm biến **màu nhìn xa** ở mũi. Hãy cẩn thận: cảm biến đọc nhiều lần mỗi giây, mà một món hàng đi qua mất tới nửa giây hoặc hơn.',
        'nguyenLi': 'Cảm biến không biết "món hàng" là gì, nó chỉ trả lời câu "ngay lúc này có thấy đỏ không?". Món hàng dài 8 cm trên băng chạy 16 cm/s nằm trước mắt đọc khoảng t = s : v = 8 : 16 = **0,5 giây**. Trong lúc đó chương trình hỏi hàng chục lần và lần nào cũng nhận câu trả lời "có". Nếu cứ thấy đỏ là cộng 1 thì một món bị đếm thành hàng chục món.\n\n'
                    'Cách đúng là đếm **sự kiện** thay vì đếm **trạng thái**. Sự kiện là lúc tín hiệu chuyển từ "không đỏ" sang "đỏ", trong điện tử gọi là **sườn lên** của tín hiệu. Đếm xong một món thì phải **chờ đến khi hết đỏ** rồi mới đếm tiếp.\n\n'
                    'Vì sao không chờ một số giây cố định? Món dài 18 cm cần hơn 1,1 giây để đi qua, còn hai món ngắn liền nhau có khi chỉ cách nhau chừng 1,3 giây. Chờ ngắn thì đếm trùng món dài, chờ lâu thì bỏ sót món sau. Chờ theo sự kiện đúng với mọi độ dài.\n\n'
                    'Vật đỏ phản xạ chủ yếu ánh sáng đỏ và hấp thụ phần lớn ánh sáng lục, lam. Cảm biến so ba phần này với nhau để biết màu. Dây chuyền thật trong nhà máy cũng dùng cảm biến quang đếm sản phẩm theo đúng nguyên tắc này.\n\n'
                    'Nói với học sinh: bạn đứng ở cổng trường đếm số bạn mặc áo đỏ. Mỗi bạn đi qua, bạn đếm một tiếng rồi đợi bạn ấy đi khỏi. Bạn không đếm "một, hai, ba" liên tục suốt lúc một người đang bước qua cổng.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dung', 'moTa': 'Dừng ở ô ghi đúng số hàng lỗi'}],
        'sao': [
            {'moTa': 'Báo đúng số hàng lỗi'},
            {'moTa': 'Dừng ngay giữa ô, chương trình có dùng biến để đếm', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giua'}, {'loai': 'dungKhoi', 'khoi': ['math_change', 'variables_set'], 'tenKhoi': 'biến (đặt hoặc tăng)'}]},
            {'moTa': 'Tối đa 7 khối lệnh', 'dieuKien': [khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Nhìn bảng số đo lúc một món đỏ đi qua: chữ "đỏ" hiện ra trong bao lâu? Trong lúc đó robot nên cộng thêm mấy lần?',
                      'Tạo biến **lỗi**, đặt bằng 0. Lặp lại: nếu thấy đỏ thì tăng **lỗi** thêm 1. Sau khi tăng, robot phải chờ điều gì xảy ra rồi mới được đếm tiếp?',
                      'Sau khối tăng biến, đặt **chờ đến khi** ⟨**không** ⟨thấy màu đỏ⟩⟩. Để biết lúc nào ngừng đếm, dùng **lặp cho đến khi** ⟨đồng hồ > 20⟩.',
                      'Lời giải 7 khối: đặt **lỗi** = 0; **lặp cho đến khi** ⟨đồng hồ > 20⟩ { **nếu** ⟨thấy đỏ⟩ { tăng **lỗi** thêm 1; **chờ đến khi** ⟨không thấy đỏ⟩ } }; quay phải 90; đi tới **lỗi × 22** cm.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe kiểm hàng có cảm biến màu nhìn xa',
        'giaiThichXe': 'Cảm biến màu nhìn xa trên giá phía mũi, nhìn thẳng ra băng chuyền để đọc màu món hàng cách khoảng 10 cm. Con quay trên nắp giúp quay đúng 90° để đi dọc hàng ô số.',
        'xe': {'sa': [{'gia': 'truoc', 'loai': 'mauXa', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#00838f'}},
        'chuongTrinh': [['datBien', 'lỗi', 0],
                        ['lapDen', ['>', ['dh'], 20], [['neu', ['mau', 'GIUA', 'RED'], [['tangBien', 'lỗi', 1], ['cho', ['khong', ['mau', 'GIUA', 'RED']]]]]]],
                        ['phai', 90], ['di', ['*', ['bien', 'lỗi'], O]]],
        'giaiThichCode': 'Trong 20 giây, robot hỏi liên tục "có thấy đỏ không". Thấy đỏ thì cộng 1 rồi chờ món đó đi khỏi mới hỏi tiếp, nên mỗi món lỗi chỉ được đếm một lần dù dài hay ngắn. Mỗi ô số cách nhau 22 cm nên đi lỗi × 22 cm.',
        'sao': 3,
    })


if __name__ == '__main__':
    vuon_cay()
    bang_chuyen()
