# Sinh 4 bài Chặng 9 lấy ý tưởng từ các challenge của CMU Robotics Academy (đề, sân, số đo và luật chấm tự viết):
#   xe thang nghe nút bấm (Touch to Move), robot nhờ người giúp (CoBot Assist),
#   xe dọn đường (Clearing the Road), vòng qua miệng núi lửa (Turn Around the Craters).
# Chạy: python3 scripts/san/tao-4-bai-cmu.py   (cần Pillow)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/4-bai-cmu.json.
import importlib.util, math, os, random

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k)
Ve, vung, hop, san_phang, luu_bai, goi_y, tam, tron, net = k.Ve, k.vung, k.hop, k.san_phang, k.luu_bai, k.goi_y, k.tam, k.tron, k.net
khoi_toi_da, CAN_LAP, SA_MUI, XE_GYRO = k.khoi_toi_da, k.CAN_LAP, k.SA_MUI, k.XE_GYRO
CHANG = '11-nhiem-vu-tham-hiem/'
CAN_NUT = {'loai': 'dungKhoi', 'khoi': 'sra_nut_bam', 'tenKhoi': 'nút trên xe đang được bấm?'}
CAN_KHOI_RIENG = {'loai': 'dungKhoi', 'khoi': ['procedures_callnoreturn'], 'tenKhoi': 'khối tự tạo'}


# ---------- 1. Mỗi lần bấm một việc: xe thang ----------
def xe_thang():
    san = 'pho-den-duong'
    v = Ve(120, 240, (139, 172, 120))
    v.hop(0, 0, 56, 240, (120, 126, 135))
    v.hop(-26, 0, 1.5, 240, (238, 238, 238))
    v.hop(26, 0, 1.5, 240, (238, 238, 238))
    san_phang(san, 'Phố đèn đường', 'Đoạn phố thẳng rộng 56 cm, sân 120 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    def ban(y):
        return {'vatThe': [tam(0, y, 40, 24, '#FDE68A'), hop(40, y, 4, 4, 34, '#475569'), hop(31, y, 22, 4, 3, '#475569', z0=34), hop(22, y, 9, 7, 2, '#FACC15', z0=32)],
                'vung': {'den': vung(0, y, 40, 24)}}
    cho = [['cho', ['khong', ['nut']]], ['cho', ['nut']]]
    luu_bai(CHANG + '07-xe-thang-nghe-nut-bam', san, {
        'tieuDe': 'Xe thang nghe nút bấm', 'tieuDeEn': 'The ladder truck that listens to a button', 'thuTu': 2,
        'cheDo': 'nang-cao', 'nutBam': True,
        'viTriBatDau': {'x': 0, 'y': -90, 'goc': 0},
        'vung': {'den': vung(0, 20, 40, 24, ten='ô sáng dưới đèn', tenEn='bright patch under the lamp', mau='vang', an=True)},
        'bienThe': [ban(y) for y in (-10, 25, 60)],
        'deBai': 'Xe thang đi lau bóng đèn đường. Người thợ đi bên cạnh và ra lệnh bằng **nút trên xe**. Mỗi lần bấm, xe làm **đúng một việc**, theo thứ tự:\n\n'
                 '1. nâng thang (cánh tay ở cổng C) lên **60 độ**\n2. chạy tới\n3. dừng lại\n4. hạ thang về **0 độ**\n\n'
                 'Bấm Chạy rồi tự tay bấm nút tròn hiện trên sân (hoặc bấm thẳng vào xe). Mỗi lượt cột đèn ở một chỗ khác, nên **bạn** phải nhìn và bấm đúng lúc để xe dừng trong **ô sáng vàng** dưới đèn.',
        'nguyenLi': 'Nút bấm là cảm biến **số**: chỉ có hai trạng thái, đang bấm hoặc không. Ngón tay bạn chạm nút khoảng 0,1 đến 0,3 giây, còn chương trình hỏi nút mấy chục lần mỗi giây. Nếu chỉ "chờ đến khi nút được bấm" rồi làm việc tiếp theo, chương trình có thể thấy **cùng một lần bấm** hai lần và nhảy qua một việc. Vì vậy phải chờ nút **thả ra** trước, rồi mới chờ bấm. Lúc chuyển từ thả sang bấm gọi là **sườn lên** của tín hiệu.\n\n'
                    'Xe cũng không dừng ngay lúc bạn thấy ô vàng. Mắt nhìn, não quyết định, tay bấm mất khoảng **0,2 đến 0,3 giây** (thời gian phản xạ), trong lúc đó xe vẫn chạy thêm quãng đường s = v · t. Sau đó xe còn trượt thêm chút nữa khi phanh. Đây là lí do người lái ô tô phải giữ khoảng cách.\n\n'
                    'Nói với học sinh: trò "đèn xanh đèn đỏ". Nghe hô "dừng", bạn vẫn bước thêm nửa bước. Chạy càng nhanh, nửa bước ấy càng dài.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'den', 'moTa': 'Dừng trong ô sáng dưới đèn'}, CAN_NUT],
        'sao': [
            {'moTa': 'Dừng dưới đèn bằng nút bấm'},
            {'moTa': 'Mỗi lần bấm đúng một việc', 'dieuKien': [{'loai': 'moiLanBamMotViec', 'viec': ['nangTay', 'chay', 'dung', 'haTay']}]},
            {'moTa': 'Gom việc "đợi bấm" thành khối tự tạo, tối đa 12 khối', 'dieuKien': [CAN_KHOI_RIENG, khoi_toi_da(12)]},
        ],
        'goiY': goi_y('Có bốn việc và bốn lần đợi. Trước mỗi việc, xe phải đợi điều gì xảy ra?',
                      'Xe làm liền hai việc sau một lần bấm? Vì ngón tay chưa kịp nhấc ra. Đợi "**không phải** nút đang được bấm" trước, rồi mới đợi "nút đang được bấm".',
                      'Tạo khối riêng **đợi bấm**: { chờ đến khi không phải (nút được bấm), chờ đến khi (nút được bấm) }. Chương trình: đợi bấm, động cơ C tới 60°, đợi bấm, chạy tới mãi, đợi bấm, dừng, đợi bấm, động cơ C tới 0°.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe thang', 'giaiThichXe': 'Cánh tay một đốt làm thang, motor ở cổng C. Con quay giữ cho xe chạy thẳng. Nút bấm có sẵn trên bộ điều khiển.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'tay', 'doan': 1, 'dau': None}, 'son': {'khung': '#f9a825'}},
        'chuongTrinh': [['goi', 'đợi bấm'], ['dongCoToi', 'C', 50, 60], ['goi', 'đợi bấm'], ['chay'], ['goi', 'đợi bấm'], ['dung'], ['goi', 'đợi bấm'], ['dongCoToi', 'C', 50, 0],
                        ['dinhNghia', 'đợi bấm', cho]],
        'giaiThichCode': 'Khối "đợi bấm" chờ nút thả ra rồi mới chờ bấm, nên mỗi lần bấm chỉ được tính một lần. Bốn việc xen giữa bốn lần đợi.',
        'bamNut': [{'dungYen': 1}, {'dungYen': 1.5}, {'vung': 'den'}, {'dungYen': 1}],
        'sao': 3,
    })


# ---------- 2. Robot nhờ người giúp ----------
def nho_nguoi():
    san = 'hanh-lang-benh-vien'
    v = Ve(120, 240, (226, 232, 240))
    v.luoi(20, (212, 220, 230))
    for x in (-32, 32):
        v.hop(x, 0, 4, 240, (125, 175, 165))
    san_phang(san, 'Hành lang bệnh viện', 'Hành lang rộng 60 cm, sân 120 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    MAU = ['#F97316', '#A16207', '#DB2777']

    def ban(*ys):
        return {'vatThe': [tam(0, 92, 56, 24, '#1D4ED8')] + [hop(0, y, 34, 8, 13, MAU[i], castShadows=False) for i, y in enumerate(ys)],
                'nguoiGiup': list(range(1, len(ys) + 1))}
    luu_bai(CHANG + '08-robot-nho-nguoi-giup', san, {
        'tieuDe': 'Robot nhờ người giúp', 'tieuDeEn': 'The robot that asks for help', 'thuTu': 8,
        'nutBam': True, 'soDo': ['khoangCach', 'mauGiua'], 'hienTiaDo': True,
        'viTriBatDau': {'x': 0, 'y': -98, 'goc': 0},
        # rộng hơn tấm thảm về phía dưới: mắt màu thấy thảm khi trục bánh còn cách mép thảm vài cm
        'vung': {'phong': vung(0, 87, 56, 34, ten='tấm thảm xanh dương', tenEn='blue mat', an=True)},
        'bienThe': [ban(-40, 25), ban(-10, 50), ban(-50, -5, 45), ban(10)],
        'deBai': 'Robot mang thuốc dọc hành lang bệnh viện tới **tấm thảm xanh dương** trước phòng bệnh. Trên đường có những thùng hàng ai đó để quên, **mỗi lượt một số lượng và vị trí khác**. Robot không đẩy nổi, cũng không có chỗ để lách.\n\n'
                 'Nhưng quanh đó có người sẵn lòng giúp. Hãy viết chương trình: thấy thùng trước mặt thì **dừng lại và đợi**. Người đó dời thùng đi rồi **bấm nút trên xe** để báo "xong rồi, đi tiếp nhé".\n\n'
                 'Khi chạy, **bạn** là người giúp: xe đứng yên trước thùng thì bấm nút tròn trên sân. Xe còn đang chạy thì người ta không dám lại gần.',
        'nguyenLi': 'Mắt siêu âm phát tiếng kêu 40 000 Hz (tai người không nghe được) rồi đo thời gian tiếng vang dội về. Âm đi rồi về nên khoảng cách d = v · t / 2, với v khoảng 340 m/s. Thùng cách 17 cm thì tiếng vang về sau đúng **một phần nghìn giây**.\n\n'
                    'Phải đặt ngưỡng dừng lớn hơn quãng phanh. Xe có **quán tính**: lệnh dừng phát ra rồi, xe vẫn trượt thêm vài xentimét. Ngưỡng 15 cm chừa đủ chỗ cho việc đó và cho tay người thò vào.\n\n'
                    'Robot loại này gọi là **cobot**, robot làm việc cạnh người. Mỗi bên làm phần mình giỏi: robot đi mãi không mệt, người nhìn ra vật lạ và nhấc được đồ. Nút bấm là lời nói chung giữa hai bên: robot không đoán, nó đợi người xác nhận.\n\n'
                    'Nói với học sinh: bạn bưng chồng sách cao tới cửa đóng. Bạn không húc vào cửa. Bạn đứng lại, đợi người mở cửa nói "đi đi", rồi mới bước tiếp.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'phong', 'moTa': 'Dừng trên tấm thảm xanh dương'}, {'loai': 'nguoiGiupDoiHet'}],
        'sao': [
            {'moTa': 'Mang thuốc tới tấm thảm xanh dương'},
            {'moTa': 'Không đụng vào thùng nào', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Đợi nút bấm trong vòng "lặp lại đến khi", tối đa 8 khối', 'dieuKien': [CAN_NUT, {'loai': 'dungKhoi', 'khoi': 'controls_whileUntil', 'tenKhoi': 'lặp lại đến khi'}, khoi_toi_da(8)]},
        ],
        'goiY': goi_y('Bạn không biết trước có mấy thùng. Vậy nên lặp một số lần cố định, hay lặp đến khi thấy điều gì?',
                      'Trong vòng lặp chỉ có một câu hỏi: trước mặt có gì gần hơn 15 cm không? Có thì dừng và đợi bấm nút. Không thì chạy tới.',
                      '**Lặp lại đến khi** (thấy màu xanh dương) { **nếu** khoảng cách < 15 thì { dừng, chờ đến khi nút được bấm } **không thì** { chạy tới mãi } }, rồi dừng.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe mang thuốc', 'giaiThichXe': 'Siêu âm ở mũi để thấy thùng, cảm biến màu dưới gầm để thấy tấm thảm xanh dương, con quay giữ hướng.',
        'xe': {'sa': [{'gia': 'truoc', 'loai': 'sieuAm', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 4}], 'tren': [XE_GYRO], 'son': {'khung': '#00897b'}},
        'chuongTrinh': [['lapDen', ['mau', 'GIUA', 'BLUE'], [['neu', ['<', ['kc'], 15], [['dung'], ['cho', ['nut']]], [['chay']]]]], ['dung']],
        'giaiThichCode': 'Vòng lặp hỏi liên tục: đã tới thảm xanh chưa, trước mặt có vật gì gần không. Có thì dừng và đợi người bấm nút, không thì chạy tiếp.',
        'bamNut': [{'dungYen': 1, 'lapLai': True}],
        'sao': 3,
    })


# ---------- 3. Xe dọn đường ----------
def don_duong():
    san = 'duong-sau-bao'
    v = Ve(200, 240, (196, 184, 150))
    v.hop(68, 0, 64, 240, (168, 205, 150))
    v.hop(-68, 0, 64, 240, (160, 196, 222))
    v.hop(0, 0, 44, 240, (128, 134, 143))
    for y in range(-110, 120, 20):
        v.hop(0, y, 1.6, 9, (238, 238, 238))
    san_phang(san, 'Con đường sau bão', 'Đường rộng 44 cm chạy dọc giữa sân 200 cm × 240 cm có tường. Bên phải là vườn rau, bên trái là bến cá. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    Y = [-40, 10, 60]
    LA, LAM = '#16A34A', '#2563EB'
    VAT = {'mass': 80, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.6}

    def ban(ma):
        return {'vatThe': [hop(0, y, 8, 8, 8, LA if c == 'X' else LAM, VAT) for y, c in zip(Y, ma)],
                'vung': {'cho%d' % (i + 1): vung(51 if c == 'X' else -51, y, 54, 40) for i, (y, c) in enumerate(zip(Y, ma))}}
    ten = [('chỗ của thùng thứ %s' % s, 'place of box %d' % (i + 1)) for i, s in enumerate(('nhất', 'hai', 'ba'))]
    vg = {'cho%d' % (i + 1): vung(51, Y[i], 54, 40, ten=ten[i][0], tenEn=ten[i][1], an=True) for i in range(3)}
    vg['cuoi'] = vung(0, 100, 40, 26, ten='cuối đường', tenEn='end of the road', mau='xanh')

    def day(re, ve):
        return [[re, 90], ['di', 25], [ve, 90], ['di', 22], [ve, 90], ['di', 45], ['lui', 20], [re, 90]]
    luu_bai(CHANG + '09-xe-don-duong', san, {
        'tieuDe': 'Xe dọn đường sau bão', 'tieuDeEn': 'Clearing the road after the storm', 'thuTu': 15,
        'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': -90, 'goc': 0},
        'vung': vg,
        'bienThe': [ban(m) for m in ('XLX', 'LXL', 'XXL', 'LLX', 'XLL')],
        'deBai': 'Bão thổi **ba chiếc thùng** ra giữa đường, cách nhau **50 cm**. Chiếc đầu tiên cách xe **50 cm**. Vị trí thì biết trước, nhưng **màu thì mỗi lượt một khác**.\n\n'
                 '- Thùng **xanh lá** là của vườn rau: đẩy sang bên **phải**.\n- Thùng **xanh dương** là của bến cá: đẩy sang bên **trái**.\n\n'
                 'Dọn sạch đường, trả đủ ba thùng về đúng bên rồi dừng ở **ô xanh cuối đường**. Mặt đường rộng 44 cm, thùng phải ra hẳn ngoài mặt đường.',
        'nguyenLi': 'Cảm biến màu chiếu ánh sáng trắng vào thùng rồi đo phần đỏ, lục, lam dội lại. Sơn xanh lá **hấp thụ** phần đỏ và lam, chỉ hắt lại nhiều phần lục. Cảm biến không "thấy màu" như ta, nó so ba con số và chọn số lớn nhất. Ở xa, ánh sáng dội về yếu dần nên phải tới gần khoảng 2 đến 4 cm mới đọc chắc.\n\n'
                    'Muốn thùng sang phải thì lực đẩy phải hướng sang phải, nên xe phải **vòng sang bên trái** thùng rồi mới đẩy. Xe đẩy đúng giữa thùng thì thùng trượt thẳng. Đẩy lệch về một bên thì có thêm **mô-men lực**, thùng vừa trượt vừa xoay. Thùng dừng ngay khi thôi đẩy vì **ma sát trượt** tiêu hết động năng.\n\n'
                    'Hai trường hợp là **ảnh gương** của nhau qua trục đường: đổi mọi chữ trái thành phải là xong.\n\n'
                    'Nói với học sinh: muốn đẩy cái tủ sang phải, bạn phải đứng bên trái tủ. Bạn nhìn nhãn dán trên tủ trước, rồi mới chọn đứng bên nào.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': i, 'vung': 'cho%d' % (i + 1), 'moTa': 'Thùng thứ %s về đúng bên' % s} for i, s in enumerate(('nhất', 'hai', 'ba'))]
                   + [{'loai': 'dungTrongVung', 'vung': 'cuoi', 'moTa': 'Dừng ở cuối đường'}],
        'sao': [
            {'moTa': 'Ba thùng về đúng bên, xe tới cuối đường'},
            {'moTa': 'Không đụng tường, xong trong 100 giây', 'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': 100}]},
            {'moTa': 'Dùng vòng lặp và khối nếu, tối đa 21 khối', 'dieuKien': [CAN_LAP, {'loai': 'dungKhoi', 'khoi': 'controls_if', 'tenKhoi': 'nếu … thì'}, khoi_toi_da(21)]},
        ],
        'goiY': goi_y('Làm với một thùng trước. Xe phải đứng ở phía nào của thùng để đẩy nó sang phải?',
                      'Từ chỗ xuất phát đi **28 cm** là mũi xe sát thùng, đọc được màu. Dọn xong hãy đưa xe về **đúng chỗ thùng vừa đứng**, mặt nhìn lên trên. Khi đó thùng kế tiếp lại cách đúng 50 cm.',
                      'Trong vòng **lặp 3 lần**: đi tới 28, **nếu** thấy xanh lá thì { trái 90, tới 25, phải 90, tới 22, phải 90, tới 45, lùi 20, trái 90 } **không thì** làm y như vậy nhưng đổi trái với phải. Sau vòng lặp đi tới 40.'),
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe dọn đường', 'giaiThichXe': 'Cảm biến màu nhìn ra trước mũi để đọc màu thùng, con quay để quay đúng 90°.',
        'xe': {'sa': [dict(SA_MUI, loai='mauXa')], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#ef6c00'}},
        'chuongTrinh': [['lap', 3, [['di', 28], ['neu', ['mau', 'GIUA', 'GREEN'], day('trai', 'phai'), day('phai', 'trai')]]], ['di', 40]],
        'giaiThichCode': 'Mỗi vòng lặp dọn một thùng: tới sát, đọc màu, vòng sang phía đối diện rồi đẩy ngang. Lùi 20 cm là về giữa đường, đúng chỗ thùng vừa đứng, nên vòng sau lặp lại y hệt.',
        'sao': 3,
    })


# ---------- 4. Vòng qua miệng núi lửa ----------
def nui_lua():
    san = 'cao-nguyen-nui-lua'
    v = Ve(200, 240, (176, 112, 78))
    rnd = random.Random(4)
    for _ in range(260):
        x, y, r = rnd.uniform(-99, 99), rnd.uniform(-119, 119), rnd.uniform(0.5, 2.2)
        tron(v, x, y, r, rnd.choice([(160, 98, 66), (188, 126, 90), (150, 92, 62)]))
    HO, R = [(15, -40), (-15, 48)], 23
    vg = {'dich': vung(0, 103, 30, 24, ten='trạm quan sát', tenEn='observation post', mau='xanh')}
    for i, (x, y) in enumerate(HO):
        for r, m in ((R + 3, (120, 70, 48)), (R, (92, 52, 38)), (R - 6, (62, 36, 30)), (R - 13, (200, 80, 30))):
            tron(v, x, y, r, m)
        r = R + 3
        for j, a in enumerate((22.5, 45, 67.5)):      # ba hình chữ nhật chồng nhau thành gần tròn
            vg['ho%d%s' % (i + 1, 'abc'[j])] = vung(x, y, round(2 * r * math.cos(math.radians(a)), 1), round(2 * r * math.sin(math.radians(a)), 1),
                                                    ten='miệng núi lửa %d' % (i + 1), tenEn='crater %d' % (i + 1), an=True)
    v.hop(-84, 96, 2, 26, (255, 255, 255))
    v.d.polygon([v.p(-84, 114), v.p(-90, 104), v.p(-78, 104)], fill=(220, 38, 38))
    k.chu(v, -84, 76, 'B', (255, 255, 255), 9)
    san_phang(san, 'Cao nguyên núi lửa', 'Đất đỏ bazan với hai miệng núi lửa cũ, sân 200 cm × 240 cm có tường. Hướng bắc ở phía trên. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    quay = [['dinhNghia', 'quay tới hướng', [['phai', ['-', ['bien', 'hướng'], ['goc']]]], ['hướng']]]
    C = 'quay tới hướng'
    luu_bai(CHANG + '10-vong-qua-mieng-nui-lua', san, {
        'tieuDe': 'Vòng qua hai miệng núi lửa', 'tieuDeEn': 'Around the two craters', 'thuTu': 22,
        'laBan': True, 'soDo': ['gocQuay'],
        'viTriBatDau': {'x': 0, 'y': -95, 'goc': 60},
        'vung': vg,
        'bienThe': [{'viTriBatDau': {'x': 0, 'y': -95, 'goc': g}} for g in (60, -110, 150, -20)],
        'deBai': 'Robot khảo sát được thả dù xuống cao nguyên đất đỏ, phải tới **trạm quan sát** (ô xanh phía trên) mà không rơi vào **hai miệng núi lửa**. Dù xoay lung tung nên **mỗi lượt robot nhìn về một hướng khác nhau**.\n\n'
                 'Xe này có **la bàn**: khối "góc quay" luôn cho biết xe đang nhìn về đâu. Bắc (lên trên) là **0**, đông (phải) là **90**, tây (trái) là **−90**.\n\n'
                 'Hãy tạo khối riêng **"quay tới hướng …"** rồi dùng nó để đi theo bản đồ:\n\n'
                 '1. hướng **−45** (tây bắc), đi **70 cm**\n2. hướng **45** (đông bắc), đi **140 cm**\n3. hướng **−45**, đi **70 cm**',
        'nguyenLi': '"Quay phải 90 độ" là góc **tương đối**: kết quả còn tùy xe đang nhìn đi đâu. "Nhìn về hướng bắc" là góc **tuyệt đối**: ai làm cũng ra một kết quả. Muốn đổi góc tuyệt đối thành lệnh quay thì lấy hiệu:\n\n**góc cần quay = hướng muốn tới − hướng đang nhìn**\n\n'
                    'Xe nhìn 60°, muốn tới −45°: quay −45 − 60 = −105°, tức là quay trái 105°. Số âm trong khối "quay phải" nghĩa là quay trái. Đây cũng là phép tính **sai số** trong mọi bộ điều khiển: đích trừ hiện tại.\n\n'
                    'Kim la bàn chỉ bắc vì Trái Đất là một nam châm khổng lồ, kim nam châm quay cho tới khi nằm dọc theo **từ trường** Trái Đất. Con quay trong xe thì khác: nó chỉ biết mình đã quay bao nhiêu so với lúc bật máy. Điện thoại và máy bay không người lái dùng cả hai và sửa lỗi cho nhau.\n\n'
                    'Nói với học sinh: "rẽ phải" chỉ đúng khi hai người đứng cùng chiều. "Đi về phía mặt trời mọc" thì ai đứng kiểu gì cũng đi giống nhau.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở trạm quan sát'},
                    {'loai': 'khongVaoVung', 'vung': [t for t in vg if t != 'dich'], 'moTa': 'Không rơi vào miệng núi lửa'}],
        'sao': [
            {'moTa': 'Tới trạm quan sát an toàn'},
            {'moTa': 'Dừng lại, mặt nhìn về hướng bắc', 'dieuKien': [{'loai': 'huongCuoi', 'goc': 0, 'saiSo': 8}]},
            {'moTa': 'Tạo khối riêng dùng số đo góc quay, tối đa 9 khối', 'dieuKien': [CAN_KHOI_RIENG, {'loai': 'dungKhoi', 'khoi': 'sra_goc_quay', 'tenKhoi': 'góc quay'}, khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Xe đang nhìn về hướng 60. Muốn nhìn về hướng 90 thì quay phải bao nhiêu? Muốn nhìn về hướng 0 thì sao?',
                      'Lấy **hướng muốn tới trừ góc quay** rồi đưa vào khối "quay phải … độ". Kết quả âm thì xe tự quay trái. Tạo khối riêng có một ô nhập tên là **hướng**.',
                      'Khối "quay tới hướng (hướng)": { quay phải (hướng − góc quay) độ }. Chương trình: tới hướng −45, đi 70, tới hướng 45, đi 140, tới hướng −45, đi 70, tới hướng 0.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe khảo sát có la bàn', 'giaiThichXe': 'Trong bài này con quay (gyro) trên nắp xe đọc hướng tuyệt đối như la bàn, 0 là hướng bắc.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#1565c0'}},
        'chuongTrinh': [['goi', C, -45], ['di', 70], ['goi', C, 45], ['di', 140], ['goi', C, -45], ['di', 70], ['goi', C, 0]] + quay,
        'giaiThichCode': 'Khối "quay tới hướng" lấy hướng muốn tới trừ hướng la bàn đang đọc, rồi quay đúng phần chênh đó. Nhờ vậy lúc đầu xe nhìn đi đâu cũng được.',
        'sao': 3,
    })


if __name__ == '__main__':
    xe_thang()
    nho_nguoi()
    don_duong()
    nui_lua()
