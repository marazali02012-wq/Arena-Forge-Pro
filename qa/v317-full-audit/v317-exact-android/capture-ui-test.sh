capture_ui() {
  local target="$1" remote=/sdcard/arena-v317-guest.xml
  rm -f -- "$target"
  adb shell rm -f "$remote" || return 1
  adb shell uiautomator dump "$remote" >/dev/null || return 1
  adb pull "$remote" "$target" >/dev/null 2>&1 || { rm -f -- "$target"; return 1; }
  [[ -s "$target" ]]
}
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mode=missing
adb() {
 if [[ $1 == shell ]]; then return 0; fi
 if [[ $mode == missing ]]; then return 1; fi
 printf '<hierarchy/>\n' > "$3"
}
printf 'old XML' > "$work/window.xml"
if capture_ui "$work/window.xml"; then exit 5; fi
test ! -e "$work/window.xml"
mode=ready
capture_ui "$work/window.xml"
grep -Fx '<hierarchy/>' "$work/window.xml"
