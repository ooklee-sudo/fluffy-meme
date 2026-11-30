"""Draw Fig. 1 (mechanism) and the graphical abstract as SVG."""
FONT = "DejaVu Sans, Arial, sans-serif"
INK, MUTED, LINE = "#1f2933", "#52606d", "#9aa5b1"
ORANGE, ORANGE_BG = "#b45309", "#fdf0e3"
BLUE, BLUE_BG = "#1d4ed8", "#e8effd"
GREY_BG = "#f1f3f5"

def box(x, y, w, h, lines, fill=GREY_BG, stroke=LINE, bold_first=False, size=19, color=INK):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>']
    lh = size * 1.3; y0 = y + h / 2 - (len(lines) - 1) * lh / 2 + size * 0.35
    for i, t in enumerate(lines):
        wgt = "700" if (bold_first and i == 0) else "400"
        out.append(f'<text x="{x + w/2}" y="{y0 + i*lh}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="{wgt}" fill="{color}">{t}</text>')
    return "\n".join(out)

def arrow(x1, y1, x2, y2, color=MUTED):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.5" marker-end="url(#ah)"/>'

DEFS = f'''<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>'''

def fig1():
    W, H = 1600, 1000
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS,
         f'<rect width="{W}" height="{H}" fill="white"/>']
    # top chain
    bw, bh, y = 340, 120, 40
    xs = [40, 430, 820, 1210]
    top = [["Host A undercuts", "Host B's committed price"],
           ["All requests go to A", "until B's next move"],
           ["A's capacity runs out:", "excess requests get a 429"],
           ["The router retries them", "at Host B, which serves them"]]
    for x, t in zip(xs, top):
        s.append(box(x, y, bw, bh, t))
    for a, b in zip(xs, xs[1:]):
        s.append(arrow(a + bw, y + bh/2, b - 6, y + bh/2))
    s.append(f'<text x="{W/2}" y="{y+bh+60}" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="{INK}">Who pays for the requests that A turned away?</text>')
    # branch arrows
    s.append(arrow(W/2, y+bh+75, 420, 285)); s.append(arrow(W/2, y+bh+75, 1180, 285))
    # two columns
    cw, x1, x2 = 700, 60, 840
    rows = [(290, 110), (430, 100), (560, 110), (700, 140)]
    left = [(["Rule 1: penalize every rejection", "(per-host error rate, as OpenRouter documents)"], True),
            (["A pays the penalty ψ even though", "B served the requests"], False),
            (["An extra replica protects A's margin", "from undercutting; B reasons the same way"], False),
            (["Capacity race", "Capacity 58.0 vs efficient 45.0", "Total surplus 21.8 vs 24.4 (ψ = 0.3)"], True)]
    right = [(["Rule 2: penalize only failed requests", "(errors measured after fallback)"], True),
             (["A pays nothing: B absorbed", "the overflow"], False),
             (["An extra replica protects nothing"], False),
             (["Efficient capacity (45.0)", "Commitment only raises prices:", "consumer surplus 7.6 to 5.5"], True)]
    for (yy, hh), (lt, lb), (rt, rb) in zip(rows, left, right):
        s.append(box(x1, yy, cw, hh, lt, fill=ORANGE_BG, stroke=ORANGE, bold_first=lb))
        s.append(box(x2, yy, cw, hh, rt, fill=BLUE_BG, stroke=BLUE, bold_first=rb))
    for (ya, ha), (yb, _) in zip(rows, rows[1:]):
        s.append(arrow(x1 + cw/2, ya + ha, x1 + cw/2, yb - 6)); s.append(arrow(x2 + cw/2, ya + ha, x2 + cw/2, yb - 6))
    s.append(f'<text x="{W/2}" y="905" text-anchor="middle" font-family="{FONT}" font-size="19" fill="{MUTED}">Under simultaneous pricing, B responds to the undercut at once, so there is little margin to protect:</text>')
    s.append(f'<text x="{W/2}" y="935" text-anchor="middle" font-family="{FONT}" font-size="19" fill="{MUTED}">overbuilding under Rule 1 then starts only at a higher penalty (ψ ≥ 0.45 instead of ψ = 0.2).</text>')
    s.append('</svg>')
    return "\n".join(s)

def graphical_abstract():
    W, H = 1600, 820
    S1, S2, S3 = "#257de0", "#f47230", "#00b894"   # validated categorical slots 1-3 (light)
    TXT2, GRID = "#52606d", "#e4e7eb"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS,
         f'<rect width="{W}" height="{H}" fill="white"/>']
    T = lambda x, y, txt, size=19, w="400", col=INK, anchor="start": f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{col}">{txt}</text>'
    s.append(T(40, 58, "Price commitment, rejection costs, and capacity in AI inference markets", 30, "700"))
    # --- left: the market
    s.append(T(40, 118, "The market", 22, "700", TXT2))
    s.append(box(40, 140, 150, 70, ["Developers"], size=19))
    s.append(box(230, 140, 130, 70, ["Router"], size=19))
    s.append(box(400, 120, 130, 50, ["Host A"], size=18))
    s.append(box(400, 185, 130, 50, ["Host B"], size=18))
    s.append(arrow(190, 175, 224, 175)); s.append(arrow(360, 165, 394, 148)); s.append(arrow(360, 185, 394, 205))
    for k, line in enumerate(["Many hosts serve the same open-weight model",
                              "and post per-token prices they rarely revise.",
                              "Capacity is lumpy and arrives with a lag.",
                              "If Host A is full, the router retries at Host B."]):
        s.append(T(40, 272 + 28*k, line, 18))
    s.append(T(40, 412, "The question", 22, "700", TXT2))
    for k, line in enumerate(["Does switching discipline prices, and how do",
                              "price commitment and the router's treatment",
                              "of rejected requests shape investment?"]):
        s.append(T(40, 446 + 28*k, line, 18))
    s.append(T(40, 570, "The approach", 22, "700", TXT2))
    for k, line in enumerate(["Dynamic duopoly (Markov perfect equilibrium)",
                              "Simultaneous vs committed (alternating) prices",
                              "Two router rules for rejected requests"]):
        s.append(T(40, 604 + 28*k, "• " + line, 18))
    # --- centre: chart (Table 8, eight-point grid)
    X0, X1, Y0, Y1 = 640, 1120, 160, 600      # plot area
    xs = lambda v: X0 + (X1 - X0) * v / 0.6
    ys = lambda v: Y1 - (Y1 - Y0) * (v - 40) / (62 - 40)
    s.append(T(580, 118, "Mean installed capacity vs rejection cost ψ", 22, "700", TXT2))
    s.append(T(580, 142, "Base scenario, ρ = 2, eight-point price grid (Table 8)", 16, "400", TXT2))
    for v in (40, 45, 50, 55, 60):
        s.append(f'<line x1="{X0}" y1="{ys(v)}" x2="{X1}" y2="{ys(v)}" stroke="{GRID}" stroke-width="1"/>')
        s.append(T(X0 - 10, ys(v) + 6, str(v), 16, "400", TXT2, "end"))
    for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        s.append(T(xs(v), Y1 + 26, f"{v:g}", 16, "400", TXT2, "middle"))
    s.append(f'<line x1="{X0}" y1="{Y1}" x2="{X1}" y2="{Y1}" stroke="{LINE}" stroke-width="1.5"/>')
    s.append(T((X0 + X1)/2, Y1 + 56, "Rejection cost ψ per turned-away request", 17, "400", TXT2, "middle"))
    s.append(f'<text transform="translate({X0-52},{(Y0+Y1)/2}) rotate(-90)" text-anchor="middle" font-family="{FONT}" font-size="17" fill="{TXT2}">Capacity (request-units)</text>')
    s.append(f'<line x1="{xs(0.3)}" y1="{Y0}" x2="{xs(0.3)}" y2="{Y1}" stroke="{LINE}" stroke-width="1" stroke-dasharray="4 4"/>')
    s.append(T(xs(0.3) + 6, Y0 + 14, "base ψ", 15, "400", TXT2))
    def series(pts, col, dashed_gap=None):
        out = []
        for (a, b), (c, d) in zip(pts, pts[1:]):
            dash = ' stroke-dasharray="3 5"' if dashed_gap and (a, c) == dashed_gap else ""
            out.append(f'<line x1="{xs(a)}" y1="{ys(b)}" x2="{xs(c)}" y2="{ys(d)}" stroke="{col}" stroke-width="3"{dash} stroke-linecap="round"/>')
        for a, b in pts:
            out.append(f'<circle cx="{xs(a)}" cy="{ys(b)}" r="6" fill="{col}" stroke="white" stroke-width="2"/>')
        return out
    psi = [0, 0.05, 0.1, 0.2, 0.3, 0.45, 0.6]
    s += series([(p, 45.0) for p in psi], S1)
    s += series(list(zip(psi, [45.0, 45.0, 45.0, 45.1, 45.7, 54.3, 59.2])), S3)
    s += series([(0, 45.0), (0.05, 45.0), (0.2, 56.5), (0.3, 58.0), (0.45, 59.4), (0.6, 59.8)], S2, dashed_gap=(0.05, 0.2))
    # direct labels (text ink, colored key mark beside)
    def key(x, y, col, lines):
        out = [f'<line x1="{x}" y1="{y-6}" x2="{x+22}" y2="{y-6}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>']
        for k, l in enumerate(lines):
            out.append(T(x + 30, y + 22*k, l, 16, "400", INK))
        return out
    s += key(X0 + 12, ys(61.0), S2, ["Penalize every rejection,", "committed prices"])
    s += key(xs(0.36), ys(51.2), S3, ["Penalize every rejection,", "simultaneous prices"])
    s += key(xs(0.24), ys(42.6), S1, ["Penalize only failed requests,", "both protocols (= efficient, 45)"])
    s.append(T(X0, Y1 + 84, "Simultaneous pricing: highest equilibrium found. Dotted: no convergence at ψ = 0.1.", 14, "400", TXT2))
    # --- right: findings
    s.append(T(1185, 118, "Findings", 22, "700", TXT2))
    f = [(["Switching does not lower", "prices when total capacity", "is short of demand"], GREY_BG, LINE),
         (["Price competition does not", "cause underinvestment"], GREY_BG, LINE),
         (["Penalizing every rejection", "can trigger overbuilding", "under committed prices"], ORANGE_BG, ORANGE),
         (["Penalizing only failed", "requests keeps capacity", "near the efficient level"], BLUE_BG, BLUE)]
    for k, (t, fill, st) in enumerate(f):
        s.append(box(1185, 140 + k*125, 375, 108, t, fill=fill, stroke=st, size=18))
    s.append(T(40, 752, "Policy: pair switching remedies with capacity, make repricing easy, and design router rules", 21, "700"))
    s.append(T(40, 782, "that penalize failed requests rather than rejections that another host absorbs.", 21, "700"))
    s.append('</svg>')
    return "\n".join(s)

open("Figure_1.svg", "w").write(fig1())
open("Graphical_abstract.svg", "w").write(graphical_abstract())
print("ok")
