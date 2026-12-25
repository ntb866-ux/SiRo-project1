# Sinh 4 bài mùa 2024 của chặng 11 "Luyện đề WRO": thu hoạch cà chua, tưới rau khát nước (Elementary);
# hai công viên mới, phủ xanh khu nhà (Junior).
# Chạy: python3 scripts/san/tao-bai-wro-2024.py   (cần Pillow, node, phông DejaVu)
# Ảnh thumb do scripts/san/chup-thumb-bai.js chụp, góc chụp ở scripts/san/goc-chup/wro-2024.json.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, hop, mo_hinh, san_phang, goi_y = W.Ve, W.vung, W.hop, W.mo_hinh, W.san_phang, W.goi_y
tron, net, tru, BIEN, GIO, HA = W.tron, W.net, W.tru, W.BIEN, W.GIO, W.HA
CAN_LAP, khoi_toi_da = W.CAN_LAP, W.khoi_toi_da
NAM = 2024
CO, CO2, LOI, NEN_TOI = (150, 186, 118), (143, 180, 111), (222, 205, 170), (44, 44, 50)
NANG_60 = {'mass': 60, 'friction': 0.8, 'restitution': 0}


def nen_co(rong, dai):
    v = Ve(rong, dai, CO)
    for i in range(-int(rong // 20), int(rong // 20) + 1):
        if i % 2:
            v.hop(i * 10, 0, 10, dai, CO2)
    return v


def hang_rao(x, y, ten, ten_en, rong=2, dai=14, mau='#F8FAFC'):
    return dict(hop(x, y, rong, dai, 5, mau, dict(NANG_60)), ten=ten, tenEn=ten_en)


def cay(tep, x, y, cao, ti_le=15, xoay=0):
    """Cây trang trí, xe đi xuyên qua được."""
    return mo_hinh('Kenny.nl - Nature/%s.glb' % tep, x, y, cao, ti_le, xoay, False)


# ---------- Elementary 1. Thu hoạch cà chua: nếu … không thì ----------
def thu_hoach():
    san = 'wro-2024-vuon-ca-chua'
    COT, YQ, YC, YU, CUOI = [-80, -40, 0, 40], 45, -38, -70, 80   # cột, hàng quả, chợ, ủ phân, chỗ kết thúc
    v = nen_co(210, 190)
    v.hop(0, 0, 210, 28, LOI)
    v.hop(-20, YQ + 5, 158, 46, NEN_TOI)
    v.hop(-20, YC, 160, 22, (178, 44, 44))
    v.hop(-20, YC, 156, 18, (222, 84, 80))
    v.hop(-20, YU, 160, 22, (92, 62, 42))
    v.hop(-20, YU, 156, 18, (134, 96, 66))
    for c in COT:
        v.hop(c, YQ, 9, 9, (72, 72, 80))
        net(v, [(c, -14), (c, 14)], (200, 182, 146), 0.6)
    v.hop(CUOI, 0, 20, 20, (120, 160, 214))
    san_phang(san, 'Vườn cà chua', 'Hàng trên có bốn quả cà chua trên luống đất tối. Phía dưới có hai dải: dải đỏ là chợ (gần), dải nâu là hố ủ phân (xa). Bốn cột cách nhau 40 cm, lối đi ở giữa. Sân 210 cm × 190 cm có tường.', v.im, 0.2)

    def qua(thu_tu):
        """thu_tu: cột của quả đỏ 1, đỏ 2, vàng 1, vàng 2"""
        M = [('#DC2626', 'quả chín 1', 'ripe tomato 1'), ('#DC2626', 'quả chín 2', 'ripe tomato 2'),
             ('#FACC15', 'quả hỏng 1', 'spoiled tomato 1'), ('#FACC15', 'quả hỏng 2', 'spoiled tomato 2')]
        return [tru(COT[c], YQ, 4.6, 3.6, m, W.KEO_DUOC, (t, e)) for c, (m, t, e) in zip(thu_tu, M)]
    ban = [{'vatThe': qua(t)} for t in ((0, 2, 1, 3), (1, 2, 0, 3), (0, 1, 2, 3), (1, 3, 0, 2), (2, 3, 0, 1))]
    vat = [hang_rao(x, YQ + 4, 'hàng rào %d' % (i + 1), 'fence %d' % (i + 1)) for i, x in enumerate((-60, -20, 20))]
    vat += [cay('crops_cornStageD', x, 80, 12, 16) for x in range(-90, 71, 20)]
    ct = [GIO, ['toc', 70],
          ['lap', 4, [['di', 19], ['neu', ['mau', 'GIUA', 'RED'], [['datBien', 'xa', 21]], [['datBien', 'xa', 53]]], ['di', 9], HA, ['lui', 28],
                      ['phai', 180], ['di', BIEN('xa')], GIO, ['lui', BIEN('xa')], ['trai', 90], ['di', 40], ['trai', 90]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Cả bốn quả đúng chỗ (40 điểm)'}]
    n = len(vat)
    W.luu_wro(NAM, 'e', 1, 'thu-hoach-ca-chua', san, {
        'tieuDe': 'Thu hoạch cà chua', 'tieuDeEn': 'Tomato harvest', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': vat, 'bienThe': ban,
        'vung': {'cho': vung(-20, YC, 158, 20, ten='chợ (dải đỏ)', tenEn='market (red strip)', an=True), 'u': vung(-20, YU, 158, 20, ten='hố ủ phân (dải nâu)', tenEn='compost (brown strip)', an=True)},
        'diemSo': [{'vatThe': [n, n + 1], 'vung': 'cho', 'diem': 10}, {'vatThe': [n + 2, n + 3], 'vung': 'u', 'diem': 10},
                   {'vatThe': [n, n + 1], 'vung': 'u', 'diem': -5}, {'vatThe': [n + 2, n + 3], 'vung': 'cho', 'diem': -5}],
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Vườn cà chua đến ngày hái! Quả **đỏ** đã chín, hãy mang ra **chợ** (dải đỏ). Quả **vàng** bị hỏng, hãy bỏ vào **hố ủ phân** (dải nâu) để làm phân bón.\n\n'
                 'Mỗi quả đúng chỗ được **10 điểm**, nhầm chỗ bị **trừ 5 điểm**. Mỗi lần bấm Chạy, các quả lại **đổi chỗ**, nên xe phải tự nhìn màu.\n\n'
                 '**Số đo**: bốn cột cách nhau **40 cm**. Xe đứng ở lối đi, ngay cột đầu tiên. Hàng quả ở phía trước, cách xe **45 cm**. Phía sau, chợ cách lối đi **38 cm**, hố ủ phân cách **70 cm**.\n\n'
                 'Xe có **cánh tay mang lồng** (động cơ cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. **Cảm biến màu** nhìn rõ quả khi xe đi tới **19 cm**. Đi thêm **9 cm** thì quả nằm gọn trong lồng. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Một câu hỏi, hai con đường.** Robot chỉ hỏi một câu: quả này có đỏ không? Hai câu trả lời dẫn tới hai quãng đường khác nhau, còn mọi việc khác giống hệt. Tách riêng phần khác nhau ra thì phần giống nhau chỉ phải viết một lần.\n\n'
                    '**Vì sao xe đi ít hơn khoảng cách?** Quả nằm trong lồng, ở trước trục bánh. Khi xe dừng, quả đã ở xa hơn trục bánh đúng bằng đoạn đó. Vì vậy quãng xe đi luôn ngắn hơn quãng quả cần tới.\n\n'
                    '**Cảm biến màu** chiếu ánh sáng trắng rồi đo phần dội về. Vỏ cà chua chín có chất **lycopene**, hấp thụ ánh sáng lục và lam, chỉ phản xạ ánh sáng đỏ. Quả vàng phản xạ cả đỏ lẫn lục, nên cảm biến phân biệt được.\n\n'
                    '**Quả hỏng có vô ích không?** Trong hố ủ, vi khuẩn và nấm **phân huỷ** quả thành chất khoáng cho cây. Chúng toả nhiệt khi làm việc, nên giữa đống ủ có thể nóng 50–60 °C.\n\n'
                    'Nói với học sinh: phân loại rác cũng vậy. Cầm một món lên, bạn hỏi đúng một câu "có tái chế được không?", rồi mới chọn thùng.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Được ít nhất 20 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 20 điểm'},
            {'moTa': 'Cả bốn quả đúng chỗ, hàng rào còn nguyên', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}]},
            {'moTa': 'Cả bốn quả đúng chỗ, có vòng lặp, tối đa 18 khối', 'dieuKien': du + [CAN_LAP, khoi_toi_da(18)]},
        ],
        'goiY': ['Bạn nhặt từng quả bóng rồi bỏ vào hai rổ, rổ gần cho bóng đỏ, rổ xa cho bóng vàng. Mang quả đỏ và mang quả vàng khác nhau ở đúng một chỗ, đó là chỗ nào?',
                 {'noiDung': 'Làm trọn **một quả** trước đã. Lúc nhìn màu thì quả ở trước mặt, lúc cần biết phải đi bao xa thì xe đã rời hàng quả. Robot phải làm gì với điều nó vừa thấy? Xong quả đầu, xe phải đứng ở đâu và mũi xe chỉ về phía nào để làm quả thứ hai y hệt?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Quả không đi theo xe? Xem lồng đang cao hay thấp lúc tới gần quả, và lúc chở quả đi. Quả dừng quá dải chợ hoặc quá hố ủ? Xe dừng lại thì quả đang ở trước trục bánh bao xa? Quãng xe đi có cần bằng đúng khoảng cách ghi trong đề không? Từ cột thứ hai mới sai thì xem xe đã về lại đúng lối đi chưa. Thả xong, vật đứng ngay trước mũi xe: lúc đó xe đi tới thì chuyện gì xảy ra với vật?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 240,
    }, {
        'tenXe': 'Xe hái cà chua: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu ở mũi nhìn chúc xuống, thấy quả trước khi lồng trùm lên.',
        'xe': W.xe_long('#c62828', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Mỗi vòng lặp xử lí một cột. Khối "nếu" chỉ chọn giá trị của biến "xa" (21 hoặc 53), các lệnh đi, thả, lùi về dùng chung.',
        'sao': 3,
    })


# ---------- Elementary 2. Tưới rau khát nước: hai khối tự tạo ----------
def tuoi_rau():
    san = 'wro-2024-luong-rau'
    COT, YR, YG, YO = [-80, -46, -12, 22, 56], 56, -40, 50       # cột, hàng rau hoặc đất, hàng giọt nước, tâm luống
    v = nen_co(220, 180)
    v.hop(0, 0, 220, 26, LOI)
    for c in COT:
        v.hop(c, YO, 25, 33, (40, 110, 60))
        v.hop(c, YO, 22, 30, NEN_TOI)
        v.hop(c, 80, 22, 14, (170, 140, 104))
        tron(v, c, YG, 8, (120, 190, 226))
        tron(v, c, YG, 6, (190, 226, 242))
    v.hop(90, 0, 20, 20, (120, 160, 214))
    san_phang(san, 'Năm luống rau', 'Hàng trên có năm luống viền xanh, trong luống là cây rau hoặc cục đất cứng. Hàng dưới có năm giọt nước, mỗi giọt thẳng cột với một luống. Các cột cách nhau 34 cm. Sân 220 cm × 180 cm có tường.', v.im, 0.2)

    def ban(rau):
        dat = [i for i in range(5) if i not in rau]
        vat = [tru(COT[c], YR, 4.6, 4, '#16C016', {'mass': 60, 'friction': 0.8, 'restitution': 0}, ('cây rau %d' % (i + 1), 'vegetable %d' % (i + 1))) for i, c in enumerate(rau)]
        vat += [dict(hop(COT[c], YR, 4.4, 4.4, 3.4, '#9A6236', {'mass': 20, 'friction': 0.6, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.6}),
                     ten='cục đất %d' % (i + 1), tenEn='dirt clod %d' % (i + 1)) for i, c in enumerate(dat)]
        vat += [tru(c, YG, 4.6, 3, '#38BDF8', W.KEO_DUOC, ('giọt nước %d' % (i + 1), 'water drop %d' % (i + 1))) for i, c in enumerate(COT)]
        return {'vatThe': vat,
                'diemSo': [{'vatThe': 5 + c, 'vung': 'luong%d' % (c + 1), 'diem': 10 if c in rau else -5} for c in range(5)]
                          + [{'vatThe': 3 + i, 'vung': 'luong%d' % (c + 1), 'ngoai': True, 'diem': 5} for i, c in enumerate(dat)]}
    ds = [ban(r) for r in ((0, 2, 3), (1, 2, 4), (0, 1, 4), (1, 3, 4), (0, 2, 4))]
    vg = {'luong%d' % (i + 1): vung(c, YO, 24, 32, ten='luống %d' % (i + 1), tenEn='bed %d' % (i + 1), an=True) for i, c in enumerate(COT)}
    ct = [GIO, ['toc', 70],
          ['lap', 5, [['di', 30], ['neu', ['mau', 'GIUA', 'GREEN'], [['goi', 'tưới']], [['goi', 'xới']]], ['phai', 90], ['di', 34], ['trai', 90]]],
          ['dinhNghia', 'tưới', [['lui', 30], ['phai', 180], ['di', 23], HA, ['lui', 23], ['phai', 180], ['di', 26], GIO, ['lui', 26]]],
          ['dinhNghia', 'xới', [['di', 25], ['lui', 55]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Tưới đủ ba cây, đẩy hết hai cục đất (40 điểm)'}]
    W.luu_wro(NAM, 'e', 2, 'tuoi-rau-khat-nuoc', san, {
        'tieuDe': 'Tưới rau, xới đất', 'tieuDeEn': 'Water the plants, clear the soil', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ds, 'vung': vg,
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Khu vườn có **năm luống**. Ba luống có **cây rau** (xanh lá) đang khát nước, hai luống bị **cục đất cứng** (nâu) chiếm chỗ. Mỗi lần bấm Chạy, chúng lại **đổi chỗ**.\n\n'
                 'Luống có **rau**: mang **giọt nước** ở cùng cột vào luống, đặt trước cây (**10 điểm**).\nLuống có **đất**: đẩy cục đất ra khỏi luống, về phía trên (**5 điểm**).\nTưới vào luống **không có rau** là lãng phí nước, bị **trừ 5 điểm**. Đừng làm đổ cây rau.\n\n'
                 '**Số đo**: các cột cách nhau **34 cm**. Cây rau hoặc cục đất cách lối đi **56 cm** về phía trước. Luống bắt đầu ở **34 cm** và kết thúc ở **66 cm**. Giọt nước cách lối đi **40 cm** về phía sau.\n\n'
                 'Xe có **cánh tay mang lồng** (động cơ cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**, mũi xe trước trục bánh **13 cm**. **Cảm biến màu** nhìn rõ khi xe đi tới **30 cm**. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.',
        'nguyenLi': '**Chia việc lớn thành việc nhỏ.** Chăm một luống có hai việc khác hẳn nhau. Đặt cho mỗi việc một cái tên thì chương trình chính ngắn gọn, đọc lên nghe như lời nói. Khi có lỗi, bạn biết ngay phải sửa ở việc nào.\n\n'
                    '**Xong việc phải về chỗ cũ.** Cả hai khối đều kết thúc ở lối đi, mặt nhìn lên. Nhờ vậy lệnh sang luống kế tiếp dùng được cho cả hai trường hợp.\n\n'
                    '**Vì sao cây cần nước?** Rễ hút nước, nước theo thân lên lá rồi **bay hơi** qua các lỗ khí. Nước bay hơi lấy bớt nhiệt nên lá không bị nóng. Lá còn dùng nước, khí cacbonic và ánh sáng để **quang hợp**. Thiếu nước, tế bào mềm đi và cây héo.\n\n'
                    '**Tưới đúng chỗ cần** là ý chính của nông nghiệp thông minh. Ngoài đồng, cảm biến đo độ ẩm của đất, chỗ nào khô thì van mới mở.\n\n'
                    'Nói với học sinh: mẹ dặn "rửa bát" là bạn hiểu cả chuỗi việc: tráng, xoa xà phòng, rửa sạch, úp lên. "Rửa bát" chính là một khối tự tạo.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 25, 'moTa': 'Được ít nhất 25 điểm'}],
        'sao': [
            {'moTa': 'Được ít nhất 25 điểm'},
            {'moTa': 'Đủ 40 điểm, ba cây rau còn nguyên chỗ', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [0, 1, 2]}]},
            {'moTa': 'Đủ 40 điểm, có vòng lặp và ít nhất hai khối tự tạo',
             'dieuKien': du + [CAN_LAP, dict(W.CAN_KHOI_RIENG, toiThieu=2)]},
        ],
        'goiY': ['Có hai loại luống, mỗi loại một việc. Viết từng việc ra giấy như dặn một bạn khác làm hộ. Bạn ấy phải nhìn thấy điều gì mới biết chọn việc nào?',
                 {'noiDung': 'Làm trọn **một luống** trước đã. Xe tới chỗ nhìn rõ thì dừng lại, hỏi màu, rồi mới chọn việc. Giọt nước nằm sau lưng: muốn lấy nước thì xe phải trở về đâu trước? Làm xong, mũi xe vẫn nhìn về phía luống. Phải làm gì thì xe mới sang được luống bên phải mà không chạy thẳng lên?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Xe hay chọn nhầm việc? Xem lúc hỏi màu, xe đã đứng ở chỗ cảm biến nhìn rõ chưa. Giọt nước đẩy đổ cây hoặc chưa vào luống? Vẽ một cây thước bắt đầu từ lối đi: luống từ 34 tới 66, cây ở 56, lồng ở trước trục bánh 17. Giọt nước nên nằm ở khoảng nào? Đất còn trong luống? Thứ chạm vào đất là mũi xe, không phải trục bánh.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 260,
    }, {
        'tenXe': 'Xe tưới rau: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U để kéo giọt nước, động cơ cổng C. Cảm biến màu nhìn xa phân biệt cây rau với cục đất. Mũi xe phẳng để đẩy đất.',
        'xe': W.xe_long('#0277bd', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Khối "tưới" quay ra sau lấy giọt nước rồi đặt trước cây. Khối "xới" chỉ đẩy tới rồi lùi. Cả hai kết thúc ở lối đi nên chương trình chính dùng chung lệnh sang cột.',
        'sao': 3,
    })


# ---------- Junior 1. Hai công viên mới: danh sách chỗ trống ----------
def cong_vien():
    san = 'wro-2024-hai-cong-vien'
    X0, O, YV, YP = -90, 30, 42, -42
    COT = [X0 + O * i for i in range(6)]
    HO, CAY = [1, 4], [0, 2, 3, 5]
    v = nen_co(220, 150)
    v.hop(-15, YV + 4, 196, 44, NEN_TOI)
    v.hop(0, 0, 220, 24, (206, 208, 212))
    for i, c in enumerate(COT):
        v.hop(c, YV, 9, 9, (72, 72, 80))
        W.chu(v, c, YV + 19, str(i), (230, 230, 236), 6)
        W.chu(v, c, YP - 19, str(i), (70, 80, 60), 6)
    for ten, a in (('A', -60), ('B', 30)):
        v.hop(a, YP, 86, 26, (236, 226, 196))
        v.hop(a, YP, 83, 23, (176, 208, 140))
        W.chu(v, a - 15, YP - 20, ten, (40, 90, 50), 9)
    for i in HO:
        v.hop(COT[i], YP, 19, 19, (240, 248, 252))
        v.hop(COT[i], YP, 17, 17, (110, 180, 230))
    for i in CAY:
        v.hop(COT[i], YP, 19, 19, (240, 248, 240))
        v.hop(COT[i], YP, 17, 17, (70, 150, 80))
    v.hop(90, 0, 20, 20, (120, 160, 214))
    san_phang(san, 'Hai công viên mới', 'Hàng trên có sáu bộ phận công viên: hai hồ nước màu xanh dương, bốn cây màu xanh lá. Hàng dưới là công viên A (cột 0, 1, 2) và công viên B (cột 3, 4, 5), mỗi công viên có ô hồ ở giữa, hai ô cây hai bên. Các cột cách nhau 30 cm. Sân 220 cm × 150 cm có tường.', v.im, 0.2)

    def ban(ho):
        cay_o = [i for i in range(6) if i not in ho]
        return {'vatThe': [tru(COT[c], YV, 4.6, 3.6, '#2563EB', W.KEO_DUOC, ('hồ nước %d' % (i + 1), 'lake %d' % (i + 1))) for i, c in enumerate(ho)]
                + [tru(COT[c], YV, 4.6, 3.6, '#16C016', W.KEO_DUOC, ('cây %d' % (i + 1), 'tree %d' % (i + 1))) for i, c in enumerate(cay_o)]}
    ds = [ban(h) for h in ((0, 3), (2, 5), (1, 2), (3, 4))]
    vg = {('ho%d' if i in HO else 'cay%d') % i: vung(c, YP, 18, ten=('ô hồ ' if i in HO else 'ô cây ') + str(i), tenEn=('lake square ' if i in HO else 'tree square ') + str(i), an=True) for i, c in enumerate(COT)}
    vg['tram'] = vung(90, 0, 20, ten='trạm ở cuối lối đi', tenEn='station at the end of the aisle', an=True)
    diem = [{'vatThe': [0, 1], 'vung': 'ho%d' % i, 'diem': 8} for i in HO] + [{'vatThe': [2, 3, 4, 5], 'vung': 'cay%d' % i, 'diem': 8} for i in CAY]
    c, s = BIEN('cột'), BIEN('chỗ')
    ct = [GIO, ['toc', 70], ['dsMoi', 'ô hồ']] + [['dsThem', 'ô hồ', i] for i in HO] + [['dsMoi', 'ô cây']] + [['dsThem', 'ô cây', i] for i in CAY] + [
        ['datBien', 'cột', 0], ['datBien', 'số hồ', 0], ['datBien', 'số cây', 0],
        ['lap', 6, [['di', 16],
                    ['neu', ['mau', 'GIUA', 'BLUE'], [['datBien', 'chỗ', ['dsLay', 'ô hồ', BIEN('số hồ')]], ['tangBien', 'số hồ', 1]],
                     [['datBien', 'chỗ', ['dsLay', 'ô cây', BIEN('số cây')]], ['tangBien', 'số cây', 1]]],
                    ['di', 9], HA, ['lui', 25], ['phai', 90], ['di', ['*', O, ['-', s, c]]], ['phai', 90], ['di', 25], GIO, ['lui', 25],
                    ['tangBien', 'cột', 1], ['phai', 90], ['di', ['*', O, ['-', s, c]]], ['phai', 90]]]]
    du = [{'loai': 'diemToiThieu', 'diem': 48, 'moTa': 'Cả sáu bộ phận đúng ô (48 điểm)'}]
    W.luu_wro(NAM, 'j', 1, 'hai-cong-vien-moi', san, {
        'tieuDe': 'Dựng hai công viên mới', 'tieuDeEn': 'Build two new parks', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ds, 'vung': vg, 'diemSo': diem,
        'hienTiaDo': False, 'soDo': ['mauGiua', 'thoiGian'],
        'deBai': 'Thành phố xây hai công viên **A** và **B**. Mỗi công viên cần **một hồ nước** và **hai cây xanh**. Sáu bộ phận đang xếp lẫn lộn ở hàng trên: **hai hồ** (xanh dương) và **bốn cây** (xanh lá). Mỗi lần bấm Chạy, chúng lại **đổi chỗ**.\n\n'
                 'Ở hàng dưới, hồ đặt vào **ô xanh dương** (cột **1** và **4**), cây đặt vào **ô xanh lá** (cột **0, 2, 3, 5**). Mỗi bộ phận đúng ô được **8 điểm**. Hồ nào vào ô hồ nào cũng được, nhưng mỗi ô chỉ chứa **một** bộ phận.\n\n'
                 '**Số đo**: sáu cột đánh số 0 đến 5, cách nhau **30 cm**. Xe đứng ở lối giữa, ngay cột 0. Hàng trên cách lối giữa **42 cm** về phía trước, hàng dưới cách **42 cm** về phía sau.\n\n'
                 'Xe có **cánh tay mang lồng** (động cơ cổng **C**: 80 là giơ, 0 là hạ), tâm lồng trước trục bánh **17 cm**. Đi tới **16 cm** thì **cảm biến màu** nhìn rõ, đi thêm **9 cm** thì vật nằm trong lồng. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi. Muốn lấy vật thì **giơ** lồng lên trước, đưa lồng tới ngay trên vật, rồi **hạ** xuống trùm lấy: vật trong lồng sẽ đi theo xe. **Giơ** lồng thì vật ở lại chỗ đó. Lúc xuất phát, lồng đang hạ.\n\n'
                 'Thấy một cái cây, làm sao xe biết ô cây nào **còn trống**?',
        'nguyenLi': '**Màu chưa đủ để quyết định.** Bốn cái cây giống hệt nhau nhưng phải vào bốn ô khác nhau. Xe cần thêm **trí nhớ**: đã trồng mấy cây rồi? Biến đếm **số cây** giữ thông tin đó. Cùng thấy màu xanh lá mà mỗi lần làm một khác, vì *trạng thái* bên trong đã khác. Máy bán nước tự động cũng vậy: nó nhớ đã nhận bao nhiêu tiền.\n\n'
                    '**Danh sách là bảng tra.** Các ô cây không cách đều nên khó viết thành công thức. Ghi chúng vào một bảng rồi tra theo thứ tự thì dễ hơn. Trong danh sách của máy tính, mục đầu tiên mang **số 0**. Trong toán học đó là một **hàm số cho bằng bảng**.\n\n'
                    '**Đi một vòng khép kín.** Nếu tổng các góc quay trong một lượt là **360°** thì xe lại nhìn về hướng cũ. Độ dời giữa hai cột là số cột đích trừ số cột đang đứng. Kết quả âm nghĩa là phải đi về phía ngược lại.\n\n'
                    '**Vì sao thành phố cần hồ và cây?** Nước có **nhiệt dung riêng** lớn, nóng lên chậm. Lá cây thoát hơi nước, mà nước bay hơi thì **thu nhiệt**. Bê tông không làm được hai việc đó, nên khu ít cây nóng hơn hẳn: đó là hiệu ứng **đảo nhiệt đô thị**.\n\n'
                    'Nói với học sinh: người soát vé rạp phim có danh sách ghế trống. Khách tới thì đưa ghế đầu tiên còn trống, rồi gạch ghế đó đi.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 24, 'moTa': 'Đặt đúng ít nhất ba bộ phận (24 điểm)'}],
        'sao': [
            {'moTa': 'Đặt đúng ít nhất ba bộ phận'},
            {'moTa': 'Đủ cả hai công viên', 'dieuKien': du},
            {'moTa': 'Đủ cả hai công viên, có vòng lặp và biến đếm, xe về trạm ở cuối lối đi',
             'dieuKien': du + [CAN_LAP, W.can(['math_change'], 'tăng biến', 'change variable'), {'loai': 'dungTrongVung', 'vung': 'tram'}]},
        ],
        'goiY': ['Thử xếp bằng tay sáu tờ giấy màu. Gặp tờ xanh lá thứ ba, bạn đặt vào ô nào? Bạn đã phải nhớ điều gì?',
                 {'noiDung': 'Làm trọn **một bộ phận** trước đã, rồi mới nghĩ tới cả sáu. Để biết ô nào còn trống, robot cần hai thứ: một **bảng ghi** những ô dành cho từng loại, và cách biết loại đó đã dùng tới dòng nào của bảng. Hồ và cây dùng chung một bảng, một số đếm được không?',
                  'moSauLanThu': 2},
                 {'noiDung': 'Vật không đi theo xe? Lúc tới gần vật thì lồng phải ở trên cao, trùm xuống rồi xe mới lùi. Thả đúng ô rồi mà vật vẫn chạy khỏi ô? Vật vừa thả nằm ngay **trước mũi xe**: xe đi tới thì chuyện gì xảy ra? Hai cây rơi vào một ô? Xem số đếm của loại đó có đổi sau mỗi lần đặt không. Đặt lệch cột? Lấy cột cần tới so với cột xe đang đứng, rồi mới đổi ra xentimét.',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 300,
    }, {
        'tenXe': 'Xe dựng công viên: lồng và cảm biến màu',
        'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa phân biệt hồ với cây. Con quay giúp bốn lần quay 90° khép đúng một vòng.',
        'xe': W.xe_long('#2e7d32', True), 'chuongTrinh': ct,
        'giaiThichCode': 'Hai danh sách ghi các ô dành cho hồ và cho cây. Hai biến đếm cho biết lấy mục thứ mấy, nên hai vật cùng loại không bao giờ vào chung một ô.',
        'sao': 3,
    })


# ---------- Junior 2. Phủ xanh khu nhà: khối có tham số, thứ tự việc ----------
def phu_xanh():
    san = 'wro-2024-khu-nha'
    COT, YX, YB = [-70, -25, 20], -55, -35
    YS = [0, 20, 49]                                # tâm ô đặt chậu ở ba nhà
    XN, YC = COT[2], 36                             # nhà có cửa: tâm x, tâm y của cửa
    v = nen_co(200, 170)
    v.hop(0, YX, 200, 26, (206, 208, 212))
    v.hop(78, 0, 24, 130, (206, 208, 212))
    for c, y in zip(COT, YS):
        v.hop(c, (YX + y) / 2, 14, y - YX, (226, 220, 206))
        v.hop(c, YB, 10, 10, (250, 214, 90))
    for c, y in zip(COT[:2], YS):
        v.hop(c, y, 21, 21, (120, 124, 132))
        v.hop(c, y, 18, 18, (176, 180, 188))
    v.hop(XN, 49, 28, 24, (176, 180, 188))
    v.hop(XN + 13, YC, 56, 5, (150, 122, 96))
    san_phang(san, 'Khu nhà cần cây xanh', 'Ba chậu cây ở hàng dưới, mỗi chậu thẳng cột với một ngôi nhà. Hai chung cư có sân xám phía trước. Ngôi nhà thứ ba có cửa trượt đang mở, cửa nằm bên phải lối vào. Sân 200 cm × 170 cm có tường.', v.im, 0.2)
    chau = {'mass': 25, 'friction': 0.5, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.8}
    vat = [dict(hop(c, YB, 5.5, 5.5, 4, '#22A045', dict(chau)), ten='chậu cây %d' % (i + 1), tenEn='plant pot %d' % (i + 1)) for i, c in enumerate(COT)]
    vat.append(dict(hop(XN + 27, YC, 26, 4, 7, '#F97316', {'mass': 30, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.4, 'dampAngular': 0.9}), ten='cửa trượt', tenEn='sliding door'))
    vat += [dict(hop(c, y + 20, 20, 12, h, m, {'mass': 100, 'friction': 0.8, 'restitution': 0}), ten='chung cư %d' % (i + 1), tenEn='apartment block %d' % (i + 1))
            for i, (c, y, h, m) in enumerate(((COT[0], YS[0], 22, '#D8B08C'), (COT[1], YS[1], 26, '#9DB4C0')))]
    vat += [hang_rao(-47.5, -8, 'hàng rào', 'fence', 2, 20)]
    tuong = '#F3E3C8'
    vat += [hop(XN - 13, 50, 2, 23, 10, tuong), hop(XN + 13, 50, 2, 23, 10, tuong), hop(XN, 62.5, 28, 2, 10, tuong)]
    vg = {'san1': vung(COT[0], YS[0], 18, ten='sân chung cư 1', tenEn='yard 1', an=True), 'san2': vung(COT[1], YS[1], 18, ten='sân chung cư 2', tenEn='yard 2', an=True),
          'nha': vung(XN, 50, 24, 23, ten='trong nhà', tenEn='inside the house', an=True), 'khung': vung(XN, YC, 9, 6, ten='khung cửa', tenEn='doorway', an=True)}
    diem = [{'vatThe': i, 'vung': k, 'diem': 10} for i, k in enumerate(('san1', 'san2', 'nha'))] + [{'vatThe': 3, 'vung': 'khung', 'diem': 10}]
    # giao xong chậu 3 xe nhìn lên ở x = 65, đi sang phải 13 nữa cho trục bánh tới x = 78
    ct = [['toc', 60], ['goi', 'giao cây', 40], ['goi', 'giao cây', 60], ['goi', 'giao cây', 89],
          ['phai', 90], ['di', 13], ['trai', 90], ['di', 91], ['trai', 90], ['di', 31],
          ['dinhNghia', 'giao cây', [['di', BIEN('quãng')], ['lui', BIEN('quãng')], ['phai', 90], ['di', 45], ['trai', 90]], ['quãng']]]
    du = [{'loai': 'diemToiThieu', 'diem': 40, 'moTa': 'Ba chậu đúng chỗ, cửa đã đóng (40 điểm)'}]
    W.luu_wro(NAM, 'j', 2, 'phu-xanh-khu-nha', san, {
        'tieuDe': 'Phủ xanh khu nhà', 'tieuDeEn': 'Greening the houses', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': COT[0], 'y': YX, 'goc': 0}, 'vatThe': vat, 'vung': vg, 'diemSo': diem,
        'hienTiaDo': False, 'soDo': ['quangDuong', 'thoiGian'],
        'deBai': 'Ba ngôi nhà đang chờ **chậu cây xanh**. Hãy đẩy chậu 1 và chậu 2 vào **sân xám** trước hai chung cư, đẩy chậu 3 vào **trong nhà**. Sau đó **đóng cửa trượt** (màu cam) lại để giữ mát. Mỗi việc được **10 điểm**.\n\n'
                 'Đừng làm xê dịch hai **chung cư** và **hàng rào** trắng.\n\n'
                 '**Số đo**: ba cột cách nhau **45 cm**, xe đứng dưới cột 1. Tâm ba chậu cách trục bánh xe **20 cm**. Tính từ trục bánh xe lên tới tâm chỗ đặt: sân 1 là **55 cm**, sân 2 là **75 cm**, trong nhà là **104 cm**. Mũi xe ở trước trục bánh **13 cm**, nửa bề dày chậu khoảng **2,5 cm**. **Trục bánh** là đường nối hai bánh xe; khối "đi tới" đưa trục bánh đi đúng quãng bạn ghi.\n\n'
                 '**Cửa trượt** không có khối riêng để đóng, xe phải dùng mũi đẩy nó. Cửa dài **26 cm**, đang nằm ở bên phải lối vào. Đẩy cửa sang **trái** thêm **26 cm** là kín. Hàng cửa ở phía trên hàng xe xuất phát **91 cm**. Đầu bên phải của cửa ở bên phải cột 3, cách **40 cm**.\n\n'
                 'Việc nào phải làm sau cùng? Vì sao?',
        'nguyenLi': '**Một việc, nhiều con số.** Giao ba chậu là một việc làm ba lần, chỉ khác quãng đường. Nó giống hàm f(x): cùng một quy tắc, x khác nhau thì kết quả khác nhau. Quãng xe đi luôn ngắn hơn khoảng cách tới chỗ đặt, vì mũi xe và nửa chậu cây đã nằm sẵn ở phía trước trục bánh.\n\n'
                    '**Thứ tự quan trọng.** Đóng cửa trước thì chậu không vào được. Việc "cây ở trong nhà" là **điều kiện cần** của việc "đóng cửa". Kĩ sư vẽ các mối phụ thuộc như vậy thành sơ đồ trước khi lên lịch thi công.\n\n'
                    '**Đẩy đúng trục.** Mũi xe đẩy vào đầu cửa, đường của lực đi qua **trọng tâm** nên cửa trượt thẳng. Đẩy lệch thì lực có cánh tay đòn, sinh ra **mômen** làm cửa xoay ngang. Đẩy chậu cây cũng vậy: mũi xe phải chạm đúng giữa chậu.\n\n'
                    '**Cây làm mát nhà thế nào?** Tán lá che nắng, và lá **thoát hơi nước**. Mỗi gam nước bay hơi lấy đi khoảng **2400 J** nhiệt từ lá và không khí. Đóng cửa thì chặn **đối lưu**, không khí nóng bên ngoài không tràn vào.\n\n'
                    'Nói với học sinh: cất đồ ăn vào tủ lạnh rồi mới đóng cửa tủ. Không ai làm ngược lại, và cũng không ai quên bước đóng cửa.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 20, 'moTa': 'Làm xong ít nhất hai việc (20 điểm)'}],
        'sao': [
            {'moTa': 'Làm xong ít nhất hai việc'},
            {'moTa': 'Xong cả bốn việc, chung cư và hàng rào còn nguyên', 'dieuKien': du + [{'loai': 'vatTheConNguyen', 'vatThe': [4, 5, 6]}]},
            {'moTa': 'Xong cả bốn việc, có khối tự tạo, tối đa 17 khối', 'dieuKien': du + [W.CAN_KHOI_RIENG, khoi_toi_da(17)]},
        ],
        'goiY': ['Cất đồ ăn vào tủ lạnh rồi đóng cửa tủ: đổi thứ tự được không? Ba lần giao chậu cây giống nhau ở đâu, khác nhau ở con số nào?',
                 {'noiDung': 'Đề cho khoảng cách từ **trục bánh** tới **tâm** chỗ đặt. Nhưng phần nào của xe chạm vào chậu, và chạm vào phần nào của chậu? Vẽ xe và chậu nhìn từ trên xuống rồi tính quãng xe phải đi.',
                  'moSauLanThu': 2},
                 {'noiDung': 'Cửa không nhúc nhích hoặc xoay ngang? Xe phải đẩy vào đầu bên phải của cửa. Vậy trước khi đẩy, xe phải đứng bên nào của cửa, mũi xe chỉ về phía nào? Từ lúc giao xong chậu 3, xe đang ở cột nào? Nên sang ngang trước hay đi lên trước để không vướng ngôi nhà?',
                  'moSauLanThu': 4}],
        'thoiGianToiDa': 150,
    }, {
        'tenXe': 'Xe đẩy chậu cây mũi phẳng', 'giaiThichXe': 'Không cần cánh tay, chỉ dùng thanh ngang ở mũi để đẩy chậu và đẩy cửa. Con quay giữ cho xe đi thẳng, đẩy đúng giữa vật.',
        'xe': W.xe_mui_phang('#ef6c00'), 'chuongTrinh': ct,
        'giaiThichCode': 'Khối "giao cây" nhận quãng đường làm tham số, gọi ba lần với ba con số. Giao xong cả ba chậu, xe mới vòng sang phải đẩy cửa trượt đóng lại.',
        'sao': 3,
    })


for f in (thu_hoach, tuoi_rau, cong_vien, phu_xanh):
    f()
