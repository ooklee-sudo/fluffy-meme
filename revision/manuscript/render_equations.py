"""Render the display equations ($$ ... | n) of manuscript.md to PNG with matplotlib mathtext."""
import json
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"mathtext.fontset": "stix", "font.family": "STIXGeneral"})
GREEK = {"α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta", "ε": r"\varepsilon",
         "η": r"\eta", "θ": r"\theta", "κ": r"\kappa", "μ": r"\mu", "ρ": r"\rho", "σ": r"\sigma",
         "τ": r"\tau", "φ": r"\varphi", "ψ": r"\psi", "ω": r"\omega", "Γ": r"\Gamma", "Π": r"\Pi",
         "Φ": r"\Phi", "−": "-", "≤": r"\leq", "≥": r"\geq", "∞": r"\infty"}


def to_mathtext(s):
    for k, v in GREEK.items():
        s = s.replace(k, v + " " if v.startswith("\\") else v)
    s = s.replace(r"\frac", r"\dfrac").replace(r" \\ ", r" \quad ")
    s = re.sub(r"\\int_\{([^}]*)\}\^\{([^}]*)\}", r"\\int_{\1}^{\2}\\,", s)
    return s


def main():
    src = open(os.path.join(HERE, "manuscript.md"), encoding="utf8").read().split("\n")
    meta = {}
    for line in src:
        if line.startswith("$$"):
            body, num = line[2:].rsplit("|", 1)
            num = num.strip()
            tex = "$" + to_mathtext(body.strip()) + "$"
            fig = plt.figure(figsize=(0.01, 0.01))
            fig.text(0, 0, tex, fontsize=13)
            path = os.path.join(HERE, "eq", f"eq_{num}.png")
            fig.savefig(path, dpi=300, bbox_inches="tight", pad_inches=0.04, transparent=False)
            plt.close(fig)
            from PIL import Image
            w, h = Image.open(path).size
            meta[num] = {"file": path, "w": w, "h": h}
            print(num, w, h)
    json.dump(meta, open(os.path.join(HERE, "eq", "equations.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
