# Sinh hai bài của Chặng 9, ý lấy từ hai thử thách của CMU Robotics Academy (vẽ bản đồ môi trường,
# kiểm tra cầu). Đề, sân và hình đều viết, vẽ mới:
#   1. Quét siêu âm vẽ bản đồ phòng: đổi góc và khoảng cách thành hình, tỉ lệ xích, bù độ lệch của cảm biến.
#   2. Tìm vết nứt cầu: đọc biểu đồ độ sáng, chọn ngưỡng tách vết nứt khỏi vệt bẩn và mặt cầu sẫm.
# Chạy: python3 scripts/san/tao-bai-quet-phong-nut-cau.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/bai-quet-phong-nut-cau.json.
import importlib.util, math, os, random

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k2 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k2)
k = k2.k
Ve, vung, hop, san_phang, luu_bai, goi_y = k.Ve, k.vung, k.hop, k.san_phang, k.luu_bai, k.goi_y
khoi_toi_da, CAN_LAP, SA_MUI, XE_GYRO = k.khoi_toi_da, k.CAN_LAP, k.SA_MUI, k.XE_GYRO
chu, tron, net = k2.chu, k2.tron, k2.net
CHANG = '11-nhiem-vu-tham-hiem/'


# ---------- 1. Quét siêu âm vẽ bản đồ phòng ----------
LECH = 14           # cm: từ tâm quay (chỗ cắm bút) tới mặt cảm biến siêu âm ở mũi


def quet_phong():
    san = 'phong-kin-tam-vach'
    v = Ve(260, 260, (225, 222, 214))
    v.luoi(20, (211, 207, 197))
    for r in (25, 50):
        for a in range(0, 360, 3):
            tron(v, r * math.sin(math.radians(a)), r * math.cos(math.radians(a)), 0.35, (165, 172, 184))
    san_phang(san, 'Căn phòng kín tám vách', 'Sàn 260 cm × 260 cm có tường, tám vách do bài dựng. Hai vòng chấm có bán kính 25 cm và 50 cm. Gốc tọa độ (0, 0) ở giữa sàn.', v.im, 0.2)

    def ban(d):         # d: khoảng cách từ tâm quay tới tám vách, bắt đầu từ phía trên, theo chiều kim đồng hồ
        vt, tia = [], []
        for i, c in enumerate(d):
            a = math.radians(45 * i)
            vt.append(hop(round((c + 2) * math.sin(a), 2), round((c + 2) * math.cos(a), 2), round(0.92 * c, 1), 4, 14,
                          ['#8D7B68', '#A08E7A'][i % 2], rotationMode='degrees', rotation=[0, 45 * i, 0]))
            tia.append([[0, 0], [round(c / 2 * math.sin(a), 2), round(c / 2 * math.cos(a), 2)]])
        return {'vatThe': vt, 'hinhMau': {'banDo': {'net': tia, 'an': True}}}
    # Vách gần và vách xa chênh nhau nhiều, để vẽ tám tia dài bằng nhau (không đo) thì không đạt
    bt = [ban([104, 54, 46, 100, 96, 48, 52, 106]),
          ban([48, 102, 106, 50, 46, 98, 54, 100]),
          ban([98, 46, 52, 104, 108, 56, 100, 48]),
          ban([106, 100, 50, 46, 102, 96, 48, 54])]
    luu_bai(CHANG + '67-quet-sieu-am-ve-ban-do-phong', san, {
        'tieuDe': 'Quét siêu âm vẽ bản đồ phòng', 'tieuDeEn': 'Map a room with ultrasound', 'thuTu': 670,
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'hinhMau': bt[0]['hinhMau'], 'bienThe': bt,
        'deBai': 'Robot bị thả vào giữa một **căn phòng kín** không có ánh sáng. Phòng có **tám vách**, mỗi vách cách robot một khoảng khác nhau, và phòng đổi hình dạng mỗi lần bấm Chạy. Camera không dùng được, chỉ còn mắt **siêu âm** ở mũi và **bút vẽ** ở tâm robot.\n\n'
                 'Hãy vẽ **bản đồ** căn phòng ngay trên sàn. Cứ mỗi **45°**, robot đo khoảng cách tới vách rồi vẽ một **tia** từ tâm về phía vách đó, theo **tỉ lệ 1 : 2** (vách cách 80 cm thì tia dài 40 cm). Vẽ xong tám tia, nối tám đầu tia trong đầu, bạn sẽ thấy căn phòng thu nhỏ.\n\n'
                 'Chú ý: tia bắt đầu từ **tâm robot**, còn mắt siêu âm nằm ở mũi, **phía trước tâm %d cm**.' % LECH,
        'nguyenLi': 'Mỗi lần đo cho hai con số: **góc** đang nhìn và **khoảng cách** tới vách. Hai số đó xác định đúng một điểm trên mặt phẳng, gọi là **tọa độ cực**. Tọa độ (x, y) quen thuộc cũng cần hai số, chỉ khác cách đo.\n\n'
                    'Siêu âm đo khoảng cách bằng tiếng vọng: d = v·t : 2, với v khoảng 343 m/s. Chia 2 vì âm thanh phải đi **tới vách rồi quay về**. Vách phải đối diện với cảm biến thì tiếng vọng mới dội thẳng về, nên phòng này có các vách vuông góc với hướng nhìn.\n\n'
                    'Cảm biến đo từ **mặt của nó**, không phải từ tâm robot. Khoảng cách thật từ tâm là số đo **cộng %d cm**. Quên cộng thì mọi tia đều ngắn đi cùng một đoạn, bản đồ bị bóp vào tâm và **méo**: vách gần bị sai theo tỉ lệ nhiều hơn vách xa. Sai số lặp lại giống nhau như vậy gọi là **sai số hệ thống**, đo thêm nhiều lần cũng không hết, chỉ sửa được bằng cách cộng bù.\n\n'
                    'Robot hút bụi và xe tự lái cũng quét như vậy bằng tia laze (**lidar**), hàng nghìn tia mỗi giây thay vì tám tia.\n\n'
                    'Nói với học sinh: bạn bịt mắt đứng giữa phòng, đưa cây gậy ra chạm tường, xoay một chút rồi chạm tiếp. Mỗi lần chạm, bạn chấm một điểm lên giấy. Đủ nhiều điểm thì tờ giấy hiện ra hình căn phòng.' % LECH,
        'mucTieu': [{'loai': 'veGiongMau', 'mau': 'banDo', 'saiSo': 4, 'phu': 88, 'chinhXac': 92, 'moTa': 'Vẽ đủ tám tia, đúng hướng và gần đúng độ dài'}],
        'sao': [
            {'moTa': 'Vẽ được bản đồ tám tia'},
            {'moTa': 'Bản đồ không méo: tia tính từ tâm robot, không chạm vách',
             'dieuKien': [{'loai': 'veGiongMau', 'mau': 'banDo', 'saiSo': 1.5, 'phu': 95, 'chinhXac': 95, 'moTa': 'Các tia lệch không quá 1,5 cm'}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Có vòng lặp, tối đa 6 khối lệnh', 'dieuKien': [CAN_LAP, khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Làm một tia trước: đo, vẽ ra, rồi quay về tâm. Lúc quay về, robot đang ở chỗ khác nên số đo đã đổi. Làm sao nhớ được độ dài của tia?',
                      'Đặt biến **d** trước khi đi, rồi "đi tới d" và "lùi d" dùng chung số đó. Đủ một vòng 360° thì cần mấy lần quay 45°?',
                      'Lời giải 6 khối: hạ bút; **lặp lại 8 lần** { đặt **d** = (khoảng cách + %d) : 2; đi tới **d**; đi lùi **d**; quay phải 45 }.' % LECH),
        'thoiGianToiDa': 180,
    }, {
        'tenXe': 'Xe quét: siêu âm mũi và bút vẽ',
        'giaiThichXe': 'Mắt siêu âm trên giá phía mũi nhìn thẳng ra trước. Bút vẽ cắm ngay dưới tâm quay, nên khi xe quay tại chỗ ngòi bút đứng yên và tám tia cùng xuất phát từ một điểm. Con quay trên nắp giúp quay đúng 45°.',
        'xe': {'but': True, 'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#00695c'}},
        'chuongTrinh': [['but'], ['lap', 8, [['datBien', 'd', ['/', ['+', ['kc'], LECH], 2]], ['di', ['bien', 'd']], ['lui', ['bien', 'd']], ['phai', 45]]]],
        'giaiThichCode': 'Ở mỗi hướng, xe đo khoảng cách, cộng %d cm để tính từ tâm xe, chia 2 theo tỉ lệ bản đồ rồi cất vào biến d. Đi tới d và lùi d vẽ xong một tia và về lại tâm. Tám lần quay 45° là đủ một vòng.' % LECH,
        'sao': 3,
    })


# ---------- 2. Tìm vết nứt cầu ----------
CAU = [(-66, '#C9CCD1', (201, 204, 209)), (0, '#A97B50', (169, 123, 80)), (66, '#5A5F68', (90, 95, 104))]     # tâm y, màu mặt cầu: bê tông, gỗ, nhựa đường
DAI_CAU = 52


def nut_cau():
    san = 'ba-cay-cau'
    v = Ve(120, 260, (128, 164, 96))
    ngau = random.Random(68)
    for y, _, mau in CAU:
        v.hop(0, y, 120, DAI_CAU, (86, 156, 198))
        for i in range(16):
            x, yy = ngau.uniform(-56, 52), y + ngau.uniform(-23, 23)
            v.d.arc([*v.p(x, yy + 1.5), *v.p(x + 7, yy - 1.5)], 200, 340, fill=(140, 194, 224), width=3)
    v.hop(0, 0, 32, 260, (196, 190, 176))
    for y, _, mau in CAU:
        v.hop(0, y, 32, DAI_CAU, mau)
    for y in range(-24, 27, 6):         # khe ván của cầu gỗ, chỉ vẽ ở hai mép để cảm biến giữa xe không gặp
        for s in (-1, 1):
            v.hop(s * 13, y, 6, 0.7, (128, 90, 56))
    san_phang(san, 'Ba cây cầu', 'Đường thẳng qua ba cây cầu: bê tông sáng, gỗ nâu, nhựa đường sẫm. Sân 120 cm × 260 cm có tường. Gốc tọa độ (0, 0) ở giữa cầu gỗ.', v.im, 0.2)
    lan_can = []
    for i, (y, _, _) in enumerate(CAU):
        for s in (-1, 1):
            lan_can.append(hop(s * 18, y, 2, DAI_CAU, 5, ['#ECEFF1', '#6D4C41', '#D32F2F'][i]))
            lan_can += [hop(s * 18, y + t, 3, 3, 8, ['#B0BEC5', '#4E342E', '#8E1B1B'][i]) for t in (-DAI_CAU / 2, 0, DAI_CAU / 2)]

    def nut(y, hat):        # vết nứt đen ngoằn ngoèo, rộng 4,4 cm để máy yếu (ít khung hình, đọc cảm biến thưa) vẫn không lướt qua
        r = random.Random(hat)
        ds, x, yy, len_ = [], -11.0, y + 1.0, False
        while x < 10:
            dx = r.uniform(3, 4.5)
            yn = y + (r.uniform(0.3, 1) if len_ else -r.uniform(0.3, 1))
            goc = math.degrees(math.atan2(yn - yy, dx))
            ds.append(hop(round(x + dx / 2, 2), round((yy + yn) / 2, 2), round(math.hypot(dx, yn - yy) + 1.6, 2), 4.4, 0.1, '#0B0B0B', False,
                          rotationMode='degrees', rotation=[0, round(-goc, 1), 0], castShadows=False, receiveShadows=False))
            x, yy, len_ = x + dx, yn, not len_
        return ds

    def ban(nuts, ban_):    # nuts: y của năm vết nứt; ban_: (y, màu) của các vệt nước, rêu
        vt = []
        for i, y in enumerate(nuts):
            vt += nut(y, int(y * 7 + i))
        for y, m in ban_:
            vt.append(k2.tam(0, y, 14, 6, m))
        return {'vatThe': vt, 'vung': {'nut%d' % (i + 1): {'x': 0, 'y': y} for i, y in enumerate(nuts)}}
    REU, NUOC = '#66734E', '#54371C'
    bt = [ban([-78, -8, 10, 56, 78], [(-60, REU), (0, NUOC)]),
          ban([-82, -66, -50, 16, 60], [(-74, REU), (-4, NUOC)]),
          ban([-54, -16, 2, 18, 74], [(-72, REU), (10, NUOC)]),
          ban([-62, 12, 50, 66, 82], [(-80, REU), (-10, NUOC)])]
    luu_bai(CHANG + '68-tim-vet-nut-cau', san, {
        'tieuDe': 'Tìm vết nứt trên ba cây cầu', 'tieuDeEn': 'Find the cracks in three bridges', 'thuTu': 680,
        'soDo': ['doSangGiua'], 'nguong': 50,
        'viTriBatDau': {'x': 0, 'y': -112, 'goc': 0},
        'vatThe': lan_can, 'bienThe': bt, 'ketThucKhiVao': 'traiXe',
        'vung': dict({'nut%d' % (i + 1): vung(0, y, 24, 11, ten='vết nứt số %d' % (i + 1), tenEn='crack %d' % (i + 1), an=True) for i, y in enumerate([-78, -8, 10, 56, 78])},
                     traiXe=vung(0, 112, 30, 16, ten='trạm kĩ thuật (ô xanh)', tenEn='service station (green)', mau='xanh')),
        'deBai': 'Sau trận lũ, robot đi kiểm tra **ba cây cầu** nối tiếp nhau: cầu **bê tông** sáng, cầu **gỗ** nâu và cầu **nhựa đường** sẫm. Trên các cầu có những **vết nứt đen**. Gặp vết nứt nào, robot phải **dừng ngay trên đó 2 giây** để bơm keo, rồi đi tiếp tới **trạm kĩ thuật** (ô xanh).\n\n'
                 'Mặt cầu còn có vệt rêu và vệt nước. Chúng cũng sẫm màu nhưng **không phải vết nứt**, đừng phí keo và thời gian. Mỗi lần bấm Chạy, vết nứt nằm ở chỗ khác.\n\n'
                 '**Làm theo hai bước.** Bước 1: cho robot chạy thẳng qua cả ba cầu và xem **biểu đồ độ sáng**. Mỗi loại mặt cầu, vệt bẩn, vết nứt cho độ sáng bao nhiêu? Bước 2: chọn một **ngưỡng** rồi viết chương trình bơm keo. Đường đỏ 50 trên biểu đồ chỉ là ví dụ, chưa chắc dùng được.\n\n'
                 'Nhìn biểu đồ, bạn thấy cầu nào hỏng nặng nhất?',
        'nguyenLi': 'Mắt dò line chiếu tia hồng ngoại xuống mặt cầu và đo phần **phản xạ** trở lại. Mặt sáng phản xạ nhiều, mặt sẫm **hấp thụ** nhiều. Ở vết nứt, ánh sáng gần như không quay về, nên biểu đồ có một **hố sâu và hẹp**.\n\n'
                    'Trên biểu đồ có ba kiểu thay đổi: **bậc thang** rộng khi sang cầu khác, **lõm nông** ở vệt bẩn, **hố sâu hẹp** ở vết nứt. Cầu bê tông cho độ sáng khoảng 76, cầu gỗ khoảng 62, cầu nhựa đường chỉ khoảng 39, còn vết nứt xuống khoảng 10. Ngưỡng 50 hợp với hai cầu đầu nhưng hỏng ở cầu thứ ba, vì cả mặt cầu nhựa đường đã dưới 50. Ngưỡng an toàn nằm giữa **10 và 39**, khoảng **25**.\n\n'
                    'Người kĩ sư gọi việc này là tách **tín hiệu** khỏi **nhiễu**. Ngưỡng quá cao thì **báo nhầm**: dừng ở chỗ cầu còn tốt. Ngưỡng quá thấp thì **bỏ sót**: vết nứt thật bị lướt qua. Với cây cầu, bỏ sót nguy hiểm hơn báo nhầm.\n\n'
                    'Tốc độ cũng quan trọng. Cảm biến đọc từng lần cách nhau một chút, xe chạy quá nhanh thì vết nứt hẹp có thể lọt vào giữa hai lần đọc.\n\n'
                    'Nói với học sinh: bác sĩ xem điện tâm đồ không đo một con số, mà nhìn cả đường biểu diễn để tìm chỗ khác thường. Bạn cũng đang "khám bệnh" cho cây cầu như vậy.',
        'mucTieu': [{'loai': 'dungLaiTrongCacVung', 'vung': ['nut%d' % i for i in range(1, 6)], 'giay': 1.5, 'moTa': 'Dừng bơm keo ở đủ mọi vết nứt'},
                    {'loai': 'denVung', 'vung': 'traiXe', 'moTa': 'Tới trạm kĩ thuật'}],
        'sao': [
            {'moTa': 'Bơm keo đủ các vết nứt và tới trạm'},
            {'moTa': 'Không báo nhầm: xong trong 36 giây, không chạm lan can', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 36}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 6 khối lệnh', 'dieuKien': [khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Chạy thử một khối **chạy tới mãi** và nhìn biểu đồ. Đáy các hố sâu nhất là bao nhiêu? Mặt cầu sẫm nhất là bao nhiêu?',
                      'Ngưỡng phải nằm **dưới** mặt cầu nhựa đường và **trên** vết nứt. Dừng bơm keo xong, xe vẫn đang ở trên vết nứt: phải đi thêm vài xentimét rồi mới tìm tiếp, nếu không sẽ bơm lại đúng chỗ đó.',
                      'Lời giải 6 khối: **lặp mãi** { chạy tới mãi; **đợi đến khi** độ sáng < 25; dừng; đợi 2 giây; đi tới 7 cm }.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe soi mặt cầu',
        'giaiThichXe': 'Một mắt dò line dưới gầm, giữa hai bánh, nên khi mắt thấy vết nứt thì tâm xe đang ở ngay trên vết nứt. Con quay trên nắp giúp xe đi thẳng giữa hai lan can.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'doLine', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#f9a825'}},
        'chuongTrinh': [['lapMai', [['chay'], ['cho', ['<', ['sang', 'GIUA'], 25]], ['dung'], ['nghi', 2], ['di', 7]]]],
        'giaiThichCode': 'Xe chạy tới khi độ sáng xuống dưới ngưỡng, dừng 2 giây để bơm keo, đi thêm 7 cm cho ra khỏi vết nứt rồi tìm tiếp. Vòng lặp mãi tự kết thúc khi xe vào trạm kĩ thuật, nên không cần biết trước có mấy vết nứt.',
        'sao': 3,
    })


if __name__ == '__main__':
    quet_phong()
    nut_cau()
