#!/usr/bin/env bash
# No emulator launch here. Use two separate disposable official AVDs, sequentially.
set -euo pipefail
[[ $# == 3 ]] || { echo 'Usage: preflight.sh donor|target EMULATOR_SERIAL TMP_STAGE' >&2; exit 2; }
mode=$1 serial=$2 stage=$3
[[ "$serial" =~ ^emulator-[0-9]+$ && "$stage" = /* && "$stage" != *:* ]]
A=(adb -s "$serial")
web=com.google.android.webview
lib=com.google.android.trichromelibrary
provider_re='^  Current WebView package \(name, version\): \(com\.google\.android\.webview, 120\.0\.6099\.193\)'
sdk="$("${A[@]}" shell getprop ro.build.version.sdk | tr -d '\r')"
abis="$("${A[@]}" shell getprop ro.product.cpu.abilist | tr -d '\r')"
[[ ",$abis," = *,x86_64,* ]]
echo "$sdk $abis"
fingerprint="$("${A[@]}" shell getprop ro.build.fingerprint | tr -d '\r')"
printf '%s\n' "$fingerprint"
"${A[@]}" shell pm path com.arenaforgepro.game > "$stage/game-path-$mode.txt" || true
! grep -q '^package:' "$stage/game-path-$mode.txt"
collect() {
    local package=$1 dest=$2 fallback=${3:-}
    local paths i=0 src stem
    mkdir "$dest"
    paths=$("${A[@]}" shell pm path "$package" | tr -d '\r' | sed -n 's/^package://p') || true
    if [[ -z "$paths" && "$fallback" == stock-lib ]]; then
        paths=$("${A[@]}" shell 'find /product /system /system_ext -type f -name "*.apk" 2>/dev/null' |
                tr -d '\r' | grep -Ei '/[^/]*(trichrome.?library|trichromelibrary)[^/]*/[^/]+\.apk$' | sort -u) || true
    fi
    [[ -n "$paths" ]]
    while IFS= read -r src; do
        [[ "$src" =~ ^/[[:alnum:]_./@=~+-]+\.apk$ && "$src" != *..* ]]
        ((i+=1)); stem="$dest/$i"
        "${A[@]}" pull "$src" "$stem.apk"
        apkanalyzer manifest print "$stem.apk" > "$stem.xml"
        apksigner verify --min-sdk-version 30 --max-sdk-version 30 --print-certs "$stem.apk" > "$stem.cert"
    done <<< "$paths"
}
case "$mode" in
 donor)
    [[ "$sdk" == 32 ]]
    "${A[@]}" shell dumpsys webviewupdate > "$stage/donor-provider.txt"
    grep -Eq "$provider_re" "$stage/donor-provider.txt"
    collect "$web" "$stage/web"
    collect "$lib" "$stage/lib" stock-lib
    (cd "$stage"; sha256sum web/*.apk lib/*.apk > donor.sha256)
    ;;
 target)
    [[ "$sdk" == 30 ]]
    (cd "$stage"; sha256sum -c donor.sha256)
    collect "$web" "$stage/old"
    python3 "$(dirname "$0")/verify.py" "$stage"
    shopt -s nullglob
    tuple() { local IFS=:; printf '%s' "$*"; }
    lib_apks=("$stage"/lib/*.apk); web_apks=("$stage"/web/*.apk)
    (("${#lib_apks[@]}" > 0 && "${#web_apks[@]}" > 0))
    # One package manager transaction, one colon-delimited split group per package.
    "${A[@]}" install-multi-package -r "$(tuple "${lib_apks[@]}")" "$(tuple "${web_apks[@]}")"
    "${A[@]}" shell cmd webviewupdate set-webview-implementation "$web"
    for i in {1..15}; do
        "${A[@]}" shell dumpsys webviewupdate > "$stage/target-provider.txt"
        if grep -Eq "$provider_re" "$stage/target-provider.txt" &&
           grep -Fq 'WebView package dirty: false' "$stage/target-provider.txt"; then exit 0; fi
        sleep 2
    done
    echo 'Test-only provider did not become active; discard the target AVD and stop' >&2
    exit 1
    ;;
 *) exit 2;;
esac
