from pathlib import Path
import hashlib,re,subprocess,sys
H=lambda b:hashlib.sha256(b).hexdigest()
base=Path(sys.argv[1]).read_bytes()
assert H(base)=='f5a428ff07feb6453719f733dc8451e583e33e34e6ce474b08d180bb8e747985'
s=base; edits=[]
def edit(a,b):
 global s
 a,b=a.encode(),b.encode();assert s.count(a)==1,(a[:80],s.count(a));s=s.replace(a,b,1);edits.append((a,b))
edit(' function setMarker(c){',''' function ktResultDigest(s,mode){
  const data={a:s.allyPortalHp,e:s.enemyPortalHp,el:Math.round(Number(s.elapsed)*10),n:(s.units||[]).length};
  if(mode==='colossus'){const o=s.colossus;data.k=o?[o.hp,o.maxHp,o.control,o.owner,o.x,o.score?.ally,o.score?.enemy,o.pulse,o.phase]:null;}
  return hash(data);
 }
 function setMarker(c){''')
edit('hash({a:snap.allyPortalHp,e:snap.enemyPortalHp,el:Math.round(Number(snap.elapsed)*10),n:(snap.units||[]).length})','ktResultDigest(snap,c.modeId)')
edit(' function afterState(x){if(x&&x.state&&x.state.final)onAuthorityFinal(x.state.final);}', ''' function afterState(x){if(x&&x.state&&x.state.final){
  const c=ctx(),s=x.state,f=s.final;
  if(c&&c.modeId==='colossus'&&!c.authority){
   const digest=ktResultDigest(s,'colossus');
   if(digest!==f.finalStateHash||Number(f.finalSnapshotSeq)!==Number(s.snapshotSeq))suspect(c,'colossus_final_digest_mismatch');
   onAuthorityFinal(Object.assign({},f,{finalStateHash:digest}));return;
  }
  onAuthorityFinal(f);
 }}''')
back=s
for a,b in reversed(edits):assert back.count(b)==1;back=back.replace(b,a,1)
assert back==base
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=re.findall(pat,base,re.S|re.I),re.findall(pat,s,re.S|re.I)
assert len(a)==len(b);changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];assert len(changed)==1
subprocess.run(['node','--check'],input=b[changed[0]],check=True)
with Path(sys.argv[2]).open('xb') as f:f.write(s)
print('SHA256',H(s),'bytes',len(s),'changed scripts',changed,'reverse exact, syntax PASS')
