# Sinh 5 bài chuyển từ map GEARS (chặng 08-thu-thach-co-ban): Maze Perfect, Conditions 7, Loops 2b, Loops 5, Dungeon 4.
# Chạy: python3 scripts/san/tao-5-bai-gears.py   (cần Pillow)
# Kết quả mỗi bài: san/gears-<mã>/world.json (và ảnh nền), thu-thach/<bài>.json, code-mau/<bài>.json.
# Ảnh thumb.png của 5 sân do scripts/san/chup-thumb-bai.js chụp (xe trên sân), không sinh ở đây.
#
# Tọa độ các ô giữ nguyên như map GEARS (worlds/challenges_basic/*.json): ô 25 cm, robot xuất phát ở (0, 0)
# nhìn lên trên. Ba sân treo (loops-2b, loops-5, dungeon-4): mặt sân chỉ là ô xuất phát, các ô khác là hộp.
# Ảnh ô sàn tự vẽ. Mô hình cổng và đồng xu: KayKit Dungeon Pack (CC0), có sẵn trong public/models.
import json, os, random
from PIL import Image, ImageDraw, ImageFilter

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
CHANG = '08-thu-thach-co-ban'
O = 25
XE_GYRO = {'loai': 'gyro', 'x': -3, 'z': 3.95}
LAP = ['controls_repeat_ext', 'controls_repeat']


def luu(duong, du_lieu):
    duong = os.path.join(GOC, duong)
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def luu_bai(san, ten, bai, mau):
    ma = '%s/%s' % (CHANG, ten)
    dau = {k: bai.pop(k) for k in ('tieuDe', 'tieuDeEn', 'thuTu', 'nguonGoc')}
    luu('thu-thach/%s.json' % ma, dict(dau, san=san, anhBai='san/%s/thumb.png' % san, robot='co-ban', **bai))
    luu('code-mau/%s.json' % ma, dict({'bai': ma}, **mau))
    print('Xong:', ma)


# ---------- Ô sàn ----------
def o_gach(hat, nen, px=250):
    """Ô lát 4 viên gạch màu `nen`, có vân và khe; viền ngoài sáng/tối cho thấy từng ô."""
    rnd = random.Random(hat)
    im = Image.new('RGB', (px, px), nen)
    d = ImageDraw.Draw(im)
    for _ in range(2200):
        x, y, r, c = rnd.randrange(px), rnd.randrange(px), rnd.randint(1, 4), rnd.randint(-16, 16)
        d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(k + c for k in nen))
    im = im.filter(ImageFilter.GaussianBlur(1.5))
    d = ImageDraw.Draw(im)
    toi, sang = tuple(int(k * 0.6) for k in nen), tuple(min(255, int(k * 1.2)) for k in nen)
    d.line([(px // 2, 0), (px // 2, px)], fill=toi, width=4)
    d.line([(0, px // 2), (px, px // 2)], fill=toi, width=4)
    d.rectangle([0, 0, px - 1, px - 1], outline=toi, width=6)
    d.line([(7, 8), (px - 8, 8)], fill=sang, width=3)
    d.line([(8, 7), (8, px - 8)], fill=sang, width=3)
    return im


def san_treo(san, ten, mo_ta, o, mau, hat):
    """o: danh sách tâm ô, ô đầu là ô xuất phát (mặt sân)."""
    thu = os.path.join(GOC, 'san', san)
    os.makedirs(thu, exist_ok=True)
    o_gach(hat, mau).save(os.path.join(thu, 'o-san.png'))
    anh = 'san-robot-ao/san/%s/o-san.png' % san
    luu('san/%s/world.json' % san, {
        'worldName': 'custom', 'tenSan': ten, 'moTaSan': mo_ta,
        'options': {
            'imageURL': anh, 'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1, 'wall': False,
            'groundFriction': 1, 'groundRestitution': 0, 'timer': 'none', 'startPos': 'center',
            'objects': [{
                'type': 'box', 'position': [x, y, -5], 'size': [O, O, 10], 'imageType': 'top', 'imageURL': anh,
                'physicsOptions': {'friction': 1}, 'receiveShadows': True, 'castShadows': False,
            } for x, y in o[1:]],
        },
    })


def san_phang(san, ten, mo_ta, anh, ti_le):
    luu('san/%s/world.json' % san, {
        'worldName': 'custom', 'tenSan': ten, 'moTaSan': mo_ta,
        'options': {
            'imageURL': anh, 'groundType': 'box', 'imageScale': ti_le, 'uScale': 1, 'vScale': 1,
            'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center',
        },
    })


def vung(x, y, rong=O, dai=None, **them):
    return dict({'x': x, 'y': y, 'rong': rong, 'dai': dai or rong}, **them)


def mo_hinh(tep, x, y, z, ti_le, xoay, vat_li):
    return {'type': 'model', 'position': [x, y, z], 'rotationMode': 'degrees', 'rotation': [0, xoay, 0],
            'modelURL': 'models/KayKit - Dungeon/' + tep, 'modelScale': ti_le, 'physicsOptions': vat_li,
            'receiveShadows': False, 'castShadows': False}


XE_GON = {
    'tenXe': 'Xe gọn chỉ có con quay',
    'giaiThichXe': 'Bài chỉ cần đi và quay đúng góc, nên xe giữ con quay (gyro) trên nắp mạch chủ để khối "đi … cm" và "quay … độ" tự sửa hướng, tháo các cảm biến khác cho nhẹ.',
}


def xe_gon(son):
    return {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': son}}


# ---------- Maze: Perfect ----------
def me_cung():
    N, C = 5, 40
    san = 'gears-maze-perfect'
    canh = N * C                       # 200 cm = 1000 px × imageScale 2
    thu = os.path.join(GOC, 'san', san)
    os.makedirs(thu, exist_ok=True)
    im = Image.new('RGB', (canh * 5, canh * 5), (244, 246, 249))
    d = ImageDraw.Draw(im)
    b = C * 5
    for c in range(N):
        for r in range(N):
            nen = (232, 238, 246) if (c + r) % 2 else (247, 249, 252)
            if (c, r) == (0, N - 1):   # góc dưới trái: ô xuất phát
                nen = (255, 226, 178)
            d.rectangle([c * b, r * b, c * b + b, r * b + b], fill=nen, outline=(208, 216, 228), width=2)
    im.save(os.path.join(thu, 'nen.png'))
    san_phang(san, 'Sân mê cung 5 × 5', 'Sân phẳng 200 cm × 200 cm chia 5 × 5 ô, mỗi ô 40 cm. Tường trong do bài dựng. Gốc tọa độ (0, 0) ở tâm sân.',
              'san-robot-ao/san/%s/nen.png' % san, 2)
    dau = -canh / 2 + C / 2
    luu_bai(san, 'maze-perfect-me-cung-ngau-nhien', {
        'tieuDe': 'Mê cung ngẫu nhiên', 'tieuDeEn': 'Random maze', 'thuTu': 35,
        'nguonGoc': 'Chuyển từ thử thách GEARS "Maze: Perfect" (GPL v3).',
        'cheDo': 'co-ban', 'hienTiaDo': True, 'soDo': ['khoangCach'],
        'viTriBatDau': {'x': dau, 'y': dau, 'goc': 0},
        'vung': {'loiRa': vung(-dau, -dau, 32, ten='lối ra (ô xanh)', tenEn='exit (green cell)', mau='xanh')},
        'meCung': {'cot': N, 'hang': N, 'o': C, 'soBan': 100},
        'ketThucKhiVao': 'loiRa',
        'deBai': 'Mê cung có **5 × 5 ô**, mỗi ô rộng **40 cm**. Robot ở góc dưới bên trái, **lối ra** (ô xanh) ở góc trên bên phải.\n\n'
                 '**Mỗi lần bấm Chạy, mê cung đổi khác**: có 100 mê cung, số của mê cung hiện ở khung đề. Bạn không thể chép sẵn đường đi, robot phải **tự dò đường** bằng cảm biến siêu âm.\n\n'
                 'Hãy viết **một** chương trình ra được mọi mê cung. Robot chạm vào ô lối ra là xong.',
        'nguyenLi': 'Đây là mê cung **hoàn hảo**: giữa hai ô bất kì có đúng **một** đường đi, không có vòng lặp, không có ô bị bịt kín. Nếu coi mỗi ô là một điểm và mỗi lối thông là một đoạn nối, mê cung là một **cây**: 25 ô thì có đúng 24 lối thông.\n\n'
                    'Vì không có vòng lặp nên mọi bức tường đều dính liền với tường bao. **Quy tắc bàn tay phải** (luôn thử rẽ phải trước, rồi đi thẳng, rồi rẽ trái, cuối cùng quay đầu) làm robot men theo đúng một dải tường liền đó, nên chắc chắn đi qua mọi ô, trong đó có lối ra. Mỗi lối thông được đi nhiều nhất hai lần (một lượt vào, một lượt ra), nên robot đi không quá 2 × 24 = 48 bước ô.\n\n'
                    'Cảm biến siêu âm phát xung âm, đo thời gian t tới khi nghe tiếng dội rồi tính khoảng cách d = v·t/2. Số đo nhỏ là có tường trước mặt, số đo lớn là lối trống.\n\n'
                    'Nói với học sinh: bạn vào một căn nhà tối, đặt tay phải lên tường và cứ đi mà không nhấc tay. Đi hết các phòng cụt rồi bạn cũng ra tới cửa.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'loiRa', 'moTa': 'Robot tới lối ra'}],
        'sao': [
            {'moTa': 'Robot tới được lối ra'},
            {'moTa': 'Không chạm tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Chỉ dùng 5 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 5}]},
        ],
        'goiY': [
            'Tưởng tượng bạn đi trong mê cung và luôn đặt tay phải lên tường. Ở mỗi ô, bạn thử hướng nào trước?',
            {'noiDung': 'Ở mỗi ô: **quay phải 90 độ** để nhìn sang phải. Nếu trước mặt là tường thì **quay trái 90 độ** và nhìn lại, cho tới khi thấy trống. Sau đó **đi tới 40 cm** sang ô kế. Đứng giữa ô, tường cách cảm biến chưa tới 25 cm.', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải 5 khối: **lặp mãi** { **quay phải 90 độ**; **lặp cho đến khi** ⟨khoảng cách (cm) đo bởi cảm biến siêu âm > 25⟩ { **quay trái 90 độ** }; **đi tới 40 cm** }.', 'moSauLanThu': 3},
        ],
        'thoiGianToiDa': 600,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi. Quay xe để "nhìn" sang phải, sang trái: một cảm biến dùng cho cả ba hướng. Con quay trên nắp giữ cho mỗi lần quay đúng 90°.',
        'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': '#2e7d32'}},
        'chuongTrinh': [['lapMai', [['phai', 90], ['lapDen', ['>', ['kc'], 25], [['trai', 90]]], ['di', 40]]]],
        'giaiThichCode': 'Quy tắc bàn tay phải: ở mỗi ô quay phải trước; còn tường trước mặt thì quay trái cho tới khi trống; rồi đi 40 cm sang ô kế. Cùng một chương trình ra được cả 100 mê cung.',
        'sao': 3,
        'thuBan': [0, 4, 20, 42, 99],
    })


# ---------- Condition: Color 7 ----------
def dieu_kien():
    san = 'gears-conditions-7'
    san_phang(san, 'Ngã ba ba màu', 'Sân phẳng 100 cm × 100 cm có tường, lưới ô 25 cm. Gốc tọa độ (0, 0) ở tâm sân.',
              'san-robot-ao/san/gears-basic-1/nen.png', json.load(open(os.path.join(GOC, 'san/gears-basic-1/world.json')))['options']['imageScale'])

    def ban(mau, x, y):
        return {'vatThe': [{'type': 'box', 'position': [0, 0, 0.05], 'size': [O, O, 0.1], 'color': mau, 'physicsOptions': False,
                            'castShadows': False, 'receiveShadows': False}],
                'vung': {'dich': {'x': x, 'y': y}, 'giuaDich': {'x': x, 'y': y}}}
    luu_bai(san, 'conditions-7-ba-mau-ba-huong', {
        'tieuDe': 'Ba màu, ba hướng', 'tieuDeEn': 'Three colours, three directions', 'thuTu': 85,
        'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Condition: Color 7" (GPL v3).',
        'cheDo': 'co-ban', 'soDo': ['mauGiua'],
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'bienThe': [ban('#D32F2F', -O, 0), ban('#2E9E44', O, 0), ban('#F2C200', 0, O)],
        'vung': {
            'dich': vung(-O, 0, ten='ô lam (đích)', tenEn='blue square (goal)', mau='lam'),
            'giuaDich': vung(-O, 0, 12, ten='giữa ô lam', tenEn='centre of the blue square', an=True),
        },
        'deBai': 'Robot đứng trên một **ô màu** giữa sân, mặt hướng lên trên. Mỗi lần bấm Chạy, ô màu và ô đích (màu lam) đổi ngẫu nhiên. Màu dưới robot cho biết đích ở đâu:\n\n'
                 '**Đỏ**: đích ở bên trái.\n\n**Xanh lá**: đích ở bên phải.\n\n**Vàng**: đích ở ngay phía trước.\n\n'
                 'Hãy cho robot **đọc màu rồi chọn hướng**, đi vào ô lam và dừng bên trong. Mỗi ô của lưới rộng 25 cm.',
        'nguyenLi': 'Cảm biến màu chiếu ánh sáng trắng xuống sân rồi đo riêng lượng ánh sáng **đỏ, lục, lam** phản xạ lại. Ô đỏ phản xạ chủ yếu ánh sáng đỏ, ô xanh lá phản xạ chủ yếu ánh sáng lục, ô vàng phản xạ **cả đỏ lẫn lục** và hấp thụ lam. So sánh ba phần này, cảm biến phân biệt được ba màu. Mắt dò line hồng ngoại không làm được, vì nó chỉ đo tổng lượng hồng ngoại nên thấy ô vàng sáng như ô trắng.\n\n'
                    'Có ba trường hợp nhưng chỉ cần **hai câu hỏi**: không phải đỏ, cũng không phải xanh lá, thì chắc chắn là vàng. Tổng quát, n trường hợp loại trừ nhau thì cần n − 1 câu hỏi có hoặc không theo cách hỏi lần lượt.\n\n'
                    'Nói với học sinh: robot nhìn đèn giao thông dưới chân. Đỏ thì quẹo trái, xanh thì quẹo phải, còn lại thì cứ đi thẳng. Màu vàng không cần hỏi, vì hết đỏ và xanh thì chỉ còn vàng.',
        'mucTieu': [
            {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Robot dừng trong ô lam'},
            {'loai': 'dungKhoi', 'khoi': ['sra_do_sang', 'sra_mau_thay', 'sra_thay_mau'], 'tenKhoi': 'cảm biến màu', 'moTa': 'Dùng cảm biến màu để quyết định'},
        ],
        'sao': [
            {'moTa': 'Tới ô lam theo đúng màu dưới robot'},
            {'moTa': 'Không chạm tường và dừng ngay giữa ô lam (lệch tối đa 6 cm)', 'dieuKien': [{'loai': 'khongChamTuong'}, {'loai': 'dungTrongVung', 'vung': 'giuaDich'}]},
            {'moTa': 'Tối đa 5 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 5}]},
        ],
        'goiY': [
            'Với màu nào thì robot không cần quay? Hai màu còn lại, mỗi màu cần một khối quay.',
            {'noiDung': 'Dùng hai khối **nếu … thì** đặt nối nhau: nếu thấy đỏ thì quay trái 90 độ, nếu thấy xanh lá thì quay phải 90 độ. Robot quay tại chỗ nên cảm biến vẫn nằm trên ô màu.', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải 5 khối: **nếu** thấy đỏ **thì** quay trái 90; **nếu** thấy xanh lá **thì** quay phải 90; **đi tới 25 cm**. Cả ba trường hợp đều đi 25 cm nên chỉ viết khối đi một lần, sau hai khối nếu.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 20,
    }, {
        'tenXe': 'Xe một cảm biến màu dưới gầm',
        'giaiThichXe': 'Một cảm biến màu TCS34725 dưới gầm, giữa hai bánh, nằm ngay trên ô màu khi xe đứng ở tâm sân. Cảm biến đo riêng ba kênh đỏ, lục, lam nên phân biệt được cả màu vàng. Con quay trên nắp giúp quay đúng 90°.',
        'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'mau', 'x': 0, 'z': 0}], 'tren': [XE_GYRO], 'son': {'khung': '#c62828'}},
        'chuongTrinh': [['neu', ['mau', 'GIUA', 'RED'], [['trai', 90]]], ['neu', ['mau', 'GIUA', 'GREEN'], [['phai', 90]]], ['di', 25]],
        'giaiThichCode': 'Thấy đỏ thì quay trái 90°, thấy xanh lá thì quay phải 90°, thấy vàng thì cả hai khối nếu đều bỏ qua nên xe giữ hướng thẳng. Sau đó đi tới 25 cm.',
        'sao': 3,
    })


# ---------- Loops: Repeat 2b ----------
def loops_2b():
    san = 'gears-loops-2b'
    san_treo(san, 'Đường vòng qua ba góc', 'Bảy ô 25 cm treo trên vực, bắt đầu ở giữa một cạnh rồi vòng qua ba góc. Gốc tọa độ (0, 0) ở ô xuất phát.',
             [(0, 0), (0, 25), (25, 25), (50, 25), (50, 0), (50, -25), (25, -25)], (196, 156, 104), 21)
    luu_bai(san, 'loops-2b-vong-ba-goc', {
        'tieuDe': 'Vòng qua ba góc', 'tieuDeEn': 'Around three corners', 'thuTu': 66,
        'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Loops: Repeat 2b" (GPL v3).',
        'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 25, 'y': 0, 'rong': 100, 'dai': 100},
        'vung': {'dich': vung(25, -25, ten='ô đích xanh', tenEn='green goal tile', mau='xanh')},
        'deBai': 'Con đường gồm các ô vuông **25 cm** treo trên vực. Robot đứng ở ô đầu, mặt hướng **lên trên**. Đường đi vòng qua **ba góc**, lần nào cũng rẽ phải, rồi tới **ô đích xanh**.\n\n'
                 'Đưa robot tới ô xanh và dừng ở đó, không rơi xuống vực.\n\n'
                 'Robot không xuất phát từ một góc mà từ **giữa cạnh**. Bạn có tìm được phần lặp lại để chỉ dùng **4 khối** không?',
        'nguyenLi': 'Nhìn theo cách thông thường, các đoạn thẳng dài không đều: 25, 50, 50 rồi 25 cm, nên có vẻ không lặp được. Nhưng nếu **chia mỗi đoạn 50 cm thành hai nửa 25 cm**, cả con đường trở thành ba phần giống hệt nhau: đi 25 cm, quay phải 90°, đi 25 cm. Phần nào cũng bắt đầu ở giữa một cạnh và kết thúc ở giữa cạnh kế tiếp.\n\n'
                    'Đây là ý tưởng **chọn chu kì**: cùng một chuyển động tuần hoàn, ta có thể bắt đầu đếm chu kì từ vị trí nào cũng được, miễn là sau mỗi chu kì hệ trở về trạng thái tương đương. Ở đây sau mỗi chu kì robot lại đứng ở giữa cạnh, chỉ khác là đã quay thêm 90°.\n\n'
                    'Nói với học sinh: hoa văn trên dải giấy lặp lại thì bạn cắt ở đâu cũng được, miễn là mảnh nào cũng giống mảnh nào.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trên ô đích xanh'}],
        'sao': [
            {'moTa': 'Dừng trên ô đích xanh, không rơi xuống vực'},
            {'moTa': 'Dùng khối lặp lại', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': LAP, 'tenKhoi': 'lặp lại'}]},
            {'moTa': 'Chỉ dùng 4 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 4}]},
        ],
        'goiY': [
            'Đếm số ô robot đi qua giữa hai lần rẽ. Đoạn đầu và đoạn cuối khác các đoạn ở giữa thế nào?',
            {'noiDung': 'Chia mỗi đoạn dài thành hai nửa 25 cm. Mỗi góc khi đó gồm: đi nửa đoạn, quay phải, đi nửa đoạn.', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải 4 khối: **lặp lại 3 lần** { đi tới 25 cm, quay phải 90 độ, đi tới 25 cm }.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 60,
    }, dict(XE_GON, xe=xe_gon('#6a1b9a'),
            chuongTrinh=[['lap', 3, [['di', 25], ['phai', 90], ['di', 25]]]],
            giaiThichCode='Mỗi góc là đi 25 cm, quay phải 90°, đi 25 cm. Có ba góc giống nhau nên lặp 3 lần. Hai lần đi 25 cm liền nhau của hai vòng lặp ghép thành đoạn 50 cm.',
            sao=3))


# ---------- Loops: Repeat 5 ----------
def loops_5():
    san = 'gears-loops-5'
    san_treo(san, 'Vòng vuông ba đồng xu', 'Tám ô 25 cm treo trên vực, xếp thành vòng vuông cạnh 50 cm. Gốc tọa độ (0, 0) ở ô xuất phát (góc dưới trái).',
             [(0, 0), (0, 25), (0, 50), (25, 50), (50, 50), (50, 25), (50, 0), (25, 0)], (134, 160, 122), 22)
    xu = [(0, 50), (50, 50), (50, 0)]
    v = {'xu%d' % (i + 1): vung(x, y, 16, ten='đồng xu %d' % (i + 1), tenEn='coin %d' % (i + 1), an=True) for i, (x, y) in enumerate(xu)}
    v['nha'] = vung(0, 0, ten='ô xuất phát', tenEn='start tile', mau='lam')
    luu_bai(san, 'loops-5-nhat-ba-dong-xu', {
        'tieuDe': 'Nhặt ba đồng xu', 'tieuDeEn': 'Collect three coins', 'thuTu': 67,
        'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Loops: Repeat 5" (GPL v3).',
        'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 25, 'y': 25, 'rong': 100, 'dai': 100},
        'vatThe': [mo_hinh('coin.gltf.glb', x, y, 10, 20, 0, False) for x, y in xu],
        'vatPham': [{'vung': 'xu%d' % (i + 1), 'vatThe': i} for i in range(3)],
        'vung': v,
        'deBai': 'Con đường là một **vòng vuông**, tâm hai góc kề nhau cách nhau **50 cm**, treo trên vực. Robot đứng ở góc dưới bên trái, mặt hướng **lên trên**. Ba góc còn lại, mỗi góc có một **đồng xu**.\n\n'
                 'Nhặt đủ **ba đồng xu** mà không rơi xuống vực: robot đi vào giữa góc là nhặt được xu. Sau đó quay **về ô xuất phát** (ô lam) để lấy thêm sao.',
        'nguyenLi': 'Đi hết một vòng kín rồi trở về đúng hướng ban đầu thì tổng các góc quay luôn bằng **360°**. Hình vuông có 4 góc như nhau nên mỗi góc quay 360° : 4 = **90°**. Với đa giác đều n cạnh, mỗi góc robot phải quay 360° : n.\n\n'
                    'Vì 4 cạnh dài bằng nhau và 4 góc quay bằng nhau, cả vòng là 4 lần lặp của cặp lệnh "đi 50 cm, quay phải 90°". Sai số góc cũng lặp theo: mỗi góc quay thiếu 2° thì sau 4 góc robot lệch 8°, nên xe dùng con quay để quay chính xác.\n\n'
                    'Nói với học sinh: đi vòng quanh sân trường hình vuông, tới góc nào bạn cũng làm y như nhau: rẽ phải rồi đi hết cạnh. Đi đủ bốn cạnh là về chỗ cũ.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['xu1', 'xu2', 'xu3'], 'theoThuTu': False, 'moTa': 'Nhặt đủ ba đồng xu'}],
        'sao': [
            {'moTa': 'Nhặt đủ ba đồng xu'},
            {'moTa': 'Về dừng ở ô xuất phát', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'nha'}]},
            {'moTa': 'Dùng khối lặp lại, tối đa 3 khối lệnh', 'dieuKien': [{'loai': 'dungKhoi', 'khoi': LAP, 'tenKhoi': 'lặp lại'}, {'loai': 'soKhoiToiDa', 'khoi': 3}]},
        ],
        'goiY': [
            'Robot làm gì ở cạnh thứ nhất? Ở cạnh thứ hai robot có làm khác đi không?',
            {'noiDung': 'Mỗi cạnh gồm hai lệnh: **đi tới 50 cm**, **quay phải 90 độ**. Muốn về lại chỗ cũ thì phải đi mấy cạnh?', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải 3 khối: **lặp lại 4 lần** { đi tới 50 cm, quay phải 90 độ }. Nếu chỉ lặp 3 lần, robot nhặt đủ xu nhưng dừng ở góc cuối.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 60,
    }, dict(XE_GON, xe=xe_gon('#ef6c00'),
            chuongTrinh=[['lap', 4, [['di', 50], ['phai', 90]]]],
            giaiThichCode='Mỗi cạnh là đi 50 cm rồi quay phải 90°. Lặp 4 lần thì xe đi hết vòng vuông, qua cả ba đồng xu và về đúng ô xuất phát, đúng hướng ban đầu.',
            sao=3))


# ---------- Basic: Dungeon 4 ----------
def dungeon_4():
    san = 'gears-dungeon-4'
    san_treo(san, 'Hầm ngục có cổng', 'Các phiến đá 25 cm treo trên vực. Hành lang trên dài 6 phiến, cổng sắt chặn lối sang trái, nút vàng ở đầu phải. Gốc tọa độ (0, 0) ở phiến xuất phát.',
             [(0, 0), (25, 0), (50, 0), (50, 25), (50, 50), (75, 50), (100, 50), (25, 50), (0, 50), (-25, 50)], (122, 116, 110), 23)
    luu_bai(san, 'dungeon-4-o-vang-mo-cong', {
        'tieuDe': 'Hầm ngục: ô vàng mở cổng', 'tieuDeEn': 'Dungeon: the yellow tile opens the gate', 'thuTu': 55,
        'nguonGoc': 'Chuyển từ thử thách GEARS challenges_basic "Basic: Dungeon 4" (GPL v3).',
        'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'dayVuc': -15, 'khungNhin': {'x': 37.5, 'y': 25, 'rong': 170, 'dai': 110},
        'vatThe': [mo_hinh('door_gate.gltf.glb', 25, 50, 12.7, 10, 90, 'fixed')],
        'cong': [{'vung': 'nut', 'vatThe': 0, 'thongBao': 'Cạch! Ô vàng đã được nhấn, cổng đã mở.', 'thongBaoEn': 'Click! The yellow tile is pressed and the gate opens.'}],
        'vung': {
            'dich': vung(-25, 50, ten='cửa ra (ô xanh)', tenEn='exit (green tile)', mau='xanh'),
            'nut': vung(100, 50, ten='ô vàng', tenEn='yellow tile', mau='vang'),
        },
        'deBai': 'Robot đứng trên phiến đá đầu tiên, mặt hướng **lên trên**. Mỗi phiến rộng **25 cm**, ngoài các phiến đá là vực sâu.\n\n'
                 'Cửa ra (**ô xanh**) ở đầu trái hành lang phía trên, nhưng một **cánh cổng** chặn lối. Cổng chỉ mở khi robot đi vào **ô vàng** ở đầu phải.\n\n'
                 'Hãy đưa robot tới ô vàng trước, rồi quay lại đi qua cổng và **dừng trên ô xanh**.',
        'nguyenLi': 'Ô vàng hoạt động như một **công tắc**: sức nặng của robot ép nút xuống, đóng mạch điện và cơ cấu hạ cổng. Cổng có hai **trạng thái** (đóng, mở), và trạng thái chỉ đổi khi có **sự kiện** robot vào ô vàng. Muốn qua cổng thì điều kiện phải xảy ra trước, nên **thứ tự lệnh** quyết định kết quả: cùng những lệnh ấy mà đổi thứ tự thì robot húc vào cổng đóng.\n\n'
                    'Robot hai bánh chạy lùi được như chạy tới: đổi chiều quay của cả hai bánh thì vận tốc đổi chiều, còn thân xe giữ nguyên hướng. Vì vậy từ ô vàng không cần quay đầu 180°, chỉ cần **đi lùi** dọc hành lang, bớt được một khối lệnh.\n\n'
                    'Nói với học sinh: giống cửa tự động ở siêu thị. Bạn phải bước lên thảm thì cửa mới mở, đứng ngoài đẩy cửa thì không được. Đi vào hành lang hẹp rồi thì cứ đi giật lùi ra, khỏi mất công quay người.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trên ô xanh'}],
        'sao': [
            {'moTa': 'Mở cổng, tới ô xanh và dừng ở đó'},
            {'moTa': 'Tối đa 40 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 40}]},
            {'moTa': 'Chỉ dùng 7 khối lệnh', 'dieuKien': [{'loai': 'soKhoiToiDa', 'khoi': 7}]},
        ],
        'goiY': [
            'Lấy ngón tay dò đường: từ chỗ robot tới ô vàng phải rẽ mấy lần? Sau đó đi về ô xanh theo hướng nào?',
            {'noiDung': 'Tới ô vàng có 3 đoạn, mỗi đoạn 2 phiến = 50 cm, trước mỗi đoạn là một lần quay 90°: phải, trái, phải. Từ ô vàng tới ô xanh là 5 phiến = 125 cm.', 'moSauLanThu': 1},
            {'noiDung': 'Lời giải 7 khối: **quay phải 90**, **đi tới 50**, **quay trái 90**, **đi tới 50**, **quay phải 90**, **đi tới 50**, **đi lùi 125**. Đi lùi nên không phải quay đầu.', 'moSauLanThu': 2},
        ],
        'thoiGianToiDa': 90,
    }, dict(XE_GON, xe=xe_gon('#1565c0'),
            chuongTrinh=[['phai', 90], ['di', 50], ['trai', 90], ['di', 50], ['phai', 90], ['di', 50], ['lui', 125]],
            giaiThichCode='Ba lần quay và đi 50 cm đưa xe tới ô vàng, cổng mở. Từ đó xe đi lùi 125 cm dọc hành lang, qua chỗ cổng, tới ô xanh mà không cần quay đầu.',
            sao=3))


if __name__ == '__main__':
    me_cung()
    dieu_kien()
    loops_2b()
    loops_5()
    dungeon_4()
