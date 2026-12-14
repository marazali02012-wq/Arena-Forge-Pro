#!/bin/sh
# Private proof only; inputs must be exact R4 and independently verified M41.
set -eu
[ "$#" = 3 ] || { echo 'usage: compose.sh R4.html M41.html NEW_PRIVATE_OUTPUT_DIRECTORY' >&2; exit 2; }
R=$1 M41=$2 D=$3
P=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
umask 077
mkdir "$D"
test "$(sha256sum "$M41" | cut -d' ' -f1)" = d9fa0f4cd825fa682d68a0aa9ed4fe40f949c25aa546c4eb1ff4d622de4753a7
python3 "$P/m56/guard.py" "$R" "$M41" > "$D/m41-m56.html"
test "$(sha256sum "$D/m41-m56.html" | cut -d' ' -f1)" = a9e6c065469e238e35904b0bcff50727b94e78cf9bf7dd4eb3923e36e94f9bd8
sha256sum "$D/m41-m56.html"
