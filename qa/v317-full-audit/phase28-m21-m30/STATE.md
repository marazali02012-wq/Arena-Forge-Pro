# M21–M30 görsel denetim | QA, kabul bekliyor

Resmî sıra: experiment/v310-m01-kilicli dalındaki replica/59-MINYON-ANIMASYON-LISTESI.md. Sonraki doğal test tabanı bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9. 79f, ece3, f37c ve diğer adayların sonuçları bu HTML'nin doğal maç sonucu değildir. Aşağıdaki 10 birimden hiçbiri 740/800 × iki takım × üç koridor ve bütün hareketler şartıyla onaylanmadı.

| Birim | Kanıt ve açık iş |
| --- | --- |
| M21 Altın Muhafız | Önceki kontrollü alıcı kaybı düzeltmesi ayrı adayda; bb564 Sefer101 stok rakip destesinde var. Tam savaşta hedefe bağlı gerçek koruma, alıcı kaybı ve hareketler açık. |
| M22 Ayaz Kalkanlısı | 05f1b23 eski kontrollü Canvas: 16 çift, 1.056 motor adımı, sekiz yanlış çizim→0. Sahip referansı doğrulanmış 3a0e kaynak atasında mevcut. Doğal kırılma/kısmi emilim/komşu ve süre dolumu matrisi açık; eski yama yeniden uygulanmadı. |
| M23 Kehribar Şövalye | A04 eski ece3/800 rakip orta koridor normal temas ve hasar çizimi görüldü; bu maçta koruma/karşı darbe tetiklenmedi. Önce güvenli aynı şeritte alıcı ve saldıran yaklaşımı, sonra gerçek yönlendirme ve karşı temas ölçülmeli. f37c kontrollü yürüyüş, özel kabul değildir. |
| M24 Kutup Kırıcısı | 30be73a eski kontrollü Canvas: 72 çift, 408 yanlış sabitleme→0. Dünya çapa koşulu doğrulanmış 3a0e atasında var. Güncel tam maçta hareketli komşu ve çatlak/hasar aynı zaman kaydı açık. |
| M25 Ocak Dövücüsü | Özel harekette 25→29 geçişi eski arşiv ve kaynakta da var. Doğal gerçek temas karesi olmadan yeni regresyon veya çizim onarımı sayılmadı. |
| M26 Taş Devi | Eski kaynakta temas, elin en alçak pozundan önce. Poz yeniden eşlemesi yere temas rasterini kanıtlamadı; doğal el ve zemin karesi açık. |
| M27 Kristal Golem | Kaynakta süre bitişi ve gerçek kırılma aynı kapanış karesini kullanıyor; patlama/hasar ayrı. Ayrı iki doğal savaş karesi ve okunurluk açık. |
| M28 Lav Golemi | 77ec7c3 eski Canvas: 12 çift, 996 mekanik adım, hayalet havuz boyaları 488→0, 244 geçerli kaldı. Cast/havuz eşleme işareti 3a0e atasında mevcut; kapağı zorlamadan doğal havuz/doğru hedef adımları açık. |
| M29 Kök Titanı | Eski kaynak denemesinde ölen hedef sonrası ikinci görünümde eski efekt kalabiliyordu; canlı veya iki gerçek istemci onayı değil. Yeni atlasın 740/800 sıcak rasteri bu sonucu doğrulamaz. |
| M30 Ateş Elementali | Eski ece3 Sefer23 740 rakip orta: gerçek özel hasar 15/13, kare 14, yanma ve ölüm/mezar; normal ham PNG ve hasar alma pozu açık. bb564 Sefer101 stok rakip destesinde, Sefer103 koşusunda 42,77 sn'de çıkıp 44,415 sn'deki sonuçtan önce özel harekete yetişmedi. |

## M30 / A06: ilerleyen alev çizimi

Kök neden: 3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c kaynağında gerçek özel hareket ileri hedefli alev olayı üretiyor, ancak v2.97 çizim temizliği o özel çiziciyi boş işleve çeviriyor. A07 buz istisnası bunu açmıyor. Doğrulanmış A10–A12 arşiv eklemeleri ve dokuz değişiklik reçetesi kaynak bağlantısını destekliyor; bu tur bb564 HTML'si tekrar kurulmadığından tam çıktı SHA iddiası yok.

Yerel, tersine çevrilebilir örnek sadece M30'un mevcut alev çizicisine izin veriyor; başka temizleme ve mekaniklere dokunmuyor. Kaynaktan alınmış gerçek olay/çizim/temizlik bloklarıyla Node VM: 24 karşılaştırma (740/800×iki yön×üç koridor×normal/hafif), stock 0→istisna 144 ileri konum örneği; hasar/yanma/itme sahte test alıcısında eş, başka karta yanlış efekt yok, mevcut istisnalar korunuyor. Bu kaynak testi; Canvas pikseli, doğal savaş veya nihai görsel onay değil. Önceden reddedilen zayıf alev görseli RED olarak kalır. Herhangi bir oyun dosyası bu dalla değiştirilmedi.

Sonraki kapı: tek oturumda exact bb564 ileri/geri SHA ve önce/sonra çizim ölçüsü, alevin gerçek isabetle okunurluğu ve tekrarsızlığı; aynı hakiki hasar/yanma/itme zamanı; sonra Sefer101 stok rakiple doğal sonuç ve kareler. Körlemesine eski efekti devreye alma. Başarısızsa istisnayı kaldır.

## M30 doğal stok / yerel izole istisna — ilerleme görüldü, görsel kabul açık

- Stok SHA bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9. 740×360 yerel Sefer 101: 57,781 sn doğal zafer, 14 oyuncu / 7 BOT, üst koridor A06 UID22; 38,9817 sn 8+6 ve 48,0147 sn 17 hasar, doğru kare 14, son vuruşta gerçek yanma. İki hareketin beşer çağrısı: 0/10 görünür ilerleyen çizim, aynı çağrı öncesi/sonrası 0 değişen RGB piksel. Gövde ateşi ayrı.
- İzole görsel veriş SHA abd9eb6d7a26c620d6073cce0ecf8577498ee50b48a5fe18a88d93fafb5d51f1, ters yama stoka bayt eş. Aynı çözünürlük ve stok Sefer 101, bağımsız BOT koşusu: 52,890 sn doğal zafer, 14/7, alt koridor UID19; iki gerçek kare 14 vuruşu 15/17, gerçek yanma. 10/10 görünür örnek ve ilerleyen merkez: 643,02→576,04 / 347,34→283,03 CSS px. İki koşuda hata yok.
- Görsel reddi açık: hareket okunuyor fakat portal önündeki açık renkli dikey perde hedef/gövde siluetini örtebiliyor. İkinci gerçek hasarın yazısı görünüyor, hedefteki ayrı darbe izi ve zaman uyumu görsel olarak kanıtlanmadı. Farklı koridor/aktör/başlangıç koşulu aynı maç regresyonu değildir. Yerel 1→101 aşama seçimi açıkça bildirildi; seed, el, HP, güç, süre veya sonuç değiştirilmedi.
- 12.304.022 baytlık özel kanıt paketi doğrulandı: SHA256 32e3470a0cdfc8902a3a76ebc06c1213c205e496ff13b7fe024e04188b2edf2b, CRC 11/11. Bu commit yalnız QA kaydı; oyun, atlas, diğer dallar ve canlıya dokunulmadı. Sonraki adım birleştirmek değil, daha ince yer/alev silueti ve gerçek temasla ilişkilendirilmiş okunur iz için eşli görüntü denetimi.

## M30 V2: düşük zemin alevi ve gerçek temas izi (TEST BEKLİYOR)

- Taban HTML: `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`. Ayrı, gözlemcisiz V2 HTML: `04e20277eb2e6f196c80c1ecf958479ab07e1bf309362f7fbeedcc3c228c72cb`. Beş değişiklik tersine çevrildiğinde taban bayt bayt geri geldi. Eski yüksek soluk perde açılmadı. Gerçek hasar, aktif kalkan tüketimi veya yeni/uzatılmış kendi yanması olmayan hedef için V2 temas izi planlamıyor.
- 216 kontrollü kaynak/VM çifti: 960 ilerleme örneği, 120 olumlu ve 96 olumsuz temas durumu; hasar/yanma/itme çağrıları stokla eş. Bu ölçümler doğal görsel kabul değildir.
- 740×360, yalnız yerel başlangıç seviyesini seçen gerçek Sefer 101 akışı: 61,974 sn mağlubiyet, 15 gerçek oyuncu kartı, 8 bot kartı. JS, çizim, oyun adımı ve gözlemci hatası yok. Ateş Elementali seviyenin bot destesinde olmasına rağmen seçilmedi; 0 çıkış, 0 özel, 0 temas ve 0 efekt gözlemi. Görsel onay veya yamanın reddi olarak sayılmadı. Birleştirilmedi.
- Yerel kalıcı olmayan QA paketi: 212.320 bayt, ZIP içindeki dört dosya sağlam, SHA-256 `f6bc1387ddf406353a40e360396f5e5d4b9e47cc66689fae6eceb8cc59b48c16`. Özel dosyalar depoya eklenmedi.
- Sonraki adım: Açıkça yerel ve hazırlık verisi ayrılmış koşulda kartı stok arayüzden alıp oynatma veya A06'nın erken kullanıldığı doğrulanabilir başka bir rota. Gerçek hasar, yol ve hedef boyaması ayrı gözlenmeden, ham görüntüleri görmeden ve komşu koridora taşma kontrol edilmeden birleştirme yok.

### 740×360 Sefer 23 doğal kanıtı: çizim çalışıyor, görsel kabul bekliyor

- Aynı V2 HTML `04e20277eb2e6f196c80c1ecf958479ab07e1bf309362f7fbeedcc3c228c72cb`. Yalnızca taze yerel misafirde Sefer 23 başlangıç seçimi; stok menü, deste ve yerel BOT. Mağaza, gerçek hesap, RNG, birim, saat ve sonuç düzenlenmedi. 65,172 sn doğal mağlubiyet ve sonuç ekranı, 17 oyuncu ve 10 BOT kartı; JS, çizim ve adım hatası yok.
- Rakip Ateş Elementali UID 27, alt koridorda 2 gerçek özel saldırı yaptı. Üç hedefin (29, 30 ve 39) her birinde 16 gerçek can kaybı, vuruş karesi ve hedef konumunda ayrı piksel izi. İki özelde 5/5 ileri yol boyaması; zemin örnekleri 163–332, gerçek hedeflerinki 379/424/333 değişen arka tampon pikseli. Ölçülen bölgelerde komşu koridor veya zeminin 32 CSS piksel üstüne taşma yok.
- Ham tam görüntü ve kırpım gözle denetlendi: alçak turuncu alev mavi portal yakınında seçiliyor, eski açık renkli dik perde yok. Fakat hedefe özgü kısa işaret, kalabalıkta ve portal kenarında mevcut turuncu gövde/alev ile mor efektlerin içinde tek başına güvenle ayırt edilmiyor. Teknik çizim tanığı, tam görsel kabul değil. 800×360, diğer koridorlar, oyuncu tarafı ve fiziksel Android açık. Eski doğal koşuyla aynı kurulum olmadığı için mekanik eşitlik bu maçtan çıkarılmadı. Birleştirme yok.
- Özel QA arşivi 10.499.094 bayt, 12 dosya ZIP bütünlük denetimi geçti; SHA-256 `0160823e10eae057b3f565e81d1670520c32759019a5e9471a429316b3c876ac`. Özel görüntüler depoya eklenmedi.
