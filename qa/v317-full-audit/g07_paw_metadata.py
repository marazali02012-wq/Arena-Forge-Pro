#!/usr/bin/env python3
"""Phase 28 exact A01 walking visual metadata candidate, not a natural battle."""
import base64, hashlib, io, json, subprocess, sys
from pathlib import Path
from PIL import Image

raw=Path(sys.argv[1]).read_bytes()
sha=lambda b: hashlib.sha256(b).hexdigest()
assert sha(raw)=='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c'
s=raw.decode('utf8')
def obj(prefix):
    return json.JSONDecoder().raw_decode(s[s.index(prefix)+len(prefix):])[0]
g=obj('const geometry='); assets=obj('const embedded=')
name='afn_gece_yirticisi'
im=Image.open(io.BytesIO(base64.b64decode(assets[name+'/walk'].split(',')[1]))).convert('RGBA')
assert im.size==(1920,960)
for threshold in (16,32,64):
    for f in range(32):
        c=im.crop((f%8*240,f//8*240,(f%8+1)*240,(f//8+1)*240))
        box=c.getchannel('A').point(lambda v:255 if v>threshold else 0).getbbox()
        assert box[1]==67 and (threshold!=32 or box[3]==183),(threshold,f,box)
a=s.index(' function drawFrame(ctx, type, state, frame'); b=s.index('\n// A02 sprite-only route.',a)
old=s[a:b]; target='return {top: y - y0 - top * scale, muzzleX:'
replacement='return {top: y - y0 - (pawWalk ? 67/3 : top) * scale, muzzleX:'
assert s.count(target)==1 and old.count(target)==1
new=old.replace(target,replacement)
js=r'''
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const {old,newCode,g}=JSON.parse(fs.readFileSync(0,'utf8'));
function run(code,type,state,frame,pawFrame,px,team){
 const calls=[];const m=g[type],paw=type==='afn_gece_yirticisi'&&state==='walk';
 const img={naturalWidth:paw?1920:m.cell*4,naturalHeight:paw?960:m.cell*2};
 const ctx={globalAlpha:1};for(const k of ['save','restore','translate','scale','transform','drawImage','beginPath','ellipse','fill'])ctx[k]=(...a)=>calls.push([k,...a]);
 const sandbox={geometry:g,get:()=>img,ready:()=>true,hdUse:()=>null,scaleFor:(m,px)=>px*Math.min(1/m.height,1.65/m.width)};
 vm.createContext(sandbox);vm.runInContext(code,sandbox);
 const out=sandbox.drawFrame(ctx,type,state,frame,400,200,px,team,1,false,0,null,null,pawFrame,0);
 return JSON.parse(JSON.stringify({out,calls}));
}
let fixed=0,same=0,maxError=0;
for(const team of ['ally','enemy'])for(const px of [40,55,80])for(let frame=0;frame<8;frame++)for(let paw=0;paw<32;paw++){
 const a=run(old,'afn_gece_yirticisi','walk',frame,paw,px,team),b=run(newCode,'afn_gece_yirticisi','walk',frame,paw,px,team);
 const expected=(183-67)/3*px/g.afn_gece_yirticisi.height;
 assert(Math.abs(b.out.top-expected)<1e-9);maxError=Math.max(maxError,Math.abs(a.out.top-expected));
 assert.deepEqual(a.calls,b.calls);assert.deepEqual({...a.out,top:b.out.top},b.out);fixed++;
}
for(const [type,m] of Object.entries(g))for(const state of ['idle','walk','attack','hurt','death','skill']){
 if(!m[state]||(type==='afn_gece_yirticisi'&&state==='walk'))continue;
 for(const team of ['ally','enemy'])for(let frame=0;frame<m[state].length;frame++){
 assert.deepEqual(run(old,type,state,frame,0,55,team),run(newCode,type,state,frame,0,55,team));same++;
 }}
console.log(JSON.stringify({walkingComparisons:fixed,otherComparisons:same,maxOldTopErrorCssPx:maxError,scope:'real drawFrame; stub drawing context; exact decoded atlas, no browser or full match'}));
'''
print(subprocess.check_output(['node','-e',js],input=json.dumps({'old':old,'newCode':new,'g':g}),text=True).strip())
candidate=s[:a]+new+s[b:];assert candidate.replace(replacement,target)==s
print('candidate SHA256:',sha(candidate.encode('utf8')))
if len(sys.argv)>2:
    with open(sys.argv[2],'xb') as f:f.write(candidate.encode('utf8'))
