'use strict';
// Minimal, render-free browser surface for running the shipped battle scripts in a Node VM.
// Every unknown DOM/canvas call is a no-op. Layout-sensitive values are fixed to the referee viewport.
function makeStub(name){
 const target=function(){};
 const store=new Map();
 const handler={
  get(t,k){
   if(k===Symbol.toPrimitive)return hint=>hint==='number'?0:'';
   if(k==='toString'||k==='valueOf')return ()=>'';
   if(k==='then')return undefined; // never look like a promise
   if(k===Symbol.iterator)return function*(){};
   if(k==='length')return 0;
   if(store.has(k))return store.get(k);
   const v=makeStub(name+'.'+String(k));store.set(k,v);return v;
  },
  set(t,k,v){store.set(k,v);return true},
  apply(){return makeStub(name+'()')},
  construct(){return makeStub('new '+name)},
  has(){return true}
 };
 return new Proxy(target,handler);
}
function ctx2d(canvas){
 const c=makeStub('ctx');
 c.canvas=canvas;
 c.measureText=t=>({width:String(t).length*6,actualBoundingBoxAscent:8,actualBoundingBoxDescent:2});
 c.getImageData=(x,y,w,h)=>({width:w|0,height:h|0,data:new Uint8ClampedArray(Math.max(0,(w|0)*(h|0)*4))});
 c.createImageData=(w,h)=>({width:w|0,height:h|0,data:new Uint8ClampedArray(Math.max(0,(w|0)*(h|0)*4))});
 c.createLinearGradient=c.createRadialGradient=c.createPattern=c.createConicGradient=()=>({addColorStop(){}});
 c.getTransform=()=>({a:1,b:0,c:0,d:1,e:0,f:0});
 c.isPointInPath=()=>false;
 return c;
}
function element(tag,doc){
 const listeners={};
 const el={
  tagName:String(tag).toUpperCase(),nodeName:String(tag).toUpperCase(),nodeType:1,
  style:new Proxy({},{get:(o,k)=>k==='setProperty'||k==='removeProperty'?()=>{}:k==='getPropertyValue'?()=>'':o[k]??'',set:(o,k,v)=>{o[k]=v;return true}}),
  dataset:{},attributes:[],children:[],childNodes:[],classList:(()=>{const set=new Set();return {add:(...a)=>a.forEach(x=>set.add(x)),remove:(...a)=>a.forEach(x=>set.delete(x)),toggle:(x,f)=>{const on=f??!set.has(x);on?set.add(x):set.delete(x);return on},contains:x=>set.has(x),replace:(a,b)=>{set.delete(a);set.add(b)},item:i=>[...set][i]??null,get length(){return set.size},get value(){return [...set].join(' ')},[Symbol.iterator]:()=>set[Symbol.iterator](),forEach:f=>set.forEach(f)}})(),
  width:740,height:360,clientWidth:740,clientHeight:360,offsetWidth:740,offsetHeight:360,scrollWidth:740,scrollHeight:360,
  innerHTML:'',textContent:'',innerText:'',value:'',checked:false,disabled:false,hidden:false,src:'',
  parentNode:null,parentElement:null,firstChild:null,lastChild:null,nextSibling:null,ownerDocument:doc,
  appendChild(c){this.children.push(c);if(c&&typeof c==='object')c.parentNode=this;return c},
  append(...c){c.forEach(x=>this.appendChild(x))},prepend(){},insertBefore(c){return this.appendChild(c)},
  removeChild(c){return c},remove(){},replaceChildren(){},replaceWith(){},before(){},after(){},
  insertAdjacentHTML(){},insertAdjacentElement(){},cloneNode(){return element(tag,doc)},
  setAttribute(k,v){this['@'+k]=String(v)},toggleAttribute(k,f){const on=f??!('@'+k in this);if(on)this['@'+k]='';else delete this['@'+k];return on},
  setAttributeNS(n,k,v){this['@'+k]=String(v)},getAttributeNS(n,k){return this['@'+k]??null},hasChildNodes(){return this.children.length>0},normalize(){},
  compareDocumentPosition(){return 0},getAnimations(){return []},showModal(){},show(){},close(){},select(){},setSelectionRange(){},checkVisibility(){return true},insertAdjacentText(){},getAttribute(k){return this['@'+k]??null},removeAttribute(k){delete this['@'+k]},hasAttribute(k){return '@'+k in this},
  addEventListener(t,f){(listeners[t]??=[]).push(f)},removeEventListener(){},dispatchEvent(){return true},
  querySelector(sel){if(!doc.__autoQuery)return null;const m=this.__q??=new Map();if(!m.has(sel))m.set(sel,element('div',doc));return m.get(sel)},querySelectorAll(){return []},getElementsByTagName(){return []},getElementsByClassName(){return []},closest(){return null},matches(){return false},contains(){return false},
  getBoundingClientRect(){return {x:0,y:0,left:0,top:0,right:740,bottom:360,width:740,height:360}},getClientRects(){return []},
  focus(){},blur(){},click(){},scrollIntoView(){},scrollTo(){},animate(){return makeStub('anim')},
  requestFullscreen(){return Promise.resolve()},attachShadow(){const r=element('shadow',doc);this.shadowRoot=r;return r},setPointerCapture(){},releasePointerCapture(){},
  getContext(type){return type==='2d'?(this._ctx??=ctx2d(this)):null},
  toDataURL(){return 'data:,'},toBlob(cb){cb&&cb(null)},
  play(){return Promise.resolve()},pause(){},load(){},
  get isConnected(){return true}
 };
 return el;
}
// autoQuery: element.querySelector returns a stub child instead of null (client UI code only; the referee keeps null).
function createEnvironment({width=740,height=360,seedRandom,autoQuery=false}={}){
 const byId=new Map();
 const doc={
  __autoQuery:autoQuery,
  readyState:'complete',visibilityState:'visible',hidden:false,cookie:'',title:'',
  createElement:t=>element(t,doc),createElementNS:(n,t)=>element(t,doc),createTextNode:t=>({nodeType:3,textContent:String(t)}),
  createDocumentFragment:()=>element('fragment',doc),createEvent:()=>({initEvent(){}}),
  getElementById(id){if(!byId.has(id))byId.set(id,Object.assign(element(/canvas/i.test(id)?'canvas':'div',doc),{id}));return byId.get(id)},
  querySelector(){return null},querySelectorAll(){return []},getElementsByTagName(t){return /^(head|body|html)$/i.test(t)?[doc[t.toLowerCase()==='html'?'documentElement':t.toLowerCase()]]:[]},getElementsByClassName(){return []},getElementsByName(){return []},
  addEventListener(){},removeEventListener(){},dispatchEvent(){return true},
  hasFocus:()=>true,execCommand:()=>false,elementFromPoint:()=>null,
  fonts:{ready:Promise.resolve(),load:()=>Promise.resolve([]),check:()=>true,add(){}},
 };
 doc.documentElement=element('html',doc);doc.currentScript=null;doc.body=element('body',doc);doc.head=element('head',doc);
 const storage=()=>{const m=new Map();return {getItem:k=>m.has(String(k))?m.get(String(k)):null,setItem:(k,v)=>m.set(String(k),String(v)),removeItem:k=>m.delete(String(k)),clear:()=>m.clear(),key:i=>[...m.keys()][i]??null,get length(){return m.size}}};
 const timers={next:1,list:new Map()};
 const win={
  innerWidth:width,innerHeight:height,outerWidth:width,outerHeight:height,devicePixelRatio:1,
  screen:{width,height,availWidth:width,availHeight:height,orientation:{type:'landscape-primary',angle:0,addEventListener(){},lock:()=>Promise.resolve()}},
  document:doc,localStorage:storage(),sessionStorage:storage(),
  navigator:{userAgent:'AFP-Headless-Referee',language:'tr-TR',languages:['tr-TR'],onLine:false,maxTouchPoints:0,hardwareConcurrency:1,deviceMemory:1,vibrate:()=>false,serviceWorker:undefined,storage:{persist:()=>Promise.resolve(false),estimate:()=>Promise.resolve({})},clipboard:{writeText:()=>Promise.resolve()}},
  location:{href:'http://127.0.0.1/',origin:'http://127.0.0.1',protocol:'http:',host:'127.0.0.1',hostname:'127.0.0.1',pathname:'/',search:'',hash:'',reload(){},assign(){},replace(){}},
  history:{pushState(){},replaceState(){},back(){},state:null},
  addEventListener(){},removeEventListener(){},dispatchEvent(){return true},
  matchMedia:()=>({matches:false,addEventListener(){},removeEventListener(){},addListener(){},removeListener(){}}),
  getComputedStyle:()=>new Proxy({},{get:(o,k)=>k==='getPropertyValue'?()=>'':''}),
  requestAnimationFrame:()=>0,cancelAnimationFrame(){},requestIdleCallback:()=>0,cancelIdleCallback(){},
  setTimeout:(f,ms,...a)=>{const id=timers.next++;timers.list.set(id,{f,a,ms:+ms||0});return id},
  clearTimeout:id=>{timers.list.delete(id)},
  setInterval:()=>timers.next++,clearInterval(){},queueMicrotask,
  performance:{now:()=>0,mark(){},measure(){},getEntriesByName:()=>[],timeOrigin:0,memory:undefined},
  Image:function(){const e=element('img',doc);e.complete=true;e.naturalWidth=1;e.naturalHeight=1;return e},
  Audio:function(){return element('audio',doc)},
  AudioContext:undefined,webkitAudioContext:undefined,
  WebSocket:function(){throw Error('network disabled in referee')},
  fetch:()=>Promise.reject(Error('network disabled in referee')),
  XMLHttpRequest:function(){return makeStub('xhr')},
  ResizeObserver:function(){return {observe(){},unobserve(){},disconnect(){}}},
  IntersectionObserver:function(){return {observe(){},unobserve(){},disconnect(){}}},
  MutationObserver:function(){return {observe(){},disconnect(){},takeRecords:()=>[]}},
  CustomEvent:function(t,o){return {type:t,detail:o?.detail}},Event:function(t){return {type:t}},
  OffscreenCanvas:function(w,h){return Object.assign(element('canvas',doc),{width:w,height:h})},
  Path2D:function(){return makeStub('path2d')},DOMMatrix:function(){return makeStub('matrix')},
  FontFace:function(){return {load:()=>Promise.resolve(this)}},
  Blob:globalThis.Blob,URLSearchParams,AbortController,Map,Set,WeakMap,URL:globalThis.URL,TextEncoder,TextDecoder,atob:globalThis.atob,btoa:globalThis.btoa,
  structuredClone:globalThis.structuredClone,crypto:globalThis.crypto,console,
  alert(){},confirm:()=>false,prompt:()=>null,open:()=>null,close(){},focus(){},scrollTo(){},print(){},
 };
 win.HTMLElement=function(){};win.HTMLCanvasElement=function(){};win.Element=function(){};win.Node=function(){};
 win.window=win.self=win.globalThis=win.top=win.parent=win;
 win.__timers=timers;
 return win;
}
module.exports={createEnvironment,makeStub};
