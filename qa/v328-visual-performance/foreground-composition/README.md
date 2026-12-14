# Compose the previously reviewed V328 pause and foreground changes

From this directory, run `python compose.py /path/to/private-aec19030.html ../manual-pause/manual-pause-edit.json ../foreground-overlays/overlay-edit.json` to check the exact input and report the output digest. This doesn't create a new file.

Optional `--emit` writes the verified byte stream on stdout. Redirect only to a **new** path under the private QA workspace; never overwrite the input or publish the output. For an exact combined input, add `--reverse` to restore the earlier touch QA bytes.

Proven forward stream: 121,581,642 B, `98031ceb16ba783a85df45c765c8502650264c9147b1d62dd1b6abf0ae33f2b8`. The reverse of the emitted stream matched `aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd` byte-for-byte by SHA-256. Wrong-direction input emits zero bytes. Neither source edit was changed. This is reproducible build/rollback verification, not a new playtest, Android test, archive, or release.