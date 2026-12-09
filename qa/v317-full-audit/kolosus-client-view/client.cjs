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
 const state={revision:0};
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
 }
 let socket;
 function connect(){
  socket=new WebSocket('ws://'+location.host+'/ws'+location.pathname);
  socket.onopen=()=>{link.textContent='Bağlı';};
  socket.onclose=()=>{link.textContent='Bağlantı kesildi';};
  socket.onmessage=e=>{
   const next=JSON.parse(e.data);
   if(next.revision<state.revision)return;
   Object.assign(state,next);render();
  };
 }
 window.addEventListener('resize',render);
 window.qaDisconnect=()=>socket.close();
 window.qaConnect=connect;
 connect();
}
