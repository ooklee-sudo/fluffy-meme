// Build manuscript.docx from manuscript.md (custom light markup; see README section in this file).
//   @title/@authors/@abstract/@relevance/@keywords   front matter
//   # / ##             numbered section (I., II.) / subsection (A., B.)
//   @appendix Title    unnumbered appendix heading
//   @table LABEL | caption   then pipe rows, optional @note
//   @figure file | caption
//   $$ latex | n       display equation (rendered by render_equations.py)
//   @references        IEEE reference list, numbered by first citation [@key]
//   $...$              inline math: _{..} ^{..} \hat{v} \bar{v} \frac{a}{b} \min \{ \}
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, AlignmentType, LevelFormat, Footer, PageNumber, ImageRun, TabStopType, Tab,
} = require("docx");
const REFS = require("./references.js");

const HERE = __dirname;
const lines = fs.readFileSync(path.join(HERE, "manuscript.md"), "utf8").split("\n");
const EQ = JSON.parse(fs.readFileSync(path.join(HERE, "eq", "equations.json"), "utf8"));
const FIG_DIR = path.join(HERE, "..", "figures");

const PAGE_W = 12240, PAGE_H = 15840, MARGIN = 1440, TEXT_W = PAGE_W - 2 * MARGIN;
const FONT = "Times New Roman", SIZE = 22, LINE = 300;

// ---- citations: number by first appearance ---------------------------------------------------
const order = [];
for (const l of lines) for (const m of l.matchAll(/\[@([a-z0-9]+)\]/g)) if (!order.includes(m[1])) order.push(m[1]);
for (const k of order) if (!REFS[k]) throw new Error("missing reference: " + k);
const unused = Object.keys(REFS).filter((k) => !order.includes(k));
if (unused.length) console.warn("unused references:", unused.join(", "));
const cite = (s) => s.replace(/\[@([a-z0-9]+)\]/g, (_, k) => `[${order.indexOf(k) + 1}]`);

// ---- inline math -----------------------------------------------------------------------------
const UPRIGHT_FUN = ["min", "max", "sup", "exp", "log"];
function mathRuns(src, base) {
  let s = src
    .replace(/\\hat\{([^{}])\}/g, "$1̂").replace(/\\bar\{([^{}])\}/g, "$1̄")
    .replace(/\\mathcal\{W\}/g, "𝒲")
    .replace(/\\frac\{1\}\{2\}/g, "½").replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g, "($1)/($2)")
    .replace(/\\left|\\right/g, "").replace(/\\\{/g, "{").replace(/\\\}/g, "}")
    .replace(/\\quad/g, "  ").replace(/\\,/g, " ").replace(/\\int/g, "∫");
  for (const f of UPRIGHT_FUN) s = s.replace(new RegExp("\\\\" + f, "g"), "\u0001" + f + "\u0002");
  const out = [];
  let i = 0;
  const push = (text, opts = {}) => { if (text) out.push(new TextRun({ ...base, smallCaps: false, text, ...opts })); };
  while (i < s.length) {
    const ch = s[i];
    if (ch === "\u0001") { const j = s.indexOf("\u0002", i); push(s.slice(i + 1, j)); i = j + 1; continue; }
    if (ch === "_" || ch === "^") {
      let arg;
      if (s[i + 1] === "{") {
        let depth = 0, j = i + 1;
        for (; j < s.length; j++) { if (s[j] === "{") depth++; else if (s[j] === "}" && --depth === 0) break; }
        arg = s.slice(i + 2, j); i = j + 1;
      } else { arg = s[i + 1]; i += 2; }
      const upright = /^[A-Za-z]{2,}$/.test(arg) && !/^[A-Z][A-Z]?$/.test(arg);
      const key = ch === "_" ? "subScript" : "superScript";
      tokenize(arg).forEach((t) => push(t.text, { [key]: true, italics: !upright && t.italic }));
      continue;
    }
    // collect a run of same-style characters
    let j = i; const it = isItalic(ch);
    while (j < s.length && !"_^\u0001".includes(s[j]) && isItalic(s[j]) === it) j++;
    push(s.slice(i, j), { italics: it }); i = j;
  }
  return out;
}
function isItalic(c) { return /[A-Za-zα-ω̂̄]/.test(c) && !/[ΓΠΦ]/.test(c); }
function tokenize(arg) {
  const plain = arg.replace(/\\hat\{([^{}])\}/g, "$1̂").replace(/\\bar\{([^{}])\}/g, "$1̄").replace(/[{}]/g, "");
  const out = []; let i = 0;
  while (i < plain.length) { const it = isItalic(plain[i]); let j = i; while (j < plain.length && isItalic(plain[j]) === it) j++; out.push({ text: plain.slice(i, j), italic: it }); i = j; }
  return out;
}

// ---- inline text: citations, **bold**, *italic*, $math$ ---------------------------------------
function runs(text, base = {}) {
  text = cite(text);
  const out = [];
  const re = /(\$[^$]+\$|\*\*[^*]+\*\*|\*[^*\s][^*]*\*)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ ...base, text: text.slice(last, m.index) }));
    const t = m[0];
    if (t.startsWith("$")) out.push(...mathRuns(t.slice(1, -1), base));
    else if (t.startsWith("**")) out.push(...runs(t.slice(2, -2), { ...base, bold: true }));
    else out.push(...runs(t.slice(1, -1), { ...base, italics: true }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ ...base, text: text.slice(last) }));
  return out;
}

const P = (children, opts = {}) => new Paragraph({ spacing: { after: 120, line: LINE }, alignment: AlignmentType.JUSTIFIED, ...opts, children });
const ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"];

// ---- tables ----------------------------------------------------------------------------------
function buildTable(label, caption, rowsSrc, note) {
  const rows = rowsSrc.filter((l) => !/^\|\s*-/.test(l)).map((l) => l.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim()));
  const n = rows[0].length;
  const plainLen = (s) => cite(s).replace(/\$|\\[a-z]+|[{}_^]/g, "").length;
  const len = Array.from({ length: n }, (_, j) => Math.max(...rows.map((r, i) => Math.min(plainLen(r[j] || ""), i === 0 ? 14 : 30)), 5) + 4);
  const tot = len.reduce((a, b) => a + b, 0);
  let widths = len.map((x) => Math.max(800, Math.round((TEXT_W * x) / tot)));
  const s = widths.reduce((a, b) => a + b, 0);
  widths = widths.map((w) => Math.floor((w * TEXT_W) / s));
  widths[n - 1] += TEXT_W - widths.reduce((a, b) => a + b, 0);
  const size = n >= 8 ? 15 : n >= 6 ? 17 : 18;
  const rule = { style: BorderStyle.SINGLE, size: 6, color: "000000" };
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const out = [
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 200, after: 0 }, children: [new TextRun({ text: label, size: 18 })] }),
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { after: 80 }, children: runs(caption, { size: 18, smallCaps: true }) }),
  ];
  out.push(new Table({
    width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({
      tableHeader: i === 0, cantSplit: true,
      children: r.map((cell, j) => new TableCell({
        width: { size: widths[j], type: WidthType.DXA },
        borders: { top: i === 0 ? rule : none, bottom: i === 0 || i === rows.length - 1 ? rule : none, left: none, right: none },
        margins: { top: 30, bottom: 30, left: 70, right: 70 },
        children: [new Paragraph({ alignment: j === 0 ? AlignmentType.LEFT : AlignmentType.CENTER, children: runs(cell, { size, bold: i === 0 && cell !== "" ? true : undefined }) })],
      })),
    })),
  }));
  out.push(new Paragraph({ spacing: { before: 60, after: 200 }, children: note ? runs("*Note:* " + note, { size: 17 }) : [] }));
  return out;
}

// ---- figures and equations -------------------------------------------------------------------
function pngSize(file) { const b = fs.readFileSync(file); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; }
function buildFigure(file, caption, num) {
  const f = path.join(FIG_DIR, file);
  const { w, h } = pngSize(f);
  const W = file.includes("robustness") ? 620 : file.includes("releases") ? 560 : 460, H = Math.round((W * h) / w);
  return [
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 160, after: 60 }, children: [new ImageRun({ type: "png", data: fs.readFileSync(f), transformation: { width: W, height: H } })] }),
    new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 200 }, children: [new TextRun({ text: `Fig. ${num}. `, size: 18 }), ...runs(caption, { size: 18 })] }),
  ];
}
function buildEquation(num) {
  const e = EQ[num];
  const scale = 0.3; // 300-dpi pixels -> 96-dpi pixels at the 13-pt source size
  let W = Math.round(e.w * scale), H = Math.round(e.h * scale);
  const maxW = 520; if (W > maxW) { H = Math.round((H * maxW) / W); W = maxW; }
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const nb = { top: none, bottom: none, left: none, right: none };
  const side = 900, mid = TEXT_W - 2 * side;
  const cell = (w, children, align) => new TableCell({ width: { size: w, type: WidthType.DXA }, borders: nb, verticalAlign: "center",
    children: [new Paragraph({ alignment: align, children })] });
  return [new Table({
    width: { size: TEXT_W, type: WidthType.DXA }, columnWidths: [side, mid, side],
    borders: { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none },
    rows: [new TableRow({ cantSplit: true, children: [
      cell(side, [], AlignmentType.LEFT),
      cell(mid, [new ImageRun({ type: "png", data: fs.readFileSync(e.file), transformation: { width: W, height: H } })], AlignmentType.CENTER),
      cell(side, [new TextRun(`(${num})`)], AlignmentType.RIGHT)] })],
  }), new Paragraph({ spacing: { after: 60 } })];
}

// ---- main pass -------------------------------------------------------------------------------
const front = {}; const body = []; let sec = 0, sub = 0, fig = 0, inAppendix = false; let listN = 0;
let i = 0;
while (i < lines.length) {
  const l = lines[i];
  if (l.trim() === "") { i++; continue; }
  let m;
  if ((m = l.match(/^@(title|authors|abstract|relevance|keywords)\s+(.*)$/))) { front[m[1]] = m[2]; i++; continue; }
  if (l.startsWith("@references")) {
    body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 360, after: 160 }, keepNext: true, children: [new TextRun({ text: "References", smallCaps: true, size: 22 })] }));
    order.forEach((k, idx) => body.push(new Paragraph({
      tabStops: [{ type: TabStopType.LEFT, position: 540 }], indent: { left: 540, hanging: 540 }, spacing: { after: 60 },
      children: [new TextRun({ text: `[${idx + 1}]\u00A0`, size: 18 }), new TextRun({ children: [new Tab()], size: 18 }), ...runs(REFS[k], { size: 18 })],
    })));
    i++; continue;
  }
  if ((m = l.match(/^@appendix\s+(.*)$/))) {
    inAppendix = true;
    const [a, t] = m[1].split(/:\s*/);
    body.push(new Paragraph({ alignment: AlignmentType.CENTER, pageBreakBefore: a.endsWith("A"), spacing: { before: 360, after: 40 }, keepNext: true, children: [new TextRun({ text: a, smallCaps: true, size: 22 })] }));
    body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 160 }, keepNext: true, children: [new TextRun({ text: t, smallCaps: true, size: 22 })] }));
    i++; continue;
  }
  if ((m = l.match(/^(#{1,2})\s+(.*)$/))) {
    if (m[1] === "#") {
      sub = 0;
      body.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 320, after: 140 }, keepNext: true, children: [new TextRun({ text: `${ROMAN[sec++]}. `, size: 22 }), new TextRun({ text: m[2], smallCaps: true, size: 22 })] }));
    } else {
      body.push(new Paragraph({ spacing: { before: 200, after: 100 }, keepNext: true, children: [new TextRun({ text: `${String.fromCharCode(65 + sub++)}. `, italics: true }), ...runs(m[2], { italics: true })] }));
    }
    i++; continue;
  }
  if ((m = l.match(/^@table\s+(.*?)\s*\|\s*(.*)$/))) {
    i++; const blk = []; while (i < lines.length && lines[i].startsWith("|")) blk.push(lines[i++]);
    let note; if (i < lines.length && lines[i].startsWith("@note")) note = lines[i++].replace(/^@note\s+/, "");
    body.push(...buildTable(m[1], m[2], blk, note)); continue;
  }
  if ((m = l.match(/^@figure\s+(\S+)\s*\|\s*(.*)$/))) { body.push(...buildFigure(m[1], m[2], ++fig)); i++; continue; }
  if (l.startsWith("$$")) { body.push(...buildEquation(l.slice(2).split("|").pop().trim())); i++; continue; }
  if (/^\d+\.\s/.test(l)) {
    const ref = `num${listN++}`;
    while (i < lines.length && /^\d+\.\s/.test(lines[i])) body.push(P(runs(lines[i++].replace(/^\d+\.\s+/, "")), { numbering: { reference: ref, level: 0 }, spacing: { after: 80, line: LINE } }));
    continue;
  }
  body.push(P(runs(l), { indent: { firstLine: 288 } })); i++;
}

// ---- front matter ----------------------------------------------------------------------------
const head = [
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 200 }, children: [new TextRun({ text: front.title, size: 34 })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 360 }, children: [new TextRun({ text: front.authors, italics: true, size: 20 })] }),
  P([new TextRun({ text: "Abstract", bold: true, italics: true }), new TextRun({ text: "—", bold: true }), ...runs(front.abstract, { bold: true })]),
  P([new TextRun({ text: "Managerial Relevance Statement", bold: true, italics: true }), new TextRun({ text: "—" }), ...runs(front.relevance)]),
  P([new TextRun({ text: "Index Terms", bold: true, italics: true }), new TextRun({ text: "—" }), ...runs(front.keywords)], { spacing: { after: 240, line: LINE } }),
];

const numbering = { config: Array.from({ length: listN }, (_, k) => ({ reference: `num${k}`, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1)", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] })) };
const doc = new Document({
  creator: "Anonymous", title: front.title,
  styles: { default: { document: { run: { font: FONT, size: SIZE } } } },
  numbering,
  sections: [{
    properties: { page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: [...head, ...body],
  }],
});
Packer.toBuffer(doc).then((buf) => {
  const out = path.join(HERE, "manuscript.docx");
  fs.writeFileSync(out, buf);
  console.log("wrote", out, "| references:", order.length);
});
