"""Exact 2D geometry of the CAM sketches, card frame (mm). Writes JSON for the Fusion script."""
import math, json, sys
L, W, CR = 85.60, 53.98, 3.18
SPR = (19.0, W - 21.5)
RJ, RIM, LEDGE, RIM_LEDGE, SEAT_W = 36.0, 3.18, 4.0, 1.5, 0.50
XMAX = 86.0                      # pockets close 0.4 past the card's right edge
BAND_Y = W - 38.4
EAR = (L + 2.2, W / 2, 3.3)
HOLE = (5.0, W - 5.0)
D_HOLE = 3.05
def P(x, y): return [round(x, 5), round(y, 5)]
def arc3(c, r, a0, a1):
    am = (a0 + a1) / 2
    f = lambda a: P(c[0] + r * math.cos(a), c[1] + r * math.sin(a))
    return ["arc3", f(a0), f(am), f(a1)]
def ang(c, p): return math.atan2(p[1] - c[1], p[0] - c[0])

def pocket_region(R, ylo, yhi, f, xmax=XMAX):
    """Rectangle ylo..yhi right of the circle R about SPR, closed at xmax, fillet f where the lines meet the circle."""
    ents = []
    cyb = ylo + f; cxb = SPR[0] + math.sqrt((R + f) ** 2 - (cyb - SPR[1]) ** 2)
    cyt = yhi - f; cxt = SPR[0] + math.sqrt((R + f) ** 2 - (cyt - SPR[1]) ** 2)
    tb_line, tt_line = (cxb, ylo), (cxt, yhi)
    k = R / (R + f)
    tb_arc = (SPR[0] + (cxb - SPR[0]) * k, SPR[1] + (cyb - SPR[1]) * k)
    tt_arc = (SPR[0] + (cxt - SPR[0]) * k, SPR[1] + (cyt - SPR[1]) * k)
    ents.append(["line", P(*tb_line), P(xmax, ylo)])
    ents.append(["line", P(xmax, ylo), P(xmax, yhi)])
    ents.append(["line", P(xmax, yhi), P(*tt_line)])
    # top fillet: from the line tangent point to the arc tangent point (centre (cxt,cyt))
    a0, a1 = ang((cxt, cyt), tt_line), ang((cxt, cyt), tt_arc)
    if a1 < a0: a1 += 2 * math.pi
    ents.append(arc3((cxt, cyt), f, a0, a1))
    # big circle from the top tangent point, clockwise through the rightmost point, to the bottom one
    b0, b1 = ang(SPR, tt_arc), ang(SPR, tb_arc)
    ents.append(arc3(SPR, R, b1, b0))
    a0, a1 = ang((cxb, cyb), tb_arc), ang((cxb, cyb), tb_line)
    if a1 < a0: a1 += 2 * math.pi
    ents.append(arc3((cxb, cyb), f, a0, a1))
    return ents

def rounded_rect(ear=False, open_right=False):
    e = []
    c = [(L - CR, CR), (L - CR, W - CR), (CR, W - CR), (CR, CR)]
    e.append(["line", P(CR, 0), P(L - CR, 0)])
    e.append(arc3(c[0], CR, -math.pi / 2, 0))
    if open_right:
        pass
    elif ear:
        ex, ey, er = EAR; dy = math.sqrt(er * er - (ex - L) ** 2)
        e.append(["line", P(L, CR), P(L, ey - dy)])
        a0 = ang((ex, ey), (L, ey - dy)); a1 = ang((ex, ey), (L, ey + dy))
        e.append(arc3((ex, ey), er, a0, a1))     # -132 deg .. +132 deg, through x = ex + er
        e.append(["line", P(L, ey + dy), P(L, W - CR)])
    else:
        e.append(["line", P(L, CR), P(L, W - CR)])
    e.append(arc3(c[1], CR, 0, math.pi / 2))
    e.append(["line", P(L - CR, W), P(CR, W)])
    e.append(arc3(c[2], CR, math.pi / 2, math.pi))
    e.append(["line", P(0, W - CR), P(0, CR)])
    e.append(arc3(c[3], CR, math.pi, 1.5 * math.pi))
    return e

def pins():
    pa = lambda a: (19.0 + 38 * math.cos(math.radians(a)), 21.5 + 38 * math.sin(math.radians(a)))
    A, B = [(x, W - y) for x, y in (pa(-24.0), pa(22.0))]
    u = ((B[0] - A[0]), (B[1] - A[1])); n = math.hypot(*u); u = (u[0] / n, u[1] / n); v = (-u[1], u[0])
    r = 1.0; s = 0.35; h = math.sqrt(r * r - s * s)
    q = lambda t, w: (B[0] + t * u[0] + w * v[0], B[1] + t * u[1] + w * v[1])
    p1, p2, p3, p4 = q(s, h), q(s, -h), q(-s, -h), q(-s, h)
    m1, m2 = (B[0] - r * v[0], B[1] - r * v[1]), (B[0] + r * v[0], B[1] + r * v[1])
    blade = [["line", P(*p1), P(*p2)], ["arc3", P(*p2), P(*m1), P(*p3)], ["line", P(*p3), P(*p4)], ["arc3", P(*p4), P(*m2), P(*p1)]]
    return A, B, blade

def slots():
    out = []
    for k in range(3):
        sp = []
        for i in range(81):
            a = math.radians(k * 120 - 90 + 205 * i / 80); rr = 6.2 + (11.8 - 6.2) * i / 80
            sp.append(P(SPR[0] + rr * math.cos(a), SPR[1] - rr * math.sin(a)))
        out.append(["spline", sp])
    return out

def corner_facet(r_tool=0.5, c=0.15):
    """T10 centre line for the vertical edge break at the top-right pocket corner (pocket wall y = W - RIM meets the
    end face x = L): the 45 deg facet line offset r_tool to the air side, extended into air. Compensation off in the
    op. The first segment alone covers the whole facet (Fusion ran only the first segment of this chain)."""
    k = r_tool / math.sqrt(2); cx, cy = L - c + k, W - RIM - k
    return [["line", P(cx - 1.5, cy - 1.5), P(cx + 0.6, cy + 0.6)], ["line", P(cx + 0.6, cy + 0.6), P(cx + 1.5, cy + 1.5)]]

def ripple_area():
    R = 37.5; y0 = BAND_Y - 1.5; y1 = W + 2
    x0 = SPR[0] + math.sqrt(R * R - (y0 - SPR[1]) ** 2); x1 = SPR[0] + math.sqrt(R * R - (y1 - SPR[1]) ** 2)
    a0, a1 = ang(SPR, (x0, y0)), ang(SPR, (x1, y1))
    return [["line", P(-2, y0), P(x0, y0)], arc3(SPR, R, a0, a1), ["line", P(x1, y1), P(-2, y1)], ["line", P(-2, y1), P(-2, y0)],
            ["circle", P(*SPR), 13.0]]

A, B, blade = pins()
S = {
  # name: (plane, entities)
  "CAM OUTLINE":      ("XY", rounded_rect()),
  "CAM BLANK":        ("XY", rounded_rect(ear=True)),
  "CAM RECTO EDGE":   ("XY", rounded_rect(open_right=True)),
  "CAM HOLES_305":    ("XY", [["circle", P(*HOLE), D_HOLE / 2], ["circle", P(EAR[0], EAR[1]), D_HOLE / 2]]),
  "CAM OP2 PIN HOLE": ("XY", [["circle", P(*HOLE), D_HOLE / 2]]),
  "CAM EAR POINT":    ("XY", [["point", P(EAR[0], EAR[1])]]),
  "CAM RECESS":       ("XY", [["circle", P(*SPR), 13.0], ["circle", P(*SPR), 4.8]]),
  "CAM SLOTS":        ("XY", slots()),
  "CAM RIPPLE_AREA":  ("XY", ripple_area()),
  "CAM POCKET WALL":  ("PL_SEAT", pocket_region(RJ, RIM, W - RIM, 1.0)),
  "CAM SEAT STEP":    ("PL_GLUE", pocket_region(RJ + SEAT_W, RIM + SEAT_W, W - RIM - SEAT_W, 0.5)),
  "CAM PINS":         ("PL_GLUE", [["circle", P(*A), 1.0]] + blade),
  "CAM PIN TOPS":     ("PL_PIN", [["circle", P(*A), 1.0]] + blade),
  "CAM CORNER FACET": ("PL_SEAT", corner_facet()),
  "CAM WINDOW":       ("XY", pocket_region(RJ + LEDGE, RIM + RIM_LEDGE, W - RIM - RIM_LEDGE, 1.0)),
}
json.dump(S, open(sys.argv[1], "w"), indent=0)
print("pin A", [round(c, 4) for c in A], "pin B", [round(c, 4) for c in B])
for k, (pl, e) in S.items(): print(k, pl, len(e))
