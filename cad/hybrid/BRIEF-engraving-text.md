# Brief: recto title "HARDWARE" into Fusion, and finish the caption (2026-12-10)

Gabriel changed the engraved title on the aluminium recto from **MANUFACTURING** to **HARDWARE**.
- It sits next to "GABRIEL" and stays right-aligned where "MANUFACTURING" ended.
- The gold "ENGINEER" on the board is unchanged, so the card now reads "Gabriel Ghanem, Hardware Engineer".
- Source done and pushed: `design/hybrid/concept_b2.py` line 118, repo `Gabrielgorithme/CNC-PCB-Business-card-`, branch `claude/cam-revA`.

The verso caption "SCAN - PORTFOLIO" is already in both documents (commit bfa62d0), with one gap: **OP1R 06 "Engrave 0.050"** uses the same `VERSO TRACE_050` sketches but was not regenerated, so it still cuts the old caption.

Fusion documents, both open on the Fusion machine:
- `Hybrid card revA - CAM`
- `Hybrid card revA - assembly`

Gabriel asked for both to be updated. That includes the assembly, which is otherwise read-only.

## Rules (Gabriel's)
- First Fusion call each turn: `fusion_mcp_read` queryType `activeCommand`. If it fails or hangs, tell him at once. No retries.
- Read the state before changing anything. If something is already done, say so.
- Keep scripts short. Save after every changing script, and again once toolpath generation has finished.
- No simulations, and no regenerating or posting just to look.
- Commit and push to `claude/cam-revA` only. Never to main, no force-push. No client brand names or phone number in the repo.
- Keep messages short; Gabriel is an experienced hobby machinist.

## 1. CAM document (`Hybrid card revA - CAM`)
Re-running `cam_engrave.py` changes only one sketch, `RECTO TRACE_065`, which held nothing but "MANUFACTURING":
- 18 polylines (**103** segments) come out;
- 15 polylines (69 segments) go in;
- new extent: x 25.27-39.88, y 5.18-6.33, model Z 0, mm.

The ops that cut it are expected to be OP2 16 "Engrave recto 0.065 lettering" (axialOffset 1.635), plus any copy in a second setup (an OP2R?).

`cad/hybrid/fusion_engrave_update.py` does the swap. The same file is next to this brief. The data is embedded in it. It acts on the active document.

1. Make the CAM document active.
2. Run the script with `DRY = True` as a read-only script (`readOnly: true`). It:
   - lists every op, in any setup, whose selections use `RECTO TRACE_065` or `VERSO TRACE_050`, with its selection type and whether its toolpath is valid;
   - must report **103 of 103** old segments found.
3. Set `DRY = False` and run it as a normal script. It deletes the 103 segments, draws the 69 new ones in the same sketch and saves.

   If the count is off, it raises and changes nothing. Then look at why before going further. Matching is on endpoints in mm to 3 decimals.
4. If any listed op uses `ChainSelection`s on `RECTO TRACE_065` instead of a whole-sketch `SketchSelection`, re-pick it so the new curves are included.
   - Trace ops keep their selections in parameter `curves`, not `contours`.
   - See `CAM-HANDOFF` section 7 for the API pattern.
5. Regenerate only the ops listed in step 2:
   - every op on `RECTO TRACE_065` (OP2 16 and any copy);
   - OP1R 06 for the caption. OP1 06 is already done; skip it if it's still valid.

   Wait for them to finish (poll `isGenerating` / `isToolpathValid`), then save.
6. Optional, one op at a time: post OP2 16 to check where the title lands.
   - OP2: x = 87.8 − X, y = 26.99 − Y, Z 1.635.
   - It should span model x 25.27-39.88.

## 2. Cosmetic assembly (`Hybrid card revA - assembly`)
The previous agent's pattern (see the DONE block in `CAM-HANDOFF`):
- rebuild with `build_alu.py --engrave`;
- import at the origin;
- move the body into `aluminium_7075_engraved` as body `aluminium`, keeping the appearance (Aluminum - Satin);
- delete the old body and the import's empty component.

There are no joints or references in that document.

1. Pull the latest `claude/cam-revA`. Run `python3 cad/hybrid/build_alu.py --engrave` (needs cadquery, svgelements, shapely, segno).
2. Keep the current engraved STEP in OneDrive `alu_revA/` as `hybrid_card_revA_alu_engraved_old-title.step`, then put the new one there.
3. Replace the aluminium body the same way as before. Leave the board, its parts and its decals alone.
4. Check:
   - Aluminium volume, last 4401.81 mm³: report the new figure. It should rise slightly, since there's less text to cut.
   - 0 interferences across the 11 bodies.
   - The recto reads "HARDWARE" next to the gold "ENGINEER".
5. Save.

If anything in that document has changed since and replacing the body would break it, stop and tell Gabriel.

## 3. Afterwards
- Update the handoff in both places:
  - mark the TODO at the top of `CAM-HANDOFF-revA.md` (OneDrive, next to this brief) done, with what you did;
  - make the same change in `cad/hybrid/CAM-HANDOFF.md` in the repo.
- Date the assembly update in `cad/hybrid/README.md`, "In Fusion".
- If `rsvg-convert` is available: `python3 design/hybrid/generate.py b2`. Refresh `design/hybrid/out/B2_recto.jpg` and `B2_backlit.jpg`, which still show MANUFACTURING.
- Commit and push to `claude/cam-revA` only.
- Tell Gabriel in a few lines:
  - the segment count;
  - which ops use the sketches, and whether any were re-picked;
  - which ops regenerated valid (including OP1R 06);
  - the new aluminium volume;
  - anything that didn't go to plan.
