from pathlib import Path
import hashlib,sys
BASE='3e9868e8ebfe86ef23402d80934048bd5e2de52fa6467e00eb7058d30ada43b0'
OLD="JSON.stringify({mode:gameMode,pen,at:Date.now()})"
NEW="JSON.stringify({mode:gameMode,pen,at:Date.now(),id:af330Match?.id||''})"
A="""function af362SettleOpenMatch(){let rec=null;try{rec=JSON.parse(localStorage.getItem('arenaForgeProOpenMatchV1')||'null');}catch(e){rec=null;}if(!rec){af362ClearOpenMatch();return 0;}
 const pen=Math.max(0,Math.min(50,Math.floor(+rec.pen||0)));const b=Math.max(0,+profile.trophies||0);profile.trophies=Math.max(0,b-pen);const lost=b-profile.trophies;
 if(saveProfile()!==false)af362ClearOpenMatch();
 if(lost>0)setTimeout(()=>{try{af274Toast('Yarım bırakılan '+(rec.mode==='duel'?'düello':'arena')+' maçı terk sayıldı: −'+lost+' kupa');}catch(_){}},1200);
 return lost;}"""
B="""function af362SettleOpenMatch(){let rec=null;try{rec=JSON.parse(localStorage.getItem('arenaForgeProOpenMatchV1')||'null');}catch(e){rec=null;}if(!rec){af362ClearOpenMatch();return 0;}
 if(!afpCanManualProfileWrite())return 0;
 if(!['arena','duel'].includes(rec.mode)||!Number.isFinite(+rec.at)||!Number.isFinite(+rec.pen)){af362ClearOpenMatch();return 0;}
 const pen=Math.max(0,Math.min(50,Math.floor(+rec.pen||0)));
 const receipt=JSON.stringify([rec.mode,pen,+rec.at,typeof rec.id==='string'?rec.id.slice(0,128):'']);
 if(profile.af362LastSettledOpenMatch===receipt){af362ClearOpenMatch();return 0;}
 const previous=profile.af362LastSettledOpenMatch,b=Math.max(0,+profile.trophies||0);profile.trophies=Math.max(0,b-pen);const lost=b-profile.trophies;
 profile.af362LastSettledOpenMatch=receipt;
 let saved=false;try{saved=saveProfile()!==false;}catch(_){}
 if(!saved){profile.trophies=b;if(previous===undefined)delete profile.af362LastSettledOpenMatch;else profile.af362LastSettledOpenMatch=previous;return 0;}
 af362ClearOpenMatch();
 if(lost>0)setTimeout(()=>{try{af274Toast('Yarım bırakılan '+(rec.mode==='duel'?'düello':'arena')+' maçı terk sayıldı: −'+lost+' kupa');}catch(_){}},1200);
 return lost;}"""
EDITS=[(OLD,NEW),(A,B)]
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode()
 for a,b in EDITS:
  assert s.count(a)==1 and b not in s
  s=s.replace(a,b)
 r=s
 for a,b in reversed(EDITS):
  assert r.count(b)==1
  r=r.replace(b,a)
 assert r.encode()==raw
 return s.encode()
if __name__=='__main__':
 x=apply(Path(sys.argv[1]).read_bytes());p=Path(sys.argv[2]);assert not p.exists();p.write_bytes(x);print(len(x),hashlib.sha256(x).hexdigest())
