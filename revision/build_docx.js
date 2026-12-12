// Build revision/TEM_revision_package.docx from TEM_revision_package.md.
// Handles the subset of Markdown used in that file: headings, paragraphs, block quotes,
// pipe tables, fenced code, numbered and bulleted lists, **bold**, *italic*, `code`.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, AlignmentType, LevelFormat, HeadingLevel, Footer, PageNumber,
} = require("docx");

const src = fs.readFileSync(path.join(__dirname, "TEM_revision_package.md"), "utf8").split("\n");
const PAGE_W = 11906, MARGIN = 1134, TEXT_W = PAGE_W - 2 * MARGIN; // A4, 2 cm margins
const FONT = "Calibri";
const C = { replace: "1F4E79", insert: "2E7D32", check: "B45309", quoteBg: "F3F6FA", quoteBar: "8EAADB",
  checkBg: "FFF7E6", head: "D9E2F3", border: "A6A6A6" };

// ---- inline formatting --------------------------------------------------------------------
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*\[(?:REPLACE|INSERT|ADD to [^\]]*|AUTHOR CHECK)\]\*\*|\*\*[^*]+\*\*|`[^`]+`|\*[^*\s][^*]*\*)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ ...base, text: text.slice(last, m.index) }));
    const t = m[0];
    if (/^\*\*\[/.test(t)) {
      const label = t.slice(2, -2);
      const color = label.includes("AUTHOR") ? C.check : label.includes("REPLACE") ? C.replace : C.insert;
      out.push(new TextRun({ ...base, text: label, bold: true, color }));
    } else if (t.startsWith("**")) out.push(new TextRun({ ...base, text: t.slice(2, -2), bold: true }));
    else if (t.startsWith("`")) out.push(new TextRun({ ...base, text: t.slice(1, -1), font: "Consolas", size: (base.size || 21) - 2 }));
    else out.push(new TextRun({ ...base, text: t.slice(1, -1), italics: true }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ ...base, text: text.slice(last) }));
  return out;
}

// ---- blocks ---------------------------------------------------------------------------------
const body = [];
const para = (text, opts = {}) => new Paragraph({ spacing: { after: 120, line: 276 }, ...opts, children: runs(text, opts.run || {}) });

function quoteParas(lines) {
  // a block quote is draft manuscript text: shaded, with a coloured bar on the left
  const paras = []; let buf = [];
  const flush = () => { if (buf.length) { paras.push(buf.join(" ")); buf = []; } };
  for (const l of lines) { const t = l.replace(/^>\s?/, ""); if (t.trim() === "") flush(); else buf.push(t.trim()); }
  flush();
  return paras.map((p, i) => new Paragraph({
    children: runs(p),
    shading: { type: ShadingType.CLEAR, fill: C.quoteBg, color: "auto" },
    border: { left: { style: BorderStyle.SINGLE, size: 18, color: C.quoteBar, space: 8 } },
    indent: { left: 240, right: 120 },
    spacing: { after: i === paras.length - 1 ? 160 : 80, line: 276 },
  }));
}

function table(lines) {
  const rows = lines.filter((l) => !/^\|\s*-/.test(l)).map((l) => l.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim()));
  const n = rows[0].length;
  const len = Array.from({ length: n }, (_, j) => Math.max(...rows.map((r) => Math.min((r[j] || "").length, 60)), 4));
  const tot = len.reduce((a, b) => a + b, 0);
  let widths = len.map((x) => Math.max(700, Math.round((TEXT_W * x) / tot)));
  const s = widths.reduce((a, b) => a + b, 0);
  widths = widths.map((w) => Math.floor((w * TEXT_W) / s));
  widths[n - 1] += TEXT_W - widths.reduce((a, b) => a + b, 0);
  const size = n >= 7 ? 15 : 17;
  const b = { style: BorderStyle.SINGLE, size: 4, color: C.border };
  return new Table({
    width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({
      tableHeader: i === 0,
      children: r.map((cell, j) => new TableCell({
        width: { size: widths[j], type: WidthType.DXA },
        borders: { top: b, bottom: b, left: b, right: b },
        shading: i === 0 ? { type: ShadingType.CLEAR, fill: C.head, color: "auto" } : undefined,
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({ children: runs(cell, { size, bold: i === 0 || undefined }) })],
      })),
    })),
  });
}

let i = 0;
let listCounter = 0;
while (i < src.length) {
  const l = src[i];
  if (l.trim() === "" ) { i++; continue; }
  if (/^---\s*$/.test(l)) {
    body.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: C.border, space: 1 } }, spacing: { after: 160 } }));
    i++; continue;
  }
  const h = l.match(/^(#{1,3})\s+(.*)$/);
  if (h) {
    const lvl = h[1].length;
    const text = h[2];
    let color;
    if (text.includes("[REPLACE]")) color = C.replace; else if (text.includes("[INSERT]")) color = C.insert;
    body.push(new Paragraph({
      heading: [HeadingLevel.TITLE, HeadingLevel.HEADING_1, HeadingLevel.HEADING_2][lvl - 1],
      children: color ? [new TextRun({ text, color })] : runs(text),
    }));
    i++; continue;
  }
  if (l.startsWith(">")) {
    const blk = []; while (i < src.length && src[i].startsWith(">")) blk.push(src[i++]);
    body.push(...quoteParas(blk)); continue;
  }
  if (l.startsWith("|")) {
    const blk = []; while (i < src.length && src[i].startsWith("|")) blk.push(src[i++]);
    body.push(table(blk)); body.push(new Paragraph({ spacing: { after: 60 } })); continue;
  }
  if (l.startsWith("```")) {
    i++; const blk = []; while (i < src.length && !src[i].startsWith("```")) blk.push(src[i++]); i++;
    for (const c of blk) body.push(new Paragraph({
      children: [new TextRun({ text: c, font: "Consolas", size: 17 })],
      shading: { type: ShadingType.CLEAR, fill: "F2F2F2", color: "auto" }, spacing: { after: 0 },
    }));
    body.push(new Paragraph({ spacing: { after: 120 } })); continue;
  }
  const num = l.match(/^(\d+)\.\s+(.*)$/);
  const bul = l.match(/^-\s+(.*)$/);
  if (num || bul) {
    const ref = num ? `num${listCounter++}` : "bul";
    while (i < src.length && (/^(\d+)\.\s+/.test(src[i]) || /^-\s+/.test(src[i]))) {
      let t = src[i].replace(/^(\d+\.|-)\s+/, ""); i++;
      while (i < src.length && /^\s{2,}\S/.test(src[i])) t += " " + src[i++].trim();
      body.push(new Paragraph({ numbering: { reference: num ? ref : "bul", level: 0 }, spacing: { after: 80, line: 276 }, children: runs(t) }));
    }
    continue;
  }
  // ordinary paragraph (join wrapped lines)
  let t = l.trim(); i++;
  while (i < src.length && src[i].trim() !== "" && !/^(#|>|\||```|-\s|\d+\.\s|---)/.test(src[i])) t += " " + src[i++].trim();
  const isCheck = t.startsWith("**[AUTHOR CHECK]**");
  body.push(new Paragraph({
    children: runs(t), spacing: { after: 120, line: 276 },
    shading: isCheck ? { type: ShadingType.CLEAR, fill: C.checkBg, color: "auto" } : undefined,
    border: isCheck ? { left: { style: BorderStyle.SINGLE, size: 18, color: C.check, space: 8 } } : undefined,
    indent: isCheck ? { left: 240, right: 120 } : undefined,
  }));
}

const numConfigs = [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }];
for (let k = 0; k < listCounter; k++) numConfigs.push({ reference: `num${k}`, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] });

const doc = new Document({
  creator: "Authors",
  title: "Revision package: ISRE-2026-4666 to IEEE TEM",
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 34, bold: true, color: "1F3864" }, paragraph: { spacing: { before: 0, after: 200 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 28, bold: true, color: "1F3864" }, paragraph: { spacing: { before: 300, after: 140 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 23, bold: true, color: "2F5496" }, paragraph: { spacing: { before: 220, after: 100 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: numConfigs },
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "7F7F7F" })] })] }) },
    children: body,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  const out = path.join(__dirname, "TEM_revision_package.docx");
  fs.writeFileSync(out, buf);
  console.log("wrote", out);
});
