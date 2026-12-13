// 59 minions x 4 online duel modes in the VM referee (rng split): each card is accepted, its unit spawns,
// nothing throws, and the same seed + same commands give the same final hash (replay determinism).
// Needs the private pack AFP_DUEL_PACK (never in a public repository). SWAP=1 has seat 2 play the card.
// Usage: AFP_DUEL_PACK=... [SWAP=1] [LIMIT=n] [MODES=arena,flag] [OUT=result.json] node sunucu/qa/m59-referee.cjs
const path=require('path'),root=path.join(__dirname,'..','..');
const B=require('../headless/browser.cjs'),rng=require('../headless/rng-split.cjs');
const fs=require('fs'),crypto=require('crypto');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
if(!process.env.AFP_DUEL_PACK){console.log('SKIP: AFP_DUEL_PACK not set');process.exit(0)}
const ids=fs.readFileSync(process.env.AFP_M59_ORDER||path.join(root,'qa','m59-sweep','order.txt'),'utf8').trim().split('\n').map(l=>l.split(/\s+/)[1]);
if(process.env.LIMIT)ids.splice(+process.env.LIMIT);
const SWAP=process.env.SWAP==='1';
const MODES=(process.env.MODES||'arena,secret,dark,flag').split(',');
const fill=["af37_kilicli_asker","af37_orman_okcu","af37_isik_sifacisi","af37_cuce_savasci","af37_dovus_ustasi","af37_zehirci","af37_iskelet_kalkanli","af37_iskelet_savasci","mage","afn_alize_bicakli","afn_donuk_mizrakci","af37_agir_zirhli"];
(async()=>{
 const pack=B.readPack(process.env.AFP_DUEL_PACK,PIN);
 const out=[];
 for(const mode of MODES)for(const id of ids){
  // Seed 7 deals deck slot 0 to seat 1's opening hand and slot 4 to seat 2's; nobody plays in phase 1, so the target must start in hand.
  const rest=fill.filter(x=>x!==id),deck=(SWAP?[...rest.slice(0,4),id,...rest.slice(4)]:[id,...rest]).slice(0,12);
  // Pass-only minions (v3.60.182) are owned through afp182PremiumMinionsOwned, as a pass holder's server profile has it.
  const prof=JSON.stringify({preparedDeckTypes:deck,unlocked:Object.fromEntries(deck.map(k=>[k,true])),afp182PremiumMinionsOwned:{[id]:true}});
  const runOnce=async()=>{
   const br=await B.chromium(pack).launch(),p=await br.newPage();await p.addInitScript(rng.refereeInit,7);await p.goto();
   const errs=[];
   const r=await p.evaluate(([prof,id,mode,SWAP])=>{
    const A=SWAP?2:1,Z=SWAP?1:2,SA=A===1?'ally':'enemy';
    const pr=[JSON.parse(prof),JSON.parse(prof)];const f=afpDuel(true,'m',7,pr,mode);f.start();
    // Phase 1: nobody else plays; gold and its cap grow with time until the tested card is affordable.
    let acc=false,tries=0,pre=null,at=-1;
    const any=(s,skip)=>{const o=f.viewFor(s).own;for(const c of o.hand)if(o.cards[c]?.type!==skip&&f.play(s,{cardId:c,lane:Math.floor(Math.random()*3),x:s===1?.35:.65,side:s===1?'ally':'enemy'}))return c};
    for(let i=0;i<3000&&!acc&&!pre;i++){
     const o=f.viewFor(A).own,k=o.hand.find(c=>o.cards[c]?.type===id);
     if(k!==undefined){tries++;acc=f.play(A,{cardId:k,lane:1,x:A===1?.35:.65,side:SA});if(acc){at=i;break}}
     pre=f.advance(1)?.verdict??null;
    }
    // Phase 2: both seats play every 2 s of match time until the referee's verdict.
    let seen=0,max=0,verdict=null,steps=0;
    for(let i=0;i<6000&&!verdict&&!pre;i++){if(i%20===0){any(A,null);any(Z,null)}const out=f.advance(1);steps++;verdict=out?.verdict??null;
     const n=f.viewFor(A).snapshot.units.filter(u=>u.type===id).length;max=Math.max(max,n);if(n)seen++;}
    const v=f.viewFor(1),w=f.viewFor(2);
    return {acc,at,max,seen,steps,endedBefore:!!pre,verdict:verdict&&{w:verdict.winnerSeat},h:JSON.stringify([v,w,verdict])};
   },[prof,id,mode,SWAP]).catch(e=>({error:String(e.message||e)}));
   await br.close();
   if(r.h)r.h=crypto.createHash('sha256').update(r.h).digest('hex').slice(0,16);
   return r;
  };
  const a=await runOnce(),b=await runOnce();
  const row={mode,id,acc:a.acc,playedAtStep:a.at,maxUnits:a.max,stepsSeen:a.seen,steps:a.steps,verdict:a.verdict,same:a.h===b.h,error:a.error||b.error};
  out.push(row);
  if(!a.acc||!a.max||!row.same||row.error)console.log('FLAG',JSON.stringify(row));
 }
 if(process.env.OUT)fs.writeFileSync(process.env.OUT,JSON.stringify(out,null,1));
 const bad=out.filter(r=>!r.acc||!r.maxUnits||!r.same||r.error);
 const wins={};for(const r of out){const k=r.mode+':w'+(r.verdict?.w);wins[k]=(wins[k]||0)+1}
 console.log('DONE',out.length,'rows, flagged',bad.length,JSON.stringify(wins));process.exitCode=bad.length?1:0;
})();
