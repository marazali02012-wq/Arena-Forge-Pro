#!/usr/bin/env bash
# Rebuild the accepted isolated candidate, not the active game or a release.
# Usage: bash qa/v310/roster-vfx-method/rebuild.sh ORIGINAL_INDEX OUTPUT_INDEX
set -euo pipefail
if [ "$#" -ne 2 ]; then printf '%s\n' "Usage: $0 ORIGINAL_INDEX OUTPUT_INDEX" >&2; exit 2; fi
src=$(realpath "$1")
out=$(realpath -m "$2")
expected=a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf
root=$(cd "$(dirname "$0")/.." && pwd)
if [ "$src" = "$out" ] || [ -e "$out" ] || [ "$(sha256sum "$src" | cut -d ' ' -f 1)" != "$expected" ]; then
    printf '%s\n' "Need the exact active V310 baseline HTML and a separate output path" >&2
    exit 1
fi
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
idx=0
for patch in \
    m01-fbx/patch-m01.py m02-fbx/patch-m02.py m02-footing/patch-m02-footing.py \
    m02-ward-vfx/patch-ward.py m02-impact-vfx/patch-impact.py slow-frost-vfx/patch-slow.py \
    status-cues-vfx/patch-status.py shared-ward-vfx/patch-shared-ward.py freeze-vfx/patch-freeze.py \
    m01-fx3d/patch.py m01-basic-3d/patch.py m01-life-3d/patch.py grave-markers-59/patch.py \
    m02-shield-solid/patch.py m02-basic-bash/patch.py m03-frost-flight/patch.py \
    m03-normal-arrow/patch.py m04-ground-landing/patch.py m04-horn-contact/patch.py \
    m05-wind-contact/patch.py m05-dagger-contact/patch.py m06-aircut/patch.py m07-stone-contact/patch.py m07-tunnel-ridge/patch.py m08-shadow-cut/patch.py m08-needle/patch.py m09-hammer/patch.py m09-metal-contact/patch.py m01-fbx-normal/patch.py m01-fbx-special/patch.py m03-fbx-bow/patch.py m04-fbx-ram/patch.py m05-fbx-daggers/patch.py m06-fbx-dive/patch.py m07-fbx-earth/patch.py m08-fbx-shadow/patch.py m09-fbx-hammer/patch.py m01-video-caption/patch.py m01-first-step/patch.py m02-m10-video-caption/patch.py m10-fbx-duel/patch.py m11-fbx-staff/patch.py m10-rigid-audit/patch-rigid.py m12-fbx-spear/patch.py m13-fbx-axe/patch.py m14-fbx-samurai/patch.py m15-fbx-orc/patch.py m16-fbx-bone/patch.py m17-fbx-ward/patch.py m18-fbx-ice/patch.py m19-fbx-frost-guard/patch.py m20-fbx-ember/patch.py m21-fbx-gold/patch.py m22-fbx-ayaz/patch.py m23-fbx-amber/patch.py m24-fbx-polar/patch.py m25-fbx-forge/patch.py m26-fbx-stone/patch.py m27-fbx-crystal/patch.py m28-fbx-lava/patch.py m29-fbx-root/patch.py m30-fbx-fire/patch.py m30-fire-strength/patch.py m29-power-review/patch.py m28-power-review/patch.py m27-power-review/patch.py m31-fbx-ice/patch.py m32-fbx-scout/patch.py m33-fbx-arbalet/patch.py m34-fbx-pierce/patch.py m35-fbx-blast/patch.py m36-fbx-ember/patch.py m37-fbx-cart/patch.py m38-fbx-frost-spear/patch.py m39-fbx-magic-seal/patch.py m40-fbx-twin-sparks/patch.py m41-fbx-kor-cemberi/patch.py m42-fbx-night/patch.py m43-fbx-first-light/patch.py m44-fbx-soul-share/patch.py m45-fbx-spirit-host/patch.py m46-fbx-poison-flask/patch.py m47-fbx-taze-filiz/patch.py m48-fbx-shadow-hunt/patch.py m49-fbx-chain-confirmation/patch.py m50-fbx-ayaz-ezgisi/patch.py m51-fbx-kar-feneri/patch.py m52-fbx-gate-repair/patch.py m53-fbx-frost-knot/patch.py m54-fbx-broken-cord/patch.py m55-fbx-clock-field/patch.py m56-fbx-spore-drum/patch.py m57-fbx-pearl-fan/patch.py m58-fbx-shadow-jaw/patch.py m59-fbx-chain-hook/patch.py shared-absorb-contact/patch-absorb.py portal-storm-reflect/patch.py shared-vulnerability-badge/patch.py shared-stun-spark/patch.py shared-burning-toxin/patch.py boss-hydra-acid/patch.py spell-ash-ring/patch.py spell-portal-rebound/patch.py spell-soul-ash/patch.py spell-meteor-cinders/patch.py spell-kor-yemini/patch.py spell-storm-hammer-splash/patch.py
do
    idx=$((idx+1))
    next="$tmp/$idx.html"
    python "$root/$patch" "$src" "$next"
    if [ "$(dirname "$src")" = "$tmp" ]; then rm -f -- "$src"; fi
    src="$next"
done
mv -- "$src" "$out"
sha256sum -- "$out"
