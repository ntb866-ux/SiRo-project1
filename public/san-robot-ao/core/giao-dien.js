// Blocksbot – khung đề bài bên cạnh sân và hộp thông báo kết quả.
// Copyright (C) 2026 những người đóng góp cho Blocksbot. GPL v3.

var SRA = window.SRA || {};
window.SRA = SRA;

SRA.giaoDien = new function() {
  let self = this;
  let $khung, $trangThai, $goiY, $nutGoiY, $saoTrenDau, $phu, $nutChay;
  let soGoiYDaMo = 0;

  // Chữ thường → HTML an toàn; hỗ trợ **đậm** và xuống dòng
  function vanBan(s) {
    if (Array.isArray(s)) return s.map(vanBan).join('');
    let an = String(s || '')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
    return an.split(/\n\s*\n/).map(p => '<p>' + p.replace(/\n/g, '<br>') + '</p>').join('');
  }
  this.vanBan = vanBan;

  function veSao(n, kichCo) {
    let h = '';
    for (let i = 0; i < 3; i++) {
      h += '<span class="sra-sao' + (i < n ? ' dat' : '') + '">' + (i < n ? '★' : '☆') + '</span>';
    }
    return '<span class="sra-hang-sao ' + (kichCo || '') + '">' + h + '</span>';
  }
  this.veSao = veSao;

  function dsBaiPhang(danhSach) {
    let ds = [];
    if (!danhSach) return ds;
    for (let c of danhSach.chang) for (let b of c.bai) ds.push({ id: b, chang: c });
    return ds;
  }

  function baiKeTiep() {
    let ds = dsBaiPhang(SRA.danhSach);
    let i = ds.findIndex(b => b.id == SRA.bai.id);
    return (i >= 0 && i + 1 < ds.length) ? ds[i + 1].id : null;
  }

  function changCuaBai() {
    let ds = dsBaiPhang(SRA.danhSach);
    let b = ds.find(b => b.id == SRA.bai.id);
    return b ? b.chang : null;
  }

  function moBai(id) {
    if (typeof blockly != 'undefined') blockly.unsaved = false;
    if (typeof filesManager != 'undefined') filesManager.unsaved = false;
    location.href = 'index.html?baiTap=' + encodeURIComponent(id);
  }

  function veLaiSaoTrenDau() {
    let td = SRA.tienDo.bai(SRA.bai.id);
    $saoTrenDau.html(veSao(td.sao || 0, 'lon'));
    $khung.find('.sra-tieu-chi li').each(function(i) {
      $(this).toggleClass('dat', !!(td.saoDat && td.saoDat[i]));
    });
  }

  this.dung = function(bai, san, danhSach) {
    document.body.classList.add('sra-che-do');
    let tieuDe = sraT(bai.tieuDe, bai.tieuDeEn || bai.tieuDe);
    document.title = tieuDe + ' · Blocksbot';

    let chang = changCuaBai();
    let sao = bai.sao || [{}, {}, {}];
    let tieuChi = '';
    for (let i = 0; i < 3; i++) {
      let s = sao[i] || {};
      let moTa = s.moTa;
      if (!moTa) {
        let phan = (s.dieuKien || []).map(dk => SRA.moTaDieuKien(dk, bai));
        moTa = i == 0 && phan.length == 0 ? sraT('Hoàn thành nhiệm vụ', 'Complete the task') : phan.join(', ');
      }
      tieuChi += '<li><span class="so">' + '★'.repeat(i + 1) + '</span> ' + vanBan(moTa).replace(/^<p>|<\/p>$/g, '') + '</li>';
    }
    let mucTieu = (bai.mucTieu || []).map(dk => '<li>' + SRA.moTaDieuKien(dk, bai) + '</li>').join('');

    let html =
      '<aside id="sraKhung">' +
        '<div class="sra-dau">' +
          '<a class="sra-ve" href="san-robot-ao/index.html">← ' + sraT('Danh sách bài', 'Lesson list') + '</a>' +
          (chang ? '<div class="sra-chang">' + sraT(chang.ten, chang.tenEn || chang.ten) + '</div>' : '') +
          '<h1>' + tieuDe + '</h1>' +
          '<div class="sra-sao-dau"></div>' +
        '</div>' +
        '<div class="sra-than">' +
          '<section class="sra-de">' + vanBan(bai.deBai || bai.moTa) + '</section>' +
          (mucTieu ? '<section><h2>' + sraT('Nhiệm vụ', 'Task') + '</h2><ul class="sra-muc-tieu">' + mucTieu + '</ul></section>' : '') +
          '<section><h2>' + sraT('Cách nhận sao', 'How to earn stars') + '</h2><p class="sra-nho">' + sraT('Sao 1 cần hoàn thành nhiệm vụ. Sao 2 và sao 3 chỉ tính khi đã hoàn thành.', 'Star 1 needs the task completed. Stars 2 and 3 only count once the task is completed.') + '</p><ol class="sra-tieu-chi">' + tieuChi + '</ol></section>' +
          (bai.nguyenLi ? '<details class="sra-nguyen-li"><summary>' + sraT('Vì sao robot làm được vậy?', 'Why does the robot work this way?') + '</summary>' + vanBan(bai.nguyenLi) + '</details>' : '') +
          ((bai.goiY || []).length ? '<section><h2>' + sraT('Gợi ý', 'Hints') + '</h2><div class="sra-goi-y"></div><button class="sra-nut phu sra-nut-goi-y"></button></section>' : '') +
          (bai.phieu ? '<p><a href="' + SRA.GOC + bai.phieu + '" target="_blank">' + sraT('Phiếu học tập của bài', 'Worksheet for this lesson') + '</a></p>' : '') +
          (san && san.tenSan ? '<p class="sra-nho">' + sraT('Sân', 'Field') + ': ' + san.tenSan + (san.moTaSan ? '. ' + san.moTaSan : '') + '</p>' : '') +
        '</div>' +
        '<div class="sra-chan">' +
          '<div class="sra-trang-thai">' + sraT('Đang tải sân…', 'Loading field…') + '</div>' +
        '</div>' +
      '</aside>';
    let nutChay =
          '<div class="sra-nut-hang sra-chay-hang">' +
            '<button class="sra-nut sra-nut-chay">▶ ' + sraT('Chạy', 'Run') + '</button>' +
            '<button class="sra-nut phu sra-nut-dat-lai">↺ ' + sraT('Đặt lại', 'Reset') + '</button>' +
          '</div>';
    $khung = $(html);
    $('main').prepend($khung);
    // Chạy và Đặt lại ở thanh công cụ: thu gọn đề bài hay đổi thẻ trên điện thoại vẫn bấm được
    $nutChay = $(nutChay);
    $('main > nav').append($nutChay);
    $saoTrenDau = $khung.find('.sra-sao-dau');
    $trangThai = $khung.find('.sra-trang-thai');
    $goiY = $khung.find('.sra-goi-y');
    $nutGoiY = $khung.find('.sra-nut-goi-y');

    $nutChay.find('.sra-nut-chay').on('click', SRA.chay);
    $nutChay.find('.sra-nut-dat-lai').on('click', SRA.datLai);
    $khung.find('.sra-ve').on('click', function(e) { e.preventDefault(); moBaiDanhSach(); });

    soGoiYDaMo = SRA.tienDo.bai(bai.id).goiYDaXem || 0;
    veGoiY();
    $nutGoiY.on('click', function() {
      soGoiYDaMo++;
      SRA.tienDo.ghiGoiY(bai.id, soGoiYDaMo);
      veGoiY();
    });

    veLaiSaoTrenDau();
    batCheDoCanhNhau();
  };

  function moBaiDanhSach() {
    if (typeof blockly != 'undefined') blockly.unsaved = false;
    if (typeof filesManager != 'undefined') filesManager.unsaved = false;
    location.href = 'san-robot-ao/index.html';
  }

  // Gợi ý theo bậc: mở lần lượt; gợi ý có moSauLanThu chỉ mở sau ngần ấy lượt chạy
  function veGoiY() {
    let ds = SRA.bai.goiY || [];
    if (!ds.length) return;
    let soLan = SRA.tienDo.bai(SRA.bai.id).soLanChay || 0;
    let html = '';
    for (let i = 0; i < Math.min(soGoiYDaMo, ds.length); i++) {
      let g = typeof ds[i] == 'string' ? { noiDung: ds[i] } : ds[i];
      html += '<div class="sra-mot-goi-y"><b>' + sraT('Gợi ý', 'Hint') + ' ' + (i + 1) + '.</b> ' + vanBan(g.noiDung).replace(/^<p>|<\/p>$/g, '') + '</div>';
    }
    $goiY.html(html);
    if (soGoiYDaMo >= ds.length) {
      $nutGoiY.hide();
      return;
    }
    let ke = typeof ds[soGoiYDaMo] == 'string' ? {} : ds[soGoiYDaMo];
    let canThem = (ke.moSauLanThu || 0) - soLan;
    if (canThem > 0) {
      $nutGoiY.prop('disabled', true).text(sraT('Gợi ý ' + (soGoiYDaMo + 1) + ' mở sau ' + canThem + ' lần chạy nữa', 'Hint ' + (soGoiYDaMo + 1) + ' unlocks after ' + canThem + ' more run' + (canThem > 1 ? 's' : '')));
    } else {
      $nutGoiY.prop('disabled', false).text(sraT('Xem gợi ý ', 'Show hint ') + (soGoiYDaMo + 1) + ' / ' + ds.length);
    }
  }

  // Sân bên trái, khối lệnh bên phải, cùng hiện một lúc
  function batCheDoCanhNhau() {
    $('#navSim').hide();
    simPanel.onInActive = function() {};
    // GEARS chỉ chạy vòng vẽ khi đang mở tab Simulator. Ở đây sân luôn hiện,
    // nên sau mỗi lần dựng lại cảnh ta bật lại vòng vẽ.
    let resetSceneGoc = babylon.resetScene;
    babylon.resetScene = function() {
      let kq = resetSceneGoc.apply(babylon, arguments);
      simPanel.onActive();
      // GEARS đặt lại độ phóng khi dựng cảnh; giữ góc nhìn toàn sân của bài
      return kq.then(function(x) {
        if (SRA.kieuCamera == 'toanSan' && babylon.cameraMode == 'orthoTop') SRA.datCamera('toanSan');
        return x;
      });
    };
    simPanel.onActive();
    main.tabClicked('navBlocks');
    // Nút ▶ trên sân của GEARS cũng đi qua SRA.chay để luôn đặt lại sân trước khi chạy.
    // Ẩn nút chọn thế giới để học sinh không rời khỏi sân của bài.
    simPanel.$runSim.off('click').on('click', SRA.chay);
    $('#simPanel .world').hide();
    setTimeout(function() { window.dispatchEvent(new Event('resize')); }, 50);
  }

  this.hienTrangThai = function(chu, loai) {
    if (!$trangThai) return;
    $trangThai.attr('class', 'sra-trang-thai ' + (loai || '')).text(chu);
    $nutChay.find('.sra-nut-chay').toggleClass('dang-chay', loai == 'dang-chay').text(loai == 'dang-chay' ? '■ ' + sraT('Dừng', 'Stop') : '▶ ' + sraT('Chạy', 'Run'));
    if (loai != 'dang-chay') veGoiY();
  };

  this.hienKetQua = function(kq, banGhi) {
    veLaiSaoTrenDau();
    veGoiY();
    let dong = [];
    // Nói rõ là rơi: học sinh hay tưởng xe tự dừng rồi tăng quãng đường của các khối phía sau
    if (kq.roi == 'ketMep' && !kq.hoanThanh) dong.push('<li class="chua">' + sraT('Robot bị hụt bánh và mắc lại ở mép đường. Từ chỗ đó trở đi, các khối lệnh không còn tác dụng.', 'A wheel went over the edge and the robot got stuck there. The blocks after that point had no effect.') + '</li>');
    if (kq.roi == 'roi' && !kq.hoanThanh) dong.push('<li class="chua">' + sraT('Robot đã rơi khỏi đường. Từ chỗ rơi trở đi, các khối lệnh không còn tác dụng.', 'The robot fell off the path. The blocks after that point had no effect.') + '</li>');
    for (let c of kq.mucTieu.chiTiet) dong.push('<li class="' + (c.dat ? 'dat' : 'chua') + '">' + c.lyDo + '</li>');
    if (kq.hetGio) {
      // Hay gặp: xe dừng đúng chỗ rồi mà vòng lặp vẫn quay, học sinh tưởng máy chấm sai
      let giay = SRA.bai.thoiGianToiDa || SRA.THOI_GIAN_TOI_DA;
      let lyDo = !kq.conChay
        ? sraT('Hết thời gian ' + giay + ' giây cho một lượt chạy.', 'Ran out of the ' + giay + ' s time limit for one run.')
        : kq.mucTieu.dat
          ? sraT('Chương trình chưa kết thúc nên chưa được sao: hết ' + giay + ' giây mà vẫn còn khối đang chạy, dù các việc trên đã đạt.', 'No stars yet because the program never finished: after ' + giay + ' s some blocks were still running, even though everything above is done.')
          : sraT('Chương trình chưa kết thúc: hết ' + giay + ' giây mà vẫn còn khối đang chạy.', 'The program never finished: after ' + giay + ' s some blocks were still running.');
      dong.push('<li class="chua">' + lyDo + '</li>');
    }
    let dongSao = '';
    if (kq.hoanThanh) {
      for (let i = 0; i < 3; i++) {
        let chiTiet = kq.chiTietSao[i].chiTiet;
        let lyDo = chiTiet.length ? chiTiet.map(c => c.lyDo).join(' ') : sraT('Hoàn thành nhiệm vụ.', 'Task completed.');
        dongSao += '<li class="' + (kq.saoDat[i] ? 'dat' : 'chua') + '"><span class="so">' + '★'.repeat(i + 1) + '</span> ' + lyDo + '</li>';
      }
    }
    let ke = baiKeTiep();
    let tieuDe = kq.hoanThanh
      ? (kq.sao == 3 ? sraT('Xuất sắc!', 'Excellent!') : sraT('Đạt rồi!', 'Passed!'))
      : sraT('Chưa đạt, thử lại nhé!', 'Not yet, try again!');
    let html =
      '<div class="sra-phu">' +
        '<div class="sra-hop ' + (kq.hoanThanh ? 'dat' : 'chua') + '">' +
          '<img class="sra-robot" src="hinh-anh/thuong-hieu/' + (kq.hoanThanh ? 'robot-an-mung' : 'robot-chua-dat') + '.svg" alt="">' +
          '<h2>' + tieuDe + '</h2>' +
          veSao(kq.sao, 'rat-lon') +
          '<ul class="sra-ly-do">' + dong.join('') + '</ul>' +
          (dongSao ? '<ol class="sra-ly-do sao">' + dongSao + '</ol>' : '') +
          '<p class="sra-nho">' + sraT('Thời gian ' + kq.thoiGian.toFixed(1) + ' giây', 'Time ' + kq.thoiGian.toFixed(1) + ' s') +
            (kq.soKhoi !== null ? ' · ' + kq.soKhoi + sraT(' khối', ' blocks') : sraT(' · chương trình Python', ' · Python program')) +
            sraT(' · chạm tường ' + kq.soLanCham + ' lần', ' · hit the wall ' + kq.soLanCham + ' times') +
            (banGhi.sao ? '<br>' + sraT('Tốt nhất của bạn: ' + banGhi.sao + ' sao', 'Your best: ' + banGhi.sao + ' stars') : '') + '</p>' +
          '<div class="sra-nut-hang">' +
            '<button class="sra-nut phu sra-dong">' + sraT('Sửa chương trình', 'Edit program') + '</button>' +
            (kq.hoanThanh && ke ? '<button class="sra-nut chinh sra-ke">' + sraT('Bài tiếp theo', 'Next lesson') + ' →</button>' : '') +
          '</div>' +
        '</div>' +
      '</div>';
    if ($phu) $phu.remove();
    $phu = $(html);
    $('body').append($phu);
    $phu.find('.sra-dong').on('click', function() { $phu.remove(); $phu = null; });
    $phu.find('.sra-ke').on('click', function() { moBai(ke); });
    $phu.on('click', function(e) { if (e.target === $phu[0]) { $phu.remove(); $phu = null; } });

    let tom = kq.hoanThanh ? sraT('Đạt ' + kq.sao + ' sao.', kq.sao + (kq.sao == 1 ? ' star.' : ' stars.')) : sraT('Chưa đạt.', 'Not passed.');
    self.hienTrangThai(tom + sraT(' Sửa chương trình rồi bấm ▶ Chạy để thử lại.', ' Edit the program, then press ▶ Run to try again.'), kq.hoanThanh ? 'dat' : 'chua');
  };
};
