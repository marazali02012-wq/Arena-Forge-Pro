 function rd317Receipt(n,credit,earned,shards0,p2){
  const w=rdWin(), panel=w.querySelector('.afx-winPanel'), acts=w.querySelector('.afx-winActs');
  panel.querySelector('.af317-road-receipt')?.remove();
  const receipt=document.createElement('div');
  receipt.className='af317-road-receipt af317-reveal';
  w.classList.add('af317-active-reveal');
  receipt.setAttribute('aria-hidden','true');
  const type=n.kind==='parts'?'parts':n.kind==='credits'||n.kind==='inf'?'coins':'portrait';
  receipt.dataset.rewardType=type;
  const items=new Map();
  for(const reward of earned){
   if(reward.parts&&!items.has(reward.parts)){
    const gained=Math.max(0,(+p2.shards?.[reward.parts]||0)-(+shards0[reward.parts]||0));
    if(gained>0)items.set(reward.parts,{title:reward.title,amount:gained});
   }
  }
  const stacks=[...items.values()];
  const rows=(credit>0?'<span class="af317-reward-line">'+icon('coin')+'<b>+'+fmt(credit)+' KREDİ</b></span>':'')+
   stacks.slice(0,2).map(s=>'<span class="af317-reward-line">'+icon('shard')+'<b>+'+fmt(s.amount)+' PARÇA</b><small>'+esc(s.title)+'</small></span>').join('')+
   (stacks.length>2?'<span class="af317-reward-line"><small>+'+fmt(stacks.slice(2).reduce((sum,s)=>sum+s.amount,0))+' parça · '+fmt(stacks.length-2)+' diğer minyon</small></span>':'');
  const title=n.char?'KOLEKSİYONA EKLENDİ':earned.length>1?fmt(earned.length)+' ÖDÜL KAYDEDİLDİ':type==='parts'?'MİNYON PARÇASI ALINDI':'ÖDÜL KAYDEDİLDİ';
  const visual=rdArt(n,true)+(type==='parts'?'<span class="af317-shard-token">'+af224Art('shard')+'</span>':'');
  receipt.innerHTML='<div class="af317-claim-stage">'+visual+'<i class="af317-claim-sparks"></i></div><div class="af317-claim-copy"><small class="af317-claim-need">'+fmt(n.cups)+' KUPA ÖDÜLÜ</small><strong>'+esc(n.title)+'</strong><span class="af317-claim-state">'+icon('check')+esc(title)+'</span>'+(rows?'<div class="af317-reward-totals">'+rows+'</div>':'')+'</div>';
  panel.insertBefore(receipt,acts);
 }
