# V328 — A08–A12 visual audit and lossless atlas candidate
Exact R4 c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743. Separate candidate, not integrated with A05 or other patches.
## Active minions, not obsolete artwork
| Atlas | Active heroType | Frames | RGBA before B | RGBA after B |
|---|---|---:|---:|---:|
| A08 | afn_zincir_kiran | 20 | 9912320 | 6818240 |
| A09 | afn_kirik_kuklaci | 20 | 9912320 | 7029600 |
| A10 | afn_kirik_saat_efendisi | 20 | 9912320 | 6937920 |
| A11 | afn_donuk_mizrakci | 20 | 12800000 | 7539360 |
| A12 | afn_kapi_ustasi | 20 | 11796480 | 6889760 |
| Total | 5 | 100 | 54333440 | 35214880 |

Each selected by explicit type dispatch in the active renderer, with preload and fallback unchanged. Common crop retains four transparent pixels around all visible frames, no frame removal. 100/100 restored alpha + visible RGBA including partially transparent pixels exact. 400/400 actual source drawImage geometry (mock, four scales), exact reverse bytes and wrong-input rejection. Inspected before/after contact sheet locally: frames 0/5/10/14 of each, original and restored sprites at same size, 20 pairs; weapons and silhouettes unchanged. This is static image review, not native Canvas sampling or match visual acceptance. Existing body anchor and socket calculations, frame selection, state transitions, effects and combat untouched. Theoretical decoded RGBA saved 19118560 B (35.19%), HTML 156772 B. Candidate SHA-256 0ea845ce8f162335e919a39cc870660165b0d91b74cbdc45103ce726f65b4e30. Patch ec1abd0a and test f7c55683 exact tested Git blob readback.
## Spell/effect visual protection
Re-inspected existing AFX and 25 spell contact sheets. In exact source AFX.impact PER_UNIT includes ru_spirit/va_wind/te_circle/no_seal/al_dark, uses ev.target or ev._afxUnits and capped affected targets; ru_ash special return and te_fury/va_cyclone/al_clone/no_rewind separate draw branches. Thus generic atlas presence alone does not prove visible usage for all casts. Gölgeli Kudret al_dark has both green grow_aura alias and separate active afV310MightNote/afV310MightDraw WebGL mesh; final AF334 color green #7dff7a. Do not recolor it based only on older purple icon or label. No spells, AFX, fallback, damage text, boss or minion IDs removed. New spell pixel changes: zero. Ten exact replacements confined to five atlases and their draw calls; reverse reproduces R4. Active native render quality, effect target/timing and all nine modes remain open. No physical Android FPS or memory measurement, no new APK/AAB, no live/Play modification.
