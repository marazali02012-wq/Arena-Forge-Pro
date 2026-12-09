from pathlib import Path
import base64,hashlib,json,sys
D=Path(__file__).parent
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='0b3bc33d94dbcb749070bba11bacf2922ee515d60afbb48d057b5cd6e2d204b1'
s=s.decode()
a=json.loads((D/'pack.json').read_text())
assets={}
for k,d in a['atlas'].items():
 art=(Path(sys.argv[3])/d['file']).read_bytes()
 assert hashlib.sha256(art).hexdigest()==d['sha256'] and art[8:12]==b'WEBP'
 assets[k]={**d,'src':'data:image/webp;base64,'+base64.b64encode(art).decode()}
def js(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:120])
 s=s.replace(a,b,1)
old='function solve(K,P,out){'
e(old,(D/'rig.js').read_text().replace('__RIG_DATA__',js(a['rig']))+old)
e('  if(R.quad||K.name==="af37_orman_okcu")K.restArm=','  if(R.quad||K.name==="af37_orman_okcu"||Object.prototype.hasOwnProperty.call(afBulkRig,K.name))K.restArm=')
old='    const m03=P.m03Grip;'
e(old,'    if(P.bulkGrip)afBulkHands(K,out,i,P.bulkGrip);\n'+old)
old='    if(m03&&R.wh===S)th-='
e(old,'''    if(P.bulkGrip&&afBulkRig[K.name].model==='scout'&&R.wh===S)th-=Math.atan2(out[FA[i]*6+1],out[FA[i]*6])*P.bulkGrip[5]*.77;
    if(P.bulkGrip&&afBulkRig[K.name].model==='shield'&&R.shd?.h===S){
      const q=P.bulkGrip;
      th+=wrap(R.f*q[5]*D2R-Math.atan2(out[FA[i]*6+1],out[FA[i]*6]))*q[8];
    }
'''+old)
old='  if(P.m03Grip){phiW=NaN;thr=0;}'
e(old,old+'''
  P.bulkGrip=null;
  if(!env.dead&&!env.stun&&K.restArm&&env.bulkGrip&&Object.prototype.hasOwnProperty.call(afBulkRig,K.name)){
    const a=env.bulkGrip,d=afBulkRig[K.name],w=a[d.model==='grip'?6:d.model==='scout'?5:8];
    if(w>.02){
      P.bulkGrip=a;thr=0;
      if(d.model==='grip')phiW=a[3];
      else if(d.model==='shield'||d.model==='scout')phiW=NaN;
    }
  }''')
e('draw2D,bowCanvas:af317BowCanvas,','draw2D,bowCanvas:af317BowCanvas,bulkPose:afBulkPose,')
old=" if(K.name!=='af37_orman_okcu'||K.img.naturalWidth!==512||K.img.naturalHeight!==256)return false;"
e(old," if((K.name!=='af37_orman_okcu'&&!Object.prototype.hasOwnProperty.call(afBulkRig,K.name))||K.img.naturalWidth!==512||K.img.naturalHeight!==256)return false;")
start=s.index('const af317BowParts=new WeakMap();')
end=s.index('function af317BowCanvas(',start)
s=s[:start]+(D/'canvas-cache.js').read_text()+s[end:]
e(' if(!s.parts.some(p=>p.count>18))return false;',' if(!s||!s.parts.some(p=>p.count>18))return false;')
e('T(p.bone);ctx.drawImage(p.img,0,0);','T(p.bone);ctx.drawImage(p.img,p.x,p.y);')
e('function begin(){queue.length=0;}','function begin(){queue.length=0;afBulkCanvasBudget=1;}')
old='  af285PoseEnv(u,env);const M=AF321.pose(poseK,st,env);'
e(old,'''  if(K.name===u.heroType)env.bulkGrip=AF321.bulkPose(u,af285PoseOf(u),elapsed);
'''+old)
old='  else if(st.P.m03Grip){'
e(old,'''  else if(st.P.bulkGrip&&AF321.bowCanvas(ctx,K,M,V,afGhostAlpha,flash,outline,LOW_POWER_DEVICE)){}
'''+old)
old=' function preload(type, battle = false) {'
e(old,(D/'atlas.js').read_text().replace('__ATLAS_DATA__',js(assets))+old+'\n   if(battle)afBulkAtlasGet(type);')
old='invalid = false, facing = 0) {\n   const img = get(type, state);'
e(old,'invalid = false, facing = 0, candidateAtlas=null) {\n   const img = get(type, state);')
old='   if (bm) { const sc = img._afBmCell;'
e(old,'''   if(candidateAtlas){
     const {img,frame,cell,anchor}=candidateAtlas;
     ctx.drawImage(img,(frame%8)*cell,Math.floor(frame/8)*cell,cell,cell,-size*.5,anchor?(feet-anchor)*scale:0,size,size);
   }
   else if (bm) { const sc = img._afBmCell;''')
old="   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);"
e(old,"""   const candidateAtlas=afBulkDrawAtlas(u,now,attackAge,recovery,realWind);
   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,state==='attack'?candidateAtlas:null);""")
out=s.encode()
Path(sys.argv[2]).write_bytes(out)
print(hashlib.sha256(out).hexdigest(),len(out))
