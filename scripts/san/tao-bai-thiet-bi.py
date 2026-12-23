# Sinh bài 20–22 của chặng 10 "Sân thi robot": thổi tắt nến (cảm biến lửa + quạt), con lăn gom khối, thả hộp cứu thương.
# Chạy: python3 scripts/san/tao-bai-thiet-bi.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/thiet-bi.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
# Cách các thiết bị hoạt động: public/san-robot-ao/xe/thiet-bi-them.js.
import importlib.util, math, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, san_phang, goi_y, tru, can, chu = W.Ve, W.vung, W.hop, W.san_phang, W.goi_y, W.tru, W.can, W.chu
CAN_LAP, khoi_toi_da, XE_GYRO, BIEN = W.CAN_LAP, W.khoi_toi_da, W.XE_GYRO, W.BIEN
CHANG = '12-san-thi-robot'


def luu(so, ten, san, bai, mau):
    W.k.luu_bai('%s/%02d-%s' % (CHANG, so, ten), san, dict(bai, thuTu=so * 10), mau)


def xe(son, **them):
    return dict({'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': son}}, **them)


# ---------- 20. Thổi tắt nến ----------
def thoi_nen():
    san, R = 'phong-toi', 60
    v = Ve(200, 200, (51, 58, 72))
    for i in range(-80, 81, 20):
        v.hop(i, 0, 0.4, 200, (66, 74, 90))
        v.hop(0, i, 200, 0.4, (66, 74, 90))
    v.d.ellipse([*v.p(-14, 14), *v.p(14, -14)], outline=(148, 163, 184), width=4)
    san_phang(san, 'Phòng tối', 'Sân phẳng 200 cm × 200 cm, nền xanh đen, ô lưới 20 cm, vòng tròn ở giữa là chỗ xe xuất phát. Có tường.', v.im, 0.2)
    ct = [['toc', 10], ['xoay', 'PHAI'], ['cho', ['>', ['lua'], 10]], ['datBien', 'mép đầu', ['goc']], ['nghi', 0.3],
          ['cho', ['<', ['lua'], 10]], ['dung'], ['trai', ['/', ['-', ['goc'], BIEN('mép đầu')], 2]],
          ['toc', 40], ['chay'], ['cho', ['>', ['lua'], 60]], ['dung'],
          ['quat', 1], ['cho', ['<', ['lua'], 5]], ['quat', 0]]
    goc = [70, 125, 180, 235, 290]
    luu(20, 'thoi-tat-nen', san, {
        'tieuDe': 'Thổi tắt nến', 'tieuDeEn': 'Blow out the candle',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0},
        'ngonLua': [{'x': R, 'y': 0}],
        'bienThe': [{'ngonLua': [{'x': round(R * math.sin(math.radians(g)), 1), 'y': round(R * math.cos(math.radians(g)), 1)}]} for g in goc],
        'thoiGianToiDa': 60,
        'deBai': 'Xe đứng giữa một căn phòng tối. Đâu đó cách xe **60 cm** có **một cây nến đang cháy**. Hãy cho xe tìm hướng ngọn lửa bằng **cảm biến lửa**, lại gần rồi bật **quạt** thổi tắt.\n\nMỗi lần bấm Chạy, nến ở một hướng khác.\n\nCảm biến lửa cho số từ 0 (không thấy lửa) đến 100 (rất gần). Quạt thổi tắt được nến khi mũi xe cách nến khoảng 20 cm trở lại.',
        'nguyenLi': '**Cảm biến lửa** là một mắt nhận ánh sáng **hồng ngoại**. Ngọn lửa toả ánh sáng đều ra mọi hướng, nên cùng một lượng ánh sáng phải trải trên mặt cầu 4πr². Ra xa gấp đôi thì mỗi chỗ chỉ còn nhận **một phần tư**: cường độ tỉ lệ nghịch với **bình phương khoảng cách**. Mắt nhìn lệch khỏi ngọn lửa thì số cũng giảm.\n\n**Vì sao tìm hai mép rồi quay về giữa?** Gần đỉnh, số đo thay đổi rất ít nên khó biết đâu là lớn nhất. Ở hai mép, số thay đổi nhanh nên đo được rõ. Hai mép nằm đối xứng qua ngọn lửa, vậy hướng lửa là **trung bình cộng** của hai góc.\n\n**Vì sao quạt tắt được nến?** Thứ đang cháy là hơi sáp bốc lên quanh bấc. Gió thổi hơi sáp nóng đi nhanh hơn tốc độ nó kịp cháy, bấc nguội xuống dưới nhiệt độ cháy nên lửa tắt. Luồng gió loe rộng ra khi đi xa nên yếu dần, đứng xa thì chỉ làm lửa lay động.\n\nNói với học sinh: nhắm mắt xoay người trước bếp than, má bạn thấy nóng nhất khi quay thẳng vào bếp. Xe cũng "cảm thấy" ngọn lửa như vậy.',
        'mucTieu': [{'loai': 'dapTatLua', 'moTa': 'Thổi tắt cây nến', 'moTaEn': 'Blow out the candle'}],
        'sao': [
            {'moTa': 'Thổi tắt được nến'},
            {'moTa': 'Tìm lửa bằng cảm biến lửa, làm được với hướng bất kì', 'dieuKien': [can(['sra_lua'], 'độ mạnh ngọn lửa', 'flame level')]},
            {'moTa': 'Tối đa 20 khối, xong trong 30 giây', 'dieuKien': [khoi_toi_da(20), {'loai': 'thoiGianDuoi', 'giay': 30}]},
        ],
        'goiY': goi_y('Đặt tốc độ 10 % cho xe xoay chậm và nhìn số đo của cảm biến lửa trên bảng cảm biến. Số lớn nhất khi mũi xe hướng đi đâu?',
                      'Xoay tới khi số đo vượt 10, nhớ góc quay vào một biến. Xoay tiếp tới khi số đo tụt dưới 10 thì dừng. Ngọn lửa nằm chính giữa hai góc đó.',
                      'Quay trái lại (góc quay − mép đầu) ÷ 2. Chạy tới cho đến khi độ mạnh ngọn lửa > 60 thì dừng, bật quạt, chờ độ mạnh ngọn lửa < 5, tắt quạt.'),
    }, {
        'tenXe': 'Xe chữa cháy: cảm biến lửa và quạt',
        'giaiThichXe': 'Cảm biến lửa ở giá mũi, quạt Ø 5 cm bắt trên giá cố định ngay phía dưới. Hai thứ cùng nhìn thẳng ra trước, nên hướng thấy lửa rõ nhất cũng là hướng quạt thổi trúng lửa. Con quay đo góc hai mép.',
        'xe': xe('#d32f2f', sa=[{'gia': 'truoc', 'loai': 'lua', 'u': 0, 'goc': 0}], co={'loai': 'coDinh', 'dau': 'quat'}),
        'chuongTrinh': ct,
        'giaiThichCode': 'Xoay phải tới khi thấy lửa (số đo > 10), nhớ góc của mép đầu, xoay tiếp tới khi mất lửa. Quay trái lại một nửa khoảng vừa quét là hướng thẳng vào nến. Lại gần tới khi số đo trên 60 rồi bật quạt cho tới khi không còn thấy lửa.',
        'sao': 3})


# ---------- 21. Con lăn gom khối ----------
def gom_khoi():
    san = 'san-con-lan'
    v = Ve(200, 200, (243, 244, 246))
    KHO = [(66, -34), (66, 2)]
    for x, y in KHO:
        v.hop(x, y, 26, 26, (167, 219, 190))
    v.hop(0, -70, 24, 28, (203, 213, 225))
    for y in (-20, 16):
        v.hop(0, y, 8, 8, (253, 230, 138))
    chu(v, 66, -54, 'KHO 1', (22, 101, 52), 5)
    chu(v, 66, 22, 'KHO 2', (22, 101, 52), 5)
    san_phang(san, 'Sân gom khối', 'Nền sáng, hai khối cam nằm trên đường thẳng phía trước xe, hai kho xanh lá ở bên phải. Sân 200 cm × 200 cm có tường.', v.im, 0.2)
    khoi = [hop(0, y, 3, 3, 3, '#F97316', {'mass': 25, 'friction': 0.5, 'restitution': 0}, ten='khối hàng', tenEn='block') for y in (-20, 16)]
    luu(21, 'con-lan-gom-khoi', san, {
        'tieuDe': 'Con lăn gom khối', 'tieuDeEn': 'Intake rollers',
        'viTriBatDau': {'x': 0, 'y': -70, 'goc': 0},
        'vatThe': khoi,
        'vung': {'kho1': vung(KHO[0][0], KHO[0][1], 26, ten='kho 1', tenEn='store 1', an=True), 'kho2': vung(KHO[1][0], KHO[1][1], 26, ten='kho 2', tenEn='store 2', an=True)},
        'thoiGianToiDa': 90,
        'deBai': 'Đầu xe gắn hai **con lăn** quay ngược chiều nhau. Con lăn quay vào thì nuốt khối hàng, đứng yên thì **giữ** khối, quay ra thì nhả khối.\n\nĐưa **khối gần** vào **kho 1** và **khối xa** vào **kho 2**.\n\nSố đo: khối gần cách xe **50 cm**, khối xa cách khối gần **36 cm**. Từ đường giữa sân sang tâm kho là **66 cm**. Khi đang giữ, khối nằm trước trục bánh khoảng 17 cm.',
        'nguyenLi': '**Con lăn kéo vật bằng ma sát.** Lò xo ép hai con lăn vào hai bên khối với lực F. Mặt cao su bám vào khối với lực ma sát tối đa **μ·F** mỗi bên và kéo khối theo chiều quay. Hai con lăn phải quay **ngược chiều** thì hai mặt trong mới cùng chạy về một phía. Nếu quay cùng chiều, một bên kéo vào, một bên đẩy ra, khối chỉ xoay tại chỗ.\n\n**Vì sao đứng yên mà vẫn giữ được?** Lò xo vẫn ép nên vẫn còn ma sát nghỉ. Chừng nào lực kéo khối ra còn nhỏ hơn 2·μ·F thì khối không trượt.\n\n**So với kẹp gắp:** kẹp phải dừng đúng chỗ rồi mới khép. Con lăn vừa chạy vừa nuốt, lệch một chút khối vẫn tự vào giữa, nên robot thi gom bóng, gom khối hay dùng con lăn.\n\nNói với học sinh: máy in kéo tờ giấy vào cũng nhờ hai trục cao su ép vào nhau như vậy.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': 0, 'vung': 'kho1'}, {'loai': 'vatTheTrongVung', 'vatThe': 1, 'vung': 'kho2'}],
        'sao': [
            {'moTa': 'Hai khối vào đúng kho'},
            {'moTa': 'Dùng con lăn và vòng lặp', 'dieuKien': [can(['sra_con_lan'], 'con lăn', 'intake rollers'), CAN_LAP]},
            {'moTa': 'Tối đa 14 khối, xong trong 45 giây', 'dieuKien': [khoi_toi_da(14), {'loai': 'thoiGianDuoi', 'giay': 45}]},
        ],
        'goiY': goi_y('Bật con lăn hút vào trước khi xe chạy tới khối. Xe phải đi bao nhiêu để khối vừa lọt vào giữa hai con lăn?',
                      'Khối cách 50 cm, khi giữ thì khối nằm trước trục bánh 17 cm, vậy xe đi khoảng 36 cm (dư một chút cho chắc). Hai khối cách nhau đúng 36 cm, nên việc lấy khối thứ hai giống hệt khối thứ nhất.',
                      '**Lặp lại 2 lần** { con lăn hút vào; đi 36; con lăn đứng yên; quay phải 90; đi 46; con lăn đẩy ra; nghỉ 1 giây; lùi 46; quay trái 90 }.'),
    }, {
        'tenXe': 'Xe gom khối: hai con lăn ở mũi',
        'giaiThichXe': 'Hai con lăn bọc mút Ø 3,2 cm trên giá cố định, sát mặt sân, nuốt vật rộng 2 đến 3,5 cm. Con quay giúp xe đi thẳng và quay đúng 90°.',
        'xe': xe('#ef6c00', co={'loai': 'coDinh', 'dau': 'conLan'}),
        'chuongTrinh': [['lap', 2, [['conLan', 'VAO'], ['di', 36], ['conLan', 'DUNG'], ['phai', 90], ['di', 46], ['conLan', 'RA'], ['nghi', 1], ['lui', 46], ['trai', 90]]]],
        'giaiThichCode': 'Mỗi vòng lặp lấy một khối: con lăn quay vào trong lúc xe chạy tới, đứng yên để giữ khối, quay ra ở kho. Lùi về đường giữa rồi quay lại hướng cũ là sẵn sàng lấy khối kế tiếp.',
        'sao': 3})


# ---------- 22. Thả hộp cứu thương ----------
def tha_hop():
    san = 'hanh-lang-cuu-thuong'
    v = Ve(100, 200, (241, 245, 249))
    v.hop(0, 0, 1, 170, (203, 213, 225))
    NN = [('nguoiA', -30, 1, 'bạn A', 'victim A'), ('nguoiB', 30, 3, 'bạn B', 'victim B')]
    vat, vg = [], {'dich': vung(0, 75, 30, 20, ten='lối ra', tenEn='exit', mau='xanh')}
    for ma, y, n, ten, ten_en in NN:
        v.hop(11, y, 16, 20, (254, 226, 226))
        chu(v, -14, y, '%d hộp' % n, (185, 28, 28), 5)
        vg[ma] = vung(11, y, 16, 20, ten='chỗ ' + ten, tenEn=ten_en, an=True)
        vat.append(tru(27, y, 5, 7, '#2563EB' if n == 1 else '#7C3AED', 'fixed', (ten, ten_en)))
        vat.append({'type': 'sphere', 'position': [27, y, 9], 'size': [4.4, 0, 0], 'color': '#FBD3B0', 'physicsOptions': False, 'castShadows': False, 'ten': ten, 'tenEn': ten_en})
    san_phang(san, 'Hành lang cứu thương', 'Hành lang rộng 100 cm, dài 200 cm. Bên phải có hai người bị thương, trước mỗi người là một ô hồng để đặt hộp cứu thương, số hộp cần ghi ở bên trái.', v.im, 0.2)
    luu(22, 'tha-hop-cuu-thuong', san, {
        'tieuDe': 'Thả hộp cứu thương', 'tieuDeEn': 'Drop the rescue kits',
        'viTriBatDau': {'x': 0, 'y': -80, 'goc': 0},
        'vatThe': vat, 'vung': vg,
        'thoiGianToiDa': 60,
        'deBai': 'Bên phải hành lang có hai bạn bị thương. **Bạn A** cần **1 hộp**, **bạn B** bị nặng hơn, cần **3 hộp**. Xe mang đúng **4 hộp** trong máng ở hông phải.\n\nThả đủ hộp vào **ô hồng** trước mỗi bạn rồi chạy tới **lối ra**.\n\nSố đo: ô của bạn A cách chỗ xuất phát **50 cm**, ô của bạn B xa thêm **60 cm**. Mỗi ô dài 20 cm. Máng nằm ngang với trục bánh xe.',
        'nguyenLi': '**Máng thả** là một ống đứng, trọng lực kéo chồng hộp xuống. Ở đáy ống có một trục cấp hộp gắn servo: mỗi lần quay **90°** thì đúng một hộp lọt ra. Đếm góc quay là đếm được số hộp, không cần cảm biến.\n\n**Hộp rơi khi xe đang chạy thì sao?** Hộp vẫn giữ vận tốc của xe (quán tính), nên trượt thêm một đoạn trên sân. Muốn đặt đúng chỗ thì dừng xe rồi mới thả.\n\n**Thả nhiều hộp một chỗ** thì hộp sau chồng lên hộp trước, dễ đổ. Nhích xe vài xăng-ti-mét giữa hai lần thả thì mỗi hộp nằm riêng một chỗ.\n\nNói với học sinh: hộp cứu thương rời xe đang chạy giống như bạn bước xuống xe buýt chưa dừng hẳn, người vẫn lao về trước.',
        'mucTieu': [{'loai': 'thaHop', 'vung': {ma: n for ma, _, n, _, _ in NN}}, {'loai': 'denVung', 'vung': 'dich'}],
        'sao': [
            {'moTa': 'Đủ hộp cho hai bạn và tới lối ra'},
            {'moTa': 'Không chạm vào ai, không chạm tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Dùng vòng lặp để thả 3 hộp, xong trong 30 giây', 'dieuKien': [CAN_LAP, {'loai': 'thoiGianDuoi', 'giay': 30}]},
        ],
        'goiY': goi_y('Xe xuất phát cách ô của bạn A 50 cm. Máng ngang với trục bánh, vậy xe phải đi bao nhiêu để máng ở giữa ô?',
                      'Đi 50 rồi thả 1 hộp. Ô của bạn B dài 20 cm, chia đều cho 3 hộp thì mỗi hộp cách nhau khoảng 4 cm.',
                      'Đi 50; thả 1 hộp; đi 52; **lặp lại 3 lần** { đi 4; thả 1 hộp }; đi 40 tới lối ra.'),
    }, {
        'tenXe': 'Xe cứu thương: máng thả hộp bên phải',
        'giaiThichXe': 'Máng chứa 4 hộp gắn ở giá bên phải, đáy ống cách sân 2 cm nên hộp rơi xuống không nảy. Con quay giữ xe chạy thẳng giữa hành lang.',
        'xe': xe('#eceff1', sa=[{'gia': 'phai', 'loai': 'mang', 'u': 0, 'goc': 0}]),
        'chuongTrinh': [['di', 50], ['thaHop', 1], ['di', 52], ['lap', 3, [['di', 4], ['thaHop', 1]]], ['di', 40]],
        'giaiThichCode': 'Dừng giữa ô của bạn A thả 1 hộp. Tới mép ô của bạn B thì lặp 3 lần: nhích 4 cm rồi thả 1 hộp, để ba hộp nằm cạnh nhau.',
        'sao': 3})


if __name__ == '__main__':
    thoi_nen()
    gom_khoi()
    tha_hop()
