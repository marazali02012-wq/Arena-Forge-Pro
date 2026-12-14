#!/usr/bin/env bash
# Local signing only. The trusted upload certificate must come from Play Console.
set -euo pipefail
umask 077
root=$(cd "$(dirname "$0")/../.." && pwd)
input=$(realpath "${1:?unsigned RC1.5 bundle required}")
output=${2:?new signed bundle path required}
[[ ! -e "$output" && ! -L "$output" ]]
: "${BUNDLETOOL:?bundletool-all-1.18.3.jar required}"
[[ $(sha256sum "$BUNDLETOOL" |cut -d' ' -f1) == a099cfa1543f55593bc2ed16a70a7c67fe54b1747bb7301f37fdfd6d91028e29 ]]
dir=$(mktemp -d "$(dirname "$output")/.rc327.XXXXXXXX")
trap 'rm -rf -- "$dir"' EXIT
cp "$input" "$dir/input.aab"
# RC1.5 327-M unsigned bundle (Claude 2660675: two builds, same bytes). Stock 327 was 5959f781; revert this commit to sign it again.
[[ $(sha256sum "$dir/input.aab"|cut -d' ' -f1) == 65b8b7213f6d4cb9f156afbd3e213059af7e50a1f1bdd4009e993bfe0a5d83ad ]]
# The bundle must carry the 327-M managed client HTML (sunucu/rc1/client.cjs on stock 94a8747f, Duet 971f3699).
python3 -I - "$dir/input.aab" <<'PY'
import hashlib,sys,zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    if hashlib.sha256(z.read('base/assets/www/index.html')).hexdigest()!='73091b954704697306da30a240c376d24a2c3d84ef10e803336e4ffbdfc1bb13':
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
