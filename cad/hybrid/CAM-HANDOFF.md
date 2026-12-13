# CAM handoff, aluminium half, rev A (2026-12-09)

State of the Fusion CAM for the hybrid card's aluminium half, written for the next agent picking it up.
Repo copy `cad/hybrid/CAM-HANDOFF.md` on `claude/cam-revA` synced 2026-12-10; edit both.
Other references:
- Survey of the first card and the QR decision: `cad/hybrid/CAM.md`.
- Engraving geometry: `cad/hybrid/cam_engrave.py`.

## DONE 2026-12-13 17:00: OP2 roughing clears less of the window slug (Gabriel: "why waste so much time doing adaptive clearing" in the window)
- **Cause:** the island in CAM WALL + PINS (05, 07) and CAM SEAT STEP + PINS (06, 08, 13) is the window offset 3.5 mm inward (R43.5, y 8.18 / 45.8), closed at x 82.5.
  - The D4 with 0.15 radial stock cannot fit the 3.5 mm end strip.
  - So the geometric-rest D2 op 07 cleared all of it: 1.6 min per card, 87 % of its path inside the window.
- **Now:** island closed at x **83.4**, so the end strip is 2.6 mm: still cleared, but faster. Band elsewhere unchanged at 3.5 (5.0 mm channel next to the 1.5 mm seat strips: D4 + 2 x 0.15 fits).
- **The end strip has to stay cleared.** 22 (window through, top "from contour" = glue plane) and 21c follow the window loop. Fusion re-closes the loop through x 86 even when that line is left out of the chain, so with an uncleared end the tool would go into the slug end and ear with about 1.2 mm of stock above its first level.
- **Tried and reverted:**
  - Keep-out open to the card end: 07 drops to 0.22 min per card. But 22 then needed "from stock top" (+10.6 min per plate, mostly air passes), and deleting the x 86 window line broke the chains of 04 (x8) and 22.
  - A 2.6 mm offset everywhere: the D4 + stock no longer fitted the side channels, so 07 got slower.
- **Re-picked after the sketch edits:**
  - 04 island (x10 and x8): CAM WALL + PINS keep-out, 7 curves. 04 had re-chained onto CAM BLANK (x10) or an open chamfer-window chain (x8; 188 min). Now 0.11 min per card as before.
  - 22 chain: re-seeded on the CAM WINDOW (glue plane) bottom line. Same loop, levels and side as before; only the entry point moved, onto the arc inside the cleared band.
  - 21c: no longer includes the x 86 end line (in air or ear); the rest is identical.
- **08:** top back to "from contour" +0.11. Gabriel's sim shows it barely takes material. My load-check prototype disagreed, but its stock model is not trusted (see FusionSkills/CAM-Load-Check/BRIEF.md).
- **Result** (feed-based estimate from the posted files):
  - x10: 183.4 -> 179.2 min (Fusion: 173.6);
  - x8: 147.4 -> 144.1 min.
  - Changed ops in x10: 02 (time unchanged), 04, 05, 06, 07, 08, 21c, 22. All other ops are byte-identical.
- **Posted:** nc/2_hybrid_revA_OP2_x10.nc, nc/21_hybrid_revA_OP2_x8_noB1B2.nc.
- **Open:** a dedicated op for the end strip (D2 slot along x 85 from the stock top, 0.25 steps, before 22), with the keep-out opened to the end. Expected about another 1 min per card. Not done; ask Gabriel.

## DONE 2026-12-13 15:15: OP2 06 glue land rough no longer cuts 1.23 deep in one pass (Gabriel: "way too aggressive")

Cause: 05 does not clear the glue-land area, so the material there is still at the 04 floor (model top -0.07 = WCS -0.22); 06 had top height "from contour +0.11", so its multi-depth (max 0.35) made a single pass and took the whole 1.23 mm at 40 % stepover on 45 % of its moves. Fix (OP2 x10 and OP2 x8): 06 top height = 04 bottom ("from surface top" -0.07), nothing else changed (T40, stepover 1.6, 1500 mm/min, max stepdown 0.35 even): levels -0.527 / -0.835 / -1.143 / -1.45. Check on the post with the stock simulated as 06 cuts: axial depth 0.31 on 99 % of moves, peak 0.41. 06 now 41.8 s per card; OP2 x10 177.3 min, OP2 x8 141.8 min. Both reposted.

## DONE 2026-12-13 15:00: smoothing on adaptive ops; OP2 x9 -> x8 (no B1, B2)

- Smoothing (fit arcs) turned on for every adaptive op: OP2 03, 05, 07 in OP2 x10 and the copy (OP1 02 already had it). Tested first on temporary copies: OP2 lines 1,046,567 -> 589,717 (56%), depths unchanged, time unchanged (172.1 min). Not applied to the ripples (02: 60% of lines, but arcs in G18/G19 planes and Z within 0.014 mm at 99%, needs a test card) nor to engravings (corners moved up to 0.05 mm). User default not set (screen control declined).
- OP2 x9 -> OP2 x8 (Gabriel): B2 (front row, 2nd from left = station F2, occurrence `...1:2`) removed from the component pattern. Stations F3-F5 then B5-B1. Posted `nc/21_hybrid_revA_OP2_x8_noB1B2.nc` (the `_x9_noB1` file is now stale), Fusion estimate 137.6 min, 530k -> about 470k lines. Check: 8 cards, front row starts at machine X 143.1, 192 of 224 blocks identical to OP2 x10, stock-based 02/03/05/07 re-planned; deepest cut -1.850. In this setup 21c sits after 13 (T43 group), as found in the document: 7 tool changes instead of 9.

## DONE 2026-12-13 10:40: OP2 x9 without B1 (Gabriel's naming: B = front row, B1 = front-left = OP2 station F1)

- Setup "OP2 x9 - Recto, no B1 ..." (program 21), posted as `nc/21_hybrid_revA_OP2_x9_noB1.nc`, Fusion estimate 155.4 min. Copy of OP2 x10, ops unnested, component pattern: source = card occurrence `...1:1` (F1) NOT kept, targets `...1:2`-`1:10` = F2-F5 (+57.48 mm per station along model +Y) then B5-B1 (180 deg about model (-1.75, 141.95)), order by operation. 9 tool changes as x10.
- Gabriel had moved OP2 x10 to the end (its stock now comes from OP1 x10 step 2) and is reworking OP1 x10 (second pattern in step 2, NC programs 14-21): left untouched. So OP2 x9 gets its own stock source, placed just before it: "OP1 step 1 copy" + "OP1 step 2 copy" (one-card OP1, do not post).
- Check against a fresh post of OP2 x10 (`nc/_check/check_OP2_x10_now.nc`, scratch): the front-left station is the one missing; 216 of 252 blocks identical; 02, 03, 05, 07 (stock-based) re-planned with identical extents and depths (within 0.001); deepest cut -1.850.

## DONE 2026-12-12 20:50: OP1 09 (VERSO FILLS LEDGE = the QR modules over the pocket, flat 0.15, all 91 curves inside the QR frame) moved from step 2 to step 1, right after 08 QR fills, on the one-card and x10 setups (Gabriel). No other step-2 geometry lies inside the QR frame. Check: 09 cut points identical to before, every other block identical, same tools (step 1 T20/T45/T43, step 2 T40/T20/T43/T31/T45). 1a 7.5, 1b 11.3, 11a 73.8, 11b 104.5 min.

## DONE 2026-12-12 17:25: OP2 facing 01/21 feed 3000 -> 1500 mm/min, same as OP1 (Gabriel). 56.4 s per card each; OP2 x10 estimate 172.4 min. Full check of all five programs before this: op order, instance counts, depths, extents, rapids all as intended.

## DONE 2026-12-12 17:10: facing limited to card + ear on the one-card OP1 too

Gabriel's change on the x10 (found in the document): sketch `CAM FACE OUTLINE OP2` stretched in X from 85.60 to 92.87 (the ear reaches 91.11), and selected as stock contour on OP1 x10 01 (face rough) and 12 (face finish). Reading: with part-off first, only card + ear are parts, so facing the skeleton is wasted time; and the ear must be faced with the card, or it stays 0.27 proud of the verso and the card rocks on it in OP2 (verso down on the bed). Applied to OP1 step 1 01 and step 2 12 (one card; they faced the whole 60 x 100 blank before): 91.7 -> 78.4 s each. Post check: facing extents relative to the part-off path identical to the x10 card (ear end covered 2.5 past the part-off path). OP2 01/21 are not affected: they use a silhouette selection (card outline from the model, no ear); despite its name, the sketch is now used only by the four OP1 facing ops. All setups regenerated, reposted: 1a 7.3, 1b 11.6, 2 163.6 (stock from the one-card OP1 now without faced skeleton), 11a 71.6, 11b 106.7 min.

## DONE 2026-12-12 15:00: vertical edge break at the top-right pocket corner (Gabriel; missed in the 2026-12-11 edge breaks)

Edge: where the top pocket wall (y = W - RIM = 50.80) meets the card's right end (x = 85.60), from the seat land (Z 0.48) up through the recto. 45 deg flat 0.15 x 0.15. The bottom-right twin (85.60, 3.18) was not asked for and is left sharp.
- Source: `build_alu.py` (`CORNER_X/Y`, triangular prism from z_seat), `cam_sketches.py` (`CAM CORNER FACET`). Removed volume 0.0121 mm3; fit checks unchanged (interference 0, pins 0.050, glue land 0.080). Engraved body 13515 faces (was 13514). `hybrid_card_revA_alu.step`, assembly and fit gauge STEPs rebuilt.
- Assembly: body swapped as before, 4397.0246 -> 4397.0125 mm3 (-0.0121), bbox unchanged, 0 interferences / 11 bodies, saved. OneDrive `alu_revA/`: previous STEP kept as `hybrid_card_revA_alu_engraved_old-no-corner-facet.step`.
- CAM: new OP2 op `12b Corner facet 0.15 ... - T10` (template copy of 12: T10 D1, 2D contour, 24000 rpm, 600 mm/min, one pass full depth, bottom from contour on PL_SEAT = seat land). Sketch `CAM CORNER FACET - T10 CENTRE LINE` on PL_SEAT = facet line offset 0.5 to the air side, compensation off (computer compensation put the tool on the metal side whatever the side setting, and only the first chain segment is machined, so segment 1 runs past the facet end). Placed after 12, before 13 (T10 group, no extra tool change). Check on the post: 10 instances, tool centre 0.501 from the facet line on the air side, Z -1.370 (= seat 0.48), 0.7 s per card. The CAM body (Body1) is not modified: like the other edge breaks, it exists only in the toolpaths.
- Adding the sketch invalidated OP2; regenerated. 240 of 270 blocks identical to the 14:15 post; 03, 05, 07 (adaptive) re-planned with identical depths and extents. Fusion estimate 165.9 min, 9 tool changes.
- 15:15, CAM body updated too (Gabriel): Body1 in `Hybrid card revA - CAM` now carries the 2026-12-11 edge breaks and this corner facet, cut by a Combine (cut) feature "Edge breaks 0.15 (2026-12-11) + corner facet (2026-12-12), from build_alu.py" with the 6 solids of `build(no breaks) - build(current)` (OneDrive `alu_revA/cam_edge_breaks_removed.step`). Body1 kept (same body, setups and face selections intact): 4442.1072 -> 4437.0581 mm3 (-5.049, the assembly body lost 5.00 + 0.012 for the same features). All setups regenerated, warnings unchanged, no errors, all reposted. Against the previous posts every block is identical except OP1 08 QR V-carve (re-planned, same depth and extents) and OP2 02 ripples (follows the model, now sees the chamfers; same depth and extents).

## STATE 2026-12-12 14:15: verso order changed to "rough, paint, settle, finish" (Gabriel)

Why: on the scrapped x9 plate the skim erased the 0.05 engravings after the paint pause (plate lifted > 0.2 mm, worst at the left end: A1 and B2). The cards are now parted off first so any lift is card-scale, the heavy one-sided cut (face rough) is done before the pause, and everything with a 0.05 tolerance is cut and skimmed after it in one session. Only the QR spans the pause (90 deg V: module width changes by 2 x the lift). This overrides "part-off last" for these OP1 setups only (Gabriel's decision).

OP1 setups (1 card: programs 1a / 1b; x10: 11a / 11b), same toolpaths as the 11:00 state, reordered:
- Step 1: 04 part-off rough, 05 part-off finish, 01 face rough, 08 QR fills, QR dot, 06 QR outline. Then paint the QR (acetone-based car paint, applied locally) and let it dry. Tools T20, T45, T43.
- Step 2 (stock from step 1): 02, 02b recess, 03 holes, 06 engravings without QR outline, 07, 08 arrowheads, 09, 10, 10b, 11, 12 skim. Tools T40, T20, T43, T31, T45.
- OP2 x10 unchanged (post byte-identical).

Posts in OneDrive `CNC-PCB Version/nc/`: `1a_..._step1_partoff_face_QR` 7.7 min, `1b_..._step2_engrave_skim` 11.8 min, `11a_..._x10_step1_partoff_face_QR` 68.7 min, `11b_..._x10_step2_engrave_skim` 105.6 min, `2_hybrid_revA_OP2_x10` 166 min. The morning's four OP1 files are in `nc/_old_order_2026-12-12_morning/`. Checked: all 17 (1 card) / 170 (x10) op blocks point-for-point identical to the morning posts, every x10 op on 10 cards, through cuts at -2.000.

Open points: the QR outline (0.05 deep) still spans the pause with the QR, as Gabriel grouped it; the recess (02) is cut after the pause, right before the engravings - it could move to step 1 if paint can be kept out of it. Untested: face rough and recess roughing on cards held only by their own tape patch.

## STATE 2026-12-12 11:00: document cleaned up (the x9 plate was scrapped, warped > 0.2 mm)

`Hybrid card revA - CAM` now holds 5 setups, in this order (each stock chains from the one above it where noted):
1. "OP1 step 1 - QR" (1 card, program 1a, fixed 60 x 100 x 2 blank, WCS ear hole / blank top): 01 face rough, 02, 02b, 03 holes, 08 QR fills only, QR dot, 06 QR outline only. Then paint the QR and let it dry.
2. "OP1 step 2 - rest" (1 card, program 1b, stock from step 1): 06 without QR outline, 07, 08 arrowheads only, 09, 10, 10b, 11, 12 skim, 04, 05 part-off. In the old combined OP1, 05 (part-off finish wall, through) sat right after 03, i.e. the card was freed before engraving; here 04 then 05 are last, as in x10 (Gabriel's part-off-last rule) - move 05 back if that was deliberate.
3. "OP2 x10" (program 2, stock from OP1 step 2, WCS PL-06 / stock top): unchanged; untick Pattern3 for one card at F1. Post identical to the 2026-12-11 16:20 one.
4. "OP1 x10 step 1 - QR" (program 11a, 300 x 200 x 2 plate, grid 59.58 x 93.2 centred, stock offsets 4.05 / 9.4, WCS plate front-left corner / plate top).
5. "OP1 x10 step 2 - rest" (program 11b, stock from x10 step 1).

Deleted: OP1 (combined), OP1 x10 (combined, 60 x 100 grid), all OP1 x9 setups (combined, steps, current plate, test B2), OP1 copy, OP2 x8, FIT GAUGE, PREP, OP1R; card occurrences `...1:10`-`1:25` (only `...1:1` left); the 6 NC programs left empty. NC programs now: NCProgram7 (OP2 x10, "2") + `1a`, `1b`, `11a`, `11b` (Grbl, output to the Desktop like NCProgram7). Fusion version history has the earlier state.

Posts in OneDrive `CNC-PCB Version/nc/` (the files in `nc_x10/` are history): 1a 7.9 min, 1b 11.7 min, 2 166 min, 11a 68 min, 11b 107 min. Checked: every OP1 op identical to the combined OP1 except the split 06 (same path) and 08 (V-carve passes re-planned: same cut area and max depth, depth within 0.036 mm); x10 steps card-for-card identical to the verified x9 steps (08 QR within 0.035 mm), plus the front-left card; OP2 x10 identical.

## DONE 2026-12-11: batch of 10 (OP1 x10 plate, OP2 x10 on the bed pins), edge breaks in Fusion (CAM + assembly), op 16 depth fix

Batch programs (posted to OneDrive `nc_x10/`, grbl.cps):
- `11_hybrid_revA_OP1_x10.nc`: new setup "OP1 x10 - Verso, 300x200x2 plate, 5x2 cards". Fixed box 300 x 200 x 2, WCS = plate front-left corner, plate top. 15 ops copied from OP1 (selections re-applied); faces 01/12 limited to a 60 x 100 cell per card (`CAM CELL OP1` sketch). Linear pattern (Pattern1): 5 x 60 mm along machine X, 2 x 100 mm along machine Y, order by operation. Part-off (04, 05) last. Fusion estimate 182 min (single OP1 19.3 min).
- `12_hybrid_revA_OP1_x9.nc` (added 15:30): setup "OP1 x9", a copy of OP1 x10 with the front-left card removed (Pattern1 `keepOriginal` off; that card is the pattern source). Program 12, same WCS and stock. Post checked: every op 9 instances, no cut in the front-left 60 x 100 cell, part-off last, 7 tool changes. Fusion estimate 164 min.
  - 15:45, tighter and centred for wavy plate edges: grid 59.58 x 93.2 (card + ear outline 54.38 x 88.0, part-off slot 2.1 each side, 1.0 web between slots), stock offsets X 4.05 / Y 9.4 (Gabriel had set 3 / 4). Card outline to plate edge: 3.65 left/right, 9.40 front/back (was 0.6 / 5.0 and 1.0 / 11.0). Faces 01/12 use the card verso face as stock contour (Gabriel's change), so they stay within X 3.2-298.4. Post checked: 9 cards, no cut reaches a neighbour card. Fusion estimate 152 min. OP1 x10 still on the old 60 x 100 grid.
- 20:10, OP1 x9 split in two (Gabriel): the QR is painted and the drying time warped the plate, so the skim then erased the fine engravings (back-left and front column-2 cards of the plate in progress are scrap). The skim stays after the engravings (it deburrs them); the split only removes the drying time between engraving and skim. Small features that warping would spoil go to step 2.
  - New sketches (copies, originals untouched): `VERSO FILLS QR (step 1)` (596 curves, 54 profiles) + `VERSO FILLS ARROWS (step 2)` (19 curves, 5 arrowheads) from `VERSO FILLS`; `VERSO QR OUTLINE 050 (step 1)` (36 curves, the rounded frame x 36.28-56.33 / y 22.45-42.51) + `VERSO TRACE_050 4 without QR outline (step 2)` (1269) from `VERSO TRACE_050 4`.
  - `13_hybrid_revA_OP1_x9_step1_QR.nc` (setup "OP1 x9 step 1 - QR", program 13): 01 face rough, 02, 02b, 03 holes, 08 QR fills only, QR dot, 06 QR outline only. Then paint the QR, let it dry. Estimate 61 min.
  - `14_hybrid_revA_OP1_x9_step2_rest.nc` (setup "OP1 x9 step 2", program 14): 06 (TRACE_050 1-3 + 4 without outline), 07, 08 arrowheads only, 09, 10, 10b, 11, 12 skim, 04, 05 part-off. Estimate 96 min.
  - `15_hybrid_revA_OP1_x9_step2_CURRENT_PLATE_7cards.nc` (program 15): step 2 for the plate in progress (it had run everything up to T31 11, then the T45 skim started erasing): component pattern on 7 occurrences placed at the x9 grid (`...1:18`-`1:24`, translation 93.2 mm per row along model +X, 59.58 mm per column along model +Y), keepOriginal off, cards skipped: back-left (col 1 back) and front col 2; the 2 scrap cards are not parted off. Estimate 75 min.
  - Checked on the posts: every op on 9 (7) cards; step 1 QR/dot/outline toolpaths all inside the QR frame box, step 2 06/08 never inside it; 4 tool changes each; deepest cuts as before (-2.000 through-cuts). The combined OP1 x9 setup is left as it was.
- 2026-12-12 09:45, salvaging the plate in progress (Gabriel's naming: A = back row, B = front row, columns 1-5 from the left; x9 has no B1; scrap = A1 + B2; 7 good cards A2-A5, B3-B5 = program 15 as is):
  - `16_hybrid_revA_OP1_x9_TEST_engrave_B2.nc` (setup "OP1 x9 TEST B2", program 16): step 2 engravings only (06 without QR outline, 07, 08 arrowheads, 09) on scrap card B2, to check that the G54 still lines up the day after. Component pattern, target occurrence `...1:25` (B2 pose, +59.58 mm along model +Y), source not kept. Every op identical point for point to card B2 in program 14. 1 tool change (T43), about 7 min.
  - `17_PL06_access_ring_D14_machine_coords.nc` (hand-written, not from Fusion): if the test does not line up, a D14 ring through the plate above PL-06 (D2 T20, tool centre R6 round machine X84.64 Y44.98, 22000 rpm, ramp 200 / cut 900 mm/min, steps -0.6/-1.2/-1.8/-2.000 + one clean-up turn) so the 3D probe can reach the D7 bore. XY moves are `G53` (machine coordinates, independent of the plate G54); Z moves are G54 (Z0 = plate top); no block mixes the two. Lands inside B2 (8 mm clear of its outline) only if the plate G54 X is within -24.97..13.41 and Y within -44.42..27.58 (machine coordinates of the plate front-left corner): jog to G53 X84.64 Y44.98 first and look. After probing PL-06 at (Xm, Ym): shift G54 X/Y by (Xm - 84.64, Ym - 44.98).
- `2_hybrid_revA_OP2_x10.nc`: setup "OP2 x10" (was "OP2", renamed 2026-12-11 15:50) is patterned (stock still from OP1; untick `usePattern` on Pattern3 for one card at F1). Pattern2 = linear 5 x 57.48 mm along machine X (front row F1-F5); Pattern3 = circular 2 x 180 deg about `CAM AXIS OP2 x10 back row` (machine X155.43 Y102.49 = WCS X114.96 Y89.55 = model -1.75, 141.95), which gives the back row B1-B5 on HY-B*H / X10-P*E pins. Order by operation in both. Fusion estimate 166 min.
- 19:10, OP2 x9 -> OP2 x8 (Gabriel): B2 (occurrence `...1:17`) removed from the component pattern targets; stations F1-F5 then B5-B3; setup and pattern renamed, "OP1 copy" now the stock source for OP2 x8 (still directly before it). Posted as `21_hybrid_revA_OP2_x8.nc` (program 21; the old `21_hybrid_revA_OP2_x9.nc` is stale, left in place). In this setup 21c now sits after 19b (T43 group) instead of before 22, as found in the document (not changed by Claude): 7 tool changes instead of 9. Check: every block identical to an OP2 x10 block except one extra approach point at Z2 on the first 21c; deepest cut -1.85. Fusion estimate 132.5 min. Occurrence `1:17` (B2 pose) kept in the design, unused.
- 16:20, both OP2 setups (x9, x10): WCS origin moved to PL-06, the D7.00 3D-probe reference bore at machine X84.64 Y44.98, Z still the stock top, axes unchanged (X = model +Y, Y = model -X). New point in sketch `CAM WCS OP2 (PL-06 probe bore X84.64 Y44.98 + ear hole, stock top)` at model (55.69, 71.21, 1.85): uses the probed X10-P4E = machine X40.42 Y12.87 (spoilboard_holes.csv, 3D probe from PL-06; was 40.47 / 12.94), so the ear pin is at WCS X-44.22 Y-32.11. Reposted both; per op block the cut moved by exactly (-44.22, -32.11, 0) against the previous posts (03b only enters its rings at another point), i.e. -0.05 / -0.07 in machine coordinates. Machine extents X 11.23-299.53, Y 10.77-194.07; 9 tool changes each; estimates unchanged (x10 166, x9 149 min).
- `21_hybrid_revA_OP2_x9.nc` (15:50): setup "OP2 x9", program 21, stations F1-F5 then B5-B2 (B1 left out). Component pattern (`Pattern x9`): source = card occurrence `...1:1` (F1), targets = 8 extra occurrences of the same card component placed at the station poses in the CAM design (`...1:10`-`1:13` = F2-F5, translation 57.48 mm per station along model +Y; `...1:14`-`1:17` = B5-B2, 180 deg about model (-1.75, 141.95)), targets set by hand in that serpentine order, order by operation. Its stock is "from preceding setup", so the setup just before it is "OP1 copy - stock source for OP2 x9 only, do not post" (a duplicate of OP1). Check: every x9 op block is point-for-point identical to an x10 block, only B1 missing; 9 tool changes, deepest cut -1.85, single-card op times equal to OP2 x10. Fusion estimate 149 min (x10 166 min). Adding the occurrences invalidated OP2 x10 07/08/13/16; regenerated and reposted, extents unchanged.
- Checked on the posts: every op 10 instances, ops in setup order, 7 / 9 tool changes (same as one card), deepest cut = stock underside (OP1 -2.000, OP2 -1.850), no XY rapid below the stock top, OP2 inside machine X 11.3-299.6 Y 10.8-194.1; back-row features = front row rotated 180 deg about that point (checked on the pins and the window).
- OP2 faces 01/21 now use `CAM FACE OUTLINE OP2` (card bbox 0..85.6 x 0..53.98) as stock contour: they no longer spill onto the neighbouring stations or past X300; 47 -> 37 s each.

Edge breaks (`BRIEF-edge-breaks.md`):
- CAM: OP2 19a (pocket wall top, CAM POCKET WALL), 19b (recess rim + boss, CAM RECESS), 21c (window edge on the glue land, before 22, sketch `CAM CHAMFER WINDOW`, gaps at the pins: tool axis 2.60 from pin A and B); OP1 10b and OP1R 10b (recess rim + boss, verso). All T43, tip 0.15 below the edge.
- Assembly: `build_alu.py --engrave` re-run, swapped in as before (body `aluminium`, Aluminum - Satin). Fusion volume 4397.02 mm3 (was 4402.02: -5.00, brief expected about -6.75 on the unengraved body; part of the chamfer volume falls on engraving already cut), bounding box unchanged, 0 interferences across the 11 bodies. Saved. OneDrive `alu_revA/`: previous STEP kept as `hybrid_card_revA_alu_engraved_old-no-edge-breaks.step`.

Op 16 fix (found while checking the batch post):
- `RECTO TRACE_065` (sketch plane at model Z 1.70) had its 69 curves at sketch Z -1.70, i.e. on the card underside (the 2026-12-10 block above says Z 0: it was world Z 0). The trace followed them, so OP2 16 engraved 0.065 below the card bottom (WCS -1.915): into the bed. Curves moved +1.70 onto the sketch plane; OP2 16 now bottoms at -0.215 (0.065 under the faced recto). Cause: `fusion_engrave_update.py` maps points with `modelToSketchSpace(x, y, 0)`; on a recto sketch use Z = 1.70.

## DONE 2026-12-10: recto title MANUFACTURING -> HARDWARE in Fusion (CAM + assembly), and OP1R 06 for the caption. Brief: `BRIEF-engraving-text.md`

- CAM: `fusion_engrave_update.py` found 103 of 103 old segments in `RECTO TRACE_065`, deleted them and drew the 69 new ones in the same sketch (now 69 curves, x 25.27-39.88, y 5.18-6.33, Z 0). Saved.
- Ops on the changed sketches, all whole-sketch `SketchSelection`s (nothing re-picked): OP2 16 "Engrave recto 0.065 lettering" on `RECTO TRACE_065` (no copy in another setup); OP1 06 and OP1R 06 "Engrave 0.050" on `VERSO TRACE_050 1-4`.
- Regenerated OP2 16 and OP1R 06 only: both valid, no warnings; saved after generation. OP1 06 left as it was (valid since the caption change). Not posted.
- Assembly: engraved aluminium rebuilt (`build_alu.py --engrave`), swapped in as before (body `aluminium` in `aluminium_7075_engraved`, Aluminum - Satin). Fusion volume 4402.02 mm3 (was 4401.81), 0 interferences across the 11 bodies; recto reads HARDWARE next to the gold ENGINEER. Saved. OneDrive `alu_revA/`: previous STEP kept as `hybrid_card_revA_alu_engraved_old-title.step`.
- Mock-up: `B2_recto.jpg` and `B2_backlit.jpg` refreshed (see the commit).

## DONE 2026-12-10: new QR caption "SCAN - PORTFOLIO" in Fusion (CAM + assembly). Brief: `BRIEF-qr-caption.md` (superseded by `BRIEF-engraving-text.md`)

- CAM: `fusion_caption_update.py` found the 253 old segments (sketch 2: 53, 3: 53, 4: 147), deleted them and drew the 175 new ones in `VERSO TRACE_050 4`. Line counts now 1319 / 1219 / 1258 / 1305. Saved.
- OP1 06 "Engrave 0.050" is a Trace op (parameter `curves`, not `contours`) that selects the four `VERSO TRACE_050` sketches as whole-sketch `SketchSelection`s, so nothing was re-picked. Regenerated alone: valid, no warnings; saved after generation. Not posted.
- OP1R 06 "Engrave 0.050" selects the same four sketches; it was left out here and regenerated with the HARDWARE change (block above).
- Assembly: engraved aluminium rebuilt (`build_alu.py --engrave`), imported at the origin and moved into `aluminium_7075_engraved` as body `aluminium` (Aluminum - Satin kept); the old body and the import's empty component deleted. No joints or references in that document. Fusion volume 4401.81 mm3 (was 4401.67), 0 interferences across the 11 bodies. Saved. OneDrive `alu_revA/` holds the new STEP; the previous one is kept as `hybrid_card_revA_alu_engraved_old-caption.step`.
- Mock-up: `design/hybrid/generate.py b2` re-run in the cloud (rsvg-convert there); only `B2_verso.jpg` changed and was refreshed in the repo.

## STATUS 2026-12-09 17:30: section 1 done in Fusion (saved)

- 0.3 / 1a: OP2 already had `previoussetup` + continue machining (Gabriel had saved it). Nothing changed.
- 1b: the R2.2 relief arcs were already in all four sketches. OP2 04/11/12 wall chains were stale ("missing selections"); re-picked as a 10-curve chain from the bottom line, isReverted False. Posted 11: tool centre on R1.7 round both pins (edge at R2.2, 0.2 from the pin), Z 1.45/1.20/0.95/0.70/0.48. Posted 13: relief at R1.7 centre, Z 0.40.
- 1c: a 0.01 line gave "No contours". Now `VERSO QR DOT` holds a 0.03 line at (41.4875, 27.6675), chain selection, axialOffset -0.29: cone 0.58 + 0.03 = 0.61 in the 0.613 square. Op "Engrave QR dot 0.29 - T43" after OP1 08. Posted: X 46.298-46.327, Y 0.678, Z -0.44 (0.29 below the -0.15 face).
- 1e: every op valid, document saved after generation. OP2 07 warns that the Ø2 can't enter the reliefs: expected, T10 does them.
- Open: OP2 13 has useStockToLeave false and rolls the Ø1 round both pin islands at nominal size at Z 0.40, so it will shave any pin stock that 09/10 leave once the board is measured.
- Not done: repo copy / commit / push (no shell on the PC this session).

## 0. Start here

1. **Fusion was not running when this was written (2026-12-09).**
   - A PreToolUse hook (`~/.claude/hooks/fusion-precheck.ps1`) now blocks every `mcp__Autodesk_Fusion__*` call in about 1.5 s if Fusion360.exe is missing or not responding.
   - If you see "BLOCKED by fusion-precheck hook", tell Gabriel and make no more Fusion calls that turn.
   - The hook does not catch a dead MCP add-in inside a live Fusion. Gabriel has a tested timeout figure for that; ask him for it if it isn't in memory yet.
2. Run `fusion_mcp_read` queryType `activeCommand` first anyway. Open `Hybrid card revA - CAM` only if Gabriel has not.
3. **Gabriel's "continue rest machining" may be lost.**
   - He set OP2's stock to *from previous setup* with continue machining ticked (`job_stockMode 'previoussetup'`, `job_continueMachining true`).
   - The document was modified and NOT saved when Fusion went away.
   - Read those two parameters. If they are not set, set them (it's what he asked for), then save.
   - Tell him either way. If it was still there, say he had already done it.
4. Then do the work in section 1, in that order. Save after every changing script.

## 1. Gabriel's open request (2026-12-09), not started

His words: *"On the second setup you didn't tick "continue rest machining" so the stock transmits. Pin to wall gap:
I don't have one, Let's cheat and cut a little concentric arc to make room for a 1mm end mill. QR code: if it makes
it work better do it. Depth: cap if needed"*

### 1a. Continue rest machining: see 0.3

### 1b. Pin relief arcs ("pin to wall gap: I don't have one")

He has no end mill smaller than Ø1. Today the gap between each pin and the R36 wall is exactly 1.0, cut by the Ø1 T10: no clearance.

**The fix:** notch the wall with an arc concentric with each pin, so the Ø1 tool has room around the pin.

| Item | Value |
|---|---|
| Spring centre | (19, 32.48) |
| Wall | R36 |
| Seat step | R36.5 |
| Pins | on R38 |
| Pin A, round Ø2, centre | (53.7147, 47.936) |
| Pin B, blade (Ø2 circle with flats 0.70 apart, flats along X), centre | (54.233, 18.2449) |
| Relief, proposed | R2.2 about each pin centre: gap 1.2 = Ø1 tool + 0.1 a side |
| How far it goes into the wall | 0.2 deep, about ±2.2 along it |

Checked: blade B's nearest point to the wall is at a flat/arc corner, a little more than 1.0 away. The same R2.2 relief works for it.

**Steps:**
1. Add the relief arc (R2.2 about each pin centre) to these sketches. Trim the R36 wall arc between the two intersections, so the loop stays closed:
   - CAM POCKET WALL (PL_SEAT, z 0.48)
   - CAM WALL + PINS (PL_SEAT)
2. Add the same arc to the seat step sketches at glue level, against R36.5:
   - CAM SEAT STEP (PL_GLUE, z 0.40)
   - CAM SEAT STEP + PINS (PL_GLUE)

   The pin contour (OP2 09/10) already cuts a ring out to R2.0 round each pin at glue level, which notches the seat. Making it a drawn R2.2 relief keeps the glue land and the pin contour consistent.

   The pin-to-seat-step gap is 0.5, so the Ø1 tool can never pass there without the relief.
3. Re-apply the selections that use these sketches (see section 6, selection map):
   - **Chain selections, re-pick:**
     - OP2 04, a 12-curve chain;
     - OP2 11/12, a 12-curve chain on the wall.
     - The wall chain now has more curves.
     - Pick the inside/outside side by feed length (section 7).
   - **Sketch selections:**
     - OP2 05, 07 (WALL + PINS);
     - OP2 06, 08, 13 (SEAT STEP + PINS).
     - These pick up the new loops automatically, once the sketch profiles are valid.
4. Regenerate OP2 04–13. Post 11 and 13 singly and check that the tool edge reaches R2.2 round the pins without cutting a pin.

Sketch geometry, model mm:

| Sketch | Element | Geometry |
|---|---|---|
| CAM POCKET WALL | Lines | (42.835,3.18)–(86,3.18) |
| | | (86,3.18)–(86,50.8) |
| | | (86,50.8)–(51.696,50.8) |
| | Corner arc r1 | Centre (51.6958,49.8), from (51.696,50.8) to (50.812,49.332) |
| | Wall arc R36 | Centre (19,32.48), from (42.191,4.945) to (50.812,49.332) |
| | Corner arc r1 | Centre (42.8351,4.18), from (42.191,4.945) to (42.835,3.18) |
| CAM SEAT STEP | Whole outline | Same shape, with R36.5, end arcs r0.5, lines at y 3.68 and 50.3 |
| CAM PINS (PL_GLUE) | Pin A | Circle r1 |
| | Pin B | Lines (55.176,17.911)–(53.302,17.879) and (53.290,18.579)–(55.163,18.611), plus arcs r1 / r1.0001 |
| CAM PIN TOPS (PL_PIN, z 1.63) | | Same pin curves |

### 1c. QR alignment dot ("if it makes it work better do it"): yes, do it

The 0.613 square centre dot of the QR alignment pattern is not cut at all by OP1 08: the V-carve can't enter a region that small.

The dot is loop 50 of `VERSO FILLS` in `work/cam_engrave.json`:
- centre (41.4875, 27.6675);
- bounds 41.181–41.794 in X and 27.361–27.974 in Y;
- the ring round it is loop 32.

**The fix:** a T43 (90°) spot at the centre, 0.30 deep, giving a Ø0.60 cone in the 0.613 square.
1. Create a sketch `VERSO QR DOT` at model Z 0, like the other engraving sketches. Put a 0.01 line at the dot centre in it.
2. Copy OP1 06 (a trace) with `CAMTemplate.createFromOperations`. Point it at the new sketch and set axialOffset to −0.30.
3. Name it "Engrave QR dot 0.30". Place it after OP1 08 with `moveBefore(OP1 09)`.
4. Generate it, post it alone, and check that the min Z is 0.30 below the final face at G-code X = 87.8 − 41.4875 = 46.3125, Y = 27.6675 − 26.99 = 0.6775.

### 1d. QR depth ("cap if needed"): no cap needed

Tell Gabriel this.
- The finder centres (1.8 × 1.8) carve to 0.91.
- Under them the recto is in the ripple field (≥ 1.58), so about 0.67 is left.
- The finder centres are about 2 mm from the pocket wall.
- Over the pocket, the fills are already cleared flat at 0.15 (OP1 09).

### 1e. Regenerate, check, save

- **Invalid at the last read:** OP1 08, 09; OP2 02, 07, 08, 13.
  - OP1 08/09 went invalid when `CAM RIPPLE_AREA` was deleted; my check right after the delete missed it.
  - The OP2 ones follow from the stock change.
- **Also affected by 1b/1c:** OP2 04–13 and the new OP1 dot op.
- Regenerate only those. Check with single-op posts:
  - the dot op;
  - OP2 11 and 13.
  - OP1 08 only if its toolpath changed shape.
- No simulations. Save when generation has finished, then update this file, `CAM.md` and memory. Commit and push to `claude/cam-revA`.

## 2. Rules (Gabriel's, still in force)

- **Every turn that touches Fusion:**
  - starts with `fusion_mcp_read` queryType `activeCommand`;
  - the pre-check hook also runs on every call.
  - If either fails or hangs, tell Gabriel at once. No retries.
- **Keep scripts small. Save after every script that changes something** (`doc.save('message')` inside the script).
- **Nothing resource-intensive unless needed:**
  - no toolpath simulations;
  - no regenerating or re-posting just to look.
  - Post single ops only to check depths.
- **Read the document before changing it.** He edits it between turns. If he already set something, say so.
- **Read-only, never change:**
  - Fusion doc `Card v4`;
  - repo `Gabrielgorithme/CNC-Business-card-`;
  - OneDrive `Business Card\cad`;
  - `Hybrid card revA - assembly`.
  - Never change the URL `https://gabrielgorithme.github.io/CNC-Business-card-/`.
- **Repo `Gabrielgorithme/CNC-PCB-Business-card-`, branch `claude/cam-revA`:**
  - commit and push after each completed change;
  - never push to main or force-push;
  - no client brand names and no phone number in the repo.
- Short messages. He's an experienced hobby machinist, often on his phone.

## 3. Where things are

| What | Where |
|---|---|
| Fusion CAM document | `Hybrid card revA - CAM`, project "Business card" |
| Repo clone (branch claude/cam-revA, at eaad94d, pushed) | `C:\Users\gabri\AppData\Local\Temp\claude\s\825305622721\scratchpad\repo` (old session scratchpad, may be cleaned up; the OneDrive clone `Business Card\CNC-PCB-Business-card-` is on main, don't use it) |
| Python with shapely | `...\825305622721\scratchpad\venv\Scripts\python.exe` (system Python has no shapely) |
| Engraving data | `...\825305622721\scratchpad\work\cam_engrave.json` (sketch name → list of loops) |
| CAM sketch geometry | `cad/hybrid/cam_sketches.py out.json` |
| Board-measurement script | `cad/hybrid/fusion_board_update.py`. It sets `DRY_RUN = True`. Run it via the MCP: `ns = runpy.run_path(path); ns['run']('')` |
| Posted check files | `C:\Users\gabri\AppData\Local\Temp\claude\s\343944034944\scratchpad\nc\` (op1_08, op2_15–18) |
| Checkers | `nc_check.py` (per-op Z / feeds / extents), `vcarve_check.py` (V-carve coverage) |
| NC programs | Both write to `C:/Users/gabri/Desktop` and post whole setups. Gabriel posts himself. |

## 4. Fusion document

**Model.** The rev A aluminium STEP (`hybrid_card_revA_alu.step`), in the card frame:
- X along the long edge, Y up as seen from the recto, origin bottom left;
- Z 0 = verso, Z 1.70 = recto.

**User parameters:**

| Parameter | Value |
|---|---|
| `board_t` | 1.20 |
| `hole_min` | 2.10 |
| `rims_w` | 47.42 |
| `card_t` | 1.70 |
| `skim` | 0.02 |
| `glue_gap` | 0.08 |
| `pin_top_below` | 0.05 |
| `z_top` | 1.68 |
| `z_seat` | = z_top − board_t (0.48) |
| `z_glue` | 0.40 |
| `z_pin` | 1.63 |
| `pin_d` | 2.00 |
| `wall_off` | = (rims_w − 47.42)/2 |
| `stock_skin` | 0.15 |

- The planes `PL_SEAT`, `PL_GLUE`, `PL_PIN`, `PL_TOP` and `PL_STOCK_VERSO` follow those expressions.
- The pocket sketches sit on them with heights "from contour", so the depths follow `board_t`.
- `pin_d` and `wall_off` aren't wired in yet; `fusion_board_update.py` handles them as stock to leave.

**Sketches** (all hidden):
- **Machining:**
  - CAM OUTLINE
  - CAM BLANK (with the ear)
  - CAM RECTO EDGE
  - CAM HOLES_305
  - CAM OP2 PIN HOLE
  - CAM EAR POINT
  - CAM RECESS
  - CAM SLOTS
  - CAM POCKET WALL
  - CAM SEAT STEP
  - CAM PINS
  - CAM PIN TOPS
  - CAM WALL + PINS (PL_SEAT)
  - CAM SEAT STEP + PINS (PL_GLUE)
  - CAM WINDOW
  - CAM WCS OP1
- **Ripples:** CAM RIPPLE AREA 2. The old `CAM RIPPLE_AREA` was deleted.
- **Engraving:**
  - VERSO TRACE_050 1–4
  - VERSO TRACE_065
  - VERSO FILLS (615 curves)
  - VERSO FILLS LEDGE
  - VERSO SCALLOP 030 / 015 / 005
  - RECTO TRACE_060 / 065 / 145 / 185
  - Still to add: VERSO QR DOT (1c).

**Tools:**
- T20 Ø2 flat
- T40 Ø4 flat
- T10 Ø1 flat (the smallest Gabriel has)
- T45 Ø4 bull nose R0.5
- T43 Ø4 90° chamfer
- T31 Ø3 ball

The tools were copied from the sample library. Creating them from JSON crashed Fusion.

### Locating (one card, the same ear as Card v4)

- **Ear:** an R3.3 lobe at (87.8, 26.99) with a Ø3.05 hole. The card hole is Ø3.05 at (5, 48.98). Both setups use the ear hole as origin.
- **OP1, verso up, on the full 2.0 blank:**
  - Axes: X = −X, Y = +Y, Z = −Z; origin at the blank top.
  - Holes go through into the spoilboard.
  - The card hole lands on Card v4's H2 = E + (82.8, +21.99).
- **OP2, recto up, on two Ø3 pins (ear + card hole):**
  - Axes: X = −X, Y = −Y, Z up; origin at the spoilboard top.
  - The card hole lands on H1 = E + (82.8, −21.99).
- **G-code to model coordinates:**
  - OP1: x = 87.8 − X, y = Y + 26.99.
  - OP2: x = 87.8 − X, y = 26.99 − Y.
- The pins must stay below the recto.
- The last op (OP2 22, the window) frees the slug and the ear together.

### OP1 - Verso, full 2.0 blank

All depths are from the blank top; the final verso face is at −0.15.

| # | Op | Tool | Notes |
|---|---|---|---|
| 01 | Face rough −0.12 | T45 | 1500/300 |
| 02 | Spring recess verso to −0.80 | T40 | Ring R4.8–R13 |
| 03 | Holes Ø3.05 card + ear, through | T20 | To −2.30 |
| 04 | Part off card + ear, rough +0.1 | T20 | 22k 900/200, to −2.05 |
| 05 | Part off, finish wall | T20 | One pass −2.05 |
| 06 | Engrave 0.050 | T43 | Trace, axialOffset −0.05, 300/300 |
| 07 | Engrave 0.065 | T43 | Trace, −0.065 |
| 08 | V-carve fills (QR, arrows) | T43 | Engrave, bottom −1.0 from contour, 0.35 steps. 147.0 of 154.5 mm² cut. **Invalid, regenerate** |
| (new) | Engrave QR dot 0.30 | T43 | **To add, see 1c** |
| 09 | Fills over the pocket, flat 0.15 (V rings) | T43 | Trace on offset rings, −0.15. **Invalid, regenerate** |
| 10 | Chamfer verso edge 0.15 | T43 | chamferWidth 0.15, tip offset 0.1, 1200/400 |
| 11 | Scallop comparator −0.04 | T31 | Trace 2000/600 |
| 12 | Face finish −0.15 | T45 | 1500/300 |

The engraving sketches sit at Z 0, the final verso face, so the traces come out right once 12 has faced the last 0.03 off.

### OP2 - Recto, on pins (stock: from OP1, continue machining, see 0.3)

WCS Z 0 is the spoilboard top. The card arrives 1.85 thick; the recto is at 1.70.

| # | Op | Tool | Checked Z |
|---|---|---|---|
| 01 | Face rough −0.12 | T45 | 1.73 |
| 02 | Ripples (parallel, stepover 0.10, boundary CAM RIPPLE AREA 2, stayDown 1 mm) | T31 | ≥ 1.58. **Invalid** |
| 03 | Spring recess recto −0.80 | T40 | 1.05 (web 0.40) |
| 04 | Pocket rough to the pin-top level | T40 | 1.63. Chain, re-pick after 1b |
| 05 | Pocket rough to seat +0.03 (WALL + PINS, StartInside) | T40 | 0.51 |
| 06 | Glue land rough (SEAT STEP + PINS) | T40 | 0.40 |
| 07 | Pocket rest to seat, walls +0.05 | T20 | 0.51. **Invalid** |
| 08 | Glue land rest + seat step wall to size | T20 | 0.40. **Invalid** |
| 09 / 10 | Pins A + B, multi-depth / spring pass | T10 | 0.40 |
| 11 / 12 | Pocket wall + dry seat, multi-depth / spring pass | T10 | 0.48. Chain, re-pick after 1b |
| 13 | Seat step R0.5 corners, rest after Ø2 | T10 | 0.40. **Invalid** |
| 14 | Pin lead-in chamfers 0.15 (CAM PIN TOPS) | T43 | Tip 1.43 |
| 15 | Engrave recto 0.060 band line | T43 | 1.640 |
| 16 | Engrave recto 0.065 lettering | T43 | 1.635 |
| 17 | Engrave recto 0.185 bold lettering | T43 | 1.515 |
| 18 | Engrave recto 0.145 boss mark | T43 | 1.555 |
| 19 | Chamfer recto edge 0.15 | T43 | 1.45 |
| 20 | Spiral slots through the web, 400/150 | T20 | 0.55 |
| 21 | Face finish −0.15 | T45 | 1.70 |
| 22 | Window through, LAST | T20 | −0.05 |

OP2 trace ops use axialOffset 1.70 − depth.

## 5. Waiting on Gabriel / later

1. **Board measurements.** He'll measure:
   - the thickness at the joint edge;
   - the two hole diameters;
   - the width between the rims.

   Then run `fusion_board_update.py`, dry run first.
   - Pins take **+**(pin_d − 2)/2 stock to leave (positive leaves a bigger pin).
   - The wall takes −wall_off.
   - With the nominal Ø2.10 holes, the `hole_min − 0.06` rule gives Ø2.04 pins (stock 0.020).
   - If the STEP is rebuilt (`build_alu.py --board-t`), re-import it and re-point the setup models.
2. **Fit gauge CAM** (`hybrid_card_revA_fit_gauge.step`, the pocket alone at x ≥ 37). Proposed, not built:
   - one setup on scrap;
   - reuse OP2 04–14 and 18.
3. **His tested first-call timeout for the Fusion MCP.** It is not recorded anywhere. Ask for it and save it to memory.

## 6. Selection map (OP2), for re-picking after sketch edits

| Op | Type | Selection |
|---|---|---|
| 04 | pocket2d | ChainSelection, 12 curves (pocket outline) |
| 05, 07 | | SketchSelection of CAM WALL + PINS (AllLoops, StartInside) |
| 06, 08, 13 | | SketchSelection of CAM SEAT STEP + PINS |
| 09 / 10 | contour2d | Chains on the pin A circle and the blade B |
| 11 / 12 | contour2d | ChainSelection, 12 curves (the wall) |
| 14 | chamfer2d | SketchSelection of CAM PIN TOPS, AlwaysOutside |

- Parameter name: `pockets` for pocket2d, `contours` for contour2d.
- `ChainSelection` has no `loopType` / `sideType`; only `SketchSelection` does. A read script that asks a chain for them raises an AttributeError.

## 7. Fusion API notes from this job

- **Chain side** depends on the first edge's direction and the tool axis:
  - OP1 (Z flipped): reversed = inside.
  - OP2: normal = inside.
  - Pick by feed length: outside is the longer path.
- **Pockets with islands:** use one sketch with the outer loop plus the islands, as a SketchSelection with AllLoops + StartInside. Chain selections cleared whole areas.
- **Set `useStockToLeave` explicitly.** Fusion defaults it to true with 0.5.
- **Heights:**
  - Feed height must sit below retract: feed 0.2, retract 0.4, clearance 1.6.
  - Trace, engrave and face ops need `feedHeight_mode 'from stock top'` or a 0.2 offset.
  - `rampClearanceHeight` 0.15; vertical lead radii 0.
- **Copying an op:**
  1. `adsk.cam.CAMTemplate.createFromOperations([op])`
  2. `adsk.cam.CreateFromCAMTemplateInput.create()`
  3. `setup.createFromCAMTemplate2(inp)`, which returns a list.
  - Reorder with `op.moveBefore(other)`.
- **Setting curves:**
  1. `cv = op.parameters.itemByName('curves').value`
  2. `sels = cv.getCurveSelections(); sels.clear()`
  3. `ss = sels.createNewSketchSelection(); ss.inputGeometry = [sketch]`
  4. Set `loopType` and `sideType`.
  5. `cv.applyCurveSelections(sels)`
- **Posting a single op:**
  1. `adsk.cam.PostProcessInput.create(name, os.path.join(cam.personalPostFolder,'grbl.cps'), folder, MillimetersOutput)`
  2. `cam.postProcess(op, pi)`
- **Generation:** `cam.generateToolpath(ObjectCollection)`. `isGenerating` can stay stale; check `isToolpathValid`.
- **After deleting a sketch,** re-check toolpath validity a little later. It doesn't flag at once.
- **Chamfer2d** uses `chamferWidth` / `chamferTipOffset`.
- **Pin chamfer:** a chain on blade B gave nothing; a sketch selection with AlwaysOutside works.
- **3D parallel (ripples):**
  - The boundary is `machiningBoundarySel`, with containment 'center'.
  - Stay-down links are gouge-checked against the model only, so they dipped into the locating hole. `stayDownDistance` 1 mm fixed it.
- **Engrave:**
  - A bottom limit only clamps Z.
  - Touching loops confuse the region, so `cam_engrave.py` shrinks the full-depth fills by 0.006.
- **API quirks:**
  - `cam.setups.itemByName` raises when there's no match; loop instead.
  - `itemByProductType('DesignProductType')` once failed; fall back to `activeProduct`.
  - `nc.postConfiguration.name` doesn't exist.
- **Sketch creation:** about 30 ms per line with `isComputeDeferred`. Keep each script under about 60 s.
- **Checking without a simulation:** post single ops and parse the G-code (min/max Z of cutting moves, extents, low points mapped to model coordinates).

## 8. Decisions so far (Gabriel)

- Cap the verso QR depth over the ledge at 0.15, done as a flat 0.15 clear (OP1 09). Elsewhere no cap (1d).
- One card only, with the same locating ear as Card v4. T40 is fine for the recess.
- OP2 stock comes from OP1 with continue machining.
- No tool below Ø1. The pin-to-wall gap is solved with R2.2 relief arcs (1b).
- Spot the QR alignment dot (1c).
- He'll measure the PCB later, then tests and adjustments.
- Save as you go. Quick check first, every time. Nothing resource-intensive unless needed.
