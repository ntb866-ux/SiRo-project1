# Sinh sân + bài + code mẫu "Mê cung nhiều lối" (chặng 03-cam-bien-cham-khoang-cach, bài 06).
# Chạy: python3 scripts/san/tao-me-cung-nhieu-loi.py
# Kết quả: san/me-cung-nhieu-loi/{world.json, nen.png, thumb.png},
#          thu-thach/03-cam-bien-cham-khoang-cach/06-me-cung-nhieu-loi.json,
#          code-mau/03-cam-bien-cham-khoang-cach/06-me-cung-nhieu-loi.json
#          và in lời giải đường ngắn nhất (dùng cho scripts/thu-thach/kiem-tra-cam-bien.js).
#
# Mê cung 7 × 7 ô, mỗi ô 40 cm (sân 280 cm). Dựng bằng "cây phát triển" (gần như quay lui) rồi đục thêm 4 bức
# tường để có vòng lặp (nhiều đường về đích). Không có phòng trống 2 × 2. Hạt giống chọn bằng tìm kiếm:
# đường ngắn nhất 16 bước ô và duy nhất, 8 đường đơn khác nhau, 10 ngõ cụt, bàn tay phải đi 40 bước ô.
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng. Ô (c, r): c từ trái sang, r từ dưới lên.
import json, os, random
from PIL import Image, ImageDraw, ImageFont

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'san-robot-ao')
N, O, CO = 7, 40, 280          # số ô mỗi cạnh, cạnh ô, cạnh sân (cm)
PX = 5                         # điểm ảnh mỗi cm (imageScale 2 → 1400 px = 280 cm)
HAT, THEM, PDFS = 17481, 4, 0.8
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]   # 0 lên, 1 phải, 2 xuống, 3 trái
S, G = (0, 0), (N - 1, N - 1)
DAY = 3                        # bề dày tường (cm)
CAO = 10


def tam(c):
    return (-CO / 2 + O * (c[0] + 0.5), -CO / 2 + O * (c[1] + 0.5))


def dung_me_cung():
    rnd = random.Random(HAT)
    op = set(); seen = {S}; act = [S]
    while act:
        i = len(act) - 1 if rnd.random() < PDFS else rnd.randrange(len(act))
        c = act[i]
        nb = [(c[0] + d[0], c[1] + d[1]) for d in DIRS]
        nb = [x for x in nb if 0 <= x[0] < N and 0 <= x[1] < N and x not in seen]
        if not nb:
            act.pop(i); continue
        x = rnd.choice(nb); seen.add(x); op.add(frozenset((c, x))); act.append(x)
    tuong = [frozenset(((c, r), (c + dc, r + dr))) for c in range(N) for r in range(N)
             for dc, dr in ((1, 0), (0, 1)) if c + dc < N and r + dr < N]
    tuong = [w for w in tuong if w not in op]
    rnd.shuffle(tuong); k = 0
    for w in tuong:
        if k >= THEM: break
        op.add(w); xau = False
        for c in range(N - 1):
            for r in range(N - 1):
                q = [(c, r), (c + 1, r), (c + 1, r + 1), (c, r + 1)]
                if all(frozenset((q[i], q[(i + 1) % 4])) in op for i in range(4)): xau = True
        if xau: op.discard(w); continue
        k += 1
    return op


def lang_gieng(op, c):
    return [(c[0] + d[0], c[1] + d[1]) for d in DIRS if frozenset((c, (c[0] + d[0], c[1] + d[1]))) in op]


def cac_duong(op):
    res = []
    def dfs(c, p, vis):
        if c == G: res.append(list(p)); return
        for x in lang_gieng(op, c):
            if x not in vis:
                vis.add(x); p.append(x); dfs(x, p, vis); p.pop(); vis.discard(x)
    dfs(S, [S], {S})
    res.sort(key=len)
    return res


def ban_tay_phai(op, h):
    c = S; buoc = 0
    while c != G and buoc < 5000:
        for t in (1, 0, -1, 2):
            nh = (h + t) % 4; d = DIRS[nh]; x = (c[0] + d[0], c[1] + d[1])
            if frozenset((c, x)) in op:
                h = nh; c = x; buoc += 1; break
    return buoc


op = dung_me_cung()
duong = cac_duong(op)
ngan = duong[0]
assert len(duong[1]) > len(ngan), 'đường ngắn nhất không duy nhất'
h0 = DIRS.index((ngan[1][0] - S[0], ngan[1][1] - S[1]))
W = ban_tay_phai(op, h0)
ngo_cut = [(i, j) for i in range(N) for j in range(N) if len(lang_gieng(op, (i, j))) == 1 and (i, j) not in (S, G)]
tren_duong = set(ngan)

# Lời giải đường ngắn nhất: các đoạn đi thẳng và chỗ rẽ
lenh = []; h = h0; i = 1
goc0 = h0 * 90
while i < len(ngan):
    d = (ngan[i][0] - ngan[i - 1][0], ngan[i][1] - ngan[i - 1][1]); nh = DIRS.index(d)
    if nh != h:
        t = (nh - h) % 4
        lenh.append(['phai', 90] if t == 1 else ['trai', 90]); h = nh
    if lenh and lenh[-1][0] == 'di': lenh[-1][1] += O
    else: lenh.append(['di', O])
    i += 1

print('hạt giống', HAT, '| số đường đơn', len(duong), '| ngắn nhất', len(ngan) - 1, 'ô | bàn tay phải', W, 'ô | ngõ cụt', len(ngo_cut))
print('hướng xuất phát', goc0)
print('LỜI GIẢI NGẮN NHẤT', json.dumps(lenh))
for r in range(N - 1, -1, -1):
    d1 = ''; d2 = ''
    for c in range(N):
        d1 += ('S' if (c, r) == S else 'G' if (c, r) == G else '*' if (c, r) in tren_duong else '·')
        d1 += ' ' if frozenset(((c, r), (c + 1, r))) in op else '|'
        d2 += ' ' if frozenset(((c, r), (c, r - 1))) in op else '-'; d2 += ' '
    print(d1); print(d2 if r else '')

# ---------------- tường: gộp các đoạn thẳng liền nhau ----------------
def hop(x, y, rong, dai):
    return {'type': 'box', 'position': [round(x, 2), round(y, 2), CAO / 2], 'size': [round(rong, 2), round(dai, 2), CAO],
            'color': '#7A8A9A', 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}

vat = []
# tường ngang (nằm giữa hai hàng r và r+1), gộp theo hàng
for r in range(N - 1):
    c = 0
    while c < N:
        if frozenset(((c, r), (c, r + 1))) not in op:
            c2 = c
            while c2 + 1 < N and frozenset(((c2 + 1, r), (c2 + 1, r + 1))) not in op: c2 += 1
            x0 = -CO / 2 + O * c; x1 = -CO / 2 + O * (c2 + 1)
            vat.append(hop((x0 + x1) / 2, -CO / 2 + O * (r + 1), x1 - x0 + DAY, DAY)); c = c2 + 1
        else: c += 1
for c in range(N - 1):
    r = 0
    while r < N:
        if frozenset(((c, r), (c + 1, r))) not in op:
            r2 = r
            while r2 + 1 < N and frozenset(((c, r2 + 1), (c + 1, r2 + 1))) not in op: r2 += 1
            y0 = -CO / 2 + O * r; y1 = -CO / 2 + O * (r2 + 1)
            vat.append(hop(-CO / 2 + O * (c + 1), (y0 + y1) / 2, DAY, y1 - y0 + DAY)); r = r2 + 1
        else: r += 1
print('số khối tường', len(vat))

# ---------------- ảnh nền ----------------
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def px(x, y): return ((x + CO / 2) * PX, (CO / 2 - y) * PX)
def nen(thu=False):
    im = Image.new('RGB', (CO * PX, CO * PX), (255, 255, 255)); d = ImageDraw.Draw(im)
    for c in range(N):
        for r in range(N):
            x, y = tam((c, r))
            mau = (255, 255, 255)
            if (c, r) == S: mau = (255, 236, 205)
            d.rectangle([px(x - O / 2, y + O / 2), px(x + O / 2, y - O / 2)], fill=mau, outline=(228, 233, 240), width=2)
            f = ImageFont.truetype(FONT, 3 * PX * 2)
            d.text(px(x - O / 2 + 3, y + O / 2 - 2), 'ABCDEFG'[c] + str(r + 1), fill=(205, 212, 222), font=f, anchor='la')
    return im


def luu(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2); f.write('\n')

SAN = os.path.join(GOC, 'san', 'me-cung-nhieu-loi')
os.makedirs(SAN, exist_ok=True)
im = nen()
im.save(os.path.join(SAN, 'nen.png'))
im.resize((300, 300), Image.LANCZOS).save(os.path.join(SAN, 'thumb.png'))
luu(os.path.join(SAN, 'world.json'), {
    'worldName': 'custom',
    'tenSan': 'Mê cung 7 × 7',
    'moTaSan': 'Sân phẳng 280 cm × 280 cm, chia lưới 7 × 7 ô, mỗi ô 40 cm. Cột A–G từ trái sang phải, hàng 1–7 từ dưới lên. Gốc tọa độ (0, 0) ở tâm sân.',
    'options': {
        'imageURL': 'san-robot-ao/san/me-cung-nhieu-loi/nen.png', 'groundType': 'box', 'imageScale': 2,
        'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
        'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
        'timer': 'none', 'objects': [], 'startPos': 'center'}})

# ---------------- bài ----------------
xs, ys = tam(S); gx, gy = tam(G)
vung = {'loiRa': {'ten': 'lối ra (ô G7)', 'tenEn': 'exit (cell G7)', 'x': gx, 'y': gy, 'rong': 32, 'dai': 32, 'mau': 'xanh'}}
for c in range(N):
    for r in range(N):
        if (c, r) not in tren_duong:
            x, y = tam((c, r))
            vung['lech_%d_%d' % (c, r)] = {'ten': 'ô %s%d (ngoài đường ngắn nhất)' % ('ABCDEFG'[c], r + 1),
                                           'tenEn': 'cell %s%d (off the shortest route)' % ('ABCDEFG'[c], r + 1),
                                           'x': x, 'y': y, 'rong': 28, 'dai': 28, 'an': True}
ten_o = lambda c: 'ABCDEFG'[c[0]] + str(c[1] + 1)
duong_ngan = ' → '.join(ten_o(c) for c in ngan)
bai = {
    'tieuDe': 'Mê cung nhiều lối',
    'tieuDeEn': 'Maze with many routes',
    'thuTu': 60,  # vị trí trong chặng (không có mục lục chung)
    'san': 'me-cung-nhieu-loi',
    'robot': 'co-ban',
    'cheDo': 'co-ban',
    'hienTiaDo': True,
    'soDo': ['khoangCach'],
    'viTriBatDau': {'x': xs, 'y': ys, 'goc': goc0},
    'vung': vung,
    'ketThucKhiVao': 'loiRa',
    'vatThe': vat,
    'deBai': 'Sân là một mê cung **7 × 7 ô**, mỗi ô rộng 40 cm. Robot ở ô **A1** (góc dưới bên trái), **lối ra** (ô xanh) ở ô **G7** (góc trên bên phải).\n\n'
             'Mê cung này **không chỉ có một lối**: có vòng lặp, nhiều đường khác nhau tới đích và nhiều **ngõ cụt**. Có đường ngắn, có đường vòng rất xa.\n\n'
             'Hãy cho robot tới lối ra. Bạn có hai cách: **để robot tự dò đường** bằng cảm biến siêu âm, hoặc **tự tìm đường trên bản đồ** rồi lập trình từng đoạn đi và chỗ rẽ. Robot chạm vào ô lối ra là xong.\n\n'
             '**Thử thách ba sao:** đi đúng **đường ngắn nhất**, không bước vào ô nào ngoài đường đó.',
    'nguyenLi': 'Có hai cách giải, ứng với hai kiểu tư duy khác nhau.\n\n'
                '**1. Dò đường (không cần bản đồ).** Quy tắc **bàn tay phải**: ở mỗi ô thử rẽ phải trước, không được thì đi thẳng, rồi rẽ trái, cuối cùng quay đầu. Robot luôn có tường bên phải, nên đi dọc theo một bức tường liền. Vì ô lối ra nằm ở góc, cạnh tường bao ngoài, cách này **chắc chắn tới đích**, nhưng đi theo mọi ngõ cụt nên **rất lâu** (ở mê cung này khoảng 40 ô, gấp hơn hai lần đường ngắn nhất 16 ô).\n\n'
                '**2. Lập kế hoạch trên bản đồ.** Nhìn toàn bộ sân, chọn ra đường ngắn nhất rồi viết thành các lệnh "đi N cm", "quay 90 độ". Đây là **tìm đường đi ngắn nhất**, ý tưởng đứng sau bản đồ chỉ đường trên điện thoại: khi biết toàn cục thì chọn được lộ trình tốt, khi không biết chỉ còn cách thử. Máy tính làm việc này bằng thuật toán duyệt theo lớp (BFS): tô số 0 ở ô xuất phát, các ô kề là 1, tiếp theo là 2, cho tới khi số chạm ô đích.\n\n'
                'Nói với học sinh: bàn tay phải giống đi trong nhà gương, chỉ cần không rời tay khỏi tường. Còn tìm đường ngắn nhất giống nhìn bản đồ từ trên cao rồi dùng bút tô lối đi.',
    'mucTieu': [
        {'loai': 'dungTrongVung', 'vung': 'loiRa', 'moTa': 'Robot tới lối ra'},
    ],
    'sao': [
        {'moTa': 'Robot tới được lối ra'},
        {'moTa': 'Không chạm tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
        {'moTa': 'Đi đúng đường ngắn nhất (16 ô), không vào ô nào ngoài đường đó',
         'dieuKien': [{'loai': 'khongVaoVung', 'vung': k} for k in vung if k.startswith('lech_')]},
    ],
    'goiY': [
        'Thử dùng ngón tay đi từ A1 tới G7 trên màn hình. Có mấy đường khác nhau? Đường nào ngắn nhất? Nhớ rằng bạn có thể đi hết các ngõ cụt rồi quay lại, nhưng như vậy mất thời gian.',
        {'noiDung': 'Cách dò đường: lặp mãi { **quay phải 90 độ**; **lặp cho đến khi** ⟨khoảng cách (cm) đo bởi cảm biến siêu âm > 25⟩ { **quay trái 90 độ** }; **đi tới 40 cm** }. Ô rộng 40 cm nên tường trước mặt cách chừng 10 cm, còn lối trống thì cảm biến đo được từ 30 cm trở lên.', 'moSauLanThu': 1},
        {'noiDung': 'Cách lập kế hoạch: viết ra danh sách "đi … cm" và "quay … độ". Mỗi ô là 40 cm, đi thẳng qua 2 ô thì **đi tới 80 cm**. Xe xuất phát hướng lên. Đường ngắn nhất đi qua các ô: ' + duong_ngan + '.', 'moSauLanThu': 3},
        {'noiDung': 'Lời giải đường ngắn nhất: ' + ', '.join(('đi tới %d cm' % l[1]) if l[0] == 'di' else ('quay %s 90 độ' % ('phải' if l[0] == 'phai' else 'trái')) for l in lenh) + '.', 'moSauLanThu': 5},
    ],
    'thoiGianToiDa': 600,
}
luu(os.path.join(GOC, 'thu-thach', '03-cam-bien-cham-khoang-cach', '06-me-cung-nhieu-loi.json'), bai)

luu(os.path.join(GOC, 'code-mau', '03-cam-bien-cham-khoang-cach', '06-me-cung-nhieu-loi.json'), {
    'bai': '03-cam-bien-cham-khoang-cach/06-me-cung-nhieu-loi',
    'tenXe': 'Xe siêu âm mũi',
    'giaiThichXe': 'Một siêu âm trên giá phía mũi. Quay xe để "nhìn" sang phải, sang trái: một cảm biến dùng cho cả ba hướng.',
    'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [],
           'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}], 'son': {'khung': '#2e7d32'}},
    'chuongTrinh': [['lapMai', [['phai', 90], ['lapDen', ['>', ['kc'], 25], [['trai', 90]]], ['di', 40]]]],
    'giaiThichCode': 'Quy tắc bàn tay phải: mỗi ô, quay phải trước; còn tường trước mặt thì quay trái cho tới khi trống; đi 40 cm sang ô kế. Tới được lối ra (2 sao) nhưng đi cả các ngõ cụt nên chưa phải đường ngắn nhất.',
    'sao': 2,
})
