from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='1db49175e6db2ba779f6458cc930e5dd904c495372f2f3133dac8ef328cea0b1'
old=b'    /* a = \xc5\x9ferit s\xc4\xb1ras\xc4\xb1 (MAP i\xc3\xa7indeki giri\xc5\x9f), b = giri\xc5\x9f indeksi: \xc3\xa7evrim i\xc3\xa7i e\xc5\x9fte de ayn\xc4\xb1 g\xc3\xb6r\xc3\xbcn\xc3\xbcm */\n    const f = af285Emit(\'sheetfx\', u, {lane: steelImpact ? steelImpact.lane : hammerContact ? hammerContact.lane : frost ? contact.lane : gate ? gate.lane : rootContact ? rootContact.lane : beat ? c.lane : u.lane, x0: e.an === \'line\' ? u.x : x, x1: tx, life: e.life, a: e.s, b: i});'
# Mirror the same recorded landing lane used by the original area damage.
new=old.replace(b'    const f =',b"    const m35Land=u.heroType==='af37_savas_muhendisi'&&e.s===33&&when==='impact'&&Number.isInteger(c?.data?.landLane)&&c.data.landLane>=0&&c.data.landLane<3;\n    const f =").replace(b'lane: steelImpact ?',b'lane: m35Land ? c.data.landLane : steelImpact ?')
s=Path(sys.argv[1]).read_bytes();assert sha(s)==BASE;assert s.count(old)==1
out=s.replace(old,new,1);assert out.count(new)==1 and out.replace(new,old,1)==s
pat=rb'<script\b[^>]*>(.*?)</script\s*>'
a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in [s,out]];assert len(a)==len(b)==116
changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert len(changed)==1
for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
assert sha(Path(sys.argv[2]).read_bytes())==sha(out)
print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),changed=changed,reverse=True)))
