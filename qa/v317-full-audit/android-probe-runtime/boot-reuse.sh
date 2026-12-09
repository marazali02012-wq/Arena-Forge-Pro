#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
export ANDROID_HOME="$root/sdk" ANDROID_SDK_ROOT="$root/sdk" ANDROID_AVD_HOME="${QA_AVD_HOME:-$root/avd}"
export ANDROID_USER_HOME="$root/user" XDG_CONFIG_HOME="$root/config" XDG_RUNTIME_DIR="$root/xdg-run"
mkdir -p "$ANDROID_AVD_HOME/arena30.avd" "$ANDROID_USER_HOME" "$XDG_CONFIG_HOME" "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"
image="system-images/android-30/default/x86_64"
for i in $(seq 1 100); do
 [ -x "$ANDROID_HOME/emulator/emulator" ] && [ -f "$ANDROID_HOME/$image/system.img" ] && [ ! -f "$root/system30.zip" ] && break
 sleep 2
done
test -f "$ANDROID_HOME/$image/system.img"
cat >"$ANDROID_AVD_HOME/arena30.ini" <<EOF
avd.ini.encoding=UTF-8
path=$ANDROID_AVD_HOME/arena30.avd
target=android-30
EOF
cat >"$ANDROID_AVD_HOME/arena30.avd/config.ini" <<EOF
avd.ini.encoding=UTF-8
AvdId=arena30
abi.type=x86_64
hw.cpu.arch=x86_64
hw.cpu.ncore=2
hw.lcd.width=360
hw.lcd.height=740
hw.lcd.density=160
hw.ramSize=2048
disk.dataPartition.size=768M
image.sysdir.1=$image
tag.id=default
tag.display=Default
showDeviceFrame=no
hw.gpu.enabled=yes
hw.gpu.mode=swiftshader_indirect
hw.keyboard=yes
PlayStore.enabled=false
EOF
"$ANDROID_HOME/platform-tools/adb" start-server >/dev/null
data="$ANDROID_AVD_HOME/arena30.avd/userdata-custom.img"
if [[ ! -s "$data" ]]; then
truncate -s 1024M "$data"
LD_LIBRARY_PATH="$root/e2/root/usr/lib/x86_64-linux-gnu" "$root/e2/root/usr/sbin/mke2fs" -t ext4 -O encrypt,quota,project,^orphan_file,^metadata_csum_seed -q -F -m 0 "$data"
fi
export ANDROID_I_WANT_MY_TCG=yes
exec "$ANDROID_HOME/emulator/emulator" @arena30 -data "$data" -port 5558 -partition-size 1024 -accel off -show-kernel -no-window -no-audio -no-snapshot -no-boot-anim -gpu swiftshader_indirect -dns-server 127.0.0.1 -skip-adb-auth -no-metrics
