// Chạy bằng Node trên máy riêng (N100). Dữ liệu là một tệp SQLite, mỗi ngày tự sao lưu một bản.
// Biến môi trường: MAT_KHAU_GIAO_VIEN, KHOA_BI_MAT, NGUON_CHO_PHEP, CONG, DU_LIEU, SAU_CLOUDFLARE (xem docs/may-chu.md)
import { createServer } from 'node:http';
import { mkdirSync, readdirSync, rmSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { xuLi, docNguon } from './ung-dung.js';
import { moSqlite } from './csdl-sqlite.js';

const THAN_TOI_DA = 4000000;

export function taoMayChu(db, cauHinh, sauCloudflare) {
  return createServer(async (vao, ra) => {
    try {
      let manh = [], dai = 0;
      for await (let m of vao) {
        dai += m.length;
        if (dai > THAN_TOI_DA) { ra.writeHead(413, { connection: 'close' }).end(); return; }
        manh.push(m);
      }
      let coThan = vao.method != 'GET' && vao.method != 'HEAD' && dai;
      let yeuCau = new Request(new URL(vao.url, 'http://may-chu'), { method: vao.method, headers: Object.entries(vao.headers).filter(([, v]) => typeof v == 'string'), body: coThan ? Buffer.concat(manh) : undefined });
      // Chỉ tin địa chỉ Cloudflare ghi kèm khi mọi yêu cầu đều đi qua Tunnel
      let ip = sauCloudflare && vao.headers['cf-connecting-ip'] || vao.socket.remoteAddress;
      let tra = await xuLi(yeuCau, db, { ...cauHinh, ip: ip });
      ra.writeHead(tra.status, Object.fromEntries(tra.headers));
      ra.end(Buffer.from(await tra.arrayBuffer()));
    } catch (e) {
      console.error(e);
      if (!ra.headersSent) ra.writeHead(400);
      ra.end();
    }
  });
}

// Mỗi ngày một bản, giữ 14 bản gần nhất
export function saoLuu(db, thuMuc) {
  mkdirSync(thuMuc, { recursive: true });
  let tep = join(thuMuc, 'sao-luu-' + new Date().toISOString().slice(0, 10) + '.db');
  if (!existsSync(tep)) db.saoLuu(tep);
  readdirSync(thuMuc).filter((t) => /^sao-luu-.*\.db$/.test(t)).sort().slice(0, -14).forEach((t) => rmSync(join(thuMuc, t)));
}

if (process.argv[1] && import.meta.url == pathToFileURL(process.argv[1]).href) {
  const moi = process.env, duLieu = moi.DU_LIEU || 'du-lieu', cong = Number(moi.CONG) || 8787;
  if ((moi.KHOA_BI_MAT || '').length < 32 || (moi.MAT_KHAU_GIAO_VIEN || '').length < 12) {
    console.error('Thiếu cấu hình: KHOA_BI_MAT cần ít nhất 32 kí tự, MAT_KHAU_GIAO_VIEN ít nhất 12 kí tự.');
    process.exit(1);
  }
  mkdirSync(duLieu, { recursive: true });
  const db = moSqlite(join(duLieu, 'san-robot-ao.db'));
  const chaySaoLuu = () => { try { saoLuu(db, join(duLieu, 'sao-luu')); } catch (e) { console.error('Sao lưu hỏng:', e); } };
  chaySaoLuu();
  setInterval(chaySaoLuu, 3600000);
  const mayChu = taoMayChu(db, { matKhauGiaoVien: moi.MAT_KHAU_GIAO_VIEN, khoaBiMat: moi.KHOA_BI_MAT, nguon: docNguon(moi.NGUON_CHO_PHEP) }, moi.SAU_CLOUDFLARE == '1');
  mayChu.listen(cong, () => console.log('Máy chủ Sân Robot Ảo chạy ở cổng ' + cong));
  for (let tinHieu of ['SIGINT', 'SIGTERM']) process.on(tinHieu, () => mayChu.close(() => { db.dong(); process.exit(0); }) && mayChu.closeIdleConnections());
}
