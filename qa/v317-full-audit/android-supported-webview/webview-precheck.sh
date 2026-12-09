#!/usr/bin/env bash
set -euo pipefail
mkdir -p upgrade-evidence
adb shell dumpsys webviewupdate | tee upgrade-evidence/supported-webview.txt
major="$(sed -nE 's/.*Current WebView package .*, ([0-9]+)\..*/\1/p' upgrade-evidence/supported-webview.txt)"
if [[ ! "$major" =~ ^[0-9]+$ ]] || ((major < 87)); then
 echo 'Runner did not provide a WebView with CSS inset support; do not evaluate migration.' >&2
 exit 84
fi
