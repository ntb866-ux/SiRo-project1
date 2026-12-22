# Sinh bài "Kiểm tra ba mối hàn bằng cánh tay" (chặng 11-nhiem-vu-tham-hiem): sân, tệp bài, code mẫu.
# Chạy: python3 scripts/san/tao-bai-kiem-tra-moi-han.py
#
# Ý tưởng từ thử thách Sensabot trong giáo trình của CMU Robotics Academy (dừng ở ba vạch, hạ rồi nâng tay, lùi về).
# Chỉ giữ tinh thần: sân, số đo, luật chấm, cốt truyện và lời đề là thiết kế riêng của Sân Robot Ảo.
#
# Tọa độ cm, gốc ở tâm sân, y lên trên, góc 0 = mũi xe chỉ lên. Vị trí xe = điểm giữa hai bánh.
import json, os
from PIL import Image, ImageDraw

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'san-robot-ao')
MA, SAN = '11-nhiem-vu-tham-hiem/11-kiem-tra-ba-moi-han', 'duong-ong-dan-khi'
PX, RONG, DAI = 5, 160, 260
MAT = 12.35                 # mắt dò line dưới mũi nằm trước điểm giữa hai bánh
Y_XE = -105                 # chỗ xuất phát
Y_VACH0 = Y_XE + MAT        # vạch xuất phát nằm ngay dưới mắt dò line lúc đầu
DAY_VACH = 3
CACH_MOI = 7                # tâm mối hàn ở phía trước tâm vạch
BAN = [(-45, 5, 65), (-55, -10, 50), (-35, 20, 60), (-50, 12, 48), (-40, -2, 70)]


def luu(thu, du_lieu):
    with open(os.path.join(GOC, thu, MA + '.json'), 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def o(x, y, rong, dai, **k):
    d.rectangle([(RONG / 2 + x - rong / 2) * PX, (DAI / 2 - y - dai / 2) * PX, (RONG / 2 + x + rong / 2) * PX, (DAI / 2 - y + dai / 2) * PX], **k)


# Nền sáng (kênh màu lớn nhất ≥ 200) để mắt hồng ngoại chỉ thấy tối ở vạch đen
anh = Image.new('RGB', (RONG * PX, DAI * PX), (226, 222, 212))
d = ImageDraw.Draw(anh)
for k in range(-120, 121, 40):
    o(0, k, RONG, 0.4, fill=(212, 207, 196))
for x, mau in ((0, (184, 200, 214)), (0.8, (206, 220, 232)), (2.2, (232, 240, 246))):      # ống thép bóng, dọc giữa sân
    o(x, 0, 18 - 6 * x, DAI, fill=mau)
o(0, Y_XE, 26, 14, outline=(37, 99, 205), width=PX)
o(0, Y_VACH0, 30, DAY_VACH, fill=(20, 20, 20))
thu_muc = os.path.join(GOC, 'san', SAN)
os.makedirs(thu_muc, exist_ok=True)
anh.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
with open(os.path.join(thu_muc, 'world.json'), 'w', encoding='utf-8') as f:
    json.dump({
        'worldName': 'custom', 'tenSan': 'Đường ống dẫn khí',
        'moTaSan': 'Sân 160 cm × 260 cm. Một ống thép chạy dọc giữa sân. Trên ống có vạch đen báo trước từng mối hàn, vạch dưới cùng là vạch xuất phát.',
        'options': {
            'imageURL': 'san-robot-ao/san/%s/nen.png' % SAN, 'groundType': 'box', 'imageScale': 2,
            'uScale': 1, 'vScale': 1, 'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5,
            'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0,
            'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
        },
    }, f, ensure_ascii=False, indent=2)
    f.write('\n')


def tam(x, y, rong, dai, mau, cao=0.1, ten=None):
    v = {'type': 'box', 'position': [x, round(y, 2), cao / 2], 'size': [rong, dai, cao], 'color': mau,
         'physicsOptions': False, 'castShadows': False, 'receiveShadows': False}
    if ten:
        v['ten'], v['tenEn'] = ten
    return v


# Vật 0–2 của mỗi phiên bản: ba mối hàn; vật 3–5: ba vạch đen
bien_the = [{'vatThe': [tam(0, y + CACH_MOI, 9, 8, '#F59E0B', ten=('mối hàn số %d' % (i + 1), 'weld %d' % (i + 1))) for i, y in enumerate(b)]
                       + [tam(0, y, 30, DAY_VACH, '#141414') for y in b]} for b in BAN]
khoi = lambda loai, ten, ten_en: {'loai': 'dungKhoi', 'khoi': loai, 'tenKhoi': ten, 'tenKhoiEn': ten_en}
luu('thu-thach', {
    'tieuDe': 'Kiểm tra ba mối hàn bằng cánh tay', 'tieuDeEn': 'Inspect three welds with the arm', 'thuTu': 660,
    'san': SAN, 'anhBai': 'san/%s/thumb.png' % SAN, 'robot': 'co-ban', 'cheDo': 'nang-cao',
    'viTriBatDau': {'x': 0, 'y': Y_XE, 'goc': 0},
    'vung': {'nha': {'x': 0, 'y': Y_XE, 'rong': 26, 'dai': 14, 'ten': 'chỗ xuất phát', 'tenEn': 'the start box', 'an': True}},
    'vatThe': [], 'bienThe': bien_the, 'thoiGianToiDa': 120,
    'deBai': ('Một ống dẫn khí có **ba mối hàn** cần kiểm tra. Hãy cho xe chạy dọc ống:\n\n'
              '- Thấy **vạch đen** thì dừng: mối hàn màu cam ở ngay dưới đầu cánh tay.\n'
              '- **Hạ tay** xuống mối hàn, giữ yên **1 giây** để đo, rồi **nâng tay** lên. Đo xong, mối hàn chuyển sang màu xanh lá.\n'
              '- Kiểm tra đủ ba mối thì **chạy lùi** về chỗ xuất phát.\n\n'
              'Mỗi lần bấm Chạy, các mối hàn nằm ở chỗ khác, nên không đo sẵn quãng đường được.\n\n'
              'Cánh tay là động cơ cổng **C**: góc **0** là hạ xuống nằm ngang, góc **60** là nâng cao. Lúc đầu tay đang hạ. '
              'Xe có một **mắt dò line** ở mũi. Lúc xuất phát mắt nằm ngay trên **vạch xuất phát**, cũng là một vạch đen.'),
    'nguyenLi': ('**Tuần tự: xong việc này mới tới việc kia.** Tay chỉ hạ khi xe đã đứng yên, và xe chỉ chạy khi tay đã nâng. '
                 'Khối "quay động cơ tới góc" đợi tay tới nơi rồi mới chuyển sang khối kế tiếp.\n\n'
                 '**Khối tự tạo.** Hạ tay, đợi, nâng tay luôn đi với nhau. Gom lại thành một khối tên "kiểm tra" thì chương trình chính đọc như lời nói, '
                 'và muốn sửa thời gian đo chỉ phải sửa một chỗ.\n\n'
                 '**Đếm vạch thay cho nhớ quãng đường.** Lúc đi, xe gặp 3 vạch. Lúc về cũng gặp đúng 3 vạch: vạch 2, vạch 1, vạch xuất phát. '
                 'Đếm vạch thì không cần biết chúng cách nhau bao xa.\n\n'
                 '**Mô-men lực.** Trọng lượng của tay kéo tay quay xuống. Tay nằm ngang thì cánh tay đòn dài nhất nên động cơ phải gắng nhất, '
                 'nâng lên cao thì cánh tay đòn ngắn lại và nhẹ hơn.\n\n'
                 '**Ngoài đời.** Robot kiểm tra ống thép từ hoá thành ống rồi đo từ trường. Chỗ có vết nứt, đường sức từ bị lệch ra ngoài và cảm biến nhận thấy. '
                 'Trên sân ảo, xe chỉ làm động tác đo.\n\n'
                 'Nói với học sinh: bác sĩ khám từng bạn, dừng trước một bạn, đặt ống nghe, nghe xong nhấc lên rồi mới bước sang bạn kế. Không ai vừa đi vừa kéo ống nghe.'),
    'mucTieu': [{'loai': 'kiemTraBangTay', 'vatThe': [0, 1, 2], 'banKinh': 5, 'goc': 10, 'giay': 0.8, 'moTa': 'Hạ tay đo đủ ba mối hàn'},
                {'loai': 'dungTrongVung', 'vung': 'nha'}],
    'sao': [
        {'moTa': 'Đo đủ ba mối hàn rồi về chỗ xuất phát'},
        {'moTa': 'Không kéo lê tay, không chạm tường, xong trong 60 giây',
         'dieuKien': [{'loai': 'khongKeoLeTay', 'goc': 30}, {'loai': 'khongChamTuong'}, {'loai': 'thoiGianDuoi', 'giay': 60}]},
        {'moTa': 'Dùng vòng lặp và khối tự tạo, tối đa 17 khối lệnh',
         'dieuKien': [khoi(['controls_repeat_ext', 'controls_repeat', 'controls_whileUntil', 'sra_lap_mai'], 'lặp lại', 'a loop'),
                      khoi(['procedures_callnoreturn', 'procedures_callreturn'], 'khối tự tạo', 'your own block'), {'loai': 'soKhoiToiDa', 'khoi': 17}]},
    ],
    'goiY': [
        'Làm mối hàn đầu tiên trước: nâng tay, chạy tới vạch, dừng, hạ tay, đợi, nâng tay. Trong các việc đó, việc nào lặp lại y hệt ở mối thứ hai?',
        {'noiDung': ('Lúc xuất phát, và cả sau khi đo xong, mắt vẫn đang nằm trên vạch đen. Hãy **đi tới 6** cho mắt chắc chắn ra khỏi vạch cũ, '
                     'rồi mới **chạy tới mãi** và **chờ đến khi** độ sáng < 50.'), 'moSauLanThu': 1},
        {'noiDung': ('Tạo khối **kiểm tra**: quay động cơ C tới góc 0, đợi 1 giây, quay động cơ C tới góc 60. '
                     'Phần đi: **lặp lại 3 lần** { đi tới 6; chạy tới mãi; chờ độ sáng < 50; dừng; kiểm tra }.'), 'moSauLanThu': 2},
        {'noiDung': 'Phần về giống phần đi nhưng chạy lùi và không cần kiểm tra: **lặp lại 3 lần** { lùi 6; chạy lùi mãi; chờ độ sáng < 50; dừng }.', 'moSauLanThu': 3},
    ],
})
TOI_VACH = [['cho', ['<', ['sang', 'GIUA'], 50]], ['dung']]
luu('code-mau', {
    'bai': MA, 'tenXe': 'Xe kiểm tra ống có cánh tay đo',
    'giaiThichXe': 'Cánh tay một đoạn ở mũi, động cơ cổng C nâng hạ, đầu tay mang nam châm điện làm đầu đo. Mắt dò line dưới mũi thấy vạch đen. Con quay giữ xe chạy thẳng cả lúc tới lẫn lúc lùi.',
    'xe': {'sa': [], 'duoi': [{'loai': 'doLine', 'x': 0}], 'gam': [], 'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}],
           'co': {'loai': 'tay', 'doan': 1, 'dau': 'namCham'}, 'son': {'khung': '#f57c00'}},
    'chuongTrinh': [['dongCoToi', 'C', 50, 60],
                    ['lap', 3, [['di', 6], ['chay'], *TOI_VACH, ['goi', 'kiểm tra']]],
                    ['lap', 3, [['lui', 6], ['chayLui'], *TOI_VACH]],
                    ['dinhNghia', 'kiểm tra', [['dongCoToi', 'C', 50, 0], ['nghi', 1], ['dongCoToi', 'C', 50, 60]]]],
    'giaiThichCode': ('Nâng tay trước khi chạy. Ba lần: ra khỏi vạch cũ, chạy tới vạch kế, dừng, gọi khối "kiểm tra" (hạ tay, đợi 1 giây, nâng tay). '
                      'Rồi chạy lùi qua ba vạch là về đúng vạch xuất phát.'),
    'sao': 3,
})
print('Đã sinh bài kiểm tra ba mối hàn')
