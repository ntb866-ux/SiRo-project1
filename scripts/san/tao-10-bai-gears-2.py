# Sinh 10 bài chuyển từ map GEARS (GPL v3), đợt 2:
#   Dungeon 2, Dungeon 5, Loops 6, Loops 7, Conditions 9b, Conditions 12, Abstraction 5, Forklift 1,
#   Maze Imperfect, Gyro Random Direction.
# Chạy: python3 scripts/san/tao-10-bai-gears-2.py   (cần Pillow)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp (góc chụp: scripts/san/goc-chup/10-bai-gears-2.json).
#
# Tọa độ ô giữ như map gốc (worlds/challenges_basic/*.json), ảnh sàn tự vẽ. Mô hình có sẵn trong public/models:
# KayKit Dungeon (CC0), Quaternius (CC0).
import importlib.util, json, math, os

_dd = importlib.util.spec_from_file_location('kn1', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang.py'))
k1 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k1)
g5 = k1.g5
GOC, O, XE_GYRO, LAP, SA_MUI, CAN_LAP = k1.GOC, k1.O, k1.XE_GYRO, k1.LAP, k1.SA_MUI, k1.CAN_LAP
luu, vung, san_treo, san_phang, xe_gon = k1.luu, k1.vung, k1.san_treo, k1.san_phang, k1.xe_gon
goi_y, luu_bai, khoi_toi_da, hop, mo_hinh, Ve = k1.goi_y, k1.luu_bai, k1.khoi_toi_da, k1.hop, k1.mo_hinh, k1.Ve
C8 = '08-thu-thach-co-ban/'
KHOI_MAU = ['sra_do_sang', 'sra_mau_thay', 'sra_thay_mau']
DUNG_MAU = {'loai': 'dungKhoi', 'khoi': KHOI_MAU, 'tenKhoi': 'cảm biến màu', 'moTa': 'Dùng cảm biến màu để quyết định'}
XE_MAU = {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO]}
DO, VANG, XANH, LAM = '#D32F2F', '#F2C200', '#2E9E44', '#1E5BD6'


def nguon(ten):
    return 'Chuyển từ thử thách GEARS "%s" (GPL v3).' % ten


def dich(x, y, ten='ô đích xanh', tenEn='green goal tile'):
    return vung(x, y, ten=ten, tenEn=tenEn, mau='xanh')


def o_mau(x, y, mau):
    return {'type': 'box', 'position': [x, y, 0.05], 'size': [O - 1.5, O - 1.5, 0.1], 'color': mau, 'physicsOptions': False,
            'castShadows': False, 'receiveShadows': False}


def o_nut(san, x, y, hat):
    """Ô sàn sập (vật thể của bài), ảnh ô có vết nứt."""
    im = g5.o_gach(hat, (196, 150, 120))
    d = g5.ImageDraw.Draw(im)
    for net in ([(20, 40), (70, 95), (60, 140), (120, 160), (150, 230)], [(70, 95), (130, 70), (170, 20)],
                [(120, 160), (190, 130), (235, 150)], [(60, 140), (15, 200)]):
        d.line(net, fill=(52, 34, 28), width=7)
    im.save(os.path.join(GOC, 'san', san, 'o-nut.png'))
    return {'type': 'box', 'position': [x, y, -5], 'size': [O, O, 10], 'imageType': 'top', 'color': '#C49678',
            'imageURL': 'san-robot-ao/san/%s/o-nut.png' % san, 'physicsOptions': {'friction': 1},
            'receiveShadows': True, 'castShadows': False}


def cong_sat(x, y):
    return g5.mo_hinh('door_gate.gltf.glb', x, y, 12.7, 10, 90, 'fixed')


# ---------- 1. Dungeon 2 ----------
def dungeon_2():
    san = 'gears-dungeon-2'
    san_treo(san, 'Hành lang có ô nứt', 'Các phiến đá 25 cm treo trên vực: đường ngắn đi qua một ô nứt, đường vòng ở phía dưới. Gốc tọa độ (0, 0) ở phiến xuất phát.',
             [(0, 0), (25, 0), (75, 0), (100, 0), (125, 0), (25, -25), (25, -50), (50, -50), (75, -50), (75, -25)], (128, 134, 146), 41)
    luu_bai(C8 + 'dungeon-2-o-nut-bi-sap', san, {
        'tieuDe': 'Hầm ngục: tránh ô nứt', 'tieuDeEn': 'Dungeon: avoid the cracked tile', 'thuTu': 52, 'nguonGoc': nguon('Dungeon 2'),
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 62.5, 'y': -25, 'rong': 175, 'dai': 110},
        'vatThe': [o_nut(san, 50, 0, 42)],
        'bayRoi': [{'vung': 'oNut', 'vatThe': 0}],
        'vung': {'dich': dich(125, 0, 'cửa ra (ô xanh)', 'exit (green tile)'), 'oNut': vung(50, 0, ten='ô nứt', tenEn='cracked tile', an=True)},
        'deBai': 'Robot đứng trên phiến đá đầu tiên, mặt hướng **lên trên**. Mỗi phiến rộng **25 cm**, ngoài các phiến đá là vực sâu. Cửa ra (**ô xanh**) ở tận cùng bên phải.\n\n'
                 'Đường ngắn nhất là đi thẳng, nhưng giữa đường có một **ô nứt**: robot vừa bước vào thì ô đó sập xuống.\n\n'
                 'Hãy đi **đường vòng** ở phía dưới và **dừng trên ô xanh**. Bạn có thể cho robot thử ô nứt một lần để xem chuyện gì xảy ra.',
        'nguyenLi': 'Phiến đá đứng yên khi các lực lên nó cân bằng: trọng lực của phiến và áp lực của robot hướng xuống, lực giữ của mép đá hướng lên. Ô nứt chỉ chịu được sức nặng của chính nó. Robot đi vào thì tổng lực kéo xuống vượt quá lực giữ, phiến đá **mất cân bằng** và cả hai cùng rơi.\n\n'
                    'Về lập trình, đây là bài toán **tìm đường có vùng cấm**. Coi mỗi phiến là một điểm, hai phiến kề nhau thì nối bằng một đoạn. Bỏ điểm "ô nứt" khỏi bản đồ rồi mới tìm đường ngắn nhất: đường thẳng dài 125 cm bị loại, đường vòng dài 225 cm là ngắn nhất trong các đường **đi được**.\n\n'
                    'Nói với học sinh: đường tắt qua mặt ao đóng băng mỏng thì ngắn thật, nhưng băng không đỡ nổi bạn. Đi vòng quanh bờ dài hơn mà tới nơi.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trên ô xanh'},
                    {'loai': 'khongVaoVung', 'vung': 'oNut', 'moTa': 'Không đi vào ô nứt'}],
        'sao': [
            {'moTa': 'Tới ô xanh bằng đường an toàn'},
            {'moTa': 'Tổng quãng đường không quá 240 cm', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': 240}]},
            {'moTa': 'Tối đa 10 khối lệnh', 'dieuKien': [khoi_toi_da(10)]},
        ],
        'goiY': goi_y('Dùng ngón tay đi thử đường vòng trên hình. Robot phải rẽ mấy lần, mỗi lần rẽ bên nào?',
                      'Đường vòng có 5 đoạn: sang phải 25 cm, xuống 50 cm, sang phải 50 cm, lên 50 cm, sang phải 50 cm.',
                      'Lời giải 10 khối: quay phải, đi 25; quay phải, đi 50; quay trái, đi 50; quay trái, đi 50; quay phải, đi 50. Mỗi lần quay 90 độ.'),
        'thoiGianToiDa': 90,
    }, dict(g5.XE_GON, xe=xe_gon('#00838f'),
            chuongTrinh=[['phai', 90], ['di', 25], ['phai', 90], ['di', 50], ['trai', 90], ['di', 50], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50]],
            giaiThichCode='Xe đi 25 cm sang phải rồi rẽ xuống đường vòng, qua ba cạnh dài 50 cm bao quanh ô nứt, trở lại hành lang ở phía bên kia và đi 50 cm tới ô xanh.',
            sao=3))


# ---------- 2. Dungeon 5 ----------
def dungeon_5():
    san = 'gears-dungeon-5'
    san_treo(san, 'Hầm ngục ba cạm bẫy', 'Các phiến đá 25 cm treo trên vực, có một ô nứt, một cổng sắt và một quái vật tuần tra. Gốc tọa độ (0, 0) ở phiến xuất phát.',
             [(0, 0), (0, 25), (25, 25), (50, 25), (75, 25), (75, 50), (100, 50), (50, 50), (50, 75), (25, 75), (0, 75), (-25, 75), (25, 100), (25, 125)], (112, 108, 124), 43)
    di = [[0, 25, 125, 180], [2, 25, 125, 180], [3, 25, 75, 180], [4, 25, 75, 0], [5, 25, 125, 0], [6, 25, 125, 180]]
    luu_bai(C8 + 'dungeon-5-ba-cam-bay', san, {
        'tieuDe': 'Hầm ngục ba cạm bẫy', 'tieuDeEn': 'Dungeon of three traps', 'thuTu': 56, 'nguonGoc': nguon('Dungeon 5'),
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'dayVuc': -15, 'khungNhin': {'x': 37.5, 'y': 62.5, 'rong': 175, 'dai': 160},
        'vatThe': [o_nut(san, 0, 50, 44), cong_sat(60, 50), hop(50, 37.5, 25, 1, 15, '#78909C'),
                   mo_hinh('Quaternius - Cute Monsters/Ghost.glb', 25, 125, 13, 5, 180, 'fixed', 'Walk')],
        'bayRoi': [{'vung': 'oNut', 'vatThe': 0}],
        'cong': [{'vung': 'nut', 'vatThe': 1, 'thongBao': 'Cạch! Ô vàng đã được nhấn, cổng đã mở.', 'thongBaoEn': 'Click! The yellow tile is pressed and the gate opens.'}],
        'chuyenDong': [{'vatThe': 3, 'diem': di, 'lap': True, 'lechPha': 0}],
        'bienThe': [{'chuyenDong': [{'vatThe': 3, 'diem': di, 'lap': True, 'lechPha': p}]} for p in (0, 1.5, 3, 4.5)],
        'vung': {
            'dich': dich(-25, 75, 'cửa ra (ô xanh)', 'exit (green tile)'),
            'nut': vung(100, 50, ten='ô vàng', tenEn='yellow tile', mau='vang'),
            'oNut': vung(0, 50, ten='ô nứt', tenEn='cracked tile', an=True),
        },
        'deBai': 'Căn hầm này gộp cả ba cạm bẫy bạn đã gặp. Mỗi phiến đá rộng **25 cm**, robot bắt đầu với mặt hướng **lên trên**, cửa ra là **ô xanh** ở góc trên bên trái.\n\n'
                 '**Ô nứt** ngay trước mặt sẽ sập khi robot bước vào, nên không đi đường tắt được.\n\n'
                 '**Cổng sắt** chặn đường vòng. Cổng chỉ mở khi robot vào **ô vàng**.\n\n'
                 '**Quái vật ma** cứ **6 giây** lại lao xuống chắn hành lang trên cùng một lần. Mỗi lần bấm Chạy nó ở một chỗ khác trong lượt tuần tra, nên hãy dùng cảm biến khoảng cách.\n\n'
                 'Đưa robot tới ô xanh mà không rơi và không đụng quái vật.',
        'nguyenLi': 'Bài toán lớn được **chia nhỏ** thành ba bài toán con, mỗi bài đã có lời giải: chọn đường tránh ô sập, kích hoạt công tắc trước khi qua cổng, và chờ đúng lúc quái vật vừa rời đi. Điều cần để ý là **thứ tự** và **chỗ nối** giữa các phần: phần sau bắt đầu đúng ở vị trí và hướng mà phần trước để lại.\n\n'
                    'Quái vật chuyển động **tuần hoàn** với chu kì 6 s, hành lang bị chắn khoảng 2 s và trống khoảng 4 s. Robot cần khoảng 3 s để băng qua. Vì vậy phải bắt đúng thời điểm trạng thái đổi từ "bị chắn" sang "trống": chờ thấy quái vật, rồi chờ nó đi khỏi.\n\n'
                    'Nói với học sinh: nấu một bữa cơm là nhiều món nhỏ ghép lại. Bạn làm xong và nếm thử từng món rồi mới dọn lên, chứ không đợi xong hết mới biết món nào hỏng.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trên ô xanh'}, {'loai': 'khongVaoVung', 'vung': 'oNut', 'moTa': 'Không đi vào ô nứt'}],
        'sao': [
            {'moTa': 'Mở cổng và tới được ô xanh'},
            {'moTa': 'Không đụng tường, cổng hay quái vật', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 14 khối lệnh', 'dieuKien': [khoi_toi_da(14)]},
        ],
        'goiY': goi_y('Chia đường đi thành ba chặng: tới ô vàng, quay lại qua cổng, băng qua hành lang của quái vật. Viết và chạy thử từng chặng.',
                      'Tới ô vàng: đi 25, phải, đi 75, trái, đi 25, phải, đi 25. Từ ô vàng **đi lùi 50 cm** thì qua cổng mà không cần quay đầu.',
                      'Sau khi lùi: quay trái, đi 25, quay trái. Lúc này robot nhìn dọc hành lang. **Chờ đến khi** khoảng cách < 25, **chờ đến khi** khoảng cách > 25, rồi đi 75. Cả bài là 14 khối.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Siêu âm trên giá phía mũi nhìn dọc hành lang để biết quái vật có đang chắn không. Con quay trên nắp giúp xe đi thẳng và quay đúng 90° trên đường hẹp.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#4527a0'}},
        'chuongTrinh': [['di', 25], ['phai', 90], ['di', 75], ['trai', 90], ['di', 25], ['phai', 90], ['di', 25], ['lui', 50],
                        ['trai', 90], ['di', 25], ['trai', 90], ['cho', ['<', ['kc'], 25]], ['cho', ['>', ['kc'], 25]], ['di', 75]],
        'giaiThichCode': 'Bảy khối đầu đưa xe vòng qua ô nứt tới ô vàng, cổng mở. Xe lùi 50 cm qua cổng, rẽ lên hành lang trên. Ở đó xe chờ quái vật lao xuống rồi chờ nó vừa đi khỏi, sau đó chạy thẳng 75 cm tới ô xanh.',
        'sao': 3,
    })


# ---------- 3. Loops 6 ----------
def loops_6():
    san = 'gears-loops-6'
    san_treo(san, 'Bậc thang và vòng vuông', 'Các ô 25 cm treo trên vực: ba bậc thang dẫn tới một vòng vuông cạnh 50 cm. Gốc tọa độ (0, 0) ở ô xuất phát.',
             [(0, 0), (0, 25), (25, 25), (25, 50), (50, 50), (50, 75), (75, 75), (75, 100), (75, 125), (75, 150), (100, 150), (125, 150), (125, 125), (125, 100), (100, 100)],
             (170, 140, 112), 45)
    xu = [(75, 125), (125, 150), (100, 100)]
    v = {'xu%d' % (i + 1): vung(x, y, 14, ten='đồng xu %d' % (i + 1), tenEn='coin %d' % (i + 1), an=True) for i, (x, y) in enumerate(xu)}
    v['nha'] = vung(75, 100, ten='ô nghỉ (ô lam)', tenEn='rest tile (blue)', mau='lam')
    luu_bai(C8 + 'loops-6-bac-thang-va-vong-vuong', san, {
        'tieuDe': 'Leo bậc thang rồi đi một vòng', 'tieuDeEn': 'Climb the stairs, then go around', 'thuTu': 69, 'nguonGoc': nguon('Loops: Repeat 6'),
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 62.5, 'y': 75, 'rong': 175, 'dai': 185},
        'vatThe': [g5.mo_hinh('coin.gltf.glb', x, y, 10, 20, 0, False) for x, y in xu],
        'vatPham': [{'vung': 'xu%d' % (i + 1), 'vatThe': i} for i in range(3)],
        'vung': v,
        'deBai': 'Con đường treo trên vực có hai phần: **ba bậc thang**, rồi tới một **vòng vuông** có ba đồng xu. Mỗi ô rộng **25 cm**. Robot đứng ở ô đầu, mặt hướng **lên trên**.\n\n'
                 'Hãy leo hết bậc thang, đi quanh vòng vuông để **nhặt đủ ba đồng xu**, rồi dừng ở **ô lam** để lấy thêm sao.\n\n'
                 'Hai phần đường có hai kiểu lặp khác nhau. Bạn có viết được với **9 khối** không?',
        'nguyenLi': 'Một vòng lặp chỉ mô tả được **một** kiểu lặp lại. Đường đi có hai đoạn với hai quy luật khác nhau nên cần **hai vòng lặp nối tiếp**: vòng thứ nhất chạy xong hết rồi vòng thứ hai mới bắt đầu. Cách ghép này khác với vòng lặp lồng nhau. Nối tiếp thì số lần chạy **cộng** lại (3 + 4), lồng nhau thì số lần chạy **nhân** lên.\n\n'
                    'Muốn lặp được, mỗi lượt phải kết thúc ở trạng thái giống lúc bắt đầu. Một bậc thang gồm quay phải 90° rồi quay trái 90°, tổng góc quay bằng 0 nên robot vẫn nhìn lên trên. Một cạnh hình vuông quay 90°, sau 4 cạnh là 360° nên robot cũng về hướng cũ.\n\n'
                    'Nói với học sinh: tập thể dục có hai bài, bài một nhảy 3 lần, bài hai vươn vai 4 lần. Bạn làm xong hẳn bài một rồi mới sang bài hai.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['xu1', 'xu2', 'xu3'], 'theoThuTu': False, 'moTa': 'Nhặt đủ ba đồng xu'}],
        'sao': [
            {'moTa': 'Nhặt đủ ba đồng xu, không rơi'},
            {'moTa': 'Dừng ở ô lam', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'nha'}]},
            {'moTa': 'Dùng hai khối lặp lại, tối đa 9 khối lệnh', 'dieuKien': [dict(CAN_LAP, toiThieu=2), khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Che phần vòng vuông lại. Riêng bậc thang thì những lệnh nào lặp lại, mấy lần?',
                      'Một bậc: đi 25, phải 90, đi 25, trái 90. Lặp 3 lần. Từ chân vòng vuông, đi thêm 25 cm nữa là tới ô lam, một góc của vòng.',
                      'Lời giải 9 khối: **lặp 3 lần** { đi 25, phải 90, đi 25, trái 90 }; đi 25; **lặp 4 lần** { đi 50, phải 90 }.'),
        'thoiGianToiDa': 120,
    }, dict(g5.XE_GON, xe=xe_gon('#d84315'),
            chuongTrinh=[['lap', 3, [['di', 25], ['phai', 90], ['di', 25], ['trai', 90]]], ['di', 25], ['lap', 4, [['di', 50], ['phai', 90]]]],
            giaiThichCode='Vòng lặp đầu leo ba bậc thang. Xe đi thêm 25 cm tới góc của vòng vuông, rồi vòng lặp thứ hai đi hết bốn cạnh 50 cm và trở về đúng ô lam.',
            sao=3))


# ---------- 4. Loops 7 ----------
def loops_7():
    san = 'gears-loops-7'
    san_treo(san, 'Hai khung vuông', 'Các ô 25 cm treo trên vực: ba cạnh của khung vuông 100 cm nối với ba cạnh của khung vuông 50 cm. Gốc tọa độ (0, 0) ở ô xuất phát.',
             [(0, 0), (0, 25), (0, 50), (0, 75), (0, 100), (-25, 100), (-50, 100), (-75, 100), (-100, 100), (-100, 75), (-100, 50), (-100, 25), (-100, 0),
              (-100, -25), (-100, -50), (-125, -50), (-150, -50), (-150, -25), (-150, 0)], (118, 150, 150), 46)
    luu_bai(C8 + 'loops-7-hai-khung-vuong', san, {
        'tieuDe': 'Hai khung vuông khác cỡ', 'tieuDeEn': 'Two square frames', 'thuTu': 69.5, 'nguonGoc': nguon('Loops: Repeat 7'),
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': -75, 'y': 25, 'rong': 200, 'dai': 190},
        'vung': {'dich': dich(-150, 0)},
        'deBai': 'Con đường treo trên vực đi qua **ba cạnh của một khung vuông lớn** (cạnh **100 cm**, rẽ **trái**), rồi **ba cạnh của một khung vuông nhỏ** (cạnh **50 cm**, rẽ **phải**). Robot đứng ở ô đầu, mặt hướng **lên trên**.\n\n'
                 'Đưa robot tới **ô đích xanh** ở cuối đường mà không rơi.\n\n'
                 'Hai khung nối nhau ở một chỗ robot phải đi **thẳng**. Làm sao để hai vòng lặp khớp nhau mà chỉ dùng **7 khối**?',
        'nguyenLi': 'Hai khung vuông **đồng dạng** với tỉ số 2 : 1, nên hai vòng lặp có cùng cấu trúc "đi một cạnh, quay 90°", chỉ khác độ dài cạnh và chiều quay.\n\n'
                    'Chỗ khó là **điểm nối**. Vòng lặp thứ nhất quay cả ở cuối cạnh thứ ba, nên robot nhìn sang phải trong khi đường đi tiếp xuống dưới. Phải thêm một lần quay phải 90° để bù. Tổng góc quay lúc đó là −3 × 90° + 90° = −180°: robot quay ngược hẳn so với lúc đầu, đúng hướng đi xuống.\n\n'
                    'Khi ghép các đoạn chương trình, bạn cần biết **trạng thái** (vị trí và hướng) mà đoạn trước để lại, vì đoạn sau bắt đầu từ đó.\n\n'
                    'Nói với học sinh: chạy tiếp sức. Bạn thứ hai chỉ chạy tốt nếu nhận gậy đúng chỗ và quay mặt đúng hướng chạy.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trên ô đích xanh'}],
        'sao': [
            {'moTa': 'Dừng trên ô đích xanh, không rơi'},
            {'moTa': 'Dùng hai khối lặp lại', 'dieuKien': [dict(CAN_LAP, toiThieu=2)]},
            {'moTa': 'Tối đa 7 khối lệnh', 'dieuKien': [khoi_toi_da(7)]},
        ],
        'goiY': goi_y('Mỗi khung có mấy cạnh nằm trên đường đi? Ở chỗ hai khung gặp nhau, robot rẽ hay đi thẳng?',
                      'Khung lớn: lặp 3 lần { đi 100, quay trái 90 }. Sau vòng lặp này robot đang nhìn về hướng nào? Đường đi tiếp về hướng nào?',
                      'Lời giải 7 khối: **lặp 3 lần** { đi 100, trái 90 }; **phải 90**; **lặp 3 lần** { đi 50, phải 90 }.'),
        'thoiGianToiDa': 120,
    }, dict(g5.XE_GON, xe=xe_gon('#c2185b'),
            chuongTrinh=[['lap', 3, [['di', 100], ['trai', 90]]], ['phai', 90], ['lap', 3, [['di', 50], ['phai', 90]]]],
            giaiThichCode='Vòng lặp đầu đi ba cạnh 100 cm và rẽ trái. Lần rẽ cuối bị thừa nên có một khối quay phải bù lại. Vòng lặp sau đi ba cạnh 50 cm và rẽ phải, kết thúc trên ô xanh.',
            sao=3))


# ---------- 5, 6. Conditions 9b và 12 ----------
def san_luoi():
    san = 'gears-luoi-200'
    v = Ve(200, 200, (245, 247, 250))
    for i in range(-3, 5):
        v.hop(i * O - O / 2, 0, 0.5, 200, (200, 208, 218))
        v.hop(0, i * O - O / 2, 200, 0.5, (200, 208, 218))
    san_phang(san, 'Sân lưới 200 cm', 'Sân phẳng 200 cm × 200 cm có tường, lưới ô 25 cm. Gốc tọa độ (0, 0) ở tâm sân, cũng là tâm một ô.', v.im, 0.2)
    return san


def conditions_9b():
    san = san_luoi()

    def ban(mau, x, y):
        return {'vatThe': [o_mau(0, 0, mau), o_mau(x, y, LAM)], 'vung': {'dich': {'x': x, 'y': y}, 'giuaDich': {'x': x, 'y': y}}}
    luu_bai(C8 + 'conditions-9b-mau-chi-huong-lam-thi-dung', san, {
        'tieuDe': 'Màu chỉ hướng, gặp ô lam thì dừng', 'tieuDeEn': 'Colour sets the way, blue says stop', 'thuTu': 86, 'nguonGoc': nguon('Condition: Color 9b'),
        'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'bienThe': [ban(DO, -75, 0), ban(VANG, 0, 50), ban(XANH, 25, 0), ban(DO, -50, 0), ban(VANG, 0, 25), ban(XANH, 75, 0)],
        'vung': {'dich': vung(-75, 0, ten='ô lam', tenEn='blue square', an=True), 'giuaDich': vung(-75, 0, 14, ten='giữa ô lam', tenEn='centre of the blue square', an=True)},
        'deBai': 'Robot đứng trên một **ô màu**, mặt hướng **lên trên**. Màu dưới robot cho biết phải đi hướng nào: **đỏ** đi sang trái, **xanh lá** đi sang phải, **vàng** đi thẳng.\n\n'
                 'Ở hướng đó có một **ô lam**, nhưng nó cách robot **25, 50 hoặc 75 cm**, mỗi lần bấm Chạy một khác. Bạn không biết trước quãng đường.\n\n'
                 'Hãy cho robot chọn hướng, chạy **tới khi thấy ô lam** thì dừng lại trong ô đó.',
        'nguyenLi': 'Cảm biến màu được dùng cho hai việc khác nhau. Lúc đầu nó giúp **chọn một trong ba hướng**, hỏi một lần rồi thôi: đó là câu lệnh điều kiện. Trong lúc chạy, nó được đọc **liên tục** để biết khi nào dừng: đó là lặp hoặc chờ cho tới khi điều kiện đúng.\n\n'
                    'Đi theo quãng đường định sẵn gọi là điều khiển **vòng hở**, robot không biết mình đã tới hay chưa. Chạy tới khi thấy ô lam là điều khiển **vòng kín**: kết quả đo quay lại quyết định chuyển động, nên ô lam ở đâu chương trình cũng đúng.\n\n'
                    'Cảm biến nằm giữa hai bánh nên lúc nó thấy mép ô lam, tâm robot mới tới mép ô. Ô rộng 25 cm, muốn đứng giữa ô thì đi thêm nửa ô.\n\n'
                    'Nói với học sinh: biển chỉ đường cho bạn biết rẽ hướng nào, còn đi bao xa thì cứ đi tới khi thấy cổng trường.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trong ô lam'}, DUNG_MAU],
        'sao': [
            {'moTa': 'Dừng trong ô lam ở đúng hướng'},
            {'moTa': 'Dừng gần giữa ô lam (lệch tối đa 7 cm), không chạm tường', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giuaDich'}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 8 khối lệnh', 'dieuKien': [khoi_toi_da(8)]},
        ],
        'goiY': goi_y('Chia làm hai việc: quay về đúng hướng, rồi chạy tới khi thấy ô lam. Việc nào hỏi cảm biến một lần, việc nào hỏi liên tục?',
                      'Quay: hai khối **nếu** cho màu đỏ và màu xanh lá, màu vàng không cần quay. Chạy: khối **chạy tới**, rồi **chờ đến khi** thấy màu xanh dương.',
                      'Lời giải 8 khối: nếu đỏ { trái 90 }; nếu xanh lá { phải 90 }; chạy tới; chờ đến khi thấy xanh dương; dừng; đi tới 10 cm để vào giữa ô.'),
        'thoiGianToiDa': 30,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Cảm biến màu nằm dưới gầm, ngay giữa hai bánh, nên đọc được ô màu lúc xuất phát và biết đúng lúc tâm xe tới mép ô lam. Con quay trên nắp giúp quay đúng 90°.',
        'xe': dict(XE_MAU, son={'khung': '#00695c'}),
        'chuongTrinh': [['neu', ['mau', 'GIUA', 'RED'], [['trai', 90]]], ['neu', ['mau', 'GIUA', 'GREEN'], [['phai', 90]]],
                        ['chay'], ['cho', ['mau', 'GIUA', 'BLUE']], ['dung'], ['di', 10]],
        'giaiThichCode': 'Hai khối nếu chọn hướng theo màu dưới xe. Xe chạy cho tới khi cảm biến thấy ô lam thì dừng, lúc đó tâm xe vừa qua mép ô, nên đi thêm 10 cm để đứng giữa ô.',
        'sao': 3,
    }, anh='san/%s/thumb-9b.png' % san)


def conditions_12():
    san = 'gears-luoi-200'
    QUAY = {DO: -90, VANG: 0, XANH: 90}

    def ban(*mau):
        x = y = h = 0
        vt = []
        for m in mau:
            vt.append(o_mau(x, y, m))
            h += QUAY[m]
            x, y = x + O * round(math.sin(math.radians(h))), y + O * round(math.cos(math.radians(h)))
        return {'vatThe': vt, 'vung': {'dich': {'x': x, 'y': y}, 'giuaDich': {'x': x, 'y': y}}}
    luu_bai(C8 + 'conditions-12-ba-o-mau-lien-tiep', san, {
        'tieuDe': 'Ba ô màu liên tiếp', 'tieuDeEn': 'Three colour squares in a row', 'thuTu': 87, 'nguonGoc': nguon('Condition: Color 12'),
        'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'bienThe': [ban(DO, DO, VANG), ban(DO, VANG, DO), ban(DO, XANH, XANH), ban(VANG, DO, DO), ban(VANG, VANG, VANG),
                    ban(VANG, XANH, XANH), ban(XANH, DO, XANH), ban(XANH, VANG, DO), ban(XANH, XANH, VANG)],
        'vung': {'dich': vung(-25, -50, ten='ô lam (đích)', tenEn='blue square (goal)', mau='lam'), 'giuaDich': vung(-25, -50, 14, ten='giữa ô lam', tenEn='centre of the blue square', an=True)},
        'deBai': 'Trên sân có **ba ô màu** nằm kề nhau, robot đứng trên ô thứ nhất. Ở mỗi ô, màu cho biết hướng đi tiếp **so với hướng robot đang nhìn**: **đỏ** rẽ trái, **xanh lá** rẽ phải, **vàng** đi thẳng. Ô kế tiếp luôn cách **25 cm**.\n\n'
                 'Đi theo đúng ba ô màu, robot sẽ tới **ô lam**. Mỗi lần bấm Chạy, các màu đổi khác, có 9 trường hợp.\n\n'
                 'Hãy viết **một** chương trình đúng cho mọi trường hợp. Bạn làm được với **6 khối** không?',
        'nguyenLi': 'Mỗi ô có 3 màu, ba ô liên tiếp có tới 3 × 3 × 3 = **27 trường hợp**. Nếu viết riêng từng trường hợp thì chương trình rất dài. Nhưng luật ở ô nào cũng **như nhau**: đọc màu, quay, đi 25 cm. Viết luật một lần rồi **lặp 3 lần** là đủ cho cả 27 trường hợp, vì mỗi lượt lặp đọc lại cảm biến nên có thể quay khác nhau.\n\n'
                    'Hướng quay tính theo **hệ quy chiếu gắn với robot**, không theo sân. Hai lần rẽ trái liên tiếp làm robot quay 180°, nhìn ngược lại lúc đầu. Vì vậy đừng nghĩ "đỏ là sang bên trái sân", mà là "đỏ là sang bên trái **của robot**".\n\n'
                    'Nói với học sinh: trò tìm kho báu. Tới mỗi trạm bạn mở một mảnh giấy ghi rẽ trái, rẽ phải hay đi thẳng. Trạm nào cũng làm y như nhau: đọc, quay, đi.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trong ô lam'}, DUNG_MAU],
        'sao': [
            {'moTa': 'Theo đúng ba ô màu tới ô lam'},
            {'moTa': 'Dừng gần giữa ô lam (lệch tối đa 7 cm)', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giuaDich'}]},
            {'moTa': 'Dùng vòng lặp hoặc khối tự tạo, tối đa 6 khối', 'dieuKien': [
                {'loai': 'dungKhoi', 'khoi': LAP + ['procedures_callnoreturn'], 'tenKhoi': 'lặp lại hoặc khối tự tạo'}, khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Chỉ nghĩ về một ô màu thôi: robot làm gì ở ô đó? Ô thứ hai có luật nào khác không?',
                      'Ở mỗi ô: nếu đỏ thì quay trái 90, nếu xanh lá thì quay phải 90, rồi đi tới 25 cm. Cảm biến đọc xong mới quay.',
                      'Lời giải 6 khối: **lặp 3 lần** { nếu đỏ { trái 90 }; nếu xanh lá { phải 90 }; đi tới 25 cm }.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Cảm biến màu dưới gầm, giữa hai bánh, nên khi xe đứng giữa ô thì cảm biến cũng nằm giữa ô. Xe quay tại chỗ, cảm biến vẫn ở trên ô màu.',
        'xe': dict(XE_MAU, son={'khung': '#5d4037'}),
        'chuongTrinh': [['lap', 3, [['neu', ['mau', 'GIUA', 'RED'], [['trai', 90]]], ['neu', ['mau', 'GIUA', 'GREEN'], [['phai', 90]]], ['di', 25]]]],
        'giaiThichCode': 'Mỗi lượt lặp xe đọc màu của ô đang đứng, quay theo luật rồi đi 25 cm sang ô kế. Ba lượt là qua hết ba ô màu và tới ô lam.',
        'sao': 3,
    }, anh='san/%s/thumb-12.png' % san)


# ---------- 7. Abstraction 5 ----------
def abstraction_5():
    san = 'gears-abstraction-5'
    o = [(0, 0), (25, 0), (50, 0), (-25, 0), (-75, 0), (50, -25), (0, -25), (-50, -25), (-50, 25), (0, 25), (50, 25), (75, 25), (50, 50), (-25, 50), (-75, 50), (-100, 50),
         (50, 75), (25, 75), (0, 75), (-25, 75), (-50, 75), (-75, 75), (25, 100), (-25, 100), (-75, 100)]
    san_treo(san, 'Mê cung trên biển', 'Các phiến đá 25 cm nổi trên biển, nhiều phiến chỉ để đánh lạc hướng. Gốc tọa độ (0, 0) ở phiến xuất phát.', o, (176, 168, 142), 47)
    nuoc = {'type': 'box', 'position': [0, 40, -24], 'size': [330, 300, 1], 'color': '#2F86C6', 'physicsOptions': False, 'castShadows': False, 'receiveShadows': False}

    def ban(y_nut, y_dich, mau):
        return {'vatThe': [o_mau(-25, 75, mau)], 'vung': {'nut': {'x': 50, 'y': y_nut}, 'dich': {'x': -25, 'y': y_dich}}}
    luu_bai(C8 + 'abstraction-5-dich-doi-cho', san, {
        'tieuDe': 'Hầm ngục: đích và nút đổi chỗ', 'tieuDeEn': 'Dungeon: the goal and the button move', 'thuTu': 95, 'nguonGoc': nguon('Abstraction: Dungeon 5'),
        'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': -12, 'y': 37.5, 'rong': 215, 'dai': 170},
        'vatThe': [o_nut(san, -25, 25, 48), cong_sat(-10, 75), nuoc,
                   mo_hinh('Quaternius - Animals/Whale.glb', -115, 110, -20, 10, 120, False), mo_hinh('Quaternius - Ships/BoatWSail.glb', 115, 120, 10, 10, -35, False)],
        'bayRoi': [{'vung': 'oNut', 'vatThe': 0}],
        'cong': [{'vung': 'nut', 'vatThe': 1, 'thongBao': 'Cạch! Cổng đã mở.', 'thongBaoEn': 'Click! The gate is open.'}],
        'bienThe': [ban(0, 100, XANH), ban(75, 50, DO), ban(75, 100, XANH), ban(0, 50, DO)],
        'vung': {
            'dich': dich(-25, 100, 'cửa ra (ô xanh trong suốt)', 'exit (see-through green tile)'),
            'nut': vung(50, 0, ten='ô vàng', tenEn='yellow tile', mau='vang'),
            'oNut': vung(-25, 25, ten='ô nứt', tenEn='cracked tile', an=True),
        },
        'deBai': 'Các phiến đá **25 cm** nổi trên biển, nhiều phiến chẳng dẫn tới đâu. Robot nhìn **lên trên**. Có hai thứ **đổi chỗ** sau mỗi lần bấm Chạy:\n\n'
                 '**Ô vàng** mở cổng nằm ở góc dưới hoặc góc trên của cột bên phải.\n\n**Cửa ra** nằm ngay trên hoặc ngay dưới một **ô màu** ở bên trái, sau cánh cổng. Ô màu **xanh lá**: cửa ra ở **phía trên**. Ô màu **đỏ**: cửa ra ở **phía dưới**.\n\n'
                 'Lối tắt bên trái có một **ô nứt** sẽ sập. Hãy viết **một** chương trình tới được cửa ra trong mọi trường hợp.',
        'nguyenLi': 'Đây là bài về **trừu tượng hóa**: giữ lại điều quan trọng, bỏ qua chi tiết không ảnh hưởng tới lời giải. Có 2 × 2 = 4 trường hợp, nhưng hãy xét từng thứ thay đổi.\n\n'
                    'Vị trí ô vàng thay đổi, nhưng con đường tới cổng **đi qua cả hai chỗ** nó có thể nằm. Dù ở đâu robot cũng sẽ giẫm lên, nên chương trình **không cần biết** nó ở đâu. Vị trí cửa ra thì khác: tới ngã ba robot buộc phải chọn, nên phải **hỏi cảm biến màu** một lần. Bốn trường hợp rút lại còn một câu hỏi.\n\n'
                    'Con cá voi, chiếc thuyền và các phiến đá thừa không ảnh hưởng gì, robot không cần quan tâm.\n\n'
                    'Nói với học sinh: bạn đi học qua một dãy phố có hai cửa hàng bánh, hôm nay chỉ một tiệm mở cửa. Đường nào cũng đi ngang cả hai tiệm thì bạn khỏi cần hỏi trước tiệm nào mở.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở cửa ra'}, {'loai': 'khongVaoVung', 'vung': 'oNut', 'moTa': 'Không đi vào ô nứt'}],
        'sao': [
            {'moTa': 'Tới được cửa ra'},
            {'moTa': 'Dùng cảm biến màu, không đụng cổng', 'dieuKien': [{k: DUNG_MAU[k] for k in ('loai', 'khoi', 'tenKhoi')}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 10 khối lệnh', 'dieuKien': [khoi_toi_da(10)]},
        ],
        'goiY': goi_y('Vẽ hai chỗ ô vàng có thể nằm. Có con đường nào đi qua **cả hai** chỗ không?',
                      'Đi sang phải 50, lên 75, sang trái 75: robot đã qua cả hai chỗ của ô vàng, cổng đã mở, và đang đứng trên ô màu.',
                      'Lời giải 10 khối: phải 90, đi 50, trái 90, đi 75, trái 90, đi 75, **nếu** thấy xanh lá **thì** phải 90 **không thì** trái 90, đi 25.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Cảm biến màu dưới gầm đọc ô màu ở ngã ba để biết cửa ra ở phía nào. Con quay giúp xe đi thẳng trên các phiến đá hẹp.',
        'xe': dict(XE_MAU, son={'khung': '#ef6c00'}),
        'chuongTrinh': [['phai', 90], ['di', 50], ['trai', 90], ['di', 75], ['trai', 90], ['di', 75],
                        ['neu', ['mau', 'GIUA', 'GREEN'], [['phai', 90]], [['trai', 90]]], ['di', 25]],
        'giaiThichCode': 'Xe đi hết cột bên phải nên chắc chắn giẫm lên ô vàng, dù ô đó ở trên hay ở dưới. Qua cổng tới ô màu, xe hỏi màu một lần để rẽ lên hay rẽ xuống, rồi đi 25 cm.',
        'sao': 3,
    })


# ---------- 8. Forklift 1 ----------
def forklift_1():
    HC, CAO = 3.5, 2.4
    luu_bai(C8 + 'forklift-1-dat-thung-len-be', 'ben-cang', {
        'tieuDe': 'Đặt thùng hàng lên bệ', 'tieuDeEn': 'Put the crate on the platform', 'thuTu': 110, 'nguonGoc': nguon('Actuators: Forklift 1'),
        'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': -15, 'goc': 0},
        'vatThe': [
            {'type': 'box', 'position': [0, 60, HC / 2], 'size': [3.4, 3.4, HC], 'color': '#C62828', 'magnetic': True,
             'physicsOptions': {'mass': 30, 'friction': 0.6, 'restitution': 0}},
            hop(0, 70, 40, 10, 11, '#00838F'), hop(60, 0, 12, 20, CAO, '#F9A825'), hop(72, 0, 11, 26, 11, '#6A1B9A'),
        ],
        'vung': {'be': vung(59, 0, 12, 20, ten='bệ hàng (màu vàng)', tenEn='platform (yellow)', an=True),
                 'bai': vung(0, 0, ten='bãi đỗ (ô xanh)', tenEn='parking square (green)', mau='xanh')},
        'deBai': 'Lần này xe nâng phải xếp **thùng thép đỏ** lên một **bệ hàng màu vàng** cao **2,4 cm**, rồi về đỗ ở **ô xanh**.\n\n'
                 '**Động cơ C** nâng hạ nam châm: quay thêm 360° thì lên khoảng 2,5 cm, cao nhất **850°**. Nam châm chạm nắp thùng khi thùng ở trên sàn tại vị trí **360°**. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả.\n\n'
                 'Nam châm cách trục bánh xe **15 cm** về phía trước. Tâm thùng cách trục bánh lúc đầu **75 cm**. Bệ hàng ở bên phải ô xanh, đi từ tâm ô xanh **40 cm** thì nam châm ở ngay trên bệ.\n\n'
                 'Bạn hãy tính: thùng đứng trên bệ thì động cơ C ở khoảng bao nhiêu độ?',
        'nguyenLi': 'Đưa thùng lên cao h thì xe phải thực hiện công A = P·h, thùng nhận thêm **thế năng** đúng bằng lượng đó. Muốn đặt được thùng lên bệ, đáy thùng phải cao hơn mặt bệ **trước khi** tới gần, nếu không thùng húc vào thành bệ.\n\n'
                    'Bánh răng đổi góc quay thành độ cao: một vòng 360° nâng được một chu vi bánh răng, 3,14 × 0,8 ≈ 2,5 cm. Tỉ lệ thuận cho phép tính ngược: nâng 2,4 cm cần 360 × 2,4 : 2,5 ≈ 345°. Vậy đặt thùng lên bệ là vị trí 360 + 345 ≈ **705°**, làm tròn 720° thì thùng rơi nhẹ xuống khoảng 1 mm.\n\n'
                    'Sau khi ngắt nam châm, phải **nâng lên rồi mới lùi**, nếu không nam châm cọ vào nắp và kéo thùng theo.\n\n'
                    'Nói với học sinh: bạn đặt hộp sữa lên kệ. Bạn giơ hộp cao hơn mặt kệ, đưa vào, hạ xuống cho chạm kệ rồi mới buông tay.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'be', 'moTa': 'Thùng thép nằm trên bệ hàng'}],
        'sao': [
            {'moTa': 'Đặt được thùng lên bệ'},
            {'moTa': 'Về đỗ ở ô xanh, xe không chạm bệ hay container', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'bai'}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 12 khối lệnh', 'dieuKien': [khoi_toi_da(12)]},
        ],
        'goiY': goi_y('Diễn lại bằng tay: lúc nào tay cao nhất, lúc nào chạm nắp thùng, lúc nào chạm bệ?',
                      'Lấy thùng: C tới 720, đi 60, C tới 360, bật D, C tới **850** (cao nhất). Từ thùng lùi 45 cm là về tâm ô xanh.',
                      'Lời giải 12 khối: C 720; đi 60; C 360; D 100 %; C 850; lùi 45; phải 90; đi 40; C 720; dừng D; C 850; lùi 40.'),
        'thoiGianToiDa': 80,
    }, {
        'tenXe': 'Xe nâng có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi xe mang nam châm điện, nâng cao tối đa 6 cm. Động cơ cổng C đưa nam châm lên xuống, cổng D cấp điện cho nam châm. Con quay trên nắp giúp đi thẳng và quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'truot', 'dau': 'namCham'}, 'son': {'khung': '#0277bd'}},
        'chuongTrinh': [['dongCoToi', 'C', 50, 720], ['di', 60], ['dongCoToi', 'C', 30, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 30, 850],
                        ['lui', 45], ['phai', 90], ['di', 40], ['dongCoToi', 'C', 30, 720], ['dungDongCo', 'D'], ['dongCoToi', 'C', 30, 850], ['lui', 40]],
        'giaiThichCode': 'Xe hút thùng rồi nâng lên cao nhất để đáy thùng vượt mặt bệ. Tới bệ, xe hạ tới 720° cho thùng vừa chạm bệ, ngắt nam châm, nâng nam châm lên rồi lùi về ô xanh.',
        'sao': 3,
    }, anh='san/ben-cang/thumb-forklift-1.png')


# ---------- 9. Maze: Imperfect ----------
def me_cung_vong_kin():
    N, C = 5, 40
    san = 'gears-maze-imperfect'
    v = Ve(N * C, N * C, (246, 244, 238))
    for c in range(N):
        for r in range(N):
            nen = (255, 214, 160) if (c, r) == (2, 2) else (238, 233, 222) if (c + r) % 2 else (248, 246, 240)
            v.hop((c - 2) * C, (r - 2) * C, C - 0.4, C - 0.4, nen)
    san_phang(san, 'Sân mê cung có vòng kín', 'Sân phẳng 200 cm × 200 cm chia 5 × 5 ô, mỗi ô 40 cm. Tường trong do bài dựng. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    luu_bai(C8 + 'maze-imperfect-me-cung-vong-kin', san, {
        'tieuDe': 'Mê cung có vòng kín', 'tieuDeEn': 'Maze with loops', 'thuTu': 36, 'nguonGoc': nguon('Maze: Imperfect'),
        'hienTiaDo': True, 'soDo': ['khoangCach'],
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'vung': {'loiRa': vung(80, 80, 32, ten='lối ra (ô xanh)', tenEn='exit (green cell)', mau='xanh')},
        'meCung': {'cot': N, 'hang': N, 'o': C, 'soBan': 100, 'loiThem': 5, 'soBuoc': 20, 'batDau': [2, 2], 'loiRa': [4, 4], 'mauTuong': '#8D6E63'},
        'ketThucKhiVao': 'loiRa',
        'deBai': 'Robot bị thả vào **giữa** mê cung 5 × 5 ô, mỗi ô **40 cm**, mặt hướng **lên trên**. **Lối ra** (ô xanh) ở góc trên bên phải. Mỗi lần bấm Chạy, mê cung đổi khác.\n\n'
                 'Mê cung này có **vòng kín**. Nếu bạn dùng lại quy tắc bàn tay phải của bài trước, robot sẽ đi vòng quanh một cụm tường **mãi mãi**. Bạn hãy thử một lần để thấy.\n\n'
                 'Hãy sửa chương trình để robot nhận ra mình đang đi vòng và thoát ra. Cần thêm **một biến** để nhớ tổng góc đã quay.',
        'nguyenLi': 'Quy tắc bàn tay phải chỉ chắc chắn đúng khi bức tường bạn đang men theo nối liền với tường bao. Ở đây robot bắt đầu cạnh một **cụm tường rời**, giống hòn đảo giữa hồ: men theo bờ đảo thì chỉ đi vòng quanh đảo.\n\n'
                    '**Thuật toán Pledge** dùng một biến ghi **tổng góc đã quay** t: quay phải thì cộng 90, quay trái thì trừ 90. Khi t = 0, robot đang nhìn đúng hướng ban đầu nên cứ đi thẳng, không cần men tường. Gặp tường thì quay trái và bắt đầu men tường. Khi nào t trở về 0 thì **rời tường** đi thẳng tiếp. Đi trọn một vòng quanh đảo thì tổng góc quay là ±360° chứ không phải 0, nên robot không nhầm vòng kín với đường thẳng.\n\n'
                    'Nhờ vậy robot luôn thoát khỏi mọi hòn đảo và tới được tường bao. Từ đó nó men theo tường bao, và lối ra nằm sát tường bao nên thế nào cũng gặp.\n\n'
                    'Nói với học sinh: bạn đi lạc trong rừng và có la bàn. Bạn quyết định luôn đi về hướng Bắc. Gặp hồ thì men theo bờ hồ, nhưng cứ khi nào quay lại đúng hướng Bắc mà phía trước trống thì đi tiếp, không ở lại quanh hồ nữa.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'loiRa', 'moTa': 'Robot tới lối ra'}],
        'sao': [
            {'moTa': 'Robot tới được lối ra'},
            {'moTa': 'Không chạm tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 9 khối lệnh', 'dieuKien': [khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Chạy thử quy tắc bàn tay phải và nhìn đường đi. Robot quay phải nhiều hơn hay quay trái nhiều hơn sau mỗi vòng?',
                      'Tạo biến **t** bằng 0. Mỗi lần quay phải thì tăng t thêm 90, mỗi lần quay trái thì tăng t thêm −90. Chỉ quay phải để thử khi **t khác 0**.',
                      'Lời giải 9 khối: đặt t = 0; **lặp mãi** { **nếu** t ≠ 0 { quay phải 90; tăng t 90 }; **lặp cho đến khi** khoảng cách > 25 { quay trái 90; tăng t −90 }; đi tới 40 }.'),
        'thoiGianToiDa': 600,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi, quay xe để nhìn từng hướng. Con quay trên nắp giữ cho mỗi lần quay đúng 90°, nên biến đếm góc khớp với hướng thật của xe.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#6d4c41'}},
        'chuongTrinh': [['datBien', 't', 0], ['lapMai', [
            ['neu', ['!=', ['bien', 't'], 0], [['phai', 90], ['tangBien', 't', 90]]],
            ['lapDen', ['>', ['kc'], 25], [['trai', 90], ['tangBien', 't', -90]]],
            ['di', 40]]]],
        'giaiThichCode': 'Biến t nhớ tổng góc đã quay. Khi t bằng 0 xe cứ đi thẳng theo hướng ban đầu. Khi t khác 0 xe men theo tường bên phải. Nhờ rời tường đúng lúc t về 0, xe không bị kẹt trong vòng kín.',
        'sao': 3,
        'thuBan': [0, 20, 42, 99],
    })


# ---------- 10. Gyro: Random Direction ----------
def huong_ngau_nhien():
    san = 'gears-gyro-random'
    san_treo(san, 'Đài quan sát giữa vực', 'Một đài vuông 50 cm treo trên vực. Bài dựng thêm một cây cầu hẹp theo hướng ngẫu nhiên. Gốc tọa độ (0, 0) ở tâm đài.', [(0, 0)], (150, 158, 172), 49)
    duong = os.path.join(GOC, 'san', san, 'world.json')
    d = json.load(open(duong, encoding='utf8'))
    d['options']['imageScale'] = 2
    luu('san/%s/world.json' % san, d)

    def ban(goc):
        s, c = math.sin(math.radians(goc)), math.cos(math.radians(goc))
        def tai(r):
            return round(r * s, 2), round(r * c, 2)
        cau, tru, dau = tai(70), tai(118), tai(90)
        return {'vatThe': [
            {'type': 'box', 'position': [cau[0], cau[1], -5.15], 'size': [36, 110, 10], 'rotationMode': 'degrees', 'rotation': [0, goc, 0], 'color': '#B08D57',
             'physicsOptions': {'friction': 1}, 'receiveShadows': True, 'castShadows': False},
            {'type': 'cylinder', 'position': [dau[0], dau[1], -0.08], 'size': [0.1, 24], 'color': '#22C55E', 'physicsOptions': False, 'castShadows': False, 'receiveShadows': False},
            {'type': 'box', 'position': [tru[0], tru[1], 5], 'size': [60, 6, 20], 'rotationMode': 'degrees', 'rotation': [0, goc, 0], 'color': '#C62828', 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False},
        ], 'vung': {'dich': {'x': dau[0], 'y': dau[1]}}}
    luu_bai('06-gyro/03-tim-cau-huong-ngau-nhien', san, {
        'tieuDe': 'Tìm cây cầu bị giấu hướng', 'tieuDeEn': 'Find the hidden bridge', 'thuTu': 30, 'nguonGoc': nguon('Gyro: Random Direction'),
        'soDo': ['khoangCach', 'quayThan'], 'hienTiaDo': True,
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 0, 'y': 0, 'rong': 270, 'dai': 270},
        'bienThe': [ban(g) for g in (75, 110, 145, 200, 235, 290)],
        'vung': {'dich': vung(0, 90, 24, ten='vòng tròn xanh cuối cầu', tenEn='green circle at the end of the bridge', an=True)},
        'deBai': 'Robot đứng giữa một cái đài treo trên vực. Có **một cây cầu hẹp** dẫn ra ngoài, cuối cầu có một **bức tường đỏ** rộng **60 cm**. Mỗi lần bấm Chạy, cầu nằm ở một **hướng khác**, không bao giờ nằm ngay trước mặt robot.\n\n'
                 'Hãy cho robot quay tìm bức tường bằng **cảm biến khoảng cách**, ngắm cho **thật chính giữa** tường, rồi đi tới **90 cm** để dừng trong vòng tròn xanh.\n\n'
                 'Cầu chỉ rộng **36 cm**. Dừng quay ngay khi vừa thấy tường thì mũi robot mới chỉ vào **mép** tường, robot sẽ đi lệch và rơi.',
        'nguyenLi': 'Bức tường rộng nên robot "thấy" nó trong cả một khoảng góc. Từ tâm đài, tường ở xa 115 cm và rộng 60 cm, mép tường lệch khỏi tâm tường một góc α với tan α = 30 : 115, tức khoảng 15°. Chùm siêu âm lại tỏa rộng như ánh đèn pin nên robot còn thấy mép tường sớm hơn vài độ nữa.\n\n'
                    'Bức tường và chùm tia đều **đối xứng**, nên góc lúc bắt đầu thấy (a) và góc lúc vừa hết thấy (b) nằm cách đều hai bên hướng của tâm tường. Hướng cần tìm là **trung bình cộng** (a + b) : 2, tức đường phân giác của góc quét. Con quay cho biết a và b. Đang ở góc b, robot chỉ cần quay ngược lại một nửa góc quét: (b − a) : 2.\n\n'
                    'Vì sao phải ngắm chuẩn? Lệch α độ thì sau quãng đường d robot lệch ngang d·sin α. Đi 90 cm mà lệch 15° là lệch hơn 23 cm, trong khi từ giữa cầu ra mép chỉ có 18 cm.\n\n'
                    'Nói với học sinh: nhắm mắt và quơ tay tìm cái tủ. Bạn ghi nhớ lúc tay vừa chạm tủ và lúc tay vừa rời tủ, giữa hai chỗ đó chính là tâm tủ.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trong vòng tròn xanh ở cuối cầu'}],
        'sao': [
            {'moTa': 'Qua cầu và dừng trong vòng tròn xanh'},
            {'moTa': 'Dùng góc quay của con quay, không chạm tường', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_goc_quay', 'tenKhoi': 'góc quay đo bởi con quay'}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 8 khối lệnh', 'dieuKien': [khoi_toi_da(8)]},
        ],
        'goiY': goi_y('Bật "Hiện tia đo" và cho robot quay chậm. Lúc cảm biến vừa thấy tường, mũi robot đã chỉ đúng vào tường chưa?',
                      'Quay chậm sang phải. **Chờ đến khi** khoảng cách < 150 thì ghi góc quay vào biến **a**. Tiếp tục **chờ đến khi** khoảng cách > 150 thì dừng. Tâm tường nằm giữa hai góc đó.',
                      'Lời giải 8 khối: đặt tốc độ 15; xoay phải; chờ khoảng cách < 150; đặt a = góc quay; chờ khoảng cách > 150; dừng; **quay trái (góc quay − a) : 2**; đi tới 90.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe siêu âm mũi và con quay',
        'giaiThichXe': 'Siêu âm trên giá phía mũi quét tìm tường, con quay trên nắp đo góc lúc bắt đầu thấy và lúc hết thấy tường.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#c62828'}},
        'chuongTrinh': [['toc', 15], ['xoay', 'PHAI'], ['cho', ['<', ['kc'], 150]], ['datBien', 'a', ['goc']], ['cho', ['>', ['kc'], 150]], ['dung'],
                        ['trai', ['/', ['-', ['goc'], ['bien', 'a']], 2]], ['di', 90]],
        'giaiThichCode': 'Xe quay chậm sang phải, ghi góc a khi vừa thấy tường và dừng khi vừa hết thấy. Quay ngược lại nửa góc quét thì mũi xe chỉ đúng tâm tường, rồi xe đi 90 cm trên cầu.',
        'sao': 3,
    })


if __name__ == '__main__':
    for f in (dungeon_2, dungeon_5, loops_6, loops_7, conditions_9b, conditions_12, abstraction_5, forklift_1, me_cung_vong_kin, huong_ngau_nhien):
        f()
