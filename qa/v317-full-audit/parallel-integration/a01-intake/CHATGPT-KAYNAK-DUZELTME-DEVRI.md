# ChatGPT’ye A01 kaynak düzeltme devri — RED, oyuna aktarılmadı

[Exact render kaynağı ve yeniden kurulum](KAYNAK.md) · [Motor 72 eş senaryo / 6.540 adım](MEKANIK.md). Referans altılı/yedili kapsamında incelenen orijinal 5 atlas byte'ları ve d14bde928… test adayı korunuyor. Yeniden çizimi ChatGPT üstlenir; bu çalışma yeni çizim/rig/ölüm sprite’ı üretmedi. A01’in mor/koyu yele, kemik detayları, yüz, zırh ve ana silueti korunacak.

## 1. Patinin yere basması — kaynak RED

- Yerel Chromium, 740×360 ve 800×360, iki yön ve üç koridorda: gerçek çizimde düşük ön pati şeridin 1,06–1,15 CSS px üzerinde (yere basıyor gibi), fakat aynı yürüyüş hücresi tutulduğu 144 ms’de **8,951 / 9,677 CSS px** taşınıyor. 12/12 kontrollü vaka. Orta koridorda çizilen 240 kaynak px hücrenin yerel ölçeği yaklaşık .5544 CSS px / px, aynı hücrede sabit ayak izi için gözlenen fark ~16,15 / 17,45 kaynak px. Bu oyunun hızının hatalı olduğu iddiası değil; yürüyüş görüntüsü mesafe / eski .125 stride üzerinden 8 raster kareye yuvarlanırken tek bake içindeki pati yer değiştiremiyor.
- **İstenen kaynak:** seçenek (a) alfa katmanlarında ayrı baş/gövde/kuyruk ve dört uzuv için üst-alt-pati, ayrı omuz/kalça-dirsek/diz-bilek pivotu ve ön/arka maske sırası; yöntem elverirse gerçek dört ayak rig ve ayrı yerel pati izi. Seçenek (b) mevcut tasarımı bozmadan temas sırasında patinin gövdeye göre geriye aktığı temiz ara pozlar. Her karede state/örnek zamanı veya mesafe fazı, dört pati (x,y), grounded/swing/occluded ve katman bilgisi. 240×240 kaynak hücre/çizim görünümü, logical 80, x=40/y=61 temel çıpa ve stok yönü/aynalama korunur. Pozu bir tane daha çoğaltma. Bütün gövdeyi yerinde kilitleme veya sonradan sıçratma yok. Yeniden örneklenirken oyun hızı/zaman/menzil/HP/ölüm/mezar değişmez.
- [Gerçek dört ayak FBX kaynağı — bağımsız Blender referansı](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/7d08c9ac52c5bff2ec66db6845ead2fc73ee0021) tasarım amaçlı ölçü verir; teslim edilen tek katmanlı atlası kendiliğinden hareketlendirmez. Gerçek rig/bağlama ayrı ileri iş ve kabul kapısı.

## 2. Yürüyüş paleti ve gerçek oyun FX’i

- Şimdiki yürüyüşte medyan ışığı artırmak doğru çözüm değil: saydam kıl hariç opak örneklerde Y10/Y90 ~33/150, idle ~19/175, median doygunluk .261 vs .393; yürüyüş orta griye sıkışıyor. Idle’daki mor/kemik ayrım ve koyu/açık kontrastı yürüyüşte de kullan; vuruşta renk sıçraması olmasın, parlamayla saklama.
- Tek kart/tek Canvas draw filtresi renk ayrımını geçici iyileştirebilir; aynı raster ve patinin geometrisi değişmez, gerçek FBX veya temas düzeltmesi değildir. Filtresiz özgün atlas korunur, fiziksel performans ve legacy filtre desteği kanıtlanmadan yayın adayına eklenmez. Renderer genel doz, herhangi başka kart, ölüm/mezar katmanı veya renk ayarı yok.
- Saldırı/özel rasterındaki yay ve gölge benzeri iz, mekanik gerçek olaya ait değilse art layer’a gömülmesin: şeffaf silüet + oyun motorunun mevcut efekt katmanı ayrı. Boş hedef/kesinti/cancel ve gerçek isabet karşılaştırmasına göre sadece art kaynak vuruş vurgusu mekanikle ayrılır. Özel Gölge Çenesi kimliğini ve zamanlamasını bozma. Ölüm atlası ve yaşayan→mezar geçişi orijinal exact kalır.

## 3. Doğrulama sınırı

- Normal tarayıcı renderer seçimi, 740 koşusu: SwiftShader istendi ama AF321 gerçek GL çizimine geçmedi; `software-webgl-canvas`, `hasGL=false`, draw/frames 0/0. Bu **Canvas geri dönüşüdür**, WebGL kabulü değildir. Fiziksel C55/gerçek GPU, doğal maç ve G02 açık.
- Aynı baseline ve test SHA ile iki genişlik/iki takım/üç koridor, oynayan hareket geçişi, gerçek normal/özel ve negatif kontroller, 12 mezar, HP ve yer paritesi. RED çözülmeden A01 recovery HTML’ye girmez; 0/16.

### Son ek kontrol notları

- [Gerçek Canvas palette ve WebGL fallback ölçümü](walk-palette-probe/SONUC.md); 920 eş adım, 316 A01-walk filtre çağrısı, restore her adım. Bağımsız göz bakışında mor/altın daha belirgin ancak göğüs/ağız hâlâ gri; palette tam kabul yok. [Özel ham kayıt ve önce/sonra](https://drive.google.com/file/d/1V3AIaaS32qPAGRoXJRxTx2SQpQc1ll-/view), SHA256 1ae1f8bcb24ac224f37b3996258168d9d89e92a6c25f2e3ce03eaaadcd2d156c.
- Ayrı 740 dost orta koridor seçili gerçek Canvas karelerinde normal t12 vuruşta −26 ve hedef yanında yeni magenta pençe izi (eski aynı karede bu magenta yok); hedef şerit değiştirince normal boşa atış t005–012’de hedef yayı/hasar yazısı görülmedi. Kesilen özel t035’te kasıtlı caster hazırlık ışığı var, hedef temiz; özel gerçek çene t059 ve t080 ısırık −16, seçili karelerde belirgin çift hedef darbesi yok. Hedef yok t060 idle, cast yok. Bu ön görsel gözlem bütün 20 negatif karşılaştırmayı kapsamaz; normal boşa sallama izi ve yanlış hedef-yerel darbe izi aynı şey değildir. Zemin/ekran FX'ini beden atlasına sabitleme ve diğer yön/koridorlarda doğrula.
