"""V328 seller disclosures only. No purchase or game logic changes."""
from pathlib import Path
import hashlib,re,subprocess,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='4782a50813b094bce563e86686f8e9113f21d4c3957cc57de9cc989cec538c93'
OLD=b"  return head+selector+'<div class=\"afp175-products\">'+cards+'</div>'+foot;"
NEW='''  const sellerPolicy='<p class="afp175-note" data-afp-refund-policy="1"><b>Satın alma ve iade:</b> Kullanılan dijital kaynaklar ve kullanılan sezon bileti için yalnızca fikir değiştirmeye dayalı gönüllü iade sunulmaz. Anında teslim edilen dijital ürünlerde uygulanabilir cayma hakkı istisnaları geçerlidir. Yasal haklarınız ve Google Play iade kuralları saklıdır.</p>'+
   '<details class="afp175-note" data-afp-seller-terms="2026-12-14"><summary>Satın alma koşulları</summary><p>Ödeme Google Play üzerinden, gösterilen güncel fiyatla tek seferde yapılır. Abonelik veya otomatik yenileme yoktur. Ürünler doğrulanmış oyun hesabına teslim edilir. Bekleyen ödeme tamamlanmadan ürün verilmez.</p><p>Kredi, rün ve minyon parçaları yalnız Arena Forge Pro içinde kullanılır; gerçek para karşılığı bozdurulamaz veya başka hesaba satılamaz. Sezon bileti yalnız satın alındığı sezon için geçerlidir.</p><p>Google Play tarafından iptal veya iade edilen ödüller geri alınabilir. Sahte ödeme, aynı ödülü tekrar alma girişimi ve kanıtlanan ödeme kötüye kullanımı incelenebilir. Tekrarlanan kötüye kullanımda orantılı kısıtlamalar değerlendirilebilir; geçerli iade talebi tek başına ihlal değildir.</p><p>Teslim edilmeyen, hatalı veya yetkisiz ödemelerde geçerli haklarınız korunur. Google Play sipariş geçmişinden işlem durumunu ve uygulamanın Google Play destek bilgilerini kontrol edebilirsiniz.</p></details>';
  return head+sellerPolicy+selector+'<div class="afp175-products">'+cards+'</div>'+foot;'''.encode('utf8')
def patch(raw):
 assert sha(raw)==BASE
 assert raw.count(OLD)==1 and raw.count(NEW)==0
 out=raw.replace(OLD,NEW,1)
 assert out.replace(NEW,OLD,1)==raw
 assert out.count(b'const GROWTH_SALES=false;')==1
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 a,b=[list(re.finditer(pat,x,re.I|re.S)) for x in (raw,out)]
 assert len(a)==len(b)==116
 assert [i for i,(x,y) in enumerate(zip(a,b)) if x[0]!=y[0]]==[19]
 subprocess.run(['node','--check'],input=b[19][1],check=True)
 return out
if __name__=='__main__':
 out=patch(Path(sys.argv[1]).read_bytes())
 with open(sys.argv[2],'xb') as f:f.write(out)
 print(sha(out),len(out),'exact reverse; only script 19 changed')
