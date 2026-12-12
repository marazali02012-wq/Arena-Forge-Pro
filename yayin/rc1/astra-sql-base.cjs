'use strict';
// Disposable-DB fixture for Astra's mode-ledger test: the same base schema Astra's migration test builds (roles, auth.uid,
// player_profiles, afp_mode_matches, afp_mode_match_players), then every RC1 migration file except mode-ledger.sql, committed.
// The mode-ledger test then loads mode-ledger.sql itself inside a transaction and rolls back. Never run against production.
// --import: also the Kolosus-tournament roles that production already has (afp_kt_verifier, afp_kt_recovery; created by Astra's
// champion tests and referenced by server-profile.fixture.sql) and enroll.sql, as Astra's qa/import.test.cjs expects.
// usage (via fresh-pg.sh): node yayin/rc1/astra-sql-base.cjs SUNUCU_DIR [--import]
const fs = require('fs'), path = require('path'), { Client } = require('pg');
(async () => {
  if (process.env.AFP_DISPOSABLE_DB !== 'yes') throw Error('disposable database only');
  const S = process.argv[2]; const t = fs.readFileSync(path.join(S, 'rc1/migration.test.cjs'), 'utf8');
  const pre = t.split("await q(`")[1].split("`);")[0];
  const files = ['01_kupa_otorite.sql', 'cloud.sql', 'kolosus/result.sql', 'rewards.sql'];
  const c = new Client(); await c.connect();
  try {
    await c.query('BEGIN'); await c.query(pre);
    if (process.argv.includes('--import')) await c.query("do $$begin if not exists(select from pg_roles where rolname='afp_kt_verifier') then create role afp_kt_verifier nologin; end if; if not exists(select from pg_roles where rolname='afp_kt_recovery') then create role afp_kt_recovery nologin; end if; end$$");
    if (process.argv.includes('--import')) files.push('enroll.sql');
    for (const f of files) await c.query(fs.readFileSync(path.join(S, f), 'utf8').replace(/^BEGIN;\s*$/m, '').replace(/^COMMIT;\s*$/m, ''));
    await c.query('COMMIT'); console.log('base schema ready:', files.join(', '));
  } catch (e) { await c.query('ROLLBACK').catch(() => {}); throw e; } finally { await c.end(); }
})().catch(e => { console.error(e.message); process.exit(1); });
