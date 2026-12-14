# Reversible assembly for the five reviewed V328 fixes

Run from this directory:

```
python compose.py /private/exact-touch.html ../manual-pause/manual-pause-edit.json ../foreground-overlays/overlay-edit.json \
  --mixed-recipe ../mixed-selection/mixed-selection-edit.json \
  --discount-recipe ../discount-and-target-hint/discount/fallback-cost-edit.json \
  --hint-recipe ../discount-and-target-hint/target-hint/edit.json
```

Exact output: 121,581,746 bytes / SHA-256 `d2ab98108a083e70281a7e371fe5fe5e797af7441c3d694144a71879eaee235b`. Without both of the last pair, the three-fix mode is unchanged (e884b3d7). Without any optional flags, the two-fix mode is unchanged (98031ceb). All three versions were emitted as complete private byte streams, checked, and reversed to the original aec19030 SHA. A partial discount/hint request emits no data. No permanent game file was created or published in this commit. Optional `--emit` is binary stdout; use a new private destination only and never overwrite existing inputs. Add `--reverse` to invert on the exact matching combined file. No full match, Android, or release signoff.

## Add the accepted offline Escape fix

Append `--escape-recipe ../held-escape/held-escape-edit.json` to the full command above. SHA-256 `ed181d48b622c556b060eeb63264a99f38f60bbfd367d4c9868c0b12e3e48a77`, 121,581,893 bytes. The complete six-fix stream was emitted privately to memory, syntax-checked for the changed inline motor, reversed to the original SHA and cross-checked alongside the still-supported five-fix mode. Passing the Escape recipe without the full five-fix plan produces no bytes. This is source/package preparation, not a finished V328 APK, on-device test or deployment.

## Add Fırtına Siperi notice parity

Append `--ward-recipe ../ward-parity/direct-edit.json` to the full six-fix command. Exact SHA-256 `c36edf5c424f5d725bbbb9d0b0cd70abd5ac82e54243b3a0507c724a950ec890`, 121,582,177 bytes. Emitted full private stream hash, changed-script syntax and byte-exact reversal verified; six-fix mode unchanged. File was not persisted or distributed. APK and native playtesting are pending.
