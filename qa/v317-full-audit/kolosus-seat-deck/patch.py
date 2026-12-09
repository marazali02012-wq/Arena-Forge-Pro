from pathlib import Path
import hashlib,sys
BASE='2c34f00eead11d8d336989edd51d495b4e16d5e59dde19dff7f1893d9774d3b5'
def apply(raw):
 assert hashlib.sha256(raw).hexdigest()==BASE
 s=raw.decode(); start=s.index('  for(let i=deck.length-1;i>0;i--){const j=Math.floor(af330Rand()*(i+1));');end=s.index('  energyLockTimer=0;',start)
 old=s[start:end]
 # Reuse the existing shuffle and affordable-opening logic without changing RNG calls or queue order.
 shared=old.replace('af330Rand()','rng()').replace('battleHandSlots','hand').replace('battleDeckQueue','queue').replace('battleCardMap','cards').replace('  hand=deck.slice(0,5);queue=deck.slice(5);','  const hand=deck.slice(0,5),queue=deck.slice(5);')
 helper='function afpPrepareOpeningHand(deck,cards,rng){\n'+shared+'  return {hand,queue};\n}\n'
 replacement='  const opening=afpPrepareOpeningHand(deck,battleCardMap,af330Rand);\n  battleHandSlots=opening.hand;battleDeckQueue=opening.queue;\n'
 s=s[:start]+replacement+s[end:]
 marker='function buildBattleDeck(){';assert s.count(marker)==1;s=s.replace(marker,helper+marker,1)
 # The trusted engine bridge can prepare four independent seats; never starts combat or writes profiles.
 marker=' function action(seat,type,payload){';assert s.count(marker)==1
 prep=''' function prepareColossusSeats(config){
  if(!config||config.modeId!=='colossus'||typeof config.matchId!=='string'||!config.matchId||!Number.isSafeInteger(config.seed)||config.seed<=0||config.seed>0xffffffff||!Array.isArray(config.roster)||config.roster.length!==4)throw Error('invalid_colossus_config');
  if(config.roster.some(p=>!p||typeof p!=='object'||Array.isArray(p)))throw Error('invalid_colossus_roster');
  const seats=new Set(),users=new Set(),ordered=config.roster.slice().sort((a,b)=>a.seat-b.seat);
  for(const p of ordered){
   if(!p||![1,2,3,4].includes(p.seat)||seats.has(p.seat)||p.team!==(p.seat%2?'A':'B')||!p.commander||typeof p.commander.userId!=='string'||!p.commander.userId||users.has(p.commander.userId))throw Error('invalid_colossus_roster');
   const d=p.commander.deck;
   if(!Array.isArray(d)||d.length!==12||d.some(t=>typeof t!=='string'||!PREP_HERO_TYPES.includes(t)||!Object.hasOwn(HERO_INFO,t))||!afDeckCopiesValid(d))throw Error('invalid_colossus_deck');
   seats.add(p.seat);users.add(p.commander.userId);
  }
  return ordered.map(p=>{
   const cards=Object.create(null),ids=p.commander.deck.map((type,i)=>{const id='s'+p.seat+'-c'+(i+1);cards[id]={id,type,slotIndex:i%2};return id;});
   // Seat-specific deterministic RNG, independent of the active game's global RNG.
   const rng=af329Rng((config.seed^Math.imul(p.seat,0x9e3779b9))>>>0);
   const opening=afpPrepareOpeningHand(ids,cards,rng);
   return {seat:p.seat,team:p.team,userId:p.commander.userId,cards,hand:opening.hand,queue:opening.queue,discard:[],drawAt:[],energy:AF333_TIMING.energy.start,energyCap:AF333_TIMING.energy.capStart,energyClock:0,energyLockTimer:0};
  });
 }
'''
 s=s.replace(marker,prep+marker,1)
 marker=' return Object.freeze({start,action,snapshot,status});';assert s.count(marker)==1;s=s.replace(marker,' return Object.freeze({start,action,snapshot,status,prepareColossusSeats});',1)
 # Explicitly verify reversibility.
 rev=s.replace(' return Object.freeze({start,action,snapshot,status,prepareColossusSeats});',marker,1).replace(prep,'',1).replace(helper,'',1).replace(replacement,old,1)
 assert rev.encode()==raw
 return s.encode()
if __name__=='__main__':
 src,dst=map(Path,sys.argv[1:]);assert not dst.exists();out=apply(src.read_bytes());dst.write_bytes(out);print(hashlib.sha256(out).hexdigest())
