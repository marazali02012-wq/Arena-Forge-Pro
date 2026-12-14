#!/usr/bin/env bash
# Local signing only. The trusted upload certificate must come from Play Console.
set -euo pipefail
umask 077
# This QA tree includes Dot's Doruk R4 and late-result client, not the 7cd5ce8c or 65b8b721 bundles.
# Claude 14.12.2026: rebuilt twice (identical), embedded HTML c4170a64 verified, verify-managed-aab PASS, 18/18 nine-mode gate, P0.
EXPECTED_AAB_SHA256=fe9dd08d22388e659bf25fa47de04270897e81b386943004df41c5dd8a55d29f
[[ "$EXPECTED_AAB_SHA256" =~ ^[0-9a-f]{64}$ ]] || { echo '327-M QA: final AAB hash not approved; signing blocked' >&2; exit 1; }
root=$(cd "$(dirname "$0")/../.." && pwd)
input=$(realpath "${1:?unsigned RC1.5 bundle required}")
output=${2:?new signed bundle path required}
[[ ! -e "$output" && ! -L "$output" ]]
: "${BUNDLETOOL:?bundletool-all-1.18.3.jar required}"
[[ $(sha256sum "$BUNDLETOOL" |cut -d' ' -f1) == a099cfa1543f55593bc2ed16a70a7c67fe54b1747bb7301f37fdfd6d91028e29 ]]
dir=$(mktemp -d "$(dirname "$output")/.rc327.XXXXXXXX")
trap 'rm -rf -- "$dir"' EXIT
cp "$input" "$dir/input.aab"
[[ $(sha256sum "$dir/input.aab"|cut -d' ' -f1) == "$EXPECTED_AAB_SHA256" ]]
# Exact managed + Doruk R4 client independently reproduced by Dot 2b008045.
python3 -I - "$dir/input.aab" <<'PY'
import hashlib,sys,zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    if hashlib.sha256(z.read('base/assets/www/index.html')).hexdigest()!='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743':
        raise SystemExit('bundle does not carry the 327-M client HTML')
PY
java -jar "$BUNDLETOOL" validate --bundle="$dir/input.aab" >/dev/null
bash "$root/tools/sign-aab.sh" "$dir/input.aab" "$dir/signed.aab"
java -jar "$BUNDLETOOL" validate --bundle="$dir/signed.aab" >/dev/null
python3 -I - "$dir/input.aab" "$dir/signed.aab" <<'PY'
import sys,zipfile
with zipfile.ZipFile(sys.argv[1]) as a, zipfile.ZipFile(sys.argv[2]) as b:
    if len(set(b.namelist())) != len(b.namelist()) or b.testzip():
        raise SystemExit('bad signed ZIP')
    for name in a.namelist():
        if not name.startswith('META-INF/') and a.read(name)!=b.read(name):
            raise SystemExit('changed bundle payload')
    if any(not name.startswith('META-INF/') for name in set(b.namelist())-set(a.namelist())):
        raise SystemExit('unexpected signed bundle entry')
PY
ln "$dir/signed.aab" "$output"
sha256sum "$output"
