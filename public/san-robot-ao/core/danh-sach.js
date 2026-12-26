// Blocksbot – mục lục bài (chặng và thứ tự bài), dựng từ chính các thư mục bài.
// Copyright (C) 2026 những người đóng góp cho Blocksbot. GPL v3.
//
// Không có tệp mục lục chung để sửa tay. Mỗi chặng là một thư mục trong thu-thach/ có tệp
// chang.json (tên, mô tả, "thuTu" của chặng); mỗi bài là một tệp JSON trong thư mục đó, tự ghi
// "thuTu" của mình. Thêm bài = thêm một tệp, không đụng tệp nào khác, nên các PR thêm bài
// song song không bao giờ xung đột.
//
// Trên GitHub Pages: bước deploy chạy scripts/thu-thach/tao-danh-sach.js, ghi thu-thach/danh-sach.json
// (tệp sinh ra, không có trong git). Chạy ở máy bằng `python3 -m http.server`: không có tệp đó thì
// trang đọc trang liệt kê thư mục của máy chủ rồi tự dựng mục lục, nên không phải chạy lệnh gì.
//
// Dùng chung cho trình duyệt (window.SRADanhSach) và Node (require).
(function(goc, tao) {
  if (typeof module == 'object' && module.exports) module.exports = tao();
  else goc.SRADanhSach = tao();
})(typeof self != 'undefined' ? self : this, function() {
  const TIEU_DE = 'Blocksbot';
  const TEP_CHANG = 'chang.json';
  const TEP_SINH = 'danh-sach.json';
  const VO_CUC = 1e9;

  function soThuTu(x) {
    return typeof x == 'number' && isFinite(x) ? x : VO_CUC;
  }

  // cacChang: [{ id, meta: <chang.json>, bai: [{ id, thuTu }] }]
  // → { tieuDe, chang: [{ id, nhom, ten, tenEn, moTa, moTaEn, moKhoaTuanTu, bai: [mã bài] }], canhBao: [...] }
  // Sắp theo thuTu, trùng hoặc thiếu thuTu thì theo tên thư mục/tệp (không bao giờ lỗi).
  function lap(cacChang) {
    let canhBao = [];
    let ds = cacChang.map(function(c) {
      let m = c.meta || {};
      if (!c.meta) canhBao.push('Thư mục ' + c.id + ' thiếu ' + TEP_CHANG + ', chặng bị xếp cuối.');
      else if (typeof m.thuTu != 'number') canhBao.push(c.id + '/' + TEP_CHANG + ' thiếu "thuTu".');
      let bai = c.bai.slice();
      bai.forEach(function(b) {
        if (typeof b.thuTu != 'number') canhBao.push(b.id + ' thiếu "thuTu", bài bị xếp cuối chặng.');
      });
      bai.sort(function(a, b) {
        return soThuTu(a.thuTu) - soThuTu(b.thuTu) || (a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
      });
      for (let i = 1; i < bai.length; i++) {
        if (typeof bai[i].thuTu == 'number' && bai[i].thuTu == bai[i - 1].thuTu)
          canhBao.push(bai[i - 1].id + ' và ' + bai[i].id + ' cùng "thuTu": ' + bai[i].thuTu + ' (xếp theo tên tệp).');
      }
      let ra = { id: c.id };
      ['nhom', 'ten', 'tenEn', 'moTa', 'moTaEn'].forEach(function(k) { if (m[k] != null) ra[k] = m[k]; });
      if (!ra.ten) ra.ten = c.id;
      ra.moKhoaTuanTu = !!m.moKhoaTuanTu;
      ra.bai = bai.map(function(b) { return b.id; });
      return { thuTu: soThuTu(m.thuTu), chang: ra };
    }).filter(function(x) { return x.chang.bai.length; });
    ds.sort(function(a, b) {
      return a.thuTu - b.thuTu || (a.chang.id < b.chang.id ? -1 : a.chang.id > b.chang.id ? 1 : 0);
    });
    for (let i = 1; i < ds.length; i++) {
      if (ds[i].thuTu != VO_CUC && ds[i].thuTu == ds[i - 1].thuTu)
        canhBao.push('Chặng ' + ds[i - 1].chang.id + ' và ' + ds[i].chang.id + ' cùng "thuTu": ' + ds[i].thuTu + '.');
    }
    return { tieuDe: TIEU_DE, chang: ds.map(function(x) { return x.chang; }), canhBao: canhBao };
  }

  // Tên tệp/thư mục là bài hoặc chặng hợp lệ
  function laThuMucChang(ten) { return /^[0-9a-z][0-9a-z._-]*$/i.test(ten); }
  function laTepBai(ten) { return /\.json$/i.test(ten) && ten != TEP_CHANG && ten != TEP_SINH; }

  // ---------- Trình duyệt ----------

  function docJSON(url) {
    return fetch(url, { cache: 'no-cache' }).then(function(r) {
      if (!r.ok) throw new Error(url + ' (' + r.status + ')');
      return r.json();
    });
  }

  // Đọc trang liệt kê thư mục (python -m http.server, npx http-server, …): tên các mục con
  function lietKe(url) {
    return fetch(url, { cache: 'no-cache' }).then(function(r) {
      if (!r.ok) throw new Error(url + ' (' + r.status + ')');
      return r.text();
    }).then(function(html) {
      let ten = [], da = {};
      let re = /href\s*=\s*"([^"?#]+)"/gi, m;
      while ((m = re.exec(html))) {
        let h = decodeURIComponent(m[1]).replace(/^\.\//, '');
        if (h.indexOf('/') >= 0 && !/^[^/]+\/$/.test(h)) continue;   // chỉ mục con trực tiếp
        if (!da[h]) { da[h] = 1; ten.push(h); }
      }
      return ten;
    });
  }

  async function dungTuThuMuc(gocThuThach) {
    let muc = await lietKe(gocThuThach);
    let thuMuc = muc.filter(function(t) { return /\/$/.test(t) && laThuMucChang(t.slice(0, -1)); })
      .map(function(t) { return t.slice(0, -1); });
    if (!thuMuc.length) throw new Error('Máy chủ không liệt kê thư mục ' + gocThuThach);
    let cacChang = await Promise.all(thuMuc.map(async function(id) {
      let meta = null;
      try { meta = await docJSON(gocThuThach + id + '/' + TEP_CHANG); } catch (e) {}
      let tep = [];
      try { tep = (await lietKe(gocThuThach + id + '/')).filter(laTepBai); } catch (e) {}
      let bai = await Promise.all(tep.map(async function(t) {
        let ma = id + '/' + t.replace(/\.json$/i, '');
        let thuTu;
        try { thuTu = (await docJSON(gocThuThach + ma + '.json')).thuTu; } catch (e) {}
        return { id: ma, thuTu: thuTu };
      }));
      return { id: id, meta: meta, bai: bai };
    }));
    let ds = lap(cacChang);
    if (ds.canhBao.length) console.warn('[Blocksbot] Mục lục bài:\n  ' + ds.canhBao.join('\n  '));
    return ds;
  }

  let dangDoc = {};
  // gocThuThach: đường dẫn tới thư mục thu-thach, có "/" ở cuối
  function doc(gocThuThach) {
    if (!dangDoc[gocThuThach]) {
      dangDoc[gocThuThach] = docJSON(gocThuThach + TEP_SINH).catch(function(e) {
        return dungTuThuMuc(gocThuThach).catch(function(e2) {
          throw new Error(e.message + '; ' + e2.message);
        });
      });
    }
    return dangDoc[gocThuThach];
  }

  // ---------- Node ----------

  // Dựng mục lục từ ổ đĩa (dùng cho script kiểm tra, sinh tài liệu và bước deploy)
  function docTuODia(thuMucThuThach) {
    const fs = require('fs');
    const path = require('path');
    let cacChang = fs.readdirSync(thuMucThuThach, { withFileTypes: true })
      .filter(function(d) { return d.isDirectory() && laThuMucChang(d.name); })
      .map(function(d) {
        let thu = path.join(thuMucThuThach, d.name);
        let pc = path.join(thu, TEP_CHANG);
        let meta = fs.existsSync(pc) ? JSON.parse(fs.readFileSync(pc, 'utf8')) : null;
        let bai = fs.readdirSync(thu).filter(laTepBai).sort().map(function(t) {
          let d2 = JSON.parse(fs.readFileSync(path.join(thu, t), 'utf8'));
          return { id: d.name + '/' + t.replace(/\.json$/i, ''), thuTu: d2.thuTu };
        });
        return { id: d.name, meta: meta, bai: bai };
      });
    return lap(cacChang);
  }

  return { lap: lap, doc: doc, docTuODia: docTuODia, TEP_SINH: TEP_SINH };
});
