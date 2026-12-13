// Build revision/title_page/title_page_TEM.docx: the separate, non-anonymized title page
// for double-blind submission to IEEE Transactions on Engineering Management.
const fs = require("fs");
const path = require("path");
const { Document, Packer, Paragraph, TextRun, AlignmentType } = require("docx");

const FONT = "Times New Roman";
const run = (text, o = {}) => new TextRun({ text, ...o });
const para = (children, o = {}) => new Paragraph({ children: [].concat(children), spacing: { after: 160 }, ...o });
const head = text => para(run(text, { bold: true }), { spacing: { before: 280, after: 120 }, keepNext: true });
const field = (label, value) => para([run(label + ": ", { bold: true }), run(value)], { spacing: { after: 80 } });

const TITLE = "When the Platform Moves Underneath: Maintaining Complementary IT Assets Under Endogenous Release Cadence";

const body = [
  para(run("Title Page", { bold: true, size: 20, allCaps: true }), { alignment: AlignmentType.CENTER, spacing: { after: 360 } }),
  para(run(TITLE, { size: 40 }), { alignment: AlignmentType.CENTER, spacing: { after: 360 } }),

  // Authors (IEEE style: name, membership grade)
  para([run("[First Author Name]"), run("1", { superScript: true }), run(", [IEEE Member grade, if any], "),
        run("[Second Author Name]"), run("2", { superScript: true }), run(", and "),
        run("[Third Author Name]"), run("1", { superScript: true })],
       { alignment: AlignmentType.CENTER, spacing: { after: 200 } }),
  para([run("1", { superScript: true }), run("[Department], [University], [City, Postal code], [Country]", { italics: true })],
       { alignment: AlignmentType.CENTER, spacing: { after: 60 } }),
  para([run("2", { superScript: true }), run("[Department], [University], [City, Postal code], [Country]", { italics: true })],
       { alignment: AlignmentType.CENTER, spacing: { after: 360 } }),

  head("Corresponding Author"),
  field("Name", "[Name]"),
  field("Affiliation", "[Department, University]"),
  field("Address", "[Postal address]"),
  field("Email", "[Email]"),
  field("ORCID", "[0000-0000-0000-0000]"),

  head("Manuscript Information"),
  field("Article type", "Regular paper"),
  field("Short title", "Maintaining Complementary IT Assets Under Endogenous Release Cadence"),
  field("Index Terms", "Compatibility, foundation models, IT platforms, planned obsolescence, platform governance, real options, software maintenance, technology management"),
  field("Manuscript length", "13 pages in IEEE two-column format, including references and appendices; 7 tables and 5 figures"),

  head("Funding"),
  para(run("[This work was supported by (funding agency) under Grant (number). / The authors received no specific funding for this work.]")),

  head("Acknowledgments"),
  para(run("[The authors thank ... for helpful comments. Optional.]")),

  head("Declaration of Interests"),
  para(run("The authors declare no conflicts of interest.")),

  head("Data and Code Availability"),
  para(run("A replication package with all code and data used in the paper is available to reviewers through the editorial office and will be made public upon publication. It reproduces Tables II to VII and the model-based figures. No proprietary or subscription data are used.")),

  head("Author Biographies"),
  para(run("[Biographies (about 100 words each, with photographs) are required by IEEE at the final-version stage. They can be added here or in the final manuscript.]", { italics: true })),
];

const doc = new Document({
  creator: "", title: "Title page",
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 },
    margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } }, children: body }],
});

Packer.toBuffer(doc).then(b => {
  const out = path.join(__dirname, "title_page_TEM.docx");
  fs.writeFileSync(out, b);
  console.log("wrote", out);
});
