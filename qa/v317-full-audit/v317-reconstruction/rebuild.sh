#!/usr/bin/env bash
# Reconstruct the reviewed browser candidate, not an Android release.
set -euo pipefail
if [[ $# -ne 2 ]]; then printf 'Kullanım: bash rebuild.sh <V316-index.html> <yeni-V317.html>\n' >&2; exit 2; fi
src=$1 out=$2
here=$(CDPATH='' cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
if [[ -e "$out" || -L "$out" ]]; then printf 'Çıktı yolu zaten var.\n' >&2; exit 2; fi
hash() { sha256sum -- "$1" | cut -d' ' -f1; }
if [[ "$(hash "$src")" != 28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687 ]]; then
  printf 'Kaynak beklenen V316 ile aynı değil.\n' >&2; exit 2
fi
if [[ "$(hash "$here/candidate.diff")" != 86466ee3596d0331759e66181fc82eb7f9a4944841e4ab863ab2b54cd707d1ab ]]; then
  printf 'Yama dosyası beklenen içerikte değil.\n' >&2; exit 2
fi
temp=$(mktemp -- "$(dirname -- "$out")/.arena-v317.XXXXXXXX")
trap 'rm -f -- "$temp"' EXIT
patch --batch --forward --fuzz=0 -o "$temp" -- "$src" < "$here/candidate.diff"
if [[ "$(hash "$temp")" != 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc ]]; then
  printf 'Üretilen HTML beklenen aday ile aynı değil.\n' >&2; exit 2
fi
ln -T -- "$temp" "$out"
printf 'Doğrulandı: %s\n' "$(hash "$out")"
