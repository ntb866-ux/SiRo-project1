// Sân Robot Ảo – phần "Lớp trên máy chủ" của trang giáo viên: đăng nhập, tạo lớp, lấy kết quả vào bảng.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3. Nạp trước lop-hoc.js.
window.SRALopMayChu = (function() {
  const KHOA = 'sanRobotAo.gv.v1';
  const $k = document.getElementById('mayChu');
  let dsLop = [], nhanBang = null;

  const token = function() { try { return localStorage.getItem(KHOA); } catch (e) { return null; } };
  function datToken(t) { try { if (t) localStorage.setItem(KHOA, t); else localStorage.removeItem(KHOA); } catch (e) {} }
  function an(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }

  function goi(phuong, duong, than) {
    return SRAMayChu.goi(phuong, '/gv' + duong, { token: token(), than: than }).catch(function(e) {
      if (e.trangThai == 401) { datToken(null); ve(); }
      throw e;
    });
  }
  function bao(chu, loi) {
    let $b = $k.querySelector('.bao');
    $b.textContent = chu;
    $b.className = 'bao' + (loi ? ' loi' : '');
  }
  // Chạy một việc: khóa nút trong lúc chờ, báo lỗi nếu có
  function lam(nut, viec) {
    if (nut) nut.disabled = true;
    return Promise.resolve().then(viec).catch(function(e) { bao(e.message, true); }).finally(function() { if (nut) nut.disabled = false; });
  }

  function ve() {
    let ruot;
    if (!token()) {
      ruot = '<p class="mo-ta">' + sraT('Học sinh vào lớp bằng mã thì kết quả và bài làm tự gửi về đây, khỏi nộp tệp.', 'When students join with a class code, their results and programs arrive here on their own. No files needed.') + '</p>' +
        '<form class="hang-nhap" data-viec="vao"><div class="o-nhap"><label for="gvMatKhau">' + sraT('Mật khẩu máy chủ', 'Server password') + '</label><input id="gvMatKhau" type="password" autocomplete="current-password" required></div>' +
        '<button class="nut chinh">' + sraT('Đăng nhập', 'Sign in') + '</button></form>';
    } else {
      ruot = (dsLop.length ? '<ul class="ds-lop">' + dsLop.map(function(l) {
        return '<li data-lop="' + an(l.id) + '"><div><b>' + an(l.ten) + '</b><span>' + l.soEm + sraT(' em', l.soEm == 1 ? ' student' : ' students') + (l.moCua ? '' : sraT(' · không nhận em mới', ' · closed to new students')) + '</span></div>' +
          '<code title="' + sraT('Mã lớp', 'Class code') + '">' + an(l.ma) + '</code><div class="hang-nut">' +
          '<button type="button" class="nut chinh" data-viec="lay">' + sraT('Xem kết quả', 'See results') + '</button>' +
          '<button type="button" class="nut" data-viec="chep">' + sraT('Chép liên kết vào lớp', 'Copy join link') + '</button>' +
          '<button type="button" class="nut" data-viec="khoa">' + (l.moCua ? sraT('Ngừng nhận em mới', 'Close to new students') : sraT('Nhận em mới', 'Open to new students')) + '</button>' +
          '<button type="button" class="nut nguy-hiem" data-viec="xoa">' + sraT('Xóa lớp', 'Delete class') + '</button></div></li>';
      }).join('') + '</ul>' : '<p class="mo-ta">' + sraT('Chưa có lớp nào. Tạo lớp đầu tiên ở dưới.', 'No classes yet. Create your first one below.') + '</p>') +
        '<form class="hang-nhap" data-viec="tao"><div class="o-nhap"><label for="gvTenLop">' + sraT('Tên lớp mới', 'New class name') + '</label><input id="gvTenLop" maxlength="20" autocomplete="off" placeholder="6A1" required></div>' +
        '<button class="nut">' + sraT('Tạo lớp', 'Create class') + '</button>' +
        '<button type="button" class="nut" data-viec="ra">' + sraT('Đăng xuất', 'Sign out') + '</button></form>';
    }
    $k.innerHTML = '<h2>' + sraT('Lớp trên máy chủ', 'Classes on the server') + '</h2>' + ruot + '<p class="bao" role="status"></p>';
  }

  async function napDS() {
    dsLop = (await goi('GET', '/lop')).lop;
    ve();
  }

  async function lay(lop) {
    bao(sraT('Đang lấy kết quả lớp ', 'Getting results for ') + lop.ten + '…');
    let em = {}, em0 = '', bai0 = '', con = true;
    while (con) {
      let r = await goi('GET', '/lop/' + lop.id + '?em=' + em0 + '&bai=' + encodeURIComponent(bai0));
      if (r.em) r.em.forEach(function(h) { em[h.id] = { id: h.id, ten: h.bietDanh, bai: {}, coMa: [], luc: 0 }; });
      r.bai.forEach(function(b) {
        em0 = b.em; bai0 = b.id;
        let h = em[b.em];
        if (!h) return;                      // em vừa vào sau khi trang đầu được đọc
        h.bai[b.id] = SRAKetQua.sachBai(b.banGhi);
        if (b.coMa) h.coMa.push(b.id);
        h.luc = Math.max(h.luc, b.capNhat);
      });
      con = r.con;
    }
    em = Object.values(em);
    await nhanBang(lop, em);
    bao(sraT('Đã lấy kết quả của ' + em.length + ' em lớp ' + lop.ten + '. Muốn xem mới hơn thì bấm lại.', 'Got results for ' + em.length + ' student(s) in ' + lop.ten + '. Press again to refresh.'));
  }

  $k.addEventListener('submit', function(ev) {
    ev.preventDefault();
    let f = ev.target;
    lam(f.querySelector('button'), async function() {
      if (f.dataset.viec == 'vao') {
        datToken((await SRAMayChu.goi('POST', '/gv/vao', { than: { matKhau: f.querySelector('input').value } })).token);
        await napDS();
      } else {
        let l = (await goi('POST', '/lop', { ten: f.querySelector('input').value })).lop;
        await napDS();
        bao(sraT('Đã tạo lớp ' + l.ten + '. Mã lớp: ' + l.ma, 'Created ' + l.ten + '. Class code: ' + l.ma));
      }
    });
  });

  $k.addEventListener('click', function(ev) {
    let nut = ev.target.closest('button[data-viec]');
    if (!nut) return;
    let li = nut.closest('[data-lop]'), l = li && dsLop.find(function(x) { return x.id == li.dataset.lop; });
    lam(nut, async function() {
      if (nut.dataset.viec == 'ra') {
        SRAMayChu.goi('POST', '/roi', { token: token() }).catch(function() {});
        datToken(null);
        ve();
      } else if (nut.dataset.viec == 'lay') {
        await lay(l);
      } else if (nut.dataset.viec == 'chep') {
        let link = new URL('vao-lop.html?lop=' + l.ma, location.href).href;
        try { await navigator.clipboard.writeText(link); bao(sraT('Đã chép: ', 'Copied: ') + link); } catch (e) { bao(link); }
      } else if (nut.dataset.viec == 'khoa') {
        await goi('POST', '/lop/' + l.id, { moCua: !l.moCua });
        await napDS();
      } else if (nut.dataset.viec == 'xoa') {
        if (!confirm(sraT('Xóa lớp ' + l.ten + ' cùng toàn bộ bài làm của ' + l.soEm + ' em trên máy chủ? Không thể hoàn tác.', 'Delete ' + l.ten + ' and all work by its ' + l.soEm + ' student(s) from the server? This cannot be undone.'))) return;
        await goi('DELETE', '/lop/' + l.id);
        await nhanBang(l, []);
        await napDS();
        bao(sraT('Đã xóa lớp ', 'Deleted ') + l.ten + '.');
      }
    });
  });

  return {
    // nhan(lop, [em]) đưa kết quả vào bảng, do lop-hoc.js đặt
    mo: function(nhan) {
      if (!SRAMayChu.bat) return;
      nhanBang = nhan;
      $k.hidden = false;
      ve();
      if (token()) lam(null, napDS);
    },
    datLaiPin: function(id) { return goi('POST', '/em/' + id + '/pin').then(function(r) { return r.pin; }); },
    xoaEm: function(id) { return goi('DELETE', '/em/' + id).then(napDS); },
  };
})();
