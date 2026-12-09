window.imperatorTrace=[];
const ak='afp263:boss_bosluk_imparatoru';
const coldD=()=>{const d=AFP286_BOSS_DEFS[ak],i=AF263_BOSS_IMG['boss_bosluk_imparatoru|idle'];return {hasNorm:!!d.norm,building:!!d.building,hasSrc:!!window.AFP263BossArt?.boss_bosluk_imparatoru?.idle,cache:!!i,decoded:!!i?.naturalWidth};};
const rawEnsure=afp286Ensure;
window.imperatorEnsure=[];
afp286Ensure=function(k){if(k===ak&&window.imperatorEnsure.length<8)window.imperatorEnsure.push({t:elapsed,...coldD()});return rawEnsure.call(this,k);};
const rawDrawBoss=af36DrawBossArtwork;
af36DrawBossArtwork=function(b){
 const log=b?._afp263Boss===ak&&window.imperatorTrace.length<12?{t:elapsed,before:coldD()}:null;
 const v=rawDrawBoss.call(this,b);
 if(log){const a=b._afp286?.last;window.imperatorTrace.push({...log,returned:v,type:a?.type||null,ownFallback:b._afp263Last?.id||null,after:coldD()});}
 return v;
};
