#!/bin/bash
set -eu
R="${0%/*}"
python -P "$R/check325.py" "$1" > "$R/compat.json"
python -P "$R/M28/m28-candidate.py" "$1" > "$R/M28/target-checks.json"
python -P "$R/M32/m32_atom.py" "$1" > "$R/M32/target-checks.json"
