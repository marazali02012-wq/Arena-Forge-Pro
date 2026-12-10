# G12 V2: panelin tam kutusundan kaçınma

Taban exact V320 SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; V2 `3d990338d579ce44688604d3ffacb7d234602b76eb988e58f1fa5007b9822aeb`. G12 ilk adayı `95a75541…` gerçek HUD kesişiminde RED; [açıklama](../G12-BROWSER.md).

V2, artan yazı tabanı nedeniyle kontrolü atlamaz: ölçülmüş DOM kapsüllerinin gerçek sınırları, başlığın tam kutusuyla karşılaştırılır. Olağan slotlar değişmedikçe aynen seçilir; mevcut kapsül varsa, sınırlandırılmış alt slot yalnız gerçek çakışmayı önlemek için değerlendirilebilir. Arena kuralı, özel hareket, maça giriş, HP, ekonomi, ağ ve sürüm meta verisi değişmedi. Ters byte dönüşü ve exact SHA kontrolü var.

| Test | V320 | V2 |
|---|---:|---:|
| 740×360 geniş merkez panel, gerçek 10 birimli Canvas/DOM fixture | 41 kesişim | 0 kesişim |
| 800×360 aynı fixture | 41 kesişim | 0 kesişim |
| 8 nötr kontrol, 284 yerleşim | 0 kesişim | 0 kesişim; aynı koordinatlar |
| Başlık atlama | 0 | 0 |

İlk çakışan kutu panel 0–115, taban 70,2–86,2, ilk aday 106,2–122,2, V2 119–135. İki renderer iddiası yok: Canvas gerçek yerel Chromium, testte üst etkinlik paneli mevcut DOM düğümünü genişleten kontrollü zorlama. 640 eşli adımda HP, X, faz, zaman, isabet, portal ve oyun RNG eşit; normal maç, fiziksel Android veya G02 çözümü değildir. Gerçek maçta ilk vakanın oluşma sıklığı ve geniş panel yokken farklı UI/zoom ayrı kalır.

Yeniden üretim: `g12-full-rect.py` exact V320 HTML üzerine. `CHROMIUM=... python g12-verify.py ADAY OUT` sekiz komşu kontrolü; `g12-stress.py` gerçek DOM panelini genişleterek iki zorlanan vaka. `g12-full-hud.py` aynı 16. tickte tam HUD ekranı alır. `compare-v2.py` varsayılan dizin yapısında taban ile V2 mekanik izi, gerçek kutu ve başlık atlama denetimini yapar. [Makine özeti](V2-RESULT.json). Tek yama atlanarak exact V320 saklanır. Birleştirme ayrı QA kapısı: G01+V2 ortak aday, geniş ve doğal kalabalık, WebGL, cihaz; ana/Play/canlı yok.
