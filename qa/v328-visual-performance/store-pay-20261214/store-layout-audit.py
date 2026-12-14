"""Tarayıcısız mağaza yerleşim tahmini (740×360, 800×360). Gerçek ekran görüntüsünün yerine geçmez.
Mağaza betiği HTML'den çıkarılır, VM'de satış kapalı ve açık (test kopyası) iki halde çizilir; metinler DejaVu Sans ile
(Android'deki Roboto'dan geniş, yani kötümser) ölçülür. Kart genişliği CSS'ten hesaplanır: kategori sütunu clamp(108px,15vw,180px),
gövde dolgusu 8px, raf dolgusu 5px, 3 sütun, 7px aralık, kart dolgusu 8px + 1px kenarlık. Ayrıca dış kapsayıcı için 48px pay bırakılır.
Kullanım: python3 store-layout-audit.py OZEL.html"""
import sys,re,json,subprocess,html as H
from PIL import ImageFont
src=open(sys.argv[1],encoding='utf-8').read()
script=re.search(r'<script id="AFP_PLAY_BILLING_V360175">([\s\S]*?)</script>',src).group(1)
names={}
for m in re.finditer(r'"(af37_[a-z0-9_]+|afn_[a-z0-9_]+)":\{"no":\d+,"file":"\d+_([^".]+)\.png"',src):names.setdefault(m.group(1),m.group(2).replace('_',' '))
node=r'''
const vm=require('vm');const [code,names]=JSON.parse(require('fs').readFileSync(0,'utf8'));const out={};
(async()=>{for(const on of [false,true]){
 const ids=Object.keys(names);const el={innerHTML:''};const window={AFPPlayNative:{isReady:()=>true,getProducts(){},buy(){return true},restore(){}}};
 const ctx={window,console,AbortController,setTimeout,clearTimeout,queueMicrotask:()=>{},fetch:async()=>({ok:true,status:200,json:async()=>({ok:true,enabled:true})}),
  document:{getElementById:()=>el,addEventListener(){}},localStorage:{getItem:k=>k==='afpSupabaseSessionV1'?JSON.stringify({user:{id:'u1'},access_token:'t',expires_at:Date.now()/1000+9999}):null,setItem(){}},
  PREP_HERO_TYPES:ids,HERO_INFO:Object.fromEntries(ids.map(t=>[t,{name:names[t]}])),AF59_ACTIVE_SET:new Set(ids),isUnlocked:()=>true,afp182PassOnly:()=>false,heroLevel:()=>1};
 vm.runInNewContext(on?code.replace('const GROWTH_SALES=false;','const GROWTH_SALES=true;'):code,ctx);const S=window.AFPGrowthStoreV328;
 if(on){S.onNativeEvent({type:'ready'});}
 out[on?'on':'off']={pre:S.render()};
if(on){await new Promise(r=>setTimeout(r,20));{S.onNativeEvent({type:'products',products:['afp_growth_small_v1','afp_growth_medium_v1','afp_growth_large_v1','afp_growth_legend_v1','afp_premium_season_v1'].map(id=>({productId:id,price:'₺249,99'}))});out.on={html:S.render()};out.off.html=out.off.pre;console.log(JSON.stringify(out));}}
}})();'''
r=subprocess.run(['node','-e',node],input=json.dumps([script,names]).encode(),capture_output=True,check=True)
data=json.loads(r.stdout)
F=lambda w,px:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if w>=600 else ''),px)
def tw(t,w,px):return F(w,px).getlength(t)
def lines(text,w,px,width):
 n=0
 for para in text.split('\n'):
  cur=0;n+=1
  for word in para.split():
   ww=tw(word,w,px);sp=tw(' ',w,px)
   if cur and cur+sp+ww>width:n+=1;cur=ww
   else:cur=cur+(sp if cur else 0)+ww
 return n
def txt(x):return H.unescape(re.sub(r'<[^>]+>','',x.replace('<br>','\n')))
res={'names':len(names)}
for mode in ('off','on'):
 h=data[mode]['html'];cards=re.findall(r'<article class="afp175-product">(.*?)</article>',h,re.S);assert len(cards)==5
 opts=[txt(o) for o in re.findall(r'<option[^>]*>(.*?)</option>',h)]
 for W in (740,800):
  cat=min(180,max(108,W*0.15));panel=W-48-cat-16-10;card=(panel-14)/3-18
  worst=0;maxh=0;words=[]
  for c in cards:
   b=txt(re.search(r'<b>(.*?)</b>',c).group(1));small=txt(re.search(r'<small>(.*?)</small>',c,re.S).group(1));price=txt(re.search(r'<span>(.*?)</span>',c).group(1));btn=txt(re.search(r'<button[^>]*>(.*?)</button>',c).group(1))
   for t,w,px,lim in ((b,800,12,card),(small,500,10,card),(price,700,10,card),(btn,800,10,card-12)):
    for word in t.split():worst=max(worst,tw(word,w,px)/lim);words.append((round(tw(word,w,px)),word))
   hgt=lines(b,800,12,card)*13.8+lines(small,500,10,card)*13+lines(price,700,10,card)*12.5+max(30,lines(btn,800,10,card-12)*12+12)+3*5+16
   maxh=max(maxh,hgt)
  sel=max(tw(o,600,11) for o in opts)+30
  res[f'{mode}_{W}']={'cardContentPx':round(card),'longestWordRatio':round(worst,2),'selectPx':round(sel),'panelPx':round(panel),'selectFits':sel<=panel,'cardHeightPx':round(maxh),'shelfHeightPx':round(2*maxh+7+3*40+60),'minFontPx':10,'longest':max(words)}
print(json.dumps(res,ensure_ascii=False))
ok=all(v['longestWordRatio']<1 and v['selectFits'] for k,v in res.items() if k!='names')
print('YATAY TAŞMA YOK (tahmin)' if ok else 'YATAY TAŞMA RİSKİ');sys.exit(0 if ok else 1)
