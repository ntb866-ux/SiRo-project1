# Sinh 2 bài tập ngắn đứng đầu chặng 11 "Luyện đề WRO": lấy rồi thả một vật bằng lồng; nhìn màu rồi mới chọn chỗ thả.
# Lí do: học sinh ảo làm 22 bài WRO đầu hay kẹt ở quãng 17 cm từ trục bánh tới tâm lồng và quên giơ lồng (docs/bai-wro-khoi-dong.md).
# Chạy: python3 scripts/san/tao-bai-wro-khoi-dong.py   (cần Pillow, node, phông DejaVu)
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import importlib.util, os

_dd = importlib.util.spec_from_file_location('wro', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wro_chung.py'))
W = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(W)
Ve, vung, san_phang, tron, net, tru, GIO, HA = W.Ve, W.vung, W.san_phang, W.tron, W.net, W.tru, W.GIO, W.HA
DO, LAM = '#DC2626', '#2563EB'
TOI = (44, 44, 50)      # nền dưới vật phải tối thì cảm biến màu nhìn xa mới đọc đúng


def ba_muc(mot, hai, ba):
    """Ba mức gợi ý, xem docs/huong-dan-them-bai.md mục 3b."""
    return [mot, {'noiDung': hai, 'moSauLanThu': 2}, {'noiDung': ba, 'moSauLanThu': 4}]


def luu(so, ten, san, bai, mau):
    k = W.k
    for thu in ('thu-thach', 'code-mau'):
        os.makedirs(os.path.join(k.k.GOC, thu, W.CHANG), exist_ok=True)
    k.luu_bai('%s/00-tap-%d-%s' % (W.CHANG, so, ten), san, dict(bai, thuTu=so), mau)


# ---------- Tập 1. Lấy một vật, thả một vật ----------
def chau_cay():
    san, YX, YC, YN = 'wro-tap-chau-cay', -60, 27, -13      # ô nắng nằm giữa xe và chậu: phải trùm lồng rồi lùi, húc chậu tới không qua được
    v = Ve(110, 170, (238, 236, 228))
    v.hop(0, 0, 26, 170, (222, 222, 224))
    v.hop(0, YC, 12, 12, (150, 120, 90))
    v.hop(0, YN, 24, 24, (214, 160, 20))
    v.hop(0, YN, 20, 20, (255, 236, 150))
    san_phang(san, 'Hiên nhà có nắng', 'Lối đi thẳng ở giữa sân. Chậu cây đứng trên ô nâu. Giữa xe và chậu cây là ô nắng màu vàng rộng 20 cm. Sân 110 cm × 170 cm có tường.', v.im, 0.2)
    chau = tru(0, YC, 4.6, 3.6, '#15803D', W.KEO_DUOC, ('chậu cây', 'plant pot'))
    luu(1, 'dua-chau-cay-ra-nang', san, {
        'tieuDe': 'Đưa chậu cây ra nắng', 'tieuDeEn': 'Move the plant into the sun', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': YX, 'goc': 0}, 'vatThe': [chau],
        'vung': {'nang': vung(0, YN, 20, ten='ô nắng', tenEn='sunny square', an=True), 'cho': vung(0, YX, 14, ten='chỗ xuất phát', tenEn='start', an=True)},
        'hienTiaDo': False, 'soDo': ['tien', 'thoiGian'],
        'deBai': 'Chậu cây đang ở trong bóng râm. Hãy kéo nó **ngược về phía xe**, tới **ô nắng** màu vàng rồi để nó lại đó.\n\n'
                 'Bài này tập **một việc**: lấy một vật và thả một vật. Mọi thứ nằm trên một đường thẳng, xe không cần quay.\n\n'
                 '**Số đo**: lúc xuất phát, **lồng** ở mũi xe cách chậu cây **70 cm**. Ô nắng nằm giữa xe và chậu cây, cách chậu cây **40 cm**. Xe đi bao nhiêu thì lồng đi bấy nhiêu.\n\n'
                 'Xe có **cánh tay mang lồng**, động cơ cổng **C**: góc **80** là giơ, góc **0** là hạ. Lồng dùng như cái cốc úp lên viên bi:\n\n'
                 '**Lồng giơ**: xe đi qua phía trên vật, không đụng vật. **Lồng hạ khi vật nằm ngay dưới**: vật bị nhốt trong lồng, xe đi đâu vật theo đó. **Lồng hạ mà chưa có vật**: đi tới thì chỉ húc vật ra xa hơn.\n\n'
                 'Lúc xuất phát, lồng đang **hạ**.',
        'nguyenLi': '**Hai điểm trên cùng một chiếc xe.** Trục bánh và lồng gắn cứng vào nhau, nên lúc nào cũng cách nhau đúng một quãng. Xe đi thẳng bao nhiêu thì mọi điểm trên xe đi bấy nhiêu, đó là **chuyển động tịnh tiến**.\n\n'
                    '**Lồng làm chậu đi theo thế nào?** Lồng không nhấc chậu lên. Thành lồng chạm vào chậu và **đẩy** nó, thắng **lực ma sát** của mặt sàn. Lồng giơ lên thì không còn gì đẩy, ma sát giữ chậu đứng yên.\n\n'
                    'Nói với học sinh: úp cái cốc lên viên bi rồi trượt cốc trên bàn, bi đi theo cốc. Nhấc cốc lên thì bi ở lại. Cốc úp sẵn xuống bàn rồi mới tới gần thì chỉ húc bi văng ra.',
        'mucTieu': [{'loai': 'vatTheTrongVung', 'vatThe': [0], 'vung': 'nang', 'moTa': 'Chậu cây nằm trong ô nắng'}],
        'sao': [
            {'moTa': 'Chậu cây nằm trong ô nắng'},
            {'moTa': 'Để chậu lại rồi đưa xe về chỗ xuất phát', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'cho'}]},
            {'moTa': 'Về chỗ xuất phát, tối đa 7 khối', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'cho'}, W.khoi_toi_da(7)]},
        ],
        'goiY': ba_muc('Lấy cái cốc và viên bi ra thử: muốn úp được cốc lên bi thì lúc đưa cốc tới gần, cốc phải ở trên cao hay sát mặt bàn? Cái lồng của xe lúc xuất phát đang ở đâu?',
                       'Vẽ một đường thẳng ra giấy, chấm chỗ cái lồng, chỗ ô nắng và chỗ chậu cây lúc xuất phát. Lồng phải ở đúng chỗ nào thì mới hạ xuống được? Khi lồng đã chụp chậu rồi thì hai thứ đi cùng nhau, vậy phải đi về phía nào, bao xa?',
                       'Cho xe dừng ngay trước khi chụp rồi nhìn từ trên xuống: chậu nằm giữa lồng, còn ở phía trước, hay đã lọt ra sau? Chậu bị húc đi thì lồng đang ở quá thấp. Chậu vượt qua ô nắng rồi theo xe về luôn thì xe quên làm việc gì khi tới nơi?'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe mang lồng', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C.',
        'xe': W.xe_long('#15803d'),
        'chuongTrinh': [GIO, ['di', 70], HA, ['lui', 40], GIO, ['lui', 30]],
        'giaiThichCode': 'Giơ lồng rồi đi 70 cm thì lồng ở ngay trên chậu. Chụp xong thì lùi 40 cm là chậu vào ô nắng. Thả rồi lùi thêm 70 − 40 = 30 cm là về chỗ cũ.',
        'sao': 3,
    })


# ---------- Tập 2. Nhìn màu rồi mới chọn chỗ thả ----------
def buu_kien():
    san, YK, YD, YL = 'wro-tap-buu-kien', 50, 90, -55
    v = Ve(110, 230, (232, 234, 238))
    v.hop(0, 0, 26, 230, (214, 216, 222))
    v.hop(0, YK, 40, 34, TOI)
    for y, dam, nhat in ((YD, (200, 40, 40), (252, 214, 210)), (YL, (37, 99, 235), (206, 222, 252))):
        v.hop(0, y, 24, 24, dam)
        v.hop(0, y, 20, 20, nhat)
    san_phang(san, 'Trạm bưu kiện', 'Lối đi thẳng ở giữa sân. Bưu kiện đứng trên nền tối phía trước xe. Ô đỏ ở xa hơn, ô xanh dương ở phía sau xe. Sân 110 cm × 230 cm có tường.', v.im, 0.2)
    ban = [{'vatThe': [tru(0, YK, 4.6, 3.6, m, W.KEO_DUOC, ten)], 'diemSo': [{'vatThe': 0, 'vung': o, 'diem': 10}]}
           for m, ten, o in ((DO, ('bưu kiện đỏ', 'red parcel'), 'oDo'), (LAM, ('bưu kiện xanh dương', 'blue parcel'), 'oXanh'))]
    luu(2, 'buu-kien-di-duong-nao', san, {
        'tieuDe': 'Bưu kiện đi đường nào?', 'tieuDeEn': 'Which way does the parcel go?', 'cheDo': 'nang-cao',
        'viTriBatDau': {'x': 0, 'y': 0, 'goc': 0}, 'vatThe': [], 'bienThe': ban, 'diemSo': ban[0]['diemSo'],
        'vung': {'oDo': vung(0, YD, 20, ten='ô đỏ', tenEn='red square', an=True), 'oXanh': vung(0, YL, 20, ten='ô xanh dương', tenEn='blue square', an=True),
                 'cho': vung(0, 0, 14, ten='chỗ xuất phát', tenEn='start', an=True)},
        'hienTiaDo': False, 'soDo': ['mauGiua', 'tien', 'thoiGian'],
        'deBai': 'Trước mặt xe có **một bưu kiện**. Bưu kiện **đỏ** thì đưa tới **ô đỏ** ở phía trước. Bưu kiện **xanh dương** thì đưa về **ô xanh dương** ở phía sau xe.\n\n'
                 'Mỗi lần bấm Chạy, màu bưu kiện có thể **khác lần trước**. Cùng một chương trình phải làm đúng với cả hai màu, nên hãy chạy vài lần để thử.\n\n'
                 '**Số đo** (tính từ **trục hai bánh** lúc xuất phát): bưu kiện ở phía trước **50 cm**, tâm ô đỏ ở phía trước **90 cm**, tâm ô xanh dương ở phía sau **55 cm**.\n\n'
                 'Xe mang lồng như bài trước (cổng **C**: 80 là giơ, 0 là hạ; lúc xuất phát lồng đang hạ). Lồng không nằm ở trục bánh mà ở **phía trước** trục bánh **17 cm**, nên lồng luôn tới nơi sớm hơn trục bánh 17 cm. Đầu tay có thêm **cảm biến màu** nhìn về phía trước. Nó chỉ thấy rõ màu khi bưu kiện cách trục bánh **26 cm**, đứng xa quá thì không nhận ra màu nào.',
        'nguyenLi': '**Vì sao phải tới gần mới biết màu?** Cảm biến chiếu ánh sáng ra rồi đo phần dội về. Vật đỏ **phản xạ** nhiều ánh sáng đỏ, vật xanh dương phản xạ nhiều ánh sáng xanh. Ở xa, chùm sáng loe rộng, phần lớn chiếu vào nền chứ không vào vật, nên cảm biến đo lẫn màu của nền.\n\n'
                    '**Biết rồi mới quyết định.** Xe chỉ biết màu vào đúng lúc nó hỏi cảm biến. Hỏi khi còn xa thì câu trả lời sai, và chương trình đi theo câu trả lời sai đó.\n\n'
                    'Nói với học sinh: nhận thư thì đọc địa chỉ trước rồi mới chọn đường đi. Đứng cách phong bì mười bước thì chưa đọc được chữ.',
        'mucTieu': [{'loai': 'diemToiThieu', 'diem': 10, 'moTa': 'Bưu kiện nằm trong ô cùng màu'}, {'loai': 'dungCamBien', 'toiThieu': 1, 'moTa': 'Chương trình có hỏi cảm biến màu'}],
        'sao': [
            {'moTa': 'Bưu kiện nằm trong ô cùng màu, có dùng cảm biến màu'},
            {'moTa': 'Xong việc thì xe về chỗ xuất phát', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'cho'}]},
            {'moTa': 'Về chỗ xuất phát, tối đa 15 khối', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'cho'}, W.khoi_toi_da(15)]},
        ],
        'goiY': ba_muc('Bạn là người đưa thư. Bạn đọc màu bưu kiện **trước** hay **sau** khi chọn đường đi? Lúc xe mới xuất phát, nó đã đứng đủ gần để đọc màu chưa?',
                       'Kể thành lời hai câu chuyện: một câu cho bưu kiện đỏ, một câu cho bưu kiện xanh dương. Đoạn đầu hai câu giống nhau tới lúc nào? Muốn tới ô ở phía sau, mũi xe phải nhìn về đâu thì lồng mới tới được đó?',
                       'Màu này đúng, màu kia sai? Chạy vài lần, ghi lại từng màu rồi chỉ sửa đường đi của màu sai. Màu nào cũng đi cùng một đường thì xem bảng số đo: đúng lúc xe hỏi, dòng màu đang hiện gì?'),
        'thoiGianToiDa': 90,
    }, {
        'tenXe': 'Xe mang lồng và cảm biến màu', 'giaiThichXe': 'Cánh tay ở mũi mang lồng hình chữ U, động cơ cổng C. Cảm biến màu nhìn xa thấy vật trước khi lồng trùm lên.',
        'xe': W.xe_long('#b45309', True),
        'chuongTrinh': [GIO, ['di', 24], ['neu', ['mau', 'GIUA', 'RED'],
                                         [['di', 9], HA, ['di', 40], GIO, ['lui', 73]],
                                         [['di', 9], HA, ['lui', 33], ['phai', 180], ['di', 38], GIO, ['lui', 38]]]],
        'giaiThichCode': 'Đi 24 cm thì bưu kiện cách trục bánh 26 cm, đủ gần để đọc màu. Đỏ thì chụp rồi đi tiếp 40 cm. Xanh dương thì chụp, lùi về chỗ xuất phát, quay lại phía sau, đi 55 − 17 = 38 cm rồi thả.',
        'sao': 3,
    })


chau_cay()
buu_kien()
