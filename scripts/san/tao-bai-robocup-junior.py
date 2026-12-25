# Sinh chặng 16 "Luyện đề RoboCupJunior" (thư mục thu-thach/18-robocup-junior): sân, bài và code mẫu.
# Chạy: python3 scripts/san/tao-bai-robocup-junior.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/robocup-junior.json.
#
# Chỉ lấy Ý TƯỞNG nhiệm vụ từ luật RoboCupJunior (nguồn ở docs/bai-robocup-junior.md). Đề bài, sân, số đo và luật chấm
# đều tự viết, không chép chữ, hình hay logo. Phần luật đã có bài ở chặng 10 (dấu xanh ở ngã tư, ô hố, ô xanh dương,
# đưa nạn nhân về khu, dốc, bập bênh, sút gôn trống) không làm lại.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, mo_hinh, san_phang, goi_y = W.Ve, W.vung, W.hop, W.mo_hinh, W.san_phang, W.goi_y
tam, tru, BIEN, can, chu = W.tam, W.tru, W.BIEN, W.can, W.chu
CAN_LAP, KHONG_CHAM, khoi_toi_da, XE_GYRO, SA_MUI = W.CAN_LAP, W.KHONG_CHAM, W.khoi_toi_da, W.XE_GYRO, W.SA_MUI
CHANG = '18-robocup-junior'
DEN, TRANG = (20, 20, 20), (250, 250, 248)
CAN_SANG = can(['sra_do_sang'], 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)')
CAN_MAU = can(['sra_mau_thay', 'sra_thay_mau'], 'cảm biến màu', 'colour sensor')
CAN_KC = can(['sra_khoang_cach'], 'khoảng cách siêu âm', 'ultrasonic distance')
CAN_DEN = can(['sra_nhay_den'], 'sáng đèn báo', 'signal lamp')


def luu(so, ten, giai, san, bai, mau):
    W.k.luu_bai('%s/%02d-%s' % (CHANG, so, ten), san,
                dict(bai, thuTu=so * 10, nguonGoc='Lấy ý từ luật RoboCupJunior %s 2026. Đề bài, sân và luật chấm tự viết.' % giai), mau)


# ---------- 1. Rescue Line: hai dấu xanh là đường cụt ----------
def hai_dau_xanh():
    san = 'rcj-duong-cut'
    N1, N2, X = -34, 40, 72                             # hai ngã tư, chỗ dải đỏ
    v = Ve(200, 200, TRANG)
    v.hop(0, -14, 2, 144, DEN)                          # vạch dọc, từ y = -86 tới y = 58
    v.hop(0, N1, 2 * X + 12, 2, DEN)
    v.hop(0, N2, 44, 2, DEN)
    for b in (-1, 1):
        v.hop(b * X, N1, 3, 30, (220, 38, 38))
    for a in range(-24, 25, 8):                         # đống đổ nát chặn cuối đường cụt (chỉ là hình vẽ)
        v.hop(a, 72 + (a // 8) % 2 * 5, 7, 6, (196, 190, 180))
    san_phang(san, 'Đường có lối cụt', 'Nền trắng, vạch đen rộng 2 cm. Vạch dọc đi lên qua hai ngã tư rồi hết đường. Hai nhánh ngang ở ngã tư dưới đều dẫn tới dải đỏ. Sân 200 cm × 200 cm có tường.', v.im, 0.2)

    def dau(cy, huong, ben):
        """Dấu xanh trước ngã tư (0, cy) với xe đi lên (0) hoặc đi xuống (180), bên trái (-1) hoặc phải (1) của xe"""
        d = 1 if huong == 0 else -1
        return tam(d * ben * 3.5, cy - d * 3.5, 3, 4, '#28BE50')
    CUT = [dau(N2, 0, -1), dau(N2, 0, 1)]
    # đi xuống mà rẽ phải (của xe) là sang trái sân
    ban = [(CUT + [dau(N1, 180, 1)], -1), (CUT + [dau(N1, 180, -1)], 1), ([dau(N1, 0, 1)] + CUT, 1), ([dau(N1, 0, -1), dau(N1, 180, -1)] + CUT, -1)]

    def o(b):
        return {'x': b * 62, 'y': N1, 'rong': 24, 'dai': 30}
    ct = [['lapDen', ['hoac', ['mau', 'CONG7', 'RED'], ['mau', 'CONG8', 'RED']], [
        ['neu', ['va', ['<', ['sang', 'TRAI'], 50], ['<', ['sang', 'PHAI'], 50]],
         [['dung'], ['neu', ['va', ['mau', 'CONG7', 'GREEN'], ['mau', 'CONG8', 'GREEN']], [['phai', 180]],
           [['neu', ['mau', 'CONG7', 'GREEN'], [['di', 12], ['trai', 90]],
             [['neu', ['mau', 'CONG8', 'GREEN'], [['di', 12], ['phai', 90]], [['di', 10]]]]]]]],
         [['neu', ['<', ['sang', 'TRAI'], 50], [['banh', 5, 20]],
           [['neu', ['<', ['sang', 'PHAI'], 50], [['banh', 20, 5]], [['banh', 15, 15]]]]]]]]],
          ['dung']]
    luu(1, 'hai-dau-xanh-quay-dau', 'Rescue Line', san, {
        'tieuDe': 'Hai dấu xanh: quay đầu!', 'tieuDeEn': 'Two green markers: turn around!', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': -86, 'goc': 0}, 'vatThe': [],
        'bienThe': [{'vatThe': d, 'vung': {'dich': o(b), 'nham': o(-b)}} for d, b in ban],
        'vung': {'dich': dict(o(-1), ten='dải đỏ đúng', tenEn='correct red strip', an=True), 'nham': dict(o(1), ten='dải đỏ sai', tenEn='wrong red strip', an=True)},
        'soDo': ['doSangTrai', 'doSangPhai'], 'nguong': 50,
        'deBai': 'Robot cứu hộ dò theo vạch đen vào khu nhà sập. Trước mỗi ngã tư có thể có **dấu xanh lá** nằm sát vạch:\n\n'
                 '- Một dấu **bên trái**: rẽ trái. Một dấu **bên phải**: rẽ phải.\n'
                 '- **Không có dấu**: đi thẳng.\n'
                 '- **Hai dấu, cả hai bên**: phía trước là **đường cụt**, phải **quay đầu** 180°.\n\n'
                 'Dấu nằm **sau** ngã tư là của xe đi chiều ngược lại, bỏ qua. Nhưng coi chừng: quay đầu xong, bạn chính là xe đi chiều ngược lại!\n\n'
                 'Có **hai dải đỏ**, chỉ một dải là đúng. Mỗi lần bấm Chạy, các dấu lại đổi chỗ. Thấy đỏ thì dừng.\n\n'
                 'Xe có **2 mắt dò line** ở mũi (kẹp vạch ở giữa) và **2 cảm biến màu** dưới gầm: cổng **7** bên trái, cổng **8** bên phải.',
        'nguyenLi': '**Hỏi câu nào trước?** Khi có hai dấu, câu "bên trái có dấu không?" cũng trả lời **có**. Nếu hỏi câu đó trước, xe rẽ trái và không bao giờ biết còn dấu thứ hai. Vì vậy trường hợp **đặc biệt nhất** (cả hai bên) phải hỏi **đầu tiên**, rồi mới tới từng bên.\n\n'
                    'Trong toán học, tập "có cả hai dấu" nằm **bên trong** tập "có dấu bên trái". Muốn tách tập nhỏ ra thì phải lọc nó trước tập lớn.\n\n'
                    '**Bốn khả năng, hai cảm biến.** Mỗi bên có dấu hoặc không: 2 × 2 = **4** trường hợp, đủ cho bốn lệnh thẳng, trái, phải, quay đầu. Hai cảm biến mang **2 bit** thông tin.\n\n'
                    '**Vì sao mắt dò line không thấy dấu xanh?** Nó đo ánh sáng **hồng ngoại** dội lên. Mực xanh dội hồng ngoại gần như giấy trắng. Cảm biến màu chiếu ánh sáng trắng rồi so ba phần đỏ, lục, lam nên mới nhận ra.\n\n'
                    'Nói với học sinh: bác sĩ hỏi "có sốt và phát ban không?" trước khi hỏi "có sốt không?". Hỏi ngược lại thì ai sốt cũng nhận cùng một loại thuốc.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở dải đỏ đúng'}],
        'sao': [
            {'moTa': 'Dừng ở dải đỏ đúng'},
            {'moTa': 'Không lạc sang dải đỏ sai, xong trong 60 giây', 'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'nham'}, {'loai': 'thoiGianDuoi', 'giay': 60}]},
            {'moTa': 'Dùng mắt dò line và cảm biến màu, tối đa 20 khối', 'dieuKien': [CAN_SANG, CAN_MAU, khoi_toi_da(20)]},
        ],
        'goiY': ['Chơi trò này với bạn: bạn cầm cờ xanh ở tay trái, tay phải, cả hai tay, hoặc không cầm. Người kia chỉ được hỏi từng câu trả lời "có" hoặc "không". Hỏi câu nào trước để khỏi nhầm lúc bạn cầm cờ ở cả hai tay?',
                 {'noiDung': 'Trước hết cho xe **chỉ bám vạch**, chưa nghĩ tới dấu xanh. Mắt bên nào thấy đen thì xe phải lái về bên nào? Robot hỏi câu đó một lần, hay phải hỏi liên tục suốt đường? Xe bám được vạch rồi mới tới ngã tư: hai mắt cho dấu hiệu gì khác lúc đi trên đường thẳng? Lúc đó xe nên dừng hẳn rồi mới đọc dấu.',
                  'moSauLanThu': 2},
                 {'noiDung': 'Gặp hai dấu mà xe vẫn rẽ? Nhìn xem câu hỏi nào được trả lời "có" trước tiên. Rẽ rồi mà mất vạch? Hai mắt nằm trước trục bánh, nên lúc mắt thấy ngã tư thì trục bánh chưa tới. Xe cần làm gì trước khi rẽ?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe dò line cứu hộ: 2 mắt dò line, 2 cảm biến màu',
        'giaiThichXe': 'Hai mắt dò line ở mũi cách nhau 4 cm, kẹp vạch 2 cm. Hai cảm biến màu dưới gầm nằm lùi về sau, đúng chỗ dấu xanh khi hai mắt gặp ngã tư.',
        'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': -2}, {'loai': 'doLine', 'x': 2}],
               'gam': [{'loai': 'mau', 'x': -3.5, 'z': 9}, {'loai': 'mau', 'x': 3.5, 'z': 9}], 'tren': [XE_GYRO], 'son': {'khung': '#b91c1c'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Dò line bằng hai mắt. Tới ngã tư thì hỏi "cả hai bên đều có dấu xanh?" trước tiên. Quay đầu xong xe dò line ngược về ngã tư dưới và đọc dấu dành cho chiều đi xuống. Gặp ngã tư thì dừng trước rồi mới đọc dấu, để xe không trôi qua dấu trong lúc đọc. Khi chỉ một mắt thấy đen thì bẻ lái nhẹ (bánh trong vẫn lăn tới), để ngay sau đó mắt kia cũng gặp ngã tư và hai cảm biến màu còn nằm trên dấu.',
        'sao': 3,
    })


# ---------- 2. Rescue Line: tìm lối ra của phòng cứu nạn ----------
def tim_loi_ra():
    san = 'rcj-phong-hai-cua'
    P, C, V = 60, 34, 55                                # nửa cạnh phòng, bề rộng cửa, vạch cách giữa phòng
    HU = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    v = Ve(250, 250, (206, 214, 222))
    v.hop(0, 0, 2 * P, 2 * P, (128, 128, 128))
    san_phang(san, 'Phòng cứu nạn bốn cửa', 'Phòng vuông 120 cm nền xám ở giữa sân, giữa mỗi bức tường có một ô cửa rộng 34 cm. Hai cửa mở, hai cửa bị bịt. Sân 250 cm × 250 cm có tường.', v.im, 0.2)
    tuong, dai = [], P - C / 2
    for hx, hy in HU:
        for b in (-1, 1):
            t = b * (C / 2 + dai / 2)
            tuong.append(hop(hx * P + abs(hy) * t, hy * P + abs(hx) * t, 3 if hx else dai, dai if hx else 3, 14, '#E8DCC4'))

    def ban(vao, ra, goc):
        vt = []
        for i, (hx, hy) in enumerate(HU):
            if i in (vao, ra):
                vt.append(tam(hx * V, hy * V, 5 if hx else C, C if hx else 5, '#F4F6F8' if i == vao else '#111111'))
            else:
                vt.append(hop(hx * P, hy * P, 3 if hx else C, C if hx else 3, 14, '#C2410C'))
        vz = lambda i: {'x': HU[i][0] * 86, 'y': HU[i][1] * 86, 'rong': 36, 'dai': 36}
        return {'viTriBatDau': {'x': 0, 'y': 0, 'goc': goc}, 'vatThe': vt, 'vung': {'ra': vz(ra), 'vao': vz(vao)}}
    ds = [ban(2, 1, 0), ban(1, 3, 0), ban(0, 2, 270), ban(3, 0, 180), ban(2, 3, 90)]
    ct = [['lapDen', ['<', ['sang', 'GIUA'], 25], [
        ['lapDen', ['>', ['kc'], 70], [['phai', 90]]],
        ['chay'], ['cho', ['hoac', ['<', ['sang', 'GIUA'], 25], ['>', ['sang', 'GIUA'], 75]]], ['dung'],
        ['neu', ['>', ['sang', 'GIUA'], 75], [['lui', 43], ['phai', 90]]]]], ['di', 42]]
    luu(2, 'tim-loi-ra-phong-cuu-nan', 'Rescue Line', san, {
        'tieuDe': 'Tìm lối ra khỏi phòng cứu nạn', 'tieuDeEn': 'Find the way out of the rescue room', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': tuong, 'bienThe': ds,
        'vung': {'ra': dict(ds[0]['vung']['ra'], ten='bên ngoài lối ra', tenEn='outside the exit', an=True), 'vao': dict(ds[0]['vung']['vao'], ten='bên ngoài lối vào', tenEn='outside the entrance', an=True)},
        'soDo': ['khoangCach', 'doSangGiua'], 'hienTiaDo': True,
        'deBai': 'Robot vừa cứu xong nạn nhân và đang đứng **giữa phòng**. Khói mù mịt, robot không còn nhớ mình vào từ cửa nào.\n\n'
                 'Bốn bức tường đều có ô cửa. Hai cửa đã bị **bịt kín**, hai cửa còn **mở**:\n\n'
                 '- **Lối vào**: trên sàn có vạch **bạc** sáng loáng. Đừng ra lối này!\n'
                 '- **Lối ra**: trên sàn có vạch **đen**. Hãy đi qua vạch này ra ngoài.\n\n'
                 'Mỗi lần bấm Chạy, các cửa và hướng của robot lại đổi.\n\n'
                 '**Số đo**: tường cách giữa phòng **60 cm**, vạch ở cửa cách giữa phòng **55 cm**. Qua cửa mở, siêu âm đo được xa hơn **90 cm**. '
                 'Xe có **siêu âm** ở mũi và **mắt dò line** dưới mũi, trước trục bánh 12 cm. Sàn phòng màu **xám**, độ sáng khoảng **47**.',
        'nguyenLi': '**Hai câu hỏi, hai cảm biến.** Siêu âm trả lời "cửa này có mở không?" từ xa, khỏi phải đi tới từng cửa. Nhưng nó không biết vạch trên sàn màu gì. Mắt dò line trả lời câu đó, chỉ khi đã tới sát vạch.\n\n'
                    '**Ba mức sáng, hai ngưỡng.** Vạch đen hấp thụ gần hết ánh sáng: khoảng **10**. Sàn xám dội một nửa: khoảng **47**. Vạch bạc dội gần hết: khoảng **85**. Muốn tách ba mức thì một ngưỡng không đủ, cần **hai**, mỗi ngưỡng nằm giữa hai mức cạnh nhau.\n\n'
                    '**Vì sao kim loại sáng?** Trong kim loại có rất nhiều **êlectron tự do**. Ánh sáng tới làm chúng dao động và phát lại ánh sáng gần như nguyên vẹn. Bề mặt nhẵn thì ánh sáng dội theo một hướng, đó là **phản xạ gương**. Giấy trắng cũng dội nhiều nhưng tỏa ra mọi hướng, gọi là **phản xạ khuếch tán**.\n\n'
                    '**Thử sai có hệ thống.** Phép đo từ giữa phòng chỉ đúng khi robot thật sự ở giữa phòng. Vì vậy lần thử sai nào cũng phải kết thúc ở cùng một chỗ.\n\n'
                    'Nói với học sinh: lạc trong trung tâm thương mại, bạn đứng ở sảnh giữa, nhìn quanh xem lối nào thông, tới nơi đọc biển. Sai thì quay về sảnh, đừng đi lang thang.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'ra', 'moTa': 'Ra ngoài qua vạch đen'}],
        'sao': [
            {'moTa': 'Ra ngoài qua vạch đen'},
            {'moTa': 'Không đi ra lối vào, không chạm tường', 'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'vao'}, KHONG_CHAM]},
            {'moTa': 'Dùng siêu âm và mắt dò line, tối đa 13 khối', 'dieuKien': [CAN_KC, CAN_SANG, khoi_toi_da(13)]},
        ],
        'goiY': ['Tắt đèn, đứng giữa phòng, cầm một cây gậy dài. Bạn tìm cửa mở bằng cách nào mà không phải đi tới từng bức tường? Tới cửa rồi, bạn sờ gì dưới sàn để biết đúng lối ra?',
                 {'noiDung': 'Robot làm hai việc nối nhau: **tìm hướng có cửa mở**, rồi **tới tận cửa xem vạch**. Mỗi việc dùng cảm biến nào? Nếu vạch cho biết đây là lối vào thì robot phải trở lại đâu để việc tìm kiếm còn đúng?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Xe lao qua vạch? Vạch chỉ rộng vài xentimét. Đi xong một bước dài rồi mới hỏi sàn thì đã nhảy qua vạch. Robot có thể **đang chạy mà vẫn hỏi** không? Nhận nhầm vạch? Đặt xe lên sàn, lên vạch đen, lên vạch bạc rồi ghi ba số đo được. Muốn phân biệt hai thứ thì so với một số nằm **ở giữa** hai số đó. Ba thứ thì cần mấy số ở giữa? Lùi về mà húc tường thì đo lại từ vạch tới giữa phòng, nhớ mắt dò line ở trước trục bánh 12 cm.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe thoát hiểm: siêu âm và mắt dò line',
        'giaiThichXe': 'Siêu âm ở mũi nhìn xem cửa nào mở. Mắt dò line dưới mũi đọc vạch trên sàn. Con quay giúp quay đúng 90°.',
        'xe': {'sa': [SA_MUI], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#ea580c'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Vòng lặp trong quay tới khi thấy cửa mở. Xe chạy tới vạch: vạch bạc thì lùi về giữa phòng và thử cửa khác, vạch đen thì thoát vòng lặp ngoài và đi ra.',
        'sao': 3,
    })


# ---------- 3. Rescue Maze: bia năm vòng màu ----------
def bia_nam_vong():
    san = 'rcj-bia-nam-vong'
    BX, W1, Y0 = -62, 6, -45.4                          # tâm bia, bề rộng mỗi vòng, chỗ xuất phát
    TY, X0, O = Y0 + 30, 50, 35                         # hàng trạm, trạm 0 cách bia, hai trạm cách nhau
    v = Ve(230, 130, (238, 240, 236))
    W.tron(v, BX, 0, 32, (200, 204, 208))
    v.hop(BX, Y0, 16, 16, (170, 196, 226))
    for i in range(3):
        x = BX + X0 + O * i
        v.hop(x, TY, 30, 40, (110, 120, 132))
        v.hop(x, TY, 27, 37, [(226, 240, 228), (252, 240, 200), (250, 214, 210)][i])
        chu(v, x, TY + 28, str(i), (60, 66, 76), 11)
    san_phang(san, 'Bia năm vòng và ba trạm', 'Bên trái là tấm bia tròn gồm năm vòng màu, mỗi vòng rộng 6 cm. Bên phải là ba trạm đánh số 0, 1, 2 cách nhau 35 cm. Sân 230 cm × 130 cm có tường.', v.im, 0.2)
    MAU = {'K': ('#111111', -2), 'R': ('#DC2626', -1), 'Y': ('#FACC15', 0), 'G': ('#16A34A', 1), 'B': ('#2563EB', 2)}

    def ban(s):                                         # s: màu từ vòng ngoài vào tâm
        tong = sum(MAU[c][1] for c in s)
        vt = [{'type': 'cylinder', 'position': [BX, 0, 0.05 + 0.02 * i], 'size': [0.1, 2 * W1 * (5 - i)], 'color': MAU[c][0], 'physicsOptions': False,
               'castShadows': False, 'receiveShadows': False} for i, c in enumerate(s)]
        return {'vatThe': vt, 'vung': {'dung': {'x': BX + X0 + O * tong, 'y': TY}}}
    ds = [ban(s) for s in ('BRGYY', 'GKBRG', 'RBKGY', 'KBGYG', 'YRRBG')]
    CB = lambda m: ['mau', 'GIUA', m]
    ct = [['datBien', 'tổng', 0],
          ['lap', 5, [['di', 6]] + [['neu', CB(m), [['tangBien', 'tổng', d]]] for m, d in (('BLACK', -2), ('RED', -1), ('GREEN', 1), ('BLUE', 2))]],
          ['phai', 90], ['di', ['+', X0, ['*', O, BIEN('tổng')]]]]
    luu(3, 'bia-nam-vong-mau', 'Rescue Maze', san, {
        'tieuDe': 'Bia năm vòng màu', 'tieuDeEn': 'The five-ring target', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': BX, 'y': Y0, 'goc': 0}, 'vatThe': [], 'bienThe': ds,
        'vung': {'dung': vung(BX + X0, TY, 22, ten='trạm đúng', tenEn='correct station', an=True)},
        'soDo': ['mauGiua'],
        'deBai': 'Đội cứu hộ đi trước để lại một **tấm bia năm vòng màu** cạnh nạn nhân. Mỗi màu là một số:\n\n'
                 '- đen **−2**, đỏ **−1**, vàng **0**, xanh lá **+1**, xanh dương **+2**\n\n'
                 '**Cộng cả năm vòng** lại, kể cả khi hai vòng cạnh nhau cùng màu. Tổng cho biết tình trạng nạn nhân, cũng là số **hộp cứu thương** cần lấy:\n\n'
                 '- **0**: không bị thương. **1**: ổn định. **2**: bị thương nặng.\n\n'
                 'Hãy đọc bia rồi tới đỗ ở **trạm mang đúng số đó**. Mỗi lần bấm Chạy là một tấm bia khác.\n\n'
                 '**Số đo**: mỗi vòng rộng **6 cm**. Từ chỗ xuất phát, mỗi lần đi tới 6 cm thì **cảm biến màu** ở mũi nằm giữa vòng kế tiếp. Các trạm xếp thành một hàng ở **bên phải** vòng thứ năm: trạm **0** cách xe **50 cm**, trạm sau cách trạm trước **35 cm**.',
        'nguyenLi': '**Cộng số nguyên âm và dương.** Mỗi vòng làm tổng **tăng** hoặc **giảm**. Ví dụ đen, xanh dương, xanh lá, vàng, xanh lá: (−2) + 2 + 1 + 0 + 1 = **2**. Hai số đối nhau như −2 và +2 triệt tiêu nhau.\n\n'
                    '**Biến cộng dồn.** Robot không nhớ năm màu. Nó chỉ giữ **một con số** là tổng tới lúc này, gặp vòng mới thì sửa con số đó. Máy tính tiền ở siêu thị cũng làm vậy. Phải đặt tổng về 0 trước khi bắt đầu.\n\n'
                    '**Từ tổng ra quãng đường.** Các trạm cách đều nhau, nên tổng tăng thêm 1 thì quãng đường cũng tăng thêm một đoạn không đổi. Quãng đường và tổng liên hệ với nhau bằng một **hàm bậc nhất**.\n\n'
                    '**Vì sao phải cộng, không dùng luôn một màu?** Một màu đọc sai là sai ngay. Tấm bia buộc robot đọc đúng **cả năm** chỗ, và nhiều tấm bia khác nhau có thể cho cùng một tổng, nên không thể đoán mò.\n\n'
                    'Nói với học sinh: chơi cờ cá ngựa trên trục số. Thẻ xanh thì tiến, thẻ đỏ thì lùi. Hết năm thẻ, bạn đang đứng ở số mấy?',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dung', 'moTa': 'Đỗ ở trạm mang đúng số của tấm bia'}],
        'sao': [
            {'moTa': 'Đỗ đúng trạm'},
            {'moTa': 'Đỗ đúng trạm, dùng vòng lặp và cảm biến màu', 'dieuKien': [CAN_LAP, CAN_MAU]},
            {'moTa': 'Tính quãng đường bằng phép tính, tối đa 15 khối', 'dieuKien': [can(['math_arithmetic'], 'phép tính', 'arithmetic'), khoi_toi_da(15)]},
        ],
        'goiY': ['Tính tay trước: bia xanh lá, đen, xanh dương, đỏ, xanh lá có tổng bằng mấy? Lúc tính, bạn có cần nhớ cả năm màu không, hay chỉ nhớ một con số?',
                 {'noiDung': 'Robot đọc từng vòng và luôn giữ **tổng tới lúc này**. Trước vòng đầu tiên, tổng bằng mấy? Gặp mỗi màu thì tổng đổi thế nào? Đọc đủ năm vòng rồi, làm sao từ tổng tính ra quãng đường tới trạm?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Đỗ sai trạm? Che bớt sân, tự cộng tấm bia của lượt vừa chạy rồi so với trạm xe tới. Lệch thì xem màu nào đang cộng sai hoặc bị bỏ qua, và robot đã đọc đủ năm vòng, mỗi vòng đúng một lần chưa.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe đọc bia: cảm biến màu ở mũi',
        'giaiThichXe': 'Một cảm biến màu TCS34725 giữa thanh dưới mũi, trước trục bánh 12 cm, nhìn thẳng xuống sàn. Con quay giữ xe đi thẳng qua tâm bia.',
        'xe': {'sa': [], 'duoi': [{'loai': 'mau', 'x': 0}], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#7c3aed'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Năm lần đi 6 cm là năm lần đọc màu. Bốn khối "nếu" cộng dồn vào biến tổng. Quãng đường tới trạm tính bằng một công thức.',
        'sao': 3,
    })


# ---------- 4. Rescue Maze: khám phá hết rồi về ô xuất phát ----------
def kham_pha():
    san = 'rcj-me-cung-3x3'
    O = 40
    v = Ve(120, 120, (246, 246, 242))
    for t in (-20, 20):
        v.hop(t, 0, 0.6, 120, (216, 216, 210))
        v.hop(0, t, 120, 0.6, (216, 216, 210))
    v.hop(-40, -40, 35, 35, (250, 204, 21))
    san_phang(san, 'Mê cung chín ô', 'Mê cung 3 × 3 ô gạch, mỗi ô 40 cm. Ô xuất phát màu vàng ở góc dưới trái. Sân 120 cm × 120 cm có tường.', v.im, 0.2)
    tm = lambda o: ((o[0] - 1) * O, (o[1] - 1) * O)
    # Mê cung hoàn hảo (cây). Ô xuất phát chỉ có MỘT lối, nên đi men tường mà gặp lại nó là đã đi hết. Nạn nhân luôn ở ngõ cụt.
    A = [((0, 0), (0, 1)), ((0, 1), (0, 2)), ((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 1), (2, 1)), ((2, 1), (2, 0)), ((2, 1), (2, 2)), ((2, 2), (1, 2))]
    B = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 0), (2, 0)), ((2, 0), (2, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 2)), ((1, 1), (1, 2)), ((1, 2), (2, 2))]
    C = [((0, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 0), (2, 0)), ((1, 1), (1, 2)), ((1, 2), (0, 2)), ((1, 2), (2, 2)), ((2, 2), (2, 1))]

    def ban(noi, do, x1, x2):
        noi = {frozenset(c) for c in noi}
        vt = [tam(*tm(do), 34, 34, '#DC2626'), tam(*tm(x1), 34, 34, '#16A34A'), tam(*tm(x2), 34, 34, '#16A34A')]
        for c in range(3):
            for r in range(3):
                x, y = tm((c, r))
                if c < 2 and frozenset(((c, r), (c + 1, r))) not in noi:
                    vt.append(hop(x + O / 2, y, 3, O + 3, 14, '#78716C'))
                if r < 2 and frozenset(((c, r), (c, r + 1))) not in noi:
                    vt.append(hop(x, y + O / 2, O + 3, 3, 14, '#78716C'))
        return {'vatThe': vt, 'vung': {t: {'x': tm(o)[0], 'y': tm(o)[1]} for t, o in (('do', do), ('xanh1', x1), ('xanh2', x2))}}
    ds = [ban(A, (1, 0), (0, 2), (1, 2)), ban(B, (0, 2), (2, 1), (2, 2)), ban(C, (2, 1), (2, 0), (0, 2))]
    vg = {'do': vung(0, 0, 26, ten='nạn nhân đỏ', tenEn='red victim', an=True), 'xanh1': vung(0, 40, 26, ten='nạn nhân xanh 1', tenEn='green victim 1', an=True),
          'xanh2': vung(40, 0, 26, ten='nạn nhân xanh 2', tenEn='green victim 2', an=True), 'nha': vung(-40, -40, 30, ten='ô xuất phát', tenEn='start tile', an=True)}
    ct = [['goi', 'đi một ô'], ['lapDen', ['mau', 'GIUA', 'YELLOW'], [['goi', 'đi một ô']]],
          ['dinhNghia', 'đi một ô', [['phai', 90], ['lapDen', ['>', ['kc'], 25], [['trai', 90]]], ['di', O],
                                     ['neu', ['mau', 'GIUA', 'RED'], [['nhayDen', 5]]], ['neu', ['mau', 'GIUA', 'GREEN'], [['nhayDen', 2]]]]]]
    NHA = {'loai': 'dungTrongVung', 'vung': 'nha', 'moTa': 'Về dừng ở ô xuất phát'}
    XANH = {'loai': 'dungLaiTrongCacVung', 'vung': ['xanh1', 'xanh2'], 'giay': 1.7, 'moTa': 'Dừng 2 giây ở hai nạn nhân xanh'}
    DO = {'loai': 'dungLaiTrongCacVung', 'vung': ['do'], 'giay': 4.6, 'moTa': 'Dừng 5 giây ở nạn nhân đỏ'}
    luu(4, 'kham-pha-roi-ve-nha', 'Rescue Maze Entry', san, {
        'tieuDe': 'Khám phá mê cung rồi về nhà', 'tieuDeEn': 'Explore the maze, then come home', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': -40, 'y': -40, 'goc': 0}, 'vatThe': [], 'bienThe': ds, 'vung': vg, 'hienTiaDo': True, 'soDo': ['khoangCach', 'mauGiua'],
        'deBai': 'Trong mê cung **chín ô** có **ba nạn nhân**. Chưa ai biết họ nằm ở đâu, nên robot phải **đi khắp mê cung**, báo tin từng người, rồi **về lại ô xuất phát** (ô vàng).\n\n'
                 '- Ô **đỏ**: nạn nhân bị nặng. Đứng yên, sáng đèn báo **5 giây**.\n'
                 '- Ô **xanh lá**: nạn nhân bị nhẹ. Đứng yên, sáng đèn báo **2 giây**.\n\n'
                 'Mỗi lần bấm Chạy là một mê cung khác. Không có vạch nào cho biết đã đi hết mê cung. Làm sao robot **biết chắc** mình không bỏ sót ai?\n\n'
                 '**Số đo**: mỗi ô **40 cm**. Đứng giữa ô, siêu âm đo tường ngay trước mặt khoảng **6 cm**, lối mở thì hơn **40 cm**. **Cảm biến màu** ở mũi, trước trục bánh 12 cm.',
        'nguyenLi': '**Tay phải lần theo tường.** Bốn bức tường ngoài và mọi vách trong đều **dính liền nhau**, nên bàn tay phải không rời tường sẽ lướt qua **toàn bộ** mặt tường rồi trở lại đúng chỗ bắt đầu.\n\n'
                    '**Mê cung là một cái cây.** Coi mỗi ô là một điểm, mỗi lối đi là một đoạn nối. Mê cung không có vòng kín gọi là **cây**: 9 điểm thì có đúng 8 đoạn. Đi hết cây và về gốc thì mỗi đoạn đi **hai lần**: 2 × 8 = **16** ô. Tin học gọi cách đi này là **duyệt theo chiều sâu**.\n\n'
                    '**Vì sao gặp lại ô vàng là xong?** Ô xuất phát chỉ có **một** lối. Muốn về tới đó thì phải đi hết mọi nhánh phía trong. Nếu ô xuất phát có hai lối, robot có thể về nhà khi mới đi một nửa.\n\n'
                    '**Lúc đi và lúc về trông giống nhau.** Ô vàng là nơi xuất phát, cũng là nơi kết thúc. Cảm biến màu chỉ thấy màu vàng, nó không biết robot sắp đi hay đã về.\n\n'
                    'Nói với học sinh: vào viện bảo tàng, bạn đặt tay phải lên tường và không nhấc ra. Đi mãi sẽ qua hết các phòng rồi về lại cửa chính.',
        'mucTieu': [NHA, {'loai': 'denVung', 'vung': 'do', 'moTa': 'Tới được ô nạn nhân đỏ'}],
        'sao': [
            {'moTa': 'Tới ô nạn nhân đỏ rồi về ô xuất phát'},
            {'moTa': 'Báo đủ cả ba nạn nhân, đúng thời gian, không chạm tường', 'dieuKien': [DO, XANH, KHONG_CHAM]},
            {'moTa': 'Báo đủ cả ba nạn nhân, dùng khối tự tạo và khối đèn báo', 'dieuKien': [DO, XANH, W.CAN_KHOI_RIENG, CAN_DEN]},
        ],
        'goiY': ['Vẽ một mê cung nhỏ ra giấy, đặt bút ở ô xuất phát và luôn đi sát tường bên phải. Bút đi qua mấy ô thì về nhà? Có ô nào bị bỏ sót không?',
                 {'noiDung': 'Ở mỗi ô, robot làm cùng một chuỗi việc: tìm hướng đi kế tiếp, sang ô mới, xem ô đó có nạn nhân không. Siêu âm chỉ nhìn phía trước, vậy robot phải làm gì để biết lối bên phải có mở không?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Robot đứng im ngay từ đầu? Lúc xuất phát, cảm biến màu đang nhìn thấy màu gì, và màu đó có nghĩa gì với chương trình của bạn? Robot chạy hoài mà bỏ sót nhánh? Tay phải luôn chạm tường thì vừa vào một ô mới, phải thử **hướng nào trước tiên**, bị chặn thì thử hướng nào kế tiếp? Gặp nạn nhân rồi mà không về? Cứ giữ đúng cách đi đó thì có tới nhà không, và robot phải nhớ điều gì để biết lúc nào được dừng?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 260,
    }, {
        'tenXe': 'Xe khám phá: siêu âm và cảm biến màu ở mũi',
        'giaiThichXe': 'Siêu âm ở giá mũi thấy tường. Cảm biến màu dưới mũi nhìn sàn. Con quay để quay đúng 90° suốt 16 ô.',
        'xe': {'sa': [SA_MUI], 'duoi': [{'loai': 'mau', 'x': 0}], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#0f766e'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Khối "đi một ô" theo luật bàn tay phải và báo nạn nhân. Bước đầu gọi riêng để rời ô vàng, sau đó lặp cho đến khi gặp lại ô vàng.',
        'sao': 3,
    })


# ---------- 5. Soccer: thủ môn giữ bóng trong ảnh ----------
def thu_mon():
    san = 'rcj-san-thu-mon'
    XT, XB = -62, 24                                    # thủ môn, đường bóng lăn
    v = Ve(200, 160, (86, 158, 92))
    for i in range(-5, 5, 2):
        v.hop(i * 20 + 10, 0, 20, 160, (78, 148, 84))
    v.hop(XT - 24, 0, 6, 74, (250, 204, 21))
    v.hop(XT + 26, 0, 1.6, 110, (246, 248, 246))
    for y in (-55, 55):
        v.hop(XT + 1, y, 50, 1.6, (246, 248, 246))
    v.hop(XB, 0, 1, 110, (120, 184, 124))
    san_phang(san, 'Sân thủ môn', 'Nửa sân bóng: khung thành vàng ở bên trái, vùng cấm viền trắng trước khung thành. Bóng đỏ lăn ngang ở phía xa. Sân 200 cm × 160 cm có tường.', v.im, 0.2)
    bong = {'type': 'sphere', 'position': [XB, 25, 5.5], 'size': [11, 0, 0], 'color': '#DC2626', 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False, 'ten': 'quả bóng', 'tenEn': 'ball'}
    doi = tru(XB + 14, 25, 15, 14, '#1E3A8A', 'fixed', ('tiền đạo đối phương', 'opposing striker'))
    cot = [tru(XT - 20, y, 3, 16, '#F8FAFC', 'fixed', ('cột gôn', 'goal post')) for y in (-38, 38)]

    def ban(ds_y):
        diem = lambda x: [[t, x, y, 0] for t, y in ds_y]
        return {'chuyenDong': [{'vatThe': 2, 'diem': diem(XB)}, {'vatThe': 3, 'diem': diem(XB + 14)}]}
    ds = [ban(d) for d in (
        [(0, 25), (2.5, 25), (6, -28), (8, -28), (12, 30), (15, -5), (18, -5)],
        [(0, -25), (2.5, -25), (5, 10), (7, 10), (11, -32), (15, 28), (18, 28)],
        [(0, 28), (2.5, 28), (5, 0), (8, 34), (13, -34), (16, 0), (18, 0)])]
    L = BIEN('lực')
    ct = [['dongHo0'], ['lapDen', ['>', ['dh'], 20], [['datBien', 'lực', ['*', 8, ['camera', 'RED']]],
                                                       ['bonBanh', ['-', 0, L], L, L, ['-', 0, L]]]], ['dung']]
    luu(5, 'thu-mon-nhin-bong', 'Soccer', san, {
        'tieuDe': 'Thủ môn không rời mắt khỏi bóng', 'tieuDeEn': 'The goalkeeper that never loses the ball', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': XT, 'y': 0, 'goc': 90}, 'vatThe': cot + [bong, doi], 'bienThe': ds, 'chuyenDong': ds[0]['chuyenDong'], 'chuyenDongTheoXe': True,
        'vung': {'ngoai1': vung(XT, 68, 60, 20, ten='ngoài khung thành (trái)', tenEn='outside the goal (left)', an=True), 'ngoai2': vung(XT, -68, 60, 20, ten='ngoài khung thành (phải)', tenEn='outside the goal (right)', an=True)},
        'soDo': ['cameraDo', 'thoiGian'],
        'deBai': 'Robot là **thủ môn**, đứng trước khung thành vàng, mặt nhìn ra sân. Tiền đạo đối phương dẫn **quả bóng đỏ** chạy qua chạy lại suốt **18 giây**. Hãy cho thủ môn **trượt ngang theo bóng**, luôn đứng **ngay trước bóng**.\n\n'
                 'Bóng nằm lệch lúc đầu, và chỉ bắt đầu lăn khi thủ môn nhúc nhích. Mỗi lần bấm Chạy, đường bóng lại đổi.\n\n'
                 'Xe có **bánh mecanum** nên đi ngang được mà không quay thân. **Camera** ở mũi, khối "camera: vị trí ngang của màu đỏ" cho biết bóng ở đâu trong ảnh: **số âm** là bên trái, **0** là chính giữa, **số dương** là bên phải.\n\n'
                 '**Số đo**: khối chạy 4 bánh. Muốn trượt sang **phải** thì A và D quay lùi, B và C quay tới, cùng một tốc độ. Đổi dấu cả bốn thì trượt sang trái.',
        'nguyenLi': '**Lệch nhiều thì chạy nhanh, lệch ít thì chạy chậm.** Đúng giữa thì đứng yên. Cách lái mà tốc độ **tỉ lệ** với độ lệch gọi là **điều khiển tỉ lệ**. Độ lệch có dấu, nên nó cho biết cả chiều phải chạy.\n\n'
                    '**Phản hồi âm.** Xe trượt làm bóng trở về giữa ảnh, độ lệch giảm, tốc độ giảm theo. Kết quả quay lại làm **bớt** chính nguyên nhân sinh ra nó. Hệ số quá nhỏ thì đuổi không kịp, quá lớn thì xe lắc qua lắc lại.\n\n'
                    '**Vì sao xe trượt ngang được?** Con lăn trên bánh mecanum nghiêng 45°. Lực ở mỗi bánh vì thế chéo 45°, gồm một phần dọc và một phần ngang. Khi A, D lùi và B, C tới, bốn phần dọc **khử nhau**, bốn phần ngang **cộng lại**.\n\n'
                    '**Luôn có một chút trễ.** Bóng chạy đều thì thủ môn phải lệch một chút mới có tốc độ để chạy theo. Vì thế chấm điểm cho phép lệch vài xentimét.\n\n'
                    'Nói với học sinh: cầm chổi dựng đứng trên lòng bàn tay. Chổi nghiêng nhiều thì tay chạy nhanh, nghiêng ít thì nhích nhẹ.',
        'mucTieu': [{'loai': 'baoSatVat', 'vatThe': 2, 'saiSo': 14, 'phanTram': 70, 'quanh': 'quả bóng', 'quanhEn': 'the ball', 'moTa': 'Đứng trước bóng (lệch không quá 14 cm) ít nhất 70 % thời gian'}],
        'sao': [
            {'moTa': 'Theo được bóng ít nhất 70 % thời gian'},
            {'moTa': 'Theo sát hơn: lệch không quá 9 cm trong 85 % thời gian', 'dieuKien': [{'loai': 'baoSatVat', 'vatThe': 2, 'saiSo': 9, 'phanTram': 85, 'quanh': 'quả bóng', 'quanhEn': 'the ball', 'moTa': 'Theo sát bóng hơn'}]},
            {'moTa': 'Dùng camera, thân xe lệch không quá 12°, tối đa 10 khối', 'dieuKien': [can(['sra_camera_lech'], 'camera: vị trí ngang của màu', 'camera: sideways position'), {'loai': 'giuHuong', 'goc': 90, 'saiSo': 12}, khoi_toi_da(10)]},
        ],
        'goiY': ['Xem dòng "Màu đỏ trong ảnh" ở bảng số đo. Khi bóng ở bên trái, con số đó âm hay dương? Bóng lệch xa hơn thì con số đổi thế nào?',
                 {'noiDung': 'Bóng lăn suốt 18 giây, nên nhìn một lần là không đủ. Mỗi lần nhìn, robot phải tự trả lời: trượt về **bên nào** và trượt **nhanh hay chậm**. Con số của camera trả lời được cả hai câu không?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Xe trượt ngược hướng bóng? Kiểm tra dấu của tốc độ từng bánh khi bóng ở bên phải. Xe đuổi không kịp, hoặc lắc qua lắc lại? So tốc độ xe khi bóng lệch ít với khi bóng lệch nhiều, rồi thử đổi mức mạnh nhẹ đó.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Thủ môn mecanum có camera',
        'giaiThichXe': 'Bốn bánh mecanum cho xe trượt ngang mà không quay thân. Camera OV2640 ở giá mũi nhìn thẳng ra sân, tìm vùng màu đỏ trong ảnh.',
        'xe': {'banh': 'mecanum', 'sa': [{'gia': 'truoc', 'loai': 'camera', 'u': 0, 'goc': 0, 'cao': 9}], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#ca8a04'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp chụp một ảnh, đổi độ lệch của bóng thành lực, rồi ra lệnh cho bốn bánh trượt ngang. Lệch âm thì bốn bánh tự đổi chiều.',
        'sao': 3,
    })


# ---------- 6. OnStage: song vũ đúng nhịp ----------
def song_vu():
    san = 'rcj-san-khau'
    X, Y0, D = 34, -30, 40                              # làn của robot, chỗ đứng đầu, quãng tiến
    v = Ve(190, 150, (226, 228, 232))
    v.hop(0, 0, 166, 126, DEN)
    v.hop(0, 0, 162, 122, TRANG)
    for b, m in ((-1, (253, 224, 238)), (1, (221, 234, 254))):
        W.tron(v, b * X, Y0, 15, m)
        W.tron(v, b * X, Y0 + D, 15, m)
        v.hop(b * X, Y0 + D / 2, 4, D - 30, m)
    san_phang(san, 'Sân khấu song vũ', 'Sân khấu trắng viền đen. Hai làn múa song song, làn hồng của gấu trúc, làn xanh của robot. Hai vòng tròn trên mỗi làn cách nhau 40 cm. Sân 190 cm × 150 cm có tường.', v.im, 0.2)
    diem = []
    for i in range(3):
        diem += [[15 * i, -X, Y0, 360 * i], [15 * i + 5, -X, Y0 + D, 360 * i], [15 * i + 10, -X, Y0 + D, 360 * (i + 1)]]
    diem.append([45, -X, Y0, 1080])
    ct = [['lap', 3, [['nhayDen', 0.4], ['nghi', 0.4]]], ['datBien', 'nhịp', 0], ['dongHo0'],
          ['lap', 3, [['toc', 18], ['di', D], ['goi', 'chờ nhịp'], ['toc', 50], ['phai', 360], ['goi', 'chờ nhịp'], ['toc', 18], ['lui', D], ['goi', 'chờ nhịp']]],
          ['dinhNghia', 'chờ nhịp', [['tangBien', 'nhịp', 5], ['cho', ['>', ['dh'], BIEN('nhịp')]]]]]
    BAM = lambda s, p: {'loai': 'baoSatVat', 'vatThe': 0, 'saiSo': s, 'phanTram': p, 'quanh': 'gấu trúc', 'quanhEn': 'the panda', 'moTa': 'Ngang hàng gấu trúc'}
    luu(6, 'song-vu-dung-nhip', 'OnStage', san, {
        'tieuDe': 'Song vũ đúng nhịp', 'tieuDeEn': 'A duet in time', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': X, 'y': Y0, 'goc': 0},
        'vatThe': [dict(mo_hinh('Quaternius - Cute Monsters/Panda.glb', -X, Y0, 14, 8, 0, 'fixed', 'Walk'), tuSang=1, ten='gấu trúc', tenEn='panda')],
        'chuyenDong': [{'vatThe': 0, 'diem': diem}], 'chuyenDongTheoXe': True,
        'vung': {'cho': vung(X, Y0, 14, ten='vòng tròn dưới', tenEn='lower circle', an=True),
                 'ria1': vung(0, 68, 190, 14, ten='ngoài sân khấu', tenEn='off the stage', an=True), 'ria2': vung(0, -68, 190, 14, ten='ngoài sân khấu', tenEn='off the stage', an=True),
                 'ria3': vung(89, 0, 12, 150, ten='ngoài sân khấu', tenEn='off the stage', an=True), 'ria4': vung(0, 0, 8, 126, ten='làn của bạn diễn', tenEn="partner's lane", an=True)},
        'soDo': ['tien', 'thoiGian'],
        'deBai': 'Đêm diễn bắt đầu! Robot và **gấu trúc** múa đôi trên hai làn song song. Điệu múa có **3 câu nhạc**, mỗi câu ba động tác, mỗi động tác đúng **5 giây**:\n\n'
                 '- **Tiến** 40 cm.\n'
                 '- **Xoay phải** một vòng tại chỗ.\n'
                 '- **Lùi** 40 cm về chỗ cũ.\n\n'
                 'Mở màn, robot sáng đèn báo **ba nháy ngắn** để đếm 3, 2, 1. Gấu trúc nhìn robot: robot lăn bánh thì gấu trúc bắt đầu múa. Hai bạn phải luôn **ngang hàng** nhau. Đừng ra khỏi viền đen, đừng sang làn của bạn diễn.\n\n'
                 '**Số đo**: tốc độ **1 %** ứng với khoảng **0,58 cm/s**. Khối **đồng hồ** đếm giây từ lúc đặt lại.',
        'nguyenLi': '**Từ nhịp ra tốc độ.** Vận tốc trung bình là v = s ÷ t. Nhưng xe tăng tốc lúc đầu và chậm dần khi gần đích, nên muốn kịp nhịp thì phải đặt tốc độ nhỉnh hơn con số vừa tính.\n\n'
                    '**Sai số cộng dồn.** Mỗi động tác lệch 0,5 giây thì sau 9 động tác đã lệch **4,5 giây**, khán giả thấy rõ. Nhạc công không đếm riêng từng nốt mà nghe **nhịp chung**. Robot cũng vậy: xong động tác thì **chờ đồng hồ** tới đúng mốc rồi mới làm tiếp. Sai số bị xoá ở mỗi mốc.\n\n'
                    'Vì vậy robot phải làm nhanh hơn nhịp một chút rồi chờ. Làm chậm hơn nhịp thì không có gì để chờ.\n\n'
                    '**Đồng bộ ở khắp nơi.** Vệ tinh định vị, mạng điện thoại và nhà ga đều phải khớp đồng hồ. Vệ tinh lệch một phần triệu giây thì vị trí trên bản đồ lệch khoảng 300 m, vì ánh sáng đi 300 m trong thời gian đó.\n\n'
                    'Nói với học sinh: xếp hàng tập thể dục, bạn không nhìn chân người bên cạnh mà nghe tiếng hô. Lỡ chậm một nhịp thì tiếng hô sau kéo bạn về đúng hàng.',
        'mucTieu': [dict(BAM(12, 80), moTa='Ngang hàng gấu trúc (lệch không quá 12 cm) ít nhất 80 % thời gian')],
        'sao': [
            {'moTa': 'Múa gần đúng nhịp trong 45 giây'},
            {'moTa': 'Đúng nhịp: lệch không quá 6 cm trong 90 % thời gian, không ra khỏi làn', 'dieuKien': [BAM(6, 90), {'loai': 'khongVaoVung', 'vung': ['ria1', 'ria2', 'ria3', 'ria4']}]},
            {'moTa': 'Có ba nháy đèn mở màn, vòng lặp và đồng hồ, kết thúc ở vòng tròn dưới',
             'dieuKien': [{'loai': 'tinMorse', 'tin': 'S', 'moTa': 'Đúng ba nháy đèn ngắn'}, CAN_LAP, can(['sra_dong_ho'], 'đồng hồ', 'timer'), {'loai': 'dungTrongVung', 'vung': 'cho'}]},
        ],
        'goiY': ['Cả lớp vỗ tay theo nhịp trống. Bạn lỡ vỗ sớm một cái thì cái sau bạn làm gì để khớp lại? Robot nghe "tiếng trống" bằng gì?',
                 {'noiDung': 'Mỗi động tác có đúng 5 giây. Robot làm xong **sớm** thì phải đợi tới đâu? Làm xong **muộn** thì có đợi được không? Vậy nên chọn tốc độ nhanh hơn hay chậm hơn nhịp một chút?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Câu đầu khớp mà câu sau lệch dần? Các mốc nhịp phải tính từ lúc bắt đầu múa, không phải từ lúc xong động tác trước. Lệch ngay từ đầu? Xem đồng hồ bắt đầu đếm lúc nào: trước hay sau ba nháy đèn mở màn.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe vũ công',
        'giaiThichXe': 'Xe gọn có con quay để xoay đúng một vòng và đi thẳng. Đèn báo trên nắp dùng để đếm mở màn.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#db2777'}},
        'chuongTrinh': ct,
        'giaiThichCode': 'Ba nháy đèn mở màn, rồi đặt đồng hồ về 0. Sau mỗi động tác, khối "chờ nhịp" đợi đồng hồ tới mốc 5 giây kế tiếp, nên chậm hay nhanh một chút ở động tác này không lan sang động tác sau.',
        'sao': 3,
    })


if __name__ == '__main__':
    for lam in (hai_dau_xanh, tim_loi_ra, bia_nam_vong, kham_pha, thu_mon, song_vu):
        lam()
