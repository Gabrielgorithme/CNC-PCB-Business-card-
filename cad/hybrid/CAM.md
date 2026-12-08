# CAM, aluminium half, rev A

Fusion document: `Hybrid card revA - CAM` ("Business card" project). Post: Grbl, same as the first card.

## What the first card did (Card v4, read 2026-12-08)

Read-only survey of the Fusion document `Card v4`. Its design is a direct-modelling import (no timeline); every
toolpath runs on hidden sketches named `CAM ...`, `VERSO TRACE_xxx`, `RECTO TRACE_xxx`, `VERSO FILLS`.
Its model frame is the verso's: X is mirrored compared with this card (its card hole is at x 80.6, here at 5.0).

### Tools (document library)

| T | Tool | Used for |
|---|---|---|
| T45 | Ø4 bull nose, R0.5, 3 fl, 12 flute length | facing (the ops are still *named* T60) |
| T60 | Ø6 flat, 3 fl | not used any more |
| T20 | Ø2 flat, 3 fl, 6 flute length | holes, spring recess, part-off, ear trim, spiral slots |
| T43 | Ø4 chamfer mill, 90° (45° half angle) | V-engraving, V-carve fills, edge chamfers, deburr |
| T31 | Ø3 ball | ripples, scallop comparator |
| T10 | Ø1 flat | not used |

All at 24 000 rpm (part-off 22 000), coolant flag "flood", tolerance 0.01 (engraving 0.005).
Retract +0.4, clearance +1.6.

### Stock and work holding

- Blank 100 × 60 × 2.0 (fixed box), card 5 from the left, 1 from the front; 0.15 to face off each side.
- OP1 WCS: stock top, corner "top 1", Z down the model's -Z (verso up).
- **The ear.** A lobe R3.3 outside the card's edge, on the card's centre line (y = 26.99), 2.2 beyond the edge,
  with a Ø3.05 hole. OP1 helix-mills the card hole and the ear hole Ø3.05 *through the card into the spoilboard*,
  then parts off card + ear. The card is flipped about the long axis (y = 26.99): the ear hole stays where it was,
  so its spoilboard hole is reused; only the card hole moves. "OP2 prep" mills that one extra pin hole (Ø3.05, 4 deep)
  in the spoilboard. OP2 sits on two Ø3 pins, 82.8 apart, then trims the ear off.

### OP1, verso (in order)

| Op | Strategy | Tool | S / F / plunge (mm/min) | Depths | Stock to leave |
|---|---|---|---|---|---|
| Face rough | face | T45 | 24k / 1500 / 300, ramp 1000 | -0.12, stepover 2.8 | 0 |
| Spring recess | pocket2d | T20 | 24k / 1400 / 600, helix | -0.80 from stock top, 0.35 steps, finish step 0.05, stepover 0.9 | 0 |
| Holes Ø3.05, card + ear | pocket2d | T20 | 24k / 900 / 450, helix 3° | through + into spoilboard, 0.5 steps, stepover 0.4 | 0 |
| Part off card + ear, rough | contour2d | T20 | 22k / 900 / 200, profile ramp | to stock bottom, 0.4 steps | +0.10 radial |
| Part off, finish wall | contour2d | T20 | 22k / 900 / 200 | one pass, -2.00 | 0 |
| Deburr | deburr | T43 | 24k / 2000 / 600 | | |
| Engrave 0.050 / 0.075 / 0.100 | trace | T43 | 24k / 300 / 300 | axial offset -depth on centre lines | 0 |
| V-carve fills (QR, arrows) | engrave | T43 | 24k / 300 / 300 | 0.35 steps | |
| Chamfer edge 0.15 | chamfer2d | T43 | 24k / 1200 / 400 | width 0.15, tip offset 0.1 | 0 |
| Scallop comparator | trace | T31 | 24k / 2000 / 600 | axial offset -0.04 | |
| Face finish | face | T45 | 24k / 1500 / 300 | -0.15 | 0 |

### OP2, recto (stock from OP1, WCS on a picked point)

| Op | Strategy | Tool | S / F / plunge | Depths | Stock to leave |
|---|---|---|---|---|---|
| Face rough | face | T45 | 24k / 3000 / 300 | -0.12 | 0 |
| Ripples | parallel | T31 ball | 24k / 2000 / 600 | to -0.31, stepover 0.10, tol 0.005 | 0 |
| Spring recess | pocket2d | T20 | as OP1 | -0.80 | 0 |
| Trim ear, rough / finish | contour2d | T20 | 24k / 900 / 200 | -1.85, 0.4 steps / one pass | +0.10 / 0 |
| Deburr | deburr | T43 | 24k / 2000 / 600 | | |
| Engrave 0.050 / 0.075 / 0.100 / 0.200 | trace | T43 | 24k / 300 / 300 | sketches at Z0, axial offset = 1.70 - depth | |
| Chamfer edge 0.15 | chamfer2d | T43 | 24k / 1200 / 400 | -0.15 | |
| Spiral slots through the web | trace | T20 | 24k / **400 / 150** | centrelines, 0.25 steps | |
| Face finish | face | T45 | 24k / 3000 / 300 | -0.15 | |

OP2 prep (spoilboard pin hole): pocket2d T20, 24k / 600 / 300, 0.5 steps, 4 deep.

Multi-card variants: PLATE A (8 cards) and PLATE B (10 cards) OP1 on 300 × 200 × 2 plates, the same ops one per card;
OP2 x4 and OP2 x10 are component patterns of OP2 on pins, with a prep setup milling the pin holes (2D contour T20,
600 / 300, 2.5 deep). OP2 x10 is not used as a reference (Gabriel: its operations were already wrong; Fusion
itself reports them valid, so the fault is in what they cut, not in the toolpath state).

**Correction (Gabriel):** the spring recess should have been cut with a 4 mm end mill, not T20. Here it is.

## This card

### Verso engraving over the ledge

Measured on the B2 mock-up (`engrave.py` geometry, 90° V, depth = half width):

- Lines over the ledge are at most 0.14 wide: 0.07 deep, which leaves at least 0.33 under the glue land. No change.
- The QR's right-hand edge sits on the joint. 5.2 mm² of its fills lie over the ledge (x 53.9 to 55.0,
  y 23.8 to 41.2), 3.8 mm² of them over the dry seat band. A full V-carve there reaches 0.36 deep, which would leave a
  0.04 foil under the glue land that the pocket floor cut would tear into burrs on the seat.
- **Decision (Gabriel, 2026-12-08): cap the V-carve at 0.15 over the ledge only** (at least 0.25 left).
  How it is cut: the fills more than 0.3 from the pocket are V-carved to full depth (`VERSO FILLS`); the fills within
  pocket + 0.3 are cleared flat at 0.15 with the same V tool, traced on offset rings (`VERSO FILLS LEDGE`, 5.1 mm2
  over the pocket). A capped V-carve was tried first and left the middle of the merged QR areas uncut.
  Generated by `cam_engrave.py`.
- The full-depth fills are shrunk by 0.006 so no two loops touch (QR modules meet at corners and Fusion chains within
  0.01; with touching loops the engrave cut the light modules instead of the dark ones). Checked in the posted OP1 08
  (`vcarve_check.py`): 147.0 of 154.5 mm² cut, no overcut. Left: slivers under 0.1 wide along the edges (5.6 mm² over
  ~570 pieces), the 0.61 centre dot of the QR alignment pattern (41.5, 27.7) and the tip of a small fill at (7.2, 49.6).
- Deepest point 0.91 below the verso (finder centres, bottom capped at 1.0 from the contour); the recto there is in the
  ripple field (≥ 1.58), so about 0.67 is left.

### Recto engraving (OP2 15–18)

T43 traces, 24k / 300 / 300, axial offset 1.70 − depth from the sketches at Z 0, before the recto edge chamfer and the
face finish (same order as the verso): 15 band line 0.060 (y 15.58), 16 lettering 0.065, 17 bold lettering 0.185,
18 the mark on the flexure boss 0.145. The boss stays at the full 1.70 (the ripple starts at r 14.2, the boss is
r < 4.8). Cut Z and X/Y extents checked in the posted G-code.

### When the board is measured

Run `fusion_board_update.py` through the Fusion MCP (dry run first): it sets `board_t`, `hole_min`, `rims_w` and
`pin_d` = hole_min − 0.06, and the radial stock to leave on OP2 09/10 (pins, +(pin_d − 2)/2) and 11/12 (pocket wall,
−(rims_w − 47.42)/2). The pocket depths follow `board_t` through the `PL_*` planes. With the nominal Ø2.10 holes the
rule gives Ø2.04 pins (Ø2.00 is cut now). The 1.00 pin-to-wall gap is cut with the D1, so bigger pins leave nicks.

Where the CAM stands, op by op, and what is left: `CAM-HANDOFF.md`.
