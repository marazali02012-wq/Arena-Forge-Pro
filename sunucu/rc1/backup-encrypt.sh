#!/usr/bin/env bash
# Claude 13.12.2026 · encrypt a private backup folder to the owner's PUBLIC key (OpenPGP .asc, e.g. OpenKeychain on Android,
# or an age recipient "age1…"). No passphrase or secret key ever passes through this script, a repository or a chat.
# usage: backup-encrypt.sh BACKUP_DIR RECIPIENT(.asc file | age1…) OUTPUT(.tar.gpg|.tar.age)
# Writes OUTPUT and OUTPUT.sha256 (ciphertext hash) and prints the plaintext manifest hash. Verify with backup-verify.sh.
set -euo pipefail
umask 077
src=$(realpath "${1:?backup dir}"); rcpt=${2:?recipient}; out=${3:?output}
[[ ! -e "$out" ]] || { echo "output exists" >&2; exit 1; }
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
# Deterministic tar of the folder (names sorted, fixed owner/mtime) with an inner manifest.
(cd "$src" && find . -type f ! -name MANIFEST.sha256 -print0 | sort -z | xargs -0 sha256sum) > "$work/MANIFEST.sha256"
tar --sort=name --owner=0 --group=0 --numeric-owner --mtime='2026-12-13 00:00Z' -C "$src" -cf "$work/b.tar" . -C "$work" MANIFEST.sha256
if [[ "$rcpt" == age1* ]]; then
  age -r "$rcpt" -o "$out" "$work/b.tar"
else
  [[ -f "$rcpt" ]] || { echo "recipient must be an OpenPGP public key file or an age1 recipient" >&2; exit 1; }
  export GNUPGHOME="$work/gnupg"; mkdir -m 700 "$GNUPGHOME"
  gpg --batch -q --import "$rcpt"
  if gpg --batch --list-secret-keys --with-colons 2>/dev/null | grep -q '^sec'; then echo "recipient file holds a SECRET key; send only the public key" >&2; exit 1; fi
  fpr=$(gpg --batch --list-keys --with-colons | awk -F: '/^fpr/{print $10; exit}')
  gpg --batch -q --trust-model always --cipher-algo AES256 --compress-algo none -r "$fpr" -o "$out" -e "$work/b.tar"
  echo "encrypted to OpenPGP key $fpr"
fi
sha256sum "$out" | tee "$out.sha256"
echo "plaintext manifest $(sha256sum "$work/MANIFEST.sha256" | cut -d' ' -f1)"
