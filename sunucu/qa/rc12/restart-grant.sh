#!/usr/bin/env bash
# Rehearse with separate Node processes and a private, socket-only PostgreSQL.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PGB=${PGB:-/usr/lib/postgresql/16/bin}
yayin/rc1/fresh-pg.sh bash -eu <<'INNER'
node yayin/rc1/astra-sql-base.cjs "$PWD/sunucu"
ctl=("$PGB/pg_ctl")
if (( EUID == 0 )); then ctl=(runuser -u postgres -- "${ctl[@]}"); fi
for phase in seed claim replay; do
  if [[ "$phase" != seed ]]; then
    "${ctl[@]}" -D "$PGHOST/data" -m fast -w -l "$PGHOST/log" restart
  fi
  node sunucu/qa/rc12/restart-grant.cjs "$phase"
done
INNER
