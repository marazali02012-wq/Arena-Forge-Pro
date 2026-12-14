'use strict';
// R4 is presentation only; apply after the byte-pinned Dot atomic R3, not Claude's alternative.
const fs=require('node:fs'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const pin='1ea980703be1f7db37f93bbd89c9a4dbb24bbd88bbe8acf4c147257724b6654e';
function patch(src){
 assert.equal(createHash('sha256').update(src).digest('hex'),pin);
 function edit(a,b){assert.equal(src.split(a).length,2,a);src=src.replace(a,()=>b);}
 edit("  if(reward.towerSaveFailed)$('endText').textContent=reward.towerModeNote;\n  else if(reward.towerModeNote)",`  const towerResult=$('end');
  if(reward.towerSaveFailed){
    towerResult.dataset.afpTowerSaveFailed='1';
    $('endTitle').textContent='KAYIT BAŞARISIZ';
    $('endText').textContent=reward.towerModeNote;
  }else delete towerResult.dataset.afpTowerSaveFailed;
  if(!reward.towerSaveFailed&&reward.towerModeNote)`);
 edit(" const tiles=d.tiles.slice(0,6),box=q('tiles');",` const towerSaveFailed=mk==='tower'&&$('end')?.dataset.afpTowerSaveFailed==='1';
 const towerSaveNote=towerSaveFailed?String($('endText')?.textContent||'Kayıt başarısız. Yeniden dene.'):'';
 const tiles=towerSaveFailed?[]:d.tiles.slice(0,6),box=q('tiles');`);
 edit("(info?.mode==='echo'&&info.echoSettlement?.ok===false&&isWin()?", "(towerSaveFailed?esc(towerSaveNote):info?.mode==='echo'&&info.echoSettlement?.ok===false&&isWin()?");
 edit(" const key=tiles.map(t=>t[1]+'='+t[2]).join('|')||'-';", " const key=towerSaveFailed?'tower-save-failed':tiles.map(t=>t[1]+'='+t[2]).join('|')||'-';");
 edit("+(MODE_LABEL[mk]||'')+' · '+tiles.map(t=>t[1]+' +'+t[2]).join(', '));","+(MODE_LABEL[mk]||'')+' · '+(towerSaveFailed?towerSaveNote:tiles.map(t=>t[1]+' +'+t[2]).join(', ')));");
 return src;
}
if(require.main===module)fs.writeFileSync(process.argv[3],patch(fs.readFileSync(process.argv[2],'utf8')),{flag:'wx',mode:0o600});
module.exports=patch;
