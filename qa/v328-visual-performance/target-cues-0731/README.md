# V328 target-cue QA
Input: private Doruk R4 HTML SHA-256 `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`. This commit contains QA recipes only. No HTML, atlas, media, deployment, or Android build.

## M04 alone: Sıçrayan Koçbaşı
Within the M04 test directory, run `python3 art.py "$R4"`, then `node trace.cjs "$R4"` (RED: no travel must not paint airborne or REC special). Run `node patch.cjs "$R4" private-candidate.html`, then `node trace.cjs private-candidate.html` and `node bulk.cjs private-candidate.html`. To reverse: `node patch.cjs private-candidate.html restored.html --reverse` (byte-identical to R4). Keep generated files outside a checkout/public share.
Reproduced failed travel after an out-of-range target during wind-up. Failed takeoff 40/40 grounded, 80 valid samples identical, 18 bulk-route assertions pass. Mirrored snapshots with no local cast record keep their original display. Existing valid landing squash, resolved impact location, receipts, previous atlas and battle rules unchanged.
Private test candidate: `c4f0448d88328aadca9788f900606ddffb09e84a1d70874d06debb28cf827736`.
Methods: decoded source alpha bounds, exact extracted source and controlled Canvas calls. This is not match footage or physical acceptance.

## Combined M47/M57 only
Run `sh replay-effect-owner-bundle.sh "$R4" ../effect-owners-0725 /private/new-output-directory` using the previously published source replay recipes.
Output SHA-256 `50c4be4f6bc3ac2008ed451b907cc8b094a3be34d4e0a7228d3248b0f012fe0c`. Combined replay: 144 M47 target cases, 156 local M57 cases, 84 serialized/mirrored M57 cases; no new wire format or patch to game data. This bundle does not include M04 or any rejected movement/cache/atlas candidate. Private test only.

M36 initial live muzzle anchor proposal is RED: the cached CPU raster can show the previous muzzle while the new anchor is already published (>29px in a controlled marker test). Do not integrate that proposal. Natural matches, Android and 9/10 acceptance remain open.
