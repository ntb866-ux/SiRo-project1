// Sân Robot Ảo – xúc xắc: ghi lại các số ngẫu nhiên mà chương trình gieo ra và chấm biểu đồ tần suất.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
//
// Kết quả gieo mỗi lượt một khác, nên không có hình mẫu vẽ sẵn để so. Tệp này nghe hàm random.randint của
// Skulpt (khối "số nguyên ngẫu nhiên từ … đến …" sinh ra hàm này), nhờ vậy biết chính xác chương trình đã
// gieo ra những gì, rồi so với các cột mà bút đã vẽ.
//
// Điều kiện chấm:
//   { "loai": "bieuDoTanSuat", "soLan": 20, "x0": -70, "buoc": 28, "y0": -50, "donVi": 6, "saiSo": 2 }
//       Cột của mặt k nằm ở x = x0 + (k − 1) × buoc, chân cột ở y = y0, cao bằng số lần ra mặt k × donVi (cm).
// Dòng cho bảng số đo: "soLanGieo", "tanSuat" (số lần ra của mặt 1, 2, … 6).

(function() {
  const TEP = 'src/lib/random.js';
  let gieo = [];      // [{ so, tu, den }] của lượt chạy hiện tại
  let ngheDuoc = false;

  SRA.xucXac = {
    ghi: function(kq, tu, den) { gieo.push({ so: Number(Sk.ffi.remapToJs(kq)), tu: tu, den: den }); return kq; },
    ds: function() { return gieo.map((g) => g.so); },
    tanSuat: function() {
      let dem = [0, 0, 0, 0, 0, 0];
      for (let g of gieo) if (g.so >= 1 && g.so <= 6) dem[g.so - 1]++;
      return dem;
    },
  };

  // Thư viện random của Skulpt là một chuỗi mã JS, được dựng lại mỗi lượt chạy: chèn lời gọi ghi vào randint
  let ma = Sk.builtinFiles && Sk.builtinFiles.files[TEP];
  if (ma) {
    let moi = ma.replace(/(randint=new Sk\.builtin\.func\(function\((\w+),(\w+)\)\{[^}]*?return [^}]*?)(\w+\(\2,\3\+1\))\}/,
      '$1SRA.xucXac.ghi($4,$2,$3)}');
    ngheDuoc = moi != ma;
    Sk.builtinFiles.files[TEP] = moi;
  }
  if (!ngheDuoc) console.warn('[Sân Robot Ảo] Không nghe được random.randint của Skulpt.');

  // Chương trình bắt đầu chạy trước world.startSim, nên xóa kết quả cũ ngay trước khi chạy
  let chayGoc = skulpt.runPython;
  skulpt.runPython = function() {
    if (!skulpt.running) gieo = [];
    return chayGoc.apply(this, arguments);
  };

  SRA.soDo.them({ id: 'soLanGieo', ten: sraT('Số lần gieo', 'Rolls'), doc: () => gieo.length, soLe: 0, nhom: sraT('Xúc xắc', 'Dice') });
  SRA.soDo.them({ id: 'tanSuat', ten: sraT('Số lần ra mặt 1 → 6', 'Count of 1 → 6'), doc: () => SRA.xucXac.tanSuat().join(' · '), nhom: sraT('Xúc xắc', 'Dice') });

  const so = (x) => String(Math.round(x * 10) / 10);

  SRA.luat.bieuDoTanSuat = {
    moTa: function(dk) {
      return dk.moTa || sraT('Gieo ' + dk.soLan + ' lần và vẽ đúng sáu cột tần suất', 'Roll ' + dk.soLan + ' times and draw the six bars correctly');
    },
    kiemTra: function(dk, ctx) {
      const sai = (vi, en) => ({ dat: false, lyDo: sraT(vi, en) });
      if (!gieo.length) return sai('Chương trình chưa gieo lần nào. Hãy dùng khối "số nguyên ngẫu nhiên từ 1 đến 6".', 'The program never rolled. Use the "random integer from 1 to 6" block.');
      let la = gieo.find((g) => g.tu != 1 || g.den != 6);
      if (la) return sai('Xúc xắc có sáu mặt, nhưng chương trình gieo số từ ' + la.tu + ' đến ' + la.den + '.', 'A die has six faces, but the program rolled from ' + la.tu + ' to ' + la.den + '.');
      if (gieo.length != dk.soLan) return sai('Chương trình gieo ' + gieo.length + ' lần, cần đúng ' + dk.soLan + ' lần.', 'The program rolled ' + gieo.length + ' times; exactly ' + dk.soLan + ' are needed.');

      let saiSo = dk.saiSo || 2, cao = [0, 0, 0, 0, 0, 0], lac = 0;
      for (let net of ctx.netVe || []) {
        net.forEach(function(p, i) {
          let k = Math.round((p[0] - dk.x0) / dk.buoc);
          let trongCot = k >= 0 && k < 6 && Math.abs(p[0] - dk.x0 - k * dk.buoc) <= 5 && p[1] >= dk.y0 - 4;
          if (trongCot) cao[k] = Math.max(cao[k], p[1] - dk.y0);
          else if (i) lac += Math.hypot(p[0] - net[i - 1][0], p[1] - net[i - 1][1]);
        });
      }
      let dem = SRA.xucXac.tanSuat();
      let k = dem.findIndex((n, i) => Math.abs(cao[i] - n * dk.donVi) > saiSo);
      if (k >= 0) {
        return sai('Mặt ' + (k + 1) + ' ra ' + dem[k] + ' lần nên cột phải cao ' + dem[k] * dk.donVi + ' cm, nhưng robot vẽ ' + so(cao[k]).replace('.', ',') + ' cm.',
          'Face ' + (k + 1) + ' came up ' + dem[k] + ' times, so its bar must be ' + dem[k] * dk.donVi + ' cm, but the robot drew ' + so(cao[k]) + ' cm.');
      }
      if (lac > 6) return sai('Sáu cột đúng rồi, nhưng có nét thừa giữa các cột. Nhớ nhấc bút trước khi sang cột khác.', 'The six bars are right, but there are extra lines between them. Lift the pen before moving on.');
      return { dat: true, lyDo: sraT('Sáu cột đúng với kết quả gieo: ', 'The six bars match the rolls: ') + dem.join(', ') + '.' };
    }
  };
})();
