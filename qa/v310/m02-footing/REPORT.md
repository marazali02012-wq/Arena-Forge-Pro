# Arena Forge Pro v310 · M02 Ağır Zırhlı · Ayak kayması

Taban: test dalı `1730bbf480031f738d5bd28e2d370609bfdc6049`, M01+M02 uygulanmış HTML SHA-256 `3489a2018374345812f6f96ab417c58a09105eda4a8ecc4b15b1798e421efc2f`. Yeni aday SHA-256 `5b855909d9dc058582a42d6f2bf6acf45244f41d9e77a488b4a5b8ec1b270894`.

## İki ayrı kök neden

1. Çelik Siper öncesi/sonrası eski poz ofseti bütün sprite'ı öne/aşağı kaydırıyordu; tankın simülasyon x'i sabitti. Yeni FBX iç pozuyla aynı anda sahte kök hareketi gereksizdi. Yalnız M02 FX sırasında, rig hazır ve duruma izin verildiğinde bu dış öteleme bastırılır; öne kapanış gövde/kol iskeletinden gelir. Canvas eski fallback'in davranışı korunur.
2. Normal yürüyüşün ilk adımında hareket ağırlığı yükselirken yere basan ayak da ağırlıkla yeniden konumlanıyordu. Yalnız M02 ve normal ileri yürüyüş için, kalkışta önceki ayak çıpasına göre geçici ofset oluşturulur ve her ayak yere basarken korunur, havadaki fazda bırakılır. Oyun konumu ve hızı değişmez. Sürekli yürüyüşte stok adım döngüsü devam eder.

Rakiplerin tasarlanmış Çelik Siper itişi, saldırı gecikmesi, hedef/hasar/kalkan kuralları değişmedi. Başka minyon, 2D çizim, HUD, giriş, ana/aktif dal, canlı ve Play kapsam dışı.

## Yerel ölçüm ve yeniden üretim

- 740×360, orta koridor, iki takım. 2 siper + 2 doğal yürüyüş koşulu, her sürümde 292 adım; hasar, HP, konum, siper ve efekt olayları aynı. Kamaşma ve geçişler dahil ayrı gerçek oyun kareleri kaydedildi.
- Siper sırasındaki yatay çizim çıpası kayması **6,40886 → 0 CSS px**. Dikey dış ofset yaklaşık **3,77 → 0 px**; iç diz/gövde hareketi devam eder.
- İlk adım, yerdeki ayak bileği çıpasının kareler arası en büyük yatay hareketi **5,73001 → 0,01192 CSS px** (sürekli adımda yaklaşık 0,005 px, değişmez). Ölçüm hareket yönünde, basma fazından basma fazına. Fiziksel ayakkabı kenarının ayrı piksel takibi değildir.
- Yeni aday üretmek için önce M01, sonra M02 yamasını doğrulanmış kaynak üstüne uygula. Ardından `python3 qa/v310/m02-footing/patch-m02-footing.py m02.html stepped.html`. Test: `node .../gait-test.cjs m02.html prev`, `node .../gait-test.cjs stepped.html stepped`, `python3 .../compare.py prev stepped`. Önceki M02 war testini ve `compare-combat.py` ile 11 savaş senaryosunu karşılaştır. Geri dönüş: bu son yama uygulanmamış M02 adayını kullan.
- Gerçek Android, tam maç, kalabalık yürüyüş ve diğer minyonların ayakları doğrulanmadı; toplu “kayma düzeldi” iddiası yok.

Ek regresyon: 8 savaş ve 3 olumsuz eşli koşu (ölüm, emilme ve kesilme); her sürüm 1.142 adım. Eski M02 ve ayak adayı arasında simülasyon çıktıları birebir. İki değiştirilmiş inline JS bloğu syntax PASS; 974 gömülü varlık aynı; +1323 bayt; ters yama byte eşit. 58 eşli gerçek kare ile önce/sonra hazırlanmış ve yürüyüş/Siper kareleri incelenmiştir. Görseldeki altın mevcut aura bazı karelerde ayak kenarını örter.
