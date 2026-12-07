#!/usr/bin/env bash
set -u
qa="$PWD/qa/v315-matched"
results="$PWD/native-battle-results"
status=0
for cell in 1:base 1:candidate 2:candidate 2:base 3:base 3:candidate; do
  pair=${cell%:*}
  variant=${cell#*:}
  if ! AF_NATIVE_PROFILE=low AF_NATIVE_OUT="$results/$pair/$variant" bash "$qa/run.sh" "$RUNNER_TEMP/arena-$variant.apk"; then
    echo "FAILED $cell" | tee -a "$results/failed.txt"
    status=1
  fi
done
python3 "$qa/summarize.py" "$results" || status=1
exit "$status"
