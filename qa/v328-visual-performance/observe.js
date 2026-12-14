(() => {
  const PROFILE='arenaForgeProProfileV19', SEAL='arenaForgeProSealV1', LAST='arenaForgeProLastValidV19';
  function seal(str){
    let h1=0x811c9dc5,h2=0x9747b28c;const salt='AFP-V19-seal',s=salt+str+salt;
    for(let i=0;i<s.length;i++){const c=s.charCodeAt(i);h1^=c;h1=Math.imul(h1,16777619)>>>0;h2^=c;h2=Math.imul(h2,2246822507)>>>0;h2^=h2>>>13;}
    return h1.toString(16).padStart(8,'0')+h2.toString(16).padStart(8,'0')+':'+str.length;
  }
  const clone=x=>JSON.parse(JSON.stringify(x));
  function pick(p) {
    if(!p||!Number.isInteger(p.credits)||!Number.isInteger(p.battles)||!Number.isInteger(p.xp)||!Number.isInteger(p.level))throw Error('profile unavailable');
    return clone({
      trophies:p.trophies,credits:p.credits,level:p.level,xp:p.xp,wins:p.wins,battles:p.battles,
      levelClaims:p.levelRewardsClaimed??[],packsOpened:p.packsOpened??0,chests:(p.battleChests??[]).filter(Boolean).map(c=>({id:c.id,type:c.type,startedAt:c.startedAt,readyAt:c.readyAt,earnedAt:c.earnedAt,source:c.source})),towerFloor:p.towerFloor??1,bestFloor:p.bestFloor??0,ledger:p.afpModeRewards?.tower??null,
      stats:p.af328?.stats?{battles:p.af328.stats.battles,wins:p.af328.stats.wins,losses:p.af328.stats.losses,draws:p.af328.stats.draws}:null,
      history:(p.af328?.history??[]).map(x=>({t:x.t,mode:x.mode,res:x.res,sec:x.sec,cups:x.cups,ot:x.ot}))
    });
  }
  function get(){
    const ls=localStorage,raw=ls.getItem(PROFILE),last=ls.getItem(LAST),storedSeal=ls.getItem(SEAL);
    return {live:pick(window.__AFP171Bridge.getProfile()),disk:raw?pick(JSON.parse(raw)):null,
      lastValid:last?pick(JSON.parse(last)):null,
      keys:{profile:PROFILE,seal:SEAL,lastValid:LAST},sealValid:raw?seal(raw)===storedSeal:null,
      sealStatus:!raw?'no-profile':!storedSeal?'missing':seal(raw)===storedSeal?'match':'mismatch',
      nativeBootSealState:window.__af363Seal?.state??null,
      guide:(()=>{const g=window.__AFP171Bridge.getProfile().afpGuide;return g?{started:g.started,step:g.step,seenChestIds:g.snap?.chests?.slice()??[]}:null;})(), tickErrors:window.__arenaForgeTickErrors??0,
      activeGuest:[null,'guest'].includes(ls.getItem('afpV165ActiveLocalUid')),
      online:!!window.__AFPOnlineContext?.active,playing:window.__AFP171Bridge.isPlaying()};
  }
  let terminal=[];
  function hook(){
    const prev=window.__AF39OnEnd;
    if(typeof prev!=='function')throw Error('native result endpoint missing');
    window.__AF39OnEnd=function(...a){
      const r=a[0]||{};
      terminal.push(clone({mode:r.mode,result:r.v,seconds:r.sec,gain:r.gain,stats:r.stats,kind:r.kind,
        diagnostic:window.__af275EndDiagnostics??null, portal:(()=>{const s=window.__AFP295Debug.snap();return {ally:s.allyHP,enemy:s.enemyHP};})()}));
      return prev.apply(this,a);
    };
  }
  return {get,hook,terminal:()=>clone(terminal)};
})()
