# V320 G01 + G12 V2 bağımsız birleşik test

Exact V320 585578e4… / combined b8ed48528f1a324ff84725821c5227c8d2640b021caaba4f13fa8563b7a7fb1c. G01 anchored patch from b4f50883b227636578ff3fa8e5775fe9cd2c6b7a; G12 V2 b3e87574fb952c7d5bcac8f6513d2ecae33152b7. Composition: V320 → g12-full-rect.py → compose-g01-g12.py with exact combat apply-g01.py, requires script SHA 172fe0844db4b944c5f27ad3a680be36794e6aeec989b3b46d5e7148969450be before use. No production update.

- G01 fixed-step Canvas: 12 cases / 1320 steps, world/HP/phase/hit/portal/game RNG identical, +7.137–7.732 CSS px opposed head spacing. Presentation Math.random counted separately; G02 original mismatch not reproduced and remains open.
- G12 actual Canvas + DOM configured crowd/large QA pill: 2×64 steps, original 41+41 overlaps → 0+0, no omitted labels, same measured rectangles as standalone V2. Same mechanics and combat RNG. [Real 740/800 Chromium frame crop](G12-hud-real.jpg) shows which first draft was rejected and the second now readable. Crop does not resize game; gallery thumbnails are reduced for layout. Existing game renderer/session, QA-only enlarged pill is not representative of ordinary gameplay.
- Remaining: natural match UI fallback, real device, WebGL G12, sword/FX overlap, G02 original and full build regression. This branch is isolated QA evidence; not a release, app integration, or public deploy.
