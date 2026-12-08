# CAM handoff, aluminium half, rev A (2026-12-08, updated the same evening)

State of the Fusion CAM for the hybrid card's aluminium half, written for the next agent picking it up.
Survey of the first card and the QR decision: `CAM.md` (same folder). Engraving geometry: `cam_engrave.py`.

## Rules (from Gabriel's brief, still in force)

- **Every turn that touches Fusion starts with `fusion_mcp_read` queryType `activeCommand`** (the lightest call).
  If it fails or hangs, tell Gabriel at once; no silent retries.
- **Keep scripts small and save after every script that changes something** (`doc.save('message')` inside the script).
  Fusion crashed once mid-script; a failing script rolls back entirely.
- **Don't do resource-intensive work unless it is needed** (Gabriel, 2026-12-08): no toolpath simulations,
  no regenerating or re-posting just to look. Don't bother with NC programs unless you need them to check something.
- Read-only: Fusion doc `Card v4`, repo `Gabrielgorithme/CNC-Business-card-`, OneDrive `Business Card\cad`.
  Don't touch `Hybrid card revA - assembly` either. Never change the URL `https://gabrielgorithme.github.io/CNC-Business-card-/`.
- Repo `Gabrielgorithme/CNC-PCB-Business-card-`, working branch `claude/cam-revA`: commit and push after each
  completed change; never push to main or force-push. No client brand names, no phone number in the repo.
- Gabriel is often on his phone: short messages. He's an experienced hobby machinist; talk to him as one.

## Where things are

| What | Where |
|---|---|
| Fusion CAM document | `Hybrid card revA - CAM`, project "Business card" (Fusion 2707.1.23) |
| Repo branch | `claude/cam-revA` (pushed up to 04cff56 before this handoff) |
| Engraving extractor | `cad/hybrid/cam_engrave.py out.json` (needs shapely, svgelements, numpy) |
| CAM sketch geometry | `cad/hybrid/cam_sketches.py out.json` (exact lines/arcs/circles of the CAM ... sketches) |
| Posted G-code (check only) | session scratchpad `work/nc/` (temporary). Checkers: `nc_check.py` (per-op Z/feeds/extents), `vcarve_check.py` (V-carve coverage) |

## Fusion document

**Model.** The rev A aluminium STEP (`hybrid_card_revA_alu.step`), card frame: X along the long edge, Y up as seen
from the recto, origin bottom left, Z 0 = verso, Z 1.70 = recto.

**User parameters.** `board_t` 1.20, `hole_min` 2.10, `rims_w` 47.42, `card_t` 1.70, `skim` 0.02,
`glue_gap` 0.08, `pin_top_below` 0.05, `z_top` (1.68), `z_seat` = z_top − board_t (0.48), `z_glue` (0.40),
`z_pin` (1.63), `pin_d` 2.00, `wall_off` = (rims_w − 47.42)/2, `stock_skin` 0.15.
The planes `PL_SEAT`, `PL_GLUE`, `PL_PIN`, `PL_TOP` and `PL_STOCK_VERSO` are offset by those expressions, and the pocket
sketches sit on them with heights "from contour", so the pocket depths follow `board_t`
(checked: 1.17 → seat 0.51, 1.27 → 0.41). `pin_d` and `wall_off` aren't wired in yet (see To do).

**Sketches** (all hidden):
- **Machining:** CAM OUTLINE, CAM BLANK (with the ear), CAM RECTO EDGE, CAM HOLES_305, CAM OP2 PIN HOLE, CAM EAR POINT,
  CAM RECESS, CAM SLOTS (spiral centrelines), CAM POCKET WALL, CAM SEAT STEP, CAM PINS, CAM PIN TOPS,
  CAM WALL + PINS (PL_SEAT), CAM SEAT STEP + PINS (PL_GLUE), CAM WINDOW (glue plane), CAM WCS OP1.
- **Ripples:** **CAM RIPPLE AREA 2** (the old R37.5 `CAM RIPPLE_AREA` was deleted).
- **Engraving:**
  - VERSO TRACE_050 1–4 (split in four only so each creation script stays short)
  - VERSO TRACE_065
  - VERSO FILLS
  - VERSO FILLS LEDGE
  - VERSO SCALLOP 030 / 015 / 005
  - RECTO TRACE_060 / 065 / 145 / 185

**Tools** (copied from the Fusion sample library and edited; creating them from JSON crashed Fusion):
- T20 Ø2 flat
- T40 Ø4 flat
- T10 Ø1 flat
- T45 Ø4 bull nose R0.5
- T43 Ø4 90° chamfer
- T31 Ø3 ball

### Locating (one card, the same ear as Card v4, so the existing spoilboard holes are reused)

- **Ear.** An R3.3 lobe at (87.8, 26.99), with a Ø3.05 hole. The card hole is Ø3.05 at (5, 48.98).
- **WCS.** Both setups use the ear hole as origin.
- **OP1, verso up, on the full 2.0 blank.**
  - Axes: X = −X, Y = +Y, Z = −Z; origin at the blank top.
  - Holes go through into the spoilboard. The card hole lands on Card v4's H2 = E + (82.8, +21.99).
- **OP2, recto up, on two Ø3 pins (ear + card hole).**
  - Axes: X = −X, Y = −Y, Z up; origin at the spoilboard top.
  - The card hole lands on H1 = E + (82.8, −21.99).
  - No prep setup is needed.
- **Converting G-code to model coordinates when checking:**
  - OP1: x = 87.8 − X, y = Y + 26.99.
  - OP2: x = 87.8 − X, y = 26.99 − Y.
- **The pins must stay below the recto** (the face passes run over the hole).
- The ear joins the card only through the window region. The last op (OP2 18, the window) frees the slug and the
  ear together.

### OP1 - Verso, full 2.0 blank (program 1)

All depths are from the blank top: the final verso face is at −0.15.

| # | Op | Tool | Notes |
|---|---|---|---|
| 01 | Face rough −0.12 | T45 | 1500/300 |
| 02 | Spring recess verso to −0.80 | T40 | ring R4.8–R13, 0.65 below the verso |
| 03 | Holes Ø3.05 card + ear, through | T20 | to −2.30 (spoilboard) |
| 04 | Part off card + ear, rough +0.1 | T20 | 22k 900/200, to −2.05 |
| 05 | Part off, finish wall | T20 | one pass −2.05 |
| 06 | Engrave 0.050 | T43 | trace, axialOffset −0.05, 300/300 |
| 07 | Engrave 0.065 | T43 | trace, −0.065 |
| 08 | V-carve fills (QR, arrows) | T43 | engrave, bottom −1.0 from contour, 0.35 steps. **See open issue 1** |
| 09 | Fills over the pocket, flat 0.15 (V rings) | T43 | trace on the offset rings, −0.15 |
| 10 | Chamfer verso edge 0.15 | T43 | chamferWidth 0.15, tip offset 0.1, 1200/400 |
| 11 | Scallop comparator −0.04 | T31 | trace 2000/600, pitches 0.30 / 0.15 / 0.05 |
| 12 | Face finish −0.15 | T45 | 1500/300 |

The engraving sketches sit at Z 0 (the final verso face). Traces measured from there come out right once 12 has faced
the last 0.03 off. This is the same order as Card v4.

### OP2 - Recto, on pins E + card hole (program 2)

WCS Z 0 is the spoilboard top. The card arrives 1.85 thick; the recto is at 1.70.

| # | Op | Tool | Checked Z |
|---|---|---|---|
| 01 | Face rough −0.12 | T45 | 1.73 |
| 02 | Ripples (parallel, stepover 0.10, tol 0.005) | T31 | ≥ 1.58 on the card, 9.8 min. Boundary CAM RIPPLE AREA 2, stayDownDistance 1 mm |
| 03 | Spring recess recto −0.80 | T40 | 1.05 (web 0.40) |
| 04 | Pocket rough to the pin-top level | T40 | 1.63 |
| 05 | Pocket rough to the seat +0.03 (WALL + PINS, StartInside) | T40 | 0.51 |
| 06 | Glue land rough (SEAT STEP + PINS) | T40 | 0.40 |
| 07 | Pocket rest to the seat, walls +0.05 | T20 | 0.51 |
| 08 | Glue land rest + seat step wall to size | T20 | 0.40 |
| 09 / 10 | Pins A + B, multi-depth / spring pass | T10 | 0.40 |
| 11 / 12 | Pocket wall + dry seat, multi-depth / spring pass | T10 | 0.48 |
| 13 | Seat step R0.5 corners, rest after Ø2 | T10 | 0.40 |
| 14 | Pin lead-in chamfers 0.15 (CAM PIN TOPS, sketch selection, outside) | T43 | tip 1.43, both pins |
| 15 | Engrave recto 0.060 band line (RECTO TRACE_060) | T43 | 1.640 |
| 16 | Engrave recto 0.065 lettering (RECTO TRACE_065) | T43 | 1.635 |
| 17 | Engrave recto 0.185 bold lettering (RECTO TRACE_185) | T43 | 1.515 |
| 18 | Engrave recto 0.145 boss mark (RECTO TRACE_145) | T43 | 1.555 |
| 19 | Chamfer recto edge 0.15 | T43 | 1.45 |
| 20 | Spiral slots through the web, centrelines, 400/150 | T20 | 0.55 |
| 21 | Face finish −0.15 | T45 | 1.70 |
| 22 | Window through, LAST | T20 | −0.05 |

The depths in both tables were checked in the posted G-code on 2026-12-08 (OP1 08 again after its rebuild,
OP2 15–18 when they were added). OP2 15–18 are copies of OP1 07 (trace, axialOffset 1.70 − depth); the old 15–18
were renumbered 19–22.

### Pocket numbers in the model

| Item | Value |
|---|---|
| Wall | R36 about the spring centre (19, 32.48) |
| Seat step | R36.5 |
| Pins | on R38 |
| A, round Ø2 | (53.7147, 47.936) |
| B, blade 2.00 × 0.70 | (54.233, 18.2449) |
| Pin to wall | 1.0 |
| Pin to seat step | 0.5 |
| Levels | top 1.68, seat 0.48, glue 0.40, pin tops 1.63 |
| Window | R40, with the rim ledge 1.5 |

## Open issues, in order

1. **DONE (2026-12-08 evening).** The interrupted script had finished: `VERSO FILLS` 615 curves, OP1 08 valid; the
   document was only unsaved, now saved. Posted OP1 08 and ran `vcarve_check.py`: 147.0 of 154.5 mm² cut (was
   41 of 158), no overcut. Still missed: slivers < 0.1 wide (5.6 mm² in ~570 pieces), the 0.61 centre dot of the QR
   alignment pattern at (41.49, 27.67) (not cut at all) and the tip of a small fill at (7.2, 49.6). Told Gabriel;
   a possible fix for the dot is a T43 spot at its centre, 0.30 deep. History below.
   **The script that was interrupted.**
   - What it was doing:
     - deleting and rebuilding the curves of `VERSO FILLS` from the new `cam_engrave.py` output (615 segments);
     - regenerating OP1 08;
     - saving;
     - re-posting.
   - Gabriel stopped it mid-run, so it may have run in part. Check:
     - `VERSO FILLS` curve count: 615 means new, 1218 means old, anything else means partial;
     - OP1 08's toolpath state;
     - whether the document is modified.
   - If the sketch is partial, rebuild it from `cam_engrave.py` output, regenerate 08 and save.
   - Why the rebuild:
     - With the old sketch, Fusion's engrave carved the *light* holes inside the QR instead of the dark modules (117 of 158 mm² missed).
     - Cause: QR modules meet at corners. The loops touched at single points, and Fusion chains within 0.01 mm.
     - `cam_engrave.py` now shrinks the full-depth fills by 0.006; the loops are now ≥ 0.018 apart.
     - Whether this fixes it is **not verified**.
   - A cheap check, without a simulation:
     - Post OP1 only.
     - Compare the cut area with the fill area (`vcarve_check.py`: union of discs of radius = depth along the cutting moves below the face).
     - Or ask Gabriel to look at the toolpath on screen.
2. **QR depth (asked Gabriel 2026-12-08, no answer yet).** With the cap at −1.0, the QR finder centres (1.8 × 1.8) carve to 0.91 deep.
   - Under them the recto is in the ripple field (≥ 1.58), so about 0.67 is left.
   - Tell Gabriel. Optionally cap at 0.6, which leaves a small flat in the finder centres; that is fine for a QR.
3. **DONE: `CAM.md` describes the ring method. Fills over the pocket (decision of 2026-12-08, method changed).**
   - The first version put the whole merged QR into one capped engrave op. It left 14% of the QR uncut.
   - Now:
     - only the fills within the pocket + 0.3 mm are capped;
     - they are cleared flat at 0.15 by V traces on offset rings (0.15 in from the edge, 0.15 apart; OP1 09);
     - the rings reach 0.3 past the split, so the full V-carve's shallow edge along the split is cleaned up too;
     - the area over the pocket is 5.1 mm².
   - `CAM.md` still describes the capped V-carve. Its decision paragraph needs this update.
4. **DONE: OP2 15–18 (see the table).** The boss is at the full 1.70 (ray on the model; the ripple starts at r 14.2),
   so 18 is at 1.555. Original note:
   - `RECTO TRACE_060`: the band line at y 15.58.
   - `RECTO TRACE_065`: lettering at y 5–6.
   - `RECTO TRACE_185`: bold lettering at y 8.6–11.9.
   - `RECTO TRACE_145`: the mark on the flexure boss at (19, 32.5).
   - To build:
     - OP2 trace ops with T43, 300/300, axialOffset 1.70 − depth, placed before 15 (chamfer recto edge).
     - Check the boss top height before setting 145's offset: `build_alu.py` seems to leave the boss at 1.68 (−skim). If so, use 1.68 − 0.145.
5. **Pin-to-wall clearance (asked Gabriel 2026-12-08, no answer yet).**
   - The 1.0 gap is cut with the Ø1 T10, an exact fit.
   - The pin contour notches the seat about 2 mm at each pin, down to glue level.
   - Not yet raised with Gabriel. Ask whether he has a Ø0.8 or Ø0.5 end mill.
6. **Board measurements (Gabriel will measure; then test and adjust):**
   - thickness at the joint edge;
   - the two hole diameters;
   - width between the rims.
   - **Written: `fusion_board_update.py`** (dry run by default; notes in `CAM.md`). Pins take **+**(pin_d − 2)/2
     (positive leaves a bigger pin; the minus sign below was wrong). With the nominal Ø2.10 holes the
     `hole_min − 0.06` rule gives Ø2.04 pins, not the Ø2.00 cut now. Original note:
     - set `board_t`, `hole_min` and `rims_w`;
     - set stock to leave on OP2 09/10 (pins: −(pin_d − 2)/2) and 11/12 (wall: −wall_off);
     - if the STEP is rebuilt (`build_alu.py --board-t`), re-import it and re-point the setup models.
   - Expect small nicks at the pins if pin_d > 2.
7. **Fit gauge CAM** (`hybrid_card_revA_fit_gauge.step`, the pocket alone at x ≥ 37). Proposed, not built:
   - one setup on scrap;
   - reuse OP2 04–14 and 18 with the same sketches.
8. **DONE: both NC programs now write to `C:/Users/gabri/Desktop`; they post whole setups, so OP2 15–18 are in.**
   - They exist and are set to the Grbl post from the local library. Their output folder is the session scratchpad.
   - Gabriel posts himself and said not to bother. If you keep them, set the folder to `C:/Users/gabri/Desktop` as for Card v4.
9. **Housekeeping: DONE (sketch deleted, all ops still valid; `CAM.md` updated; memory note updated).**
   - Delete the unused `CAM RIPPLE_AREA` sketch.
   - Finish `CAM.md`'s "This card" section from this file.
   - Update the memory note.

## Things learnt about the Fusion API here

- **Chain side** depends on the first edge's direction and the tool axis:
  - OP1 (Z flipped): reversed = inside.
  - OP2: normal = inside.
  - Pick by feed length: outside is the longer path.
- **Pockets with islands:** use one sketch holding the outer loop plus the islands, with `SketchSelection` AllLoops +
  `StartInsideSideType`. Chain selections cleared whole areas (24–29 m of feed).
- **Default to override:** Fusion defaults `useStockToLeave` to true with 0.5. Set it explicitly.
- **Heights:**
  - Feed height must be below the retract height: feedHeight_offset 0.2, retract 0.4, clearance 1.6.
  - Trace, engrave and face ops also need `feedHeight_mode 'from stock top'` or a 0.2 offset.
  - Use `rampClearanceHeight` 0.15 and vertical lead radii 0.
- **Chamfer2d** uses `chamferWidth` / `chamferTipOffset` (not `chamfer_width`).
- **Pin chamfer:** a chain on blade B gave nothing. A sketch selection with AlwaysOutside works.
- **3D parallel (ripples):**
  - The boundary is `machiningBoundarySel`, with containment 'center'.
  - Islands are honoured by the passes. The stay-down links are gouge-checked against the model only, so they dipped into the locating hole (the pin isn't in the model). `stayDownDistance` 1 mm fixed it.
  - The first R37.5 boundary let the ball dive into the not-yet-cut pocket near the wall (up to 0.4 deep at 2000 mm/min). Hence CAM RIPPLE AREA 2:
    - the box y ≥ BAND_Y − 1.5;
    - minus the pocket and the R13 recess;
    - minus the hole R1.6, joined to the outside by a 0.02 slit;
    - it also covers the top rim, which carries ripples in the model.
- **Engrave strategy:**
  - The top is 'from contour'.
  - A bottom limit just clamps Z, so wide areas keep an uncut middle.
  - Touching loops confuse the region (open issue 1).
- **API quirks:**
  - `cam.setups.itemByName` raises when there's no match; loop instead.
  - `itemByProductType('DesignProductType')` failed once after a Fusion update; use `activeProduct` as a fallback.
  - `modelOrientation` flips did nothing; use `wcs_orientation_mode 'axesZX'` with axis selections and flips.
- **Sketch creation:**
  - About 30 ms per line with `isComputeDeferred`. Keep each script under about 3000 lines and ~60 s.
  - Simplify polylines first (shapely `simplify(0.003)`).
- **Checking without a simulation:** post the setup and parse the G-code per op (min/max Z of cutting moves, X/Y extents, low points mapped to model coordinates). It caught all the problems above.

## Decisions so far (Gabriel)

- Option 2: cap the verso QR depth over the ledge at 0.15. It is now done as a flat 0.15 clear, see issue 3.
- One card only, with the same locating ear as Card v4 (reuses the spoilboard holes). T40 is fine for the recess.
- He'll measure the PCB later, then tests and adjustments.
- Save as you go. Quick MCP check first, every time. Nothing resource-intensive unless needed.
