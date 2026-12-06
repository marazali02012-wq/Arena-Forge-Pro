# Arena Forge Pro V310 · Ruul / Kızıl Kuyruk

Yalnız kahraman büyüsünün görseli. Exact önceki deney dalı `ea5341ffc17984f303ea92677853d6ea3c59d9a0`, ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91`; ana ürün/canlı/Play ve karakterler değişmedi. Önceki reddedilen atlas denemesi bu çalışma için taban alınmadı.

## Görsel karar

Eski açılışta zaten iyi çalışan hedef alanı ve turuncu patlama vardı. İlk fikri (daha büyük düz alev) ve kalıcı parlak alanı ele: biri gerçek 3B değil, diğeri oyuncuya ek tehlike gösterir. Seçilen tasarım daha büyük, çevirdikçe değişen lav damarlı bazalt gövde, geriye uçuşan 3B alev şeritleri ve asıl zemine çarpınca eski patlamayla beraber çok kısa savrulan katı parçalar. İlk prova gövdesinin iri üçgen lekeleri daha dar, kırık lav damarlarına dönüştürüldü; yüzeyde anlık prosedürel tane ve ışık var. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) ve [Heroic](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) referansları; varlık kopyalanmadı.

- Yeni meteor yalnız `ru_lava` olayının kendi noktası/saatiyle hareket ediyor. Oyunun eski alan çizgisi aynı yarıçapla çizilir. Eski güçlü temas animasyonu, hasar sayısı, normal yanma ve portal hasarı korunur. Kısa kırıntı alanı bir hasar veya yanma alanı değildir.
- Ortak şeffaf WebGL yüzeyinde gerçek üçgen geometri; model, kuyruk ve parça grupları ayrı, HUD ve karakterler Canvas tabanında. Düşük ayar daha az üçgen ve düşük ek yüzey çözünürlüğü. Yeni 3B geçerli değilse eski uçuş/nişan/patlama yolu geri gelir.
- Sv1 taban 44, portal yarım çarpan; Sv4 kendi gerçek yanması 3 saniye; Sv7 yarıçap .12→.16. Hasar, zehir, stun veya yeni yol eklenmedi. Fiziksel düşük donanım, fiziksel Android ya da canlı maç FPS garantisi verilmez.

## Yeniden üretim

`sh run.sh IMAGE` exact önceki üç büyü aday HTML'si ile Chromium `B`, Playwright `NODE_PATH`, Pillow ve FFmpeg ister. Aynı gerçek 40ms motor adımlarıyla kontrollü sahne; tam maç değildir. `scope.py` yalnız bu görsel yamayı geri aldığında önceki HTML'yi bayt bayt doğrular. Bu son Kızıl Kuyruk yaması atlanabilir; diğer üç büyü aynen kalır.

İlk ışık geçişinde ana gövde fazla karanlık kalıyordu. Son sürümde taşın dış yüz normalleri düzeltildi ve ayrı ışık yönüyle okunur hâle getirildi. Önceki karanlık adayın görseli kullanılmadı; aşağıdaki sonuçlar yeni aydınlatmanın testleridir.

## Doğrulanan sonuç

- [60 eşli koşu](COMPARE.json), 7.200 gerçek motor adımı ve 2.966 ortak çizim. 820 eski patlama çizimi aynı; 886 nişan çizimi eş, 0 fark. 886 eski uçuş çiziminin yerini gerçek 3B iniş aldı; kısa iniş/çarpma ile 1.294 yeni bileşim. Hasar, can, portal, yanma kaydı ve diğer büyü çizim izi değişmedi. İki taraf, üç koridor, 740×360 ve 800×360, Sv1/4/7, boş nokta, komşu koridor, kalkan/bağışıklık/ölüm, iki portal ve iki meteor ayrı.
- Gerçek oyun [normal](NORMAL.webp) ve [düşük grafik](LOW.webp) hareket kareleri denetlendi; eski patlama ve nesnelerin okunurluğu korunmuş. Model/kuyruk normalde 360/612, düşükte 134/198 üçgen. Fiziksel Android veya FPS ölçümü değildir.
- [WebGL yok](FALLBACK.log): eski uçuş yolu ve mekanik, 0 yeni bileşim. [Bağlam kaybı/geri gelişi](LOSS.log) doğru. Fallback yakalama listesi kısa test sınırını aştığı için ilk 56 ortak adım eşleştirildi (95/95/56 ham); liste sınırlandı. [RED](RED.log) yeni çizimi kesince beklenen doğrulama durdu. [Fırtına Tokmağı](HAMMER-NEW.log) ve [Rüzgâr Siperi + Kor Yemini birlikte](PRIOR-NEW.log) regresyonu eş.
- 111 JS sözdizimi, scope geri dönüşü ve exact restore geçti. HTML SHA256 `04ad52080b870cb7ae7320c77c3f222fbcd6027a42d4be93964e7110dd9ce7cb`. Yalnız deney dalı; fiziksel cihaz, kullanıcı estetik onayı, tam maç ve canlı ayrı.
