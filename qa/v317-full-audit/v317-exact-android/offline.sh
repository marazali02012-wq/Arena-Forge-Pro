#!/usr/bin/env bash
set -euo pipefail
here="$(cd -- "$(dirname -- "$0")" && pwd)"
tools="$(realpath "$here/../android-tools")"
export JAVA_HOME="$tools/jdk21" ANDROID_HOME="$tools/sdk" ANDROID_SDK_ROOT="$tools/sdk"
export GRADLE_USER_HOME="$tools/gradle-cache" ANDROID_USER_HOME="$here/android-user" XDG_CONFIG_HOME="$here/xdg"
mkdir -p "$ANDROID_USER_HOME" "$XDG_CONFIG_HOME"
(cd "$here/local-maven" && sha256sum -c "$here/maven-sha256.txt")
cd "$here/project"
test -f app/src/main/assets/www/index.html && test ! -L app/src/main/assets/www/index.html
echo '1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2  app/src/main/assets/www/index.html' | sha256sum -c -
test "$(grep -Fxc 'versionCode=317' version.properties)" = 1
"$tools/gradle-8.13/bin/gradle" --no-daemon --offline --max-workers=2 -Pandroid.aapt2FromMavenOverride="$tools/sdk/build-tools/36.0.0/aapt2" :app:assembleDebug
apk=app/build/outputs/apk/debug/app-debug.apk
"$ANDROID_HOME/build-tools/36.0.0/aapt2" dump badging "$apk" > "$here/badging.txt"
grep -E "^package: name='com\.arenaforgepro\.game\.v317test' versionCode='317'" "$here/badging.txt"
unzip -p "$apk" assets/www/index.html | sha256sum | grep '^1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2'
"$ANDROID_HOME/build-tools/36.0.0/apksigner" verify --verbose "$apk" > "$here/verify-signature.txt"
sha256sum "$apk"
