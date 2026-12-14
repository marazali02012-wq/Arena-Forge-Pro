# M16/M17 Canvas restoration repaint (source QA)

Private source c36edf5c424f5d725bbbb9d0b0cd70abd5ac82e54243b3a0507c724a950ec890 → candidate 9ece550909d808eb384f1a69159a5e9f3a4762a40163720a0f38e4257f88bab8 (121,583,205 B). Private input retained.

The Canvas contextrestored handler repaints at zero elapsed and movement. Preserve the last walk frame on that exact restore only if the same view, tick, location, health and facing still match. Real resize, hurt, death, stun and next ordinary gait remain unchanged.

Run node recipe.cjs - on the exact private candidate stream to verify hashes and byte-exact inverse. Run node event-test.cjs - red and node event-test.cjs - green on two input streams for all 44 paired source fixture scenarios; 8 early idle outputs corrected, 36 unchanged. Independently 20 scoped checks passed. Changed in-memory motor script syntax passed. No browser context-loss reproduction, Android, real match, measured performance or game release.