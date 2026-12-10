# A01 – kuyruk ve palet geçişi: Visual ajanına teknik ölçü devri

Bu ölçüm orijinal A01 dosyalarına yazmaz. İlk 96 ms gövde geçişi 76d554fc; gövde yüksekliği düzelmesi kuyruk, palet veya dört pati kabulü değildir. Veriler, ece79020… gerçek izinin normal t172 (walk hücre30) ve özel t62 (walk hücre16) kare seçimlerinden alınan korunan kaynak atlasların alfa ölçümüdür. Şeritler anatomik kemik koordinatı değildir. Son tasarım/kabul tek sahibi Visual.

- Üst arka bant x130–233, y0–143, alfa ≥128: normal başlangıç y84→75, 9 native/4.99 CSS px erken; özel y84→69, 15 native/8.32 CSS px erken.
- Arka mor alan normal %44.24→%66.53, özel %44.33→%74.04. 32 komşu yürüyüş adımında en çok 0.51 yüzde puan; girişte 22.29 ve 29.71 puan. Mor seçici R−G≥12, B−G≥10. Mor medyan L* 26.27→25.49 / 22.75. Bu, yeni renk filtresi önerisi değildir.
- Normal ve özel başına 48 mevcut poz varyantı (idle/attack/skill 8'er kare × 0/%14 üst dönüşüm) arasından hiçbirinde üç bant da eski forma ±2 native px yaklaşmadı. En yakın zaman dışı idle1 (en büyük fark 4 native px, arka mor yaklaşık %73.39) paleti kötüleştirir ve sahte duraklama ekler. Gölge, çift poz, filtre veya yeni sıkıştırmayla kalan kusuru saklamayın.

## Gerekli dış çizim girdisi – iki geçiş
- Aynı sol-bakan dört ayaklı A01, şeffaf 240×240 hücre (mantıksal 80), x120/y183 merkez-zemin. Mevcut fildişi kemik zırh, erguvan renk ve ışık yönü; yürüme 32 kare ve mezar/death değişmesin. Adım üstünden gerçek geçiş, çift silüet veya silah yok.
- Normal ve özel için ayrı geçiş: ilk 0–96 ms, 16 ms örnekli; gerçek saldırı/özel mekanik tetiklerine dokunma. İlk pozda arka bant y84±2 native ve yürüyüşün mor örtücülüğüne yakın; gerçek saldırı pozuna yumuşak dön. Kuyruk ve kalça baştan bağımsız hareket etmeli, mümkünse ayrı şeffaf katman/pivot ile X,Y izi.
- Normal hücre30: uzak ön [54.60,181] zeminde, yakın ön [104.749,178.556] salınımda, yakın arka [188.714,175.573] salınımda. Özel hücre16: uzak ön [33.60,181], yakın ön [128.60,181], yakın arka [173.60,180] zeminde. Bunlar gözlenen fazlar; diğer fazlarda devamlı poz bulunsun.
- **Uzak arka pati 32/32 kaynak hücrede null, önceki 1.728 gerçek çizim ölçümünde kapalı.** Dördüncüyü gösteren referans veya ayrı uzak-arka bacak/pati katmanı ve konum işareti gerekir. İki takım yönü yalnız ayna, farklı kamera değil. Olmayan konumu tahmin etme.
- Kabul: normal ve özel gerçek 740/800, iki yön ve üç koridor; temas/salınım/örtülme ayrı, kuyruk ve ışık sürekliliği, gerçek hasar ve mezar aynı. İyi kalan 32 yürüyüşü tekrar çizme. Kaynak katman yoksa tam A01 ve dört-pati kabulü açık kalır.
