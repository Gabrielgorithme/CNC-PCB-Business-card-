# Brief: edge-break chamfers on the aluminium half (2026-12-11)

Gabriel wants a small 45° chamfer (0.15, the same as the card's outer edges) on:

| # | Edge | Face / level | Machined in |
|---|---|---|---|
| A | Pocket wall top edge, all round the board | Recto, from the faced recto Z 1.70 | OP2 |
| B | Window edge, the inner edge of the ledge the board is glued on | Glue land, Z 0.40 (CAD level, nominal 1.20 board) | OP2 |
| C | Spring recess: rim R13 and boss R4.8 top edges | Recto, Z 1.70 | OP2 |
| D | Spring recess: rim R13 and boss R4.8 edges | Verso, Z 0 (the final verso face) | OP1, and OP1R if it copies OP1 |

The source is done and pushed: `cad/hybrid/build_alu.py` (`EDGE_BREAK`, `chamfer_ring`, `chamfer_circle`), repo `Gabrielgorithme/CNC-PCB-Business-card-`, branch `claude/cam-revA`.
- The model cuts every chamfer at constant Z, the way a 2D chamfer op does. So where the recto top is lower than 1.70, the chamfer comes out narrower: about 0.13 along the joint arc (ripple crest 1.68), and 0.06-0.13 along the top straight wall, which crosses the ripples. That's expected.
- Built and checked on Gabriel's PC: body valid, one solid. Probes either side of every new edge are right. The model's fit checks are unchanged: interference 0, board to wall 0.100, to pins 0.050, to glue land 0.080, ledge 0.48 / 0.40. The chamfers remove 6.75 mm³ in six pieces: wall 2.75, window 1.27, rim 0.92 and boss 0.34 on each face. `hybrid_card_revA_alu.step` and the fit gauge are already rebuilt and pushed.

Fusion documents, open on the Fusion machine:
- `Hybrid card revA - CAM`
- `Hybrid card revA - assembly`

Gabriel asked for both to be updated, including the assembly.

## Rules (Gabriel's)
- First Fusion call each turn: `fusion_mcp_read` queryType `activeCommand`. If it fails or hangs, tell him at once. No retries.
- Read the state before changing anything. If something is already done, say so.
- Keep scripts short. Save after every changing script, and again once toolpath generation has finished.
- No simulations, and no regenerating or posting just to look. Post single new ops only to check depths.
- Commit and push to `claude/cam-revA` only. Never to main, no force-push. No client brand names or phone number in the repo.
- Keep messages short; Gabriel is an experienced hobby machinist.

## 1. CAM document (`Hybrid card revA - CAM`)
Tool for every chamfer: T43, the Ø4 90° chamfer mill. Start from the existing edge chamfers (copy with `CAMTemplate.createFromOperations` + `createFromCAMTemplate2`, SkipGeneration), so feeds, heights and linking stay Gabriel's:
- OP1 10 "Chamfer verso edge 0.15": `chamferWidth` 0.15, `chamferTipOffset` 0.1, 1200/400.
- OP2 19 "Chamfer recto edge 0.15": tip at Z 1.45.

Selections: use sketches as `SketchSelection`s, like OP2 14 (CAM PIN TOPS, AlwaysOutside). Chains on small features gave nothing before. Add sketches where needed, at the right Z, named `CAM CHAMFER ...`.

**A. Pocket wall top (OP2)**
- Contour: the real wall, including the two R2.2 pin relief arcs, which are only in the CAM sketches. Reuse the geometry of `CAM POCKET WALL` (or the chain OP2 11/12 use) at Z 1.70.
- Chamfer 0.15 from Z 1.70, tip 1.45 like OP2 19. Metal is outside the pocket region.
- Place it after the pocket and wall finishing (OP2 11/12) and before OP2 21 face finish, like OP2 19.
- Check: the cone stays 0.28 from the pins at worst (pin edge on R37, tool axis on R36.10 with a 0.18 cone at pin-top height 1.63). Confirm in the posted op that nothing goes below 1.45.

**B. Window edge, on the glue land (OP2), with two gaps**
- The window (OP2 22, LAST) frees the slug, so this chamfer has to be cut **before** OP2 22, while the slug is still there. It cuts a V-groove along the window line at the glue land, and OP2 22 then takes away the slug half and leaves the chamfer on the ledge. Check that OP2 22's tool edge runs on the same line.
- Chamfer 0.15 from Z 0.40 (glue land: z_seat − 0.08, with z_seat = 1.68 − board thickness; follow the measured board if `fusion_board_update.py` has been run). Tip at 0.15 with tip offset 0.1.
- **Pin collision:** the pins are Ø2 on R38, 1.0 from the window edge on R40. Tool axis on R40.10, so at pin-top height (1.63) the V's cone is 1.48 in radius and reaches R38.62, into both pins. Leave the chamfer out for **±1.3 mm along the edge at each pin** (pin A at (53.7147, 47.936), blade B at (54.233, 18.2449), both on R38 about the flexure centre (19, 32.48); computed half-angle 1.48°, so 1.03 mm, plus margin). Split the sketch contour, or trim the toolpath, so the tool never comes nearer than 2.4 mm to either pin centre. Gabriel deburrs those two short pieces by hand. The CAD shows the chamfer all round; it's under the glued board either way.
- Place it after the glue land and pins are finished (after OP2 13/14), before OP2 22.

**C. Recess rim + boss, recto (OP2)**
- Circles R13 (metal outside) and R4.8 (metal inside) about the flexure centre, Z 1.70. Chamfer 0.15, tip 1.45.
- After OP2 03 (spring recess recto); OP2 19's position is fine. Keep it clear of the spiral slots: they're inside R5.2-R12.8, out of reach of a 0.15 chamfer cone.

**D. Recess rim + boss, verso (OP1, and OP1R)**
- Same circles at the final verso face (Z 0 in the CAD; −0.15 from the OP1 blank top). Copy OP1 10 and its height settings. Place the copy next to OP1 10, before OP1 12 face finish.
- If OP1R is a copy of OP1 with its own 10, do the same there.

Then:
1. Generate the new ops only. Wait for them to finish (poll `isGenerating` / `isToolpathValid`), then save.
2. Post each new op once, alone. Check:
   - the Z of the tip;
   - where it runs, against the model, using the handoff conversions (OP1: x = 87.8 − X, y = Y + 26.99; OP2: x = 87.8 − X, y = 26.99 − Y);
   - for B, that the tool never gets within 2.4 mm of a pin centre (A (53.7147, 47.936), B (54.233, 18.2449)).
3. Add the new ops to the OP1/OP2 tables in the handoff.

## 2. Cosmetic assembly (`Hybrid card revA - assembly`)
Same routine as the last two changes (DONE blocks in `CAM-HANDOFF`):
1. Pull the latest `claude/cam-revA`. Run `python3 cad/hybrid/build_alu.py --engrave`.
2. In OneDrive `alu_revA/`, keep the current engraved STEP as `hybrid_card_revA_alu_engraved_old-no-edge-breaks.step`, then put the new one there.
3. Swap the body in as before: body `aluminium` in `aluminium_7075_engraved`, Aluminum - Satin. Leave the board, its parts and decals alone.
4. Check:
   - volume: last 4402.02 mm³; expect it to drop by about 7 mm³ (6.75 measured on the unengraved body);
   - 0 interferences across the 11 bodies;
   - the chamfers show on the wall top, the window edge and both recess edges on both faces.
5. Save.

If anything in that document has changed and replacing the body would break it, stop and tell Gabriel.

## 3. Afterwards
- Add a DONE block at the top of the handoff in both places: `CAM-HANDOFF-revA.md` (OneDrive, next to this brief) and `cad/hybrid/CAM-HANDOFF.md`.
- Date the assembly update in `cad/hybrid/README.md`, "In Fusion".
- The tracked `hybrid_card_revA_alu.step` and fit gauge were already rebuilt with the chamfers (pushed); commit them only if your rebuild differs.
- Commit and push to `claude/cam-revA` only.
- Tell Gabriel in a few lines:
  - the new ops, with their setup and position;
  - the tip Z of each, from the posts;
  - where the window chamfer stops at the pins;
  - the new aluminium volume;
  - anything that didn't go to plan.
