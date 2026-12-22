# Sinh 2 bài về phanh (chặng cảm biến khoảng cách):
#   51 quãng đường phanh trên đường đóng băng (d tỉ lệ với bình phương tốc độ), 52 dừng êm trước quầy (tốc độ tỉ lệ với khoảng cách).
# Chạy: python3 scripts/san/tao-bai-phanh.py   (cần Pillow, node, phông DejaVu)
# Số đo và điều kiện về phanh: public/san-robot-ao/core/phanh.js. Góc chụp thumbnail: scripts/san/goc-chup/bai-phanh.json.
# Mô hình: Kenney Holiday Kit, Kenney Food Kit (CC0), có sẵn trong public/models.
import importlib.util, os, random

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k2 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k2)
Ve, vung, hop, mo_hinh, san_phang, luu_bai, goi_y = k2.Ve, k2.vung, k2.hop, k2.mo_hinh, k2.san_phang, k2.luu_bai, k2.goi_y
khoi_toi_da, SA_MUI, XE_GYRO, tam, tron, net = k2.khoi_toi_da, k2.SA_MUI, k2.XE_GYRO, k2.tam, k2.tron, k2.net
CHANG = '03-cam-bien-cham-khoang-cach/'


def xe_sieu_am(son):
    return {'sa': [SA_MUI], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': son}}


# ---------- 51. Quãng đường phanh ----------
def quang_duong_phanh():
    san = 'duong-dong-bang'
    v = Ve(140, 240, (232, 240, 246))
    r = random.Random(51)
    for _ in range(260):
        x, y = r.uniform(-70, 70), r.uniform(-120, 120)
        tron(v, x, y, r.uniform(0.5, 1.6), r.choice([(218, 229, 238), (246, 250, 253)]))
    v.hop(0, 0, 52, 240, (150, 182, 204))
    for x in (-25, 25):
        v.hop(x, 0, 1.2, 240, (236, 244, 250))
    for _ in range(46):      # vết xước trên mặt băng
        x, y = r.uniform(-22, 18), r.uniform(-116, 110)
        net(v, [(x, y), (x + r.uniform(2, 6), y + r.uniform(4, 12))], (184, 209, 226), 0.4)
    san_phang(san, 'Con đường đóng băng', 'Đường thẳng rộng 50 cm phủ băng giữa cánh đồng tuyết, sân 140 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    cay = [mo_hinh('Kenny.nl - Holiday/treePineSnow.glb', x, y, c * 1.6, c, g, False)
           for x, y, c, g in ((-46, -84, 13, 0), (50, -52, 15, 40), (-52, -18, 16, 80), (44, 12, 12, 20), (-42, 50, 14, 10), (52, 78, 16, 60), (-54, 100, 13, 30))]

    def ban(y):
        """y: mặt trước của rào chắn."""
        rao = [hop(-20 + 8 * i, y + 2, 8, 4, 10, '#D32F2F' if i % 2 == 0 else '#FAFAFA') for i in range(6)]
        return {'vatThe': rao + [tam(0, y - 20, 48, 2, '#2E7D32')]}
    luu_bai(CHANG + '51-quang-duong-phanh', san, {
        'tieuDe': 'Quãng đường phanh', 'tieuDeEn': 'Braking distance', 'thuTu': 510,
        'soDo': ['khoangCach', 'tocDo', 'tocDoPhanh', 'quangPhanh'], 'hienTiaDo': True,
        'matSan': {'maSat': 0.1},
        'viTriBatDau': {'x': 0, 'y': -100, 'goc': 0}, 'vatThe': cay,
        'bienThe': [ban(y) for y in (60, 38, 84, 72)],
        'deBai': 'Mặt đường **đóng băng**, bánh xe bám rất kém. Phía trước có một **rào chắn**, mỗi lần bấm Chạy lại ở một chỗ khác. Robot phải dừng sao cho mắt siêu âm cách rào **20 cm** (vạch xanh lá).\n\n'
                 'Ra lệnh dừng rồi, xe vẫn **trượt thêm** một đoạn. Đoạn đó gọi là **quãng đường phanh**.\n\n'
                 '**Bước 1, đo.** Đặt tốc độ **20 %**, cho xe chạy tới khi khoảng cách nhỏ hơn 60 cm thì dừng lại. Đọc **quãng đường phanh** trên bảng số đo. Làm lại với **40 %** và **60 %**, ghi ba kết quả ra giấy.\n\n'
                 '**Bước 2, tính.** Tìm quy luật của ba con số, rồi dự đoán quãng đường phanh ở **75 %** (tốc độ cao nhất của xe này). Phải ra lệnh dừng khi còn cách rào bao nhiêu để xe trượt tới đúng 20 cm?',
        'nguyenLi': 'Bánh đã khóa nhưng xe vẫn trượt vì có **quán tính**. Chỉ có lực **ma sát** cản lại, và trên băng lực này nhỏ. Lúc bắt đầu phanh, xe có động năng ½mv². Ma sát phải sinh công F·d để lấy hết động năng đó: F·d = ½mv², suy ra **d = v² : (2a)**, với a = F : m là độ lớn gia tốc hãm.\n\n'
                    'Vì có **v bình phương**, tốc độ gấp **2** thì quãng đường phanh gấp **4**, tốc độ gấp **3** thì gấp **9**. Trên đường này a khoảng 58 cm/s². Ở 40 %, xe chạy 23 cm/s và trượt khoảng 4,6 cm. Lên 75 %, tốc độ gấp 1,875 lần, nên quãng đường phanh gấp 1,875² ≈ 3,5 lần, khoảng **16 cm**.\n\n'
                    'Trên sân khô bình thường, cùng tốc độ đó xe chỉ trượt khoảng 2 cm. Đường trơn làm a nhỏ đi, nên d dài ra. Ô tô thật còn phải cộng thêm quãng đường đi trong lúc tài xế **phản xạ**, khoảng 1 giây.\n\n'
                    'Nói với học sinh: bạn chạy trên sàn nhà ướt rồi đứng khựng lại, chân vẫn trượt đi. Chạy nhanh gấp đôi thì không trượt xa gấp đôi mà xa gấp **bốn**. Vì vậy trời mưa phải đi chậm và giữ khoảng cách xa hơn.',
        'mucTieu': [{'loai': 'khoangCachCuoi', 'tu': 10, 'den': 30, 'moTa': 'Dừng gần vạch: cách rào từ 10 đến 30 cm'},
                    {'loai': 'khongChamTuong', 'moTa': 'Không đâm vào rào'}],
        'sao': [
            {'moTa': 'Dừng cách rào từ 10 đến 30 cm'},
            {'moTa': 'Phanh khi đang chạy nhanh: từ 40 cm/s trở lên', 'dieuKien': [{'loai': 'tocDoKhiPhanh', 'tu': 40}]},
            {'moTa': 'Tính đúng: phanh từ 40 cm/s mà vẫn dừng cách rào 16 đến 24 cm',
             'dieuKien': [{'loai': 'tocDoKhiPhanh', 'tu': 40}, {'loai': 'khoangCachCuoi', 'tu': 16, 'den': 24}]},
        ],
        'goiY': goi_y('So quãng đường phanh ở 40 % với ở 20 %. Tốc độ gấp đôi, quãng đường phanh có gấp đôi không?',
                      'Ở 20 % xe trượt khoảng 1 cm, ở 40 % khoảng 4,6 cm, ở 60 % khoảng 10,4 cm. Tỉ lệ gần với 1 : 4 : 9, tức là 1², 2², 3². Ở 75 %, tốc độ gấp 75 : 60 = 1,25 lần so với 60 %.',
                      'Ở 75 %: 10,4 × 1,25² ≈ 16 cm. Lời giải: đặt tốc độ **75**; chạy tới mãi; chờ đến khi khoảng cách < **38**; dừng lại. Số 38 gồm 20 cm còn lại, 16 cm trượt và khoảng 2 cm xe kịp chạy giữa hai lần đọc cảm biến.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi nhìn thẳng vào rào chắn. Con quay trên nắp giữ xe chạy thẳng lúc tăng tốc trên băng.',
        'xe': xe_sieu_am('#0277bd'),
        'chuongTrinh': [['toc', 75], ['chay'], ['cho', ['<', ['kc'], 38]], ['dung']],
        'giaiThichCode': 'Xe chạy 75 % (khoảng 43 cm/s) và ra lệnh dừng khi còn cách rào 38 cm. Xe trượt thêm khoảng 16 cm trên băng rồi đứng lại cách rào khoảng 20 cm.',
        'sao': 3,
    })


# ---------- 52. Dừng êm ----------
def dung_em():
    san = 'quan-pho'
    v = Ve(140, 240, (244, 232, 208))
    for i in range(-4, 4):
        for j in range(-6, 6):
            if (i + j) % 2:
                v.hop(i * 20 + 10, j * 20 + 10, 20, 20, (226, 203, 166))
    v.hop(0, 0, 34, 240, (173, 74, 62))
    for x in (-15.5, 15.5):
        v.hop(x, 0, 1, 240, (238, 200, 120))
    san_phang(san, 'Quán phở', 'Sàn gạch ca rô có thảm đỏ rộng 34 cm chạy dọc giữa quán, sân 140 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    def bat(x, y, z0, tep='bowlSoup', c=14):
        m = mo_hinh('Kenny.nl - Food/%s.glb' % tep, x, y, 0.23 * c, c, 0, False)
        m['position'][2] = round(z0 + 0.115 * c, 2)
        return m
    ban_an = []
    for x, y in ((-48, -70), (48, -30), (-48, 10), (48, 50)):
        ban_an += [hop(x, y, 22, 22, 8, '#8D5B3A'), bat(x - 4, y - 3, 8), bat(x + 5, y + 5, 8, 'bowlBroth')]

    def ban(y):
        """y: mặt trước của quầy."""
        return {'vatThe': [hop(0, y + 7, 60, 14, 9, '#6D4C41'), hop(0, y + 7, 62, 15, 1, '#A1887F', False, z0=9), bat(-18, y + 7, 10), bat(18, y + 7, 10, 'bowlBroth')]}
    luu_bai(CHANG + '52-dung-em-truoc-tuong', san, {
        'tieuDe': 'Bưng phở: dừng thật êm', 'tieuDeEn': 'Carry the soup: stop gently', 'thuTu': 520,
        'soDo': ['khoangCach', 'tocDo', 'giamToc'], 'hienTiaDo': True,
        'giaTocBanh': 2.5,
        'viTriBatDau': {'x': 0, 'y': -100, 'goc': 0}, 'vatThe': ban_an,
        'bienThe': [ban(y) for y in (70, 50, 90, 80)],
        'deBai': 'Robot bưng một **tô phở đầy** tới quầy ở cuối thảm đỏ. Quầy ở một chỗ khác mỗi lần bấm Chạy. Xe phải dừng khi mắt siêu âm cách quầy từ **8 đến 13 cm**.\n\n'
                 'Phanh gấp thì nước phở sánh ra ngoài. Bảng số đo có dòng **giảm tốc mạnh nhất**: mỗi giây xe mất đi bao nhiêu cm/s. Tô phở chịu được tối đa **120 cm/s²**.\n\n'
                 'Thử kiểu **bật tắt** trước: chạy nhanh, tới gần thì dừng. Xem số giảm tốc. Chạy thật chậm thì phở không đổ, nhưng khách đợi lâu.\n\n'
                 'Có cách vừa nhanh vừa êm: **càng gần quầy, xe càng chậm**. Tốc độ có thể là một **phép tính** thay cho một con số cố định không?',
        'nguyenLi': 'Khi xe hãm đột ngột, nước phở vẫn muốn đi tiếp với tốc độ cũ vì có **quán tính**, nên dồn về phía trước và tràn ra. Đại lượng quyết định là **gia tốc**: a = Δv : Δt. Cùng giảm từ 44 cm/s về 0, hãm trong 0,2 giây thì a = 220 cm/s², hãm trong 1 giây thì chỉ 44 cm/s².\n\n'
                    'Kiểu bật tắt chỉ có hai mức: chạy hết tốc độ hoặc dừng. Kiểu **tỉ lệ** đặt tốc độ (%) = **K × (khoảng cách − 10)**. Còn xa, kết quả lớn hơn 100 nên xe chạy hết tốc độ. Lại gần, tốc độ giảm dần theo khoảng cách. Mỗi giây xe đi được một phần nhất định của đoạn còn lại, nên khoảng cách giảm theo **hàm mũ**, giống nước nóng nguội dần: lúc đầu nhanh, càng về sau càng chậm.\n\n'
                    'K lớn thì tới nhanh nhưng hãm gắt, K nhỏ thì êm nhưng lề mề. K từ 2 đến 3 hợp với xe này. Thang máy và tàu điện cũng giảm tốc dần trước khi dừng để khách không bị chúi người.\n\n'
                    'Nói với học sinh: bạn bưng bát canh đầy từ bếp ra bàn. Bạn không chạy rồi đứng khựng lại, mà bước chậm dần khi tới gần bàn. Robot làm y như vậy, chỉ khác là nó tính bước chân bằng một phép nhân.',
        'mucTieu': [{'loai': 'khoangCachCuoi', 'tu': 8, 'den': 13, 'moTa': 'Dừng cách quầy từ 8 đến 13 cm'},
                    {'loai': 'khongChamTuong', 'moTa': 'Không đụng quầy'},
                    {'loai': 'giamTocToiDa', 'cmS2': 120, 'moTa': 'Phở không sánh: giảm tốc không quá 120 cm/s²'}],
        'sao': [
            {'moTa': 'Dừng đúng chỗ, phở không sánh'},
            {'moTa': 'Phở còn nóng: tối đa 6,5 giây', 'dieuKien': [{'loai': 'thoiGianDuoi', 'giay': 6.5}]},
            {'moTa': 'Tối đa 3 khối lệnh', 'dieuKien': [khoi_toi_da(3)]},
        ],
        'goiY': goi_y('Khi bưng bát canh, bạn đi nhanh nhất ở đoạn nào và chậm nhất ở đoạn nào? Con số nào robot đọc được cho biết nó đang ở đoạn nào?',
                      'Dùng khối **chạy bánh trái … % bánh phải … %** trong vòng lặp, và đặt vào cả hai ô phép tính **(khoảng cách − 10) × 2**. Cách quầy 40 cm thì ra 60 %, cách 15 cm thì ra 10 %.',
                      'Lời giải 3 khối: **lặp cho đến khi** khoảng cách < 12 { chạy bánh trái (khoảng cách − 10) × 2,5, bánh phải (khoảng cách − 10) × 2,5 }; dừng lại.'),
        'thoiGianToiDa': 40,
    }, {
        'tenXe': 'Xe siêu âm mũi',
        'giaiThichXe': 'Một siêu âm trên giá phía mũi nhìn thẳng vào quầy và đo khoảng cách liên tục. Con quay trên nắp để xem xe có lệch hướng không.',
        'xe': xe_sieu_am('#ad1457'),
        'chuongTrinh': [['lapDen', ['<', ['kc'], 12], [['banh', ['*', ['-', ['kc'], 10], 2.5], ['*', ['-', ['kc'], 10], 2.5]]]], ['dung']],
        'giaiThichCode': 'Mỗi vòng lặp đọc khoảng cách, trừ 10 rồi nhân 2,5 làm tốc độ cho hai bánh. Ở xa, kết quả vượt 100 nên xe chạy hết tốc độ. Từ khoảng 40 cm trở vào, xe chậm dần. Còn 12 cm thì tốc độ chỉ khoảng 5 %, dừng lại rất nhẹ.',
        'sao': 3,
    })


if __name__ == '__main__':
    quang_duong_phanh()
    dung_em()
