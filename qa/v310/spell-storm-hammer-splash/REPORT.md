# V310 · Fırtına Tokmağı (va_bolt)

Deney dalı `experiment/v310-simple-fx-cleanup`; taban `18a3fa77d69091339678084499f65aa74101ecc8`. Ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91` aynen kaldı.

## Görsel sorun ve karar

Sv7'de eski çekiç animasyonu en güçlü düşmanın üstüne doğru iniyor. Yanındaki iki düşman da gerçek hasar alıyor, ama yakın çekimde yan isabeti ayıran şey çoğunlukla hasar sayısı. Sersemleme yalnız ana hedefe ait. Büyük ortak ışık halkası herkesi sersemlemiş gibi gösterebilir; yeni bir çekici her hedefe çizmek de mekanik hakkında yanlış bilgi verir. Seçilen yöntem: gerçek yan isabetlerde, yerde kısa bir elektrik sıçraması ve bakır kıvılcım. Ana çekicin ışığı, hazırlığı ve sersemleme yıldızları değiştirilmedi. [Riot VFX okunurluk referansı](https://www.riotgames.com/en/artedu/visual-effects) ve [Heroic oyun referansı](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/); harici sanat/kod kopyalanmadı.

Blender Cycles ile üretilmiş sekiz şeffaf 96×80 kare; bir 10.896 baytlık WebP atlas. Her yeni çizim bir Canvas atlas çağrısı, en fazla sekiz yan etki/cast. Motorun gerçek hasar fonksiyonu pozitif sonuç verirse, Sv7 yarıçapındaki ana hedef dışı konum cast'e özel WeakMap'e yazılır; 0,48 sn görünür. Bir kalkan tamamen emerse veya bağışıklık hasarı sıfırlarsa yan kıvılcım yok. Son vuruşta gerçekleşen hasar kaydedilir; görsel düşen birime taşınmaz, vurulan zeminde kalır. Aynı döngü ve aynı hasar çağrısı; yeni hasar, yeni sersemleme veya başka oyun kuralı yok. Hasarın geometrisi o an çözülen ana hedefi izler, kamera yeni çizimde değiştirilmez.

## Tekrar ve geri dönüş

`blender -b -t 4 -P render.py -- frames && python atlas.py` özgün atlası üretir. `sh run.sh ORIGINAL_INDEX` exact giriş SHA, Chromium `B`, Playwright `NODE_PATH`, Pillow ve FFmpeg ister. Gerçek çevrimdışı motor ve 40 ms tick; kontrollü savaş, tam maç/online/Android cihaz testi değildir. `scope.py` yalnız üç görsel eklemeyi çıkarıp tam byte eşliğini kontrol eder. Eski sürüme dönüş için zincirden yalnız bu son adımı çıkar. Bozuk atlas eski görselleri bırakır. FBX animasyonları veya karakterler değiştirilmedi; M03–M59 yürüyüş/darbe, fiziksel Android, ana dal, canlı ve Play kapsam dışı.

İlk denemede boş koridor vakasında test sürücüsü, motorun reddettiği kullanım için oluşturulmayan olayı okumaya çalıştı ([kayıt](HARNESS-EMPTY-INITIAL.log)). Yalnız test sürücüsü düzeltildi: boş koridorda motorun kullanım isteğini reddettiğini ve çizim/hasar olmadığını bekliyor. Geçen senaryoların tam izi saklanarak kalanlar yeniden çalıştırıldı.

## Sonuç

- [Normal grafik, 740×360](NORMAL.webp) ve [düşük grafik, 800×360](LOW.webp): gerçek görüntüde hazırlık, çekiç darbesi, hayati yazılar ve sönme kronolojisi karşılaştırıldı.
- [56 eşli senaryo](COMPARE.json), 3.696 motor adımı ve 1.806 Canvas karesi. 810 eski darbe atlası çizimi aynı, 650 yeni yan çizim. İki taraf/üç koridor, Sv1/4/7, boş koridor, hedefin koridor değiştirmesi/ölmesi, hareketli hedef, bağışıklık, tam emilim, öldürücü yan vuruş, önceden sersemlemiş yan birim. Seçim, HP, emilim, durum zamanları, pozisyonlar, portal ve temel animasyon izleri eş.
- Sv7 kanıtında ana ve iki yan hedef 59'ar HP kaybetti, yalnız ana hedefe yeni sersemleme yazıldı. Koridor değiştiren/ölen ana hedef durumunda etkin yeni merkezin çevresi vuruldu. Boş koridorda hasar/çizim yok; tam emilim veya bağışıklıkta hasarsız birimde yeni yan kıvılcım yok.
- 111 gömülü JS sözdizimi başarılı. [RED](RED.log) hasar makbuzu kaldırılınca beklenen doğrulamayı geçmedi; [bozuk atlas](BROKEN.log) eski çizimlerle çalıştı. Kaynak kapsamı geri alınca exact taban baytları geldi.
- Aday HTML SHA-256 `27ba100f54c08f46d884afcdb5a8824219b56567bb6f038e5e76582bf1b3a148`; atlas SHA-256 `2ec648724678069fa1773fdc8d8a2262c6b5fac91e9dfa0aabea93ad16cb0306`. Canlı dağıtım yok.
