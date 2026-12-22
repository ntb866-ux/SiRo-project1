# Sinh hai bài chuyển động thẳng đều:
#   03-hieu-chinh/07-hai-xe-gap-nhau   phương trình chuyển động, hai xe chạy ngược chiều
#   03-hieu-chinh/08-thuyen-qua-song   cộng vectơ vận tốc, dòng nước đẩy xe (core/dong-nuoc.js)
# Chạy: python3 scripts/san/tao-bai-gap-nhau-qua-song.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/bai-gap-nhau-qua-song.json.
# Mô hình: Kenney Car Kit (CC0), có sẵn trong public/models.
import importlib.util, os, random

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(__file__), 'tao-10-bai-ki-nang-2.py'))
k2 = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k2)
Ve, vung, hop, mo_hinh, san_phang, luu_bai, goi_y = k2.Ve, k2.vung, k2.hop, k2.mo_hinh, k2.san_phang, k2.luu_bai, k2.goi_y
khoi_toi_da, xe_gon, XE_GON, chu, net, tron = k2.khoi_toi_da, k2.xe_gon, k2.XE_GON, k2.chu, k2.net, k2.tron


# ---------- Hai xe gặp nhau ----------
def gap_nhau():
    san = 'duong-hai-xe'
    D, VB, S_TRAM = 200, 15, 80          # cm, cm/s, cm tính từ chỗ robot
    Y = lambda s: s - 100
    LA, LB = -13, 13
    v = Ve(130, 240, (150, 190, 120))
    v.hop(0, 0, 56, 240, (84, 90, 101))
    for y in range(-114, 120, 12):
        v.hop(0, y, 1, 6, (245, 245, 245))
    for x in (-26.5, 26.5):
        v.hop(x, 0, 0.9, 240, (245, 245, 245))
    v.hop(0, Y(S_TRAM), 56, 20, (108, 116, 128))
    for s in range(0, D + 1, 10):
        v.hop(-30, Y(s), 7 if s % 20 == 0 else 4, 0.8, (60, 70, 60))
        if s % 20 == 0:
            chu(v, -42, Y(s), str(s), (40, 50, 40), 6)
    chu(v, -42, Y(D) + 13, 's (cm)', (40, 50, 40), 4.5)
    san_phang(san, 'Đường hai làn', 'Đường thẳng hai làn dài 240 cm, thước bên trái đo từ chỗ robot xuất phát. Sân 130 cm × 240 cm có tường. Gốc tọa độ (0, 0) ở tâm sân.', v.im, 0.2)
    T = D / VB
    luu_bai('03-hieu-chinh/07-hai-xe-gap-nhau', san, {
        'tieuDe': 'Hai xe gặp nhau', 'tieuDeEn': 'Two cars meet', 'thuTu': 530,
        'soDo': ['thoiGian', 'tien', 'tocDo'],
        'viTriBatDau': {'x': LA, 'y': Y(0), 'goc': 0},
        'vatThe': [mo_hinh('Kenny.nl - Cars/taxi.glb', LB, Y(D), 13, 9, 180),
                   hop(46, Y(S_TRAM), 16, 26, 12, '#EFE3CF'), hop(46, Y(S_TRAM), 20, 30, 2, '#B5483A', False, z0=12)],
        'chuyenDong': [{'vatThe': 0, 'diem': [[0, LB, Y(D), 180], [round(T, 3), LB, Y(0), 180]]}],
        'chuyenDongTheoXe': True,
        'vung': {'tram': vung(LA, Y(S_TRAM), 20, ten='trạm giao hàng', tenEn='delivery stop', mau='xanh')},
        'deBai': 'Robot phải trao một gói hàng cho **xe taxi**. Hai xe ở hai đầu đường, cách nhau **200 cm**, và chạy **ngược chiều** nhau trên hai làn. Ngay khi robot lăn bánh, taxi cũng khởi hành, chạy đều **15 cm/s** và không dừng lại.\n\n'
                 'Muốn trao hàng, robot phải **dừng đúng lúc hai xe ngang nhau**. Chọn tốc độ cho robot, rồi **tính** xem sau **mấy giây** hai xe gặp nhau.\n\n'
                 'Thử thách thêm: hãy gặp nhau ngay tại **trạm** (ô xanh), cách chỗ robot xuất phát **80 cm**. Khi đó robot phải chạy tốc độ nào?\n\n'
                 'Dùng ba khối: **chạy bánh trái … % bánh phải … %**, **chờ … giây**, **dừng**. Với xe này, **1 %** cho tốc độ khoảng **0,58 cm/s**.',
        'nguyenLi': 'Vật chuyển động thẳng đều có **phương trình chuyển động** x = x₀ + v·t. Chọn gốc tọa độ ở chỗ robot, chiều dương hướng về phía taxi:\n\n'
                    'Robot: x₁ = v·t. Taxi: x₂ = 200 − 15·t, có dấu trừ vì taxi chạy ngược chiều dương.\n\n'
                    'Gặp nhau nghĩa là **cùng một chỗ, cùng một lúc**: x₁ = x₂, suy ra t = 200 : (v + 15). Hai xe chạy ngược chiều nên khoảng cách giữa chúng giảm nhanh bằng **tổng hai tốc độ**.\n\n'
                    'Muốn gặp ở trạm thì đi ngược lại: taxi phải đi 200 − 80 = 120 cm, mất 120 : 15 = **8 s**. Robot có đúng 8 s để đi 80 cm, nên v = 80 : 8 = **10 cm/s**, tức là 10 : 0,58 ≈ **17 %**. Trên đồ thị x theo t, đây là chỗ hai đường thẳng cắt nhau.\n\n'
                    'Khối "đi tới … cm" không hợp ở bài này: nó phanh từ từ ở vài xentimét cuối để dừng đúng chỗ, nên chuyển động không còn đều và robot tới trễ hơn một giây.\n\n'
                    'Nói với học sinh: bạn và một người bạn ở hai đầu sân trường đi lại gần nhau. Mỗi giây bạn đi 1 bước, bạn kia đi 2 bước, thì mỗi giây hai người gần nhau thêm 3 bước. Đếm xem sân dài mấy lần 3 bước là biết sau mấy giây thì gặp.',
        'mucTieu': [{'loai': 'gapNhau', 'vatThe': 0, 'saiSo': 10}, {'loai': 'khongChamTuong', 'moTa': 'Không đụng taxi hay tường'}],
        'sao': [
            {'moTa': 'Dừng đúng lúc hai xe ngang nhau (lệch không quá 10 cm)'},
            {'moTa': 'Gặp nhau tại trạm xanh', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'tram'}]},
            {'moTa': 'Chính xác: lệch không quá 5 cm, tối đa 3 khối lệnh', 'dieuKien': [{'loai': 'gapNhau', 'vatThe': 0, 'saiSo': 5}, khoi_toi_da(3)]},
        ],
        'goiY': goi_y('Sau 1 giây, robot đi được bao nhiêu và taxi đi được bao nhiêu? Khoảng cách 200 cm giảm đi mấy xentimét?',
                      'Lập bảng t, x₁ = v·t, x₂ = 200 − 15·t cho từng giây. Gặp nhau ở dòng có x₁ = x₂. Với trạm: taxi mất mấy giây để tới đó?',
                      'Taxi tới trạm sau 120 : 15 = 8 giây. Robot đi 80 cm trong 8 giây là 10 cm/s, tức 17 %. Lời giải 3 khối: **chạy bánh trái 17 % bánh phải 17 %**, **chờ 8 giây**, **dừng**.'),
        'thoiGianToiDa': 60,
    }, dict(XE_GON, xe=xe_gon('#ef6c00'),
            chuongTrinh=[['banh', 17, 17], ['nghi', 8], ['dung']],
            giaiThichCode='Taxi cần 8 giây để tới trạm. Robot đi 80 cm trong 8 giây thì tốc độ là 10 cm/s, chia cho 0,58 được khoảng 17 %. Chạy đều 17 % trong 8 giây rồi dừng.',
            sao=3))


# ---------- Thuyền qua sông ----------
def qua_song():
    san = 'song-co-dong-chay'
    B, VN = 120, 9                      # bề rộng sông (cm), tốc độ dòng nước (cm/s)
    RONG, DAI = 240, 180
    v = Ve(RONG, DAI, (148, 188, 112))
    v.hop(0, 0, RONG, B + 5, (222, 205, 160))
    v.hop(0, 0, RONG, B, (72, 150, 200))
    rnd = random.Random(7)
    for i in range(70):
        x, y, l = rnd.uniform(-115, 110), rnd.uniform(-56, 56), rnd.uniform(6, 16)
        net(v, [(x, y), (x + l, y)], (112, 180, 222), 0.7)
    for y in (-34, 34):                 # mũi tên chỉ chiều nước chảy
        for x in (-80, 80):
            net(v, [(x - 10, y), (x + 8, y)], (225, 242, 252), 1.6)
            v.d.polygon([v.p(x + 14, y), v.p(x + 6, y + 4.5), v.p(x + 6, y - 4.5)], fill=(225, 242, 252))
    for s in (-1, 1):                   # hai cầu tàu ở hai bờ
        v.hop(0, s * 75, 30, 30, (150, 111, 72))
        for i in range(-2, 3):
            v.hop(i * 6, s * 75, 0.5, 30, (118, 84, 52))
    for x in range(-100, 101, 20):
        x and v.hop(x, 63, 0.8, 5, (90, 70, 40))
        if x:
            chu(v, x, 71, str(abs(x)), (50, 70, 35), 5)
    san_phang(san, 'Sông có dòng chảy', 'Con sông rộng 120 cm chảy từ trái sang phải, hai bờ có cầu tàu đối diện nhau. Sân 240 cm × 180 cm có tường. Gốc tọa độ (0, 0) ở giữa sông.', v.im, 0.2)
    Y0 = -B / 2 - 3
    T = round(220 / VN, 3)
    la = [(-45, 0.1), (-12, 0.6), (18, 0.35), (48, 0.85)]
    luu_bai('03-hieu-chinh/08-thuyen-qua-song', san, {
        'tieuDe': 'Thuyền qua sông có dòng chảy', 'tieuDeEn': 'Cross a flowing river', 'thuTu': 540,
        'soDo': ['tocDoNuoc', 'tocDoDong', 'tocDoBo', 'lechNgang'],
        'viTriBatDau': {'x': 0, 'y': Y0, 'goc': 0},
        'vatThe': [hop(0, y, 7, 3, 1.5, m, False) for (y, _), m in zip(la, ('#8D6E63', '#558B2F', '#8D6E63', '#558B2F'))],
        'chuyenDong': [{'vatThe': i, 'diem': [[0, -110, y, 0], [T, 110, y, 0]], 'lap': True, 'lechPha': round(p * T, 2)} for i, (y, p) in enumerate(la)],
        'dongNuoc': [{'vung': 'song', 'vx': VN, 'vy': 0}], 'hienVecto': True,
        'vung': {'song': vung(0, 0, 300, B, ten='lòng sông', tenEn='river', an=True),
                 'ben': vung(0, B / 2 + 11, 30, 26, ten='bến đối diện', tenEn='opposite dock', mau='vang'),
                 'giuaBen': vung(0, B / 2 + 11, 10, 26, ten='giữa bến', tenEn='middle of the dock', mau='xanh')},
        'deBai': 'Robot là một chiếc **thuyền** đậu ở cầu tàu bờ dưới. Bến cần tới (ô vàng) nằm **ngay đối diện**, bên kia con sông rộng **120 cm**. Nước chảy từ trái sang phải **9 cm/s**. Các khúc gỗ và chiếc lá trôi đúng bằng tốc độ dòng nước.\n\n'
                 'Đặt tốc độ **26 %** thì thuyền chạy **15 cm/s so với nước**. Nếu cứ hướng thẳng sang bến, thuyền sẽ dạt đi đâu? Hãy chạy thử với **đi tới 126 cm**.\n\n'
                 'Sau đó tìm cách cập **đúng bến**. Cách hay nhất là **chếch mũi** thuyền một góc sao cho đường đi thật thẳng tắp sang bến.\n\n'
                 'Ba mũi tên trên thuyền: **trắng** là vận tốc so với nước, **xanh** là dòng nước, **đỏ** là vận tốc thật so với bờ. Khối "đi tới … cm" đo quãng đường **so với nước**.',
        'nguyenLi': 'Vận tốc phụ thuộc vào vật ta chọn làm mốc. **Công thức cộng vận tốc**: v(thuyền–bờ) = v(thuyền–nước) + v(nước–bờ), cộng theo **vectơ**, tức là đặt mũi tên nối đuôi nhau.\n\n'
                    'Hướng thẳng sang bờ kia: thuyền qua sông sau 120 : 15 = 8 s, trong lúc đó nước mang thuyền đi 9 × 8 = **72 cm** về bên phải.\n\n'
                    'Muốn mũi tên đỏ chỉ thẳng sang bến, phần chếch ngược dòng của thuyền phải vừa khử dòng nước: 15·sin α = 9, suy ra sin α = 0,6 và α ≈ **37°**. Ba vận tốc 9, 12, 15 làm thành **tam giác vuông 3 : 4 : 5**, nên tốc độ thật sang bờ kia chỉ còn **12 cm/s**. Qua sông mất 120 : 12 = 10 s, và so với nước thuyền đã đi 15 × 10 = **150 cm**.\n\n'
                    'Vậy đi thẳng tới bến lại **lâu hơn** (10 s so với 8 s). Hướng mũi vuông góc với bờ cho thời gian ngắn nhất, chếch mũi cho đường đi ngắn nhất. Nếu nước chảy nhanh hơn thuyền thì không góc nào giúp thuyền sang đúng bến đối diện.\n\n'
                    'Nói với học sinh: bạn đi ngang qua một băng chuyền rộng đang chạy sang phải. Nhìn thẳng mà bước thì bạn sẽ bị đưa sang phải. Muốn tới đúng chỗ đối diện, mỗi bước phải chếch sang trái một chút, vừa đủ bù phần băng chuyền kéo đi.',
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'ben', 'moTa': 'Cập bến đối diện (ô vàng)'}],
        'sao': [
            {'moTa': 'Cập bến đối diện'},
            {'moTa': 'Đi thẳng sang: quãng đường thật không quá 140 cm', 'dieuKien': [{'loai': 'quangDuongToiDa', 'cm': 140}]},
            {'moTa': 'Vào ngay giữa bến (ô xanh), tối đa 3 khối lệnh', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'giuaBen'}, khoi_toi_da(3)]},
        ],
        'goiY': goi_y('Chạy thử hướng thẳng và đọc độ lệch ngang. Nước đã mang thuyền đi bao xa, trong mấy giây?',
                      'Vẽ mũi tên dòng nước dài 9 ô nằm ngang. Mũi tên của thuyền dài 15 ô, phải nối với nó sao cho mũi tên tổng thẳng đứng. Dùng thước đo góc đo độ chếch, và đo chiều dài mũi tên tổng.',
                      'Mũi chếch **trái 37 độ**, tốc độ thật sang bờ kia 12 cm/s, nên qua sông mất 10 giây và thuyền đi 150 cm so với nước. Lời giải 3 khối: **đặt tốc độ 26 %**, **quay trái 37 độ**, **đi tới 160 cm** (thêm 10 cm để lên hẳn bến).'),
        'thoiGianToiDa': 60,
    }, dict(XE_GON, xe=xe_gon('#c62828'),
            chuongTrinh=[['toc', 26], ['trai', 37], ['di', 160]],
            giaiThichCode='Chếch mũi 37° ngược dòng thì phần vận tốc 15 × sin 37° = 9 cm/s vừa khử dòng nước, còn 15 × cos 37° = 12 cm/s đưa thuyền thẳng sang bờ kia. Đi 150 cm so với nước để qua sông, thêm 10 cm ở hai đầu bến.',
            sao=3))


if __name__ == '__main__':
    gap_nhau()
    qua_song()
