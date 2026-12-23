"""Đưa màu nền của mọi sân về bộ chất liệu chung (trắng, xám, cỏ, đường cát, nhựa, nước, đất, gỗ).

Chạy:  python3 scripts/san/dong-bo-mau-nen.py [--xem] [tên sân …]
       --xem: chỉ in màu nào sẽ đổi thành màu nào, không ghi tệp.
Chạy lại sau mỗi lần sinh sân bằng một tệp tao-*.py. Chạy nhiều lần không đổi thêm gì.

Chỉ đổi màu NỀN (màu chiếm từ 8 % diện tích trở lên). Vạch, ô màu của bài, chữ và khu nền đen dành cho cảm biến
màu nhìn xa (#2C2C32) giữ nguyên. Đổi màu nền làm đổi số đo cảm biến: nhớ chạy lại kiem-tra-code-mau.js
cho các bài có cảm biến màu, mắt dò line hoặc camera.
Cần: Pillow, numpy.
"""
import glob
import os
import sys
from multiprocessing import Pool

import numpy as np
from PIL import Image

SAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/san-robot-ao/san')

# Bộ chất liệu chung
TRANG, TRANG2 = 'FAFAF8', 'ECEFF3'     # thảm trắng, ô trắng thứ hai của nền ca rô
XAM, XAM2 = 'D6DAE0', 'CED2D8'         # sàn nhà xưởng
NHUA = '5C626E'                        # đường nhựa, bãi xe
CO, CO2 = '96BA76', '8FB46F'           # cỏ sáng, cỏ sẫm
CAT = 'DECDAA'                         # lối đi trên cỏ
NUOC = '4F97C4'                        # sông, biển
DAT = 'B26242'                         # đất đỏ, Sao Hỏa
GO = 'D6BA96'                          # sàn gỗ, mặt bàn
VUC = '22304A'                         # vực sâu, như đáy khay của core/khung-san.js

# Màu nền cũ → chất liệu
BANG = {
    TRANG: 'FFFFFF F0F1EB F4F0E6 FAFAF6 F4F7FA F7F7F4 FAFAF7 F5F5F2 F5F7FA F8F6F0 F7F9FC ECF0F4 F5F5F0 F0F5F8 F6F6F2 '
           'F7F2E4 EEECE6 ECE8E0 F6F3E9 F6F6F2 EEEEE8 E8ECE2 F0EEE8 EEECE4 EEF0EC E8F0F6',
    TRANG2: 'EEE9DE E8EEF6 E4ECF2',
    XAM: 'E2E6EC E2E8F0 DEE2E8 D6D9DD D6DBE2 CBD1DA E2DED4 E1DED6 E2E5EE E2E5E9 CED6DE DEE6EE CED6CE BEC4CC B0B6BE',
    XAM2: 'C8CED8 C6CED8 BEC7D3 C8CCD0 CED0D4 C4C6CA DEDEE0',
    NHUA: '707782 626974 5C616A 484C54 545A65 606368 80868F 787E87 4A4E56 7A808C 606670 545A64 707988',
    CO: '80A460 80A46E 7CA068 96BE78 A8CD96 8BAC78 8BB574 769E60 86B06E 86B070 94BC70 98BA80 96BE74 B0CC8C A0C286 9CC27A 90B470 5C8246',
    CO2: '80A968 8EB66C 8FB871 8EB670 A6C88C 94BB72',
    CAT: 'C4B896 D6CEB0 D6C8A4 E0D0AC D8C8A6',
    NUOC: '569CC6 60A5CD A0C4DE 4896C8 4A94C4 549CCA 3A7CA0',
    DAT: 'B0704E',
    GO: 'ECE2CC C4A076 CDB08C',
    VUC: '181C26 1D2433 232C3E',
}
# Sân có màu nền là một phần của bài hoặc của bối cảnh: giữ nguyên
GIU = {
    'canh-dong-gio', 'sao-hoa', 'hang-ngam', 'gears-dungeon-0', 'khu-pho-dong-dat', 'vo-dai-sumo', 'bien-dem',
    'wro-2025-quy-dao', 'wro-2025-rac-vu-tru', 'rcj-san-thu-mon', 'san-bong', 'san-choi-tron', 'phong-tap-guong',
}
# Sân nền tối đổi sang thảm trắng: màu cũ → màu mới cho cả sân
SAN_TOI = {
    'makex-2026-*': {
        '262A36': TRANG, '303543': 'ECEFF3', '464E62': 'DDE2EA', '687084': 'C3CAD6', 'DEE4EE': '334155',
        '1E3A76': 'BFD3F8', '702228': 'F9CDCD', '205E2A': 'C2E8C9', '70622A': 'FBE9A9', '253D75': 'BFD3F8', '652830': 'F9CDCD',
        '6E282F': 'F9CDCD', '7A4729': 'FBD5B5', '25407E': 'BFD3F8', '1F5A3E': 'C2E8C9', '7A6A28': 'FBE9A9', '512D7E': 'E2D0F8',
        '786428': 'CA8A04', 'FAD65A': 'A16207', 'FACC15': 'FACC15',
    },
}

rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)
hexa = lambda c: '%02X%02X%02X' % tuple(int(x) for x in c)
CU = {c: moi for moi, ds in BANG.items() for c in ds.split()}


def bang_mau(im):
    """Các màu chiếm từ 0,1 % diện tích, kèm tỉ lệ."""
    q = im.resize((400, 400), 0)
    n = 160000
    return [(hexa(c), k / n) for k, c in sorted(q.getcolors(n), reverse=True) if k / n >= 0.001]


def doi_mau(ten, im):
    toi = next((b for m, b in SAN_TOI.items() if ten.startswith(m.rstrip('*'))), None)
    mau = bang_mau(im)
    if toi:
        return {c: toi[c] for c, _ in mau if c in toi and c != toi[c]}, [c for c, _ in mau] + ['FACC15']
    if ten in GIU:
        return {}, []
    return {c: CU[c] for c, t in mau if t >= 0.08 and c in CU}, [c for c, _ in mau]


def ap(im, doi, tat_ca):
    """Dời màu êm: mỗi điểm ảnh dời theo các màu mốc gần nó nhất, nên mép răng cưa và vân nền vẫn liền."""
    a = np.asarray(im)
    ma, nguoc = np.unique((a.astype(np.uint32) @ np.array([65536, 256, 1], np.uint32)).reshape(-1), return_inverse=True)
    u = np.stack([ma >> 16, ma >> 8 & 255, ma & 255], 1).astype(np.uint8)
    # Vân nền (màu lệch chút ít quanh màu nền) dời theo màu nền, không tự làm mốc
    tat_ca = [c for c in tat_ca if c in doi or min(np.abs(rgb(c) - rgb(d)).max() for d in doi) > 12]
    moc = np.array([rgb(c) for c in tat_ca])
    lech = np.array([rgb(doi[c]) - rgb(c) if c in doi else (0, 0, 0) for c in tat_ca])
    ra = np.empty_like(u)
    for i in range(0, len(u), 4096):
        d = ((u[i:i + 4096, None].astype(float) - moc[None]) ** 2).sum(2)
        w = 1 / (d + 1e-3) ** 2
        ra[i:i + 4096] = np.clip(np.rint(u[i:i + 4096] + (w / w.sum(1, keepdims=True)) @ lech), 0, 255)
    return Image.fromarray(ra[nguoc.reshape(-1)].reshape(a.shape))


def lam(viec):
    tep, xem = viec
    ten = os.path.basename(os.path.dirname(tep))
    im = Image.open(tep).convert('RGB')
    doi, tat_ca = doi_mau(ten, im)
    if doi and not xem:
        ap(im, doi, tat_ca).save(tep, optimize=True)
    return ten + ' ' + ' '.join(f'{a}→{b}' for a, b in doi.items()) if doi else None


if __name__ == '__main__':
    xem = '--xem' in sys.argv
    chon = [x for x in sys.argv[1:] if not x.startswith('--')]
    viec = [(t, xem) for t in sorted(glob.glob(SAN + '/*/nen.png')) if not chon or os.path.basename(os.path.dirname(t)) in chon]
    with Pool(4) as p:
        ra = [d for d in p.map(lam, viec, chunksize=2) if d]
    print('\n'.join(ra))
    print(len(ra), 'sân đổi màu nền' + (' (chỉ xem, chưa ghi)' if xem else ''))
