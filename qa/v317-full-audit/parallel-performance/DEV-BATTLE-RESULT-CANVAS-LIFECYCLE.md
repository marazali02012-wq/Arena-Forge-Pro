# Battle Canvas scheduler: exact 740 result checkpoint

Shared DEV `19865bae4dbfaa2938ab7c476e9dae027c40a937164dc224d4afb28c1f81db29`; Chromium local offline guest at 740×360, instrumented only. Native arena clock and ordinary card drag input; no forced kill, pause, or unit insertion. Actual result: elapsed 45.6941s, 9 input drag attempts, rival portal 0, own portal 32869. No page errors before checkpoint.

- Active battle: 769 tick, 632 full draws, 632 background draws; one inactive full/background draw at the outcome transition.
- Stable result sample, after 350 ms settle then 2.2 seconds observation: `playing=false`, RAF handle zero, zero tick/full/background calls. Retained Canvas is static: `visibility=visible` behind result, not ongoing rendering.
- Expected chest UI refresh continues twice during stable result and twice in home-before. No observed text-node changes during these stable windows. No demonstrated hot inactive battle task or repeated settled DOM work; do not patch chest timer based solely on static unconditional setters.
- Home-after/reentry **not executed**: the probe used inactive legacy and then AF39 menu controls; outer active AFQV result intentionally hides them. Source identifies actual `#end [data-afqv-act=go]` path (Arena → Kupa Yolu → visible road Back). This is a harness locator miss, not proof the game's visible return fails. Commit the checkpoint independently and do not call full sequence passed. No game source patch.

[Raw result checkpoint](dev-scene-lifecycle-result-checkpoint-740.json) · [Probe](probe-dev-scene-lifecycle.py)
