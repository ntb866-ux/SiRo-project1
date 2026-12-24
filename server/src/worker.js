// Chạy trên Cloudflare Workers.
import { xuLi, docNguon } from './ung-dung.js';
import { moD1 } from './csdl-d1.js';

export default {
  fetch(yeuCau, env) {
    return xuLi(yeuCau, moD1(env.CSDL), {
      matKhauGiaoVien: env.MAT_KHAU_GIAO_VIEN,
      khoaBiMat: env.KHOA_BI_MAT,
      nguon: docNguon(env.NGUON_CHO_PHEP),
      ip: yeuCau.headers.get('cf-connecting-ip'),
    });
  },
};
