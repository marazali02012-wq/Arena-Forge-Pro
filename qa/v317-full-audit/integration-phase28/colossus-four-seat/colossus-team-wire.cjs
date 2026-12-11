'use strict';
// Browser-compatible isolated 2v2 transport. Requires a dedicated trusted
// endpoint implementing this QA protocol; NOT the current production relay.
const Client=typeof module==='object'&&module.exports?require('./colossus-team-client.cjs').TeamClient:globalThis.AFPColossusTeamClientQA;
class TeamWire {
 #socket=null;#retired=new Set();#create;#endpoint;#token;#room;#seat;#notify;#closed=false;
 constructor({endpoint,roomId,seat,token,createSocket=url=>new WebSocket(url),onEvent=()=>{}}){
  if(typeof token!=='string'||!token||typeof endpoint!=='string'||!endpoint)throw Error('invalid_transport');
  this.#create=createSocket;this.#endpoint=endpoint;this.#token=token;this.#room=roomId;this.#seat=seat;this.#notify=onEvent;
  this.client=new Client({roomId,seat,send:message=>{if(this.#socket?.readyState!==1)throw Error('socket_unavailable');this.#socket.send(JSON.stringify(message));}});
 }
 connect({resume=false}={}){
  if(this.#closed||(!resume&&this.#socket))throw Error('invalid_connect');
  const old=this.#socket;
  if(resume)this.client.disconnected();
  const cursor=resume?this.client.resume():0;
  const ws=this.#create(this.#endpoint);if(old&&old.readyState!==3)this.#retired.add(old);this.#socket=ws;
  const current=()=>this.#socket===ws&&!this.#closed;
  ws.addEventListener('open',()=>{if(!current())return;ws.send(JSON.stringify({type:'join',roomId:this.#room,token:this.#token,seat:this.#seat,cursor,resume}));});
  ws.addEventListener('message',ev=>{
   if(!current())return;
   try{
    const f=JSON.parse(ev.data);
    if(f.type==='join_rejected')throw Error('join_rejected');
    if(f.type==='command_rejected'){this.client.rejected();this.#notify(f);return;}
    this.client.accept(f);
    if(f.type==='rejoined'||f.type==='battle_end'){for(const retired of this.#retired)retired.close();this.#retired.clear();}
    this.#notify(f);
   }catch(e){this.#notify({type:'wire_error',code:e.message});ws.close();for(const retired of this.#retired)retired.close();this.#retired.clear();}
  });
  ws.addEventListener('close',()=>{if(current()){this.client.disconnected();for(const retired of this.#retired)retired.close();this.#retired.clear();this.#notify({type:'wire_close'});}});
  ws.addEventListener('error',()=>{if(current())this.#notify({type:'wire_error',code:'socket_error'});});
  // Replaced sockets are fenced by current identity and retired after rejoin.
  return ws;
 }
 close(){this.#closed=true;this.client.disconnected();this.#socket?.close();for(const retired of this.#retired)retired.close();this.#retired.clear();}
}
if(typeof module==='object'&&module.exports)module.exports={TeamWire};else globalThis.AFPColossusTeamWireQA=TeamWire;
