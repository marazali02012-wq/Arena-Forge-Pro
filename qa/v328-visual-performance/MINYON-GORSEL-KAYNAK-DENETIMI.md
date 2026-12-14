# V328 — exact R4 minyon asset audit and A05 isolated trim
Base c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743, 121575617 B. Source data and actual atlas pixels; no native match or physical Android test.
## Active vs archived vs fallback
- AF59_SELECTED_IDS 59 = 36 af37 + 22 afn + mage. AF59_REPLACEMENT_MAP 41 old IDs. No direct entries for those 41 IDs in the inspected AF_ART_PACK, AF37_IMG, AFNewMinions embedded/manifest, afBulkAtlases, afBatch2DData, AF321_ATLAS tables. Old HERO_INFO/rig/archetype/save mapping still exists and is not deletion permission. Other special paths/overrides not exhausted.
- AF_ART_PACK 213 entries. 36 active full-minion entries, 8 minion portrait entries and 67 unit.atlas entries, also commander, equipment, backgrounds, chest and other artwork. 37 keys in minion.full/portrait/unit.atlas outside the active roster carry 790407 URI bytes (7 legacy portraits + 30 unit atlases). Examples warrior, assassin, golem, skeleton_clone; fixed PvE and old save compatibility, not proven dead. AF311_ENEMY_SPRITE_KIND, AF_HERO_ART_FALLBACK and AF321 register paths retain these; do not remove.
- AF321_ATLAS 30 literal entries and AF37_IMG 36 literal entries are all 71-byte placeholder URIs; actual artwork supplied by AFArt pack/registry and other override paths. A placeholder is not a 3D model or an unused heavy image. Do not count these as large art or remove compatibility keys.
- AFNewMinions manifest 22, 113 embedded image URIs (17522315 B), all 22 active IDs. Draw and drawFallen call get(type,state); preload initializes idle and battle states. Older sheets remain cold-load, death and battle-ghost fallback for special A04/A05/A08-A12/A02 renderers. Not safe to delete them simply because new animation exists.
- afBulkAtlases 5 active IDs, 1602255 URI bytes, used by afBulkDrawAtlas when the special renderer does not return a sprite. afBatch2DData 34 active IDs, 16000306 URI bytes, used by afBatchDraw2D after GL/skin/bow branches. Low-power/failed GL fallback must remain until proven unnecessary.
- af_new_minions.js 45147827 and afp_motor.js 44220141 literal URI bytes combined = 89367968 B of 115453899 B total (~77.4%). This is where the large asset burden resides, not repeated tiny placeholder strings. Not all images in those scripts are minions.
## A05 Sıçrayan Koçbaşı — six animation sheets
| state | frames | original RGBA bytes | URI bytes |
|---|---:|---:|---:|
| idle | 12 | 3709632 | 741294 |
| walk | 24 | 7419264 | 1814722 |
| hurt | 8 | 3709632 | 578382 |
| normal | 17 | 5564448 | 1391982 |
| special | 31 | 11128896 | 2574782 |
| transition | 72 | 22257792 | 5391010 |
All six have actual source selection branches and preload. Total 53789664 raw RGBA bytes if fully decoded at four bytes/pixel; not measured device RAM. Transition uses 24 walk phases × 3 blending frames, no blank frame. Preserve all 72.
## Isolated reversible A05 transition trim
- Original 2502×2224 PNG. Common visible bounds per cell (41,68,251,227); retain four transparent pixels per side, crop (37,64,218,167); new atlas 1962×1336 PNG. All 72 frame positions preserved, no visible RGBA pixel changed; including antialias alpha. Whole restored alpha channel matches. Other five sheet objects identical. Destination draw offset adjusted by original crop coordinates, same scale/anchor/animation timing. No frame removal, resampling, recoloring or mechanics changes.
- Raw RGBA theoretical area 22257792 → 10484928 B, 11772864 B saved (52.89%). HTML 75524 B smaller, isolated output SHA-256 1d755de8914dba529e7950e22463c9a9d63d929234a3e5fb78480e5e29e1a49f. Reverse replacement recovers exact R4.
- Actual local Python test 72/72 visible pixel equivalence, invalid input reject; actual Node draw-coordinate comparisons 656/656 using mock drawImage, all 164 frames × four scales. Patch [6dc084c3](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/6dc084c31ca1316af2770faa2f10aa8a527f0a0c), geometry test [c876ed3d](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c876ed3d343ac370cbf4311ebe5ca0c82ab3630e). Native canvas filter/edge sampling, walk-to-idle sequence, 740/800 and Android RAM/FPS acceptance open. No claim of actual 11.77 MB process RAM improvement. A05 is a visual pilot label, not a new minyon ID.
- No image or legacy ID removed from the product. No other candidate integration, R4 package, server, live, Play, APK/AAB change. Next: native acceptance of trim, same alpha-bound analysis for remaining five A05 sheets, then A04/A06-A15 and other large atlases. All-mode runtime asset-use manifest remains open.
