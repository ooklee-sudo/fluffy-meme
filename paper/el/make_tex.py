"""Convert letter.md / online_appendix.md into elsarticle LaTeX sources (el/tex/) and compile them.

The markdown files stay the single source; this script wraps pandoc's LaTeX body in an elsarticle front matter.
Highlights go to a separate file, as Elsevier requires.
"""
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "tex"
OUT.mkdir(exist_ok=True)

PRE = r"""\documentclass[review,authoryear,12pt]{elsarticle}
\usepackage{amsmath,amssymb}
\usepackage{graphicx,longtable,booktabs,array,calc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[hidelinks]{hyperref}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\newtheorem{proposition}{Proposition}
\journal{Economics Letters}
\begin{document}
\begin{frontmatter}
"""


def label(ref):
    m = re.match(r"(.+?),? (\d{4}[a-z]?)[.,]", ref)
    who, yr = (m.group(1), m.group(2)) if m else (ref[:20], "")
    first = who.split(",")[0]
    return "%s(%s)" % (first, yr)


def inline(md):
    return body_tex(md).strip()


def body_tex(md):
    md = re.sub(r"^\|:?-{3,}[-|:]*$", lambda m: "|" + "|".join(("---:" if c.strip().endswith(":") and not c.strip().startswith(":") else "---") for c in m.group(0).strip("|").split("|")) + "|", md, flags=re.M)
    md = re.sub(r"^# (\d+\.|Appendix [A-Z]\.) ", "# ", md, flags=re.M)        # LaTeX numbers sections itself
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "latex", "--wrap=preserve", "--columns=400"], input=md,
                       capture_output=True, text=True, check=True)
    t = r.stdout
    t = t.replace("figs/", "../figs/")
    t = t.replace("\\begin{longtable}", "{\\footnotesize\\setlength{\\tabcolsep}{4pt}\n\\begin{longtable}").replace("\\end{longtable}", "\\end{longtable}}")
    t = re.sub(r"\\begin\{figure\}", r"\\begin{figure}[t]", t)
    t = t.replace("\\includegraphics{", "\\includegraphics[width=\\textwidth]{")
    t = re.sub(r"\\caption\{\\textbf\{Figure \d+\.\} ", r"\\caption{", t)
    return t


def letter():
    s = (HERE / "letter.md").read_text()
    title = re.search(r'^title: "(.*)"', s, flags=re.M).group(1)
    abstract = re.search(r"\*\*Abstract\.\*\* (.*)", s).group(1)
    kw = re.search(r"\*\*Keywords:\*\* (.*)", s).group(1).split("; ")
    jel = re.search(r"\*\*JEL codes:\*\* (.*)", s).group(1).split(", ")
    hl = re.findall(r"^- (.*)$", s.split("\\newpage")[0], flags=re.M)
    body = s.split("\\newpage", 1)[1]
    main, refs = body.split("# References", 1)
    head = PRE + "\\title{%s}\n" % title + \
        "\\author{[Author name]}\n\\address{[Affiliation and address]}\n" + \
        "\\begin{abstract}\n%s\n\\end{abstract}\n" % inline(abstract) + \
        "\\begin{keyword}\n%s\n\\JEL %s\n\\end{keyword}\n\\end{frontmatter}\n" % (" \\sep ".join(inline(k) for k in kw), " \\sep ".join(jel))
    bib = "\\section*{References}\n\\begin{thebibliography}{99}\n\\setlength{\\itemsep}{0pt}\n"
    for i, p in enumerate([p.strip() for p in refs.strip().split("\n\n") if p.strip()]):
        bib += "\\bibitem[%s]{r%d} %s\n" % (label(p), i, body_tex(p).strip())
    bib += "\\end{thebibliography}\n"
    tex = head + body_tex(main) + bib + "\\end{document}\n"
    (OUT / "letter.tex").write_text(tex)
    (OUT / "highlights.txt").write_text("\n".join("- " + h for h in hl) + "\n")


def appendix():
    s = (HERE / "online_appendix.md").read_text()
    title = re.search(r'^subtitle: "(.*)"', s, flags=re.M).group(1)
    body = s.split("---", 2)[2]
    main, refs = body.split("# References", 1)
    head = PRE.replace("\\begin{frontmatter}\n", "") .replace("\\journal{Economics Letters}\n", "") + \
        "\\begin{center}{\\Large Online Appendix: Proofs}\\\\[4pt]{\\large %s}\\end{center}\n" % title
    head = head.replace("\\documentclass[review,authoryear,12pt]{elsarticle}", "\\documentclass[review,authoryear,12pt]{elsarticle}\n\\renewcommand{\\theequation}{S\\arabic{equation}}")
    bib = "\\section*{References}\n\\begin{thebibliography}{99}\n"
    for i, p in enumerate([p.strip() for p in refs.strip().split("\n\n") if p.strip()]):
        bib += "\\bibitem[%s]{r%d} %s\n" % (label(p), i, body_tex(p).strip())
    bib += "\\end{thebibliography}\n"
    (OUT / "online_appendix.tex").write_text(head + body_tex(main) + bib + "\\end{document}\n")


if __name__ == "__main__":
    letter(); appendix()
    for f in ("letter", "online_appendix"):
        (OUT / (f + ".aux")).unlink(missing_ok=True)
        for _ in range(2):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f + ".tex"], cwd=OUT,
                               capture_output=True, text=True)
        print(f, "ok" if r.returncode == 0 else r.stdout[-3000:])
