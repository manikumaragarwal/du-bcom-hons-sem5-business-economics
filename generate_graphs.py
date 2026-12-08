#!/usr/bin/env python3
"""Generate crisp, textbook-grade SVG graphs for DU B.Com (Hons.) Sem 5 Business Economics (Paper 7356)."""

import os

OUT_DIR = "/Users/manishagarwal/Downloads/du-business-economics-sem5/graphs"
os.makedirs(OUT_DIR, exist_ok=True)

PALETTE = {
    "bg": "#ffffff",
    "axis": "#1e293b",
    "grid": "#e2e8f0",
    "text": "#0f172a",
    "muted": "#64748b",
    "indigo": "#4f46e5",
    "emerald": "#059669",
    "rose": "#e11d48",
    "amber": "#d97706",
    "cyan": "#0284c7",
    "purple": "#7c3aed",
}


def svg_header(w=640, h=420, title=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #ffffff;">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{PALETTE['axis']}"/>
    </marker>
    <marker id="arrow-indigo" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{PALETTE['indigo']}"/>
    </marker>
    <marker id="arrow-rose" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{PALETTE['rose']}"/>
    </marker>
    <marker id="arrow-emerald" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{PALETTE['emerald']}"/>
    </marker>
  </defs>
  <rect width="{w}" height="{h}" fill="#ffffff" rx="10"/>
  <text x="{w/2}" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="{PALETTE['text']}">{title}</text>
'''


def axes(ox, oy, x_end, y_end, xlabel, ylabel, origin_label="O"):
    return f'''
  <!-- Axes -->
  <line x1="{ox}" y1="{oy}" x2="{x_end}" y2="{oy}" stroke="{PALETTE['axis']}" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{y_end}" stroke="{PALETTE['axis']}" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="{ox - 12}" y="{oy + 16}" font-size="12" font-weight="600" fill="{PALETTE['muted']}">{origin_label}</text>
  <text x="{x_end - 4}" y="{oy + 28}" text-anchor="end" font-size="12.5" font-weight="600" fill="{PALETTE['text']}">{xlabel}</text>
  <text x="{ox - 12}" y="{y_end + 12}" text-anchor="end" font-size="12.5" font-weight="600" fill="{PALETTE['text']}">{ylabel}</text>
'''


def dashed(x1, y1, x2, y2, color="#94a3b8"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.5" stroke-dasharray="5,4"/>\n'


def dot(x, y, color=PALETTE["indigo"], r=5, label="", dx=8, dy=-8):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>\n'
    if label:
        s += f'<text x="{x + dx}" y="{y + dy}" font-size="12" font-weight="700" fill="{PALETTE["text"]}">{label}</text>\n'
    return s


def save(name, content):
    path = os.path.join(OUT_DIR, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content + "</svg>\n")
    print("Generated:", name)


# 1. Q1(b): Arc Elasticity & Total Revenue
def g_q1b():
    s = svg_header(660, 420, "Q1(b): Elastic Demand (|Ed| = 1.96) & Total Revenue Gain")
    ox, oy = 80, 350
    s += axes(ox, oy, 590, 55, "Quantity of Shirts (Q)", "Price (₹)")
    # Grid lines
    for y, lbl in [(350, "0"), (280, "250"), (210, "500"), (140, "700"), (112, "800"), (70, "1000")]:
        if lbl != "0":
            s += f'<line x1="{ox}" y1="{y}" x2="560" y2="{y}" stroke="{PALETTE["grid"]}" stroke-width="1"/>'
        s += f'<text x="{ox-10}" y="{y+4}" text-anchor="end" font-size="11" fill="{PALETTE["muted"]}">{lbl}</text>'
    for x, lbl in [(250, "1000"), (301, "1300"), (470, "2000")]:
        s += f'<line x1="{x}" y1="{oy}" x2="{x}" y2="70" stroke="{PALETTE["grid"]}" stroke-width="1"/>'
        s += f'<text x="{x}" y="{oy+16}" text-anchor="middle" font-size="11" fill="{PALETTE["muted"]}">{lbl}</text>'
    # Shaded TR1 and TR2 comparison
    s += f'<rect x="{ox}" y="112" width="170" height="238" fill="{PALETTE["indigo"]}" fill-opacity="0.08"/>'
    s += f'<rect x="{ox}" y="140" width="221" height="210" fill="{PALETTE["emerald"]}" fill-opacity="0.10"/>'
    # Demand curve passing through (250, 112) and (301, 140)? Wait: let's scale Q nicely: 1000->230, 1300->340 (so 100 shirts = 36.6px)
    # Re-do X positions for clear visual separation
    s = svg_header(660, 420, "Q1(b): Elastic Demand (|Ed| = 1.96) & Total Revenue Gain")
    s += axes(ox, oy, 590, 55, "Quantity of Shirts (Q)", "Price (₹)")
    # Y: 800 -> 110, 700 -> 165 (price drop clearly visible), 0 -> 350
    for y, lbl in [(110, "₹800"), (165, "₹700")]:
        s += f'<text x="{ox-10}" y="{y+4}" text-anchor="end" font-size="11.5" font-weight="600" fill="{PALETTE["text"]}">{lbl}</text>'
    # X: Q1=1000 -> 240, Q2=1300 -> 370
    s += f'<text x="240" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="600" fill="{PALETTE["text"]}">1,000</text>'
    s += f'<text x="370" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="600" fill="{PALETTE["text"]}">1,300</text>'
    s += f'<rect x="{ox}" y="110" width="160" height="240" fill="{PALETTE["indigo"]}" fill-opacity="0.09"/>'
    s += f'<rect x="{ox}" y="165" width="290" height="185" fill="{PALETTE["emerald"]}" fill-opacity="0.12"/>'
    # Demand line through (240,110) and (370,165): slope = 55/130 = 0.423
    s += f'<line x1="140" y1="68" x2="510" y2="224" stroke="{PALETTE["indigo"]}" stroke-width="3"/>'
    s += f'<text x="515" y="228" font-size="13" font-weight="700" fill="{PALETTE["indigo"]}">D</text>'
    s += dashed(ox, 110, 240, 110) + dashed(240, 110, 240, oy)
    s += dashed(ox, 165, 370, 165) + dashed(370, 165, 370, oy)
    s += dot(240, 110, PALETTE["indigo"], 6, "A (1000, ₹800)", 10, -8)
    s += dot(370, 165, PALETTE["emerald"], 6, "B (1300, ₹700)", 10, -8)
    # Info box
    s += f'''<rect x="395" y="65" width="240" height="86" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="410" y="87" font-size="12" font-weight="700" fill="{PALETTE['text']}">Total Revenue Comparison</text>
    <text x="410" y="107" font-size="11.5" fill="{PALETTE['indigo']}">• Before (A): ₹800 × 1,000 = ₹8,00,000</text>
    <text x="410" y="125" font-size="11.5" fill="{PALETTE['emerald']}">• After (B): ₹700 × 1,300 = ₹9,10,000</text>
    <text x="410" y="142" font-size="11.5" font-weight="700" fill="{PALETTE['emerald']}">• Net Gain: +₹1,10,000 (Elastic)</text>'''
    save("q1b_arc_elasticity.svg", s)


# 2. Q1(c): Paradox of Plenty
def g_q1c():
    s = svg_header(640, 420, "Q1(c): Paradox of Plenty (Bumper Crop + Inelastic Demand)")
    ox, oy = 80, 350
    s += axes(ox, oy, 580, 55, "Agricultural Output (Q)", "Price (P)")
    # Steep inelastic demand curve: (190, 80) to (310, 320) -> slope = 240/120 = 2
    # S1: (130, 280) to (340, 90) -> intersects D around (215, 130)
    # Let's compute exact intersection:
    # D: y = 80 + 2.2*(x - 190) -> at x=210, y=124; at x=265, y=245
    s += f'<rect x="{ox}" y="124" width="130" height="226" fill="{PALETTE["indigo"]}" fill-opacity="0.10"/>'
    s += f'<rect x="{ox}" y="245" width="185" height="105" fill="{PALETTE["rose"]}" fill-opacity="0.12"/>'
    s += f'<line x1="175" y1="65" x2="305" y2="333" stroke="{PALETTE["indigo"]}" stroke-width="3"/>'
    s += f'<text x="310" y="335" font-size="13" font-weight="700" fill="{PALETTE["indigo"]}">D (Inelastic)</text>'
    # S1 through (210, 124)
    s += f'<line x1="120" y1="224" x2="310" y2="70" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
    s += f'<text x="315" y="75" font-size="13" font-weight="700" fill="{PALETTE["emerald"]}">S₁</text>'
    # S2 through (265, 245) parallel to S1
    s += f'<line x1="185" y1="320" x2="420" y2="120" stroke="{PALETTE["rose"]}" stroke-width="2.5"/>'
    s += f'<text x="425" y="125" font-size="13" font-weight="700" fill="{PALETTE["rose"]}">S₂ (Bumper Harvest)</text>'
    # Shift arrow
    s += f'<line x1="315" y1="125" x2="365" y2="155" stroke="{PALETTE["rose"]}" stroke-width="2" marker-end="url(#arrow-rose)"/>'
    s += dashed(ox, 124, 210, 124) + dashed(210, 124, 210, oy)
    s += dashed(ox, 245, 265, 245) + dashed(265, 245, 265, oy)
    s += f'<text x="{ox-10}" y="128" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">P₁</text>'
    s += f'<text x="{ox-10}" y="249" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">P₂</text>'
    s += f'<text x="210" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">Q₁</text>'
    s += f'<text x="265" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">Q₂</text>'
    s += dot(210, 124, PALETTE["indigo"], 5.5, "E₁", 8, -6)
    s += dot(265, 245, PALETTE["rose"], 5.5, "E₂", 10, 4)
    s += f'''<rect x="385" y="210" width="230" height="82" rx="8" fill="#fff1f2" stroke="#fecdd3"/>
    <text x="398" y="232" font-size="12" font-weight="700" fill="{PALETTE['rose']}">Paradox Result:</text>
    <text x="398" y="251" font-size="11.5" fill="{PALETTE['text']}">• Output rises slightly (Q₁ → Q₂)</text>
    <text x="398" y="268" font-size="11.5" fill="{PALETTE['text']}">• Price crashes sharply (P₁ → P₂)</text>
    <text x="398" y="285" font-size="11.5" font-weight="700" fill="{PALETTE['rose']}">• Farmer Revenue (P×Q) falls!</text>'''
    save("q1c_paradox_of_plenty.svg", s)


# 3. Q1(d): Elasticity of Supply
def g_q1d():
    s = svg_header(640, 420, "Q1(d): Elastic vs. Inelastic Supply (Production Responsiveness)")
    ox, oy = 80, 350
    s += axes(ox, oy, 580, 55, "Quantity Supplied (Q)", "Price (P)")
    # Elastic supply (flatter, starts on Y axis)
    s += f'<line x1="{ox}" y1="260" x2="520" y2="110" stroke="{PALETTE["emerald"]}" stroke-width="3"/>'
    s += f'<text x="525" y="114" font-size="12.5" font-weight="700" fill="{PALETTE["emerald"]}">S_E (Es &gt; 1, Elastic)</text>'
    # Inelastic supply (steeper, starts on X axis)
    s += f'<line x1="190" y1="{oy}" x2="340" y2="75" stroke="{PALETTE["rose"]}" stroke-width="3"/>'
    s += f'<text x="345" y="80" font-size="12.5" font-weight="700" fill="{PALETTE["rose"]}">S_I (Es &lt; 1, Inelastic)</text>'
    # Price lines P1 and P2
    s += dashed(ox, 220, 480, 220) + dashed(ox, 150, 480, 150)
    s += f'<text x="{ox-10}" y="224" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["text"]}">P₁</text>'
    s += f'<text x="{ox-10}" y="154" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["text"]}">P₂</text>'
    s += f'<line x1="55" y1="215" x2="55" y2="155" stroke="{PALETTE["indigo"]}" stroke-width="2" marker-end="url(#arrow-indigo)"/>'
    s += f'''<rect x="370" y="250" width="245" height="75" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="383" y="271" font-size="11.5" font-weight="700" fill="{PALETTE['text']}">Managerial Takeaway:</text>
    <text x="383" y="290" font-size="11" fill="{PALETTE['emerald']}">• Elastic (S_E): Big output boost when P rises</text>
    <text x="383" y="308" font-size="11" fill="{PALETTE['rose']}">• Inelastic (S_I): Capacity bottlenecks limit Q</text>'''
    save("q1d_supply_elasticity.svg", s)


# 4. Q2(a): Consumer Equilibrium (Indifference Curve + Budget Line)
def g_q2a():
    s = svg_header(640, 420, "Q2(a): Consumer's Equilibrium (MRS_XY = Px / Py)")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Good X (Units)", "Good Y (Units)")
    # Budget line AB: (80, 95) to (460, 350) -> midpoint E=(270, 222.5)
    s += f'<line x1="{ox}" y1="95" x2="460" y2="{oy}" stroke="{PALETTE["text"]}" stroke-width="2.5"/>'
    s += f'<text x="{ox-14}" y="98" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">A</text>'
    s += f'<text x="462" y="{oy+16}" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">B</text>'
    # IC1 (lower)
    s += f'<path d="M 140 120 Q 200 280 410 315" fill="none" stroke="{PALETTE["muted"]}" stroke-width="2" stroke-dasharray="6,3"/>'
    s += f'<text x="415" y="318" font-size="12" font-weight="700" fill="{PALETTE["muted"]}">IC₁</text>'
    # IC2 (tangent at E=(270, 222.5))
    s += f'<path d="M 155 85 Q 230 230 465 280" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="3"/>'
    # Wait: let's make sure quadratic bezier passes cleanly tangent to line (80,95)-(460,350) at (270,222)
    # Line slope = (350-95)/(460-80) = 255/380 = 0.671.
    # For Q(t) = (1-t)^2 P0 + 2t(1-t) P1 + t^2 P2, at t=0.5: point = 0.25 P0 + 0.5 P1 + 0.25 P2, tangent = 0.5(P2-P0).
    # Let P0=(150, 80), P2=(450, 281.3) -> P2-P0 = (300, 201.3) -> slope = 0.671!
    # At t=0.5, point = (270, 222.5) => 0.5 P1 = (270, 222.5) - 0.25*(600, 361.3) = (120, 132.2) => P1 = (240, 264.4)
    s = svg_header(640, 420, "Q2(a): Consumer's Equilibrium (MRS_XY = Px / Py)")
    s += axes(ox, oy, 570, 55, "Good X (Units)", "Good Y (Units)")
    s += f'<line x1="{ox}" y1="95" x2="460" y2="{oy}" stroke="{PALETTE["text"]}" stroke-width="2.5"/>'
    s += f'<text x="{ox-16}" y="98" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">A</text>'
    s += f'<text x="462" y="{oy+18}" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">B</text>'
    s += f'<path d="M 135 125 Q 200 285 400 320" fill="none" stroke="{PALETTE["muted"]}" stroke-width="2"/>'
    s += f'<text x="406" y="324" font-size="12" font-weight="700" fill="{PALETTE["muted"]}">IC₁</text>'
    s += f'<path d="M 150 80 Q 240 264 450 281" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="3"/>'
    s += f'<text x="456" y="285" font-size="12.5" font-weight="700" fill="{PALETTE["indigo"]}">IC₂ (Optimal)</text>'
    s += f'<path d="M 215 65 Q 305 210 510 230" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2" stroke-dasharray="6,4"/>'
    s += f'<text x="515" y="234" font-size="12" font-weight="700" fill="{PALETTE["emerald"]}">IC₃ (Unattainable)</text>'
    s += dashed(ox, 222, 270, 222) + dashed(270, 222, 270, oy)
    s += f'<text x="{ox-12}" y="226" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">Y*</text>'
    s += f'<text x="270" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">X*</text>'
    s += dot(270, 222, PALETTE["indigo"], 6, "E (Equilibrium)", 10, -10)
    s += dot(166, 153, PALETTE["rose"], 4, "R", -16, 4)
    s += dot(355, 279, PALETTE["rose"], 4, "S", 8, -4)
    save("q2a_consumer_equilibrium.svg", s)


# 5. Q2(b): Non-Convex Indifference Curves (3 panels)
def g_q2b():
    s = svg_header(760, 320, "Q2(b): Exceptions to Convex Indifference Curves")
    panels = [
        (40, "1. Perfect Substitutes", "Straight Line (Constant MRS)", "subst"),
        (285, "2. Perfect Complements", "L-Shaped (Fixed Ratio)", "comp"),
        (530, "3. Concave IC", "Increasing MRS (Corner Soln)", "conc"),
    ]
    for px, t1, t2, kind in panels:
        ox, oy = px + 30, 260
        s += f'<text x="{px+105}" y="62" text-anchor="middle" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">{t1}</text>'
        s += f'<text x="{px+105}" y="78" text-anchor="middle" font-size="11" fill="{PALETTE["muted"]}">{t2}</text>'
        s += f'<line x1="{ox}" y1="{oy}" x2="{px+195}" y2="{oy}" stroke="{PALETTE["axis"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
        s += f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="95" stroke="{PALETTE["axis"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
        s += f'<text x="{px+195}" y="{oy+16}" text-anchor="end" font-size="11" fill="{PALETTE["muted"]}">Good X</text>'
        s += f'<text x="{ox-6}" y="102" text-anchor="end" font-size="11" fill="{PALETTE["muted"]}">Y</text>'
        if kind == "subst":
            s += f'<line x1="{ox+20}" y1="185" x2="{ox+95}" y2="{oy}" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
            s += f'<line x1="{ox+20}" y1="130" x2="{ox+150}" y2="{oy}" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
            s += f'<text x="{ox+85}" y="160" font-size="11" font-weight="700" fill="{PALETTE["emerald"]}">IC₂</text>'
            s += f'<text x="{ox+48}" y="205" font-size="11" font-weight="700" fill="{PALETTE["indigo"]}">IC₁</text>'
        elif kind == "comp":
            s += f'<polyline points="{ox+35},120 {ox+35},220 {ox+145},220" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
            s += f'<polyline points="{ox+75},105 {ox+75},180 {ox+155},180" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
            s += f'<line x1="{ox}" y1="{oy}" x2="{ox+130}" y2="125" stroke="{PALETTE["grid"]}" stroke-width="1.5" stroke-dasharray="4,3"/>'
            s += f'<text x="{ox+115}" y="172" font-size="11" font-weight="700" fill="{PALETTE["emerald"]}">IC₂</text>'
            s += f'<text x="{ox+115}" y="212" font-size="11" font-weight="700" fill="{PALETTE["indigo"]}">IC₁</text>'
        else:
            s += f'<path d="M {ox+25} 150 Q {ox+100} 155 {ox+110} {oy}" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
            s += f'<path d="M {ox+25} 110 Q {ox+135} 120 {ox+150} {oy}" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.5"/>'
            s += f'<text x="{ox+122}" y="135" font-size="11" font-weight="700" fill="{PALETTE["rose"]}">IC₂</text>'
            s += f'<text x="{ox+75}" y="180" font-size="11" font-weight="700" fill="{PALETTE["indigo"]}">IC₁</text>'
    save("q2b_non_convex_ics.svg", s)


# 6. Q2(c): Numerical Budget Line Rotation
def g_q2c():
    s = svg_header(640, 420, "Q2(c): Budget Line Shift When Px Falls from ₹60 to ₹30 (M = ₹1800)")
    ox, oy = 80, 350
    s += axes(ox, oy, 590, 55, "Good X (Units)", "Good Y (Units)")
    # Scale: X: 0..60 -> 80..500 (7px per unit), Y: 0..20 -> 350..130 (11px per unit)
    # Initial: (0,20)->(80,130) to (30,0)->(290,350)
    # New: (0,20)->(80,130) to (60,0)->(500,350)
    s += f'<polygon points="80,130 290,350 500,350" fill="{PALETTE["emerald"]}" fill-opacity="0.12"/>'
    s += f'<line x1="80" y1="130" x2="290" y2="350" stroke="{PALETTE["indigo"]}" stroke-width="3"/>'
    s += f'<line x1="80" y1="130" x2="500" y2="350" stroke="{PALETTE["emerald"]}" stroke-width="3"/>'
    s += f'<line x1="295" y1="325" x2="425" y2="325" stroke="{PALETTE["emerald"]}" stroke-width="2" marker-end="url(#arrow-emerald)"/>'
    s += f'<text x="{ox-10}" y="134" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["text"]}">20</text>'
    s += f'<text x="290" y="{oy+18}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">30</text>'
    s += f'<text x="500" y="{oy+18}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["emerald"]}">60</text>'
    s += dot(80, 130, PALETTE["text"], 5, "A (0, 20)", 10, -4)
    s += dot(290, 350, PALETTE["indigo"], 5, "B₁ (30, 0)", -10, -12)
    s += dot(500, 350, PALETTE["emerald"], 5, "B₂ (60, 0)", 6, -12)
    s += f'''<rect x="330" y="70" width="275" height="90" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
    <text x="345" y="92" font-size="12" font-weight="700" fill="{PALETTE['text']}">Budget Line Equations</text>
    <text x="345" y="112" font-size="11.5" fill="{PALETTE['indigo']}">• Initial (AB₁): 60X + 90Y = 1800 (Slope = -2/3)</text>
    <text x="345" y="130" font-size="11.5" fill="{PALETTE['emerald']}">• New (AB₂): 30X + 90Y = 1800 (Slope = -1/3)</text>
    <text x="345" y="148" font-size="11.5" font-weight="600" fill="{PALETTE['emerald']}">• Shaded area = Gain in Real Income</text>'''
    save("q2c_budget_line.svg", s)


# 7. Q2(d): Hicksian Price Effect Decomposition (Normal Good)
def g_q2d():
    s = svg_header(660, 440, "Q2(d): Price Effect = Substitution Effect + Income Effect (Normal Good)")
    ox, oy = 80, 360
    s += axes(ox, oy, 600, 50, "Good X (Normal Good)", "Good Y")
    # AB1: (80, 90) to (300, 360)
    # AB2: (80, 90) to (540, 360)
    # Compensated A'B' parallel to AB2: slope = 270/460 = 0.587 -> say (80, 140) to (455, 360)
    s += f'<line x1="80" y1="90" x2="300" y2="360" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
    s += f'<line x1="80" y1="90" x2="540" y2="360" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
    s += f'<line x1="80" y1="145" x2="446" y2="360" stroke="{PALETTE["amber"]}" stroke-width="2" stroke-dasharray="6,4"/>'
    # IC1 tangent to AB1 at E1=(178, 210) and tangent to A'B' at E2=(260, 250)
    s += f'<path d="M 125 110 Q 195 245 350 285" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
    s += f'<text x="355" y="289" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">IC₁</text>'
    # IC2 tangent to AB2 at E3=(350, 248)
    s += f'<path d="M 210 95 Q 315 245 505 290" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
    s += f'<text x="510" y="294" font-size="12" font-weight="700" fill="{PALETTE["emerald"]}">IC₂</text>'
    # Projections
    s += dashed(178, 210, 178, oy) + dashed(260, 250, 260, oy) + dashed(350, 248, 350, oy)
    s += dot(178, 210, PALETTE["indigo"], 5, "E₁", -18, -6)
    s += dot(260, 250, PALETTE["amber"], 5, "E₂", 4, 14)
    s += dot(350, 248, PALETTE["emerald"], 5, "E₃", 8, -8)
    s += f'<text x="178" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["indigo"]}">X₁</text>'
    s += f'<text x="260" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["amber"]}">X₂</text>'
    s += f'<text x="350" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">X₃</text>'
    # Effect brackets
    s += f'<line x1="180" y1="{oy+32}" x2="258" y2="{oy+32}" stroke="{PALETTE["amber"]}" stroke-width="2" marker-end="url(#arrow)"/>'
    s += f'<text x="219" y="{oy+48}" text-anchor="middle" font-size="11" font-weight="700" fill="{PALETTE["amber"]}">SE (+)</text>'
    s += f'<line x1="262" y1="{oy+32}" x2="348" y2="{oy+32}" stroke="{PALETTE["emerald"]}" stroke-width="2" marker-end="url(#arrow)"/>'
    s += f'<text x="305" y="{oy+48}" text-anchor="middle" font-size="11" font-weight="700" fill="{PALETTE["emerald"]}">IE (+)</text>'
    s += f'<line x1="180" y1="{oy+62}" x2="348" y2="{oy+62}" stroke="{PALETTE["indigo"]}" stroke-width="2" marker-end="url(#arrow-indigo)"/>'
    s += f'<text x="264" y="{oy+76}" text-anchor="middle" font-size="11" font-weight="700" fill="{PALETTE["indigo"]}">Total Price Effect (PE = SE + IE)</text>'
    save("q2d_income_substitution_effect.svg", s)


# 8. Q3(a): Isoquant & Isocost (Producer's Equilibrium)
def g_q3a():
    s = svg_header(640, 420, "Q3(a): Least-Cost Input Combination (MRTS_LK = w / r)")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Labour (L)", "Capital (K)")
    s += f'<line x1="{ox}" y1="95" x2="460" y2="{oy}" stroke="{PALETTE["text"]}" stroke-width="2.5"/>'
    s += f'<text x="{ox-16}" y="98" font-size="12" font-weight="700" fill="{PALETTE["text"]}">C/r</text>'
    s += f'<text x="462" y="{oy+18}" font-size="12" font-weight="700" fill="{PALETTE["text"]}">C/w</text>'
    s += f'<path d="M 135 125 Q 200 285 400 320" fill="none" stroke="{PALETTE["muted"]}" stroke-width="2"/>'
    s += f'<text x="406" y="324" font-size="11.5" font-weight="700" fill="{PALETTE["muted"]}">IQ₁ (100 units)</text>'
    s += f'<path d="M 150 80 Q 240 264 450 281" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="3"/>'
    s += f'<text x="456" y="285" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">IQ₂ (200 units)</text>'
    s += f'<path d="M 215 65 Q 305 210 510 230" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2" stroke-dasharray="6,4"/>'
    s += f'<text x="515" y="234" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">IQ₃ (300 units)</text>'
    s += dashed(ox, 222, 270, 222) + dashed(270, 222, 270, oy)
    s += f'<text x="{ox-12}" y="226" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">K*</text>'
    s += f'<text x="270" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">L*</text>'
    s += dot(270, 222, PALETTE["indigo"], 6, "E (Optimal Mix)", 10, -10)
    save("q3a_isoquant_isocost.svg", s)


# 9. Q3(b): Why LMC is NOT an Envelope Curve
def g_q3b():
    s = svg_header(660, 420, "Q3(b): LAC is an Envelope Curve, But LMC Cuts Through SMCs")
    ox, oy = 80, 350
    s += axes(ox, oy, 590, 55, "Output (Q)", "Cost (₹)")
    # LAC U-shape
    s += f'<path d="M 115 170 Q 330 330 545 160" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="3.2"/>'
    s += f'<text x="550" y="164" font-size="13" font-weight="700" fill="{PALETTE["indigo"]}">LAC (Envelope)</text>'
    # SAC1, SAC2, SAC3 tangent to LAC
    s += f'<path d="M 110 120 Q 175 265 245 180" fill="none" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
    s += f'<text x="115" y="112" font-size="11" font-weight="700" fill="{PALETTE["cyan"]}">SAC₁</text>'
    s += f'<path d="M 245 180 Q 330 325 415 180" fill="none" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
    s += f'<text x="330" y="218" font-size="11" font-weight="700" fill="{PALETTE["cyan"]}">SAC₂</text>'
    s += f'<path d="M 410 155 Q 485 260 555 120" fill="none" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
    s += f'<text x="545" y="112" font-size="11" font-weight="700" fill="{PALETTE["cyan"]}">SAC₃</text>'
    # SMC1, SMC2, SMC3 (steeper U/J shapes)
    s += f'<path d="M 135 235 Q 175 235 215 95" fill="none" stroke="{PALETTE["amber"]}" stroke-width="1.8" stroke-dasharray="5,3"/>'
    s += f'<text x="216" y="92" font-size="11" font-weight="700" fill="{PALETTE["amber"]}">SMC₁</text>'
    s += f'<path d="M 275 280 Q 330 280 390 100" fill="none" stroke="{PALETTE["amber"]}" stroke-width="1.8" stroke-dasharray="5,3"/>'
    s += f'<text x="392" y="98" font-size="11" font-weight="700" fill="{PALETTE["amber"]}">SMC₂</text>'
    # LMC passing through intersections at Q1 (160, 212), Q2 (330, 250), Q3 (495, 196)
    s += f'<path d="M 115 240 Q 250 230 330 250 T 520 90" fill="none" stroke="{PALETTE["rose"]}" stroke-width="3"/>'
    s += f'<text x="524" y="88" font-size="13" font-weight="700" fill="{PALETTE["rose"]}">LMC (Not Envelope)</text>'
    s += dot(160, 212, PALETTE["rose"], 4.5, "A", -14, -8)
    s += dot(330, 250, PALETTE["rose"], 5, "M (Min LAC)", 8, 16)
    save("q3b_lac_lmc.svg", s)


# 10. Q3(c): Ridge Lines & Economic Region of Production
def g_q3c():
    s = svg_header(640, 420, "Q3(c): Ridge Lines & Economic Region of Rational Production")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Labour (L)", "Capital (K)")
    # Shaded rational region between OR1 and OR2
    s += f'<polygon points="{ox},{oy} 260,80 490,265" fill="{PALETTE["emerald"]}" fill-opacity="0.12"/>'
    # Upper Ridge Line OR1 (MP_K = 0)
    s += f'<path d="M {ox} {oy} Q 170 210 260 80" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.5"/>'
    s += f'<text x="265" y="78" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">OR₁ (Upper Ridge: MP_K = 0)</text>'
    # Lower Ridge Line OR2 (MP_L = 0)
    s += f'<path d="M {ox} {oy} Q 290 315 490 265" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.5"/>'
    s += f'<text x="455" y="255" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">OR₂ (Lower Ridge: MP_L = 0)</text>'
    # Isoquants bending back outside ridge lines
    s += f'<path d="M 195 150 C 145 215, 210 295, 315 295" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="2.2"/>'
    s += f'<path d="M 245 105 C 180 205, 275 280, 420 278" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="2.2"/>'
    s += f'<text x="285" y="210" font-size="12" font-weight="700" fill="{PALETTE["emerald"]}">Economic Region</text>'
    s += f'<text x="285" y="226" font-size="11" font-weight="600" fill="{PALETTE["emerald"]}">(MP_L &gt; 0, MP_K &gt; 0)</text>'
    save("q3c_ridge_lines.svg", s)


# 11. Q3(d): Numerical Cost Curves (MC, AC, AFC)
def g_q3d():
    s = svg_header(640, 420, "Q3(d): Plotted MC, AC & AFC Curves (MC = AC = ₹70 at Q = 5)")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Output (Units)", "Cost (₹)")
    # X: 1..5 -> 165, 250, 335, 420, 505 (85px per unit)
    # Y: 0..160 -> 350..80 (1.6875 px per rupee)
    def py(v): return round(350 - v * 1.65, 1)
    def px(q): return 80 + q * 85
    for val in [20, 40, 70, 100, 150]:
        y = py(val)
        s += f'<line x1="{ox}" y1="{y}" x2="530" y2="{y}" stroke="{PALETTE["grid"]}" stroke-width="1"/>'
        s += f'<text x="{ox-10}" y="{y+4}" text-anchor="end" font-size="11" fill="{PALETTE["muted"]}">₹{val}</text>'
    for q in [1, 2, 3, 4, 5]:
        x = px(q)
        s += f'<text x="{x}" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="600" fill="{PALETTE["text"]}">{q}</text>'
    # Data:
    ac_pts = [(1, 150), (2, 95), (3, 76.67), (4, 70), (5, 70)]
    mc_pts = [(1, 50), (2, 40), (3, 40), (4, 50), (5, 70)]
    afc_pts = [(1, 100), (2, 50), (3, 33.33), (4, 25), (5, 20)]
    for pts, col, name, ly in [(ac_pts, PALETTE["indigo"], "AC", -12), (mc_pts, PALETTE["rose"], "MC", 16), (afc_pts, PALETTE["emerald"], "AFC", 4)]:
        pstr = " ".join(f"{px(q)},{py(v)}" for q, v in pts)
        s += f'<polyline points="{pstr}" fill="none" stroke="{col}" stroke-width="2.8"/>'
        for q, v in pts:
            s += dot(px(q), py(v), col, 4)
        lx, lvy = px(5) + 10, py(pts[-1][1]) + ly
        s += f'<text x="{lx}" y="{lvy}" font-size="12" font-weight="700" fill="{col}">{name}</text>'
    # Highlight MC=AC at (5, 70)
    s += dashed(px(5), py(70), px(5), oy, PALETTE["rose"])
    s += dot(px(5), py(70), PALETTE["amber"], 6.5, "MC = AC = ₹70 (Q=5)", -145, -12)
    save("q3d_cost_curves.svg", s)


# 12. Q4(a): Long-Run Supply Curve of Decreasing Cost Industry
def g_q4a():
    s = svg_header(740, 410, "Q4(a): Decreasing Cost Industry — Downward-Sloping LRS Curve")
    # Left: Firm | Right: Industry
    # Left axes
    ox1, oy = 65, 340
    s += f'<text x="190" y="55" text-anchor="middle" font-size="13" font-weight="700" fill="{PALETTE["text"]}">Representative Firm</text>'
    s += axes(ox1, oy, 335, 75, "Output", "Cost / Price")
    # LAC1 (higher) and LAC2 (lower due to external economies)
    s += f'<path d="M 105 140 Q 190 250 275 140" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
    s += f'<text x="278" y="140" font-size="11.5" font-weight="700" fill="{PALETTE["indigo"]}">LAC₁</text>'
    s += f'<path d="M 120 195 Q 205 305 290 195" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
    s += f'<text x="293" y="195" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">LAC₂</text>'
    # Price lines across both panels! P1=195, P2=135, P3=250
    s += f'<line x1="{ox1}" y1="195" x2="670" y2="195" stroke="{PALETTE["indigo"]}" stroke-width="1.5" stroke-dasharray="5,4"/>'
    s += f'<line x1="{ox1}" y1="250" x2="670" y2="250" stroke="{PALETTE["emerald"]}" stroke-width="1.5" stroke-dasharray="5,4"/>'
    s += f'<text x="{ox1-8}" y="199" text-anchor="end" font-size="11.5" font-weight="700" fill="{PALETTE["indigo"]}">P₁</text>'
    s += f'<text x="{ox1-8}" y="254" text-anchor="end" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">P₃</text>'

    # Right: Industry
    ox2 = 400
    s += f'<text x="545" y="55" text-anchor="middle" font-size="13" font-weight="700" fill="{PALETTE["text"]}">Industry</text>'
    s += axes(ox2, oy, 695, 75, "Industry Output (Q)", "Price")
    # D1 and D2
    s += f'<line x1="435" y1="120" x2="565" y2="290" stroke="{PALETTE["muted"]}" stroke-width="2"/>'
    s += f'<text x="568" y="294" font-size="11.5" font-weight="700" fill="{PALETTE["muted"]}">D₁</text>'
    s += f'<line x1="500" y1="100" x2="645" y2="290" stroke="{PALETTE["text"]}" stroke-width="2.2"/>'
    s += f'<text x="648" y="294" font-size="11.5" font-weight="700" fill="{PALETTE["text"]}">D₂</text>'
    # S1 through (492, 195), S2 through (614, 250)
    s += f'<line x1="430" y1="270" x2="555" y2="120" stroke="{PALETTE["indigo"]}" stroke-width="2"/>'
    s += f'<text x="558" y="122" font-size="11.5" font-weight="700" fill="{PALETTE["indigo"]}">S₁</text>'
    s += f'<line x1="540" y1="320" x2="665" y2="170" stroke="{PALETTE["emerald"]}" stroke-width="2"/>'
    s += f'<text x="668" y="172" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">S₂</text>'
    # LRS connecting E1=(492, 195) and E3=(614, 250)
    s += f'<line x1="455" y1="178" x2="655" y2="268" stroke="{PALETTE["rose"]}" stroke-width="3.2"/>'
    s += f'<text x="658" y="272" font-size="12.5" font-weight="700" fill="{PALETTE["rose"]}">LRS</text>'
    s += dot(492, 195, PALETTE["indigo"], 5, "E₁", -16, -8)
    s += dot(614, 250, PALETTE["emerald"], 5, "E₃", 8, -8)
    save("q4a_decreasing_cost_lrs.svg", s)


# 13. Q4(b): Monopoly Short-Run Equilibrium (3 cases)
def g_q4b():
    s = svg_header(780, 340, "Q4(b): Monopoly Short-Run Equilibrium (MC = MR)")
    cases = [
        (35, "1. Supernormal Profit", "AR > AC", "profit"),
        (285, "2. Breakeven (Normal)", "AR = AC", "even"),
        (535, "3. Short-Run Loss", "AVC < AR < AC", "loss"),
    ]
    for px, t1, t2, kind in cases:
        ox, oy = px + 35, 280
        s += f'<text x="{px+110}" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">{t1}</text>'
        s += f'<text x="{px+110}" y="76" text-anchor="middle" font-size="11" fill="{PALETTE["muted"]}">{t2}</text>'
        s += f'<line x1="{ox}" y1="{oy}" x2="{px+205}" y2="{oy}" stroke="{PALETTE["axis"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
        s += f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="90" stroke="{PALETTE["axis"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
        # AR & MR
        s += f'<line x1="{ox}" y1="110" x2="{ox+155}" y2="240" stroke="{PALETTE["indigo"]}" stroke-width="2.2"/>'
        s += f'<text x="{ox+157}" y="242" font-size="10.5" font-weight="700" fill="{PALETTE["indigo"]}">AR</text>'
        s += f'<line x1="{ox}" y1="110" x2="{ox+85}" y2="250" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
        s += f'<text x="{ox+88}" y="255" font-size="10.5" font-weight="700" fill="{PALETTE["cyan"]}">MR</text>'
        # MC cutting MR at x = ox+55, y = 200
        s += f'<path d="M {ox+25} 235 Q {ox+50} 230 {ox+82} 115" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.2"/>'
        s += f'<text x="{ox+84}" y="115" font-size="10.5" font-weight="700" fill="{PALETTE["rose"]}">MC</text>'
        qx = ox + 55
        py_ar = 156
        s += dashed(qx, 200, qx, oy) + dashed(ox, py_ar, qx, py_ar)
        if kind == "profit":
            py_ac = 192
            s += f'<rect x="{ox}" y="{py_ar}" width="55" height="{py_ac-py_ar}" fill="{PALETTE["emerald"]}" fill-opacity="0.22"/>'
            s += f'<path d="M {ox+18} 150 Q {ox+65} 225 {ox+130} 165" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2"/>'
            s += dashed(ox, py_ac, qx, py_ac)
            s += f'<text x="{ox+132}" y="168" font-size="10.5" font-weight="700" fill="{PALETTE["emerald"]}">AC</text>'
        elif kind == "even":
            s += f'<path d="M {ox+20} 125 Q {ox+65} 185 {ox+130} 135" fill="none" stroke="{PALETTE["amber"]}" stroke-width="2"/>'
            s += f'<text x="{ox+132}" y="138" font-size="10.5" font-weight="700" fill="{PALETTE["amber"]}">AC</text>'
        else:
            py_ac = 128
            s += f'<rect x="{ox}" y="{py_ac}" width="55" height="{py_ar-py_ac}" fill="{PALETTE["rose"]}" fill-opacity="0.20"/>'
            s += f'<path d="M {ox+18} 105 Q {ox+65} 155 {ox+130} 110" fill="none" stroke="{PALETTE["amber"]}" stroke-width="2"/>'
            s += f'<text x="{ox+132}" y="112" font-size="10.5" font-weight="700" fill="{PALETTE["amber"]}">AC</text>'
            s += dashed(ox, py_ac, qx, py_ac)
        s += dot(qx, 200, PALETTE["rose"], 4, "E", 6, 4)
        s += f'<text x="{qx}" y="{oy+14}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{PALETTE["text"]}">Q*</text>'
    save("q4b_monopoly_equilibrium.svg", s)


# 14. Q4(c): Monopolistic Competition Long-Run & Excess Capacity
def g_q4c():
    s = svg_header(640, 420, "Q4(c): Monopolistic Competition Long-Run Equilibrium & Excess Capacity")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Output (Q)", "Price / Cost")
    # LAC U-shape with minimum at Q_C = 340, y = 240
    s += f'<path d="M 120 110 Q 340 370 520 120" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="3"/>'
    s += f'<text x="524" y="122" font-size="12.5" font-weight="700" fill="{PALETTE["emerald"]}">LAC</text>'
    # AR tangent to LAC on falling portion around Q_M = 235, y = 205
    s += f'<line x1="125" y1="120" x2="430" y2="355" stroke="{PALETTE["indigo"]}" stroke-width="2.8"/>'
    s += f'<text x="434" y="355" font-size="12.5" font-weight="700" fill="{PALETTE["indigo"]}">AR = D</text>'
    s += f'<line x1="125" y1="120" x2="278" y2="355" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
    s += f'<text x="282" y="352" font-size="12" font-weight="700" fill="{PALETTE["cyan"]}">MR</text>'
    # LMC cutting MR at Q_M=235, y=288
    s += f'<path d="M 180 310 Q 250 295 340 240 T 445 100" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.5"/>'
    s += f'<text x="448" y="102" font-size="12.5" font-weight="700" fill="{PALETTE["rose"]}">LMC</text>'
    s += dashed(ox, 205, 235, 205) + dashed(235, 205, 235, oy)
    s += dashed(340, 240, 340, oy)
    s += dot(235, 205, PALETTE["indigo"], 5.5, "E (Tangency)", 10, -10)
    s += dot(340, 240, PALETTE["emerald"], 5.5, "M (Min LAC)", 8, 16)
    s += f'<text x="235" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">Q_M</text>'
    s += f'<text x="340" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["emerald"]}">Q_C</text>'
    s += f'<line x1="238" y1="{oy+32}" x2="337" y2="{oy+32}" stroke="{PALETTE["rose"]}" stroke-width="2.5" marker-end="url(#arrow-rose)"/>'
    s += f'<text x="288" y="{oy+48}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["rose"]}">Excess Capacity (Q_C − Q_M)</text>'
    save("q4c_excess_capacity.svg", s)


# 15. Q4(d): Kinked Demand Curve (Sweezy)
def g_q4d():
    s = svg_header(640, 420, "Q4(d): Sweezy's Kinked Demand Curve & Price Rigidity")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Output (Q)", "Price / Cost")
    # Kink at K = (280, 175)
    # Upper elastic segment dK: (120, 120) to (280, 175)
    # Lower inelastic segment KD': (280, 175) to (390, 345)
    s += f'<polyline points="120,120 280,175 390,345" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="3.2"/>'
    s += f'<text x="112" y="114" font-size="12.5" font-weight="700" fill="{PALETTE["indigo"]}">d</text>'
    s += f'<text x="394" y="346" font-size="12.5" font-weight="700" fill="{PALETTE["indigo"]}">D\'</text>'
    # Discontinuous MR:
    # Upper MR from (120, 120) to (280, 210)
    # Lower MR from (280, 285) to (340, 350)
    s += f'<line x1="120" y1="120" x2="280" y2="210" stroke="{PALETTE["cyan"]}" stroke-width="2.5"/>'
    s += f'<line x1="280" y1="210" x2="280" y2="285" stroke="{PALETTE["cyan"]}" stroke-width="2" stroke-dasharray="5,4"/>'
    s += f'<line x1="280" y1="285" x2="335" y2="348" stroke="{PALETTE["cyan"]}" stroke-width="2.5"/>'
    s += f'<text x="340" y="346" font-size="12" font-weight="700" fill="{PALETTE["cyan"]}">MR</text>'
    # MC1 and MC2 passing through the vertical gap AB
    s += f'<path d="M 190 275 Q 245 270 330 165" fill="none" stroke="{PALETTE["emerald"]}" stroke-width="2.2"/>'
    s += f'<text x="334" y="164" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">MC₁</text>'
    s += f'<path d="M 190 240 Q 245 235 330 130" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.2"/>'
    s += f'<text x="334" y="128" font-size="11.5" font-weight="700" fill="{PALETTE["rose"]}">MC₂</text>'
    s += dashed(ox, 175, 280, 175) + dashed(280, 285, 280, oy)
    s += dot(280, 175, PALETTE["indigo"], 6, "K (Kink)", 10, -8)
    s += dot(280, 210, PALETTE["cyan"], 4, "A", 8, -4)
    s += dot(280, 285, PALETTE["cyan"], 4, "B", 8, 6)
    s += f'<text x="{ox-10}" y="179" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">P* (Rigid)</text>'
    s += f'<text x="280" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">Q*</text>'
    save("q4d_kinked_demand.svg", s)


# 16. Q5(a): Backward-Bending Labour Supply Curve
def g_q5a():
    s = svg_header(640, 420, "Q5(a): Backward-Bending Labour Supply Curve")
    ox, oy = 80, 350
    s += axes(ox, oy, 570, 55, "Hours of Labour Supplied (L)", "Wage Rate (W)")
    # Curve bending backward at (370, 190)
    s += f'<path d="M 150 325 C 270 285, 370 245, 370 190 C 370 135, 290 100, 230 75" fill="none" stroke="{PALETTE["indigo"]}" stroke-width="3.2"/>'
    s += f'<text x="215" y="72" font-size="12.5" font-weight="700" fill="{PALETTE["indigo"]}">S_L</text>'
    s += dashed(ox, 190, 370, 190) + dashed(370, 190, 370, oy)
    s += f'<text x="{ox-10}" y="194" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">W*</text>'
    s += f'<text x="370" y="{oy+16}" text-anchor="middle" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">L_max</text>'
    s += dot(370, 190, PALETTE["rose"], 6, "Turning Point", 10, 4)
    s += f'''<rect x="405" y="85" width="210" height="72" rx="8" fill="#fff1f2" stroke="#fecdd3"/>
    <text x="418" y="106" font-size="11.5" font-weight="700" fill="{PALETTE['rose']}">Above W* (Backward Bend):</text>
    <text x="418" y="124" font-size="11" fill="{PALETTE['text']}">• Income Effect &gt; Substitution Effect</text>
    <text x="418" y="142" font-size="11" fill="{PALETTE['text']}">• Workers buy more leisure</text>'''
    s += f'''<rect x="405" y="235" width="210" height="72" rx="8" fill="#ecfdf5" stroke="#a7f3d0"/>
    <text x="418" y="256" font-size="11.5" font-weight="700" fill="{PALETTE['emerald']}">Below W* (Upward Slope):</text>
    <text x="418" y="274" font-size="11" fill="{PALETTE['text']}">• Substitution Effect &gt; Income Effect</text>
    <text x="418" y="292" font-size="11" fill="{PALETTE['text']}">• Higher wage induces more hours</text>'''
    save("q5a_backward_bending_labour.svg", s)


# 17. Q5(c): Third-Degree Price Discrimination
def g_q5c():
    s = svg_header(780, 340, "Q5(c): Third-Degree Price Discrimination (MC = MR_A = MR_B)")
    panels = [
        (35, "Market A (Inelastic)", "Higher Price P_A", "A"),
        (285, "Market B (Elastic)", "Lower Price P_B", "B"),
        (535, "Combined Market", "MC = MR_T", "T"),
    ]
    for px, t1, t2, kind in panels:
        ox, oy = px + 35, 280
        s += f'<text x="{px+110}" y="60" text-anchor="middle" font-size="12.5" font-weight="700" fill="{PALETTE["text"]}">{t1}</text>'
        s += f'<text x="{px+110}" y="76" text-anchor="middle" font-size="11" fill="{PALETTE["muted"]}">{t2}</text>'
        s += f'<line x1="{ox}" y1="{oy}" x2="{px+205}" y2="{oy}" stroke="{PALETTE["axis"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
        s += f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="90" stroke="{PALETTE["axis"]}" stroke-width="1.8" marker-end="url(#arrow)"/>'
        # Equal MC line across all 3 at y = 205
        s += f'<line x1="{ox}" y1="205" x2="{px+195}" y2="205" stroke="{PALETTE["rose"]}" stroke-width="1.5" stroke-dasharray="5,4"/>'
        if kind == "A":
            s += f'<line x1="{ox}" y1="100" x2="{ox+110}" y2="275" stroke="{PALETTE["indigo"]}" stroke-width="2.5"/>'
            s += f'<line x1="{ox}" y1="100" x2="{ox+65}" y2="275" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
            # MR_A = 205 at x = ox + 39, AR_A at ox+39 is 162
            s += dashed(ox+39, 162, ox+39, oy) + dashed(ox, 162, ox+39, 162)
            s += dot(ox+39, 162, PALETTE["indigo"], 4.5, "P_A", -30, 4)
            s += f'<text x="{ox+39}" y="{oy+14}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{PALETTE["text"]}">Q_A</text>'
        elif kind == "B":
            s += f'<line x1="{ox}" y1="145" x2="{ox+160}" y2="265" stroke="{PALETTE["emerald"]}" stroke-width="2.5"/>'
            s += f'<line x1="{ox}" y1="145" x2="{ox+95}" y2="265" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
            # MR_B = 205 at x = ox + 47, AR_B at ox+47 is 180
            s += dashed(ox+47, 180, ox+47, oy) + dashed(ox, 180, ox+47, 180)
            s += dot(ox+47, 180, PALETTE["emerald"], 4.5, "P_B", -30, 4)
            s += f'<text x="{ox+47}" y="{oy+14}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{PALETTE["text"]}">Q_B</text>'
        else:
            s += f'<polyline points="{ox},100 {ox+40},145 {ox+155},265" fill="none" stroke="{PALETTE["purple"]}" stroke-width="2.2"/>'
            s += f'<line x1="{ox}" y1="100" x2="{ox+115}" y2="270" stroke="{PALETTE["cyan"]}" stroke-width="2"/>'
            s += f'<path d="M {ox+20} 245 Q {ox+75} 230 {ox+115} 115" fill="none" stroke="{PALETTE["rose"]}" stroke-width="2.5"/>'
            s += dashed(ox+71, 205, ox+71, oy)
            s += dot(ox+71, 205, PALETTE["rose"], 4.5, "E", 6, -6)
            s += f'<text x="{ox+71}" y="{oy+14}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{PALETTE["text"]}">Q_T</text>'
    save("q5c_price_discrimination.svg", s)


# 18. Q5(d): Minimum Wages (Price Floor)
def g_q5d():
    s = svg_header(640, 400, "Q5(d)(i): Impact of Minimum Wage Floor (W_min > W_e)")
    ox, oy = 80, 330
    s += axes(ox, oy, 570, 55, "Labour (L)", "Wage Rate (W)")
    s += f'<line x1="140" y1="90" x2="450" y2="300" stroke="{PALETTE["indigo"]}" stroke-width="2.8"/>'
    s += f'<text x="455" y="302" font-size="12" font-weight="700" fill="{PALETTE["indigo"]}">D_L (Labour Demand)</text>'
    s += f'<line x1="140" y1="300" x2="450" y2="90" stroke="{PALETTE["emerald"]}" stroke-width="2.8"/>'
    s += f'<text x="455" y="92" font-size="12" font-weight="700" fill="{PALETTE["emerald"]}">S_L (Labour Supply)</text>'
    # Equilibrium at (295, 195)
    s += dashed(ox, 195, 295, 195) + dashed(295, 195, 295, oy)
    s += dot(295, 195, PALETTE["text"], 5, "E", 8, 4)
    s += f'<text x="{ox-10}" y="199" text-anchor="end" font-size="12" font-weight="700" fill="{PALETTE["text"]}">W_e</text>'
    # Minimum Wage W_min at y=140 -> D_L at x=214, S_L at x=376
    s += f'<line x1="{ox}" y1="140" x2="490" y2="140" stroke="{PALETTE["rose"]}" stroke-width="2.8"/>'
    s += f'<text x="495" y="144" font-size="12" font-weight="700" fill="{PALETTE["rose"]}">W_min (Floor)</text>'
    s += dashed(214, 140, 214, oy) + dashed(376, 140, 376, oy)
    s += f'<text x="214" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["indigo"]}">L_d</text>'
    s += f'<text x="295" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["text"]}">L_e</text>'
    s += f'<text x="376" y="{oy+16}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["emerald"]}">L_s</text>'
    s += f'<line x1="216" y1="132" x2="374" y2="132" stroke="{PALETTE["rose"]}" stroke-width="2" marker-end="url(#arrow-rose)"/>'
    s += f'<text x="295" y="122" text-anchor="middle" font-size="11.5" font-weight="700" fill="{PALETTE["rose"]}">Surplus / Unemployment (L_s − L_d)</text>'
    save("q5d_minimum_wage.svg", s)


if __name__ == "__main__":
    g_q1b()
    g_q1c()
    g_q1d()
    g_q2a()
    g_q2b()
    g_q2c()
    g_q2d()
    g_q3a()
    g_q3b()
    g_q3c()
    g_q3d()
    g_q4a()
    g_q4b()
    g_q4c()
    g_q4d()
    g_q5a()
    g_q5c()
    g_q5d()
    print("All 16 SVG graphs generated successfully!")
