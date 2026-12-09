 function rd317Receipt(n,credit,extra){
  const w=rdWin(), panel=w.querySelector('.afx-winPanel'), acts=w.querySelector('.afx-winActs');
  panel.querySelector('.af317-road-receipt')?.remove();
  const receipt=document.createElement('div');
  receipt.className='af317-road-receipt';
  receipt.setAttribute('aria-hidden','true'); // existing status message announces the result once
  const title=n.char?'KOLEKSİYONA EKLENDİ':'ÖDÜL KAYDEDİLDİ';
  const detail=n.title+(credit>0?' · +'+fmt(credit)+' kredi':'')+(extra>1?' · '+fmt(extra)+' ödül alındı':'');
  receipt.innerHTML='<span class="af317-road-seal">'+icon('check')+'</span><span><strong>'+esc(title)+'</strong><small>'+esc(detail)+'</small></span>';
  panel.insertBefore(receipt,acts);
 }
