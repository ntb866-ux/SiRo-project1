// Sân Robot Ảo – trang giáo viên: đọc tệp và mã học sinh nộp, hiện bảng cả lớp, xuất Excel.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Bảng nằm trong trình duyệt của giáo viên (localStorage). Kết quả đến từ tệp, từ mã, hoặc từ lớp trên máy chủ
// (lop-may-chu.js); em lấy từ máy chủ có thêm mayChu: { id, lop, coMa: [bài có chương trình] }.
// Nộp nhiều lần thì gộp lấy kết quả tốt nhất, xem core/ket-qua.js.
(function() {
  const KHOA = 'sanRobotAo.lopHoc.v1';
  const $ = function(id) { return document.getElementById(id); };
  const en = SRATrang.en;

  SRATrang.dich({
    tieuDe: ['Kết quả cả lớp', 'Class results'],
    gioiThieu: ['Thêm tệp hoặc mã học sinh nộp để xem bảng của cả lớp.', 'Add the files or codes your students submitted to see the whole class.'],
    ve: ['← Danh sách bài', '← Lesson list'],
    themTep: ['Thêm tệp', 'Add files'],
    moTaTep: ['Kéo các tệp .json vào đây, hoặc chọn nhiều tệp cùng lúc.', 'Drop the .json files here, or choose several at once.'],
    chonTep: ['Chọn tệp', 'Choose files'],
    themMa: ['Dán mã', 'Paste codes'],
    nutThemMa: ['Thêm mã', 'Add codes'],
    moTaMa: ['Dán được nhiều mã một lần, kể cả nguyên cột câu trả lời của Google Form.', 'You can paste many codes at once, even a whole Google Form answer column.'],
    lop: ['Lớp', 'Class'],
    bai: ['Bài', 'Lessons'],
    taiExcel: ['Tải bảng Excel', 'Download Excel table'],
    chuGiai: ['Mỗi ô là số sao, dòng nhỏ là số câu hỏi đúng ngay lần đầu. Ô trống là chưa làm. Bấm tên một em để xem từng bài hoặc sửa tên, lớp.', 'Each cell shows stars; the small line shows questions right on the first try. An empty cell means not started. Click a name to see every lesson or fix the name and class.'],
    luuY: ['Bảng này lưu trong trình duyệt của bạn. Kết quả do máy học sinh ghi nên có thể bị sửa: hợp để theo dõi việc học, không nên lấy làm điểm.', 'This table is saved in your browser. Results come from students\' own devices and can be edited, so use them to follow progress, not for grades.'],
  });
  $('cuon').setAttribute('aria-label', sraT('Bảng kết quả, cuộn ngang được', 'Results table, scrolls sideways'));

  function an(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function ngayChu(iso) {
    return iso && Date.parse(iso) > 0 ? new Date(iso).toLocaleDateString(en ? 'en-GB' : 'vi-VN') : '–';
  }

  // ---------- Dữ liệu lớp ----------

  let lopHoc = {};
  try { lopHoc = JSON.parse(localStorage.getItem(KHOA)) || {}; } catch (e) {}

  function luu() {
    try { localStorage.setItem(KHOA, JSON.stringify(lopHoc)); return true; } catch (e) { return false; }
  }

  const LOI = {
    'khong-doc-duoc': ['tệp hỏng hoặc không phải tệp kết quả', 'file is damaged or not a results file'],
    'khong-phai-ket-qua': ['không phải tệp kết quả của Sân Robot Ảo', 'not a Sân Robot Ảo results file'],
    'thieu-ten': ['không có tên học sinh', 'no student name'],
    'ma-thieu': ['mã bị thiếu một đoạn, nhờ em chép lại cả mã', 'code is incomplete; ask the student to copy all of it'],
    'qua-lon': ['tệp quá lớn', 'file is too large'],
  };

  // nguon: [{ nhan, doc: () => Promise<gói> }]
  async function themNhieu(nguon) {
    let dem = { moi: 0, capNhat: 0, daCo: 0 }, hong = [];
    for (let n of nguon) {
      try {
        dem[SRAKetQua.them(lopHoc, await n.doc())]++;
      } catch (e) {
        hong.push(n.nhan + ': ' + (LOI[e.message] ? sraT(LOI[e.message][0], LOI[e.message][1]) : e.message));
      }
    }
    let cau = [];
    if (dem.moi) cau.push(sraT('Thêm ' + dem.moi + ' học sinh.', 'Added ' + dem.moi + (dem.moi == 1 ? ' student.' : ' students.')));
    if (dem.capNhat) cau.push(sraT('Cập nhật ' + dem.capNhat + ' lần nộp thêm của học sinh đã có, giữ kết quả tốt nhất.', 'Merged ' + dem.capNhat + ' more submission(s) from students already listed, keeping the best results.'));
    if (dem.daCo) cau.push(sraT('Bỏ qua ' + dem.daCo + ' lần nộp đã có trong bảng.', 'Skipped ' + dem.daCo + ' submission(s) already in the table.'));
    if (!luu()) hong.push(sraT('Trình duyệt không lưu được bảng. Đóng trang là mất, bạn tải bảng Excel về trước.', 'Your browser could not save the table. It will be lost when you close the page, so download the Excel table first.'));
    bao(cau.join(' '), hong);
    await veTatCa();
  }

  function bao(chu, hong) {
    $('bao').innerHTML = (chu ? '<p>' + an(chu) + '</p>' : '') +
      (hong && hong.length ? '<ul class="loi">' + hong.map(function(h) { return '<li>' + an(h) + '</li>'; }).join('') + '</ul>' : '');
  }

  function themTep(ds) {
    return themNhieu(Array.from(ds).map(function(f) {
      return { nhan: f.name, doc: async function() {
        if (f.size > 2000000) throw new Error('qua-lon');
        return SRAKetQua.doc(await f.text(), f.name.replace(/\.json$/i, ''));
      } };
    }));
  }

  // Kết quả lớp trên máy chủ: thay phần đã lấy lần trước, em không còn ở lớp thì bỏ khỏi bảng
  async function nhanTuMayChu(lop, cacEm) {
    let con = {};
    cacEm.forEach(function(e) { con[e.id] = 1; });
    Object.keys(lopHoc).forEach(function(k) {
      let m = lopHoc[k].mayChu;
      if (m && m.lop == lop.id && !con[m.id]) delete lopHoc[k];
    });
    cacEm.forEach(function(e) {
      let ngay = new Date(e.luc).toISOString();
      SRAKetQua.them(lopHoc, { ten: e.ten, lop: lop.ten, ngay: ngay, tienDo: e.bai });
      let em = lopHoc[SRAKetQua.khoa(e.ten, lop.ten)];
      em.cacLanNop = [ngay];
      em.mayChu = { id: e.id, lop: lop.id, coMa: e.coMa };
    });
    if (!luu()) bao('', [sraT('Trình duyệt không lưu được bảng. Lần sau mở trang thì lấy lại kết quả.', 'Your browser could not save the table. Get the results again next time.')]);
    await veTatCa();
    let k = SRAKetQua.khoa('', lop.ten);
    if (cacEm.length) { $('locLop').value = k; await veBang(); }
  }

  // ---------- Danh mục bài: tên, phạm vi chọn ----------

  let phamVi = {};       // giá trị ô chọn → [mã bài]
  let thuTu = [];        // mọi bài theo thứ tự ở trang chọn bài
  let tenBai = {};       // mã bài → tên (nạp dần)

  async function napDanhMuc() {
    let ds = null, lt = null;
    try { ds = await SRADanhSach.doc('thu-thach/'); } catch (e) { console.warn('[Sân Robot Ảo]', e); }
    try { lt = await SRALoTrinh.doc(''); } catch (e) { console.warn('[Sân Robot Ảo]', e); }
    let html = '<option value="daLam">' + sraT('Mọi bài đã có em làm', 'Every lesson someone has done') + '</option>';
    if (lt) {
      let so = 0;
      html += '<optgroup label="' + sraT('Theo buổi học', 'By session') + '">';
      lt.chuong.forEach(function(c) {
        c.buoi.forEach(function(b) {
          so++;
          phamVi['buoi' + so] = b.bai.concat(b.lamThem || []);
          html += '<option value="buoi' + so + '">' + sraT('Buổi ', 'Session ') + so + ' · ' + an(en && b.tenEn || b.ten) + '</option>';
        });
      });
      html += '</optgroup>';
    }
    if (ds) {
      html += '<optgroup label="' + sraT('Theo chặng', 'By stage') + '">';
      ds.chang.forEach(function(c) {
        phamVi['chang:' + c.id] = c.bai;
        thuTu = thuTu.concat(c.bai);
        html += '<option value="chang:' + an(c.id) + '">' + an(en && c.tenEn || c.ten) + '</option>';
      });
      html += '</optgroup>';
    }
    $('locBai').innerHTML = html;
  }

  function napTen(ids) {
    return Promise.all(ids.filter(function(id) { return !(id in tenBai); }).map(function(id) {
      return fetch('thu-thach/' + id + '.json', { cache: 'no-cache' })
        .then(function(r) { if (!r.ok) throw new Error(); return r.json(); })
        .then(function(d) { tenBai[id] = en && d.tieuDeEn || d.tieuDe || id; })
        .catch(function() { tenBai[id] = id; });   // bài đã đổi mã hoặc bị bỏ
    }));
  }

  // Bài đã làm, xếp theo thứ tự ở trang chọn bài; bài lạ xếp cuối
  function baiDaLam(cacEm) {
    let co = {};
    cacEm.forEach(function(e) { Object.keys(e.tienDo).forEach(function(id) { co[id] = 1; }); });
    let ra = thuTu.filter(function(id) { return co[id]; });
    ra.forEach(function(id) { delete co[id]; });
    return ra.concat(Object.keys(co).sort());
  }

  // ---------- Bảng ----------

  let xep = { cot: 'ten', giam: false };
  let dang = { cacEm: [], ids: [] };   // những gì đang hiện, dùng lại khi xuất Excel
  let luotVe = 0;

  function cacLop() {
    let ra = {};
    Object.values(lopHoc).forEach(function(e) { ra[SRAKetQua.khoa('', e.lop)] = e.lop; });
    return Object.entries(ra).sort(function(a, b) { return a[1].localeCompare(b[1], 'vi', { numeric: true }); });
  }

  async function veTatCa() {
    let ds = cacLop();
    let chon = $('locLop').value;
    $('locLop').innerHTML = '<option value="">' + sraT('Tất cả', 'All') + '</option>' + ds.map(function(l) {
      return '<option value="' + an(l[0]) + '">' + (an(l[1]) || sraT('Chưa ghi lớp', 'No class')) + '</option>';
    }).join('');
    if (ds.some(function(l) { return l[0] == chon; })) $('locLop').value = chon;
    await veBang();
  }

  const COT = [
    ['ten', 'Họ và tên', 'Full name'], ['lop', 'Lớp', 'Class'], ['dat', 'Bài đạt', 'Passed'],
    ['sao', 'Sao', 'Stars'], ['cau', 'Câu hỏi', 'Questions'], ['nop', 'Nộp gần nhất', 'Last submitted'],
  ];
  function giaTri(e, cot) {
    if (cot == 'cau') return e.t.cau ? e.t.dung / e.t.cau : -1;
    if (cot == 'nop') return e.cacLanNop[e.cacLanNop.length - 1];
    return e.t[cot];
  }

  function xepHang(ds) {
    return ds.sort(function(a, b) {
      let k = 0;
      if (xep.cot != 'ten' && xep.cot != 'lop') {
        let x = giaTri(a, xep.cot), y = giaTri(b, xep.cot);
        k = x < y ? -1 : x > y ? 1 : 0;
      }
      if (xep.cot == 'ten') k = SRAKetQua.soSanhTen({ ten: a.ten, lop: '' }, { ten: b.ten, lop: '' });
      return (xep.giam ? -k : k) || (xep.cot == 'lop' && xep.giam ? -1 : 1) * SRAKetQua.soSanhTen(a, b);
    });
  }

  function o(b) {
    if (!b) return '<td></td>';
    return '<td class="o s' + b.sao + '">' + b.sao + ' ★' + (b.cauHoi ? '<small>' + b.cauHoi.dung + '/' + b.cauHoi.tong + '</small>' : '') + '</td>';
  }

  async function veBang() {
    let luot = ++luotVe;
    let tatCa = Object.entries(lopHoc);
    $('vungBang').hidden = !tatCa.length;
    if (!tatCa.length) return;

    let lop = $('locLop').value;
    let cacEm = tatCa.filter(function(x) { return !lop || SRAKetQua.khoa('', x[1].lop) == lop; })
      .map(function(x) { return Object.assign({ khoa: x[0] }, x[1]); });
    let ids = phamVi[$('locBai').value] || baiDaLam(cacEm);
    await napTen(ids);
    if (luot != luotVe) return;   // đã chọn phạm vi khác trong lúc chờ

    cacEm.forEach(function(e) { e.t = SRAKetQua.tong(e.tienDo, ids); });
    xepHang(cacEm);
    dang = { cacEm: cacEm, ids: ids };

    let tongDat = 0, tongCau = 0, tongDung = 0;
    cacEm.forEach(function(e) { tongDat += e.t.dat; tongCau += e.t.cau; tongDung += e.t.dung; });
    let phanTram = function(a, b) { return b ? Math.round(a / b * 100) + '%' : '–'; };
    $('tomTat').innerHTML = [
      [cacEm.length, sraT('học sinh đã nộp', cacEm.length == 1 ? 'student submitted' : 'students submitted')],
      [ids.length, sraT('bài trong bảng', ids.length == 1 ? 'lesson in the table' : 'lessons in the table')],
      [phanTram(tongDat, cacEm.length * ids.length), sraT('số lượt bài đã đạt', 'of lessons passed')],
      [phanTram(tongDung, tongCau), sraT('câu hỏi đúng ngay lần đầu', 'questions right on the first try')],
    ].map(function(x) { return '<div class="o-so"><b>' + x[0] + '</b><span>' + x[1] + '</span></div>'; }).join('');

    let dau = COT.map(function(c) {
      let day = xep.cot == c[0];
      return '<th scope="col" class="c-' + c[0] + '"' + (day ? ' aria-sort="' + (xep.giam ? 'descending' : 'ascending') + '"' : '') + '>' +
        '<button type="button" data-xep="' + c[0] + '">' + sraT(c[1], c[2]) + (day ? (xep.giam ? ' ▼' : ' ▲') : '') + '</button></th>';
    }).join('');
    $('bang').innerHTML =
      '<thead><tr>' + dau + ids.map(function(id) {
        return '<th scope="col" class="c-bai" title="' + an(tenBai[id]) + '"><span>' + an(tenBai[id]) + '</span></th>';
      }).join('') + '</tr></thead><tbody>' +
      cacEm.map(function(e) {
        return '<tr><th scope="row" class="c-ten"><button type="button" data-em="' + an(e.khoa) + '">' + an(e.ten) + '</button></th>' +
          '<td>' + an(e.lop) + '</td><td class="so-phai">' + e.t.dat + ' / ' + ids.length + '</td><td class="so-phai">' + e.t.sao + '</td>' +
          '<td class="so-phai">' + (e.t.cau ? e.t.dung + ' / ' + e.t.cau : '–') + '</td><td class="so-phai">' + ngayChu(giaTri(e, 'nop')) + '</td>' +
          ids.map(function(id) { return o(e.tienDo[id]); }).join('') + '</tr>';
      }).join('') + '</tbody><tfoot><tr><th scope="row" class="c-ten">' + sraT('Số em đạt', 'Students passed') + '</th><td colspan="5"></td>' +
      ids.map(function(id) {
        return '<td>' + cacEm.filter(function(e) { return e.tienDo[id] && e.tienDo[id].sao; }).length + ' / ' + cacEm.length + '</td>';
      }).join('') + '</tr></tfoot>';

    $('xoaLop').textContent = lop ? sraT('Xóa lớp này khỏi bảng', 'Remove this class') : sraT('Xóa cả bảng', 'Clear the table');
  }

  // ---------- Chi tiết một em ----------

  function moEm(khoa) {
    let e = lopHoc[khoa];
    let ids = baiDaLam([e]);
    return napTen(ids).then(function() {
      let $h = $('chiTiet');
      $h.innerHTML = '<form method="dialog"><div class="ct-dau"><h2 id="ctTen">' + an(e.ten) + '</h2><button class="nut" value="dong">' + sraT('Đóng', 'Close') + '</button></div></form>' +
        (e.mayChu ? '<div class="hang-nut"><button type="button" class="nut" id="ctPin">' + sraT('Đặt lại mã PIN', 'Reset PIN') + '</button></div><p class="bao" id="ctBao" role="status"></p>' :
        '<form id="ctSua" class="hang-nhap"><div class="o-nhap rong"><label for="ctNhapTen">' + sraT('Họ và tên', 'Full name') + '</label><input id="ctNhapTen" maxlength="80" required value="' + an(e.ten) + '"></div>' +
        '<div class="o-nhap"><label for="ctNhapLop">' + sraT('Lớp', 'Class') + '</label><input id="ctNhapLop" maxlength="20" value="' + an(e.lop) + '"></div>' +
        '<button class="nut">' + sraT('Lưu tên và lớp', 'Save name and class') + '</button></form>') +
        '<p class="mo-ta">' + (e.mayChu ? sraT('Lưu lên lớp gần nhất ', 'Last saved to the class on ') : sraT('Đã nộp ', 'Submitted ') + e.cacLanNop.length + sraT(' lần, gần nhất ', e.cacLanNop.length == 1 ? ' time, last on ' : ' times, last on ')) + ngayChu(e.cacLanNop[e.cacLanNop.length - 1]) + '</p>' +
        '<div class="cuon"><table><thead><tr>' + [['Bài', 'Lesson'], ['Sao', 'Stars'], ['Câu hỏi', 'Questions'], ['Số lần chạy', 'Runs'], ['Gợi ý đã xem', 'Hints seen'], ['Nhanh nhất', 'Fastest'], ['Ít khối nhất', 'Fewest blocks'], ['Làm gần nhất', 'Last worked on']].concat(e.mayChu ? [['Bài làm', 'Program']] : [])
          .map(function(c) { return '<th scope="col">' + sraT(c[0], c[1]) + '</th>'; }).join('') + '</tr></thead><tbody>' +
        ids.map(function(id) {
          let b = e.tienDo[id];
          return '<tr><th scope="row">' + an(tenBai[id]) + '</th><td class="o s' + b.sao + '">' + b.sao + ' ★</td><td>' + (b.cauHoi ? b.cauHoi.dung + ' / ' + b.cauHoi.tong : '–') + '</td><td>' + b.soLanChay + '</td><td>' + b.goiYDaXem + '</td>' +
            '<td>' + (b.thoiGianTotNhat === undefined ? '–' : b.thoiGianTotNhat.toLocaleString(en ? 'en' : 'vi') + ' s') + '</td><td>' + (b.soKhoiItNhat === undefined ? '–' : b.soKhoiItNhat) + '</td><td>' + ngayChu(b.capNhat) + '</td>' +
            (!e.mayChu ? '' : '<td>' + (e.mayChu.coMa.indexOf(id) >= 0 ? '<a class="lien-ket" target="_blank" href="../index.html?baiTap=' + encodeURIComponent(id) + '&amp;baiLam=' + an(e.mayChu.id) + '">' + sraT('Mở bài làm', 'Open program') + '</a>' : '–') + '</td>') + '</tr>';
        }).join('') + '</tbody></table></div>' +
        '<p><button type="button" class="nut nguy-hiem" id="ctXoa">' + (e.mayChu ? sraT('Xóa em này khỏi lớp', 'Delete this student from the class') : sraT('Xóa em này khỏi bảng', 'Remove this student')) + '</button></p>';
      if (e.mayChu) $('ctPin').addEventListener('click', function() {
        if (!confirm(sraT('Đặt mã PIN mới cho ' + e.ten + '? Mã cũ không dùng được nữa, các máy em đang vào phải vào lại.', 'Set a new PIN for ' + e.ten + '? The old one stops working and the student must join again on every device.'))) return;
        SRALopMayChu.datLaiPin(e.mayChu.id).then(function(pin) {
          $('ctBao').className = 'bao';
          $('ctBao').textContent = sraT('Mã PIN mới: ' + pin + '. Đưa cho em ngay, đóng hộp này là không xem lại được.', 'New PIN: ' + pin + '. Give it to the student now; it cannot be shown again.');
        }).catch(function(l) { $('ctBao').className = 'bao loi'; $('ctBao').textContent = l.message; });
      });
      if (!e.mayChu) $('ctSua').addEventListener('submit', function(ev) {
        ev.preventDefault();
        let ten = $('ctNhapTen').value.replace(/\s+/g, ' ').trim(), lop = $('ctNhapLop').value.trim();
        if (!ten) return;
        let trung = lopHoc[SRAKetQua.khoa(ten, lop)];
        if (trung && trung != e && !confirm(sraT('Bảng đã có ' + ten + ' ở lớp này. Gộp hai em thành một?', ten + ' is already in this class. Merge the two students into one?'))) return;
        delete lopHoc[khoa];
        SRAKetQua.them(lopHoc, Object.assign({}, e, { ten: ten, lop: lop }));
        luu();
        $h.close();
        veTatCa();
      });
      $('ctXoa').addEventListener('click', async function() {
        if (e.mayChu) {
          if (!confirm(sraT('Xóa ' + e.ten + ' cùng mọi bài làm của em trên máy chủ? Không thể hoàn tác.', 'Delete ' + e.ten + ' and all their work from the server? This cannot be undone.'))) return;
          try { await SRALopMayChu.xoaEm(e.mayChu.id); } catch (l) { $('ctBao').className = 'bao loi'; $('ctBao').textContent = l.message; return; }
        } else if (!confirm(sraT('Xóa ' + e.ten + ' khỏi bảng? Muốn có lại thì thêm lại tệp hoặc mã của em.', 'Remove ' + e.ten + ' from the table? To get them back, add their file or code again.'))) return;
        delete lopHoc[khoa];
        luu();
        $h.close();
        veTatCa();
      });
      $h.showModal();
    });
  }

  // ---------- Xuất Excel ----------

  function xuatExcel() {
    let ids = dang.ids, cacEm = dang.cacEm;
    let trangSao = [COT.map(function(c) { return sraT(c[1], c[2]); })];
    trangSao[0].splice(4, 1, sraT('Câu đúng ngay lần đầu', 'Questions right first try'), sraT('Số câu đã trả lời', 'Questions answered'));
    let trangCau = [[sraT('Họ và tên', 'Full name'), sraT('Lớp', 'Class')]];
    ids.forEach(function(id) { trangSao[0].push(tenBai[id]); trangCau[0].push(tenBai[id]); });
    cacEm.forEach(function(e) {
      trangSao.push([e.ten, e.lop, e.t.dat, e.t.sao, e.t.dung, e.t.cau, ngayChu(giaTri(e, 'nop'))].concat(ids.map(function(id) {
        return e.tienDo[id] ? e.tienDo[id].sao : null;
      })));
      trangCau.push([e.ten, e.lop].concat(ids.map(function(id) {
        let c = (e.tienDo[id] || {}).cauHoi;
        return c ? c.dung : null;
      })));
    });
    let rongBai = ids.map(function() { return 14; });
    return SRAExcel.tao([
      { ten: sraT('Sao', 'Stars'), rong: [28, 8, 9, 7, 14, 14, 14].concat(rongBai), hang: trangSao },
      { ten: sraT('Câu hỏi đúng', 'Questions right'), rong: [28, 8].concat(rongBai), hang: trangCau },
    ]).then(function(blob) {
      let lop = $('locLop').value ? $('locLop').selectedOptions[0].textContent : '';
      SRATrang.taiVe(blob, SRATrang.tenTep([sraT('ket qua', 'results'), lop, new Date().toISOString().slice(0, 10)].join(' ')) + '.xlsx');
    });
  }

  // ---------- Nút bấm ----------

  $('chonTep').addEventListener('click', function() { $('tep').click(); });
  $('tep').addEventListener('change', async function() {
    await themTep(this.files);
    this.value = '';
  });
  // Thả tệp ở đâu trên trang cũng nhận, để lỡ tay không bị trình duyệt mở tệp
  document.addEventListener('dragover', function(e) { e.preventDefault(); $('nhan').classList.add('dang-keo'); });
  document.addEventListener('dragleave', function(e) { if (!e.relatedTarget) $('nhan').classList.remove('dang-keo'); });
  document.addEventListener('drop', function(e) {
    e.preventDefault();
    $('nhan').classList.remove('dang-keo');
    if (e.dataTransfer.files.length) themTep(e.dataTransfer.files);
  });
  $('themMa').addEventListener('click', async function() {
    let ma = SRAKetQua.timMa($('ma').value);
    if (!ma.length) {
      bao('', [sraT('Không thấy mã nào. Mã kết quả bắt đầu bằng SRA1.', 'No code found. Results codes start with SRA1.')]);
      return;
    }
    await themNhieu(ma.map(function(m, i) {
      return { nhan: sraT('Mã thứ ', 'Code ') + (i + 1), doc: function() { return SRAKetQua.docMa(m); } };
    }));
    $('ma').value = '';
  });
  $('locLop').addEventListener('change', veBang);
  $('locBai').addEventListener('change', veBang);
  $('taiExcel').addEventListener('click', xuatExcel);
  $('xoaLop').addEventListener('click', function() {
    let lop = $('locLop').value;
    let xoa = Object.keys(lopHoc).filter(function(k) { return !lop || SRAKetQua.khoa('', lopHoc[k].lop) == lop; });
    if (!confirm(sraT('Xóa ' + xoa.length + ' học sinh khỏi bảng trên máy này? Không thể hoàn tác.', 'Remove ' + xoa.length + ' student(s) from the table on this device? This cannot be undone.'))) return;
    xoa.forEach(function(k) { delete lopHoc[k]; });
    luu();
    bao('');
    veTatCa();
  });
  $('bang').addEventListener('click', function(ev) {
    let b = ev.target.closest('button');
    if (!b) return;
    if (b.dataset.em) { moEm(b.dataset.em); return; }
    let cot = b.dataset.xep;
    // Cột số: lần bấm đầu xếp từ cao xuống thấp
    xep = { cot: cot, giam: xep.cot == cot ? !xep.giam : cot != 'ten' && cot != 'lop' };
    veBang();
  });

  napDanhMuc().then(veTatCa).then(function() { SRALopMayChu.mo(nhanTuMayChu); });
})();
