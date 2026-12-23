// Sân Robot Ảo – ghi tệp .xlsx tối giản (nhiều trang tính, chữ và số) bằng JSZip có sẵn của GEARS.
// Copyright (C) 2026 những người đóng góp cho Sân Robot Ảo. GPL v3.
// Dùng .xlsx thay vì .csv vì Excel bản tiếng Việt đọc .csv hay hỏng dấu và nhập các cột vào một ô.
//
//   SRAExcel.tao([{ ten: 'Tổng hợp', rong: [28, 8], hang: [['Họ và tên', 'Lớp'], ['An', '6A1']] }]) → Promise<Blob>
// Hàng đầu in đậm và được ghim, cột đầu cũng được ghim. Ô null hoặc undefined để trống.
window.SRAExcel = (function() {
  const DAU = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';
  const NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main';
  const QH = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships';

  function an(s) {
    return String(s).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\ufffe\uffff]/g, '')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function cot(i) {
    let s = '';
    for (i++; i > 0; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + (i - 1) % 26) + s;
    return s;
  }
  function tenTrang(s) { return an(s.replace(/[\\/?*[\]:]/g, ' ').slice(0, 31)); }

  function trang(t) {
    return DAU + '<worksheet xmlns="' + NS + '"><sheetViews><sheetView workbookViewId="0">' +
      '<pane xSplit="1" ySplit="1" topLeftCell="B2" activePane="bottomRight" state="frozen"/></sheetView></sheetViews>' +
      '<cols>' + t.rong.map(function(r, i) { return '<col min="' + (i + 1) + '" max="' + (i + 1) + '" width="' + r + '" customWidth="1"/>'; }).join('') + '</cols>' +
      '<sheetData>' + t.hang.map(function(h, y) {
        return '<row r="' + (y + 1) + '">' + h.map(function(o, x) {
          if (o === null || o === undefined || o === '') return '';
          let dau = '<c r="' + cot(x) + (y + 1) + '"' + (y == 0 ? ' s="1"' : '');
          return typeof o == 'number' ? dau + '><v>' + o + '</v></c>'
            : dau + ' t="inlineStr"><is><t xml:space="preserve">' + an(o) + '</t></is></c>';
        }).join('') + '</row>';
      }).join('') + '</sheetData></worksheet>';
  }

  function tao(cacTrang) {
    let z = new JSZip();
    z.file('[Content_Types].xml', DAU + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">' +
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' +
      '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>' +
      '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' +
      cacTrang.map(function(t, i) {
        return '<Override PartName="/xl/worksheets/sheet' + (i + 1) + '.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>';
      }).join('') + '</Types>');
    z.file('_rels/.rels', DAU + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
      '<Relationship Id="rId1" Type="' + QH + '/officeDocument" Target="xl/workbook.xml"/></Relationships>');
    z.file('xl/workbook.xml', DAU + '<workbook xmlns="' + NS + '" xmlns:r="' + QH + '"><sheets>' + cacTrang.map(function(t, i) {
      return '<sheet name="' + tenTrang(t.ten) + '" sheetId="' + (i + 1) + '" r:id="rId' + (i + 1) + '"/>';
    }).join('') + '</sheets></workbook>');
    z.file('xl/_rels/workbook.xml.rels', DAU + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
      cacTrang.map(function(t, i) {
        return '<Relationship Id="rId' + (i + 1) + '" Type="' + QH + '/worksheet" Target="worksheets/sheet' + (i + 1) + '.xml"/>';
      }).join('') + '<Relationship Id="rId' + (cacTrang.length + 1) + '" Type="' + QH + '/styles" Target="styles.xml"/></Relationships>');
    z.file('xl/styles.xml', DAU + '<styleSheet xmlns="' + NS + '">' +
      '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts>' +
      '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>' +
      '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>' +
      '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>' +
      '<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>' +
      '<xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs></styleSheet>');
    cacTrang.forEach(function(t, i) { z.file('xl/worksheets/sheet' + (i + 1) + '.xml', trang(t)); });
    return z.generateAsync({ type: 'blob', compression: 'DEFLATE', mimeType: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
  }

  return { tao: tao };
})();
