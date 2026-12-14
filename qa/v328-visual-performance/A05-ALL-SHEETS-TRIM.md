# V328 — A05 six-sheet lossless transparent-area trim
Exact R4 c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743. Supersedes isolated transition-only candidate, do NOT stack them. No game integration.
| Sheet | Frames | RGBA before B | RGBA after B |
|---|---:|---:|---:|
| idle | 12 | 3709632 | 1785360 |
| walk | 24 | 7419264 | 3655680 |
| hurt | 8 | 3709632 | 1791552 |
| normal | 17 | 5564448 | 2964528 |
| special | 31 | 11128896 | 6087312 |
| transition | 72 | 22257792 | 10484928 |
| Total | 164 | 53789664 | 26769360 |

27020304 B (50.23%) theoretical RGBA area saved if all six decoded; NOT measured process RAM. HTML saves 166981 B; isolated candidate SHA-256 2d86a78ef57f0cf42d47bce18f10dffd813cf91464bdfa59ea78024495220513. Four transparent pixels kept on each edge, all 10 unused grid cells confirmed alpha-empty; no animation frames removed. Existing alpha boxes, frame durations, original cell scale, anchor, other source bytes preserved. 164/164 visible RGBA and whole alpha comparison, reverse exact R4, bad input rejected, 656/656 actual source mock drawImage geometry (164 x 4 scales). Git readback exact tested blobs for patch e7f5e3e1 and test 01127cb6. Native resampling, full battle and Android memory/FPS gate still open.

Other agent f084c603 separately completed 800x360 50 copied-actor 120 s render-only test: 7179 rAF intervals, Canvas p95 4.4 ms, max frame interval 233.3 ms, renderer PSS max 1048.7 MiB, no draw/tick errors. Not a test of this candidate; crash cause still unproven. No Android/online/GL acceptance. R4 source, APK/AAB, live and Play unchanged.
