#!/usr/bin/env bash
# Resolve only the installed SDK; do not install the obsolete tools package.
set -euo pipefail
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-/usr/local/lib/android/sdk}}"
manager="$sdk/cmdline-tools/latest/bin/sdkmanager"
if [[ ! -x "$manager" ]]; then
    manager=''
    while IFS= read -r candidate; do
        if [[ -x "$candidate" ]]; then manager="$candidate"; break; fi
    done < <(find "$sdk/cmdline-tools" -mindepth 3 -maxdepth 3 -type f -name sdkmanager 2>/dev/null | sort -Vr)
fi
if [[ -z "$manager" || ! -x "$manager" ]]; then
    echo "Installed Android sdkmanager not found under $sdk" >&2
    exit 1
fi
printf '%s\n' "$manager"
