// Build revision/cover_letter/cover_letter_TEM.docx (cover letter for IEEE TEM submission).
const fs = require("fs");
const path = require("path");
const { Document, Packer, Paragraph, TextRun, AlignmentType, LevelFormat } = require("docx");

const FONT = "Times New Roman";
const SZ = 22; // 11 pt

// "*text*" -> italic runs
function runs(text) {
  return text.split(/(\*[^*]+\*)/).filter(Boolean).map(t =>
    t.startsWith("*") ? new TextRun({ text: t.slice(1, -1), italics: true }) : new TextRun(t));
}
const p = (text, opts = {}) => new Paragraph({ children: runs(text), spacing: { after: 200 }, ...opts });
const lines = (arr, after = 240) => new Paragraph({ alignment: AlignmentType.LEFT,
  spacing: { after },
  children: arr.map((t, i) => new TextRun({ text: t, break: i ? 1 : 0 })),
});
const item = text => new Paragraph({ children: runs(text), numbering: { reference: "contrib", level: 0 }, spacing: { after: 120 } });

const body = [
  lines(["[Corresponding author name]", "[Department, University]", "[Address]", "[Email]"]),
  lines(["[Date]"]),
  lines(["Editor-in-Chief", "IEEE Transactions on Engineering Management"]),
  p("Dear Editor-in-Chief,"),
  p("We are pleased to submit our manuscript, “When the Platform Moves Underneath: Maintaining Complementary IT Assets Under Endogenous Release Cadence,” for consideration as a regular paper in *IEEE Transactions on Engineering Management*."),
  p("Firms now build complementary assets, such as fine-tuned models, on foundation-model platforms they do not control. When the provider retires a base model, these assets must be moved or rebuilt. The paper studies this post-adoption maintenance problem. At each retirement, a firm can copy its asset to the successor model at no cost, transfer it with a costly tool, or retrain it. We model this as a real option whose expiry date is set by the provider’s choice of release cadence and compatibility support."),
  p("The paper makes three contributions to research on technology management:", { spacing: { after: 120 } }),
  item("It extends real options analysis of technology investment under anticipated innovation from the adoption decision to the maintenance of assets after adoption. It characterizes when a firm should copy, transfer, or retrain, and gives a cost bound below which a transfer tool pays."),
  item("It adds a maintenance channel to the literature on excessive upgrades and planned obsolescence. A provider that captures part of enterprise surplus releases too often if and only if the average customer is harmed at the margin. Compatibility tooling and release speed are strategic complements, and better tools shift surplus away from firms with high-value assets."),
  item("Under logit duopoly, each provider internalizes exactly one-third of the marginal change in customer surplus, and providers can separate into a fast, compatible platform and a slow, stable one."),
  p("The manuscript fits the journal’s readership because it builds on work published in *IEEE Transactions on Engineering Management* on real options in technology adoption, adoption timing under anticipated innovation, and modular upgradeability. It speaks to engineering managers who must budget for model maintenance and negotiate platform terms.", { spacing: { before: 80, after: 200 } }),
  p("The managerial message is a simple rule. Copy first and measure. Retrain only the assets whose value exceeds a threshold that rises with the provider’s release pace, and pay for a transfer tool only when its cost is below the bound the paper derives. Procurement should negotiate release terms, such as long-term support or a minimum notice period, together with tooling. A Managerial Relevance Statement appears on the first page as the journal requires."),
  p("Two sets of measurements discipline the model. Release histories of six open-weight model families give a pooled rate of about two main-line versions per year. Recovery measurements on open model pairs from 160 million to 3 billion parameters show how the size of the upgrade and the task determine recovery. We present these measurements as an illustration of how a firm would apply the rule, not as estimates for production systems. A replication package with all code and data is available to reviewers through the editorial office."),
  p("We confirm that this manuscript is original, has not been published, and is not under consideration at any other journal. All authors have approved the submission and declare no conflicts of interest. The manuscript is prepared for double-blind review, and author information has been removed from the main file."),
  p("[Optional: An earlier version was submitted to another journal and was not sent out for review. This version adds a positioning against the literature on excessive upgrades, a closed-API setting with an open-weights extension, and a complete accounting of the robustness grid.]"),
  p("Thank you for considering our work. We look forward to hearing from you."),
  p("Sincerely,", { spacing: { after: 480 } }),
  p("[Corresponding author name], on behalf of all authors"),
];

const doc = new Document({
  creator: "", title: "Cover letter",
  styles: { default: { document: { run: { font: FONT, size: SZ } } },
    paragraphStyles: [{ id: "Normal", name: "Normal", run: { font: FONT, size: SZ },
      paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { line: 264 } } }] },
  numbering: { config: [{ reference: "contrib", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.",
    alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 },
    margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } }, children: body }],
});

Packer.toBuffer(doc).then(b => {
  const out = path.join(__dirname, "cover_letter_TEM.docx");
  fs.writeFileSync(out, b);
  console.log("wrote", out);
});
