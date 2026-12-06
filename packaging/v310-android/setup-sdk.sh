#!/usr/bin/env bash
set -euo pipefail
sdk="${RUNNER_TEMP:?}/afp-sdk"
mkdir -p "$sdk/cmdline-tools"
archive="$RUNNER_TEMP/afp-android-tools.zip"
curl -fsSL --retry 3 -o "$archive" https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
printf '%s  %s\n' 2d2d50857e4eb553af5a6dc3ad507a17adf43d115264b1afc116f95c92e5e258 "$archive" | sha256sum -c
unzip -q "$archive" -d "$sdk/cmdline-tools"
mv "$sdk/cmdline-tools/cmdline-tools" "$sdk/cmdline-tools/latest"
manager="$sdk/cmdline-tools/latest/bin/sdkmanager"
set +o pipefail
yes | "$manager" --sdk_root="$sdk" --licenses > "$RUNNER_TEMP/afp-android-licenses.log"
set -o pipefail
if [[ ${1:-} == build ]]; then
  "$manager" --sdk_root="$sdk" "platforms;android-36" "build-tools;36.0.0"
  test -f "$sdk/platforms/android-36/android.jar"
fi
{
  echo "ANDROID_HOME=$sdk"
  echo "ANDROID_SDK_ROOT=$sdk"
} >> "${GITHUB_ENV:?}"
echo "$sdk/cmdline-tools/latest/bin" >> "${GITHUB_PATH:?}"
