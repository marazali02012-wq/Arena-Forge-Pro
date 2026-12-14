 // V328 gelişim paketleri (tüketilebilir, Google Play). Eski kozmetik IDS listesine eklenmez.
 // Ödül yalnızca sunucu Google'dan doğruladıktan ve veritabanına yazdıktan sonra, sunucunun bildirdiği farkla yerel kayda eklenir.
 const GROWTH_SALES=false; // Gerçek Play lisans testleri, canlı migration ve sunucu bayrağı onaylanmadan true YAPMA.
 const GFN='https://arena-forge-online-server.onrender.com/api/v1/store/growth';
 const GROWTH=Object.freeze(__PACKS__.map(p=>Object.freeze({...p,...(p.runes?{runes:Object.freeze(p.runes)}:{})})));
 const GIDS=new Set(GROWTH.map(p=>p.id)),GRUNES=['common','rare','epic','legend','platinum'],GQ='afpGrowthVerifyQueueV328',GLIM=999999;
 let gPrices=Object.create(null),gTarget='',gInfo='',gBusy=false,gServerOn=false,gStatusAt=0,gUid='',gDrain=false;
 const gBridge=()=>{const b=window.AFPPlayNative;return b&&typeof b.isReady==='function'&&typeof b.getProducts==='function'&&typeof b.buy==='function'&&typeof b.restore==='function'?b:null};
 const gNative=()=>{try{return !!gBridge()&&gBridge().isReady()===true;}catch(_){return false;}};
 const gReady=()=>GROWTH_SALES===true&&gServerOn&&gNative();
 const gHex=v=>typeof v==='string'&&/^[0-9a-f]{64}$/.test(v);
 const gTry=n=>(n/100).toFixed(2).replace('.',',')+' TL';
 function growthTargets(){
  try{return PREP_HERO_TYPES.filter(t=>HERO_INFO[t]&&AF59_ACTIVE_SET.has(t)&&isUnlocked(t)&&!afp182PassOnly(t)&&heroLevel(t)<30).map(t=>({id:t,label:String(HERO_INFO[t].name||t)}));}catch(_){return [];}
 }
 function gGuard(){const a=account(),id=a?.id||'';if(id!==gUid){gUid=id;gPrices=Object.create(null);gTarget='';gInfo='';}return a;}
 function gPassOwned(){try{return !!(typeof profile==='object'&&profile&&profile.seasonPass&&profile.seasonPass.premiumUnlocked===true);}catch(_){return false;}}
 function gPaint(){const el=document.getElementById('afp175PlayShelf');if(el)el.innerHTML=renderGrowthPreview();}
 function gStatus(s){gInfo=String(s||'').slice(0,200);gPaint();}
 const GERR={sales_disabled:'Satış şu an kapalı.',unauthorized:'Oturum süresi doldu; yeniden giriş yap.',ineligible:'Bu minyona paket alınamaz (kilitli, en üst seviyede veya bilete özel).',
  season_ineligible:'Bu sezonun premium bileti zaten açık veya sezon değişti.',balance_limit:'Bakiye üst sınırı aşılacağı için paket alınamaz.',rate_limited:'Çok fazla deneme yapıldı; biraz sonra tekrar dene.',
  profile_required:'Önce Ayarlar › Kayıt › Buluta yedekle ile hesabını eşitle.',consistent_profile_required:'Bulut kaydı tutarsız; önce buluta yedekle.',purchase_revoked:'Bu ödeme iade edilmiş; paket verilmez.',
  account_mismatch:'Bu ödeme başka bir oyun hesabına ait; o hesapla giriş yapınca teslim edilir.',test_purchase:'Test ödemeleri bu sürümde kabul edilmiyor.'};
 const gErr=e=>GERR[e&&e.message]||'İşlem tamamlanamadı. Ücret alındıysa paket otomatik yeniden denenecek.';
 async function gCall(path,payload,uid){
  const a=gGuard();if(!a)throw Error('unauthorized');
  if(uid&&uid!==a.id)throw Error('account_changed');
  const abort=new AbortController(),timer=setTimeout(()=>abort.abort(),15000);
  try{
   const res=await fetch(GFN+path,{method:payload?'POST':'GET',signal:abort.signal,headers:{'Authorization':'Bearer '+a.jwt,'apikey':PUBLISHABLE,'Content-Type':'application/json'},...(payload?{body:JSON.stringify(payload)}:{})});
   const data=await res.json().catch(()=>null);
   if(!res.ok||!data||data.ok!==true){const err=Error(typeof data?.error==='string'?data.error:'network');err.final=res.status>=400&&res.status<500&&res.status!==429&&res.status!==401;throw err;}
   if(account()?.id!==a.id)throw Error('account_changed');
   return data;
  }finally{clearTimeout(timer);}
 }
 async function gCheckServer(force){
  if(GROWTH_SALES!==true||(!force&&Date.now()-gStatusAt<60000))return;
  gStatusAt=Date.now();
  try{const r=await fetch(GFN+'/status',{method:'GET'});const d=await r.json();gServerOn=!!(d&&d.ok===true&&d.enabled===true);}catch(_){gServerOn=false;}
  if(gReady()){try{gBridge().getProducts();}catch(_){}}
  gPaint();
 }
 function gSeen(uid){try{const s=JSON.parse(localStorage.getItem('afpCloudLastSeenV1')||'null');return s&&s.uid===uid&&Number.isSafeInteger(s.revision)?s:null;}catch(_){return null;}}
 function gQueue(){try{const q=JSON.parse(localStorage.getItem(GQ)||'[]');return Array.isArray(q)?q.filter(x=>x&&typeof x.uid==='string'&&GIDS.has(x.productId)&&typeof x.token==='string'&&x.token.length>=12&&x.token.length<=4096).slice(-20):[];}catch(_){return [];}}
 function gSaveQueue(q){try{localStorage.setItem(GQ,JSON.stringify(q.slice(-20)));}catch(_){}}
 /* Sunucu ödülü buluttaki kayda yazdı (revision). Yerel kayıt yalnızca bulutun bu cihazın son gördüğü sürümünden tam bir adım
    ilerde olduğu durumda aynı farkla güncellenir; böylece ödül iki kez eklenmez ve yerel ilerleme kaybolmaz. */
 function gApply(res,uid){
  const g=res&&res.grant;
  if(!g||!GIDS.has(g.productId)||!Number.isSafeInteger(res.revision))return 'invalid';
  const seen=gSeen(uid);
  if(seen&&seen.revision>=res.revision)return 'already';
  if(!seen||seen.revision!==res.revision-1)return 'cloud';
  if(typeof profile!=='object'||!profile)return 'cloud';
  const snap=JSON.stringify(profile);
  const put=()=>{for(const k of Object.keys(profile))delete profile[k];Object.assign(profile,JSON.parse(snap));};
  if(g.seasonPass){
   if(!profile.seasonPass||profile.seasonPass.season!==g.season||profile.seasonPass.premiumUnlocked)return 'cloud';
   profile.seasonPass.premiumUnlocked=true;
  }else{
   const c=Math.floor(+g.credits||0),s=Math.floor(+g.shards||0),t=String(g.target||'');
   if(!/^[a-z][a-z0-9_]{0,79}$/.test(t)||c<0||s<0)return 'invalid';
   const runes=GRUNES.map(k=>Math.floor(+(g.runes&&g.runes[k])||0));
   if((+profile.credits||0)+c>GLIM||(+(profile.shards&&profile.shards[t])||0)+s>GLIM||runes.some((n,i)=>(+(profile.afpMG&&profile.afpMG.runes&&profile.afpMG.runes[GRUNES[i]])||0)+n>GLIM))return 'cloud';
   profile.credits=(+profile.credits||0)+c;
   if(!profile.shards||typeof profile.shards!=='object')profile.shards={};
   profile.shards[t]=(+profile.shards[t]||0)+s;
   if(!profile.afpMG||typeof profile.afpMG!=='object')profile.afpMG={};
   if(!profile.afpMG.runes||typeof profile.afpMG.runes!=='object')profile.afpMG.runes={};
   GRUNES.forEach((k,i)=>{if(runes[i]>0)profile.afpMG.runes[k]=(+profile.afpMG.runes[k]||0)+runes[i];});
  }
  try{if(typeof saveProfile!=='function'||!saveProfile()){put();return 'cloud';}}catch(_){put();return 'cloud';}
  try{localStorage.setItem('afpCloudLastSeenV1',JSON.stringify({...seen,revision:res.revision,coins:(Number(seen.coins)||0)+(g.seasonPass?0:Math.floor(+g.credits||0)),at:Date.now()}));}catch(_){}
  try{if(typeof updateProfileUI==='function')updateProfileUI();}catch(_){}
  return 'applied';
 }
 async function gDrainQueue(){
  if(!gReady()||gDrain)return;
  const a=gGuard();if(!a)return;
  gDrain=true;
  try{
   for(const item of gQueue().filter(x=>x.uid===a.id)){
    let drop=false;
    try{
     const r=await gCall('/verify',{productId:item.productId,purchaseToken:item.token},a.id);
     if(r.status==='PENDING'){gStatus('Ödeme bekleniyor. Tamamlanınca paket otomatik teslim edilir.');continue;}
     if(r.status!=='DELIVERED'&&r.status!=='DELIVERED_FINALIZE_PENDING')continue;
     drop=true;
     const how=gApply(r,a.id);
     gStatus(how==='applied'||how==='already'?'Paket hesabına teslim edildi.':'Paket hesabına teslim edildi. Bu cihaza almak için Ayarlar › Kayıt › Buluttan geri yükle.');
    }catch(e){if(e.final){drop=true;gStatus(gErr(e)+(e.message==='purchase_revoked'||e.message==='account_mismatch'?'':' Paket verilmediği için Google Play bu ödemeyi 3 gün içinde otomatik iade eder.'));}else gStatus('Teslim doğrulanamadı; bağlantı gelince yeniden denenecek.');}
    if(drop)gSaveQueue(gQueue().filter(x=>x.token!==item.token));
   }
  }finally{gDrain=false;gPaint();}
 }
 async function gBuy(id){
  if(!GIDS.has(id))return gStatus('Ürün tanınmadı.');
  if(!gReady())return gStatus('Satış şu an kapalı.');
  const a=gGuard();if(!a)return gStatus('Satın alma için hesapla giriş yap.');
  const p=GROWTH.find(x=>x.id===id);
  if(!gPrices[id])return gStatus('Google Play fiyatı henüz alınmadı.');
  if(p.seasonPass&&gPassOwned())return gStatus(GERR.season_ineligible);
  let target=null;
  if(!p.seasonPass){target=gTarget;if(!growthTargets().some(t=>t.id===target))return gStatus('Önce parça verilecek açık minyonu seç.');}
  const seen=gSeen(a.id);if(!seen)return gStatus(GERR.profile_required);
  if(gBusy)return;gBusy=true;gPaint();
  try{
   const r=await gCall('/prepare',{productId:id,target},a.id);
   if(!gHex(r.intent)||!gHex(r.accountId))throw Error('network');
   if(r.revision!==seen.revision)return gStatus('Bulut kaydın bu cihazdan farklı. Önce eşitle, sonra satın al.');
   if(gBridge().buy(id,r.accountId,r.intent)!==true)return gStatus('Google Play ödeme penceresi açılamadı.');
   gStatus('Google Play ödeme penceresi açılıyor…');
  }catch(e){gStatus(gErr(e));}
  finally{gBusy=false;gPaint();}
 }
 function gRestore(){
  if(!gReady())return gStatus('Satış şu an kapalı.');
  if(!gGuard())return gStatus('Önce hesabınla giriş yap.');
  try{gBridge().restore();gStatus('Google Play satın alımları kontrol ediliyor…');}catch(_){gStatus('Satın almalar sorgulanamadı.');}
 }
 function gEvent(raw){
  if(GROWTH_SALES!==true)return false;
  try{
   const e=typeof raw==='string'?JSON.parse(raw):raw;
   if(!e||typeof e.type!=='string')return false;
   const a=gGuard();
   if(e.type==='ready'){gCheckServer(true);return true;}
   if(e.type==='products'&&Array.isArray(e.products)){gPrices=Object.create(null);for(const p of e.products)if(p&&GIDS.has(p.productId)&&typeof p.price==='string'&&p.price.length<40)gPrices[p.productId]=p.price;gPaint();return true;}
   if(e.type==='purchase'){
    if(!a||!GIDS.has(e.productId)||typeof e.purchaseToken!=='string'||e.purchaseToken.length<12||e.purchaseToken.length>4096)return false;
    // Android olayı ödül VERMEZ: jeton sırayla sunucuda doğrulanır; kuyruk uygulama kapanırsa korunur.
    const q=gQueue();if(!q.some(x=>x.token===e.purchaseToken)){q.push({uid:a.id,productId:e.productId,token:e.purchaseToken,at:Date.now()});gSaveQueue(q);}
    gDrainQueue();return true;
   }
   if(e.type==='pending'){gStatus('Ödeme bekleniyor. Tamamlanınca paket otomatik teslim edilir.');return true;}
   if(e.type==='cancelled'){gStatus('İşlem iptal edildi. Ücret alınmadı.');return true;}
   if(e.type==='error'){gStatus(e.retryable?'Google Play bağlantısı kurulamadı; biraz sonra tekrar dene.':'Google Play işlemi tamamlanamadı.');return true;}
   if(e.type==='restore_complete'){gDrainQueue();if(!(e.count>0))gStatus('Bekleyen satın alım bulunamadı.');return true;}
   return false;
  }catch(_){gStatus('Android yanıtı işlenemedi.');return false;}
 }
 function renderGrowthPreview(){
  const a=gGuard(),on=gReady(),targets=growthTargets(),runeNames=['Sıradan','Nadir','Epik','Efsanevi','Platin'];
  if(GROWTH_SALES===true)queueMicrotask(()=>gCheckServer(false));
  if(gTarget&&!targets.some(t=>t.id===gTarget))gTarget='';
  const choices=targets.map(t=>'<option value="'+esc(t.id)+'"'+(t.id===gTarget?' selected':'')+'>'+esc(t.label)+'</option>').join('');
  const selector='<label class="afp175-note">Parça hedefi <select data-afp-growth-target="1" aria-label="Açık minyon seç" style="display:block;max-width:100%;min-height:30px;margin-top:3px;font:600 11px/1.2 system-ui,sans-serif"'+(!targets.length?' disabled':'')+'><option value="">'+(targets.length?'Açık minyon seç':'Uygun açık minyon yok')+'</option>'+choices+'</select></label>';
  const cards=GROWTH.map(p=>{const desc=p.seasonPass?'Mevcut sezonun premium ödül yolu. 5.000 krediyle açma seçeneği korunur.':esc(p.credits)+' kredi · '+esc(p.shards)+' seçili açık minyon parçası<br>'+p.runes.map((n,i)=>esc(n)+' '+runeNames[i]+' rünü').join(' · ');
   const price=on&&gPrices[p.id]?esc(gPrices[p.id]):'Taslak fiyat: '+gTry(p.tryKurus);
   const btn=!on?'<button type="button" disabled aria-disabled="true" data-afp-growth-preview="'+esc(p.id)+'">SATIŞ KAPALI</button>'
    :(p.seasonPass&&gPassOwned())?'<button type="button" disabled aria-disabled="true">BU SEZON AÇIK</button>'
    :'<button type="button" data-afp-growth-buy="'+esc(p.id)+'"'+(!a||gBusy||!gPrices[p.id]||(!p.seasonPass&&!gTarget)?' disabled':'')+'>GOOGLE PLAY İLE AL</button>';
   return '<article class="afp175-product"><b>'+esc(p.label)+'</b><small>'+desc+'</small><span>'+price+'</span>'+btn+'</article>';
  }).join('');
  const head=on?'<p class="afp175-note">Gelişim paketleri · Ödeme Google Play ile yapılır, paket sunucu doğrulamasından sonra hesabına eklenir. Kupa yolu ve ücretsiz kazanımlar değişmedi.</p>'
   :'<p class="afp175-note">Gelişim paketleri · Satış kapalı. Gerçek ödeme ve ödül teslimi güvenlik testlerinden sonra açılır. Kupa yolu ve mevcut ücretsiz kazanımlar değişmedi.</p>';
  const foot='<div class="afp175-bottom"><button type="button" data-afp-growth-restore="1"'+(!on||!a?' disabled':'')+'>Satın alımları geri yükle</button><span role="status" aria-live="polite">'+esc(gInfo||(on?(a?'Google Play bağlantısı hazır.':'Satın alma için hesapla giriş yap.'):'Kilitli minyon satın alınamaz. Google Play fiyatları ve güvenli sunucu teslimi doğrulanmadan satış açılmaz.'))+'</span></div>';
  return head+selector+'<div class="afp175-products">'+cards+'</div>'+foot;
 }
 document.addEventListener('click',function(e){const btn=e.target?.closest?.('[data-afp-growth-buy],[data-afp-growth-restore]');if(!btn)return;e.preventDefault();e.stopImmediatePropagation();if(btn.disabled)return;if(btn.hasAttribute('data-afp-growth-buy'))gBuy(btn.getAttribute('data-afp-growth-buy'));else gRestore();},true);
 document.addEventListener('change',function(e){const s=e.target;if(!s||!s.matches||!s.matches('[data-afp-growth-target]'))return;const v=String(s.value||'');gTarget=growthTargets().some(t=>t.id===v)?v:'';gPaint();},true);
 document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&gReady())gDrainQueue();});
 window.AFPGrowthStoreV328=Object.freeze({catalog:GROWTH,get enabled(){return gReady();},buy:gBuy,restore:gRestore,onNativeEvent:gEvent,render:renderGrowthPreview});
