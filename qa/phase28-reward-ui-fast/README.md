# Phase 28: faster result rewards

This recipe transforms a separately obtained exact base HTML; it does not include the game, artwork, profiles or screen evidence. It refuses other input hashes and restores the exact base with `--reverse`.

Before: `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. After: `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`.

Run `python3 apply.py INPUT.html OUTPUT.html`; reverse with `python3 apply.py OUTPUT.html RESTORED.html --reverse`. Output must not exist.

Changes only result counter duration/fallback and reward tile entrance delay/duration. Exact reversal and wrong-source refusal passed. Separate natural local Secret Stage 1 win per arm at each desktop viewport, from the same earned input: correct final cup tally 539.0 → 209.4 ms (740×360), 534.5 → 221.5 ms (800×360), relative to the native end callback. Both cases gave exactly +125 credits, +32 cups, +1 seal and one receipt, with the same state after normal reopen. Continue center hit target 132.7 → 113.3 ms and 96.5 → 121.7 ms respectively; actual click latency not measured. Do not infer general results from these small samples.

This branch is a reproducible review candidate, not the common game build, deployed Android, online or Play. Confirm live Android rendering, negative/drop layouts and actual Continue before wider promotion.
