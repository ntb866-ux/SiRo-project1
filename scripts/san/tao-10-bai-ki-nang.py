# Sinh 10 bài, mỗi bài dạy một kĩ năng chưa bài nào khác dạy:
#   vòng lặp lồng nhau, chờ đúng lúc, chờ đèn đổi màu, biến tăng dần, hai bánh khác tốc độ, khối tự tạo,
#   tìm giá trị lớn nhất, điều khiển tỉ lệ, đo độ dài bằng cách đếm, xe nâng nam châm.
# Chạy: python3 scripts/san/tao-10-bai-ki-nang.py   (cần Pillow)
# Ảnh thumb của các bài do scripts/san/chup-thumb-bai.js chụp (xe trên sân), không sinh ở đây.
#
# Hai bài số 8 và quái vật tuần tra dùng tọa độ ô của map GEARS loops-5b và dungeon-3 (GPL v3). Ảnh sân tự vẽ.
# Mô hình: KayKit Dungeon (CC0), Quaternius Cute Monsters (CC0), Kenney Car Kit (CC0), có sẵn trong public/models.
import importlib.util, json, math, os
from PIL import Image, ImageDraw

_dd = importlib.util.spec_from_file_location('gears5', os.path.join(os.path.dirname(__file__), 'tao-5-bai-gears.py'))
g5 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(g5)
GOC, O, XE_GYRO, LAP = g5.GOC, g5.O, g5.XE_GYRO, g5.LAP
luu, vung, san_treo, xe_gon = g5.luu, g5.vung, g5.san_treo, g5.xe_gon
CAN_LAP = {'loai': 'dungKhoi', 'khoi': LAP, 'tenKhoi': 'lặp lại'}
SA_MUI = {'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}


def khoi_toi_da(n):
    return {'loai': 'soKhoiToiDa', 'khoi': n}


def goi_y(dau, *sau):
    return [dau] + [{'noiDung': s, 'moSauLanThu': i + 1} for i, s in enumerate(sau)]


def luu_bai(ma, san, bai, mau, anh=None):
    dau = {k: bai.pop(k) for k in ('tieuDe', 'tieuDeEn', 'thuTu', 'nguonGoc') if k in bai}
    luu('thu-thach/%s.json' % ma, dict(dau, san=san, anhBai=anh or 'san/%s/thumb.png' % san, robot='co-ban',
                                       cheDo=bai.pop('cheDo', 'co-ban'), **bai))
    luu('code-mau/%s.json' % ma, dict({'bai': ma}, **mau))
    print('Xong:', ma)


def san_phang(san, ten, mo_ta, im, cm_moi_px, wall=True):
    """im: ảnh nền; GEARS: 1 px = 0,1 cm × imageScale."""
    thu = os.path.join(GOC, 'san', san)
    os.makedirs(thu, exist_ok=True)
    im.save(os.path.join(thu, 'nen.png'))
    g5.san_phang(san, ten, mo_ta, 'san-robot-ao/san/%s/nen.png' % san, round(cm_moi_px * 10, 3))
    if not wall:
        duong = os.path.join(GOC, 'san', san, 'world.json')
        d = json.load(open(duong, encoding='utf8'))
        d['options']['wall'] = False
        luu('san/%s/world.json' % san, d)


class Ve:
    """Vẽ nền theo tọa độ sân (cm, gốc ở tâm, y hướng lên)."""
    def __init__(self, rong, dai, nen, k=5):
        self.k, self.rong, self.dai = k, rong, dai
        self.im = Image.new('RGB', (int(rong * k), int(dai * k)), nen)
        self.d = ImageDraw.Draw(self.im)

    def p(self, x, y):
        return ((x + self.rong / 2) * self.k, (self.dai / 2 - y) * self.k)

    def hop(self, x, y, rong, dai, mau):
        a, b = self.p(x - rong / 2, y + dai / 2), self.p(x + rong / 2, y - dai / 2)
        self.d.rectangle([a[0], a[1], b[0] - 1, b[1] - 1], fill=mau)

    def luoi(self, o, mau, day=0.4):
        n = int(self.rong / 2 // o)
        for i in range(-n, n + 1):
            self.hop(i * o, 0, day, self.dai, mau)
        n = int(self.dai / 2 // o)
        for i in range(-n, n + 1):
            self.hop(0, i * o, self.rong, day, mau)


def mo_hinh(tep, x, y, cao, ti_le, xoay, vat_li='fixed', hoat_hinh=None):
    m = {'type': 'model', 'position': [x, y, round(cao / 2, 2)], 'rotationMode': 'degrees', 'rotation': [0, xoay, 0],
         'modelURL': 'models/' + tep, 'modelScale': ti_le, 'physicsOptions': vat_li,
         'receiveShadows': False, 'castShadows': False}
    if hoat_hinh:
        m['modelAnimation'] = hoat_hinh
    return m


def hop(x, y, rong, dai, cao, mau, vat_li='fixed', z0=0, **them):
    return dict({'type': 'box', 'position': [x, y, z0 + cao / 2], 'size': [rong, dai, cao], 'color': mau, 'physicsOptions': vat_li}, **them)


# ---------- 1. Vòng lặp lồng nhau: hình số 8 ----------
def hinh_so_8():
    san = 'gears-loops-5b'
    san_treo(san, 'Con đường hình số 8', 'Mười lăm ô 25 cm treo trên vực, xếp thành hai vòng vuông cạnh 50 cm chung một góc. Gốc tọa độ (0, 0) ở ô chung, cũng là ô xuất phát.',
             [(0, 0), (0, 25), (0, 50), (25, 50), (50, 50), (50, 25), (50, 0), (25, 0),
              (0, -25), (0, -50), (-25, -50), (-50, -50), (-50, -25), (-50, 0), (-25, 0)], (126, 146, 176), 31)
    xu = [(0, 25), (50, 50), (25, 0), (0, -25), (-50, -50), (-25, 0)]
    v = {'xu%d' % (i + 1): vung(x, y, 14, ten='đồng xu %d' % (i + 1), tenEn='coin %d' % (i + 1), an=True) for i, (x, y) in enumerate(xu)}
    v['nha'] = vung(0, 0, ten='ô xuất phát', tenEn='start tile', mau='lam')
    luu_bai('08-thu-thach-co-ban/loops-5b-hinh-so-8', san, {
        'tieuDe': 'Sáu đồng xu trên hình số 8', 'tieuDeEn': 'Six coins on a figure eight', 'thuTu': 68,
        'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Loops: Repeat 5b" (GPL v3).',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 0, 'y': 0, 'rong': 140, 'dai': 140},
        'vatThe': [g5.mo_hinh('coin.gltf.glb', x, y, 10, 20, 0, False) for x, y in xu],
        'vatPham': [{'vung': 'xu%d' % (i + 1), 'vatThe': i} for i in range(6)],
        'vung': v,
        'deBai': 'Con đường treo trên vực có dạng **số 8**: hai vòng vuông, tâm hai góc kề nhau cách nhau **50 cm**, dính nhau ở một góc. Robot đứng ngay **góc chung**, mặt hướng **lên trên**. Trên đường có **6 đồng xu**.\n\n'
                 'Nhặt đủ sáu đồng xu mà không rơi, rồi dừng ở ô xuất phát (ô lam).\n\n'
                 'Thử tìm cách viết chỉ với **5 khối**. Gợi ý nằm ở câu hỏi: đi xong vòng thứ nhất, robot cần làm gì để vòng thứ hai **giống hệt** vòng thứ nhất?',
        'nguyenLi': 'Hình số 8 ở đây có **đối xứng tâm**: quay cả hình 180° quanh góc chung thì hình trùng với chính nó, vòng trên bên phải thành vòng dưới bên trái. Vì vậy nếu robot quay 180° tại góc chung, đường đi trước mặt nó giống hệt đường đi lúc đầu, và **cùng một đoạn chương trình** dùng lại được.\n\n'
                    'Chương trình có hai tầng lặp. Vòng lặp **trong** đi hết một hình vuông (4 lần). Vòng lặp **ngoài** làm việc đó 2 lần, mỗi lần kết thúc bằng một cú quay 180°. Số lần chạy của khối nằm trong cùng là **tích** 2 × 4 = 8. Tổng góc quay là 2 × (4 × 90° + 180°) = 1080°, đúng ba vòng, nên cuối cùng robot lại nhìn lên trên.\n\n'
                    'Nói với học sinh: một ngày trên đồng hồ có 24 lần kim phút quay hết vòng, mỗi vòng lại có 60 phút nhỏ. Vòng lặp nhỏ nằm trong vòng lặp lớn cũng như phút nằm trong giờ.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['xu%d' % (i + 1) for i in range(6)], 'theoThuTu': False, 'moTa': 'Nhặt đủ sáu đồng xu'}],
        'sao': [
            {'moTa': 'Nhặt đủ sáu đồng xu'},
            {'moTa': 'Về dừng ở ô xuất phát', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'nha'}]},
            {'moTa': 'Lặp trong lặp: tối đa 5 khối lệnh', 'dieuKien': [CAN_LAP, khoi_toi_da(5)]},
        ],
        'goiY': goi_y('Đi một vòng vuông thì dùng vòng lặp nào? Sau vòng đó robot đứng ở đâu và nhìn về hướng nào?',
                      'Đi xong vòng thứ nhất, robot về góc chung và lại nhìn lên trên. Muốn vòng thứ hai cũng là "đi 50, quay phải 90" thì robot phải nhìn xuống dưới.',
                      'Lời giải 5 khối: **lặp lại 2 lần** { **lặp lại 4 lần** { đi tới 50 cm, quay phải 90 độ }, quay phải 180 độ }.'),
        'thoiGianToiDa': 120,
    }, dict(g5.XE_GON, xe=xe_gon('#0277bd'),
            chuongTrinh=[['lap', 2, [['lap', 4, [['di', 50], ['phai', 90]]], ['phai', 180]]]],
            giaiThichCode='Vòng lặp trong đi hết một hình vuông. Vòng lặp ngoài làm việc đó hai lần, giữa hai lần quay 180° để hình vuông thứ hai nằm ở phía đối diện.',
            sao=3))


# ---------- 2. Chờ đúng lúc: quái vật tuần tra ----------
def quai_vat():
    san = 'gears-dungeon-3'
    san_treo(san, 'Ngã ba quái vật', 'Năm ô 25 cm thẳng hàng treo trên vực, có một nhánh ngang bên phải ở ô thứ ba. Gốc tọa độ (0, 0) ở ô xuất phát.',
             [(0, 0), (0, 25), (0, 50), (0, 75), (0, 100), (25, 50), (50, 50)], (150, 118, 132), 32)
    di = [[0, 50, 50, 180], [3, 50, 50, 180], [4, 0, 50, 180], [5, 0, 50, 180], [6, 50, 50, 180], [7, 50, 50, 180]]
    luu_bai('08-thu-thach-co-ban/dungeon-3-quai-vat-tuan-tra', san, {
        'tieuDe': 'Lách qua quái vật tuần tra', 'tieuDeEn': 'Slip past the patrolling monster', 'thuTu': 54,
        'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Dungeon 3" (GPL v3).',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'dayVuc': -15, 'khungNhin': {'x': 15, 'y': 50, 'rong': 150, 'dai': 150},
        'vatThe': [mo_hinh('Quaternius - Cute Monsters/Ghost.glb', 50, 50, 13, 8, 180, 'fixed', 'Walk')],
        'chuyenDong': [{'vatThe': 0, 'diem': di, 'lap': True, 'lechPha': 0}],
        'bienThe': [{'chuyenDong': [{'vatThe': 0, 'diem': di, 'lap': True, 'lechPha': p}]} for p in (0, 1.6, 2.6, 4.4)],
        'vung': {'dich': vung(0, 100, ten='ô đích xanh', tenEn='green goal tile', mau='xanh')},
        'deBai': 'Con đường thẳng treo trên vực dẫn tới **ô đích xanh**. Một con **quái vật ma** bay lượn, tuần tra từ nhánh bên phải: cứ mỗi **7 giây** nó lao ra chắn giữa đường, đứng 1 giây rồi quay về.\n\n'
                 'Hãy đưa robot tới ô đích mà **không đụng quái vật** và không rơi. Mỗi lần bấm Chạy, quái vật ở một chỗ khác trong lượt tuần tra, nên chờ sẵn một số giây cố định là không an toàn.\n\n'
                 'Quan sát vài lượt tuần tra trước khi viết chương trình: lúc nào là lúc còn **nhiều thời gian nhất** để băng qua?',
        'nguyenLi': 'Chuyển động của quái vật là **tuần hoàn** với chu kì T = 7 s. Trong mỗi chu kì, giữa đường bị chắn khoảng 2 s và trống khoảng 5 s. Robot cần khoảng 3 đến 4 s để băng qua, vẫn vừa trong 5 s đó, nhưng chỉ khi xuất phát **ngay lúc quái vật vừa đi**.\n\n'
                    'Thấy đường trống chưa đủ, vì không biết nó đã trống bao lâu. Thời điểm an toàn là lúc trạng thái **đổi** từ "bị chắn" sang "trống". Trong điện tử, đây là bắt **sườn** của tín hiệu thay vì đọc mức của tín hiệu. Chương trình cần hai lần chờ: chờ thấy quái vật, rồi chờ nó đi khỏi. Lần chờ thứ nhất làm robot **đồng bộ** với chu kì của quái vật.\n\n'
                    'Nói với học sinh: bạn muốn qua cửa xoay hoặc nhảy vào dây đang quay. Bạn không nhảy vào lúc thấy trống, mà đợi dây vừa quất qua trước mặt rồi mới nhảy, vì lúc đó còn lâu dây mới quay lại.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trên ô đích xanh'}, {'loai': 'khongChamTuong', 'moTa': 'Không đụng quái vật'}],
        'sao': [
            {'moTa': 'Tới ô đích, không đụng quái vật'},
            {'moTa': 'Dùng cảm biến khoảng cách để chọn lúc đi', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'wait_until', 'tenKhoi': 'chờ đến khi'}]},
            {'moTa': 'Tối đa 3 khối lệnh', 'dieuKien': [khoi_toi_da(3)]},
        ],
        'goiY': goi_y('Bật "Hiện tia đo" và xem số đo khoảng cách khi quái vật đứng giữa đường, rồi khi nó đi khỏi.',
                      'Nếu chỉ chờ "đường trống" rồi đi, có lượt quái vật sắp lao ra ngay sau đó. Bạn cần biết chắc quái vật **vừa mới đi**.',
                      'Lời giải 3 khối: **chờ đến khi** ⟨khoảng cách < 40⟩, **chờ đến khi** ⟨khoảng cách > 40⟩, **đi tới 100 cm**.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi nhìn thẳng ra trước. Từ ô xuất phát, nó thấy quái vật khi quái vật đứng giữa đường. Con quay trên nắp giúp xe đi thẳng.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#ad1457'}},
        'chuongTrinh': [['cho', ['<', ['kc'], 40]], ['cho', ['>', ['kc'], 40]], ['di', 100]],
        'giaiThichCode': 'Chờ tới khi thấy quái vật chắn trước mặt, rồi chờ tới khi nó vừa đi khỏi. Lúc đó đường còn trống khoảng 5 giây, đủ để đi hết 100 cm.',
        'sao': 3,
    })


# ---------- 3. Chờ môi trường đổi: đèn giao thông ----------
def den_giao_thong():
    san = 'pho-hai-den'
    v = Ve(150, 220, (118, 158, 96))
    v.hop(0, 0, 40, 220, (74, 78, 86))
    for y in (-20, 50):
        v.hop(0, y, 150, 34, (74, 78, 86))
        for i in range(-7, 8):          # vạch giữa đường ngang
            if abs(i * 10) > 22:
                v.hop(i * 10, y, 5, 1, (236, 236, 236))
    for y in range(-105, 110, 10):
        if not any(abs(y - c) < 45 and -48 < y - c < 20 for c in (-20, 50)):
            v.hop(0, y, 1.2, 5, (236, 236, 236))
    san_phang(san, 'Phố hai đèn giao thông', 'Đường thẳng rộng 40 cm cắt hai đường ngang, sân 150 cm × 220 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    den = [(-50, 'quaDuong1'), (20, 'quaDuong2')]
    vat = []
    for y, _ in den:
        vat += [hop(0, y, 24, 24, 0.1, '#D92C2C', False, castShadows=False, receiveShadows=False),
                hop(25, y + 8, 1.6, 1.6, 16, '#3A3F47'), hop(25, y + 8, 5, 4, 5, '#D92C2C', z0=16)]
    def dat(a, b):
        return [{'vatThe': [0, 2], 'vung': 'quaDuong1', 'xanhLuc': a}, {'vatThe': [3, 5], 'vung': 'quaDuong2', 'xanhLuc': b}]
    luu_bai('03-cam-bien-mau/09-den-giao-thong', san, {
        'tieuDe': 'Qua hai ngã tư có đèn', 'tieuDeEn': 'Two traffic lights', 'thuTu': 25,
        'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': -90, 'goc': 0},
        'vatThe': vat, 'den': dat(6, 14),
        'bienThe': [{'den': dat([4, 6], [9, 12])}, {'den': dat([8, 10], [18, 20])}, {'den': dat([1, 2], [14, 17])}, {'den': dat([5, 7], [6, 8])}],
        'vung': {
            'quaDuong1': vung(0, -16, 60, 26, ten='ngã tư 1', tenEn='crossing 1', an=True),
            'quaDuong2': vung(0, 54, 60, 26, ten='ngã tư 2', tenEn='crossing 2', an=True),
            'dich': vung(0, 90, 30, 26, ten='điểm đến (ô lam)', tenEn='destination (blue)', mau='lam'),
        },
        'deBai': 'Robot chạy trên phố và phải qua **hai ngã tư**. Trước mỗi ngã tư có một **ô đèn** trên mặt đường: **đỏ** là phải chờ, **xanh lá** là được đi. Tâm ô đèn thứ nhất cách robot **40 cm**, tâm ô đèn thứ hai cách ô thứ nhất **70 cm**, điểm đến cách ô thứ hai **70 cm**.\n\n'
                 'Mỗi lần bấm Chạy, thời điểm đèn chuyển xanh lại **khác nhau**. Có khi robot tới nơi thì đèn đã xanh sẵn. Hãy tới **điểm đến** mà không vượt đèn đỏ lần nào.',
        'nguyenLi': 'Ở các bài màu trước, màu trên sân đứng yên và robot di chuyển để đọc nó. Bài này ngược lại: robot **đứng yên** trên ô đèn còn **màu thay đổi theo thời gian**. Khối "chờ đến khi" hỏi cảm biến liên tục, nhiều lần mỗi giây, và chỉ cho chạy tiếp khi câu trả lời là đúng. Cách này gọi là **thăm dò** (polling).\n\n'
                    'Cảm biến màu chiếu ánh sáng trắng rồi đo riêng phần đỏ, lục, lam phản xạ lại. Mặt đỏ phản xạ chủ yếu ánh sáng đỏ, mặt xanh lá phản xạ chủ yếu ánh sáng lục, nên khi đèn đổi màu, tỉ lệ ba phần này đổi theo.\n\n'
                    '"Chờ 5 giây" là điều khiển **theo thời gian** (vòng hở): đúng hay sai phụ thuộc may rủi. "Chờ đến khi thấy xanh" là điều khiển **theo sự kiện** (vòng kín): đúng với mọi thời điểm, và nếu đèn đã xanh thì không tốn giây nào.\n\n'
                    'Nói với học sinh: bạn đứng ở vạch dừng và nhìn đèn. Bạn không nhắm mắt đếm tới năm rồi đi, mà nhìn cho tới khi đèn xanh.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở điểm đến'}, {'loai': 'khongVuotDenDo', 'moTa': 'Không vượt đèn đỏ'}],
        'sao': [
            {'moTa': 'Tới điểm đến, không vượt đèn đỏ'},
            {'moTa': 'Dùng cảm biến màu để biết đèn đã xanh', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'thấy màu'}]},
            {'moTa': 'Tối đa 5 khối lệnh', 'dieuKien': [khoi_toi_da(5)]},
        ],
        'goiY': goi_y('Robot dừng ở đâu thì cảm biến màu dưới gầm nằm đúng trên ô đèn?',
                      'Đi tới giữa ô đèn, rồi dùng **chờ đến khi** ⟨thấy màu xanh lá⟩. Nếu đèn đã xanh sẵn thì khối này cho qua ngay.',
                      'Lời giải 5 khối: đi tới 40 cm; **lặp lại 2 lần** { **chờ đến khi** ⟨thấy xanh lá⟩, đi tới 70 cm }.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Một cảm biến màu dưới gầm, giữa hai bánh, nằm đúng trên ô đèn khi xe dừng ở giữa ô. Con quay trên nắp giúp xe đi thẳng giữa làn đường.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#f9a825'}},
        'chuongTrinh': [['di', 40], ['lap', 2, [['cho', ['mau', 'GIUA', 'GREEN']], ['di', 70]]]],
        'giaiThichCode': 'Đi 40 cm tới ô đèn thứ nhất. Sau đó hai lần: chờ tới khi ô dưới xe thành màu xanh lá rồi đi 70 cm. Lần thứ nhất đưa xe qua ngã tư tới ô đèn thứ hai, lần thứ hai đưa xe tới điểm đến.',
        'sao': 3,
    })


# ---------- 4. Biến tăng dần: xoắn ốc vuông ----------
XE_VE = {
    'tenXe': 'Xe vẽ: bút ở tâm quay và con quay',
    'giaiThichXe': 'Bút vẽ cắm ngay dưới điểm giữa trục hai bánh, là tâm quay của xe, nên khi quay tại chỗ ngòi bút đứng yên và góc của hình vẽ nhọn. Con quay trên nắp mạch chủ giúp đi thẳng, quay đúng góc.',
}


def xe_ve(son):
    return {'but': True, 'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': son}}


def xoan_oc():
    n = 10
    buoc = []
    for i in range(1, n + 1):
        buoc += [['di', 10 * i], ['phai', 90]]
    luu_bai('07-but-ve/05-xoan-oc-vuong', 'luoi-toa-do', {
        'tieuDe': 'Vẽ xoắn ốc vuông', 'tieuDeEn': 'Draw a square spiral', 'thuTu': 50,
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'hinhMau': {'xoanOc': {'buoc': buoc}},
        'deBai': 'Hình mẫu là một đường **xoắn ốc vuông** bắt đầu từ tâm sân. Cạnh thứ nhất dài **10 cm**, mỗi cạnh sau dài hơn cạnh trước **10 cm**, cạnh thứ mười dài **100 cm**. Sau mỗi cạnh robot **quay phải 90°**.\n\n'
                 'Hãy hạ bút và vẽ chồng khít lên hình mẫu. Viết từng cạnh thì cần hơn 20 khối. Bạn có thể vẽ cả hình với **6 khối**, nếu độ dài cạnh là một **biến**.',
        'nguyenLi': 'Độ dài các cạnh 10, 20, 30, … 100 là một **cấp số cộng** có công sai 10. Trong vòng lặp, hai việc giữ nguyên là "đi" và "quay 90°", chỉ có độ dài thay đổi. Phần thay đổi được cất vào **biến**: mỗi vòng dùng giá trị hiện tại rồi tăng nó lên cho vòng sau.\n\n'
                    'Tổng quãng đường là tổng của cấp số cộng: (10 + 100) × 10 : 2 = **550 cm**. Nếu quên tăng biến, robot vẽ đi vẽ lại một hình vuông cạnh 10 cm. Nếu tăng 5 thay vì 10, các vòng xoắn sít lại một nửa: công sai quyết định khoảng cách giữa hai vòng kề nhau (ở đây là 20 cm).\n\n'
                    'Nói với học sinh: biến giống như tờ giấy nhớ ghi số bước cần đi. Đi xong một cạnh, bạn gạch số cũ, viết số mới lớn hơn 10, rồi đi cạnh kế theo số mới.',
        'mucTieu': [{'loai': 'veGiongMau', 'mau': 'xoanOc', 'saiSo': 4, 'phu': 90, 'chinhXac': 90, 'moTa': 'Vẽ chồng khít lên đường xoắn ốc'}],
        'sao': [
            {'moTa': 'Vẽ được đường xoắn ốc trùng hình mẫu'},
            {'moTa': 'Dùng vòng lặp và một biến', 'dieuKien': [CAN_LAP, {'loai': 'dungKhoi', 'khoi': ['math_change', 'variables_set'], 'tenKhoi': 'biến (đặt hoặc tăng)'}]},
            {'moTa': 'Tối đa 6 khối lệnh', 'dieuKien': [khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Ghi ra giấy độ dài ba cạnh đầu. Từ cạnh này sang cạnh sau, số nào đổi và số nào giữ nguyên?',
                      'Tạo biến **canh**, đặt bằng 10 trước vòng lặp. Trong vòng lặp, khối "đi tới … cm" nhận biến **canh** thay cho con số.',
                      'Lời giải 6 khối: hạ bút; đặt **canh** = 10; **lặp lại 10 lần** { đi tới **canh** cm, quay phải 90 độ, tăng **canh** thêm 10 }.'),
        'thoiGianToiDa': 180,
    }, dict(XE_VE, xe=xe_ve('#6a1b9a'),
            chuongTrinh=[['but'], ['datBien', 'canh', 10], ['lap', 10, [['di', ['bien', 'canh']], ['phai', 90], ['tangBien', 'canh', 10]]]],
            giaiThichCode='Biến "canh" giữ độ dài của cạnh sắp vẽ. Mỗi vòng lặp đi đúng độ dài đó, quay phải 90° rồi tăng biến thêm 10 cho cạnh sau.',
            sao=3), anh='san/luoi-toa-do/thumb-xoan-oc.png')


# ---------- 5. Hai bánh khác tốc độ: đường tròn ----------
def duong_tron():
    R = 40
    net = [[round(-R * math.cos(math.radians(a)), 2), round(R * math.sin(math.radians(a)), 2)] for a in range(0, 361, 5)]
    luu_bai('07-but-ve/06-duong-tron-ban-kinh-40', 'luoi-toa-do', {
        'tieuDe': 'Vẽ đường tròn bán kính 40 cm', 'tieuDeEn': 'Draw a circle of radius 40 cm', 'thuTu': 60,
        'soDo': ['quayThan'],
        'viTriBatDau': {'x': -R, 'y': 0, 'goc': 0},
        'vung': {'xuatPhat': vung(-R, 0, 16, ten='điểm xuất phát', tenEn='start point', mau='xanh')},
        'hinhMau': {'tron': {'net': [net]}},
        'deBai': 'Các hình trước đều có góc nhọn. Lần này robot phải vẽ một **đường tròn** bán kính **40 cm**, tâm ở giữa sân. Robot đứng ở mép trái đường tròn, nhìn lên trên, và phải **vừa đi vừa rẽ phải**.\n\n'
                 'Khối "đi … cm" và "quay … độ" không làm được điều đó. Hãy dùng khối **chạy bánh trái … bánh phải …** với hai tốc độ khác nhau. Khoảng cách giữa hai bánh xe là **11,4 cm**. Hãy **tính** tỉ số hai tốc độ, đừng dò mò.',
        'nguyenLi': 'Khi xe đi theo cung tròn, hai bánh vẽ hai đường tròn **cùng tâm**. Bánh ngoài (trái) có bán kính R + d/2 = 40 + 5,7 = 45,7 cm, bánh trong (phải) có bán kính R − d/2 = 34,3 cm. Hai bánh quay hết vòng trong **cùng thời gian**, tức là cùng tốc độ góc ω, mà v = ω·r, nên\n\n'
                    '**v trái : v phải = 45,7 : 34,3 ≈ 1,33 = 4 : 3**.\n\n'
                    'Chọn 60 % và 45 % là đúng tỉ số này. Chọn 40 % và 30 % cũng cho cùng đường tròn, chỉ chậm hơn: **tỉ số** quyết định bán kính, **độ lớn** quyết định thời gian. Hai bánh bằng nhau thì R lớn vô hạn (đi thẳng); một bánh đứng yên thì R = d/2.\n\n'
                    'Đi hết đường tròn thì thân xe cũng quay đúng 360°, nên con quay cho biết lúc nào dừng.\n\n'
                    'Nói với học sinh: hai bạn nắm hai đầu cây gậy và đi vòng quanh cột cờ. Bạn ở ngoài phải bước nhanh hơn thì gậy mới luôn thẳng hướng cột. Xe đi vòng cũng vậy, bánh ngoài phải chạy nhanh hơn.',
        'mucTieu': [{'loai': 'veGiongMau', 'mau': 'tron', 'saiSo': 4, 'phu': 90, 'chinhXac': 90, 'moTa': 'Vẽ chồng khít lên đường tròn bán kính 40 cm'}],
        'sao': [
            {'moTa': 'Vẽ được đường tròn trùng hình mẫu'},
            {'moTa': 'Dừng lại ở điểm xuất phát, mặt nhìn lên trên', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'xuatPhat'}, {'loai': 'huongCuoi', 'goc': 0, 'saiSo': 12}]},
            {'moTa': 'Tối đa 4 khối lệnh', 'dieuKien': [khoi_toi_da(4)]},
        ],
        'goiY': goi_y('Vẽ hai đường tròn cùng tâm: một của bánh trái, một của bánh phải. Đường nào dài hơn?',
                      'Bán kính hai đường là 40 + 5,7 và 40 − 5,7. Tỉ số tốc độ bằng tỉ số hai bán kính, khoảng 4 : 3. Để biết khi nào đi hết vòng, xem **góc quay** của con quay.',
                      'Lời giải 4 khối: hạ bút; **chạy bánh trái 60 % bánh phải 45 %**; **chờ đến khi** ⟨góc quay > 357⟩; dừng.'),
        'thoiGianToiDa': 60,
    }, dict(XE_VE, xe=xe_ve('#00838f'),
            chuongTrinh=[['but'], ['banh', 60, 45], ['cho', ['>', ['goc'], 357]], ['dung']],
            giaiThichCode='Hai bánh chạy 60 % và 45 %, tỉ số 4 : 3 bằng tỉ số bán kính hai vết bánh, nên tâm xe đi trên đường tròn bán kính 40 cm. Con quay báo thân xe quay gần đủ 360° thì dừng.',
            sao=3), anh='san/luoi-toa-do/thumb-duong-tron.png')


# ---------- 6. Khối tự tạo: cánh đồng tua-bin gió ----------
def tua_bin():
    san = 'canh-dong-gio'
    v = Ve(200, 200, (225, 240, 219))
    v.luoi(25, (201, 224, 193))
    san_phang(san, 'Cánh đồng gió', 'Sân phẳng 200 cm × 200 cm nền xanh nhạt, lưới 25 cm. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    quat = [['ha'], ['lap', 3, [['di', 25], ['lui', 25], ['phai', 120]]], ['nhac']]
    buoc = quat + [['di', 75]] + quat + [['phai', 90], ['di', 100]] + quat
    ten = 'tua-bin'
    luu_bai('02-vong-lap/02-khoi-tu-tao-tua-bin-gio', san, {
        'tieuDe': 'Ba tua-bin gió', 'tieuDeEn': 'Three wind turbines', 'thuTu': 20,
        'viTriBatDau': {'x': -50, 'y': -37.5, 'goc': 0},
        'hinhMau': {'tuaBin': {'buoc': buoc[1:], 'mau': '#6f8f7a'}},     # bút của robot mẫu hạ sẵn
        'deBai': 'Trên cánh đồng có **ba tua-bin gió** giống hệt nhau, mỗi cái có 3 cánh dài **25 cm**, hai cánh kề nhau tạo góc **120°**. Robot đang đứng ở trục của tua-bin thứ nhất, nhìn lên trên. Tua-bin thứ hai ở phía trước **75 cm**. Từ đó **quay phải** và đi **100 cm** là tới tua-bin thứ ba.\n\n'
                 'Vẽ đủ ba tua-bin. Vì đoạn đường giữa các tua-bin khác nhau, một vòng lặp không gói được cả bài. Hãy dạy robot một lệnh mới: vào nhóm **Khối của tôi**, tạo khối **tua-bin**, đặt các lệnh vẽ một tua-bin vào đó, rồi **gọi** nó ba lần.\n\n'
                 'Nhớ **nhấc bút** khi đi từ chỗ này sang chỗ kia.',
        'nguyenLi': 'Khối tự tạo (hàm, chương trình con) đặt tên cho một nhóm lệnh để dùng lại ở nhiều chỗ. Vòng lặp chỉ dùng được khi các lần lặp nối tiếp nhau và **giống nhau hoàn toàn**; hàm dùng được cả khi giữa các lần gọi có việc khác xen vào.\n\n'
                    'Để ghép được ở mọi chỗ, hàm nên **trả robot về trạng thái lúc đầu**: đúng chỗ cũ, đúng hướng cũ, bút đã nhấc. Mỗi cánh đi tới 25 cm rồi lùi 25 cm nên độ dời bằng 0. Ba lần quay 120° cộng lại là 360° nên hướng không đổi. Nhờ vậy, nơi gọi không cần biết bên trong hàm làm gì.\n\n'
                    'Tua-bin gió thật cũng đặt ba cánh cách đều 120°. Ba vectơ dài bằng nhau, lệch nhau 120° thì có **tổng bằng 0**, nên trọng tâm của bộ cánh nằm đúng trên trục và trục không bị lắc khi quay.\n\n'
                    'Nói với học sinh: bạn khắc con dấu một lần rồi đóng lên giấy bao nhiêu chỗ cũng được. Muốn đổi hình, bạn chỉ sửa con dấu, không phải sửa từng chỗ đã đóng.',
        'mucTieu': [{'loai': 'veGiongMau', 'mau': 'tuaBin', 'saiSo': 4, 'phu': 90, 'chinhXac': 90, 'moTa': 'Vẽ chồng khít lên ba tua-bin'}],
        'sao': [
            {'moTa': 'Vẽ được ba tua-bin, không có nét thừa'},
            {'moTa': 'Tạo khối riêng và gọi nó ít nhất 3 lần', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': ['procedures_callnoreturn', 'procedures_callreturn'], 'toiThieu': 3, 'tenKhoi': 'gọi khối tự tạo'}]},
            {'moTa': 'Tối đa 12 khối lệnh', 'dieuKien': [khoi_toi_da(12)]},
        ],
        'goiY': goi_y('Vẽ một tua-bin trước đã. Mỗi cánh: đi tới rồi lùi về trục. Ba cánh cách đều thì mỗi lần quay bao nhiêu độ?',
                      'Khối **tua-bin** gồm: hạ bút; lặp 3 lần { đi tới 25, lùi 25, quay phải 120 }; nhấc bút. Vẽ xong, robot đứng đúng trục và nhìn đúng hướng cũ.',
                      'Chương trình chính: **tua-bin**; đi 75; **tua-bin**; quay phải 90, đi 100; **tua-bin**.'),
        'thoiGianToiDa': 180,
    }, dict(XE_VE, xe=xe_ve('#1565c0'),
            chuongTrinh=[['goi', ten], ['di', 75], ['goi', ten], ['phai', 90], ['di', 100], ['goi', ten],
                         ['dinhNghia', ten, [['but'], ['lap', 3, [['di', 25], ['lui', 25], ['phai', 120]]], ['nhacBut']]]],
            giaiThichCode='Khối "tua-bin" hạ bút, vẽ 3 cánh rồi nhấc bút, trả xe về đúng trục và đúng hướng cũ. Chương trình chính chỉ lo đi từ chỗ này sang chỗ kia và gọi khối đó ba lần.',
            sao=3))


# ---------- 7. Tìm giá trị lớn nhất: hướng trống nhất ----------
def huong_trong_nhat():
    san = 'phong-khoi'
    v = Ve(240, 240, (236, 232, 224))
    v.luoi(20, (222, 216, 205))
    san_phang(san, 'Phòng khói', 'Sân phẳng 240 cm × 240 cm có tường, lưới 20 cm. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    def ban(d):     # d: khoảng cách từ tâm phòng tới mặt vách theo hướng trên, phải, dưới, trái
        vt, i = [], d.index(max(d))
        for k, (dx, dy) in enumerate([(0, 1), (1, 0), (0, -1), (-1, 0)]):
            c = d[k] + 4
            vt.append(hop(dx * c, dy * c, 8 if dx else 70, 8 if dy else 70, 12, '#8D6E63'))
        dx, dy = [(0, 1), (1, 0), (0, -1), (-1, 0)][i]
        c = d[i] - 26
        return {'vatThe': vt, 'vung': {'dich': {'x': dx * c, 'y': dy * c}}}
    luu_bai('03-cam-bien-cham-khoang-cach/07-huong-trong-nhat', san, {
        'tieuDe': 'Tìm hướng trống nhất', 'tieuDeEn': 'Find the most open direction', 'thuTu': 70,
        'soDo': ['khoangCach'], 'hienTiaDo': True,
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'bienThe': [ban([48, 70, 42, 56]), ban([78, 84, 104, 74]), ban([60, 46, 52, 90]), ban([98, 66, 86, 80]), ban([50, 40, 64, 52])],
        'vung': {'dich': vung(0, 60, 36, ten='cuối lối trống nhất (ô xanh)', tenEn='end of the most open way (green)', mau='xanh')},
        'deBai': 'Robot kẹt giữa phòng đầy khói, bốn phía đều có **vách**, mỗi vách cách một khoảng khác nhau. Lối thoát nằm ở phía có vách **xa nhất**. Mỗi lần bấm Chạy, các vách đổi chỗ.\n\n'
                 'Hãy cho robot quay nhìn đủ **bốn phía**, nhớ xem phía nào xa nhất, quay về phía đó rồi đi tới ô xanh trước vách.\n\n'
                 'Không có con số ngưỡng nào dùng chung được: có phòng phía xa nhất chỉ **64 cm**, có phòng phía gần nhất đã **66 cm**. Robot phải **so sánh** các số đo với nhau.',
        'nguyenLi': 'Đây là thuật toán **tìm giá trị lớn nhất**. Robot chỉ có một mắt siêu âm nên đọc lần lượt bốn số, mỗi lúc chỉ thấy một số. Nó cần hai ô nhớ: **xaNhat** là số lớn nhất tính tới lúc này, và **huong** là góc quay lúc đọc được số đó. Gặp số lớn hơn thì ghi đè cả hai. Sau n lần đọc, ô nhớ chắc chắn chứa số lớn nhất, dù các số đến theo thứ tự nào.\n\n'
                    'Siêu âm đo khoảng cách bằng thời gian tiếng vọng: d = v·t/2, với v khoảng 343 m/s. Vách cách 60 cm cho tiếng vọng sau khoảng 3,5 mili giây. Con quay cộng dồn góc đã quay, nên góc lúc đọc là 0°, 90°, 180°, 270°, và "quay phải **huong** độ" đưa robot về đúng phía đó sau khi đã quay đủ một vòng.\n\n'
                    'Nói với học sinh: bạn đi dọc hàng bạn học để tìm người cao nhất. Bạn chỉ cần nhớ một người: gặp ai cao hơn thì đổi sang nhớ người đó. Đi hết hàng, người bạn đang nhớ là người cao nhất.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở ô xanh, cuối lối trống nhất'}],
        'sao': [
            {'moTa': 'Tới cuối lối trống nhất'},
            {'moTa': 'Không chạm vách', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 9 khối lệnh, có dùng biến', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'variables_set', 'tenKhoi': 'đặt biến'}, khoi_toi_da(9)]},
        ],
        'goiY': goi_y('Nếu bạn bịt mắt và chỉ được nghe đọc bốn số, mỗi lần một số, bạn cần nhớ gì để biết số nào lớn nhất?',
                      'Tạo hai biến **xaNhat** = 0 và **huong** = 0. Lặp 4 lần: nếu khoảng cách > **xaNhat** thì đặt **xaNhat** = khoảng cách và **huong** = góc quay; sau đó quay phải 90 độ.',
                      'Sau vòng lặp robot lại nhìn về hướng ban đầu. Kết thúc bằng: **quay phải huong độ**, rồi **đi tới (xaNhat − 10) cm**.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi, xe quay tại chỗ để nhìn bốn phía. Con quay trên nắp vừa giúp quay đúng 90°, vừa cho biết góc của phía đang nhìn.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#ef6c00'}},
        'chuongTrinh': [['datBien', 'xaNhat', 0], ['datBien', 'huong', 0],
                        ['lap', 4, [['neu', ['>', ['kc'], ['bien', 'xaNhat']], [['datBien', 'xaNhat', ['kc']], ['datBien', 'huong', ['goc']]]], ['phai', 90]]],
                        ['phai', ['bien', 'huong']], ['di', ['-', ['bien', 'xaNhat'], 10]]],
        'giaiThichCode': 'Mỗi phía: nếu số đo lớn hơn số lớn nhất đã nhớ thì nhớ số mới và góc của phía đó. Quay đủ 4 lần, xe về hướng cũ, quay tới góc đã nhớ rồi đi gần hết khoảng cách đã đo, chừa lại 10 cm.',
        'sao': 3,
    })


# ---------- 8. Điều khiển tỉ lệ: xe bám đuôi ----------
def xe_bam_duoi():
    san = 'duong-cao-toc'
    v = Ve(100, 340, (124, 160, 104))
    v.hop(0, 0, 64, 340, (72, 76, 84))
    for s in (-30, 30):
        v.hop(s, 0, 1.2, 340, (240, 240, 240))
    for y in range(-160, 170, 20):
        for x in (-10, 10):
            v.hop(x, y, 1, 10, (240, 240, 240))
    san_phang(san, 'Đường cao tốc', 'Đường thẳng ba làn, sân 100 cm × 340 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    y0 = -98
    def di(*doan):   # đoạn: (giây, cm/giây)
        d, t, y = [[0, 0, y0, 180]], 0, y0
        for giay, toc in doan:
            t += giay
            y += giay * toc
            d.append([round(t, 2), 0, round(y, 1), 180])
        return [{'vatThe': 0, 'diem': d}]
    ban = [di((1, 0), (6, 10), (3, 0), (6, 16), (4, 6), (2, 0)), di((1, 0), (5, 16), (3, 5), (3, 0), (8, 12), (2, 0)), di((1, 0), (3, 8), (4, 17), (4, 4), (6, 14), (4, 0))]
    luu_bai('03-cam-bien-cham-khoang-cach/08-xe-bam-duoi', san, {
        'tieuDe': 'Xe bám đuôi giữ khoảng cách', 'tieuDeEn': 'Follow the car ahead', 'thuTu': 80,
        'soDo': ['khoangCach'], 'hienTiaDo': True, 'hienKhe': True,
        'viTriBatDau': {'x': 0, 'y': round(y0 - 19.2 - 20 - 15.5, 1), 'goc': 0},
        'vatThe': [mo_hinh('Kenny.nl - Cars/delivery.glb', 0, y0, 17, 12, 180)],
        'chuyenDong': ban[0], 'bienThe': [{'chuyenDong': b} for b in ban], 'ketThucSauGiay': 22,
        'deBai': 'Trước mặt robot là một chiếc **xe giao hàng**. Nó lúc chạy nhanh, lúc chạy chậm, có lúc **dừng hẳn**, và mỗi lần bấm Chạy lại chạy một kiểu khác. Robot phải **bám theo**, giữ khe hở khoảng **20 cm**: quá gần thì đâm, quá xa thì mất dấu.\n\n'
                 'Lượt chạy tự kết thúc sau **22 giây**, nên bạn dùng được khối **lặp mãi**. Khe hở hiện ở khung trạng thái trong lúc chạy.\n\n'
                 'Cách "gần thì dừng, xa thì chạy" làm robot giật cục. Hãy cho **tốc độ phụ thuộc vào khoảng cách**.',
        'nguyenLi': 'Đây là **điều khiển tỉ lệ**, nguyên lí của hệ thống giữ khoảng cách trên ô tô. Gọi e = khoảng cách đo được − 20 là **sai lệch**. Đặt tốc độ hai bánh bằng **K × e**. Còn xa thì e lớn, xe chạy nhanh; tới gần thì e nhỏ dần, xe tự chậm lại; đúng 20 cm thì e = 0, xe đứng yên; quá gần thì e âm, xe **tự lùi**.\n\n'
                    'Khi xe trước chạy đều với tốc độ v, robot cũng phải chạy với tốc độ v, nên e không thể bằng 0: robot luôn chậm lại phía sau một đoạn e = v/K. K lớn thì đoạn này nhỏ, nhưng K quá lớn thì robot phản ứng gắt và dao động quanh vị trí cân bằng, giống một lò xo quá cứng. Bài này K từ 3 đến 5 chạy tốt.\n\n'
                    'Nói với học sinh: tưởng tượng có một sợi dây thun nối robot với xe trước. Xe trước chạy xa thì dây căng, kéo robot chạy nhanh. Lại gần thì dây chùng, robot chạy chậm lại.',
        'mucTieu': [{'loai': 'giuKhoangCach', 'vatThe': 0, 'tu': 8, 'den': 34, 'tuGiay': 3, 'phanTram': 95}, {'loai': 'khongChamTuong', 'moTa': 'Không đâm vào xe trước'}],
        'sao': [
            {'moTa': 'Bám được xe trước đến hết đường, không đâm'},
            {'moTa': 'Bám sát: khe hở từ 12 đến 32 cm trong ít nhất 90 % thời gian', 'dieuKien': [{'loai': 'giuKhoangCach', 'vatThe': 0, 'tu': 12, 'den': 32, 'tuGiay': 3, 'phanTram': 90}]},
            {'moTa': 'Tối đa 2 khối lệnh', 'dieuKien': [khoi_toi_da(2)]},
        ],
        'goiY': goi_y('Khi khoảng cách là 40 cm, 25 cm, 20 cm và 10 cm, bạn muốn robot chạy nhanh hay chậm, tới hay lùi?',
                      'Tốc độ cần bằng 0 khi khoảng cách bằng 20 và tăng dần khi xa hơn. Biểu thức (khoảng cách − 20) làm đúng việc đó, nhưng còn hơi nhỏ, nên nhân thêm một số K.',
                      'Lời giải 2 khối: **lặp mãi** { **chạy bánh trái** (khoảng cách − 20) × 4 **bánh phải** (khoảng cách − 20) × 4 }. Nếu xe chạy lâu bị lệch hướng, trừ **góc quay** ở bánh trái và cộng **góc quay** ở bánh phải.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi nhìn vào đuôi xe trước. Con quay trên nắp cho biết xe đang lệch hướng bao nhiêu độ để tự chỉnh thẳng lại.',
        'xe': {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#283593'}},
        'chuongTrinh': [['lapMai', [['banh', ['-', ['*', ['-', ['kc'], 20], 4], ['goc']], ['+', ['*', ['-', ['kc'], 20], 4], ['goc']]]]]],
        'giaiThichCode': 'Mỗi vòng lặp đọc khoảng cách, lấy phần dư so với 20 cm nhân 4 làm tốc độ (%) cho cả hai bánh. Xa thì nhanh, gần thì chậm, gần quá thì số âm nên xe lùi. Phần trừ và cộng góc quay giữ xe chạy thẳng: xe lệch sang phải thì bánh trái chậm lại, bánh phải nhanh lên.',
        'sao': 3,
    })


# ---------- 9. Đo độ dài bằng cách đếm: khe đỗ đủ dài ----------
def khe_do():
    san = 'bai-xe-doc'
    v = Ve(140, 260, (92, 97, 106))
    v.hop(-52, 0, 36, 260, (128, 164, 110))
    v.hop(-33, 0, 2, 260, (214, 214, 214))
    v.hop(18, 0, 1.2, 260, (244, 206, 70))
    san_phang(san, 'Bãi xe dọc đường', 'Làn chạy bên trái, dãy xe đỗ bên phải, sân 140 cm × 260 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    xe_do = ['taxi', 'sedan', 'suv', 'police', 'hatchbackSports', 'van', 'sedanSports', 'delivery']
    RX, W = 35, 14
    y_dau = -106          # mép dưới chiếc đầu tiên
    def ban(khe, doi):
        vt, y, i, tam = [], y_dau, doi, None
        for k in khe + [None]:
            vt.append(mo_hinh('Kenny.nl - Cars/%s.glb' % xe_do[i % len(xe_do)], RX, y + W / 2, 12, 9.3, 270))
            i += 1
            y += W
            if k is None:
                break
            if k >= 38:
                tam = y + k / 2
            y += k
        return {'vatThe': vt, 'vung': {'cho': {'x': RX - 5, 'y': tam}, 'giua': {'x': RX - 5, 'y': tam}}}
    luu_bai('03-cam-bien-cham-khoang-cach/09-khe-do-du-dai', san, {
        'tieuDe': 'Tìm khe đỗ đủ rộng', 'tieuDeEn': 'Find a wide enough parking gap', 'thuTu': 90,
        'soDo': ['khoangCach'], 'hienTiaDo': True, 'sieuAmThayHop': True,
        'viTriBatDau': {'x': 0, 'y': -100, 'goc': 0},
        'bienThe': [ban([10, 40, 16, 12, 18], 0), ban([18, 12, 40, 14, 10], 2), ban([14, 20, 10, 40], 4), ban([40, 16, 12, 18], 5)],
        'vung': {'cho': vung(30, 0, 24, 26, ten='khe đủ rộng (ô xanh)', tenEn='wide gap (green)', mau='xanh'),
                 'giua': vung(30, 0, 24, 12, ten='giữa khe', tenEn='middle of the gap', an=True)},
        'deBai': 'Bên phải đường là một dãy **xe đang đỗ**. Giữa các xe có nhiều khe hở, nhưng chỉ **một khe rộng 40 cm** là đỗ vừa, các khe khác hẹp hơn 20 cm. Mỗi lần bấm Chạy, dãy xe đổi khác.\n\n'
                 'Robot có một siêu âm gắn **bên hông phải**. Hãy cho robot chạy dọc dãy xe, **đo xem khe rộng bao nhiêu**, tới khe đủ rộng thì quay phải và tiến vào đỗ ở ô xanh, không chạm xe nào.\n\n'
                 'Gặp khe hẹp thì robot phải biết **bỏ qua** và đo lại từ đầu ở khe sau.',
        'nguyenLi': 'Siêu âm bên hông chỉ cho biết "chỗ này có xe hay trống", không cho biết khe **rộng** bao nhiêu. Muốn biết độ rộng, robot kết hợp hai thông tin: trạng thái trống và **quãng đường đã đi** khi còn trống. Đi từng bước 5 cm, mỗi bước trống thì cộng 5 vào biến **khe**, gặp xe thì **đặt lại về 0**. Giá trị của biến luôn là độ dài đoạn trống liên tục tính tới lúc này. Cảm biến đỗ xe tự động trên ô tô cũng đo chỗ trống bằng cách này.\n\n'
                    'Sai số của phép đo cỡ một bước, ở đây là 5 cm. Bước nhỏ hơn thì đo mịn hơn nhưng chậm hơn. Chùm siêu âm lại loe ra thành hình nón nên khe trông hẹp hơn thật vài xentimét. Vì thế ngưỡng chọn 25 cm: lớn hơn mọi khe hẹp và nhỏ hơn khe 40 cm.\n\n'
                    'Nói với học sinh: bạn nhắm mắt đi dọc hàng rào, tay quệt vào song sắt. Tay chạm song thì đếm lại từ đầu, tay hụt thì đếm bước. Đếm được năm bước hụt liền nhau là bạn biết đã tới cổng.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'cho', 'moTa': 'Đỗ trong khe đủ rộng'}],
        'sao': [
            {'moTa': 'Đỗ được vào khe đủ rộng'},
            {'moTa': 'Không chạm xe nào, đầu xe quay vào trong', 'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'huongCuoi', 'goc': 90, 'saiSo': 10}]},
            {'moTa': 'Đỗ ngay giữa khe (lệch tối đa 6 cm)', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giua'}]},
        ],
        'goiY': goi_y('Cho robot chạy chậm dọc dãy xe và xem số đo khoảng cách: bên cạnh xe là bao nhiêu, bên cạnh khe là bao nhiêu?',
                      'Tạo biến **khe** = 0. Mỗi bước: đi tới 5 cm; **nếu** khoảng cách > 30 **thì** tăng **khe** thêm 5, **không thì** đặt **khe** = 0. Lặp lại cho đến khi **khe** đủ 25.',
                      'Khi **khe** đạt 25, robot đã đi quá giữa khe một chút: **lùi 4 cm**, **quay phải 90 độ**, **đi tới 30 cm**.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe siêu âm bên hông',
        'giaiThichXe': 'Một siêu âm trên giá bên phải, nhìn vuông góc với đường chạy để quét dãy xe đỗ. Con quay trên nắp giữ xe chạy song song dãy xe và quay vào khe đúng 90°.',
        'xe': {'sa': [{'gia': 'phai', 'u': 1.5, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#00695c'}},
        'chuongTrinh': [['datBien', 'khe', 0],
                        ['lapDen', ['>=', ['bien', 'khe'], 25], [['di', 5], ['neu', ['>', ['kc'], 30], [['tangBien', 'khe', 5]], [['datBien', 'khe', 0]]]]],
                        ['lui', 4], ['phai', 90], ['di', 30]],
        'giaiThichCode': 'Đi từng bước 5 cm. Bên hông trống thì cộng 5 vào biến "khe", gặp xe thì đặt lại về 0. Đủ 25 cm trống liên tục là khe rộng: lùi 4 cm về giữa khe, quay phải rồi tiến vào.',
        'sao': 3,
    })


# ---------- 10. Cơ cấu công tác: xe nâng nam châm ----------
def xe_nang():
    san = 'ben-cang'
    v = Ve(160, 160, (176, 182, 190))
    v.luoi(20, (160, 167, 176))
    v.hop(0, 60, 14, 14, (240, 180, 60))
    v.hop(0, 60, 11, 11, (176, 182, 190))
    san_phang(san, 'Bến cảng', 'Sân phẳng 160 cm × 160 cm có tường, lưới 20 cm. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    HC = 3.5
    luu_bai('08-thu-thach-co-ban/forklift-0-xe-nang-nam-cham', san, {
        'tieuDe': 'Xe nâng nam châm', 'tieuDeEn': 'Magnet forklift', 'thuTu': 100,
        'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': -15, 'goc': 0},
        'vatThe': [
            {'type': 'box', 'position': [0, 60, HC / 2], 'size': [3.4, 3.4, HC], 'color': '#C62828', 'magnetic': True,
             'physicsOptions': {'mass': 30, 'friction': 0.6, 'restitution': 0}},
            hop(-13, 70, 25, 10, 11, '#1565C0'), hop(13, 70, 25, 10, 11, '#EF6C00'), hop(-13, 70, 25, 10, 10, '#2E7D32', z0=11),
        ],
        'vung': {'kho': vung(55, 0, 12, ten='kho hàng (ô xanh)', tenEn='warehouse (green)', mau='xanh')},
        'deBai': 'Robot là một chiếc **xe nâng**: ở mũi có thanh trượt lên xuống mang **nam châm điện**. **Thùng thép đỏ** nằm sát dãy container nên không đẩy đi đâu được. Hãy nhấc nó lên, lùi ra rồi chở tới **kho hàng** (ô xanh).\n\n'
                 '**Động cơ C** nâng hạ nam châm: vị trí 0° là thấp nhất, quay thêm 1 vòng (360°) thì lên khoảng 2,5 cm. Ở vị trí **360°**, mặt nam châm vừa chạm nắp thùng; ở **720°** nó cao hơn nắp thùng 2,5 cm. **Động cơ D** là nam châm: chạy 100 % là hút, dừng là nhả.\n\n'
                 'Nam châm cách trục bánh xe **15 cm** về phía trước. Tâm thùng cách trục bánh **75 cm**. Tâm kho ở bên phải **55 cm** và phía trên **15 cm** so với trục bánh lúc đầu.\n\n'
                 'Bài này dùng khối động cơ, nên bảng khối mở ở chế độ **Nâng cao**.',
        'nguyenLi': 'Nam châm điện là cuộn dây quấn quanh lõi sắt. Có dòng điện thì lõi bị từ hóa và hút sắt thép, ngắt dòng thì gần như mất từ tính nên thùng rơi ra. Lực hút **giảm rất nhanh theo khe hở**: khe 1 cm chỉ còn khoảng 1 % lực khi áp sát. Vì vậy phải hạ nam châm **chạm** nắp thùng rồi mới bật.\n\n'
                    'Bánh răng và thanh răng đổi chuyển động **quay** của động cơ thành chuyển động **thẳng**: quay một vòng thì thanh trượt đi được một đoạn bằng chu vi bánh răng, s = π·d = 3,14 × 0,8 ≈ 2,5 cm.\n\n'
                    'Nhấc hẳn thùng lên thì không còn ma sát giữa thùng và sàn, xe chỉ phải thắng trọng lực một lần lúc nâng, công A = P·h. Kéo lê thì phải thắng ma sát trên suốt quãng đường. **Thứ tự** các bước cũng quan trọng: giơ cao, tới nơi, hạ, bật, nâng, chở đi, hạ, tắt.\n\n'
                    'Nói với học sinh: bạn nhặt kẹp giấy bằng nam châm. Phải đưa nam châm sát kẹp mới dính, nhấc lên rồi mới mang đi. Nam châm điện có thêm công tắc để thả ra đúng chỗ.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'kho', 'moTa': 'Thùng thép nằm trong kho hàng'}],
        'sao': [
            {'moTa': 'Đưa được thùng thép vào kho'},
            {'moTa': 'Nhấc hẳn thùng khỏi sàn (ít nhất 2 cm), xe không chạm container', 'dieuKien': [{'loai': 'vatTheNhacCao', 'vatThe': 0, 'cao': 2}, {'loai': 'khongChamTuong'}]},
            {'moTa': 'Tối đa 10 khối lệnh', 'dieuKien': [khoi_toi_da(10)]},
        ],
        'goiY': goi_y('Dùng tay của bạn làm nam châm và diễn lại từng bước. Lúc nào tay phải giơ cao, lúc nào phải hạ?',
                      'Muốn nam châm nằm ngay trên thùng, xe đi 75 − 15 = **60 cm**, nam châm phải giơ sẵn từ trước. Hạ xuống 360°, bật nam châm, nâng lên 720°.',
                      'Lời giải 10 khối: C tới 720°; đi 60; C tới 360°; chạy D 100 %; C tới 720°; lùi 45; quay phải 90; đi 40; C tới 360°; dừng D.'),
        'thoiGianToiDa': 60,
    }, {
        'tenXe': 'Xe nâng có nam châm điện',
        'giaiThichXe': 'Thanh trượt ở mũi xe mang nam châm điện. Động cơ cổng C quay bánh răng đưa nam châm lên xuống, cổng D cấp điện cho nam châm. Con quay trên nắp giúp đi thẳng và quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'truot', 'dau': 'namCham'}, 'son': {'khung': '#f57f17'}},
        'chuongTrinh': [['dongCoToi', 'C', 50, 720], ['di', 60], ['dongCoToi', 'C', 30, 360], ['dongCo', 'D', 100], ['dongCoToi', 'C', 30, 720],
                        ['lui', 45], ['phai', 90], ['di', 40], ['dongCoToi', 'C', 30, 360], ['dungDongCo', 'D']],
        'giaiThichCode': 'Giơ nam châm lên, đi 60 cm cho nó tới ngay trên thùng, hạ xuống, bật nam châm rồi nâng thùng lên. Lùi, quay phải, đi 40 cm tới kho, hạ xuống và ngắt nam châm.',
        'sao': 3,
    })


if __name__ == '__main__':
    for f in (hinh_so_8, quai_vat, den_giao_thong, xoan_oc, duong_tron, tua_bin, huong_trong_nhat, xe_bam_duoi, khe_do, xe_nang):
        f()
