# Sinh sân, bài, code mẫu và lời giải thử "Vòng qua một khối", bài đệm trước "Dò line qua vật cản 1".
# Chạy: python3 scripts/san/tao-bai-mot-vat-can.py
# Bài chỉ giữ hai việc khó của bài sau (vòng qua khối, tìm lại đường): đường thẳng, một khối, không phải bám vạch.
# Khối đứng ở ba chỗ khác nhau nên phải nhìn bằng siêu âm, không đo sẵn quãng đường được.
import importlib.util, json, os
from PIL import Image, ImageDraw, ImageFont

DAY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
spec = importlib.util.spec_from_file_location('sc', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tao-san-cam-bien.py'))
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
SRA = os.path.join(DAY, 'public', 'san-robot-ao')
MA_BAI = '09-do-line-nang-cao/mot-vat-can'
SAN = 'mot-vat-can'
BAI_SAU = '09-do-line-nang-cao/obstacles1-vong-qua-vat-can'

RONG, DAI, PX = 100, 200, 10
XUAT_PHAT_Y = -80
CUOI_DUONG = 90
CANH = 20
KHOI_Y = [-20, 0, 15]          # chỗ đứng của khối ở ba phiên bản sân
NGUONG = 65


def px(x, y):
    return ((x + RONG / 2) * PX, (DAI / 2 - y) * PX)


def luu(duong, du_lieu):
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
        f.write('\n')


def san():
    im = Image.new('RGB', (RONG * PX, DAI * PX), sc.TRANG)
    d = ImageDraw.Draw(im)
    for k in range(-50, 51, 25):
        d.line([px(k, -100), px(k, 100)], fill=sc.LUOI, width=3)
    for k in range(-100, 101, 25):
        d.line([px(-50, k), px(50, k)], fill=sc.LUOI, width=3)
    d.rectangle([px(-1, CUOI_DUONG), px(1, -95)], fill=sc.DEN)
    d.text(px(28, XUAT_PHAT_Y), 'XUẤT PHÁT', fill=sc.CHU, font=ImageFont.truetype(sc.FONT, 34), anchor='mm')
    thu_muc = os.path.join(SRA, 'san', SAN)
    os.makedirs(thu_muc, exist_ok=True)
    im.save(os.path.join(thu_muc, 'nen.png'), optimize=True)
    luu(os.path.join(thu_muc, 'world.json'), {
        'worldName': 'custom', 'tenSan': 'Đường thẳng có một khối chắn',
        'moTaSan': 'Sân 100 × 200 cm, đường đen 2 cm chạy thẳng giữa sân. Khối 20 × 20 cm (đặt trong tệp bài) chắn trên đường.',
        'options': {
            'imageURL': 'san-robot-ao/san/' + SAN + '/nen.png', 'groundType': 'box', 'imageScale': 1, 'uScale': 1, 'vScale': 1,
            'wall': True, 'wallHeight': 7.7, 'wallThickness': 4.5, 'wallColor': '#3A4A5A',
            'groundFriction': 1, 'wallFriction': 0.1, 'groundRestitution': 0, 'wallRestitution': 0.1,
            'timer': 'none', 'objects': [], 'startPos': 'center'}})


def vung_sau(y):
    dau = y + CANH / 2 + 6       # qua hẳn mặt sau của khối
    return {'x': 0, 'y': (dau + CUOI_DUONG) / 2, 'rong': 12, 'dai': CUOI_DUONG - dau}


def bai():
    khoi = lambda y: {'type': 'box', 'position': [0, y, CANH / 2], 'size': [CANH] * 3, 'color': '#CC1ACC',
                      'physicsOptions': 'fixed', 'castShadows': False, 'receiveShadows': False}
    return {
        'tieuDe': 'Vòng qua một khối', 'tieuDeEn': 'Around one block', 'thuTu': 25,
        'san': SAN, 'robot': 'do-line', 'cheDo': 'co-ban',
        'viTriBatDau': {'x': 0, 'y': XUAT_PHAT_Y, 'goc': 0},
        'vung': {'sau': dict({'ten': 'đoạn đường sau khối', 'tenEn': 'the line behind the block', 'an': True}, **vung_sau(KHOI_Y[0]))},
        'bienThe': [{'vatThe': [khoi(y)], 'vung': {'sau': vung_sau(y)}} for y in KHOI_Y],
        'soDo': ['doSangGiua', 'khoangCach'], 'nguong': NGUONG, 'hienTiaDo': True,
        'deBai': ('Đường đen chạy thẳng giữa sân. Một **khối 20 × 20 cm** (màu tím) chắn ngay trên đường, gắn chặt xuống sân. '
                  'Mỗi lần bấm Chạy, khối có thể đứng **gần hơn hoặc xa hơn**.\n\n'
                  'Robot phải vòng qua khối, trở lại đường ở **phía bên kia** rồi dừng trên đường. Dừng ở đoạn nào sau khối cũng được.\n\n'
                  'Đường thẳng nên bài này **chưa cần bám vạch**. Xe có hai cảm biến: **siêu âm** ở mũi đo khoảng cách tới vật phía trước, '
                  '**mắt dò line** dưới gầm đo sáng tối (nền trắng số lớn, vạch đen số nhỏ).'),
        'nguyenLi': ('Siêu âm phát một xung âm rồi đo thời gian tiếng vọng quay về: khoảng cách = vận tốc âm × thời gian / 2. Chia 2 vì âm đi tới vật rồi còn quay lại. '
                     'Nhờ vậy robot biết khối ở đâu dù khối đổi chỗ.\n\n'
                     'Lúc đã rời đường, robot chỉ còn biết mình ở đâu bằng cách **đếm vòng quay bánh xe và góc đã quay**. Mỗi lần dừng hay quay, bánh trượt một chút, '
                     'sai số cộng dồn nên càng đi xa càng lệch. Mắt dò line giúp xóa sai số đó: vạch đen hấp thụ gần hết ánh sáng, số đo tụt hẳn xuống, robot biết chắc mình đang ở ngay trên đường.\n\n'
                     'Khi quay tại chỗ, xe quay quanh **điểm giữa hai bánh**. Mắt dò line nằm **phía trước điểm đó 4 cm**, nên chỗ mắt thấy vạch và chỗ xe quay không trùng nhau.\n\n'
                     'Nói với học sinh: giống đi vòng qua vũng nước trong đêm. Lúc vòng thì đếm bước, nhưng muốn chắc đã về lại lối đi thì phải nhìn thấy lối đi.'),
        'mucTieu': [{'loai': 'dungTrongVung', 'vung': 'sau', 'moTa': 'Robot dừng trên đường, phía sau khối'}],
        'sao': [
            {'moTa': 'Vòng qua khối và dừng trên đường ở phía bên kia'},
            {'moTa': 'Không chạm khối và tường', 'dieuKien': [{'loai': 'khongChamTuong'}]},
            {'moTa': 'Dùng siêu âm để thấy khối, mắt dò line để tìm lại đường. Lúc dừng, mũi xe chĩa dọc theo đường, ra xa khối',
             'dieuKien': [{'loai': 'dungKhoi', 'khoi': 'sra_khoang_cach', 'tenKhoi': 'đo khoảng cách', 'tenKhoiEn': 'distance'}, {'loai': 'dungCamBien', 'toiThieu': 1}, {'loai': 'huongCuoi', 'goc': 0, 'saiSo': 10}]},
        ],
        'goiY': [
            'Đặt một quyển sách lên đường kẻ gạch, đứng trước nó rồi bước vòng qua để về lại đường kẻ. Bạn quay người mấy lần, mỗi lần sang bên nào? Vẽ đường vừa đi ra giấy.',
            {'noiDung': 'Khối đổi chỗ, nên trước lần rẽ đầu tiên robot phải canh **một con số đo được**, không đếm sẵn số cm. Con số của cảm biến nào? Rẽ rồi thì chạy ra xa đường bao nhiêu để **cả thân xe** không quệt khối? '
                        'Chạy dọc theo cạnh khối bao xa để đuôi xe cũng vượt qua khối? Đặt thước lên hình vẽ, nhớ khối rộng 20 cm. Lúc quay vào tìm đường, robot canh con số nào để biết đã tới?',
             'moSauLanThu': 2},
            {'noiDung': 'Làm từng khúc: chạy thử tới lần rẽ đầu, đúng rồi mới ghép khúc sau. **Quệt góc khối:** khúc nào quệt thì nới khúc ngay trước đó. '
                        '**Vừa quay vào đã đứng, chưa tới đường:** cảm biến không hỏng. Đọc to câu so sánh bạn đã ráp, rồi thay vào số đo lúc mắt còn ở trên nền trắng: câu đó đúng hay sai? '
                        '**Chạy mãi không gặp đường:** nhìn xe từ trên xuống, đường đang ở bên nào của xe, mũi xe đã chĩa về phía đó chưa? '
                        '**Chạy băng qua đường, không dừng:** nhìn biểu đồ độ sáng lúc xe cắt ngang vạch, số tụt tới bao nhiêu? '
                        '**Quay xong mà xe nằm lệch đường:** xe quay quanh điểm giữa hai bánh, mà mắt lại nằm phía trước điểm đó. Lúc mắt vừa thấy vạch, hai bánh đã tới đường chưa?',
             'moSauLanThu': 4},
        ],
        'thoiGianToiDa': 60,
    }


VONG = [['chay'], ['cho', ['<', ['kc'], 10]], ['dung'], ['phai', 90], ['di', 25], ['trai', 90], ['di', 50], ['trai', 90]]
MA = [['toc', 40]] + VONG + [['toc', 25], ['chay'], ['cho', ['<', ['sang', 'GIUA'], NGUONG]], ['dung'], ['di', 4], ['phai', 90]]


def main():
    san()
    luu(os.path.join(SRA, 'thu-thach', MA_BAI + '.json'), bai())
    xe = json.load(open(os.path.join(SRA, 'code-mau', BAI_SAU + '.json'), encoding='utf-8'))
    luu(os.path.join(SRA, 'code-mau', MA_BAI + '.json'), {
        'bai': MA_BAI, 'tenXe': xe['tenXe'],
        'giaiThichXe': 'Cùng chiếc xe của bài Dò line qua vật cản 1: siêu âm trên giá trước để thấy khối, mắt dò line dưới gầm (trước trục bánh 4 cm) để tìm lại đường, con quay để quay đúng 90°.',
        'xe': xe['xe'], 'chuongTrinh': MA,
        'giaiThichCode': 'Xe chạy tới khi siêu âm đo dưới 10 cm thì dừng, vòng theo ba cạnh hình chữ nhật (ra 25 cm, dọc 50 cm, rồi quay vào). '
                         'Cạnh cuối không đo bằng cm mà chạy chậm tới khi mắt giữa thấy đen. Đi thêm 4 cm cho trục bánh nằm trên đường rồi mới quay phải 90°.',
        'sao': 3})
    ca = [
        {'ten': 'siêu âm rồi mắt dò line', 'sao': 3, 'mau': MA},
        {'ten': 'chỉ đếm cm sau khi thấy khối', 'sao': 2, 'mau': [['toc', 40]] + VONG + [['di', 25], ['phai', 90]]},
        {'ten': 'quay về đường nhưng không quay dọc theo đường', 'sao': 2, 'mau': MA[:-1]},
        {'ten': 'đo sẵn quãng đường dài, không nhìn khối', 'sao': 2, 'mau': [['di', 35], ['phai', 90], ['di', 25], ['trai', 90], ['di', 90], ['trai', 90], ['toc', 25], ['chay'], ['cho', ['<', ['sang', 'GIUA'], NGUONG]], ['dung'], ['di', 4], ['phai', 90]]},
        {'ten': 'cứ chạy thẳng', 'sao': 0, 'mau': [['di', 120]]},
        {'ten': 'vòng sang rồi quên quay vào', 'sao': 0, 'mau': [['toc', 40]] + VONG[:-1]},
    ]
    duong = os.path.join(DAY, 'scripts', 'thu-thach', 'loi-giai', MA_BAI + '.js')
    os.makedirs(os.path.dirname(duong), exist_ok=True)
    with open(duong, 'w', encoding='utf-8') as f:
        f.write('// Lời giải kiểm tra bài ' + MA_BAI + ' (đọc bởi scripts/thu-thach/kiem-tra-bai.js)\nmodule.exports = [\n')
        f.writelines('  ' + json.dumps(c, ensure_ascii=False) + ',\n' for c in ca)
        f.write('];\n')
    print('đã ghi', MA_BAI)


if __name__ == '__main__':
    main()
