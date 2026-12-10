#!/usr/bin/env bash
set -eu
root="$(cd -- "$(dirname -- "$0")" && pwd)"
src="$(realpath "$1")"
out="$(realpath -m "$2")"
mkdir -p "$out"
export PYTHONPATH="$root${PYTHONPATH:+:$PYTHONPATH}"
: "${CHROME:?Set CHROME to the verified local Chromium executable}"
export CHROMIUM="$CHROME"
pin=a3fb7defeb4084006684f3438ce3f964bbcb7a198d4ac1b878b8c68de7b5c2e0
# Run all suites in series; failures are left intact and reported at the end.
failed=0
for suite in season trophy sky740 sky800 sefer740 sefer800 echo; do
 case "$suite" in
  season) args=(season.py "$src" "$out/season");;
  trophy) args=(trophy.py "$src" "$out/trophy");;
  sky740) args=(sky.py "$src" "$out/sky740" 740);;
  sky800) args=(sky.py "$src" "$out/sky800" 800);;
  sefer740) args=(sefer-740-settled.py "$src" "$pin" 740 "$out/sefer740");;
  sefer800) args=(sefer-800.py "$src" "$pin" 800 "$out/sefer800");;
  echo) args=(echo.py "$src" "$out/echo");;
 esac
 if timeout 200s python -u "$root/smoke/${args[0]}" "${args[@]:1}" >"$out/$suite.log" 2>&1; then
  echo "$suite PASS"
 else
  r=$?; echo "$suite FAIL exit=$r"; failed=1
 fi
done
exit "$failed"
