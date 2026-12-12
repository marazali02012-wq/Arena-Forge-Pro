#!/bin/bash
# One private socket-only PostgreSQL cluster per invocation. Never reuse a data directory.
set -euo pipefail
PGB=${PGB:-/usr/lib/postgresql/16/bin}
base=${AFP_PG_DIR:-/tmp}
[[ "$base" =~ ^/[a-zA-Z0-9_./-]+$ ]] || exit 2
mkdir -p "$base"
P=$(mktemp -d "$base/afp-pg.XXXXXXXX")
runner=()
if (( EUID == 0 )); then
  chown postgres:postgres "$P"
  runner=(runuser -u postgres --)
fi
cleanup() {
  if [[ -f "$P/data/postmaster.pid" ]]; then
    "${runner[@]}" "$PGB/pg_ctl" -D "$P/data" -m fast -w stop >/dev/null || return 1
  fi
  rm -rf -- "$P"
}
trap cleanup EXIT
"${runner[@]}" "$PGB/initdb" -D "$P/data" -A trust -U postgres >/dev/null
"${runner[@]}" "$PGB/pg_ctl" -D "$P/data" -o "-p 55432 -k $P -c listen_addresses=''" -l "$P/log" -w start >/dev/null
unset PGSERVICE PGHOSTADDR
export PGHOST="$P" PGPORT=55432 PGUSER=postgres PGDATABASE=${AFP_PG_DBNAME:-afp_qa} AFP_DISPOSABLE_DB=yes
# Node pg is already required by the test suite. Some distributions omit createdb.
node -e '
 const name=process.env.PGDATABASE;
 if(!/^[a-z][a-z0-9_]{0,62}$/.test(name))throw Error("invalid disposable database name");
 const db=new(require("pg").Client)({database:"postgres"});
 db.connect().then(()=>db.query("CREATE DATABASE "+name)).finally(()=>db.end());
'
"$@"
