// Đưa máy chủ lên Cloudflare: tạo cơ sở dữ liệu nếu chưa có, cập nhật bảng, đưa mã lên, đặt mật khẩu.
// GitHub Actions chạy tệp này (.github/workflows/may-chu.yml). Chạy tay: npx wrangler login, rồi npm run trien-khai.
import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, rmSync } from 'node:fs';

const TEP = 'wrangler.trien-khai.json';
function wrangler(ds, vao) {
  return execFileSync('npx', ['wrangler', ...ds], { encoding: 'utf8', input: vao, stdio: [vao === undefined ? 'inherit' : 'pipe', 'pipe', 'inherit'] });
}
const docDS = () => JSON.parse(wrangler(['d1', 'list', '--json']));

const biMat = {};
for (let ten of ['MAT_KHAU_GIAO_VIEN', 'KHOA_BI_MAT']) if (process.env[ten]) biMat[ten] = process.env[ten];
if (biMat.MAT_KHAU_GIAO_VIEN && biMat.MAT_KHAU_GIAO_VIEN.length < 12) throw new Error('MAT_KHAU_GIAO_VIEN cần ít nhất 12 kí tự');
if (biMat.KHOA_BI_MAT && biMat.KHOA_BI_MAT.length < 32) throw new Error('KHOA_BI_MAT cần ít nhất 32 kí tự');

// Bỏ dòng chú thích của jsonc
const cauHinh = JSON.parse(readFileSync('wrangler.jsonc', 'utf8').replace(/^\s*\/\/.*$/gm, ''));
const csdl = cauHinh.d1_databases[0];
let co = docDS().find((d) => d.name == csdl.database_name);
if (!co) {
  wrangler(['d1', 'create', csdl.database_name, '--location', 'apac', '--no-update-config']);
  co = docDS().find((d) => d.name == csdl.database_name);
}
csdl.database_id = co.uuid;
writeFileSync(TEP, JSON.stringify(cauHinh, null, 2));
try {
  console.log(wrangler(['d1', 'migrations', 'apply', 'CSDL', '--remote', '--config', TEP]));
  console.log(wrangler(['deploy', '--config', TEP]));
  if (Object.keys(biMat).length) wrangler(['secret', 'bulk', '--config', TEP], JSON.stringify(biMat));
} finally {
  rmSync(TEP);
}
