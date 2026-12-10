# Brief: put the new QR caption into Fusion (2026-12-10)

Gabriel changed the verso caption under the QR from "SCAN · CAD · TOOLPATHS · VIDEO" to **"SCAN - PORTFOLIO"**, centred under the QR.
The source is done and pushed: `design/hybrid/concept_b2.py` line 189, repo `Gabrielgorithme/CNC-PCB-Business-card-`, branch `claude/cam-revA`, commit 25e88d3.
Two Fusion documents still show the old caption. Both are open on the Fusion machine:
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
Only sketch set `VERSO TRACE_050 1-4` changes:
- 32 old polylines (253 line segments) come out and 18 new ones (175 segments) go in.
- All of them are in the band y 20.68-21.38 mm (model frame, Z 0).

`cad/hybrid/fusion_caption_update.py` does the swap. The same file is next to this brief. The data is embedded in it. It acts on the active document.

1. Make the CAM document active.
2. Run the script with `DRY = True` as a read-only script (`readOnly: true`). It must:
   - report **253** old caption segments;
   - print how OP1 06 "Engrave 0.050" selects its sketches.
3. Set `DRY = False` and run it as a normal script. It:
   - deletes the 253 segments;
   - draws the 175 new ones in the sketch that held most of the old ones;
   - saves.

   If the count isn't 253, it raises and changes nothing. Then look at why before going further. The likely cause is a rounding mismatch: matching is on endpoints in mm to 3 decimals.
4. If OP1 06 uses `ChainSelection`s instead of whole-sketch selections, re-pick them so the new curves are included. API pattern: `getCurveSelections` / `applyCurveSelections`; see the handoff, section 7.
5. Regenerate OP1 06 only. Wait for it to finish (poll `isGenerating` / `isToolpathValid`), then save.
6. Optional, single op only: post OP1 06 to check that the caption is cut at Z −0.05 in the right place.
   - OP1 G-code to model: x = 87.8 − X, y = Y + 26.99.
   - The new caption spans model x 41.01-51.59 and y 20.68-21.38.

## 2. Cosmetic assembly (`Hybrid card revA - assembly`)
What the document holds (`cad/hybrid/README.md`, "In Fusion"):
- the board STEP and the engraved aluminium STEP, imported at the origin;
- decals on the board faces only.

The engraving on the aluminium is real geometry: the mock-up's strokes cut 0.10 into the verso and 0.15 into the recto.

1. Rebuild the engraved body:
   - Run `python3 cad/hybrid/build_alu.py --engrave` from the repo at 25e88d3 or later. It needs cadquery, svgelements, shapely and segno (`pip install cadquery svgelements shapely segno`).
   - Output: `cad/hybrid/hybrid_card_revA_alu_engraved.step`, about 21 MB, not in git.
   - It also rewrites `hybrid_card_revA_alu.step`, the fit gauge and the assembly STEP. Only commit the tracked ones if they actually changed.
2. In the assembly document, replace the aluminium body with the new engraved STEP, at the origin.
   - Leave the board, its parts and its decals alone.
   - Keep the body's name and appearance as they were.
3. Check:
   - Aluminium volume should be about 4401.7 mm³ (README); report the new figure.
   - No interference between any bodies.
   - The verso shows "SCAN - PORTFOLIO" under the QR.
4. Save.

If replacing the body would break anything else in that document (joints, references), stop and tell Gabriel before changing it.

## 3. Afterwards
- Update the handoff in both places:
  - mark the TODO at the top of `CAM-HANDOFF-revA.md` (OneDrive, next to this brief) done;
  - make the same change in `cad/hybrid/CAM-HANDOFF.md` in the repo.
- Note the assembly update date in `cad/hybrid/README.md`, "In Fusion".
- Optional, if `rsvg-convert` is available: `python3 design/hybrid/generate.py b2`. Then refresh `design/hybrid/out/B2_verso.jpg` (and `B2_recto.jpg` / `B2_backlit.jpg` if they changed), which still show the old caption.
- Commit and push to `claude/cam-revA`.
- Tell Gabriel in a few lines:
  - the segment counts;
  - how OP1 06 selects its sketches, and whether it was re-picked;
  - that OP1 06 regenerated valid;
  - the new aluminium volume;
  - anything that didn't go to plan.
