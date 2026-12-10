# Mevcut compact HUD bildirimi — G12/G18 aynı kare ek kontrolü

Exact V320 stock 585578e4… ve dört değişiklik QA adayı 866ca6b6…; 740×360 ve 800×360 Chromium Canvas. Önceki [115 px yapay stres kanıtı](../same-frame/RAPOR.md) ayrı; burada zorlandırılmış CSS yok, oyunun gerçek `showNotice` çağrısı ve doğal compact stil. Kontrollü sahne/drag, baştan sona doğal maç değil.

- 64+64 eşli adımda HP/zaman/oyun RNG/enerji/konum/portal/yerleştirme sonuçları aynı. İki genişlikte de her aday 41 aynı kare Toprak Çıkışı + rehber; görünen DOM bildirim kutusuyla etiket ve ÜST/ORTA/ALT için kesişim sıfır.
- Gerçek CSS `battleProEvent` elementini bu dar yatay layout’ta gizliyor; gördük demiyoruz. Standart `battleProMode` 26/64 adımda görünür (yalnız 8/41 ortak çizim adımı), y48,39–60,39. Bu dar kontrollü senaryoda doğal bildirimle ÜST kapatması üretilemedi; diğer modlar/paneller, WebGL ve fiziksel cihaz açık.
- [Gerçek 740/800 ekranları](KIYAS.webp) ve test sonuçları bu klasörde. Ürün HTML veya canlı dalda değişiklik yok.
