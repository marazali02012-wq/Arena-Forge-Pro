"""Reuse on-ground first-step support, scoped to M01 and never to an attack."""
from pathlib import Path
import sys,hashlib
p,q=map(Path,sys.argv[1:]);s=p.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='c81c64660b41035b162b99680de7275ae4619ee7a5466aca6fef624475df4464'
a="""  const m02NormalWalk=K.name==='af37_agir_zirhli'&&!env.dead&&!env.stun&&!env.m02React&&
    !Number.isFinite(env.m02Ult)&&Math.abs(dX)<env.pxCss*.13&&dX*env.facing>0;"""
b="""  const m02NormalWalk=((K.name==='af37_agir_zirhli'&&!env.m02React&&!Number.isFinite(env.m02Ult))||
    (K.name==='af37_kilicli_asker'&&!env.m01React&&!env.m01Ult&&!env.eng&&tau===null))&&
    !env.dead&&!env.stun&&Math.abs(dX)<env.pxCss*.13&&dX*env.facing>0;"""
assert s.count(a)==1
t=s.replace(a,b,1)
assert t.replace(b,a,1)==s
q.write_text(t);print(hashlib.sha256(t.encode()).hexdigest())
