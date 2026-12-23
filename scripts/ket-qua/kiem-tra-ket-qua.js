// Kiểm tra phần đóng gói, đọc lại và gộp kết quả học sinh nộp (public/san-robot-ao/core/ket-qua.js).
// Chạy: node scripts/ket-qua/kiem-tra-ket-qua.js
const assert = require('assert');
const KQ = require('../../public/san-robot-ao/core/ket-qua.js');

const A = '01-di-chuyen/01-tien-toi-o-dich', B = '01-di-chuyen/02-re-toi-o-dich';

(async function() {
  let goi = KQ.tao('  Nguyễn  Văn An ', '6A1', {
    [A]: { sao: 2, saoDat: [true, true, false], soLanChay: 4, goiYDaXem: 1, thoiGianTotNhat: 7.46, soKhoiItNhat: 2, capNhat: '2026-12-23T01:00:00.000Z', cauHoi: { dung: 3, tong: 4, lan: 1 } },
  });
  assert.equal(goi.ten, 'Nguyễn Văn An');

  // Mã nộp đi rồi về phải nguyên vẹn, kể cả khi lẫn trong chữ khác
  let ma = await KQ.sangMa(goi);
  let thay = KQ.timMa('Dấu thời gian\tMã\n23/12\t' + ma + '\n"' + ma + '"');
  assert.deepEqual(thay, [ma]);
  assert.deepEqual((await KQ.docMa(ma)).tienDo, goi.tienDo);
  await assert.rejects(KQ.docMa(ma.slice(0, -12)), /ma-thieu/);

  // Trình duyệt không nén được
  let nen = globalThis.CompressionStream;
  delete globalThis.CompressionStream;
  let maDai = await KQ.sangMa(goi);
  globalThis.CompressionStream = nen;
  assert.ok(maDai.startsWith('SRA1u.'));
  assert.equal((await KQ.docMa(maDai)).ten, 'Nguyễn Văn An');

  // Tệp lạ, tệp hỏng, số vô lí
  assert.throws(() => KQ.doc('{"a":1}'), /khong-phai-ket-qua/);
  assert.throws(() => KQ.doc('abc'), /khong-doc-duoc/);
  assert.throws(() => KQ.doc('{"ung":"san-robot-ao","tienDo":{}}'), /thieu-ten/);
  let la = KQ.doc(JSON.stringify({ ung: 'san-robot-ao', ten: 'X', tienDo: { [A]: { sao: 99, soLanChay: '<b>', cauHoi: { dung: 9, tong: 4 } }, '__proto__x': { sao: 3 }, [B]: null } }));
  assert.deepEqual(Object.keys(la.tienDo), [A]);
  assert.equal(la.tienDo[A].sao, 3);
  assert.equal(la.tienDo[A].soLanChay, 0);
  assert.equal(la.tienDo[A].cauHoi.dung, 4);

  // Gộp: giữ kết quả tốt nhất, nộp trùng thì bỏ qua, tên và lớp viết khác hoa thường vẫn là một em
  let lop = {};
  assert.equal(KQ.them(lop, KQ.doc(JSON.stringify(goi))), 'moi');
  assert.equal(KQ.them(lop, KQ.doc(JSON.stringify(goi))), 'daCo');
  let lan2 = KQ.tao('nguyễn văn an', '6a.1', {
    [A]: { sao: 1, soLanChay: 9, thoiGianTotNhat: 6, cauHoi: { dung: 4, tong: 4, lan: 2 } }, [B]: { sao: 3, soLanChay: 1 },
  });
  lan2.ngay = '2027-01-01T00:00:00.000Z';
  assert.equal(KQ.them(lop, lan2), 'capNhat');
  let em = Object.values(lop);
  assert.equal(em.length, 1);
  assert.equal(em[0].tienDo[A].sao, 2);
  assert.equal(em[0].tienDo[A].thoiGianTotNhat, 6);
  assert.deepEqual(KQ.tong(em[0].tienDo, [A, B]), { dat: 2, sao: 5, dung: 4, cau: 4, daLam: 2 });
  assert.equal(KQ.them(lop, KQ.tao('Nguyễn Văn An', '6A2', {})), 'moi');

  // Xếp theo tên gọi, không theo số thứ tự ghi sau tên
  let ten = ['Lê Bình 2', 'Trần An 15', 'Vũ Anh Đức'].map(t => ({ ten: t, lop: '6A1' })).sort(KQ.soSanhTen).map(e => e.ten);
  assert.deepEqual(ten, ['Trần An 15', 'Lê Bình 2', 'Vũ Anh Đức']);

  console.log('Đạt: đóng gói, đọc lại và gộp kết quả đều đúng.');
})().catch(function(e) { console.error(e); process.exit(1); });
