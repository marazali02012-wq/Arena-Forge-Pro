'use strict';
function scaleField(units,w,h){
 return units.map(({id,lane,x})=>{
  if(![0,1,2].includes(lane)||!Number.isFinite(x)||x<0||x>1)throw new Error('invalid unit position');
  return {id,x:Math.round(w*(.08+.84*x)),y:Math.round(h*(lane+.5)/3)};
 });
}
if(typeof module!=='undefined')module.exports={scaleField};
if(typeof document!=='undefined'){
 const screen=document.querySelector('canvas'),ctx=screen.getContext('2d'),own=document.querySelector('output'),title=document.querySelector('strong'),link=document.querySelector('#link');
 const state={revision:0},cards=document.querySelector('#cards'),lanes=document.querySelector('#lanes'),intent=document.querySelector('#intent');
 let selected=null,pending=false,queuedOrder=null,sentSeq=null,fresh=false;
 function controls(){
  const hand=state.cardLabels??[];
  const picked=hand.find(c=>c.id===selected);
  if(!picked||picked.cost>state.player.energy)selected=null;
  cards.replaceChildren(...hand.map(({id,name,cost})=>{
   const b=document.createElement('button');b.dataset.card=id;b.textContent=name+' · '+cost;b.title=name+' · '+cost+' enerji';b.dataset.cost=cost;
   b.disabled=!!state.result||!fresh||pending||cost>state.player.energy||socket?.readyState!==WebSocket.OPEN;b.setAttribute('aria-pressed',id===selected);
   b.addEventListener('click',()=>{selected=id;controls();});return b;
  }));
  for(const b of lanes.querySelectorAll('button'))b.disabled=!!state.result||!fresh||pending||selected===null||socket?.readyState!==WebSocket.OPEN;
 }
 lanes.addEventListener('click',e=>{
  const b=e.target.closest('button[data-lane]');
  if(!b||b.disabled||pending||selected===null)return;
  pending=true;queuedOrder=null;sentSeq=state.nextSeq;intent.textContent='Hamle gönderildi';controls();
  socket.send(JSON.stringify({type:'playCard',seq:state.nextSeq,cardId:selected,lane:+b.dataset.lane,x:.39}));
 });
 function render(){
  const {field,player,revision}=state;
  if(!field)return;
  screen.width=screen.clientWidth;screen.height=screen.clientHeight;
  const w=screen.width,h=screen.height;
  for(let i=0;i<3;i++){
   ctx.fillStyle=['#353025','#463726','#353025'][i];ctx.fillRect(0,i*h/3,w,h/3-1);
   ctx.fillStyle='#eeba75';ctx.font='12px sans-serif';ctx.fillText('KORİDOR '+(i+1),8,i*h/3+18);
  }
  for(const u of scaleField(field.units,w,h)){
   ctx.beginPath();ctx.arc(u.x,u.y+(u.id%3-1)*11,8,0,Math.PI*2);
   ctx.fillStyle='#f6d993';ctx.fill();ctx.strokeStyle='#1b1713';ctx.stroke();
  }
  title.textContent='Koltuk '+player.seat+' · Takım '+player.team;
  own.textContent='Enerji '+player.energy+'  |  El: '+player.hand.join(' · ');
  document.body.dataset.revision=revision;
  document.body.dataset.units=field.units.length;
  document.querySelector('#boss').textContent=state.boss?'Kolosus '+state.boss.hp+' / '+state.boss.maxHp:'Kolosus bekleniyor';
  const badge=document.querySelector('#result');
  if(state.result&&badge.dataset.event!==state.result.eventId){
   badge.dataset.event=state.result.eventId;badge.dataset.reads=String(Number(badge.dataset.reads||'0')+1);badge.textContent='Kolosus yenildi';
  }
  controls();
 }
 let socket;
 function connect(){
  if(socket&&socket.readyState!==WebSocket.CLOSED)return;
  fresh=false;sentSeq=null;selected=null;
  const current=socket=new WebSocket('ws://'+location.host+'/ws'+location.pathname);
  controls();
  current.onopen=()=>{if(socket!==current)return;link.textContent='Bağlı';controls();};
  current.onclose=()=>{if(socket!==current)return;fresh=false;link.textContent='Bağlantı kesildi';controls();};
  current.onmessage=e=>{
   if(socket!==current)return;
   const next=JSON.parse(e.data);
   if(next.kind==='queued'){
    if(next.ok){queuedOrder=next.order;if(sentSeq!==null)state.nextSeq=Math.max(state.nextSeq,sentSeq+1);sentSeq=null;intent.textContent='Hamle sırada';}
    else{pending=false;queuedOrder=null;sentSeq=null;intent.textContent='Hamle alınmadı';controls();}
    return;
   }
   if(next.kind==='settled'){
    if(queuedOrder!==next.order)return;
    pending=false;queuedOrder=null;sentSeq=null;selected=null;
    intent.textContent=next.ok?'Kart oynandı':'Motor kartı reddetti';controls();return;
   }
   if(next.revision<state.revision)return;
   if(next.result){pending=false;queuedOrder=null;sentSeq=null;selected=null;}
   else if(next.pendingOrder!==null&&next.pendingOrder!==undefined){pending=true;queuedOrder=next.pendingOrder;sentSeq=null;}
   else if(!fresh||sentSeq===null){if(pending)selected=null;pending=false;queuedOrder=null;}
   fresh=true;Object.assign(state,next);render();
  };
 }
 window.addEventListener('resize',render);
 window.qaDisconnect=()=>socket.close();
 window.qaConnect=connect;
 connect();
}
