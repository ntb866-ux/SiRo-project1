# Phần dùng chung cho các bài chặng 11 "Luyện đề WRO" (thư mục thu-thach/13-luyen-de-wro).
# Mỗi mùa một script riêng tao-bai-wro-<năm>.py nạp tệp này; quy ước ở docs/bai-wro.md.
#
# Chỉ lấy Ý TƯỞNG nhiệm vụ của đề WRO. Đề bài, sân, số đo và luật chấm đều tự viết, không chép chữ hay ảnh sân của WRO.
import importlib.util, json, math, os

_dd = importlib.util.spec_from_file_location('kn2', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tao-10-bai-ki-nang-2.py'))
k = importlib.util.module_from_spec(_dd)
_dd.loader.exec_module(k)
Ve, vung, hop, mo_hinh, san_phang, goi_y = k.Ve, k.vung, k.hop, k.mo_hinh, k.san_phang, k.goi_y
tam, tron, net, chu, khoi_toi_da = k.tam, k.tron, k.net, k.chu, k.khoi_toi_da
CAN_LAP, SA_MUI, XE_GYRO = k.CAN_LAP, k.SA_MUI, k.XE_GYRO
CHANG = '13-luyen-de-wro'
CAN_KHOI_RIENG = {'loai': 'dungKhoi', 'khoi': ['procedures_callnoreturn'], 'tenKhoi': 'tự tạo', 'tenKhoiEn': 'your own block'}
KHONG_CHAM = {'loai': 'khongChamTuong'}
NHOM = {'e': ('Elementary', 0), 'j': ('Junior', 50)}

# Vật nhỏ xe kéo bằng lồng: rộng tối đa 5 cm, cao tối đa 4 cm (cao hơn thì lồng kẹt)
KEO_DUOC = {'mass': 40, 'friction': 0.4, 'restitution': 0, 'dampLinear': 0.3, 'dampAngular': 0.6}
# Vật thép xe nâng bằng nam châm điện
NANG_DUOC = {'mass': 30, 'friction': 0.6, 'restitution': 0}


def BIEN(ten):
    return ['bien', ten]


def can(khoi, ten, ten_en):
    return {'loai': 'dungKhoi', 'khoi': khoi, 'tenKhoi': ten, 'tenKhoiEn': ten_en}


def tru(x, y, d, cao, mau, vat_li, ten, z0=0):
    """Hình trụ đứng đường kính d."""
    return {'type': 'cylinder', 'position': [x, y, z0 + cao / 2], 'size': [cao, d], 'color': mau, 'physicsOptions': vat_li,
            'castShadows': False, 'receiveShadows': False, 'ten': ten[0], 'tenEn': ten[1]}


def thu_tu(nam, nhom, so):
    """Mùa cũ đứng trước; mỗi mùa có 100 số: Elementary 10–40, Junior 60–90."""
    return (nam - 2018) * 100 + NHOM[nhom][1] + 10 * so


def luu_wro(nam, nhom, so, ten, san, bai, mau):
    """Ghi bài và code mẫu: 13-luyen-de-wro/<năm>-<e|j><số>-<tên>.json. nhom: 'e' Elementary, 'j' Junior."""
    ma = '%s/%d-%s%d-%s' % (CHANG, nam, nhom, so, ten)
    for thu in ('thu-thach', 'code-mau'):
        os.makedirs(os.path.join(k.k.GOC, thu, CHANG), exist_ok=True)
    k.luu_bai(ma, san, dict(bai, thuTu=thu_tu(nam, nhom, so),
                            nguonGoc='Lấy ý từ một nhiệm vụ của đề WRO RoboMission %s %d. Đề bài, sân và luật chấm tự viết.' % (NHOM[nhom][0], nam)), mau)


# ---------- Xe dùng trong chặng ----------
def xe_long(son, mau_xa=False):
    """Cánh tay mang lồng ở mũi: cổng C, 80 là giơ, 0 là hạ. Tâm lồng trước trục bánh 17 cm. mau_xa: thêm cảm biến màu nhìn vào lồng."""
    co = {'loai': 'tay', 'doan': 1, 'dau': 'long'}
    if mau_xa:
        co['mau'] = True
    return {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': co, 'son': {'khung': son}}


def xe_nang(son):
    """Thanh trượt mang nam châm điện: cổng C nâng (360° = 2,5 cm), cổng D bật nam châm. Nam châm trước trục bánh 15 cm."""
    return {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'co': {'loai': 'truot', 'dau': 'namCham'}, 'son': {'khung': son}}


def xe_mui_phang(son):
    """Xe gọn không cơ cấu, dùng mũi xe để đẩy."""
    return {'sa': [], 'duoi': [], 'gam': [], 'tren': [XE_GYRO], 'son': {'khung': son}}


GIO = ['dongCoToi', 'C', 50, 80]
HA = ['dongCoToi', 'C', 50, 0]
