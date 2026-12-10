"""Recto title "MANUFACTURING" -> "HARDWARE" (2026-12-10) in the Fusion document `Hybrid card revA - CAM`.
Sketch RECTO TRACE_065 (model Z 0, mm): 103 old segments out (the whole sketch was MANUFACTURING), 69 new in.
Geometry: diff of cam_engrave.py output before/after the concept_b2.py line 118 change.

DRY = True only reads (run with readOnly: true): counts the old segments and lists every op, in any setup, whose
selections use a sketch named in WATCH (also VERSO TRACE_050 for the caption, already swapped). DRY = False swaps and saves.
Nothing is deleted unless the old segment count matches exactly."""
import adsk.core, adsk.fusion, adsk.cam, json

DRY = True
JOBS = json.loads(r"""{"RECTO TRACE_065": {"removed": [[[36.031, 5.18], [36.031, 6.33]], [[19.382, 5.499], [18.839, 5.499]], [[24.623, 5.18], [24.623, 6.33], [25.135, 6.33]], [[30.263, 6.33], [30.902, 6.33]], [[16.677, 5.18], [16.677, 6.33], [17.061, 5.691], [17.444, 6.33], [17.444, 5.18]], [[34.108, 5.18], [34.108, 6.33], [34.428, 6.33], [34.504, 6.321], [34.576, 6.294], [34.639, 6.25], [34.691, 6.192], [34.727, 6.124], [34.745, 6.049], [34.745, 5.972], [34.727, 5.897], [34.691, 5.829], [34.639, 5.772], [34.576, 5.728], [34.504, 5.7], [34.428, 5.691], [34.108, 5.691]], [[34.492, 5.691], [34.747, 5.18]], [[26.418, 5.18], [26.802, 6.33], [27.185, 5.18]], [[28.979, 5.18], [28.756, 5.18], [28.681, 5.19], [28.612, 5.218], [28.552, 5.264], [28.507, 5.324], [28.478, 5.393], [28.468, 5.468], [28.468, 6.043], [28.478, 6.117], [28.507, 6.187], [28.552, 6.246], [28.612, 6.291], [28.681, 6.32], [28.756, 6.33], [28.979, 6.33]], [[27.073, 5.499], [26.53, 5.499]], [[30.582, 5.18], [30.582, 6.33]], [[22.7, 6.33], [22.7, 5.5], [22.709, 5.423], [22.737, 5.351], [22.78, 5.287], [22.838, 5.236], [22.906, 5.201], [22.981, 5.182], [23.058, 5.182], [23.133, 5.201], [23.201, 5.236], [23.258, 5.287], [23.303, 5.351], [23.329, 5.423], [23.339, 5.5], [23.339, 6.33]], [[37.314, 5.18], [37.314, 6.33], [37.953, 5.18], [37.953, 6.33]], [[24.623, 5.819], [25.135, 5.819]], [[32.186, 6.33], [32.186, 5.5], [32.194, 5.423], [32.222, 5.351], [32.265, 5.287], [32.324, 5.236], [32.392, 5.201], [32.467, 5.182], [32.544, 5.182], [32.618, 5.201], [32.687, 5.236], [32.744, 5.287], [32.788, 5.351], [32.815, 5.423], [32.825, 5.5], [32.825, 6.33]], [[39.684, 5.819], [39.875, 5.819], [39.875, 5.18], [39.556, 5.18], [39.485, 5.188], [39.417, 5.212], [39.357, 5.25], [39.306, 5.3], [39.268, 5.361], [39.244, 5.428], [39.236, 5.499], [39.236, 6.011], [39.244, 6.082], [39.268, 6.149], [39.306, 6.21], [39.357, 6.26], [39.417, 6.298], [39.485, 6.322], [39.556, 6.33], [39.875, 6.33]], [[20.778, 5.18], [20.778, 6.33], [21.416, 5.18], [21.416, 6.33]], [[18.727, 5.18], [19.111, 6.33], [19.494, 5.18]]], "added": [[[37.442, 5.18], [37.442, 6.33], [37.762, 6.33], [37.838, 6.321], [37.911, 6.294], [37.974, 6.25], [38.025, 6.192], [38.061, 6.124], [38.079, 6.049], [38.079, 5.972], [38.061, 5.897], [38.025, 5.829], [37.974, 5.772], [37.911, 5.728], [37.838, 5.7], [37.762, 5.691], [37.442, 5.691]], [[37.826, 5.691], [38.081, 5.18]], [[25.908, 6.33], [25.908, 5.18]], [[33.087, 6.331], [33.343, 5.18], [33.598, 5.947], [33.854, 5.18], [34.109, 6.331]], [[39.748, 5.819], [39.365, 5.819]], [[35.392, 5.18], [35.776, 6.33], [36.159, 5.18]], [[39.876, 5.18], [39.365, 5.18], [39.365, 6.33], [39.876, 6.33]], [[27.847, 5.499], [27.304, 5.499]], [[27.192, 5.18], [27.575, 6.33], [27.959, 5.18]], [[25.269, 5.819], [25.908, 5.819]], [[31.164, 5.18], [31.452, 5.18], [31.53, 5.189], [31.604, 5.215], [31.67, 5.257], [31.726, 5.313], [31.769, 5.379], [31.794, 5.453], [31.803, 5.531], [31.803, 5.979], [31.794, 6.057], [31.769, 6.132], [31.726, 6.197], [31.67, 6.253], [31.604, 6.296], [31.53, 6.321], [31.452, 6.33], [31.164, 6.33], [31.164, 5.18]], [[29.625, 5.691], [29.881, 5.18]], [[29.242, 5.18], [29.242, 6.33], [29.562, 6.33], [29.638, 6.321], [29.71, 6.294], [29.773, 6.25], [29.824, 6.192], [29.86, 6.124], [29.879, 6.049], [29.879, 5.972], [29.86, 5.897], [29.824, 5.829], [29.773, 5.772], [29.71, 5.728], [29.638, 5.7], [29.562, 5.691], [29.242, 5.691]], [[36.047, 5.499], [35.504, 5.499]], [[25.269, 5.18], [25.269, 6.33]]], "expect": 103}}""")
WATCH = ("RECTO TRACE_065", "VERSO TRACE_050")

def sketch_names(op):
    out = set()
    for pname in ("curves", "contours"):
        p = op.parameters.itemByName(pname)
        if not p: continue
        sels = p.value.getCurveSelections()
        for i in range(sels.count):
            s = sels.item(i)
            for e in s.inputGeometry:
                sk = e if isinstance(e, adsk.fusion.Sketch) else getattr(e, "parentSketch", None)
                if sk: out.add((sk.name, type(s).__name__))
    return out

def run(_context):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    print("doc:", doc.name)
    des = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType"))
    cam = adsk.cam.CAM.cast(doc.products.itemByProductType("CAMProductType"))
    for o in cam.allOperations:
        used = sorted(x for x in sketch_names(o) if x[0].startswith(WATCH))
        if used: print(f"op {o.parentSetup.name} / {o.name}: valid {o.isToolpathValid}; {used}")
    allsk = [s for c in des.allComponents for s in c.sketches]
    plan, ok = {}, True
    for prefix, job in JOBS.items():
        old = set()
        for pl in job["removed"]:
            for a, b in zip(pl, pl[1:]):
                old.add(tuple(sorted([(round(a[0], 3), round(a[1], 3)), (round(b[0], 3), round(b[1], 3))])))
        sks = [s for s in allsk if s.name.startswith(prefix)]
        hits, total = {}, 0
        for s in sks:
            for c in s.sketchCurves:
                total += 1
                g = c.worldGeometry
                if not hasattr(g, "startPoint"): continue
                p, q = g.startPoint, g.endPoint
                k = tuple(sorted([(round(p.x * 10, 3), round(p.y * 10, 3)), (round(q.x * 10, 3), round(q.y * 10, 3))]))
                if k in old: hits.setdefault(s.name, []).append(c)
        n = sum(len(v) for v in hits.values())
        print(f"{prefix}: sketches {[s.name for s in sks]}, {total} curves; old segments found {n} of {job['expect']}")
        ok = ok and n == job["expect"]
        plan[prefix] = (sks, hits)
    if DRY: return
    if not ok: raise Exception("segment count does not match: nothing changed")
    for prefix, (sks, hits) in plan.items():
        target = max(hits, key=lambda k: len(hits[k]))
        sk = [s for s in sks if s.name == target][0]
        for v in hits.values():
            for c in v: c.deleteMe()
        sk.isComputeDeferred = True
        lines, added = sk.sketchCurves.sketchLines, 0
        for pl in JOBS[prefix]["added"]:
            pts = [sk.modelToSketchSpace(adsk.core.Point3D.create(x / 10, y / 10, 0)) for x, y in pl]
            prev = None
            for a, b in zip(pts, pts[1:]):
                prev = lines.addByTwoPoints(prev.endSketchPoint if prev else a, b); added += 1
        sk.isComputeDeferred = False
        print(f"{prefix}: added {added} segments to {target}; it now has {sk.sketchCurves.count} curves")
    doc.save("Recto title: HARDWARE (RECTO TRACE_065)")
    print("saved. Now regenerate the ops listed above (only those), then save again.")
