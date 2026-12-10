"""G12: exact V320 QA candidate. Never overwrite input or other branches.
Usage: python g12_pill_guard.py v320.html [candidate.html]
Without output, execute the isolated geometry regression only.
"""
from pathlib import Path
import hashlib, subprocess, sys
BASE='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
old=b'      if(af310AvoidArenaPills(px,py,half,size,team)!==px)continue;'
# Keep the original placement rule, including its tie-breaking. If the
# helper returned the input because no alternative fits, reject overlap.
new=old+b'\n      if(py<=H*.31&&af310AbilityPillRects&&af310AbilityPillRects.some(q=>q.t<py+6&&q.b>py-size-6&&px+half+4>q.l&&px-half-4<q.r))continue;'
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()==BASE
assert raw.count(old)==1
candidate=raw.replace(old,new,1)
assert candidate.count(new)==1 and candidate.replace(new,old,1)==raw

def extract(b,name):
    s=b.decode(); a=s.index('function '+name+'('); end=s.index('\n}',a)+2; return s[a:end]
js='''const assert=require('node:assert/strict');
let W=740,H=360,af310AbilityPillRects=[],afV320HealthRects=[],afV320CaptionRects=[];
'''+extract(raw,'af310AvoidArenaPills')+'\n'+extract(raw,'afV320CaptionSlot').replace('function afV320CaptionSlot','function before')+'\n'+extract(candidate,'afV320CaptionSlot').replace('function afV320CaptionSlot','function after')+'''
function run(fn, x,y,h,s,t,blocks,pills){afV320HealthRects=blocks.slice();afV320CaptionRects=[];af310AbilityPillRects=pills.slice();return fn(x,y,h,s,t);}
function hit(r,h,s,pills){return !!r&&r.y<=H*.31&&pills.some(q=>q.t<r.y+6&&q.b>r.y-s-6&&r.x+h+4>q.l&&r.x-h-4<q.r);}
let red=0,green=0,parity=0,changed=0,none=0;
// Wide top event pill, plus narrow side areas. Old helper cannot move far enough.
for(const width of [740,800,1110,1200]){W=width;H=width>=1100?540:360;
 for(const team of ['ally','enemy']){
 const y=H*.25,half=W*.11,size=14;
 const pills=[{l:W*.12,r:W*.88,t:0,b:H*.32}];
 const a=run(before,W*.5,y,half,size,team,[],pills), b=run(after,W*.5,y,half,size,team,[],pills);
 assert(hit(a,half,size,pills));red++;assert(!hit(b,half,size,pills));green++;
 }
}
let seed=8301;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(let i=0;i<1000;i++){
 W=[740,800,1110,1200][i%4];H=W>=1100?540:360;
 const half=20+rnd()*70,size=10+rnd()*12,x=rnd()*W,y=H*(.23+rnd()*.36),team=i%2?'ally':'enemy';
 const blocks=Array.from({length:i%17},()=>{let l=rnd()*W,t=H*(.18+rnd()*.4);return {l,r:l+10+rnd()*70,t,b:t+4+rnd()*10};});
 const pills=i%3?[{l:W*.15,r:W*(.3+rnd()*.6),t:0,b:H*.32}]:[];
 const a=run(before,x,y,half,size,team,blocks,pills), b=run(after,x,y,half,size,team,blocks,pills);
 if(!hit(a,half,size,pills)){assert.deepEqual(a,b);parity++;}else changed++;
 assert(!hit(b,half,size,pills)); if(!b)none++;
 if(b){assert(b.r.l>=-1e-8&&b.r.r<=W+1e-8);assert(blocks.every(q=>b.r.r+3<=q.l||b.r.l>=q.r+3||b.r.b+2<=q.t||b.r.t>=q.b+2));}
}
console.log(JSON.stringify({forcedRed:red,forcedGreen:green,randomCases:1000,unchangedValid:parity,overlappingOld:changed,emptyNewSlots:none,scope:'actual extracted geometry; synthetic rectangles; no rendered match'},null,2));
'''
print(subprocess.check_output(['node','-e',js],text=True).strip())
print('base',BASE,'candidate',hashlib.sha256(candidate).hexdigest(),'reverse PASS')
if len(sys.argv)>2:
    with Path(sys.argv[2]).open('xb') as f:f.write(candidate)
