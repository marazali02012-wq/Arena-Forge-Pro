#!/usr/bin/env python3
"""Asset-free QA recipe: positive M12 second-contact cue and bounded grip continuity.

No production deploy. Dry-run without --output, pin destination SHA, then use
--output NEW_FILE --expected-candidate SHA in a private workspace. Rollback
requires that exact candidate SHA and reverses only these two anchors.

Only the delayed SECOND contact is touched. Damage, push, target selection,
delay, cast timing, attack pulse, HP, and the stock clip/art remain in place.
The unchanged effect uses the actual positively damaged second target, not
the cached first target. Fully shielded/immune zero-HP-loss casts retain
stock damage rules and other engine feedback, but do not fire this cue.

The equal local X shift of both authored grip targets ramps from 0 to at
most 6 model pixels and returns to 0 within 75ms; twist and grip spacing
remain unchanged. Late receipts shorten the pulse and proportionally reduce
its amplitude so it returns to zero before recovery ends. No raster acceptance.
Source fixtures on exact 589696: 36 paired cases across both sides/lanes,
same target/retarget/missing ID/miss/blocked/dead. Equal mechanical trace;
six false second effects removed; valid effects and the other rig retained.
The current bb564 pin needs its own exact candidate hash and runtime gate.
"""
from pathlib import Path
import argparse,hashlib,json,mmap,sys
BASES={
 'bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9',
 '589696a741304b5238d759f4d23a81e87d34dc07e9958eedd21bb7017f7210d5'
}
OLD_CONTACT=b"""      af285Dmg(u,second,u.atk*.65,true,'#ffe9c7');
      af285Knock(u,second,.03);
      af285Emit('spear_pierce',u,{x1:second.x+dir*.014,life:.26});"""
NEW_CONTACT=b"""      const secondDealt=af285Dmg(u,second,u.atk*.65,true,'#ffe9c7');
      af285Knock(u,second,.03);
      if(secondDealt>0){
        u._afM12SecondVisualAt=elapsed;
        af285Emit('spear_pierce',u,{x1:second.x+dir*.014,life:.26});
      }"""
OLD_POSE=b"""   if(d.m===36&&r)r[8]*=s===0?p:s===1?1:1-p;
   return r;"""
NEW_POSE=b"""   if(d.m===36&&r)r[8]*=s===0?p:s===1?1:1-p;
   if(d.m===12&&s===2&&r){
     const t0=u._afM12SecondVisualAt??-Infinity,age=now-t0;
     const span=Math.min(.075,(u._af285B??(t0+.075))-t0);
     if(age>0&&age<span){
       const q=age/span,bump=96*(span/.075)*q*q*(1-q)*(1-q);
       r[1]+=bump;r[4]+=bump;
     }
   }
   return r;"""
EDITS=[('m12_positive_contact',OLD_CONTACT,NEW_CONTACT),('m12_continuous_both_grips',OLD_POSE,NEW_POSE)]
def sha(data):return hashlib.sha256(data).hexdigest()
def plan(doc,expected=None,reverse=False):
 pin=sha(doc)
 if reverse:
  if not expected or pin!=expected:raise ValueError('rollback requires the exact candidate SHA')
 elif pin not in BASES:raise ValueError('unexpected base SHA')
 p=[]
 for name,a,b in EDITS:
  if reverse:a,b=b,a
  pos=doc.find(a)
  if pos<0 or doc.find(a,pos+1)>=0:raise ValueError('non-unique exact '+name)
  if doc.find(b)>=0:raise ValueError('unexpected existing '+name)
  p.append((pos,a,b,name))
 return sorted(p)
def parts(doc,p):
 last=0
 for pos,a,b,name in p:
  if pos<last:raise ValueError('spans overlap')
  yield memoryview(doc)[last:pos];yield b;last=pos+len(a)
 yield memoryview(doc)[last:]
def digest_chunks(parts):
 h=hashlib.sha256();size=0
 for b in parts:h.update(b);size+=len(b)
 return h.hexdigest(),size
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('source',type=Path)
 p.add_argument('--output',type=Path)
 p.add_argument('--rollback',action='store_true')
 p.add_argument('--expected-candidate')
 z=p.parse_args()
 with z.source.open('rb') as stream,mmap.mmap(stream.fileno(),0,access=mmap.ACCESS_READ) as m:
  edits=plan(m,z.expected_candidate,z.rollback)
  target,size=digest_chunks(parts(m,edits));base=sha(m)
  if z.rollback and target not in BASES:raise ValueError('inverse is not an allowed source SHA')
  if not z.rollback and z.expected_candidate and target!=z.expected_candidate:raise ValueError('candidate SHA differs')
  if z.output:
   if not z.rollback and not z.expected_candidate:raise ValueError('dry-run and pin candidate SHA before private output')
   with z.output.open('xb') as f:
    for b in parts(m,edits):f.write(b)
  print(json.dumps({'source':base,'destination':target,'source_bytes':len(m),'destination_bytes':size,'direction':'rollback' if z.rollback else 'apply','output_created':bool(z.output),'changes':[{'name':n,'source_offset':i,'before_sha256':sha(a),'after_sha256':sha(b),'delta':len(b)-len(a)} for i,a,b,n in edits]},indent=2))
if __name__=='__main__':main()
