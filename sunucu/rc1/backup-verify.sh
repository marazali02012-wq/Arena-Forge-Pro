#!/usr/bin/env bash
# Claude 13.12.2026 · decrypt an archive from backup-encrypt.sh into a new private folder and check every file against its
# inner manifest. Run only where the owner's secret key is (their device or a session they control); never commit the output.
# usage: backup-verify.sh ARCHIVE OUT_DIR [age identity file]    (OpenPGP: uses the current GNUPGHOME / OpenKeychain export)
set -euo pipefail
umask 077
arc=$(realpath "${1:?archive}"); dest=${2:?new output dir}
[[ ! -e "$dest" ]] || { echo "output exists" >&2; exit 1; }
[[ -f "$arc.sha256" ]] && (cd "$(dirname "$arc")" && sha256sum -c --quiet "$(basename "$arc").sha256")
mkdir -m 700 "$dest"
if [[ -n "${3:-}" ]]; then age -d -i "$3" "$arc" | tar -C "$dest" -xf -
else gpg --batch -q -d "$arc" | tar -C "$dest" -xf -; fi
(cd "$dest" && sha256sum -c --quiet MANIFEST.sha256) && echo "all $(wc -l < "$dest/MANIFEST.sha256") files match the manifest"
