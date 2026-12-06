# Arena Forge Pro V310 · Valen / Fırtına Tokmağı

Yalnız kahraman büyü efekti. Exact taban, Kor Yemini + Rüzgâr Siperi deney dalı `eb08ba3243219c404a6f5f46d785ad686446668a` ve HTML SHA256 `4617d4ffd5d14f298a624398e1fc80ded34cb46208cd88c59986b213035c8456`. Ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91` değişmedi. Eski atlas denemesi alınmadı.

## Görsel karar

Eski büyü atışında hedefe doğru küçük bir parıltı gidiyor; eski isabetin kendi parlak resmi ve sersemleme seçik. Yeni, daha iri bir tokmağın gerçek 3B inişi görseli güçlendiriyor. Tam ekran flaş ve büyük kalıcı alan yerine kenarları kırılmış soğuk çelik baş, bronz uçlar, aydınlık mavi damarlar, sargılı sap ve darbede kısa 3B elektrik kırıkları. Açılıştaki küçük ışığın yerine bu iniş çizilir; isabetin eski ana görseli ve sersemleme yıldızları aynen kalır. Oyun etiketleri ve can çubukları ön planda. Düşük grafikte daha az kırık kullanılır. [Riot VFX okunurluk referansı](https://www.riotgames.com/en/artedu/visual-effects) ve [Heroic tür referansı](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/); varlık, hazır görüntü, atlas, model veya kod kopyalanmadı.

- Tokmağın inişi mevcut gerçek hedefi izler; hedef koridor değiştirirse ya da ölürse en güçlü geçerli hedef ayrı çizimde yeniden okunur. Geçerli hedef kalmazsa darbe çizilmez. Vuruş anı gerçek motorun seçtiği konuma bağlanır.
- Hasar çağrısının gerçek pozitif sonucu yoksa o noktaya elektrik kırığı çizilmez. Yalnız Sv7'nin gerçek HP kaybettiren yan hasarında yandaki düşmanlara ayrı küçük kıvılcım; yeni sersemleme yan hedeflere verilmez. Can, itiş, süre ve hedeflenme yolu değiştirilmedi.
- Önceki iki büyüyle aynı ayrı şeffaf WebGL yüzeyi, en çok bir bileşim/kare. Bağlam kaybında ya da WebGL yoksa orijinal çizim yolu çalışır. Karakter/minyon gövde ve animasyonları, diğer efektler, canlı ve Play değişmez.

## Yeniden üretim

`sh run.sh ORIGINAL_INDEX` exact önceki deney HTML'si, Playwright `NODE_PATH`, Chromium `B`, Pillow ve FFmpeg ister. 40ms kontrollü gerçek motor; fiziksel Android, FPS, canlı veya tam maç testi değildir. `scope.py`, bu görsel eklemeleri tersine çevirip önceki exact HTML baytlarını doğrular. Geri dönüş: yalnız bu son yamayı atla veya WebGL yokken otomatik olarak mevcut çizimi kullan.

## Sonuç

- [60 eşli senaryo](COMPARE.json), 2.820 gerçek motor adımı, 1.892 ortak çizim ve 840 değişmeyen eski isabet görseli; 958 yeni bileşim. İki taraf, üç koridor, 740×360 / 800×360, Sv1/4/7, hareket, hedef değişimi veya ölümü, boş koridor, iptal, bağışıklık ve emilim ayrı. Can, hedef, konum, portal, soğuma ve sersemleme izleri aynıdır.
- Sv7 örneğinde ana ve iki yan hedef 59'ar HP kaybeder; yalnız ana hedef sersemler. Kalkanın tamamen emdiği veya bağışık yan düşmana yeni elektrik kırığı gelmez. Koridor değişiminde yeni gerçek karar izlenir; iptal edilen darbe isabet çizmez.
- [Normal](NORMAL.webp) ve [düşük grafik](LOW.webp) gerçek önce/sonra kareleri veya 3,8 saniyelik klip: tokmak inişte daha büyük ve kuvvetli; darbe ışığı kısa, can yazıları okunur. Tokmak 1.140 üçgen; elektrik örgüsü normalde 105, düşükte 56 üçgen. Fiziksel Android FPS ölçümü değildir.
- [WebGL yok](FALLBACK.log) ile eski görsel, [bağlam kaybı ve geri dönüş](LOSS.log) ve [önceki iki büyü aynı ortak yüzeyde](PREV-NEW.log) doğrulandı. [RED](RED.log) darbe makbuzu çıkarılınca beklenen doğrulamayı geçmedi. 111 JS sözdizimi denetimi ve kapsam geri dönüşü başarılı.
- Aday HTML SHA256 `eea36f6349148ee57b8d122b3a62c2a736fb5ec0f726ddd3d774faee0bd7004a`. Yalnız deney dalında. Teknik doğrulama kullanıcı görsel kabulü, fiziksel Android veya canlı test değildir.
