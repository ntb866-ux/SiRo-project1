# Sinh 2 bài của chặng Con quay: đo góc của ngã rẽ lạ, đi hết một vòng đa giác (tổng góc ngoài 360°).
# Chạy: python3 scripts/san/tao-bai-goc-da-giac.py   (cần Pillow, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/goc-da-giac.json.
import importlib.util, math, os
from PIL import ImageFont

_dd = importlib.util.spec_from_file_location('kn1', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang.py'))
k = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k)
Ve, vung, hop, san_phang, luu_bai, goi_y, khoi_toi_da = k.Ve, k.vung, k.hop, k.san_phang, k.luu_bai, k.goi_y, k.khoi_toi_da
CAN_GOC = {'loai': 'dungKhoi', 'khoi': ['sra_goc_quay', 'gyro_sensor'], 'moTa': 'Dùng cảm biến góc quay (gyro)'}


def huong(goc):
    """Vectơ đơn vị của hướng `goc` (0 = lên trên, quay phải tăng)."""
    return math.sin(math.radians(goc)), math.cos(math.radians(goc))


def vach(a, b, rong, mau, cao=0.2):
    """Vạch thẳng dán trên sân từ a tới b, mắt dò line đọc được.
    Dày hơn tấm màu của vùng (0,1 cm), kẻo hai mặt trùng nhau và mắt đọc nhầm màu của vùng."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    # GEARS đưa thẳng góc xoay vào Babylon: trục y là trục đứng, quay phải là góc dương
    return hop(round((a[0] + b[0]) / 2, 2), round((a[1] + b[1]) / 2, 2), rong, round(math.hypot(dx, dy), 2), cao, mau, False,
               rotationMode='degrees', rotation=[0, round(math.degrees(math.atan2(dx, dy)), 2), 0], castShadows=False, receiveShadows=False)


def xe_mot_mat(son, gam=None):
    return {'sa': [], 'duoi': [] if gam else [{'loai': 'doLine', 'x': 0}], 'gam': [{'loai': 'doLine', 'x': 0, 'z': gam}] if gam else [], 'tren': [k.XE_GYRO], 'son': {'khung': son}}


# ---------- 1. Đo góc của ngã rẽ lạ ----------
def do_goc():
    san, X, Y1, Y2, D = 'nga-re-la', -40, -35, 20, 70
    v = Ve(200, 200, (247, 242, 228))
    phong = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17)
    for y in (Y1, Y2):
        a, b = v.p(X - 27, y + 27), v.p(X + 27, y - 27)
        v.d.ellipse([*a, *b], fill=(255, 253, 244), outline=(150, 165, 185), width=3)
    v.hop(X, (Y2 - 85) / 2, 8, Y2 + 85, (250, 214, 96))
    for y in (Y1, Y2):
        for g in range(0, 181, 10):       # thước đo góc quanh ngã rẽ, nằm ngoài vòng quét của mắt dò line
            sx, sy = huong(g)
            r = 21.5 if g % 30 == 0 else 24
            v.d.line([v.p(X + r * sx, y + r * sy), v.p(X + 27 * sx, y + 27 * sy)], fill=(120, 138, 162), width=2)
            if g % 30 == 0:
                v.d.text(v.p(X + 18.5 * sx, y + 18.5 * sy), str(g), fill=(90, 108, 134), font=phong, anchor='mm')
    san_phang(san, 'Ngã rẽ lạ', 'Đường vàng đi thẳng lên qua hai ngã rẽ, quanh mỗi ngã rẽ có vẽ thước đo góc. Sân 200 cm × 200 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    def ban(goc):
        sx, sy = huong(goc)
        g = {'x': round(X + D * sx, 1), 'y': round(Y2 + D * sy, 1)}
        return {'vatThe': [vach((X + 6 * sx, Y1 + 6 * sy), (X + 38 * sx, Y1 + 38 * sy), 3.5, '#111111')],
                'vung': {'khoBau': g, 'tamKho': g}}
    luu_bai('06-gyro/03-do-goc-nga-re-la', san, {
        'tieuDe': 'Đo góc của ngã rẽ lạ', 'tieuDeEn': 'Measure a mystery fork', 'thuTu': 570,
        'soDo': ['quayThan'],
        'viTriBatDau': {'x': X, 'y': Y1 - 40, 'goc': 0},
        'bienThe': [ban(g) for g in (52, 37, 81, 68, 105)],
        'vung': {'nga2': vung(X, Y2, 14, ten='ngã rẽ thứ hai', tenEn='second fork', an=True),
                 'khoBau': vung(20, 60, 24, ten='kho báu (ô xanh)', tenEn='treasure (green)', mau='xanh'),
                 'tamKho': vung(20, 60, 10, ten='chính giữa kho báu', tenEn='centre of the treasure', an=True)},
        'deBai': 'Trên **đường vàng** có hai ngã rẽ. Ở ngã rẽ thứ nhất, một **vạch đen** chỉ hướng rẽ sang phải. Ở ngã rẽ thứ hai không có vạch nào, nhưng bản đồ ghi: **"rẽ đúng góc như ngã rẽ thứ nhất, đi 70 cm là tới kho báu"**.\n\n'
                 'Ngã rẽ thứ nhất cách robot **40 cm**, ngã rẽ thứ hai cách ngã rẽ thứ nhất **55 cm**. Mỗi lần bấm Chạy, vạch đen chỉ một **góc khác**, nên không thể ghi sẵn số độ.\n\n'
                 'Hãy cho robot **tự đo góc** bằng con quay: đứng ở ngã rẽ thứ nhất, quay tới khi mắt dò line thấy vạch đen, **ghi nhớ** góc quay vào một biến, rồi dùng lại ở ngã rẽ thứ hai. Đường vàng và nền sân đều sáng đối với mắt dò line, chỉ vạch đen là tối.',
        'nguyenLi': 'Con quay đo **tốc độ góc** ω, robot cộng dồn ω·Δt ra **góc đã quay** θ. Đặt lại góc về 0 khi đang nhìn dọc đường vàng thì số đo lúc nhìn dọc vạch đen chính là góc giữa hai con đường. Robot đã trở thành một cái **thước đo góc**.\n\n'
                    'Ở hai ngã rẽ, robot rẽ cùng một góc so với đường vàng. Hai góc đó ở vị trí **đồng vị**, và chúng bằng nhau, nên đường tới kho báu **song song** với vạch đen.\n\n'
                    'Vạch đen có bề rộng, nên phép đo có **sai số hệ thống**. Mắt dò line nằm trước tâm quay 12 cm, vạch rộng 3,5 cm chiếm khoảng 3,5 : 12 radian, tức là gần **17°**. Nếu ghi góc ngay lúc vừa thấy đen, robot mới chỉ tới **mép gần** của vạch và đo thiếu khoảng 8°. Đi 70 cm với góc lệch 8° thì lệch ngang 70 × sin 8° ≈ **10 cm**. Muốn đo đúng, ghi góc ở **cả hai mép** rồi lấy **trung bình cộng**: phần thiếu và phần thừa triệt tiêu nhau.\n\n'
                    'Nói với học sinh: muốn biết tâm một cánh cửa, bạn không chỉ ngón tay vào mép cửa. Bạn chỉ vào mép trái, chỉ vào mép phải, rồi lấy chính giữa.',
        'mucTieu': [{'loai': 'denVung', 'vung': 'nga2', 'moTa': 'Đi qua ngã rẽ thứ hai'},
                    {'loai': 'dungTrongVung', 'vung': 'khoBau', 'moTa': 'Dừng ở kho báu'}, CAN_GOC],
        'sao': [
            {'moTa': 'Tới kho báu bằng góc tự đo'},
            {'moTa': 'Đo chính xác: dừng ngay giữa kho báu (lệch tối đa 5 cm)', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'tamKho'}]},
            {'moTa': 'Tối đa 13 khối lệnh, không chạm tường', 'dieuKien': [khoi_toi_da(13), {'loai': 'khongChamTuong'}]},
        ],
        'goiY': goi_y('Đứng ở ngã rẽ thứ nhất và nhìn dọc đường vàng, góc quay phải là bao nhiêu? Robot biết mình đã nhìn đúng vạch đen nhờ cảm biến nào?',
                      'Đặt lại góc về 0, đi 40 cm, **quay phải mãi**, **chờ đến khi** độ sáng < 50, rồi đặt biến **a** = góc quay. Sau đó phải quay về hướng cũ trước khi đi tiếp: quay trái đúng bằng **góc quay** hiện tại. Quay chậm (8 %) thì đo chính xác hơn.',
                      'Lời giải 13 khối: đặt lại góc; đi 40; đặt tốc độ 8 %; quay phải mãi; chờ độ sáng < 50; đặt **a** = góc quay; chờ độ sáng > 50; đặt **b** = góc quay; dừng; quay trái (góc quay); đi 55; quay phải ((a + b) : 2); đi 70.'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe một mắt dưới mũi và con quay',
        'giaiThichXe': 'Mắt dò line dưới mũi nằm trước tâm quay 12 cm, nên khi xe quay tại chỗ, mắt quét một cung tròn và cắt qua vạch đen. Con quay trên nắp cho biết lúc đó xe đã quay bao nhiêu độ.',
        'xe': xe_mot_mat('#c62828'),
        'chuongTrinh': [['goc0'], ['di', 40], ['toc', 8], ['xoay', 'PHAI'],
                        ['cho', ['<', ['sang', 'GIUA'], 50]], ['datBien', 'a', ['goc']],
                        ['cho', ['>', ['sang', 'GIUA'], 50]], ['datBien', 'b', ['goc']], ['dung'],
                        ['trai', ['goc']], ['di', Y2 - Y1], ['phai', ['/', ['+', ['bien', 'a'], ['bien', 'b']], 2]], ['di', D]],
        'giaiThichCode': 'Xe quay chậm và ghi hai góc: a lúc mắt vừa chạm vạch đen, b lúc mắt vừa rời vạch. Trung bình cộng của a và b là góc của chính giữa vạch. Xe quay trái đúng bằng góc quay hiện tại để nhìn lại dọc đường vàng, đi tới ngã rẽ thứ hai rồi quay góc vừa đo.',
        'sao': 3,
    })


# ---------- 2. Đi hết một vòng đa giác ----------
# Lái (bánh trái %, bánh phải %) khi mắt thấy đen và thấy trắng. Bánh phải đứng yên lúc thấy trắng để xe
# quay gắt ở đỉnh nhọn của tam giác; cho nó chạy tới thì xe mất vạch ở đó.
DEN, TRANG = (10, 35), (35, 0)
DA_GIAC = [
    [(-60, -50), (-60, 45), (35, 65), (65, -30)],
    [(-60, -50), (-60, 60), (50, 25)],
    [(-60, -50), (-60, 20), (-10, 65), (60, 40), (45, -60)],
    [(-60, -50), (-60, 25), (-15, 65), (45, 60), (65, 0), (20, -65)],
]


def tren_vong(dinh, phan):
    """Điểm trên chu vi, cách đỉnh đầu `phan` lần chu vi."""
    canh = [(a, b, math.dist(a, b)) for a, b in zip(dinh, dinh[1:] + dinh[:1])]
    s = phan * sum(c[2] for c in canh)
    for a, b, d in canh:
        if s <= d:
            return {'x': round(a[0] + (b[0] - a[0]) * s / d, 1), 'y': round(a[1] + (b[1] - a[1]) * s / d, 1)}
        s -= d


def da_giac():
    san = 'vong-da-giac'
    v = Ve(200, 200, (246, 243, 233))
    v.luoi(20, (229, 224, 208))
    san_phang(san, 'Vòng tuần tra đa giác', 'Đường tuần tra màu đen là một đa giác, mỗi lượt một hình khác. Sân 200 cm × 200 cm có tường, ô lưới 20 cm. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)

    def ban(dinh):
        n = len(dinh)
        vat = []
        for a, b in zip(dinh, dinh[1:] + dinh[:1]):
            d = math.dist(a, b)
            ux, uy = (b[0] - a[0]) / d * 1.5, (b[1] - a[1]) / d * 1.5
            vat.append(vach((a[0] - ux, a[1] - uy), (b[0] + ux, b[1] + uy), 3, '#111111'))
        cx, cy = round(sum(p[0] for p in dinh) / n, 1), round(sum(p[1] for p in dinh) / n, 1)
        vat += [hop(cx, cy, 16, 16, 9, '#EFE3CF'), hop(cx, cy, 19, 19, 3, '#B5483A', False, z0=9)]
        return {'vatThe': vat, 'vung': {'moc%d' % i: tren_vong(dinh, i / 4) for i in (1, 2, 3)}}
    luu_bai('06-gyro/04-tong-goc-ngoai-da-giac', san, {
        'tieuDe': 'Đi hết một vòng đa giác', 'tieuDeEn': 'Once around the polygon', 'thuTu': 580,
        'soDo': ['quayThan', 'quangDuong'],
        'viTriBatDau': {'x': -60, 'y': -38, 'goc': 0},
        'bienThe': [ban(d) for d in DA_GIAC],
        'vung': dict({'nha': vung(-57, -43, 36, 34, ten='trạm xuất phát (ô lam)', tenEn='home station (blue)', mau='lam')},
                     **{'moc%d' % i: vung(0, 0, 26, ten='mốc %d/4 vòng' % i, tenEn='%d/4 of the lap' % i, an=True) for i in (1, 2, 3)}),
        'deBai': 'Robot bảo vệ đi tuần theo **đường đen** quanh ngôi nhà, theo chiều kim đồng hồ. Đường đen là một **đa giác**, nhưng mỗi lần bấm Chạy lại là một hình khác: tam giác, tứ giác, ngũ giác hoặc lục giác, không hình nào đều.\n\n'
                 'Hãy cho robot đi **đúng một vòng** rồi tự dừng ở **trạm xuất phát** (ô lam). Mắt dò line không phân biệt được ô lam, và robot không biết trước hình có mấy cạnh. Vậy robot biết mình đã đi hết một vòng nhờ đâu?\n\n'
                 '**Thí nghiệm:** xem dòng góc quay trên bảng số đo. Ở mỗi đỉnh, ghi lại robot quay thêm bao nhiêu độ. Đó là **góc ngoài** của đa giác. Cộng các góc ngoài của từng hình rồi so sánh các tổng với nhau.',
        'nguyenLi': 'Ở mỗi đỉnh, robot đổi từ hướng cạnh cũ sang hướng cạnh mới. Góc nó quay là **góc ngoài** = 180° − góc trong. Đi hết một vòng, robot lại nhìn đúng hướng ban đầu, tức là thân nó đã quay trọn một vòng. Vì vậy tổng các góc ngoài của **mọi** đa giác lồi đều bằng **360°**, dù có 3 hay 100 cạnh.\n\n'
                    'Từ đó suy ra tổng góc trong: n đỉnh, mỗi đỉnh góc trong cộng góc ngoài bằng 180°, nên tổng góc trong là n × 180° − 360° = **(n − 2) × 180°**. Tam giác 180°, tứ giác 360°, ngũ giác 540°.\n\n'
                    'Con quay cộng dồn mọi thay đổi hướng. Lúc bám vạch, xe lắc qua lắc lại vài độ, nhưng phần quay phải và quay trái triệt tiêu nhau, chỉ còn lại phần đổi hướng thật ở các đỉnh. Vì có lắc nên ta dừng ở **350°** thay vì chờ đúng 360°. Ngưỡng này an toàn, vì trước đỉnh cuối cùng tổng mới chỉ khoảng 235° đến 280°.\n\n'
                    'Nói với học sinh: đi bộ một vòng quanh hồ, dù hồ hình gì, khi về chỗ cũ và nhìn lại hướng cũ thì bạn đã xoay người đúng một vòng.',
        'mucTieu': [{'loai': 'quaCacVung', 'vung': ['moc1', 'moc2', 'moc3'], 'theoThuTu': True, 'moTa': 'Đi theo đường đen hết một vòng'},
                    {'loai': 'dungTrongVung', 'vung': 'nha', 'moTa': 'Tự dừng ở trạm xuất phát'},
                    {'loai': 'quangDuongToiDa', 'cm': 550, 'moTa': 'Chỉ đi một vòng (không quá 550 cm)'}],
        'sao': [
            {'moTa': 'Đi hết một vòng và dừng ở trạm'},
            {'moTa': 'Dùng góc quay để biết đã đủ vòng, cuối cùng nhìn lại hướng ban đầu (lệch tối đa 20°)',
             'dieuKien': [CAN_GOC, {'loai': 'huongCuoi', 'goc': 0, 'saiSo': 20}]},
            {'moTa': 'Một chương trình gọn cho mọi đa giác: tối đa 6 khối', 'dieuKien': [khoi_toi_da(6)]},
        ],
        'goiY': goi_y('Chỉ cần robot bám được vạch đen trước đã. Chạy vài lượt với các hình khác nhau và nhìn góc quay lúc robot về tới trạm. Các số đó có gì giống nhau?',
                      'Bám **mép trái** của vạch: thấy đen thì lái sang trái, thấy trắng thì lái sang phải. Ở mỗi đỉnh mắt ra ngoài nền trắng, robot tự quay phải cho tới khi gặp cạnh mới. Đặt cả đoạn đó trong khối **lặp cho đến khi** có điều kiện về góc quay.',
                      'Lời giải 6 khối: đặt lại góc; **lặp cho đến khi** góc quay > 350 { **nếu** độ sáng < 50 thì chạy bánh trái 10 %, bánh phải 35 %, nếu không thì chạy bánh trái 35 %, bánh phải 0 % }; dừng.'),
        'thoiGianToiDa': 120,
    }, {
        'tenXe': 'Xe một mắt dưới gầm và con quay',
        'giaiThichXe': 'Một mắt dò line dưới gầm, trước trục bánh 5 cm, để bám mép vạch. Mắt gần trục bánh thì xe bẻ góc sát đỉnh hơn mắt ở mũi. Con quay trên nắp để cộng dồn góc đã quay.',
        'xe': xe_mot_mat('#1565c0', 5),
        'chuongTrinh': [['goc0'], ['lapDen', ['>', ['goc'], 350], [['neu', ['<', ['sang', 'GIUA'], 50], [['banh', *DEN]], [['banh', *TRANG]]]]], ['dung']],
        'giaiThichCode': 'Xe bám mép trái của vạch: thấy đen thì lái trái, thấy trắng thì lái phải. Ở đỉnh, mắt ra khỏi vạch nên xe quay phải tới khi gặp cạnh kế tiếp. Vòng lặp dừng khi con quay báo thân xe đã quay hơn 350°, tức là đã qua đủ các đỉnh, dù hình có mấy cạnh.',
        'sao': 3,
    })

if __name__ == '__main__':
    do_goc()
    da_giac()
