// Vòng lặp không có lệnh chờ (ví dụ "lặp mãi" chỉ chứa "dừng lại") chiếm hết lượt của trang: trang đứng hình,
// nút Dừng không ăn. Ở đây, mỗi vòng lặp của chương trình chính được chèn một lệnh nhường nhịp lúc biên dịch.
// Chèn vào cây cú pháp chứ không vào chữ, nên mã Python học sinh thấy, số dòng và báo lỗi đều giữ nguyên.
//
// Chỉ nhường khi vòng lặp đã chạy quá NHUONG_MS mà chưa dừng chờ lần nào. Vòng lặp có đọc cảm biến hay có
// "đợi" thì tự nhường rồi, không thêm nhịp nào, nên tốc độ đọc cảm biến không đổi.
//
// Không dùng Sk.yieldLimit có sẵn của Skulpt 0.11: nó ngắt ở chỗ bất kì, kể cả giữa lúc nạp thư viện hay giữa
// list(…), max(…), làm mất biến và sai kết quả.
(function() {
  const NHUONG_MS = 10;
  const TEN = '_sra_nhip';
  let daCho = true, moc = 0;

  // Mọi lần chương trình dừng chờ (đợi, đọc cảm biến) đều đi qua đây
  let ngatGoc = skulpt.interruptHandler;
  skulpt.interruptHandler = function() { daCho = true; return ngatGoc.apply(skulpt, arguments); };

  Sk.builtins[TEN] = new Sk.builtin.func(function() {
    let gio = performance.now();
    if (daCho) { daCho = false; moc = gio; }
    if (gio - moc < NHUONG_MS) return Sk.builtin.none.none$;
    let cho = Sk.misceval.promiseToSuspension(new Promise((xong) => setTimeout(() => xong(Sk.builtin.none.none$), 0)));
    cho.optional = true;      // gọi từ chỗ không dừng được (ví dụ key của sorted) thì chạy tiếp, không báo lỗi
    return cho;
  });

  let dichGoc = Sk.astFromParse;
  function lenhNhuong(vong) {
    let lenh = dichGoc(Sk.parse('<nhip>', TEN + '()\n').cst, '<nhip>', 0).body[0];
    [lenh, lenh.value, lenh.value.func].forEach((n) => { n.lineno = vong.lineno; n.col_offset = vong.col_offset; });
    return lenh;
  }
  // Hàm có yield không dừng chờ được trong Skulpt 0.11, để nguyên
  function coYield(nut) {
    if (!nut || typeof nut != 'object') return false;
    if (Array.isArray(nut)) return nut.some(coYield);
    if (!nut._astname) return false;
    if (nut._astname == 'Yield' || nut._astname == 'YieldFrom') return true;
    if (nut._astname == 'FunctionDef' || nut._astname == 'Lambda' || nut._astname == 'ClassDef') return false;
    return Object.values(nut).some(coYield);
  }
  function chen(ds) {
    (ds || []).forEach(function(nut) {
      if (nut._astname == 'FunctionDef' && coYield(nut.body)) return;
      ['body', 'orelse', 'finalbody', 'handlers'].forEach((k) => { if (Array.isArray(nut[k])) chen(nut[k]); });
      if (nut._astname == 'While' || nut._astname == 'For') nut.body.unshift(lenhNhuong(nut));
    });
  }
  Sk.astFromParse = function(cst, tep) {
    let cay = dichGoc.apply(Sk, arguments);
    if (/^<stdin>/.test(tep) && cay.body) chen(cay.body);
    return cay;
  };
})();
