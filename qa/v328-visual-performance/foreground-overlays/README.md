# V328 offline foreground overlay check

Input is exact aec19030… HTML. Do not use the production source, another wrapper, or a restamped HTML as input. The optional second input is the independent manual-pause edit JSON pinned to the same input.

- Hash-only reversible recipe: `python verify-recipe.py EXACT_AEC19030.html manual-pause-edit.json`.
- Paired synthetic fixture: `node overlay-paired.cjs EXACT_AEC19030.html manual-pause-edit.json`.
- Both accept `-` instead of the HTML path, to stream the private touch build through stdin. Neither produces a new HTML file.
- `overlay-edit.json` contains the only exact replacement. The change only gates opening the pause overlay on foreground return during an offline paused match. Online and disguised matches use the identical predicate as af274Pause and retain the old foreground behavior, including pagehide.
- The paired fixtures use real extracted callbacks with fake DOM, clock, and save counters. They test JavaScript state and source ordering, not Android event delivery or native hit testing. The output contains only synthetic scenario state.

Group 4 independently re-ran 40 fixture cases with the narrowed exclusion. The integrated motor script passes Node syntax check. This package only records the small reversible edits and replay harness; no private game artifact, device run, deployment, or release acceptance.
