# V328 independent source QA: M41, M58, WebGL

Private source baseline 81492cfd, not the fe3676c0 common candidate. Apply only to the exact full baseline in result.json. The composition verifies unique non-overlapping edits, original isolated hashes, reverse round-trip and touched script syntax. No assets or HTML included.

- M41: 144 controlled cases (48 ghost fireballs suppressed before impact, 96 unchanged). Genuine post-impact effects and wire unchanged.
- M58: 48 controlled cases (24 overlapping bite visuals with lazy UID corrected, 24 preassigned-ID controls unchanged). HP, release and packets match.
- WebGL: 96 paired dispatch cases, identical draw/flush order and state; removes the unused depth-scan result. This is not a 2D hitch fix and not an FPS measurement.

The tests above are isolated source tests, not full-match, Android or release acceptance. The combined artifact was validated for source composition, not tested in a full match.
