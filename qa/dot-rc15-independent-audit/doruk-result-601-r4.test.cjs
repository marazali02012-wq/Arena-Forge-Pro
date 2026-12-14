'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
function cut(x,y){const i=src.indexOf(x),j=src.indexOf(y,i);a(i>=0&&j>i,[x,y]);return src.slice(i,j)}
const paint=cut('function paint(info,first){\n const d=compute(info);','\nfunction fx(){');
const prepare=cut("  $('endTitle').textContent=options.title?", "  const victoryPick=$('victoryPick');");
const run=({mode='tower',bad=false,win=true,qty=0}={})=>{
 const nodes=Object.fromEntries(['end','endTitle','endText','cups','tp','season','mode','tiles'].map(k=>[k,{dataset:{},style:{setProperty(){}},children:[],querySelectorAll:()=>[]}]));
 const root={querySelector(sel){return nodes[sel.match(/"([^"]+)"/)[1]]},setAttribute(k,v){this[k]=v}};
 const c={root,compute:()=>({cups:0,tp:0,season:0,tiles:qty?[['credit','Kredi',qty]]:[]}),setNum(){},af263RaidKind:false,
  afqvResultMode:()=>mode,MODE_LABEL:{tower:'DORUK KULESİ',campaign:'SEFER'},$:id=>nodes[id],isWin:()=>win,esc:s=>s,tileArt:()=>'',tween(){},fmt:String,
  options:{},isDraw:false,won:win,gameMode:mode,customText:'',reward:bad?{towerSaveFailed:true,towerModeNote:'Kule ilerlemesi ve ödüller kaydedilemedi; yeniden dene.'}:{}};
 vm.createContext(c);vm.runInContext("{"+prepare+"}"+paint+"\npaint({mode:gameMode},true);",c);
 const first=nodes.tiles.innerHTML, label=root['aria-label'], modeHtml=nodes.mode.innerHTML;
 c.reward={};vm.runInContext("{"+prepare+"}\npaint({mode:gameMode},false);",c);
 return {first,label,modeHtml,after:nodes.tiles.innerHTML};
};
for(const win of [true,false]){
 const {first,label,modeHtml,after}=run({bad:true,win});
 a.match(first,/Kule ilerlemesi ve ödüller kaydedilemedi/);
 a.match(label,/Kule ilerlemesi ve ödüller kaydedilemedi/);
 a.match(modeHtml,/KAYIT BAŞARISIZ/);
 a.doesNotMatch(after,/kaydedilemedi/);
}
a.match(run({qty:1}).first,/data-v="1"/);
a.match(run({mode:'campaign',win:false}).first,/Bu maçta ödül yok/);
console.log('4/4 quick-result paths: tower failure win/loss and clearing; normal prize; unrelated mode');
