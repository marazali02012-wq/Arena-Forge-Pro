#!/bin/bash
# Runs a command against a brand-new disposable PostgreSQL 16 cluster (never production).
# usage: yayin/rc1/fresh-pg.sh node --test yayin/rc1/server-db-chain.cjs
set -e
PGB=${PGB:-/usr/lib/postgresql/16/bin}; P=${AFP_PG_DIR:-/var/tmp/afp-pg}
su postgres -c "$PGB/pg_ctl -D $P/data -m immediate stop" >/dev/null 2>&1 || true
rm -rf "$P"; mkdir -p "$P"; chown postgres:postgres "$P"
su postgres -c "$PGB/initdb -D $P/data -A trust -U postgres >/dev/null && $PGB/pg_ctl -D $P/data -o '-p 55432 -k $P' -l $P/log start >/dev/null"
DB=${AFP_PG_DBNAME:-afp_qa}
sleep 1.5; su postgres -c "$PGB/createdb -h $P -p 55432 -U postgres $DB"
export PGHOST=$P PGPORT=55432 PGUSER=postgres PGDATABASE=$DB AFP_DISPOSABLE_DB=yes
"$@"
