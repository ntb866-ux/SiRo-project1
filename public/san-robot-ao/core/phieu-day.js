// Sân Robot Ảo – phiếu dạy cho giáo viên: đọc lo-trinh/chinh.json và lo-trinh/phieu-day.json,
// dựng mỗi buổi thành một trang A4 để xem trên màn hình hoặc in.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// phieu-day.html?buoi=5 mở phiếu buổi 5, ?buoi=tat-ca xếp cả 26 phiếu để in một lượt.
// Buổi và phiếu khớp nhau qua trường "ma", nên đổi thứ tự buổi không làm lệch phiếu.
(function() {
  const $phieu = document.getElementById('phieu');
  const $chon = document.getElementById('chonBuoi');
  const TAT_CA = 'tat-ca';

  function an(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  const chu = (s) => an(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');

  function docJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function(r) {
      if (!r.ok) throw new Error(url + ' (' + r.status + ')');
      return r.json();
    });
  }

  function lienKetBai(id, ten) {
    return '<a href="../index.html?baiTap=' + encodeURIComponent(id) + '&amp;loTrinh=1">' + an(ten[id] || id) + '</a>';
  }

  function muc(tieuDe, ruot) {
    return '<section><h2>' + tieuDe + '</h2><div class="ruot">' + ruot + '</div></section>';
  }

  function vePhieu(b, p, ten) {
    let lamThem = b.buoi.lamThem || [];
    let dau = '<header><p class="chuong">' + an(b.chuong.ten) + '</p>' +
      '<h1><span>Buổi ' + b.so + '</span> ' + an(b.buoi.ten) + '</h1>' +
      '<p class="bai">Bài: ' + b.buoi.bai.map((id) => lienKetBai(id, ten)).join(', ') +
      (lamThem.length ? '. Làm thêm: ' + lamThem.map((id) => lienKetBai(id, ten)).join(', ') : '') + '.</p></header>';
    if (!p) return '<article class="phieu">' + dau + '<p>Buổi này chưa có phiếu dạy.</p></article>';
    return '<article class="phieu">' + dau +
      muc('Mục tiêu', '<ul>' + p.mucTieu.map((m) => '<li>' + chu(m) + '</li>').join('') + '</ul>') +
      muc('Nguyên lí khoa học', p.nguyenLi.map((d) => '<p>' + chu(d) + '</p>').join('')) +
      muc('Nói với học sinh', '<ul>' + p.noiVoiHocSinh.map((d) => '<li>' + chu(d) + '</li>').join('') + '</ul>') +
      muc('Lỗi hay gặp', '<table class="loi-hay-gap"><thead><tr><th>Trên sân thấy</th><th>Vì sao</th><th>Hỏi hoặc làm</th></tr></thead><tbody>' +
        p.loiHayGap.map((l) => '<tr><td>' + chu(l.thay) + '</td><td>' + chu(l.viSao) + '</td><td>' + chu(l.hoi) + '</td></tr>').join('') +
        '</tbody></table>') +
      muc('Gợi ý theo từng mức', p.goiY.map((g) =>
        '<div class="goi-y"><h3>' + an(ten[g.bai] || g.bai) + '</h3><ol>' +
        g.muc.map((m) => '<li>' + chu(m) + '</li>').join('') + '</ol></div>').join('') +
        '<p class="xong-som"><b>Xong sớm:</b> ' + chu(p.xongSom) + '</p>') +
      '</article>';
  }

  // Buổi trong địa chỉ trang: số từ 1 tới n, hoặc "tat-ca"
  function dangXem(n) {
    let v = new URLSearchParams(location.search).get('buoi');
    if (v == TAT_CA) return TAT_CA;
    let so = parseInt(v, 10);
    return so >= 1 && so <= n ? so : 1;
  }

  function datLienKet(a, so, n) {
    let co = so >= 1 && so <= n;
    a.hidden = !co;
    if (co) a.href = '?buoi=' + so;
  }

  Promise.all([SRALoTrinh.doc(''), docJSON('lo-trinh/phieu-day.json')]).then(async function(kq) {
    let cac = [];
    kq[0].chuong.forEach((c) => c.buoi.forEach((b) => cac.push({ so: cac.length + 1, buoi: b, chuong: c })));
    let phieu = kq[1].phieu, n = cac.length;
    let xem = dangXem(n);

    $chon.innerHTML = cac.map((b) => '<option value="' + b.so + '">' + b.so + '. ' + an(b.buoi.ten) + '</option>').join('') +
      '<option value="' + TAT_CA + '">Cả ' + n + ' phiếu (để in)</option>';
    $chon.value = xem;
    $chon.addEventListener('change', () => { location.search = '?buoi=' + $chon.value; });
    datLienKet(document.getElementById('truoc'), xem - 1, n);
    datLienKet(document.getElementById('sau'), xem + 1, n);
    document.getElementById('nutIn').textContent = xem == TAT_CA ? 'In cả ' + n + ' phiếu' : 'In phiếu này';

    let hien = xem == TAT_CA ? cac : [cac[xem - 1]];
    let ten = {};
    let ids = [].concat(...hien.map((b) => b.buoi.bai.concat(b.buoi.lamThem || [])));
    await Promise.all(ids.map((id) => docJSON('thu-thach/' + id + '.json').then((d) => { ten[id] = d.tieuDe; }).catch(() => {})));

    $phieu.innerHTML = hien.map((b) => vePhieu(b, phieu[b.buoi.ma], ten)).join('');
    if (xem != TAT_CA) {
      document.title = 'Phiếu dạy buổi ' + xem + ' · Sân Robot Ảo';
      document.getElementById('ve').href = 'index.html?xem=buoi&giaoVien=1#buoi-' + xem;
    }
    document.documentElement.setAttribute('data-san-sang', '1');
  }).catch(function(e) {
    $phieu.innerHTML = '<p class="loi">Không tải được phiếu dạy: ' + an(e.message) + '</p>';
  });

  document.getElementById('nutIn').addEventListener('click', () => window.print());
})();
