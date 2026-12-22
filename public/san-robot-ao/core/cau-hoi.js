// Sân Robot Ảo – câu hỏi củng cố trong mỗi bài, và thanh dẫn đường khi học theo buổi.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Câu hỏi nằm ở cau-hoi/<mã-bài>.json, tách khỏi tệp bài để thêm câu hỏi không phải sửa bài:
//   { "cauHoi": [ { "hoi": "…", "dung": "…", "sai": ["…", "…"], "viSao": "…" } ] }
// Thứ tự lựa chọn được trộn mỗi lần mở. Chọn sai thì được chọn lại; chỉ câu đúng ngay lần chọn đầu
// mới tính điểm. Kết quả tốt nhất lưu trong bản ghi tiến độ của bài (trường cauHoi).
// Bài không có tệp câu hỏi thì không hiện gì.
(function() {
  const theoLoTrinh = new URLSearchParams(location.search).get('loTrinh') == '1';
  let cauHoi = null, viTri = null, ke = null;

  function an(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function tron(ds) {
    let a = ds.slice();
    for (let i = a.length - 1; i > 0; i--) {
      let j = Math.floor(Math.random() * (i + 1));
      let t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function moTrang(url) {
    if (typeof blockly != 'undefined') blockly.unsaved = false;
    if (typeof filesManager != 'undefined') filesManager.unsaved = false;
    location.href = url;
  }
  function moBaiKe() { moTrang('index.html?baiTap=' + encodeURIComponent(ke.id) + '&loTrinh=1'); }

  // ---------- Mục trong khung đề bài ----------

  function chuKetQua() {
    let kq = SRA.tienDo.bai(SRA.bai.id).cauHoi;
    if (!kq) return sraT('Robot chạy xong rồi thì trả lời để xem bạn hiểu bài tới đâu.', 'Once your robot has finished, answer these to check what you understood.');
    return sraT('Tốt nhất: đúng ngay ' + kq.dung + ' / ' + kq.tong + ' câu.', 'Best: ' + kq.dung + ' / ' + kq.tong + ' right on the first try.');
  }
  function chuNut() {
    return SRA.tienDo.bai(SRA.bai.id).cauHoi ? sraT('Làm lại câu hỏi', 'Try the questions again')
      : sraT('Trả lời ' + cauHoi.length + ' câu hỏi', 'Answer ' + cauHoi.length + ' questions');
  }
  function veMuc() {
    if (!cauHoi) return;
    let $m = $('#sraKhung .sra-cau-hoi');
    if (!$m.length) {
      $m = $('<section class="sra-cau-hoi"><h2>' + sraT('Câu hỏi củng cố', 'Review questions') + '</h2><p class="sra-nho"></p><button type="button" class="sra-nut phu"></button></section>');
      $m.find('button').on('click', mo);
      $('#sraKhung .sra-than').append($m);
    }
    $m.find('p').text(chuKetQua());
    $m.find('button').text(chuNut());
  }

  // ---------- Hộp câu hỏi ----------

  let $hop = null, traLai = null;

  function dong() {
    if (!$hop) return;
    $hop.remove(); $hop = null;
    document.removeEventListener('keydown', phim, true);
    if (traLai && document.contains(traLai)) traLai.focus();
  }
  function phim(e) {
    if (e.key == 'Escape') { e.stopPropagation(); dong(); return; }
    if (e.key != 'Tab') return;
    let $n = $hop.find('button:not(:disabled)');
    let i = $n.index(document.activeElement);
    e.preventDefault();
    $n.eq((i + (e.shiftKey ? -1 : 1) + $n.length) % $n.length).trigger('focus');
  }

  function mo() {
    dong();
    traLai = document.activeElement;
    $hop = $('<div class="sra-phu sra-phu-cau-hoi"><div class="sra-hop dat sra-hop-cau-hoi" role="dialog" aria-modal="true" aria-label="' + sraT('Câu hỏi củng cố', 'Review questions') + '"></div></div>');
    $('body').append($hop);
    document.addEventListener('keydown', phim, true);
    veCau(0, 0);
  }

  function veCau(i, soDung) {
    let c = cauHoi[i];
    let lanDau = true;
    let $h = $hop.find('.sra-hop');
    $h.html(
      '<div class="sra-ch-dau"><span>' + sraT('Câu ', 'Question ') + (i + 1) + ' / ' + cauHoi.length + '</span>' +
        '<button type="button" class="sra-ch-dong" aria-label="' + sraT('Đóng', 'Close') + '">✕</button></div>' +
      '<p class="sra-ch-hoi">' + an(c.hoi) + '</p>' +
      '<div class="sra-ch-chon">' + tron([c.dung].concat(c.sai)).map(function(t) {
        return '<button type="button">' + an(t) + '</button>';
      }).join('') + '</div>' +
      '<div class="sra-ch-bao" aria-live="polite"></div>' +
      '<div class="sra-nut-hang sra-ch-tiep"></div>');
    $h.scrollTop(0);
    $h.find('.sra-ch-dong').on('click', dong);
    $h.find('.sra-ch-chon button').on('click', function() {
      if (this.textContent == c.dung) {
        if (lanDau) soDung++;
        $(this).addClass('dung');
        $h.find('.sra-ch-chon button').prop('disabled', true);
        $h.find('.sra-ch-bao').attr('class', 'sra-ch-bao dung').html('<b>' + sraT('Đúng rồi.', 'Correct.') + '</b> ' + an(c.viSao));
        let cuoi = i + 1 == cauHoi.length;
        let $n = $('<button type="button" class="sra-nut chinh">' + (cuoi ? sraT('Xem kết quả', 'See result') : sraT('Câu tiếp theo', 'Next question') + ' →') + '</button>');
        $n.on('click', function() { if (cuoi) veCuoi(soDung); else veCau(i + 1, soDung); });
        $h.find('.sra-ch-tiep').append($n);
        $n.trigger('focus');
        $n[0].scrollIntoView({ block: 'nearest' });
      } else {
        lanDau = false;
        $(this).addClass('sai').prop('disabled', true);
        $h.find('.sra-ch-bao').attr('class', 'sra-ch-bao sai').text(sraT('Chưa đúng. Đọc lại câu hỏi rồi chọn lại nhé.', 'Not quite. Read the question again and pick another answer.'));
      }
    });
    $h.find('.sra-ch-chon button').first().trigger('focus');
  }

  function veCuoi(soDung) {
    let tong = cauHoi.length;
    SRA.tienDo.ghiThem(SRA.bai.id, function(ban) {
      let cu = ban.cauHoi || { dung: 0, lan: 0 };
      ban.cauHoi = { dung: Math.max(cu.dung, soDung), tong: tong, lan: cu.lan + 1 };
    });
    veMuc();
    let $h = $hop.find('.sra-hop');
    $h.html(
      '<h2>' + sraT('Đúng ngay ' + soDung + ' / ' + tong + ' câu', soDung + ' / ' + tong + ' right on the first try') + '</h2>' +
      '<p class="sra-ch-ket">' + (soDung == tong
        ? sraT('Bạn nắm chắc bài này rồi. Thử giải thích lại cho bạn bên cạnh bằng lời của mình.', 'You know this well. Try explaining it to a classmate in your own words.')
        : sraT('Mở mục "Vì sao robot làm được vậy?" ở đề bài đọc lại, rồi làm lại các câu hỏi.', 'Reread "Why does the robot work this way?" in the lesson, then try the questions again.')) + '</p>' +
      '<div class="sra-nut-hang"><button type="button" class="sra-nut phu lam-lai">' + sraT('Làm lại', 'Try again') + '</button>' +
        '<button type="button" class="sra-nut chinh xong">' + (ke ? sraT('Bài tiếp theo', 'Next lesson') + ' →' : sraT('Về bài', 'Back to lesson')) + '</button></div>' +
      (ke ? '<p class="sra-ch-ve"><button type="button">' + sraT('Ở lại bài này', 'Stay on this lesson') + '</button></p>' : ''));
    $h.find('.lam-lai').on('click', function() { veCau(0, 0); });
    $h.find('.xong').on('click', function() { if (ke) moBaiKe(); else dong(); }).trigger('focus');
    $h.find('.sra-ch-ve button').on('click', dong);
  }

  // ---------- Gắn vào khung bài ----------

  let napBaiGoc = SRA.napBai;
  SRA.napBai = async function(id) {
    let viec = [
      SRA.docJSON(SRA.GOC + 'cau-hoi/' + id + '.json').then(function(d) { cauHoi = d.cauHoi && d.cauHoi.length ? d.cauHoi : null; }).catch(function() {}),
    ];
    if (theoLoTrinh) {
      viec.push(SRALoTrinh.doc(SRA.GOC).then(function(lt) {
        let ds = SRALoTrinh.phang(lt);
        let i = ds.findIndex(function(b) { return b.id == id; });
        if (i >= 0) { viTri = ds[i]; ke = ds[i + 1] || null; }
      }).catch(function(e) { console.warn('[Sân Robot Ảo]', e); }));
    }
    await Promise.all(viec);
    return napBaiGoc.apply(this, arguments);
  };

  let dungGoc = SRA.giaoDien.dung;
  SRA.giaoDien.dung = function() {
    let kq = dungGoc.apply(this, arguments);
    veMuc();
    if (viTri) {
      $('#sraKhung .sra-chang').text(sraT('Buổi ', 'Session ') + viTri.soBuoi + ' · ' + sraT(viTri.buoi.ten, viTri.buoi.tenEn) + (viTri.lamThem ? sraT(' · làm thêm', ' · extra') : ''));
      $('#sraKhung .sra-ve').text('← ' + sraT('Các buổi học', 'All sessions')).attr('href', 'san-robot-ao/index.html?xem=buoi')
        .off('click').on('click', function(e) { e.preventDefault(); moTrang(this.getAttribute('href')); });
    }
    return kq;
  };

  let hienGoc = SRA.giaoDien.hienKetQua;
  SRA.giaoDien.hienKetQua = function(kq) {
    let ra = hienGoc.apply(this, arguments);
    if (!kq.hoanThanh) return ra;
    let $hang = $('.sra-phu .sra-nut-hang').last();
    if (viTri) {
      $hang.find('.sra-ke').remove();
      if (ke) $('<button class="sra-nut chinh sra-ke">' + sraT('Bài tiếp theo', 'Next lesson') + ' →</button>').on('click', moBaiKe).appendTo($hang);
    }
    if (cauHoi) {
      $('<button class="sra-nut phu sra-mo-cau-hoi">' + chuNut() + '</button>').on('click', function() {
        $hang.find('.sra-dong').trigger('click');
        mo();
      }).insertAfter($hang.find('.sra-dong'));
    }
    return ra;
  };
})();
