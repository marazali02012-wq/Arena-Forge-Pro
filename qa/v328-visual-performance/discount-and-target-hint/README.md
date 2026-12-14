# Independent V328 discount and target-hint QA edits

Use exact private touch source `aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd`. No game HTML or art here.

- `node discount/fallback-cost.cjs EXACT_PRIVATE_TOUCH.html` verifies 48 paired fixtures with the active Terrin discount and 32 controls. Enter and controller A use the existing effective card price only for selection. 24 independent handler cases confirmed no gold, command, or price changes from selection.
- `node target-hint/test.cjs EXACT_PRIVATE_TOUCH.html` verifies 12 visible in-battle notice cases for Gölge Dikilitaşı and 48 other spell notices unchanged. The Turkish hint fits; the target clamp and aria-live are unchanged.

With the three earlier source fixes the nine anchors are disjoint. Projected SHA-256 `d2ab98108a083e70281a7e371fe5fe5e797af7441c3d694144a71879eaee235b` / 121,581,746 B. Changed inline motor passed JS syntax testing. Exact independent hashes and inverse anchors are in the recipes. No complete HTML emitted, native device test or release.