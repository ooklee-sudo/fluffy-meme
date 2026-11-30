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
    W, H = 1600, 800
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS,
         f'<rect width="{W}" height="{H}" fill="white"/>']
    s.append(f'<text x="40" y="60" font-family="{FONT}" font-size="30" font-weight="700" fill="{INK}">Price commitment, rejection costs, and capacity in AI inference markets</text>')
    # left: market sketch
    s.append(f'<text x="40" y="120" font-family="{FONT}" font-size="22" font-weight="700" fill="{MUTED}">The market</text>')
    s.append(box(40, 150, 220, 90, ["Developers"], size=21))
    s.append(box(330, 150, 220, 90, ["Router"], size=21))
    s.append(box(620, 120, 230, 70, ["Host A"], size=21))
    s.append(box(620, 220, 230, 70, ["Host B"], size=21))
    s.append(arrow(260, 195, 324, 195)); s.append(arrow(550, 185, 614, 160)); s.append(arrow(550, 205, 614, 250))
    s.append(f'<text x="40" y="335" font-family="{FONT}" font-size="19" fill="{INK}">Hosts serve the same open-weight model, post per-token prices,</text>')
    s.append(f'<text x="40" y="362" font-family="{FONT}" font-size="19" fill="{INK}">and add capacity with a lag. If A is full, the router retries at B.</text>')
    s.append(f'<text x="40" y="420" font-family="{FONT}" font-size="22" font-weight="700" fill="{MUTED}">The model</text>')
    for i, t in enumerate(["Dynamic duopoly: prices, lumpy capacity, demand regimes",
                           "Simultaneous vs committed (alternating) pricing",
                           "Two router rules for rejected requests"]):
        s.append(f'<text x="40" y="{460 + i*32}" font-family="{FONT}" font-size="19" fill="{INK}">• {t}</text>')
    # right: findings
    s.append(f'<text x="920" y="120" font-family="{FONT}" font-size="22" font-weight="700" fill="{MUTED}">Findings</text>')
    f = [(["Switching does not lower prices", "when total capacity is short of demand"], GREY_BG, LINE),
         (["Price competition does not cause", "underinvestment in capacity"], GREY_BG, LINE),
         (["If routers penalize every rejection,", "committed prices trigger overbuilding"], ORANGE_BG, ORANGE),
         (["If only failed requests are penalized,", "capacity is efficient; commitment raises prices"], BLUE_BG, BLUE)]
    for i, (t, fill, st) in enumerate(f):
        s.append(box(920, 145 + i*125, 640, 105, t, fill=fill, stroke=st, size=21))
    s.append(f'<text x="40" y="700" font-family="{FONT}" font-size="22" font-weight="700" fill="{INK}">Policy: pair switching remedies with capacity, make repricing easy,</text>')
    s.append(f'<text x="40" y="735" font-family="{FONT}" font-size="22" font-weight="700" fill="{INK}">and design router rules that penalize failures, not absorbed rejections.</text>')
    s.append('</svg>')
    return "\n".join(s)

open("Figure_1.svg", "w").write(fig1())
open("Graphical_abstract.svg", "w").write(graphical_abstract())
print("ok")
