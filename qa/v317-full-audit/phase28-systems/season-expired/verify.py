#!/usr/bin/env python3
"""Execute the actual extracted season event HTML builder for boundary states."""
from importlib.machinery import SourceFileLoader
from pathlib import Path
from hashlib import sha256
import json, subprocess,sys

apply=SourceFileLoader('phase28season',str(Path(__file__).with_name('apply.py'))).load_module()
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()==apply.BASE
candidate=apply.apply(raw)
def cut(s,start,end):
    a=s.index(start);return s[a:s.index(end,a)]
def renderer(s):
    return cut(s,b'function seasonEvHtml(){',b'\n function scrEvent(){').decode()
# The full seasonal timeline, record and claim logic stays byte-identical.
def systems(s):
    return cut(s,b'function afpSeTimeline(now=Date.now()){',b'function afpSeasonPassClaim(track,level){')
assert systems(raw)==systems(candidate)
assert b'const o=afpSeNormalize(),T=afpSeTimeline(),r=o.weeks[T.week]' in systems(raw)
js=r"""
const A=require('node:assert/strict'),vm=require('node:vm');
const sources=JSON.parse(process.argv[1]);
const g=(i,status)=>({id:'g'+i,label:'Görev '+i,n:status==='missing'?0:1,goal:1,pts:5,reward:'Ödül',claimed:status==='claimed',ready:status==='ready'});
const w=(week,status,goals,bonus)=>({w:week,name:'Kehanet',status,goals:goals.map((x,i)=>g(week+'-'+i,x)),bonus:{id:'b'+week,pts:15,reward:'100 kredi',ready:bonus==='ready',claimed:bonus==='claimed'}});
const state={season:8,day:16,week:3,daysToNextWeek:6,rank:'Bronz',pts:10,maxPts:40,next:{name:'Gümüş',need:15},
  weeks:[w(1,'past',['missing','ready','claimed'],'waiting'),
         w(2,'past',['claimed','ready','ready'],'waiting'),
         w(3,'active',['missing','ready','claimed'],'waiting'),
         w(4,'locked',['missing','missing','missing'],'waiting')],
  ranks:[{id:'bronze',name:'Bronz',min:0,reached:true,current:true,reward:''}]};
function screen(src){
  const snapshot=JSON.stringify(state);
  const s=vm.runInNewContext(src+';seasonEvHtml()',{
    window:{AFPSeasonEvents:{state:()=>state}},esc:String,fmt:String,ico:()=>'◆',pct:(a,b)=>a/b*100,console
  });
  A.equal(JSON.stringify(state),snapshot,'renderer must not mutate state');
  return [...s.matchAll(/<section class="afp-se-week[^"]*"><header><b>HAFTA (\d+)[\s\S]*?<\/section>/g)].map(m=>m[0]);
}
function actions(html){return [...html.matchAll(/ data-act="([^"]+)"/g)].map(x=>x[1]);}
const [stock,fix]=sources.map(screen);
A.equal(stock.length,4);A.equal(fix.length,4);
A.match(stock[0],/GEÇEN HAFTA/);A.match(stock[1],/GEÇEN HAFTA/);
A.deepEqual(actions(stock[0]),['battle','seasonEv:goal|g1-1','battle']);
A.deepEqual(actions(fix[0]),['seasonEv:goal|g1-1']);
A.equal((fix[0].match(/SÜRESİ DOLDU/g)||[]).length,2);
A.match(fix[0],/ALINDI/);A.match(fix[0],/GEÇMİŞ HAFTA/);
A.deepEqual(actions(fix[1]),['seasonEv:goal|g2-1','seasonEv:goal|g2-2']);
A.match(fix[1],/HEDEF ÖDÜLLERİNİ AL/);
A.deepEqual(fix.slice(2),stock.slice(2),'current and future sections must be byte-identical');
A.match(fix[2],/BU HAFTA · 6 GÜN KALDI/);
A.match(fix[3],/6 GÜN SONRA AÇILIR/);
A.match(fix[3],/KİLİTLİ/);
state.weeks[1]=w(2,'past',['claimed','claimed','claimed'],'ready');
A.deepEqual(actions(screen(sources[1])[1]),['seasonEv:goal|b2'],'earned old bonus retains AL');
state.weeks[1]=w(2,'past',['claimed','claimed','claimed'],'claimed');
A.deepEqual(actions(screen(sources[1])[1]),[],'claimed old bonus does not gain action');
A.equal((screen(sources[1])[1].match(/ALINDI/g)||[]).length,4);
console.log('PASS: exact source RED reproduction; past incomplete/earned/claimed goals, recoverable/earned/claimed bonuses; current/future markup identical.');
"""
r=subprocess.run(['node','-e',js,json.dumps([renderer(raw),renderer(candidate)],ensure_ascii=False)])
raise SystemExit(r.returncode)
