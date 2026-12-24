// Cơ sở dữ liệu D1 của Cloudflare. Cùng bốn hàm với csdl-sqlite.js.
export function moD1(d1) {
  const lenh = (sql, p) => d1.prepare(sql).bind(...p);
  return {
    mot: (sql, ...p) => lenh(sql, p).first(),
    nhieu: async (sql, ...p) => (await lenh(sql, p).all()).results,
    chay: async (sql, ...p) => (await lenh(sql, p).run()).meta.changes,      // số dòng đã đổi
    nhom: (ds) => d1.batch(ds.map(([sql, ...p]) => lenh(sql, p))),           // cùng được hoặc cùng không
  };
}
