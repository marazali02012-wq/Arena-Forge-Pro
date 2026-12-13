"""Apply only to the verified private QA326 build. Do not change the package ID."""
from pathlib import Path
import hashlib,sys
base='bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b'
edits=[
('return {hit,death,portal,spell,shot,power,draw,clear,stats,travel,', '''return {warmCore:i=>{if(i<CORE.length)sheet(CORE[i]);return i+1<CORE.length;},hit,death,portal,spell,shot,power,draw,clear,stats,travel,'''),
('window.af366PrewarmArena=af366PrewarmArena;', '''window.af366PrewarmArena=af366PrewarmArena;
// During Arena search only. Never construct a deck, roll a seed or delay kickoff.
window.afWarmArenaEntry=function(current){
  const jobs=[()=>af366PrewarmArena('duel'),()=>AF321.hasGL()];
  const loadout=profile.af333;
  const cards=loadout?.decks?.[loadout.sel]?.cards||preparedDeckTypes;
  // Bound speculative atlas memory. Leave every original on-demand path intact.
  const types=[...new Set(cards.slice(0,12))];
  // Prioritize a dedicated large sprite sheet over ordinary idle clips.
  const large=new Set(['afn_kehribar_sovalye','afn_sicrayan_kocbasi','afn_zincir_kiran',
    'afn_kirik_kuklaci','afn_kirik_saat_efendisi','afn_donuk_mizrakci','afn_kapi_ustasi']);
  const full=types.find(t=>large.has(t))||types.find(t=>window.AFNewMinions.has(t));
  for(const type of types){
    if(!type||!HERO_INFO[type])continue;
    if(window.AFNewMinions.has(type)){
      const battle=type===full;
      jobs.push(()=>window.AFNewMinions.preload(type,battle));
    }else jobs.push(()=>afBattleGhostImage(type));
  }
  let index=0,fx=0;
  function step(){
    if(playing||document.hidden||!current())return;
    try{
      if(index<jobs.length)jobs[index++]();
      else if(!AFX.warmCore(fx++))return;
    }catch(_){return}
    requestAnimationFrame(schedule);
  }
  function schedule(){
    if(playing||!current())return;
    if(window.requestIdleCallback)window.requestIdleCallback(step,{timeout:80});
    else setTimeout(step,0);
  }
  requestAnimationFrame(schedule);
};'''),
('q.ticker=setInterval(sessionTick,250);',"""q.ticker=setInterval(sessionTick,250);
  if(id==='arena')try{window.afWarmArenaEntry?.(()=>session===q&&!q.found&&!q.paused)}catch(_){}""")]
def patch(raw):
 if hashlib.sha256(raw).hexdigest()!=base:raise ValueError('wrong base')
 for marker in ['RC P2:', 'CLAUDE-FL3:', 'af318SkinBegin(activeUnits)','afBulkCanvasBudget=1']:
  if marker.encode() not in raw:raise ValueError(marker)
 out=raw
 for a,b in edits:
  if out.count(a.encode())!=1:raise ValueError(a)
  out=out.replace(a.encode(),b.encode())
 return out
if __name__=='__main__':
 data=patch(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(data)
 print(hashlib.sha256(data).hexdigest())
