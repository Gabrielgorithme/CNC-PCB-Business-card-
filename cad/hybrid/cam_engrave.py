"""Engraving geometry for the CAM (Fusion document `Hybrid card revA - CAM`), from the B2 mock-up via engrave.py.

Writes one JSON file: {sketch name: [polyline, ...]}, every polyline a list of (x, y) in mm in the card frame
(X along the long edge, Y up as seen from the recto, origin bottom left), drawn at Z 0 in Fusion.

- `VERSO TRACE_050` / `VERSO TRACE_065`: centre lines of the verso strokes; a 90 deg V traced at axial offset -depth
  cuts a groove 2 x depth wide, so a stroke w wide goes in the class w/2 (w <= 0.105 -> 0.050, else 0.065).
- `VERSO FILLS`: QR modules and arrowheads away from the pocket, V-carved to full depth (closed loops, holes included).
- `VERSO FILLS LEDGE`: the fills over the pocket (+0.3), cleared flat at 0.15 (decision 2026-12-08): offset rings
  of that area, 0.15 in from its edge and 0.15 apart, traced with the V at -0.15 (a capped V-carve would leave
  the middle of wide areas uncut).
- `VERSO SCALLOP 030` / `015` / `005`: the scallop comparator lines, traced with the R1.5 ball at -0.04.
- `RECTO TRACE_xxx`: recto strokes by class (axial offset 1.70 - depth).

Run:  python cam_engrave.py out.json
"""
import io, sys, json, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import engrave as E
import svgelements as se
from shapely.geometry import LineString, Polygon, Point, box, MultiLineString
from shapely.ops import unary_union, linemerge
from shapely import affinity

G, L, W = E.G, E.L, E.W
SCALLOP = "#7b828a"
CAP, STEP, SPLIT = 0.15, 0.15, 0.3                # flat depth over the pocket, ring step, margin past the pocket edge
y = lambda g: affinity.affine_transform(g, [1, 0, 0, -1, 0, W])
far = lambda arc, rim: box(G.SPR[0], G.RIM + rim, L + 10, W - G.RIM - rim).difference(
    Point(G.SPR).buffer(G.R_JOINT + arc, 256)).buffer(-1, 64).buffer(1, 64)
POCKET, WINDOW = y(far(0, 0)), y(far(G.LEDGE, G.RIM_LEDGE))
LEDGE = POCKET.difference(WINDOW)
CARD = box(0, 0, L, W).buffer(-G.CARD_R).buffer(G.CARD_R, 32)
SPR = (G.SPR[0], W - G.SPR[1])
FLEX = Point(SPR).buffer(13.0 + 0.3, 64).difference(Point(SPR).buffer(4.8 - 0.3, 64))
HOLE = Point(5.0, W - 5.0).buffer(1.5 + 0.25, 32)
ALLOWED = {"recto": CARD.buffer(-0.3).difference(POCKET.buffer(0.3)).difference(FLEX).difference(HOLE),
           "verso": CARD.difference(WINDOW.buffer(0.3)).difference(FLEX).difference(HOLE)}


def classes(face, w):
    d = w / 2
    if face == "verso": return 0.050 if w <= 0.105 else 0.065
    return round(round(d / 0.005) * 0.005, 3)


def parts(g):
    if g.is_empty: return []
    return list(g.geoms) if hasattr(g, "geoms") else [g]


def coords(line):
    return [(round(x, 4), round(yy, 4)) for x, yy in line.coords]


def extract(face):
    body = E._bodies()[face]
    mirror = face == "verso"
    doc = se.SVG.parse(io.StringIO(f'<svg xmlns="http://www.w3.org/2000/svg">{body}</svg>'), reify=False)
    T = lambda g: affinity.affine_transform(affinity.affine_transform(g, [0.1, 0, 0, -0.1, 0, W]),
                                            [-1, 0, 0, 1, L, 0] if mirror else [1, 0, 0, 1, 0, 0])
    lines, fills, scallop = collections.defaultdict(list), [], []
    for el in doc.elements():
        if not isinstance(el, se.Shape) or not hasattr(el, "values"): continue
        v = el.values
        w = float(v.get("stroke-width", 1)) / 10
        dash = [float(t) for t in v["stroke-dasharray"].replace(",", " ").split()] if v.get("stroke-dasharray") else None
        for pts in E._polylines(el):
            if v.get("fill") in E.FILL and v.get("fill") != "#b9bdc3" and len(pts) >= 3:
                fills.append(T(Polygon(pts).buffer(0)))
            if v.get("stroke") in E.LINE:
                for part in (E._dashed(LineString(pts), dash) if dash else [LineString(pts)]):
                    if part.length > 1e-6: lines[classes(face, w)].append(T(part))
            if v.get("stroke") == SCALLOP:
                scallop.append(T(LineString(pts)))
    out = {}
    up = face.upper()
    for d, ls in sorted(lines.items()):
        clipped = [p for l in ls for p in parts(l.intersection(ALLOWED[face])) if p.length > 0.02]
        merged = parts(linemerge(MultiLineString(clipped)))
        out[f"{up} TRACE_{round(d * 1000):03d}"] = [coords(l) for l in merged if isinstance(l, LineString)]
    if fills:
        fu = unary_union(fills).intersection(ALLOWED[face])
        loops = lambda ps: [coords(r) for p in ps for r in [p.exterior, *p.interiors]]
        # Over the pocket the verso is only 0.40-0.48 thick: there the fills are cleared flat at CAP with the V tool
        # (offset rings, traced at -CAP), everywhere else they are V-carved to full depth. The flat zone reaches 0.3
        # past the split so the V-carve's shallow edge along the split line is cleared too.
        # shrunk by 0.006 so no two loops touch (QR modules meet at corners): Fusion chains within 0.01 and then
        # mistakes holes for fills
        full = fu.difference(POCKET.buffer(SPLIT)).buffer(-0.006, join_style=2, mitre_limit=2)
        cap = fu.intersection(POCKET.buffer(SPLIT + 0.3))
        out[f"{up} FILLS"] = loops([p for p in parts(full) if p.area > 1e-4])
        rings, g = [], cap.buffer(-CAP, join_style=2, mitre_limit=2)
        while not g.is_empty:
            rings += [coords(r) for p in parts(g) for r in [p.exterior, *p.interiors]]
            g = g.buffer(-STEP, join_style=2, mitre_limit=2)
        out[f"{up} FILLS LEDGE"] = rings
    if scallop:
        xs = sorted(scallop, key=lambda l: l.bounds[0])
        groups, cur = [], [xs[0]]
        for l in xs[1:]:
            if l.bounds[0] - cur[-1].bounds[0] > 0.6:
                groups.append(cur); cur = [l]
            else:
                cur.append(l)
        groups.append(cur)
        for g in groups:
            pitch = round(abs(g[1].bounds[0] - g[0].bounds[0]), 2)
            out[f"{up} SCALLOP {round(pitch * 100):03d}"] = [coords(l) for l in g]
    return out


if __name__ == "__main__":
    S = {}
    for face in ("verso", "recto"): S.update(extract(face))
    for k, v in S.items():
        n = sum(len(p) - 1 for p in v)
        allp = [q for p in v for q in p]
        bb = [round(min(q[0] for q in allp), 2), round(min(q[1] for q in allp), 2), round(max(q[0] for q in allp), 2), round(max(q[1] for q in allp), 2)] if allp else None
        print(f"{k:24s} polylines {len(v):4d} segments {n:6d} bbox {bb}")
    json.dump(S, open(sys.argv[1], "w"))
