#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
cd "$root"
export HOME="$root/home" ANDROID_USER_HOME="$root/user"
mkdir -p "$HOME" "$ANDROID_USER_HOME"
export QA_AVD_HOME="$(mktemp -d /tmp/arena-android-avd.XXXXXX)"
export TMPDIR="$QA_AVD_HOME/tmp"; mkdir -p "$TMPDIR"
bash boot-compatible.sh >emulator-compatible.log 2>&1 &
emu=$!
trap 'kill "$emu" 2>/dev/null || true' EXIT
bash smoke-resumable.sh >smoke-compatible.log 2>&1
