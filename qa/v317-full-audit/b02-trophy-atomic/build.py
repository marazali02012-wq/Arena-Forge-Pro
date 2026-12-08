from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:3])
assert src.resolve()!=dst.resolve() and not dst.exists()
a=src.read_bytes()
assert hashlib.sha1(b'blob '+str(len(a)).encode()+b'\x00'+a).hexdigest()=='a766e53cb2e832a9bc0cfce3b3dfc1d200868ff8'
changes=[["  -- idempotent: aynı maç ikinci kez işlenmez\n","  -- Serialize all claims for the same match, even when player pairs differ.\n  perform pg_advisory_xact_lock(hashtextextended('afp:trophy:match:' || p_match_id, 0));\n  -- idempotent: aynı maç ikinci kez işlenmez\n"],["     and w.outcome in ('win','draw') and l.outcome in ('loss','draw');","     and ((coalesce(p_draw,false) and w.outcome = 'draw' and l.outcome = 'draw')\n       or (not coalesce(p_draw,false) and w.outcome = 'win' and l.outcome = 'loss'));"],["  insert into public.afp_player_trophies(user_id) values (p_winner), (p_loser) on conflict (user_id) do nothing;\n  first_id := least(p_winner, p_loser); second_id := greatest(p_winner, p_loser);","  first_id := least(p_winner, p_loser); second_id := greatest(p_winner, p_loser);\n  insert into public.afp_player_trophies(user_id) values (first_id), (second_id) on conflict (user_id) do nothing;"]]
b=a.decode('utf-8')
for x,y in changes:
 assert b.count(x)==1
 b=b.replace(x,y,1)
r=b
for x,y in reversed(changes):
 assert r.count(y)==1
 r=r.replace(y,x,1)
assert r.encode()==a
# emit only the replacement settlement function, not the original schema or configuration
start=b.index('create or replace function public.afp_trophy_settle(')
end=b.index('-- Yetkiler: settle',start)
dst.write_text(b[start:end],encoding='utf-8')
