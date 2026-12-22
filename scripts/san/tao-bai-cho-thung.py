# Sinh bài "Chở thùng theo vạch" (chặng 7): lấy thùng, dò line, thả thùng ở cuối đường. Gồm sân, tệp bài, code mẫu.
# Chạy: python3 scripts/san/tao-bai-cho-thung.py
# Quy ước: cm, gốc tâm sân, y lên trên, hướng 0 = lên, quay phải góc tăng.
import json, math, os
from PIL import Image, ImageDraw

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'san-robot-ao')
CHANG, TEN, SAN = '09-do-line-nang-cao', 'cho-thung-theo-vach', 'xuong-cho-thung'
PX, SS = 5, 4                                 # điểm ảnh mỗi cm (imageScale 2), vẽ to gấp 4 rồi thu nhỏ cho mịn
RONG, DAI, VACH = 240, 200, 3
NEN, DEN, CAM, XANH = (250, 250, 248), (20, 20, 20), (253, 226, 196), (37, 99, 205)
XP = (-90, -80)                               # chỗ xuất phát, cũng là đầu vạch
Y_THUNG = -23                                 # thùng cách trục bánh lúc đầu 57 cm
LAY = Y_THUNG - XP[1] - 17                    # lồng hạ xuống trùm vật cách trục bánh 17 cm
DUONG = [('thang', 120), ('cua', 30, 90), ('thang', 30), ('cua', 30, 90), ('thang', 40), ('cua', 30, -90), ('thang', 40)]
NGUONG, V, LAI = 50, 40, (45, -10)            # ngưỡng đen/trắng, tốc độ thẳng (%), bánh ngoài/bánh trong lúc sửa lái


def tim_duong():
    x, y, h = XP[0], XP[1], 0.0
    ds = [(x, y)]
    for doan in DUONG:
        dai = doan[1] if doan[0] == 'thang' else math.radians(abs(doan[2])) * doan[1]
        n = round(dai * 4)
        cong = 0 if doan[0] == 'thang' else doan[2] / n
        for _ in range(n):
            g = math.radians(h + cong / 2)
            x, y, h = x + math.sin(g) * dai / n, y + math.cos(g) * dai / n, h + cong
            ds.append((x, y))
    return ds


def luu(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def vung(x, y, rong, dai, ten, ten_en):
    return {'x': x, 'y': y, 'rong': rong, 'dai': dai, 'ten': ten, 'tenEn': ten_en, 'an': True}


# ---- sân -----------------------------------------------------------------------------------------
TIM = tim_duong()
XD, YD = TIM[-1]                              # cuối vạch: vạch ngang báo dừng
O_THA = (XD + 17, YD, 26, 34)                 # ô thả ngay sau vạch ngang
K = PX * SS
anh = Image.new('RGB', (RONG * K, DAI * K), NEN)
d = ImageDraw.Draw(anh)
p = lambda x, y: ((RONG / 2 + x) * K, (DAI / 2 - y) * K)


def o(x, y, rong, dai, **k):
    d.rectangle([*p(x - rong / 2, y + dai / 2), *p(x + rong / 2, y - dai / 2)], **k)


o(*O_THA, fill=CAM, outline=(234, 115, 23), width=K)
o(XP[0], XP[1], 32, 32, outline=XANH, width=K)
r = VACH / 2 * K
for x, y in TIM:
    a, b = p(x, y)
    d.ellipse([a - r, b - r, a + r, b + r], fill=DEN)
o(XD, YD, 4, 24, fill=DEN)
a, b = p(XP[0], Y_THUNG)
d.ellipse([a - 5 * K, b - 5 * K, a + 5 * K, b + 5 * K], outline=(150, 140, 120), width=K // 2)
thu_muc = os.path.join(GOC, 'san', SAN)
os.makedirs(thu_muc, exist_ok=True)
anh.resize((RONG * PX, DAI * PX), Image.LANCZOS).save(os.path.join(thu_muc, 'nen.png'), optimize=True)
luu(os.path.join(thu_muc, 'world.json'), {
    'worldName': 'custom', 'tenSan': 'Xưởng chở thùng',
    'moTaSan': 'Sân 240 cm × 200 cm nền trắng. Vạch đen rộng 3 cm uốn khúc từ ô xuất phát (viền xanh dương) tới vạch ngang dày. Ngay sau vạch ngang là ô thả hàng màu cam.',
    'options': {
        'imageURL': 'san-robot-ao/san/%s/nen.png' % SAN, 'groundType': 'box', 'imageScale': 2, 'uScale': 1, 'vScale': 1,
        'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A', 'groundFriction': 1, 'wallFriction': 0.1,
        'groundRestitution': 0, 'wallRestitution': 0.1, 'timer': 'none', 'objects': [], 'startPos': 'center',
    },
})
print('Vạch dài %.0f cm, vạch ngang ở (%.1f, %.1f)' % (len(TIM) / 4, XD, YD))

# ---- bài -----------------------------------------------------------------------------------------
SANG = {'loai': 'dungKhoi', 'khoi': 'sra_do_sang', 'tenKhoi': 'độ sáng phản xạ (mắt dò line)', 'tenKhoiEn': 'reflected light (line sensor)'}
luu(os.path.join(GOC, 'thu-thach', CHANG, TEN + '.json'), {
    'tieuDe': 'Chở thùng theo vạch', 'tieuDeEn': 'Haul the barrel along the line', 'thuTu': 650,
    'san': SAN, 'anhBai': 'san/%s/thumb.png' % SAN, 'robot': 'co-ban', 'cheDo': 'nang-cao',
    'viTriBatDau': {'x': XP[0], 'y': XP[1], 'goc': 0},
    'vatThe': [{'type': 'cylinder', 'position': [XP[0], Y_THUNG, 2], 'size': [4, 4.6], 'color': '#C2410C',
                'physicsOptions': {'mass': 40, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.6},
                'ten': 'thùng hàng', 'tenEn': 'barrel'}],
    'vung': {
        'moc1': vung(XP[0], 20, 24, 24, 'mốc 1', 'checkpoint 1'),
        'moc2': vung(XP[0] + 45, 70, 24, 24, 'mốc 2', 'checkpoint 2'),
        'moc3': vung(0, 20, 24, 24, 'mốc 3', 'checkpoint 3'),
        'oTha': vung(*O_THA, 'ô thả hàng', 'drop-off box'),
        'lui': vung(XD - 36, YD, 24, 24, 'chỗ lùi ra trên vạch', 'back-off spot on the line'),
    },
    'soDo': ['doSangTrai', 'doSangPhai', 'thoiGian'], 'nguong': NGUONG, 'hienTiaDo': False, 'thoiGianToiDa': 120,
    'deBai': ('Xe chở hàng trong xưởng chạy theo vạch đen. Nhiệm vụ có **ba việc nối tiếp**:\n\n'
              '1. **Lấy hàng**: thùng cam nằm trên vạch, cách trục bánh xe **%d cm**. Tới nơi thì hạ lồng trùm lên thùng.\n'
              '2. **Dò line**: kéo thùng đi theo vạch, qua ba khúc cua, tới **vạch ngang dày**.\n'
              '3. **Thả hàng**: dừng ở vạch ngang, giơ lồng để thùng nằm lại trong **ô cam**, rồi **lùi ra 25 cm**.\n\n'
              'Lồng treo ở đầu cánh tay, động cơ cổng **C**: quay tới góc **80** là giơ lên, góc **0** là hạ xuống. Lồng hạ xuống thì trùm lấy vật cách trục bánh **17 cm**.\n\n'
              'Dưới gầm có hai **mắt dò line**, mỗi mắt lệch 3 cm sang một bên vạch.') % (Y_THUNG - XP[1]),
    'nguyenLi': ('**Chia việc lớn thành việc nhỏ.** Lấy, chở, thả là ba chương trình ngắn. Làm chạy được từng phần rồi mới ghép. Khi ghép, phải để ý **chỗ nối**: '
                 'lấy hàng xong thì xe phải còn nằm trên vạch, vì phần dò line bắt đầu từ đúng chỗ đó.\n\n'
                 '**Dò line bằng hai mắt.** Vạch nằm giữa hai mắt thì cả hai thấy nền trắng, ánh sáng phản xạ nhiều. Vạch đen hấp thụ ánh sáng nên mắt nào thấy tối là vạch đang ở phía đó, xe phải lái về phía ấy. '
                 'Cả hai mắt cùng tối thì chỉ có thể là vạch ngang: đó là tín hiệu dừng.\n\n'
                 '**Vì sao thùng đi theo được cả khi cua?** Theo quán tính, thùng muốn đi thẳng. Thanh lồng đẩy ngang vào thùng, tạo ra lực hướng tâm bẻ hướng chuyển động của nó. '
                 'Ma sát với sàn thì luôn kéo thùng lại, nên thùng nằm sát thanh trước hoặc thanh bên của lồng tùy lúc.\n\n'
                 'Nói với học sinh: úp cái rổ lên quả bóng rồi vừa kéo rổ vừa đi theo đường kẻ trên sân. Tới vạch đích thì nhấc rổ lên, đi lùi ra, bóng ở lại.'),
    'mucTieu': [
        {'loai': 'quaCacVung', 'vung': ['moc1', 'moc2', 'moc3'], 'theoThuTu': True, 'moTa': 'Xe đi theo vạch, không đi tắt'},
        {'loai': 'vatTheTrongVung', 'vatThe': [0], 'vung': 'oTha', 'moTa': 'Thùng nằm trong ô cam'},
    ],
    'sao': [
        {'moTa': 'Chở được thùng tới ô cam'},
        {'moTa': 'Thả thùng rồi lùi xe ra', 'dieuKien': [{'loai': 'dungTrongVung', 'vung': 'lui'}]},
        {'moTa': 'Dùng mắt dò line, xong trong 40 giây', 'dieuKien': [SANG, {'loai': 'thoiGianDuoi', 'giay': 40}]},
    ],
    'goiY': [
        'Làm riêng phần lấy hàng trước: giơ lồng, đi tới, hạ lồng. Thùng cách 57 cm, lồng trùm vật cách 17 cm, vậy phải đi bao nhiêu?',
        {'noiDung': ('Phần dò line: **lặp lại cho đến khi** sáng trái < 50 **và** sáng phải < 50. Bên trong: **nếu** sáng trái < 50 thì lái sang trái, '
                     '**không thì nếu** sáng phải < 50 thì lái sang phải, **không thì** chạy thẳng. Hết vòng lặp thì dừng.'), 'moSauLanThu': 1},
        {'noiDung': ('Số đã thử: C tới 80, đi %d, C tới 0. Chạy thẳng %d, %d; lái sang trái %d, %d; lái sang phải %d, %d. '
                     'Cuối cùng: dừng, C tới 80, lùi 25.') % (LAY, V, V, LAI[1], LAI[0], LAI[0], LAI[1]), 'moSauLanThu': 2},
    ],
})

# ---- code mẫu ------------------------------------------------------------------------------------
TRAI, PHAI = (['<', ['sang', m], NGUONG] for m in ('TRAI', 'PHAI'))
luu(os.path.join(GOC, 'code-mau', CHANG, TEN + '.json'), {
    'bai': CHANG + '/' + TEN, 'tenXe': 'Xe chở thùng: lồng trên cánh tay, hai mắt dò line',
    'giaiThichXe': 'Cánh tay ở mũi mang lồng, động cơ cổng C nâng hạ. Hai mắt dò line dưới gầm nằm hai bên vạch, cách nhau 6 cm, nên vạch 3 cm lọt giữa hai mắt khi xe đi đúng.',
    'xe': {'sa': [], 'duoi': [], 'gam': [{'loai': 'doLine', 'x': -3, 'z': 7}, {'loai': 'doLine', 'x': 3, 'z': 7}],
           'tren': [{'loai': 'gyro', 'x': -3, 'z': 3.95}], 'co': {'loai': 'tay', 'doan': 1, 'dau': 'long', 'mau': False}, 'son': {'khung': '#0f766e'}},
    'chuongTrinh': [
        ['dongCoToi', 'C', 50, 80], ['di', LAY], ['dongCoToi', 'C', 50, 0],
        ['lapDen', ['va', TRAI, PHAI], [
            ['neu', TRAI, [['banh', LAI[1], LAI[0]]], [['neu', PHAI, [['banh', LAI[0], LAI[1]]], [['banh', V, V]]]]]]],
        ['dung'], ['dongCoToi', 'C', 50, 80], ['lui', 25],
    ],
    'giaiThichCode': ('Ba phần nối nhau. Lấy hàng: giơ lồng, đi %d cm, hạ lồng trùm thùng. Chở: mắt nào thấy đen thì lái về phía đó, tới khi cả hai mắt cùng thấy đen (vạch ngang). '
                      'Thả: dừng, giơ lồng, lùi 25 cm.') % LAY,
    'sao': 3,
})
