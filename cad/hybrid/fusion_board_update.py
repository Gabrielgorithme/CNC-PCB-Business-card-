"""Fusion script (run through the Fusion MCP, document "Hybrid card revA - CAM"): set the measured board values and
the stock to leave that follows from them. Edit MEASURED, run, then regenerate OP2 04-14 and 22 (the window) and
check them. Pocket depths follow board_t through the PL_* planes; the radial fits do not, hence the stock to leave:

- pins (OP2 09/10): pin_d = hole_min - 0.06, radial stock +(pin_d - 2.00)/2 (positive = bigger pin);
- pocket wall (OP2 11/12): wall_off = (rims_w - 47.42)/2, radial stock -wall_off (negative = wall further out).

The pin-to-wall gap is 1.00, cut by the D1 T10: a bigger pin or a wall moved in leaves nicks at the pins.
If the STEP is rebuilt (build_alu.py --board-t), re-import it and re-point both setups' models before regenerating.
"""
import adsk.core, adsk.fusion, adsk.cam

MEASURED = {"board_t": 1.20, "hole_min": 2.10, "rims_w": 47.42}   # mm, edit before running
DRY_RUN = True                                                    # False to write and save


def run(_context: str):
    doc = adsk.core.Application.get().activeDocument
    des = adsk.fusion.Design.cast(doc.products.itemByProductType("DesignProductType"))
    cam = adsk.cam.CAM.cast(doc.products.itemByProductType("CAMProductType"))
    pin_d = round(MEASURED["hole_min"] - 0.06, 3)
    wall_off = round((MEASURED["rims_w"] - 47.42) / 2, 3) + 0.0      # + 0.0: no "-0.000"
    want = dict(MEASURED, pin_d=pin_d)
    for name, v in want.items():
        p = des.userParameters.itemByName(name)
        print(f"{name}: {p.expression} -> {v:.3f} mm")
        if not DRY_RUN: p.expression = f"{v:.3f} mm"
    s2 = [s for s in cam.setups if s.name.startswith("OP2")][0]
    stock = {"09": (pin_d - 2.0) / 2, "10": (pin_d - 2.0) / 2, "11": 0.0 - wall_off, "12": 0.0 - wall_off}
    for o in s2.operations:
        k = o.name[:2]
        if k not in stock: continue
        pp = o.parameters
        print(f"{o.name}: stockToLeave {pp.itemByName('stockToLeave').expression} -> {stock[k]:.3f} mm")
        if not DRY_RUN:
            pp.itemByName("useStockToLeave").expression = "true"
            pp.itemByName("stockToLeave").expression = f"{stock[k]:.3f} mm"
    print(f"z_seat {des.userParameters.itemByName('z_seat').value * 10:.3f} (before this run)")
    if not DRY_RUN: print("save", doc.save(f"Board measured: {MEASURED}"))
