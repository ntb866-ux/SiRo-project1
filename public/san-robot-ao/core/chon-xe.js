// Blocksbot – vào bài thì hỏi học sinh dùng robot mẫu hay tự lắp robot, và nhớ xe của từng bài.
// Copyright (C) 2026 những người đóng góp cho Blocksbot. GPL v3.
//
//   Robot mẫu     xe lắp sẵn theo tệp code-mau/<mã-bài>.json. Bảng Lắp ráp xe sửa được mọi thứ trên xe này.
//   Tự lắp robot  xe trống (khung, hai bánh, mạch chủ), mở luôn bảng Lắp ráp xe.
//   Xe lần trước  xe học sinh đã sửa hoặc đã tự lắp ở bài này, lưu trong trình duyệt.
//
// Không hỏi khi địa chỉ có ?xe=mau (mở sẵn code mẫu) hoặc ?chonXe=0 (chiếu bài, bộ kiểm tra).
// Nạp sau code-mau.js.
(function() {
  const CM = SRA.codeMau;
  const KHOA = 'sanRobotAo.xeBai.v1';      // { mã bài: { kieu: 'mau' | 'tu', xe: cấu hình lắp, dung: đang dùng xe này, nho } }
  const XE_TRONG = { banh: 'thuong', sa: [], duoi: [], tren: [], gam: [], but: false, co: null };
  const L = SRALinhKien;
  const thamSo = new URLSearchParams(location.search);
  const boQua = thamSo.get('xe') == 'mau' || thamSo.get('chonXe') == '0' || !!SRA.xemBaiLam;

  let kieu = 'mau';          // xe trên sân bắt đầu từ robot mẫu hay từ xe trống
  let nho = {};              // xe gần nhất của từng kiểu { mau, tu }: đổi qua lại trong bảng lắp ráp không mất xe
  let anhMau = null, $hop = null, traLai = null, khoaVe = null;

  // ---------- Lưu xe của từng bài ----------
  function docTatCa() { try { return JSON.parse(localStorage.getItem(KHOA)) || {}; } catch (e) { return {}; } }
  function docLuu() {
    let b = docTatCa()[SRA.bai.id];
    return b && b.xe && typeof b.xe == 'object' ? b : null;
  }
  function ghi(ban) {
    if (SRA.xemBaiLam) return;               // giáo viên đang xem bài của học sinh
    try {
      let d = docTatCa();
      d[SRA.bai.id] = ban;
      localStorage.setItem(KHOA, JSON.stringify(d));
      if (SRA.tienDo.khiDoi) SRA.tienDo.khiDoi(SRA.bai.id, 'ma');
    } catch (e) { /* trình duyệt chặn bộ nhớ: xe vẫn dùng được trong lần mở này */ }
  }
  function ngungDungXeLuu() { let b = docLuu(); if (b) ghi(Object.assign(b, { dung: false })); }

  const chuan = (xe) => L.chuanHoaCauHinh(xe);
  const giong = (a, b) => JSON.stringify(chuan(a)) == JSON.stringify(chuan(b));
  const xeDangDung = () => robot.sraBanLap ? robot.sraBanLap.cauHinh : CM.xeMau();

  SRA.chonXe = {
    cauHinhMau: function() { return chuan(CM.xeMau()); },
    // Bảng lắp ráp gọi sau mỗi lần đổi xe
    luu: function(c) {
      if (giong(c, CM.xeMau())) ngungDungXeLuu();
      else ghi({ kieu: kieu, xe: c, dung: true, nho: nho });
    },
    kieu: () => kieu,
    // Nhớ xe đã lưu có đang được dùng không; gọi hàm trả về để đặt lại như lúc này
    nhoXeLuu: function() {
      let b = docLuu(), dung = !!(b && b.dung);
      return function() { let nay = docLuu(); if (dung && nay) ghi(Object.assign(nay, { dung: true })); };
    },
    // Bảng lắp ráp đổi giữa "lắp thêm vào robot mẫu" và "lắp robot từ đầu": cất xe đang lắp, trả về xe của kiểu mới
    doiKieu: function(k, xeDangLap) {
      nho[kieu] = xeDangLap;
      kieu = k;
      return chuan(nho[k] || (k == 'tu' ? XE_TRONG : CM.xeMau()));
    },
    // 'mau': đúng robot mẫu, 'sua': robot mẫu đã sửa, 'tu': xe tự lắp
    trangThai: function() { return giong(xeDangDung(), CM.xeMau()) ? 'mau' : kieu == 'tu' ? 'tu' : 'sua'; },
    mo: mo,
  };

  // ---------- Đổi xe ----------
  const dangChay = () => typeof skulpt != 'undefined' && skulpt.running;
  function dungXe(k, xe) {
    nho[kieu] = xeDangDung();
    kieu = k;
    return CM.lapXe(xe).then(capNhat);
  }
  function dungMau() {
    ngungDungXeLuu();
    if (SRA.chonXe.trangThai() == 'mau') { kieu = 'mau'; return Promise.resolve(); }
    return dungXe('mau', CM.xeMau());
  }
  // Nút "Về robot mẫu" và nút "Mở code mẫu" cũng đi qua đây
  let napLaiGoc = CM.napLaiXe;
  CM.napLaiXe = function() {
    if (dangChay()) return Promise.resolve();
    ngungDungXeLuu();
    nho[kieu] = xeDangDung();
    kieu = 'mau';
    return napLaiGoc.apply(this, arguments).then(capNhat);
  };

  // ---------- Ảnh chụp chiếc xe đang đứng trên sân ----------
  // Chỉ vẽ các lưới của xe lên nền sáng, bằng một máy quay riêng: không đụng tới hình đang hiện.
  function chupXe() {
    const RONG = 480, CAO = 300;
    let scene = babylon.scene, rtt, cam;
    try {
      let luoi = robot.sraLuoi.filter((m) => m.isEnabled() && m.isVisible);
      let thap = new BABYLON.Vector3(1e9, 1e9, 1e9), cao = thap.scale(-1);
      luoi.forEach(function(m) {
        m.computeWorldMatrix(true);
        let b = m.getBoundingInfo().boundingBox;
        thap = BABYLON.Vector3.Minimize(thap, b.minimumWorld); cao = BABYLON.Vector3.Maximize(cao, b.maximumWorld);
      });
      let tam = thap.add(cao).scale(0.5), huong = robot.body.absoluteRotationQuaternion.toEulerAngles().y;
      let a = huong - 0.75, xa = cao.subtract(thap).length() * 1.95;
      cam = new BABYLON.FreeCamera('sraChupXe', tam.add(new BABYLON.Vector3(Math.sin(a) * xa * 0.85, xa * 0.52, Math.cos(a) * xa * 0.85)), scene, false);
      cam.fov = 0.62; cam.minZ = 1; cam.maxZ = 1000;
      cam.setTarget(tam);
      rtt = new BABYLON.RenderTargetTexture('sraChupXe', { width: RONG, height: CAO }, scene, false);
      rtt.samples = 4;
      rtt.activeCamera = cam;
      rtt.clearColor = new BABYLON.Color4(0.933, 0.945, 0.961, 1);
      rtt.renderList = luoi;
      rtt.render();
      let px = rtt.readPixels(), v = document.createElement('canvas');
      v.width = RONG; v.height = CAO;
      let c = v.getContext('2d'), anh = c.createImageData(RONG, CAO);
      for (let y = 0; y < CAO; y++) anh.data.set(px.subarray((CAO - 1 - y) * RONG * 4, (CAO - y) * RONG * 4), y * RONG * 4);
      for (let i = 3; i < anh.data.length; i += 4) anh.data[i] = 255;
      c.putImageData(anh, 0, 0);
      return v.toDataURL('image/jpeg', 0.88);
    } catch (e) {
      console.warn('[Blocksbot] Không chụp được ảnh xe:', e);
      return null;
    } finally {
      if (rtt) rtt.dispose();
      if (cam) cam.dispose();
    }
  }
  SRA.chonXe.chup = chupXe;

  // ---------- Hộp chọn xe ----------
  function an(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  const dsThietBi = (xe) => {
    let ds = SRABangLapRap.dsThietBi(xe).map((t) => t.ten + (t.cong ? ' (' + sraT('cổng ', 'port ') + t.cong + ')' : ''));
    return ds.length ? ds.join(', ') : sraT('chưa gắn thiết bị nào', 'nothing mounted yet');
  };

  function dong() {
    if (!$hop) return;
    $hop.remove(); $hop = null;
    document.removeEventListener('keydown', phim, true);
    if (traLai && document.contains(traLai)) traLai.focus();
  }
  function phim(e) {
    if (e.key == 'Escape') { e.preventDefault(); e.stopPropagation(); dong(); return; }
    if (e.key != 'Tab') return;
    let $n = $hop.find('button:not(:disabled)'), i = $n.index(document.activeElement);
    e.preventDefault();
    $n.eq((i + (e.shiftKey ? -1 : 1) + $n.length) % $n.length).trigger('focus');
  }

  function the(ma, chinh, anh, ten, moTa, ds, nut) {
    return '<div class="sra-cx-the">' + (anh ? '<img alt="" src="' + anh + '">' : '') +
      '<h3>' + ten + '</h3><p>' + moTa + '</p>' + (ds ? '<p class="sra-cx-ds">' + ds + '</p>' : '') +
      '<button type="button" class="sra-nut ' + (chinh ? 'chinh' : 'phu') + '" data-xe="' + ma + '">' + nut + '</button></div>';
  }

  // lanDau: vừa vào bài (xe trên sân đang là robot mẫu). Đóng hộp mà không chọn thì giữ xe đang có.
  function mo(lanDau) {
    if (dangChay()) return;
    dong();
    let luu = docLuu(), tiep = lanDau === true && luu && luu.dung;
    traLai = document.activeElement;
    let html = '<div class="sra-phu"><div class="sra-hop dat sra-hop-chon-xe" role="dialog" aria-modal="true" aria-labelledby="sraCxTen">' +
      '<h2 id="sraCxTen">' + sraT('Bạn dùng robot nào cho bài này?', 'Which robot will you use for this lesson?') + '</h2>' +
      '<div class="sra-cx-hang">' +
        the('mau', !tiep, anhMau, sraT('Robot mẫu', 'Sample robot'),
          sraT('Lắp sẵn đủ thiết bị cho bài. Bạn chỉ cần lập trình.', 'Everything this lesson needs is already mounted. You only write the program.'),
          '<b>' + sraT('Trên xe:', 'On the car:') + '</b> ' + an(dsThietBi(CM.xeMau())), sraT('Dùng robot mẫu', 'Use the sample robot')) +
        the('tu', false, SRA.GOC + 'xe/xe-trong.jpg', sraT('Tự lắp robot', 'Build your own'),
          sraT('Bắt đầu từ khung xe, hai bánh và mạch chủ. Bạn tự chọn cảm biến, thiết bị và chỗ gắn.', 'Start from the frame, two wheels and the main board. You choose the sensors, devices and where they go.'),
          '', sraT('Tự lắp robot', 'Build my own robot')) +
      '</div>' +
      (luu ? '<div class="sra-cx-tiep"><p><b>' + (luu.kieu == 'tu' ? sraT('Xe bạn tự lắp lần trước', 'The car you built last time') : sraT('Robot mẫu bạn đã sửa lần trước', 'The sample robot you changed last time')) + '</b><br>' +
        an(dsThietBi(luu.xe)) + '</p><button type="button" class="sra-nut ' + (tiep ? 'chinh' : 'phu') + '" data-xe="luu">' + sraT('Dùng tiếp xe này', 'Keep using this car') + '</button></div>' : '') +
      '<p class="sra-nho">' + sraT('Robot nào cũng sửa được trong bảng Lắp ráp xe, và bạn đổi robot lúc nào cũng được ở mục "Xe của bạn" dưới đề bài.', 'You can change any robot in the Build car panel, and switch robots at any time under "Your car" below the task.') + '</p>' +
      '</div></div>';
    $hop = $(html);
    $('body').append($hop);
    document.addEventListener('keydown', phim, true);
    $hop.on('click', '[data-xe]', function() {
      let ma = this.getAttribute('data-xe');
      dong();
      if (ma == 'mau') dungMau();
      else if (ma == 'luu') { ghi(Object.assign(luu, { dung: true })); dungXe(luu.kieu, luu.xe); }
      else dungXe('tu', XE_TRONG).then(() => SRABangLapRap.mo());
    });
    $hop.find('.sra-nut.chinh').trigger('focus');
  }

  // ---------- Mục "Xe của bạn" dưới đề bài ----------
  // Thiết bị robot mẫu có mà xe đang dùng không có (đếm theo loại)
  function conThieu() {
    let co = SRABangLapRap.dsThietBi(xeDangDung()).map((t) => t.loai), thieu = [];
    SRABangLapRap.dsThietBi(CM.xeMau()).forEach(function(t) {
      let i = co.indexOf(t.loai);
      if (i >= 0) co.splice(i, 1); else thieu.push(t.ten);
    });
    return thieu;
  }
  // Cổng động cơ trên robot mẫu → cổng của cùng thiết bị đó trên xe đang dùng, cho mục "Khối cần dùng"
  function doiCong() {
    let co = SRABangLapRap.dsThietBi(xeDangDung()).filter((t) => t.dongCo), kq = {};
    SRABangLapRap.dsThietBi(CM.xeMau()).filter((t) => t.dongCo).forEach(function(t) {
      let i = co.findIndex((x) => x.loai == t.loai && x.ten == t.ten);
      if (i < 0) i = co.findIndex((x) => x.loai == t.loai);
      if (i >= 0) kq[t.cong] = co.splice(i, 1)[0].cong;
    });
    return kq;
  }
  function capNhat() {
    let $muc = $('#sraKhung .sra-code-mau');
    if (!$muc.length || !robot.sraBanLap) return;
    let khoa = kieu + JSON.stringify(robot.sraBanLap.cauHinh);
    if (khoa == khoaVe) return;
    khoaVe = khoa;
    let tt = SRA.chonXe.trangThai(), thieu = tt == 'mau' ? [] : conThieu();
    $muc.find('.sra-xe-mo-ta').toggle(tt == 'mau');
    $muc.find('.sra-xe-khac').toggle(tt != 'mau').html(tt == 'mau' ? '' :
      '<p><b>' + (tt == 'tu' ? sraT('Xe bạn tự lắp.', 'The car you built.') : sraT('Robot mẫu, bạn đã sửa.', 'The sample robot, with your changes.')) + '</b> ' +
        sraT('Đang có: ', 'Mounted: ') + an(dsThietBi(xeDangDung())) + '.</p>' +
      (thieu.length ? '<p class="sra-xe-thieu">' + sraT('Robot mẫu có mà xe này chưa có: ', 'On the sample robot but not on this car: ') + an(thieu.join(', ')) + '.</p>' : ''));
    $muc.find('.sra-nap-lai-mau').toggle(tt != 'mau');
    CM.veKhoiCanDung(doiCong());
  }

  // Bấm Chạy lúc bảng lắp ráp đang mở: đóng bảng (nó che vùng lập trình), đợi xe dựng xong rồi mới chạy
  let chayGoc = SRA.chay;
  SRA.chay = function() {
    if (!SRABangLapRap.dangMo || dangChay()) return chayGoc();
    SRABangLapRap.dong();
    SRABangLapRap.choDungXong().then(chayGoc);
  };

  let napBaiGoc = SRA.napBai;
  SRA.napBai = async function() {
    await napBaiGoc.apply(this, arguments);
    let b = docLuu();
    nho = b ? Object.assign({}, b.nho, { [b.kieu]: b.xe }) : {};
    let $muc = $('#sraKhung .sra-code-mau');
    $muc.on('click', '.sra-mo-lap-rap', function() { if (!dangChay()) SRABangLapRap.mo(); });
    $muc.on('click', '.sra-doi-xe', function() { mo(false); });
    capNhat();
    // Xe đổi ở nhiều nơi (bảng lắp ráp, menu Chọn robot, nút đổi bánh): nơi nào cũng dựng lại sân
    let datLaiGoc = simPanel.resetSim;
    simPanel.resetSim = function() {
      return Promise.resolve(datLaiGoc.apply(this, arguments)).then(function(x) { capNhat(); return x; });
    };
    if (boQua) return;
    anhMau = chupXe();
    mo(true);
  };
})();
