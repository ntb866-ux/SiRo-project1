// Sân Robot Ảo – số đo chuyển động và chọn robot trong bài (gói G5: hiệu chỉnh động cơ).
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Tệp này nạp sau challenge-engine.js. Nó:
//   1. Theo dõi robot trong mỗi lượt chạy: số vòng từng bánh, quãng đường, tốc độ,
//      góc thân xe đã quay, độ lệch ngang, thời gian chuyển động.
//      Các số này hiện trên bảng số đo (SRA.soDo, tệp so-do.js) khi bài bật "soDo".
//      (Motor yếu và gia tốc bánh nằm ở san-robot-ao/dong-co.js.)
//   2. Cho học sinh đổi robot ngay trong bài, nếu bài có trường "robotChon":
//        "robotChon": [ { "tep": "banh-to", "ten": "Robot bánh to" }, … ]
//   3. Thêm các loại điều kiện chấm sao dựa trên số đo: diDuoc, lechNgangToiDa, chenhVongToiDa,
//      quayThan, thoiGianChuyenDong, hoanThanhVoiCacRobot, khongDungKhoi (xem docs/huong-dan-them-bai.md).

var SRA = window.SRA || {};
window.SRA = SRA;

SRA.chuyenDong = new function() {
  let self = this;
  const NGUONG_DI_CHUYEN = 0.02;   // cm mỗi khung hình: nhỏ hơn coi như rung tại chỗ

  // Số đo của lượt gần nhất (giữ nguyên sau khi lượt kết thúc để học sinh đọc)
  let s = null;
  let luotDangTheoDoi = null;

  function moi() {
    return {
      x0: 0, y0: 0, goc0: 0, l0: 0, r0: 0,
      x: 0, y: 0, goc: 0, vongTrai: 0, vongPhai: 0,
      quangDuong: 0, tocDo: 0, vongGiay: 0,
      tBatDau: null, tCuoi: null, t: 0
    };
  }

  function coRobot() {
    return typeof robot != 'undefined' && robot && robot.body && robot.leftWheel && robot.rightWheel;
  }

  // Vị trí điểm giữa hai bánh, lấy thẳng từ tâm hai bánh. Khác SRA.world.viTriRobot()
  // (tính từ tâm thân): khi phanh, thân xe chúi tới chúi lui quanh trục bánh làm
  // tâm thân dao động gần 1 cm, còn trục bánh thì đứng yên.
  this.viTri = function() {
    let vt = SRA.world.viTriRobot();
    let a = robot.leftWheel.mesh, b = robot.rightWheel.mesh;
    // Bánh không có mesh cha (GEARS tách bánh khỏi thân để gắn khớp vật lí), nên
    // position là tọa độ thế giới. Đừng dùng getAbsolutePosition() ở đây: gọi trong
    // vòng render của babylon nó trả về (0, 0, 0).
    if (a && b && !a.parent && !b.parent) {
      let pa = a.position, pb = b.position;
      vt.x = (pa.x + pb.x) / 2;
      vt.y = (pa.z + pb.z) / 2;
    }
    return vt;
  };

  // Bánh có đang được lệnh chạy không (chạy mãi, chạy tới góc, chạy theo giờ)
  function duocLenhChay(w) {
    return w.mode != w.modes.STOP && w.speed_sp != 0;
  }

  // Lấy mốc ban đầu: vị trí, hướng và góc bánh lúc robot đứng ở chỗ xuất phát
  function batDau() {
    s = moi();
    if (!coRobot()) return;
    let vt = self.viTri();
    s.x0 = s.x = vt.x;
    s.y0 = s.y = vt.y;
    s.goc0 = s.goc = vt.goc;
    s.l0 = robot.leftWheel.position;
    s.r0 = robot.rightWheel.position;
  }

  this.render = function(delta) {
    if (!SRA.world || !SRA.bai || !coRobot()) return;
    let w = SRA.world;

    if (w.trangThai == 'san-sang') {
      // Chưa chạy: bảng số đo về 0, mốc là chỗ robot đang đứng (cập nhật liên tục
      // vì robot vừa đặt lại còn rơi xuống mặt sân một chút)
      batDau();
      luotDangTheoDoi = 'san-sang';
      return;
    }
    if (w.trangThai != 'dang-chay' || !w.luot) return;
    if (luotDangTheoDoi !== w.luot) {
      // Lượt mới: giữ mốc lấy lúc san-sang (robot vừa được đặt lại)
      if (luotDangTheoDoi !== 'san-sang') batDau();
      luotDangTheoDoi = w.luot;
    }

    // Thời gian chạy = thời gian bánh được lệnh quay (từ lệnh chạy đầu tiên tới
    // lệnh dừng cuối cùng), khớp với số giây học sinh ghi trong khối "chờ".
    // Không tính lúc robot vừa đặt lại còn rơi, nảy trên mặt sân.
    let lenh = duocLenhChay(robot.leftWheel) || duocLenhChay(robot.rightWheel);
    let dt = delta / 1000;
    if (s.tBatDau === null) {
      if (!lenh) { batDau(); return; }   // chưa chạy: dời mốc theo robot
      s.tBatDau = w.luot.t - dt;
    }
    if (lenh) s.tCuoi = w.luot.t;
    let vt = self.viTri();
    let dx = vt.x - s.x, dy = vt.y - s.y;
    let d = Math.sqrt(dx * dx + dy * dy);
    if (d > NGUONG_DI_CHUYEN) s.quangDuong += d;
    if (dt > 0) s.tocDo = 0.8 * s.tocDo + 0.2 * (d / dt);
    s.x = vt.x; s.y = vt.y; s.goc = vt.goc;
    s.vongTrai = (robot.leftWheel.position - s.l0) / 360;
    s.vongPhai = (robot.rightWheel.position - s.r0) / 360;
    s.vongGiay = (Math.abs(robot.leftWheel.speed) + Math.abs(robot.rightWheel.speed)) / 2 / 360;
    s.t = w.luot.t;
  };

  this.duLieuTho = function() { return s; };   // cho kiểm thử

  // Giá trị đọc ra (dùng cho bảng số đo và cho điều kiện chấm sao)
  this.so = function() {
    if (!s) return null;
    let g0 = s.goc0 * Math.PI / 180;
    let dx = s.x - s.x0, dy = s.y - s.y0;
    // Hướng đầu xe lúc xuất phát: (sin g0, cos g0); bên phải: (cos g0, -sin g0)
    let tien = dx * Math.sin(g0) + dy * Math.cos(g0);
    let ngang = dx * Math.cos(g0) - dy * Math.sin(g0);
    let dangChay = SRA.world && SRA.world.trangThai == 'dang-chay';
    let thoiGian = s.tBatDau === null ? 0 : s.tCuoi - s.tBatDau;
    return {
      vongTrai: s.vongTrai,
      vongPhai: s.vongPhai,
      quangDuong: s.quangDuong,
      dichChuyen: Math.sqrt(dx * dx + dy * dy),
      tien: tien,
      lechNgang: ngang,
      quayThan: SRA.hieuGoc(s.goc, s.goc0),
      tocDo: dangChay ? s.tocDo : 0,
      vongGiay: dangChay ? s.vongGiay : 0,
      thoiGian: Math.max(0, thoiGian)
    };
  };

  function doc(ten) {
    return function() { let v = self.so(); return v ? v[ten] : null; };
  }

  // Các dòng của bảng số đo. Bài chọn dòng bằng "soDo": [id, …]
  this.DONG = [
    { id: 'thoiGian', ten: sraT('Thời gian chạy', 'Run time'), doc: doc('thoiGian'), donVi: 's', soLe: 2 },
    { id: 'vongTrai', ten: sraT('Bánh trái đã quay', 'Left wheel turned'), doc: doc('vongTrai'), donVi: sraT('vòng', 'rot'), soLe: 2 },
    { id: 'vongPhai', ten: sraT('Bánh phải đã quay', 'Right wheel turned'), doc: doc('vongPhai'), donVi: sraT('vòng', 'rot'), soLe: 2 },
    { id: 'vongGiay', ten: sraT('Bánh quay nhanh', 'Wheel speed'), doc: doc('vongGiay'), donVi: sraT('vòng/s', 'rot/s'), soLe: 2 },
    { id: 'quangDuong', ten: sraT('Quãng đường', 'Distance travelled'), doc: doc('quangDuong'), donVi: 'cm', soLe: 1 },
    { id: 'tien', ten: sraT('Đi tới được', 'Forward progress'), doc: doc('tien'), donVi: 'cm', soLe: 1 },
    { id: 'tocDo', ten: sraT('Tốc độ', 'Speed'), doc: doc('tocDo'), donVi: 'cm/s', soLe: 1 },
    { id: 'quayThan', ten: sraT('Thân xe đã quay', 'Body turned'), doc: doc('quayThan'), donVi: '°', soLe: 1 },
    { id: 'lechNgang', ten: sraT('Lệch ngang (+ là phải)', 'Sideways drift (+ is right)'), doc: doc('lechNgang'), donVi: 'cm', soLe: 1 },
  ];
  if (SRA.soDo) self.DONG.forEach(d => SRA.soDo.them(Object.assign({ nhom: sraT('Chuyển động', 'Motion') }, d)));

  // -------------------------------------------------------------------------
  // Chọn robot trong bài
  // -------------------------------------------------------------------------
  // Bài chạy bằng xe lắp mô-đun: mỗi mục của "robotChon" ghi "banh" (cỡ bánh, xem LOAI_BANH ở xe/linh-kien.js),
  // robot đang dùng là mục có cùng cỡ bánh với chiếc xe trên sân (kể cả khi đổi bánh ở bảng Lắp ráp xe).
  Object.defineProperty(this, 'robotDangDung', { get: function() {
    let banh = robot.sraBanLap && robot.sraBanLap.cauHinh.banh, r = ((SRA.bai && SRA.bai.robotChon) || []).find((x) => x.banh == banh);
    return r ? r.tep : null;
  } });

  function veChonRobot(bai) {
    let ds = bai.robotChon;
    if (!Array.isArray(ds) || !ds.length) return;
    let html = '<section class="sra-chon-robot"><h2>' + sraT('Chọn robot', 'Choose robot') + '</h2><div class="sra-nut-hang" style="flex-wrap:wrap">';
    ds.forEach(function(r) {
      html += '<button type="button" class="sra-nut phu" data-tep="' + r.tep + '">' + r.ten + '</button>';
    });
    html += '</div></section>';
    let $s = $(html);
    $('#sraKhung .sra-de').after($s);
    let hien;
    function toMau() {
      if (!document.body.contains($s[0])) { clearInterval(hen); return; }
      if (hien === self.robotDangDung) return;
      hien = self.robotDangDung;
      $s.find('button').each(function() {
        let chon = $(this).attr('data-tep') == hien;
        $(this).toggleClass('chinh', chon).toggleClass('phu', !chon).attr('aria-pressed', chon);
      });
    }
    let hen = setInterval(toMau, 500);      // xe có thể đổi bánh ở bảng Lắp ráp xe
    toMau();
    $s.on('click', 'button', function() {
      let tep = $(this).attr('data-tep');
      if (tep == self.robotDangDung || skulpt.running) return;
      SRA.codeMau.datBanh(ds.find((r) => r.tep == tep).banh).then(toMau);
    });
  }

  // Bọc SRA.napBai để vẽ thêm phần chọn robot sau khi khung đề bài đã dựng
  let napBaiGoc = SRA.napBai;
  SRA.napBai = async function(id) {
    await napBaiGoc.apply(this, arguments);
    veChonRobot(SRA.bai);
  };

  babylon.renders.push(self.render);
};

// ---------------------------------------------------------------------------
// Điều kiện chấm sao dựa trên số đo
// ---------------------------------------------------------------------------
(function() {
  function so(x, le) {
    return Number(x).toFixed(le == null ? 1 : le).replace('.', sraT(',', '.'));
  }
  // Số gọn: bỏ phần thập phân thừa (2,5 · 3 · 0,05)
  function gon(x) {
    return String(Math.round(Number(x) * 1000) / 1000).replace('.', sraT(',', '.'));
  }
  function soDo() {
    return SRA.chuyenDong.so() || {};
  }

  Object.assign(SRA.TEN_KHOI, {
    sra_quay_banh: sraT('"quay bánh trái … bánh phải …"', '"spin left wheel … right wheel …"'),
    sra_chay_banh: sraT('"chạy bánh trái … % bánh phải … %"', '"run left wheel … % right wheel … %"'),
    sra_chay: sraT('"đi … mãi"', '"keep moving …"')
  });

  Object.assign(SRA.luat, {
    // Robot đi tới (theo hướng đầu xe lúc xuất phát) được cm ± saiSo
    diDuoc: {
      moTa: function(dk) {
        return sraT('Robot đi tới được ' + gon(dk.cm) + ' cm (sai số ±' + gon(dk.saiSo || 2) + ' cm)', 'Robot moves forward ' + gon(dk.cm) + ' cm (±' + gon(dk.saiSo || 2) + ' cm)');
      },
      kiemTra: function(dk) {
        let v = soDo().tien || 0;
        let dat = Math.abs(v - dk.cm) <= (dk.saiSo || 2);
        return { dat: dat, lyDo: sraT('Robot đi tới được ' + so(v) + ' cm, cần ' + gon(dk.cm) + ' ± ' + gon(dk.saiSo || 2) + ' cm.', 'The robot moved forward ' + so(v) + ' cm, needs ' + gon(dk.cm) + ' ± ' + gon(dk.saiSo || 2) + ' cm.') };
      }
    },

    // Cả lượt chạy, tâm robot đi tổng cộng không quá cm (quay tại chỗ không tính)
    quangDuongToiDa: {
      moTa: function(dk) {
        return sraT('Tổng quãng đường không quá ' + gon(dk.cm) + ' cm', 'Travel no more than ' + gon(dk.cm) + ' cm in total');
      },
      kiemTra: function(dk) {
        let v = soDo().quangDuong || 0;
        let dat = v <= dk.cm;
        return { dat: dat, lyDo: sraT('Robot đi tổng cộng ' + so(v, 0) + ' cm' + (dat ? '.' : ', cần không quá ' + gon(dk.cm) + ' cm.'), 'The robot travelled ' + so(v, 0) + ' cm in total' + (dat ? '.' : ', at most ' + gon(dk.cm) + ' cm allowed.')) };
      }
    },

    // Lúc dừng, robot lệch khỏi đường thẳng xuất phát không quá cm
    lechNgangToiDa: {
      moTa: function(dk) {
        return sraT('Lệch ngang không quá ' + gon(dk.cm) + ' cm so với đường thẳng', 'Drift sideways no more than ' + gon(dk.cm) + ' cm from a straight line');
      },
      kiemTra: function(dk) {
        let v = soDo().lechNgang || 0;
        let dat = Math.abs(v) <= dk.cm;
        return {
          dat: dat,
          lyDo: sraT('Robot lệch ' + so(Math.abs(v)) + ' cm sang ' + (v >= 0 ? 'phải' : 'trái') + (dat ? '.' : ', chỉ được lệch tối đa ' + gon(dk.cm) + ' cm.'), 'The robot drifted ' + so(Math.abs(v)) + ' cm to the ' + (v >= 0 ? 'right' : 'left') + (dat ? '.' : ', at most ' + gon(dk.cm) + ' cm allowed.'))
        };
      }
    },

    // Thân xe quay được `do` độ so với lúc xuất phát (dương = quay phải)
    quayThan: {
      moTa: function(dk) {
        return sraT('Thân xe quay ' + (dk.do >= 0 ? 'phải ' : 'trái ') + so(Math.abs(dk.do), 0) + '° (sai số ±' + gon(dk.saiSo || 2) + '°)', 'Body turns ' + (dk.do >= 0 ? 'right ' : 'left ') + so(Math.abs(dk.do), 0) + '° (±' + gon(dk.saiSo || 2) + '°)');
      },
      kiemTra: function(dk) {
        let v = soDo().quayThan || 0;
        let dat = Math.abs(SRA.hieuGoc(v, dk.do)) <= (dk.saiSo || 2);
        return {
          dat: dat,
          lyDo: sraT('Thân xe quay ' + (v >= 0 ? 'phải ' : 'trái ') + so(Math.abs(v)) + '°, cần ' + so(Math.abs(dk.do), 0) + ' ± ' + gon(dk.saiSo || 2) + '°.', 'The body turned ' + (v >= 0 ? 'right ' : 'left ') + so(Math.abs(v)) + '°, needs ' + so(Math.abs(dk.do), 0) + ' ± ' + gon(dk.saiSo || 2) + '°.')
        };
      }
    },

    // Lúc dừng, số vòng hai bánh đã quay chênh nhau không quá `vong`
    chenhVongToiDa: {
      moTa: function(dk) {
        return sraT('Hai bánh quay số vòng chênh nhau không quá ' + gon(dk.vong) + ' vòng', 'The two wheels differ by no more than ' + gon(dk.vong) + ' rotations');
      },
      kiemTra: function(dk) {
        let v = soDo();
        let chenh = Math.abs((v.vongTrai || 0) - (v.vongPhai || 0));
        let dat = chenh <= dk.vong;
        return {
          dat: dat,
          lyDo: sraT('Bánh trái quay ' + so(v.vongTrai || 0, 2) + ' vòng, bánh phải ' + so(v.vongPhai || 0, 2) + ' vòng: chênh ' + so(chenh, 2) +
            (dat ? ' vòng.' : ' vòng, chỉ được chênh tối đa ' + gon(dk.vong) + ' vòng.'),
            'Left wheel ' + so(v.vongTrai || 0, 2) + ' rotations, right wheel ' + so(v.vongPhai || 0, 2) + ' rotations: difference ' + so(chenh, 2) +
            (dat ? '.' : ', at most ' + gon(dk.vong) + ' allowed.'))
        };
      }
    },

    // Chương trình không dùng các loại khối này (vd. khối đi/quay có con quay tự sửa sai)
    khongDungKhoi: {
      moTa: function(dk) {
        return sraT('Không dùng khối ', 'Do not use the block ') + SRA.tenKhoi(dk);
      },
      kiemTra: function(dk, ctx) {
        if (!ctx.loaiKhoi) return { dat: false, lyDo: sraT('Bài này cần làm bằng khối lệnh, không dùng Python tự viết.', 'This lesson must be done with blocks, not hand-written Python.') };
        let co = [].concat(dk.khoi).filter(k => ctx.loaiKhoi[k]);
        return {
          dat: co.length == 0,
          lyDo: co.length == 0 ? sraT('Không dùng khối ', 'Did not use the block ') + SRA.tenKhoi(dk) + '.' : sraT('Bài này không được dùng khối ', 'This lesson does not allow the block ') + SRA.tenKhoi(dk) + '.'
        };
      }
    },

    // Thời gian bánh được lệnh chạy (từ lệnh chạy đầu tiên đến lệnh dừng) nằm trong [tu, den] giây
    thoiGianChuyenDong: {
      moTa: function(dk) {
        return sraT('Thời gian chạy từ ' + gon(dk.tu) + ' đến ' + gon(dk.den) + ' giây', 'Run time from ' + gon(dk.tu) + ' to ' + gon(dk.den) + ' s');
      },
      kiemTra: function(dk) {
        let v = soDo().thoiGian || 0;
        let dat = v >= dk.tu && v <= dk.den;
        return { dat: dat, lyDo: sraT('Robot chạy ' + so(v, 2) + ' giây, cần từ ' + gon(dk.tu) + ' đến ' + gon(dk.den) + ' giây.', 'The robot ran ' + so(v, 2) + ' s, needs ' + gon(dk.tu) + ' to ' + gon(dk.den) + ' s.') };
      }
    },

    // Đã hoàn thành nhiệm vụ của bài với mỗi robot trong danh sách (cộng dồn qua các lượt chạy)
    hoanThanhVoiCacRobot: {
      moTa: function(dk, bai) {
        let ten = [].concat(dk.robot).map(function(t) {
          let r = (bai.robotChon || []).find(x => x.tep == t);
          return r ? r.ten : t;
        });
        return sraT('Hoàn thành với cả ', 'Complete with both ') + ten.join(sraT(' và ', ' and '));
      },
      kiemTra: function(dk, ctx) {
        let bai = SRA.bai;
        let can = [].concat(dk.robot);
        let dung = SRA.chuyenDong.robotDangDung;
        let ban = SRA.tienDo.bai(bai.id);
        let daXong = (ban.robotDaXong || []).slice();
        if (SRA.kiemTraDanhSach(bai.mucTieu, ctx).dat && dung && daXong.indexOf(dung) == -1) {
          daXong.push(dung);
          SRA.tienDo.ghiThem(bai.id, function(b) { b.robotDaXong = daXong; });
        }
        let thieu = can.filter(t => daXong.indexOf(t) == -1);
        let tenRobot = function(t) {
          let r = (bai.robotChon || []).find(x => x.tep == t);
          return r ? r.ten.toLowerCase() : t;
        };
        return {
          dat: thieu.length == 0,
          lyDo: thieu.length == 0 ? sraT('Đã hoàn thành với mọi robot cần thử.', 'Completed with every required robot.') : sraT('Còn phải hoàn thành với ', 'Still to complete with ') + thieu.map(tenRobot).join(sraT(' và ', ' and ')) + '.'
        };
      }
    }
  });
})();
