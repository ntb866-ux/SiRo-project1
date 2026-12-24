/*
 * Sân Robot Ảo – bảng theo dõi biến: hiện giá trị từng biến trên sân trong lúc chương trình chạy.
 * Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. Phát hành theo GPL v3.
 *
 * Nạp sau san-robot-ao/khoi-nang-cao.js (nơi ghi sanRobotAo.bienPython: tên biến → tên trong Python).
 * Bảng tự hiện khi chương trình khối có biến; chạy xong thì giữ giá trị cuối. Bấm tiêu đề để thu gọn.
 */
(function() {
  if (typeof sanRobotAo == 'undefined' || !document.getElementById('simPanel')) return;
  const KHOA = 'sra.bangBienThu';
  const CHU_KI = 100;          // ms giữa hai lần đọc
  const css = `
    #sraBien { position: absolute; bottom: 4em; left: .5em; z-index: 3; min-width: 9em; max-width: min(17em, 45%); max-height: 35%;
      display: flex; flex-direction: column; background: rgba(255,255,255,.92); color: #1f2937; border-radius: 8px;
      box-shadow: 0 1px 4px rgba(0,0,0,.3); font-size: 14px; overflow: hidden; }
    #sraBien[hidden] { display: none; }
    #sraBien button { display: flex; justify-content: space-between; gap: 1em; border: 0; background: none; font: inherit; font-weight: 600; color: inherit; padding: 6px 10px; cursor: pointer; text-align: left; }
    #sraBien button::after { content: '▾'; }
    #sraBien.thu button::after { content: '▸'; }
    #sraBien.thu dl { display: none; }
    #sraBien dl { margin: 0; padding: 0 10px 8px; overflow-y: auto; }
    #sraBien dl > div { display: flex; justify-content: space-between; align-items: baseline; gap: 1em; padding: 2px 0; }
    #sraBien dt { overflow-wrap: anywhere; }
    #sraBien dd { margin: 0; padding: 1px 8px; border-radius: 10px; background: #b45309; color: #fff; font-variant-numeric: tabular-nums; overflow-wrap: anywhere; }`;
  document.head.appendChild(document.createElement('style')).textContent = css;

  let bang = document.createElement('section');
  bang.id = 'sraBien'; bang.hidden = true;
  let nut = document.createElement('button');
  nut.type = 'button'; nut.textContent = sraT('Biến', 'Variables');
  let ds = document.createElement('dl');
  bang.append(nut, ds);
  document.getElementById('simPanel').appendChild(bang);
  function datThu(thu) {
    bang.classList.toggle('thu', thu);
    nut.setAttribute('aria-expanded', String(!thu));
    try { localStorage.setItem(KHOA, thu ? '1' : ''); } catch (e) { /* bỏ qua */ }
  }
  let thuLucDau = false;
  try { thuLucDau = localStorage.getItem(KHOA) == '1'; } catch (e) { /* bỏ qua */ }
  datThu(thuLucDau);
  nut.addEventListener('click', () => datThu(!bang.classList.contains('thu')));

  // Giá trị Python → chữ ngắn gọn
  function chu(v) {
    if (v === undefined || v === null) return '–';
    if (typeof v == 'boolean') return v ? sraT('đúng', 'true') : sraT('sai', 'false');
    if (typeof v == 'number') return String(Math.round(v * 100) / 100).replace('.', sraT(',', '.'));
    if (Array.isArray(v)) {
      let dau = v.slice(0, 20).map(chu).join(' ; ');
      return '[' + dau + (v.length > 20 ? ' ; … (' + v.length + ')' : '') + ']';
    }
    let s = typeof v == 'object' ? JSON.stringify(v) : String(v);
    return s.length > 80 ? s.slice(0, 80) + '…' : s;
  }
  function giaTri(bien, ten) {
    let v = bien[ten];
    if (v === undefined) v = bien[ten + '_$rn$'];          // tên trùng từ khóa JavaScript, Skulpt đổi tên
    if (v === undefined) return undefined;
    try { return Sk.ffi.remapToJs(v); } catch (e) { return '…'; }
  }

  let bienChay = null, o = [];      // bienChay: các biến toàn cục của chương trình đang chạy; o: [{ py, dd, cu }]
  function doc() {
    // Skulpt để biến toàn cục của mô-đun đang chạy ở Sk.globals; chỉ nhận mô-đun chính
    let g = Sk.globals;
    if (g && g.__name__ && g.__name__.v == '__main__') bienChay = g;
    if (!bienChay) return;
    o.forEach(function(x) {
      let moi = chu(giaTri(bienChay, x.py));
      if (moi != x.cu) { x.cu = moi; x.dd.textContent = moi; }
    });
  }

  let chayGoc = skulpt.runPython;
  skulpt.runPython = function() {
    if (skulpt.running) return chayGoc.apply(skulpt, arguments);
    bienChay = null;
    Sk.globals = null;         // bỏ biến của lần chạy trước
    // Người dùng tự sửa Python thì không còn biết biến nào là của họ
    let ten = filesManager.modified ? [] : (sanRobotAo.bienPython || []);
    ds.textContent = '';
    o = ten.map(function(b) {
      let hang = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd');
      dt.textContent = b.ten; dd.textContent = '–';
      hang.append(dt, dd); ds.appendChild(hang);
      return { py: b.py, dd: dd, cu: '–' };
    });
    bang.hidden = !o.length;
    let kq = chayGoc.apply(skulpt, arguments);
    if (!o.length) return kq;
    let dem = setInterval(function() {
      doc();
      if (!skulpt.running) clearInterval(dem);
    }, CHU_KI);
    return kq;
  };
})();
