# Sinh 4 bài đệm của chặng 10 "Sân thi robot". Mỗi bài tập riêng một kĩ năng, đặt ngay trước một bài khó:
#   23 bám mép vạch       → trước 05 đường đua dò line
#   24 vòng quanh một cột → trước 06 vòng quanh ba cột
#   25 né một cột màu     → trước 08 xe tự lái né cột màu
#   26 đẩy một lon        → trước 10 gom lon vào gôn
# Lí do: học sinh ảo làm thử (12/2026) kẹt ở bốn bài khó vì phải ghép nhiều kĩ năng cùng lúc.
# Chạy: python3 scripts/san/tao-bai-dem-san-thi.py
# Tệp này đứng riêng, không nạp tao-bai-san-thi*.py: nạp các tệp đó sẽ ghi đè đề và gợi ý đã sửa của 22 bài cũ.
import json, math, os
from PIL import Image, ImageDraw

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'san-robot-ao')
CHANG = '12-san-thi-robot'
PX, TO = 5, 4                                    # điểm ảnh mỗi cm; vẽ to gấp 4 rồi thu nhỏ cho mép mịn
TRANG, DEN = (250, 250, 248), (20, 20, 20)
GYRO = {'loai': 'gyro', 'x': -3, 'z': 3.95}


def ghi(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def luu(thu, ten, du_lieu):
    ghi(os.path.join(GOC, thu, CHANG, ten + '.json'), du_lieu)


class San:
    """Ảnh nền sân rong × dai (cm), gốc ở tâm, y lên trên"""

    def __init__(self, rong, dai):
        self.rong, self.dai = rong, dai
        self.anh = Image.new('RGB', (rong * PX * TO, dai * PX * TO), TRANG)
        self.d = ImageDraw.Draw(self.anh)

    def p(self, x, y):
        return (self.rong / 2 + x) * PX * TO, (self.dai / 2 - y) * PX * TO

    def o(self, x, y, rong, dai, vien=0, **k):
        self.d.rectangle([*self.p(x - rong / 2, y + dai / 2), *self.p(x + rong / 2, y - dai / 2)], width=round(vien * PX * TO), **k)

    def tron(self, x, y, r, vien=0, **k):
        self.d.ellipse([*self.p(x - r, y + r), *self.p(x + r, y - r)], width=round(vien * PX * TO), **k)

    def luu(self, ten, ten_san, mo_ta):
        thu_muc = os.path.join(GOC, 'san', ten)
        os.makedirs(thu_muc, exist_ok=True)
        self.anh.resize((self.rong * PX, self.dai * PX), Image.LANCZOS).save(os.path.join(thu_muc, 'nen.png'), optimize=True)
        ghi(os.path.join(thu_muc, 'world.json'), {
            'worldName': 'custom', 'tenSan': ten_san, 'moTaSan': mo_ta,
            'options': {
                'imageURL': 'san-robot-ao/san/%s/nen.png' % ten, 'groundType': 'box', 'imageScale': 2, 'uScale': 1, 'vScale': 1,
                'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1,
                'groundRestitution': 0, 'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
            },
        })


def vung(x, y, rong, dai, ten=None, ten_en=None, an=True):
    v = {'x': x, 'y': y, 'rong': rong, 'dai': dai}
    if ten:
        v['ten'], v['tenEn'] = ten, ten_en
        if an:
            v['an'] = True
    return v


def khoi(loai, ten, ten_en):
    return {'loai': 'dungKhoi', 'khoi': loai, 'tenKhoi': ten, 'tenKhoiEn': ten_en}


def tru(x, y, duong_kinh, cao, mau, vat_li, ten, ten_en):
    return {'type': 'cylinder', 'position': [x, y, cao / 2], 'size': [cao, duong_kinh], 'color': mau, 'physicsOptions': vat_li,
            'castShadows': False, 'receiveShadows': False, 'ten': ten, 'tenEn': ten_en}


def goi_y(a, b, c):
    return [a, {'noiDung': b, 'moSauLanThu': 2}, {'noiDung': c, 'moSauLanThu': 4}]


def cau(hoi, dung, sai, vi_sao):
    return {'hoi': hoi, 'dung': dung, 'sai': sai, 'viSao': vi_sao}


giay = lambda n: {'loai': 'thoiGianDuoi', 'giay': n}
CHUNG = {'robot': 'co-ban', 'cheDo': 'co-ban'}

# ===========================================================================
# 23. Bám mép vạch: một khúc cong nhẹ, chỉ lo việc giữ mắt giữa ở mép vạch
# ===========================================================================
Y0 = -20
DUONG = [('thang', 70), ('cua', 50, -45), ('thang', 20), ('cua', 50, 45), ('thang', 40)]
x, y, h, tim = -100.0, float(Y0), 90.0, []
for doan in DUONG:
    dai = doan[1] if doan[0] == 'thang' else math.radians(abs(doan[2])) * doan[1]
    n = round(dai * 4)
    cong = 0 if doan[0] == 'thang' else doan[2] / n
    for _ in range(n):
        g = math.radians(h + cong / 2)
        x, y, h = x + math.sin(g) * dai / n, y + math.cos(g) * dai / n, h + cong
        tim.append((x, y))
s = San(240, 120)
for a, b in [(-100, Y0)] + tim:
    s.tron(a, b, 1.5, fill=DEN)
s.o(x, y, 5, 24, fill=DEN)
s.luu('bam-mep-vach', 'Bám mép vạch', 'Sân 240 cm × 120 cm nền trắng. Một vạch đen rộng 3 cm dài khoảng 2 m: đoạn thẳng, một khúc cong nhẹ rồi thẳng. Vạch ngang dày ở cuối là đích.')
B = '23-bam-mep-vach'
luu('thu-thach', B, dict(CHUNG, **{
    'tieuDe': 'Bám mép vạch', 'tieuDeEn': 'Follow the edge of the line', 'thuTu': 45, 'san': 'bam-mep-vach',
    'viTriBatDau': {'x': -104, 'y': Y0 - 1.5, 'goc': 90},
    'vung': {'giua': vung(0, 0, 40, 60, 'khúc cong', 'the bend'), 'dich': vung(round(x - 12, 1), round(y, 1), 24, 24, 'vạch đích', 'finish line')},
    'soDo': ['doSangGiua', 'doSangPhai'], 'nguong': 50, 'thoiGianToiDa': 60,
    'deBai': ('Bài tập trước khi vào **Đường đua dò line**. Đường ở đây chỉ dài khoảng 2 m và cong nhẹ một lần. Hãy cho xe đi dọc vạch tới **vạch ngang dày** rồi dừng.\n\n'
              'Xe không tự bám vạch. Nó chỉ đi theo hai tốc độ bạn đặt cho hai bánh, nên chương trình phải **hỏi mắt giữa nhiều lần** và chỉnh hai bánh sau mỗi lần hỏi.\n\n'
              'Xe có 2 mắt dò line dưới mũi, chọn mắt trong ô nhỏ của khối đo độ sáng:\n\n'
              '- **Mắt giữa** (trên khối ghi là trái, ở cổng 3) nằm đúng trên **mép phải** của vạch. Xe lệch sang phải thì mắt thấy trắng, lệch sang trái thì thấy đen.\n'
              '- **Mắt phải** (cổng 5) nằm trên nền trắng. Tới vạch ngang thì **cả hai mắt** cùng thấy đen.\n\n'
              'Khối đo độ sáng dùng được nhiều lần, mỗi khối chọn một mắt.\n\n'
              'Nền trắng cho số đo khoảng 90, vạch đen khoảng 10, đúng mép thì khoảng 50.'),
    'nguyenLi': ('**Vì sao bám mép mà không bám giữa vạch?** Ở giữa vạch, lệch sang trái hay sang phải thì mắt cũng thấy trắng như nhau, xe không biết phải nắn về bên nào. '
                 'Ở mép thì hai bên khác nhau: một bên đen, một bên trắng.\n\n'
                 '**Số đo cho biết lệch bao nhiêu.** Mắt nhìn một đốm nhỏ trên sàn. Đốm nằm nửa trên vạch, nửa trên nền thì số đo ở khoảng giữa. Càng lệch, số đo càng xa khoảng giữa đó. '
                 'Vì vậy xe có thể nắn nhẹ khi lệch ít và nắn mạnh khi lệch nhiều. Cách này gọi là **lái tỉ lệ**.\n\n'
                 '**Xe rẽ nhờ đâu?** Hai bánh quay khác tốc độ thì xe cong về phía bánh chậm.\n\n'
                 'Nói với học sinh: bạn đi men theo mép thảm trong phòng tối. Chân thấy êm là đang ở trên thảm, thấy lạnh là đã bước ra ngoài.'),
    'mucTieu': [{'loai': 'denVung', 'vung': 'giua', 'moTa': 'Đi qua khúc cong'}, {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng ở vạch đích'}],
    'sao': [
        {'moTa': 'Đi hết đường và dừng ở vạch đích'},
        {'moTa': 'Lái tỉ lệ: dùng khối phép tính (+ − × ÷)', 'dieuKien': [khoi('math_arithmetic', 'phép tính (+ − × ÷)', 'arithmetic (+ − × ÷)')]},
        {'moTa': 'Về đích trong 12 giây', 'dieuKien': [giay(12)]},
    ],
    'goiY': goi_y(
        'Đặt ngón tay lên mép một tờ giấy đen, nhắm mắt lại và nhờ bạn đọc "đen" hoặc "trắng". Nghe "trắng" thì bạn nhích tay về phía nào? Nghe "đen" thì sao? Bạn phải nghe bao nhiêu lần mới đi hết mép giấy?',
        'Mỗi lần hỏi mắt giữa, xe chỉ cần chọn một trong hai kiểu cong: về phía vạch hoặc ra xa vạch. Muốn xe cong về một phía thì bánh nào phải chậm lại? Còn lúc nào thì xe thôi hỏi và dừng hẳn?',
        'Nhìn xe chạy: nó bỏ vạch ngay từ đầu thì có thể hai kiểu cong đang bị đổi chỗ cho nhau. Nó theo được đoạn thẳng rồi văng ở khúc cong thì so độ chênh hai bánh với độ cong của đường. Nó dừng ngay khi vừa chạy thì xem lại câu hỏi về vạch đích: chỉ riêng mắt giữa thấy đen thì đã chắc là tới đích chưa? Mắt nào chỉ gặp đen ở vạch đích?'),
}))
LECH = ['bien', 'lệch']
luu('code-mau', B, {
    'bai': CHANG + '/' + B, 'tenXe': 'Xe tập bám mép vạch: 2 mắt dò line',
    'giaiThichXe': 'Giống xe của bài Đường đua dò line: mắt giữa nằm trên mép phải của vạch, mắt phải nằm trên nền trắng để nhận ra vạch đích.',
    'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': 0}, {'loai': 'doLine', 'x': 3}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#dc2626'}},
    'chuongTrinh': [['lapDen', ['va', ['<', ['sang', 'PHAI'], 50], ['<', ['sang', 'GIUA'], 50]], [
        ['datBien', 'lệch', ['-', ['sang', 'GIUA'], 50]],
        ['banh', ['-', 45, ['*', 0.4, LECH]], ['+', 45, ['*', 0.4, LECH]]]]], ['dung']],
    'giaiThichCode': 'Mỗi vòng lặp đo độ lệch khỏi mép vạch, rồi cho hai bánh chênh nhau theo độ lệch đó. Cả hai mắt cùng thấy đen thì dừng.',
    'sao': 3,
})
luu('cau-hoi', B, {'cauHoi': [
    cau('Vì sao xe bám mép vạch dễ hơn bám giữa vạch?', 'Ở mép, lệch hai bên cho hai số đo khác nhau', ['Mép vạch tối hơn giữa vạch', 'Ở mép, xe chạy nhanh hơn', 'Mắt dò line chỉ đọc được ở mép'],
        'Một bên là đen, một bên là trắng, nên xe biết phải nắn về phía nào.'),
    cau('Bánh trái chạy nhanh hơn bánh phải thì xe cong về bên nào?', 'Bên phải', ['Bên trái', 'Vẫn đi thẳng', 'Đi lùi'], 'Xe cong về phía bánh chậm, vì bánh nhanh lăn được quãng dài hơn.'),
    cau('Mắt giữa đọc 50, tức là đúng mép vạch. Khi lái tỉ lệ thì hai bánh nên thế nào?', 'Chạy gần đều nhau', ['Bánh trái dừng hẳn', 'Bánh phải nhanh gấp đôi', 'Cả hai dừng lại'], 'Độ lệch gần 0 nên phần nắn cũng gần 0.'),
]})

# ===========================================================================
# 24. Vòng quanh một cột: một cung tròn, đo góc bằng con quay
# ===========================================================================
R = 22
s = San(160, 140)
s.tron(0, 10, R, vien=0.6, outline=(196, 206, 218))
s.o(R, -57, 26, 3, fill=(37, 99, 205))
s.o(55, 10 - R, 30, 30, vien=1, outline=(22, 130, 70))
s.luu('vong-quanh-mot-cot', 'Vòng quanh một cột', 'Sân 160 cm × 140 cm nền trắng, một cột cam ở giữa. Vòng tròn mờ bán kính 22 cm quanh cột là đường gợi ý. Ô đích viền xanh lá ở bên phải.')
B = '24-vong-quanh-mot-cot'
BEN = [('phai', 1, 0, 'bên phải cột', 'right of the post'), ('tren', 0, 1, 'phía trên cột', 'above the post'),
       ('trai', -1, 0, 'bên trái cột', 'left of the post'), ('duoi', 0, -1, 'phía dưới cột', 'below the post')]
v = {t: vung(a * 25, 10 + b * 25, 26, 26, ten, en) for t, a, b, ten, en in BEN}
v['dich'] = vung(55, 10 - R, 30, 30, 'ô về đích', 'finish box', an=False)
luu('thu-thach', B, dict(CHUNG, **{
    'tieuDe': 'Vòng quanh một cột', 'tieuDeEn': 'Around one post', 'thuTu': 55, 'san': 'vong-quanh-mot-cot',
    'viTriBatDau': {'x': R, 'y': -45, 'goc': 0}, 'vung': v,
    'vatThe': [tru(0, 10, 8, 12, '#EA7317', 'fixed', 'cột', 'post')],
    'soDo': ['quayThan', 'quangDuong', 'thoiGian'], 'thoiGianToiDa': 60,
    'deBai': ('Bài tập trước khi vào **Vòng quanh ba cột**. Ở đây chỉ có một cột. Cho xe vòng quanh cột **ngược chiều kim đồng hồ**, rồi đi vào ô viền xanh lá và dừng.\n\n'
              'Xe phải đi qua bốn phía của cột theo đúng thứ tự: **phải, trên, trái, dưới** (nhìn hình sân từ trên xuống).\n\n'
              'Số đo:\n\n'
              '- Xe xuất phát ở dưới, mũi chỉ lên. Đi tới **55 cm** thì xe ở ngay bên phải cột, đứng đúng trên vòng tròn mờ, mũi vẫn chỉ lên. Từ chỗ này xe bắt đầu vòng.\n'
              '- Vòng tròn mờ quanh cột có bán kính 22 cm, là đường nên đi của điểm giữa hai bánh.\n'
              '- Ô đích nằm ngang với phía dưới của vòng tròn, tâm ô cách cột 55 cm về bên phải.\n'
              '- Con quay đếm góc: quay phải thì số tăng, quay trái thì số giảm (ra số âm).'),
    'nguyenLi': ('**Cung tròn.** Hai bánh nằm trên cùng một trục. Khi xe đi vòng, bánh ngoài phải lăn quãng dài hơn bánh trong trong cùng thời gian, nên phải quay nhanh hơn. '
                 'Gọi R là bán kính vòng, b là khoảng cách hai bánh (xe này 11,4 cm):\n\n'
                 'tốc độ bánh trong ÷ tốc độ bánh ngoài = (R − b/2) ÷ (R + b/2)\n\n'
                 'Hai tốc độ càng gần nhau thì vòng càng to.\n\n'
                 'Vòng sang phải thì mọi thứ đổi bên: bánh trái thành bánh ngoài và số đo góc tăng lên.\n\n'
                 '**Đo góc bằng con quay.** Đi một phần tư vòng tròn thì thân xe quay 90°. Con quay đo góc thật của thân xe, nên cho biết xe đã đi được bao nhiêu phần của vòng.\n\n'
                 'Nói với học sinh: hai bạn khoác vai đi quanh một cái cây. Bạn ở ngoài phải bước dài hơn, nếu không thì cả hai không đi vòng được.'),
    'mucTieu': [{'loai': 'quaCacVung', 'vung': [t[0] for t in BEN], 'theoThuTu': True, 'moTa': 'Vòng quanh cột: phải, trên, trái, dưới'}, {'loai': 'dungTrongVung', 'vung': 'dich'}],
    'sao': [
        {'moTa': 'Vòng quanh cột rồi dừng ở ô đích'},
        {'moTa': 'Không chạm cột', 'dieuKien': [{'loai': 'khongChamTuong'}]},
        {'moTa': 'Chạy cung tròn bằng khối chạy hai bánh, xong trong 25 giây',
         'dieuKien': [khoi('sra_chay_banh', 'chạy bánh trái … bánh phải …', 'run left wheel … right wheel …'), giay(25)]},
    ],
    'goiY': goi_y(
        'Hai bạn khoác vai đi vòng quanh một cái ghế, ngược chiều kim đồng hồ. Bạn bên trái hay bạn bên phải phải bước dài hơn? Hai bạn đó là hai bánh nào của xe?',
        'Dùng bút chì đi thử trên hình: từ bên phải cột vòng lên trên, sang trái rồi xuống dưới. Lúc vào vòng mũi bút chỉ hướng nào, lúc ra khỏi vòng chỉ hướng nào? Vậy thân xe đã quay bao nhiêu độ, và xe biết đủ góc nhờ cái gì?',
        'Xe vòng mãi không dừng thì xem số đo "Thân xe đã quay": khi vòng sang trái, số đó tăng hay giảm, và điều kiện dừng của bạn có bao giờ đúng không? Xe chạm cột hoặc vòng quá rộng thì so tỉ số hai bánh của bạn với tỉ số ở phần "Vì sao robot làm được vậy?". Ra khỏi vòng mà mũi xe chưa chỉ đúng về ô đích thì phần góc thiếu phải quay bù.'),
}))
luu('code-mau', B, {
    'bai': CHANG + '/' + B, 'tenXe': 'Xe gọn chỉ có con quay', 'giaiThichXe': 'Giống xe của bài Vòng quanh ba cột: chỉ cần con quay để đo góc thân xe.',
    'xe': {'sa': [], 'duoi': [], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#ef6c00'}},
    'chuongTrinh': [['di', 55], ['goc0'], ['banh', 24, 40], ['cho', ['<', ['goc'], -264]], ['dung'], ['trai', ['+', 270, ['goc']]], ['di', 55], ['dung']],
    'giaiThichCode': 'Đi tới ngang cột, đặt góc về 0, cho hai bánh chạy khác tốc độ, đợi gần đủ góc thì dừng, quay bù phần còn thiếu rồi chạy thẳng vào ô đích.',
    'sao': 3,
})
luu('cau-hoi', B, {'cauHoi': [
    cau('Xe vòng sang trái quanh cột. Bánh nào phải quay nhanh hơn?', 'Bánh phải', ['Bánh trái', 'Hai bánh bằng nhau', 'Bánh nhỏ phía trước'], 'Bánh phải ở phía ngoài vòng tròn nên phải lăn quãng dài hơn.'),
    cau('Muốn vòng tròn to hơn thì đổi hai tốc độ thế nào?', 'Cho hai tốc độ gần nhau hơn', ['Cho hai tốc độ xa nhau hơn', 'Tăng cả hai cùng một tỉ lệ', 'Giảm cả hai cùng một tỉ lệ'], 'Tỉ số hai tốc độ quyết định bán kính. Tỉ số càng gần 1 thì vòng càng to.'),
    cau('Xe đi hết nửa vòng tròn thì thân xe đã quay bao nhiêu độ?', '180 độ', ['90 độ', '270 độ', '360 độ'], 'Cả vòng tròn là 360 độ, nửa vòng là 180 độ.'),
]})

# ===========================================================================
# 25. Né một cột màu: một cạnh đường của bài xe tự lái
# ===========================================================================
s = San(120, 200)
s.o(0, -88, 40, 6, fill=(37, 99, 205))
s.o(0, 50, 40, 24, vien=1, outline=(22, 130, 70))
s.luu('ne-mot-cot-mau', 'Né một cột màu', 'Sân 120 cm × 200 cm, một đoạn đường thẳng có một cột màu đỏ hoặc xanh lá đứng giữa đường. Màu và chỗ đứng của cột đổi theo từng phiên bản. Ô đích viền xanh lá ở phía trên.')
B = '25-ne-mot-cot-mau'
MAU = {'D': ('#DC2626', 'cột đỏ', 'red pillar', 1), 'X': ('#16A34A', 'cột xanh lá', 'green pillar', -1)}
bt = []
for m, yc in (('D', -20), ('X', -14), ('X', -26), ('D', -10), ('D', -27), ('X', -18)):
    mau, ten, en, ben = MAU[m]
    bt.append({'vatThe': [{'type': 'box', 'position': [0, yc, 10], 'size': [8, 8, 20], 'color': mau, 'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False, 'ten': ten, 'tenEn': en}],
               'vung': {'dung': vung(ben * 25, yc, 46, 14), 'sai': vung(-ben * 25, yc, 46, 14)}})
luu('thu-thach', B, dict(CHUNG, **{
    'tieuDe': 'Né một cột màu', 'tieuDeEn': 'Dodge one colour pillar', 'thuTu': 75, 'san': 'ne-mot-cot-mau',
    'viTriBatDau': {'x': 0, 'y': -82, 'goc': 0}, 'vatThe': [], 'bienThe': bt, 'hienTiaDo': False,
    'vung': {'dung': dict(bt[0]['vung']['dung'], ten='bên đúng của cột', tenEn='correct side of the pillar', an=True),
             'sai': dict(bt[0]['vung']['sai'], ten='bên sai của cột', tenEn='wrong side of the pillar', an=True),
             'dich': vung(0, 50, 40, 24, 'ô đích', 'finish box', an=False)},
    'soDo': ['quangDuong', 'thoiGian'], 'thoiGianToiDa': 90,
    'deBai': ('Bài tập trước khi vào **Xe tự lái né cột màu**. Ở đây chỉ có một đoạn đường thẳng và **một cột** đứng giữa đường:\n\n'
              '- **Cột đỏ**: đi qua **bên phải** của cột.\n'
              '- **Cột xanh lá**: đi qua **bên trái** của cột.\n\n'
              'Qua khỏi cột, xe trở lại giữa đường và dừng trong **ô viền xanh lá**. Mỗi lần bấm Chạy, màu cột và chỗ đứng của cột lại đổi.\n\n'
              'Số đo:\n\n'
              '- Cột vuông, cạnh 8 cm. Xe rộng khoảng 16 cm, xuất phát giữa đường, mũi chỉ thẳng vào cột.\n'
              '- **Siêu âm** (cổng 3) nằm ở mũi, trước tâm xe khoảng 12 cm. Nó đo từ đầu siêu âm tới vật gần nhất phía trước.\n'
              '- **Cảm biến màu nhìn xa** chỉ đọc đúng khi mũi xe cách cột khoảng 10 cm hoặc gần hơn, đứng xa hơn thì hay đọc sai. Khối hỏi màu lúc lấy ra đang để màu đen, nhớ đổi sang màu của cột.\n'
              '- Tâm ô đích cách bức tường cuối đường 50 cm. Khi xe đã ở giữa đường và mũi chỉ thẳng về phía trước, siêu âm đo được khoảng cách tới bức tường đó.'),
    'nguyenLi': ('**Cảm nhận, quyết định, hành động.** Siêu âm trả lời "phía trước có vật không, cách bao xa?". Cảm biến màu trả lời "đó là cột gì?". Chương trình chọn bên, hai bánh thực hiện.\n\n'
                 '**Vì sao phải tới gần mới hỏi màu?** Chùm nhìn của cảm biến loe ra như đèn pin. Ở xa, cột chỉ chiếm một phần nhỏ của chùm sáng nên màu bị lẫn với nền.\n\n'
                 '**Đường tránh cân hai bên.** Xe lệch sang phải bao nhiêu thì phải lệch về trái đúng bấy nhiêu mới trở lại giữa đường. Xe cũng có chiều dài: đầu xe qua khỏi cột rồi mà đuôi xe có thể chưa qua.\n\n'
                 'Nói với học sinh: bạn đi trong hành lang, gặp một bạn đứng giữa lối. Bạn bước sang bên, đi qua hẳn, rồi mới bước về giữa lối.'),
    'mucTieu': [{'loai': 'denVung', 'vung': 'dung', 'moTa': 'Đi qua đúng bên của cột'}, {'loai': 'dungTrongVung', 'vung': 'dich', 'moTa': 'Dừng trong ô đích'}],
    'sao': [
        {'moTa': 'Qua đúng bên của cột, dừng trong ô đích'},
        {'moTa': 'Không đi sang bên sai, không chạm cột hay tường', 'dieuKien': [{'loai': 'khongVaoVung', 'vung': 'sai', 'moTa': 'Không đi sai bên của cột'}, {'loai': 'khongChamTuong'}]},
        {'moTa': 'Dùng siêu âm và khối "nếu", xong trong 40 giây',
         'dieuKien': [khoi(['sra_khoang_cach'], 'khoảng cách (siêu âm)', 'distance (ultrasonic)'), khoi('controls_if', 'nếu … thì', 'if … then'), giay(40)]},
    ],
    'goiY': goi_y(
        'Đặt một cái ghế giữa lối đi rồi tự đi vòng qua bên phải ghế. Bạn đã bước theo những hướng nào, và bước sang bên mấy lần? Trước đó, bạn cần biết hai điều gì về cái ghế?',
        'Làm cho **một màu** chạy đúng trước. Xe phải biết lúc nào đã tới đủ gần, rồi mới hỏi màu. Vẽ đường tránh ra giấy, vẽ cả thân xe: xe phải đi dọc theo cột bao xa thì đuôi xe mới qua khỏi? Màu kia thì đường tránh khác ở chỗ nào?',
        'Bấm Chạy nhiều lần và xem lượt nào hỏng. Chỉ hỏng với một màu thì xem lại câu hỏi màu và chỗ đứng của xe lúc hỏi. Chạm cột lúc quay về thì xe quay về sớm quá. Về tới giữa đường rồi thì nhìn xem mũi xe đang chỉ về đâu. Dừng lệch ô đích thì vẽ xe đứng đúng giữa ô: lúc đó đầu siêu âm cách tường bao nhiêu?'),
}))


def ne(ra, vao):
    return [[ra, 90], ['di', 24], [vao, 90], ['di', 48], [vao, 90], ['di', 24], [ra, 90]]


luu('code-mau', B, {
    'bai': CHANG + '/' + B, 'tenXe': 'Xe tự lái: siêu âm ở mũi, cảm biến màu nhìn xa trên trụ',
    'giaiThichXe': 'Giống xe của bài Xe tự lái né cột màu. Siêu âm ở giá mũi đo khoảng cách, cảm biến màu nhìn xa đặt trên trụ cao để nhìn qua đầu siêu âm.',
    'xe': {'sa': [{'gia': 'truoc', 'u': 0, 'goc': 0, 'cao': 5.6}], 'duoi': [], 'gam': [], 'son': {'khung': '#263238'},
           'tren': [GYRO, {'loai': 'servo', 'x': 0, 'z': 4.5, 'nghieng': 0, 'xoay': 0, 'tay': 'don', 'gan': ['mauXa']}]},
    'chuongTrinh': [['chay'], ['cho', ['<', ['kc'], 10]], ['dung'], ['neu', ['mau', 'GIUA', 'RED'], ne('phai', 'trai'), ne('trai', 'phai')],
                    ['chay'], ['cho', ['<', ['kc'], 38]], ['dung']],
    'giaiThichCode': 'Chạy tới gần cột, đọc màu, né sang bên đúng rồi về giữa đường, chạy tới khi cách tường đủ gần thì dừng.',
    'sao': 3,
})
luu('cau-hoi', B, {'cauHoi': [
    cau('Vì sao xe phải tới gần cột rồi mới hỏi màu?', 'Ở xa, cột chỉ chiếm một phần chùm nhìn nên màu lẫn với nền', ['Ở xa, siêu âm che mất cảm biến màu', 'Cột chỉ đổi màu khi xe tới gần', 'Tới gần thì xe chạy chậm lại'], 'Chùm nhìn loe ra. Tới gần thì cột chiếm phần lớn chùm nhìn.'),
    cau('Xe né sang phải 24 cm. Muốn trở lại giữa đường thì làm gì?', 'Đi về bên trái 24 cm', ['Đi về bên trái 48 cm', 'Đi tới thêm 24 cm', 'Quay phải một lần nữa'], 'Lệch sang bên này bao nhiêu thì phải lệch về bên kia đúng bấy nhiêu.'),
    cau('Siêu âm nằm trước tâm xe 12 cm và đang đo được 38 cm tới tường. Tâm xe cách tường bao nhiêu?', '50 cm', ['26 cm', '38 cm', '62 cm'], '38 cm cộng thêm 12 cm từ đầu siêu âm về tâm xe.'),
]})

# ===========================================================================
# 26. Đẩy một lon vào gôn: một lượt của bài gom lon
# ===========================================================================
s = San(160, 200)
s.o(0, 72.5, 160, 55, fill=(214, 236, 220))
s.o(0, 43.5, 160, 3, fill=DEN)
s.o(0, -65, 150, 0.6, fill=(196, 206, 218))
s.luu('day-mot-lon', 'Đẩy một lon vào gôn', 'Sân 160 cm × 200 cm nền trắng. Vạch gôn đen nằm ngang, phía trên vạch là vùng gôn xanh nhạt. Một lon cam đứng giữa sân, chỗ đứng đổi theo từng phiên bản. Đường mờ phía dưới là đường xe chạy ngang.')
B = '26-day-mot-lon'
LON = {'mass': 40, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.5}
bt = [{'vatThe': [tru(a, b, 7, 12, '#EA7317', dict(LON), 'lon', 'can')]} for a, b in ((-15, -20), (20, -15), (0, -25), (35, -20), (8, -18))]
luu('thu-thach', B, dict(CHUNG, **{
    'tieuDe': 'Đẩy một lon vào gôn', 'tieuDeEn': 'Push one can into the goal', 'thuTu': 95, 'san': 'day-mot-lon',
    'viTriBatDau': {'x': -62, 'y': -65, 'goc': 90}, 'vatThe': [], 'bienThe': bt,
    'vung': {'gon': vung(0, 72.5, 160, 55, 'vùng gôn', 'goal area')},
    'soDo': ['quangDuong', 'doSangGiua', 'thoiGian'], 'thoiGianToiDa': 60,
    'deBai': ('Bài tập trước khi vào **Gom lon vào gôn**. Ở đây chỉ có **một lon**. Hãy tìm lon và đẩy nó qua **vạch gôn** màu đen, vào vùng xanh nhạt.\n\n'
              'Mỗi lần bấm Chạy, lon đứng ở chỗ khác, nên không đo sẵn quãng đường được.\n\n'
              'Số đo:\n\n'
              '- Đi thẳng tới thì xe chạy dọc mép dưới sân. Lon và vạch gôn đều nằm bên **tay trái** của xe.\n'
              '- **Siêu âm** gắn bên trái, nhìn ngang về phía vạch gôn, đặt trước trục bánh 6 cm. Chưa có lon thì nó thấy tường bên kia sân, cách hơn 140 cm. Lon cách đường xe chạy từ 40 đến 50 cm.\n'
              '- Siêu âm bắt đầu thấy lon khi lon **chưa ngang** với trục bánh: lúc đó xe còn phải đi thêm khoảng 11 cm.\n'
              '- **Mắt dò line** ở mũi nhìn xuống sàn: nền trắng cho số đo khoảng 90, vạch đen khoảng 10. Từ đường xe chạy tới vạch gôn là khoảng 110 cm, lon nằm ở quãng giữa.'),
    'nguyenLi': ('**Vì sao thấy lon sớm?** Siêu âm không phát một tia mảnh mà một chùm loe ra, nên mép chùm chạm vào lon trước khi lon nằm ngay giữa. Thêm nữa, đầu siêu âm nằm trước trục bánh. '
                 'Xe quay quanh điểm giữa hai bánh, nên phải đưa điểm đó tới ngang lon rồi mới quay.\n\n'
                 '**Đẩy cho thẳng.** Lon chỉ đi thẳng khi mũi xe tì vào đúng giữa lon. Tì lệch một bên thì lon vừa trượt vừa xoay rồi tuột khỏi mũi xe.\n\n'
                 '**Biết lúc nào đủ xa.** Lon nằm trước mũi xe, nên khi mắt ở mũi thấy vạch gôn thì lon đã qua vạch.\n\n'
                 'Nói với học sinh: bạn dùng một ngón tay đẩy cái cốc trên bàn. Đẩy lệch tâm thì cốc xoay đi, đẩy đúng giữa thì cốc trượt thẳng.'),
    'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'gon', 'moTa': 'Lon nằm trong gôn'}],
    'sao': [
        {'moTa': 'Đẩy lon vào gôn'},
        {'moTa': 'Tìm lon bằng siêu âm, không chạm tường', 'dieuKien': [khoi(['sra_khoang_cach'], 'khoảng cách (siêu âm)', 'distance (ultrasonic)'), {'loai': 'khongChamTuong'}]},
        {'moTa': 'Dùng mắt dò line để thấy vạch gôn, xong trong 25 giây',
         'dieuKien': [khoi('sra_do_sang', 'độ sáng phản xạ (mắt dò line)', 'reflected light (line sensor)'), giay(25)]},
    ],
    'goiY': goi_y(
        'Bạn đi dọc hành lang và chỉ được nhìn sang trái. Làm sao bạn biết mình vừa đi ngang một cái chai? Lúc vừa thấy chai, chân bạn đã ngang chai chưa?',
        'Chia việc làm hai phần: **tìm** lon và **đẩy** lon. Lúc tìm, con số siêu âm đổi thế nào khi lon hiện ra? Chọn mốc nào để không nhầm lon với tường bên kia? Tìm xong rồi mới lo phần đẩy.',
        'Thử riêng phần tìm: bỏ phần đẩy ra, cho xe dừng sau khi quay về phía gôn rồi nhìn từ trên xuống. Mũi xe chỉ đúng giữa lon chưa, còn lệch về bên nào? Con số có sẵn trong khối lúc lấy ra chưa chắc hợp với sân này, so lại với phần Số đo. Xe đẩy được một đoạn thì tuột lon cũng là do lệch. Còn xe dừng trước vạch hoặc đẩy tới tường thì xem lại cách xe biết đã tới vạch gôn.'),
}))
luu('code-mau', B, {
    'bai': CHANG + '/' + B, 'tenXe': 'Xe gom lon: siêu âm nhìn sang trái, mắt dò line ở mũi',
    'giaiThichXe': 'Giống xe của bài Gom lon vào gôn. Siêu âm ở giá bên trái tìm lon trong lúc xe chạy, mắt dò line ở mũi nhận ra vạch gôn.',
    'xe': {'sa': [{'gia': 'trai', 'u': 6, 'goc': 0, 'cao': 6}], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [GYRO], 'son': {'khung': '#2e7d32'}},
    'chuongTrinh': [['chay'], ['cho', ['<', ['kc'], 60]], ['dung'], ['di', 11], ['trai', 90], ['chay'], ['cho', ['<', ['sang', 'GIUA'], 50]], ['dung']],
    'giaiThichCode': 'Chạy ngang tới khi siêu âm thấy lon, đi thêm cho trục bánh ngang lon, quay trái rồi đẩy tới khi mắt ở mũi thấy vạch gôn.',
    'sao': 3,
})
luu('cau-hoi', B, {'cauHoi': [
    cau('Siêu âm vừa thấy lon mà xe quay ngay thì mũi xe sẽ thế nào?', 'Lệch khỏi lon, vì trục bánh chưa ngang lon', ['Chỉ đúng giữa lon', 'Đẩy lon mạnh hơn', 'Quay thiếu góc'], 'Chùm siêu âm loe ra và đầu đo nằm trước trục bánh, nên xe thấy lon sớm.'),
    cau('Vì sao lon tuột khỏi mũi xe khi đang đẩy?', 'Mũi xe tì lệch khỏi giữa lon', ['Lon quá nhẹ', 'Siêu âm bị tắt', 'Vạch gôn quá xa'], 'Lực đặt lệch tâm làm lon xoay và trượt sang bên.'),
    cau('Chưa có lon thì siêu âm đo được khoảng 150 cm, có lon thì khoảng 45 cm. Mốc nào phân biệt được chắc nhất?', '90 cm', ['10 cm', '45 cm', '160 cm'], 'Mốc nằm giữa hai số đo thì ít nhầm nhất.'),
]})
print('Đã sinh 4 bài đệm, đích bài 23 ở (%.1f, %.1f)' % (x, y))
