const {readFileSync}=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
for(const p of process.argv.slice(2)){
 const html=readFileSync(p,'utf8'), src=html.slice(html.indexOf('const af317BossContactCache='),html.indexOf('function afp295DrawGroundShadows(){'));
 const b={isBoss:true,hp:100,team:'enemy',lane:1,x:.9};
 const c=vm.createContext({playing:true,units:[b],elapsed:1,W:800,H:360,laneX:x=>80+x*640,af316DepthOrdinary:()=>true,af323IsShooter:()=>false,af264Hidden:()=>false,af264Buried:()=>false,afp179IsBuried:()=>false,afp286Ensure:()=>({norm:true}),afp286KeyOf:()=>'',afp286ScreenH:()=>130});
 vm.runInContext(src,c);
 for(const team of ['ally','enemy']){
  b.team=team==='ally'?'enemy':'ally';
  const sample={heroType:'afn_alize_bicakli',hp:97,team,lane:1,x:team==='ally'?.89:.91,_afTgt:b};
  const dx=c.af317BossContact(sample,56);
  const other=c.af317BossContact({...sample,heroType:'af37_kilicli_asker'},56);
  assert.equal(dx,0,'Alize must use only original motion');
  assert(Math.abs(other)>0&&Math.abs(other)<=8.64,'normal contact shift limited');
  assert.equal(Math.sign(other),team==='ally'?-1:1);
 }
 console.log('Alize and swordsman: both teams passed.');
}

