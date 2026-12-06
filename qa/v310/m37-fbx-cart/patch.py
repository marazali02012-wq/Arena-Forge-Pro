from pathlib import Path
import hashlib,sys,json
p,q=map(Path,sys.argv[1:]);H=Path(__file__).parent;raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='58e2df4272270bcf278774e6d9c880dfa2ad295dddd5643f220c9e2e1317bd4c'
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:170]);s=s.replace(a,b,1);ed.append((a,b))
def i(a,b):e(a,b+a)
i(' function drawFrame(ctx, type, state, frame,',' const m37Keys='+json.dumps(json.loads((H/'keys.json').read_text()),separators=(',',':'))+';\n')
e('m25Key=null, m29Key=null) {','m25Key=null, m29Key=null,m37Key=null) {')
i('   if(m08Cell>=0&&ready(m08Image)', '''   let m37Muzzle=0;
   if(Number.isFinite(m37Key)&&type==='afn_el_arabali_topcu'&&state==='attack'){
     const j=Math.min(21,Math.floor(m37Key)),t=m37Key-j,v=m37Keys[j]*(1-t)+m37Keys[Math.min(21,j+1)]*t;
     const src=bm||img,sc=bm?img._afBmCell:meta.cell,cut=Math.round(sc*.57),upper=size*cut/sc;
     const ox=col*sc,oy=row*sc;
     ctx.save();
     ctx.transform(1,0,v,1,-v*upper,0);
     ctx.drawImage(src,ox,oy,sc,cut,-size*.5,0,size,upper);
     ctx.restore();
     ctx.drawImage(src,ox,oy+cut,sc,sc-cut,-size*.5,upper,size,size-upper);
     m37Muzzle=-direction*v*Math.min(0,muzzleY*scale-upper);
   }else ''')
e('muzzleX: x + direction * (meta.cell * .5 - front) * scale,','muzzleX: x + direction * (meta.cell * .5 - front) * scale+m37Muzzle,')
i("   const sprite = drawFrame(ctx, type, useSpecial",'''   const m37Key=type==='afn_el_arabali_topcu'&&state==='attack'&&!hurtRecent?window.__afM37Pose?.(u,now):null;
''')
e('m23Key,m24Key,m25Key,m29Key);','m23Key,m24Key,m25Key,m29Key,m37Key);')
i('let afM01ArcBudget=0;', (H/'cart.js').read_text()+'\n')
i("      if(f.card===afM35Kind&&(f.k", "      if(f.card===afM37Kind&&f.k==='ability_burst'&&afM37Draw(f,p))continue;\n")
e("""  impact(u,c){
    const x=c.data.land;
    af285AreaHit(u,x,.093,.95,true,1,5,c.data.landLane);
    af285Emit('ability_burst',u,{lane:c.data.landLane,x0:x,life:.65,a:1,b:1.75});""","""  impact(u,c){
    const x=c.data.land,h=af285AreaHit(u,x,.093,.95,true,1,5,c.data.landLane);
    const f=af285Emit('ability_burst',u,{lane:c.data.landLane,x0:x,life:.65,a:1,b:1.75});
    if(f)afM37Impact.set(f,{n:h.filter(row=>row.dealt>0).length});""")
z=s
for a,b in reversed(ed):z=z.replace(b,a,1)
assert z.encode()==raw
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
