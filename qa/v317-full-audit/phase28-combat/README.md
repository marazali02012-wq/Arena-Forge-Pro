# Faz 28 savaş denetimi
Komut merkezi AGENTS/R1.2, aktif liste, Faz 28 devir ve önceki 122 dal envanteri esas alındı. Ortak taban commit `0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b`, HTML SHA-256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`. Bu dalda ürün HTML'i, özel varlık, ham görüntü/iz ve canlı değişiklik yok.

**G02 özgün 88/89 AÇIK.** Kayıt V319/V320, 800×360 rakip alt koridor, 50. indeks / 2,040 s / X=.5338400000000011. Karşılaştırılan aktörün UID'si, doğum/başlangıç sırası, seed ve ilk hasar zinciri yok. Eski kontrollü iki M01 senaryosunda aynı indeksin HP 1/1 ve X .533930 olduğu ayrı olaydır. Public eski Ruul 44→43 yanması (ilk iki normal 56→44) da farklı kaynak, farklı zaman ve geçerli pasiftir. Hiçbiri özgün 88/89 için kanıt değildir. Exact Faz 28'de çizim ordusu kopyasını sıralıyor; tek X sıralaması tick başında. Orta koridor yan seçiminde iki görsel phase okuması hâlâ var: dış koridordaki özgün vakaya bağlanmadı; menzil/çarpışma/hasar değişmedi.

**G08 kaynak testi:** Playwright değil. Gerçek exact cleanup ve mezar koşulunu, yalnız bellekte eski sınır koşuluna döndürülen RED kontrolüyle kıyasladım. 59 kart / 9.558 vaka: 1.416 beklenen müttefik sınır ölümünde mezar ve ölüm event'i geri geliyor; 8.142 iz eşit, ayrıca 180 muaf vaka ve 18 kuyruk sınırı kontrolü eş. Eksi ve sıfır HP, .98 / .99 / 1, iki takım, üç koridor, Arena/Yankı/Lonca; bağımlı hook'lar izole. Runtime doğal ölüm ve görüntü yerine geçmez. G05 G06 G07 G09 ankrajları exact stokta doğrulandı; statik kabul yalnız ankraj içindir.

## Tekrar
```sh
python source-gate.py "$PRIVATE_HTML"
node g08-stock-mutation.cjs "$PRIVATE_HTML"
```
Her ikisi de bilinmeyen HTML'i reddeder ve dosyaya yazmaz. G08 mutantı sadece bellekte oluşur, ters dönüş stokla birebir. Ortak kaynağın geri alınması gerekmez.

## G05–G07 patch-off kontrolleri
Özgün source-probe betikleri taban commit'in `qa/v317-full-audit/` dizinindedir. `python g05-g07-stocks.py "$PRIVATE_HTML" /path/to/qa/v317-full-audit` iki alternatif kaynak dosyası çıkarmadan kontrollü farkları tekrar kurar. Son stok geri dönüşü bayt eşit; bilinmeyen girdi reddedilir.

| Kontrol | Sonuç | Sınır |
|---|---|---|
| G05 A03 | 606 gerçek atlas seçicisi örneği, kazma/iniş ankrajında 282 beklenen düzeltme; 1.344 atlas çizim kontrolü, 240 seçim ve 240 yedek yol eşit. | Canvas komutları + atlas sınırları, doğal maça ait piksel değil. |
| G06 M03 | 720 kombinasyon, hazır parça koşulunda 4 doğru kol/yay dalı, 716 kontrol eşit. | İzole çizim kuyruğu, stub context; gerçek WebGL kaybı/cihaz değil. |
| G07 A01 | 9.216 kare, 4.608 HD yürüyüş ankrajı düzeltmesi, 4.608 fallback kare aynı. | Aynı sabit fixture; ayak yere basma veya doğal animasyon onayı değil. |

Kullanılan R1.2: G02 için DESYNC-FINGERPRINT ve META-TEST hazırlığı; özgün eylem kaydı eksikliğinden DELTA-DEBUG bloke. G05–G08 source mutation/REGRESSION-GATE kullanıldı; FRAME-AUDIT, doğal sınır olayları ve fiziksel cihaz ayrı. Yeni motor, harici araç veya hareket/denge değişikliği yok.

## Gerçek Chromium/Canvas koşusu, exact Faz 28
Kontrollü yoğun savaş: doğal maç değil; gerçek motor ve gerçek çizim, iki takım × üç koridor × 24 birim, kenar ve orta alanlarda, seed 4225, 40 ms adım. İki normal ekstra çizim, yalnız sentetik RED kontrolünde eski sıralamayı taklit eden çizim öncesi X sıralaması ve 800 tekrarı ayrı tutuldu.

- **G02 çizim sırası dar geçit:** 740 ve 800'de sıralanmamış başlangıç listesi çizimde değişmedi, eski sıra RED kontrolü yakalandı. 240 ekstra-çizim çifti ve 120 normal tekrar çifti eş; her 120 adımlık koşuda 152 hasar/ölüm/öldürme olayı izlendi. Eşlemede gerçek aktör kimliği, takım, koridor, HP, X, cooldown, phase, hedef, olay içeriği, savaş RNG ve portal HP karşılaştırıldı. Çizim/simülasyon sırası dar regresyonu geçer, **özgün 88/89 açık**; ağ, canlı veri, tam maç veya fiziksel cihaz kabulü değil.
- **G03 solo temas:** 800×360'da normal Kolosus başlatıcısı, gerçek kart sürükleme, gerçek motor ve taşa iki yönlü hasar. M01 → boss −12, boss → M01 −18. Aynı koridorda M01 boss'a hedefliyken menzil içi 52/52 yakalanan karede bitişik gövde çağrıları boss → M01. Görsel karede M01'in büyük gövdenin önündeki silüeti seçiliyor, tam görsel kabul değil. 0 JS/tick hatası. Süre 8,23 sn ve savaş sürüyordu; tam sonuç, 2v2, WebGL ve fiziksel Android açık.
- **G09 RED, stok korunuyor.** α ≥ .5 gerçek sayı draw'ları 740'da 744/744, 800'de 745/745; kayıtlı HUD/baş engeline taşma veya sayı kaybı bu örnekte yok. Aynı yazının ardışık karelerde taban hareketi çıkarıldıktan sonra >8 CSS px sıçraması: 740'da 17 (en çok 113,14), 800'de 27 (en çok 143,69). 740 adım 37→38: aynı −13 yazı sabit tabanda, (211,25;103) → (99,25;87). Önce yerleşen −13, aynı karede (208,06;103) noktasına geçtiği için eski konum artık uygun değil; tekrar yerleşme araması ızgarayı uzak tarıyor. 800'de −31 X=351,18→495,18 tek adım; doğrudan tetikleyicisi ayrıca saptanmadı. Gerçek başka doğal 740 A03 kaydında orta koridor başlığının sayı ve HP çubuğuyla anlık örtüşmesi ayrı açık: bu doğrudan çizilen başlık, yalnız üst koridorun kayıtlı dikdörtgenini ekleyen dala girmiyor. Eski V1/V2 kabul edilmedi; yeni ürün yaması yok.

```sh
# Playwright ve yerel Chromium gerekir; tarayıcıya yalnız loopback'ten HTML sunulur.
CHROMIUM=/path/to/chrome-headless-shell python run.py "$PRIVATE_HTML" output --steps 120 --natural-after 800
```
Motor eşitliği, geometri, aynı istikrarlı yazı kimliği ve gerçek raster ayrı kanıtlar. Probe yalnız bellekte eklenir; stok kaynak değişmez. Artefakt ekranları ve ham izler GitHub'a konulmaz. Yeniden üretim için aynı exact HTML gereklidir.
