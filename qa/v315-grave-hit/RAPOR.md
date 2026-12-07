# V315 sonrası: mezar taşı ve darbe animasyonu
Temel: Play V315 aday dalı, 27d6101f044d1299ed083d15697c824df504766b, AAB içindeki HTML SHA256 109c5cd7d338494d105b4822da9a573886b606b9e163f1967a9a417a948c5fd2. Bu deneyin oyun HTML SHA256 bfaeab199720093951932e12c0770b1511f1f6cc5a1a436e05fede4dc679d1ed.

## Kök neden ve çözüm
- Mezar taşı zaten oluşturuluyordu; V315, taşı canlı birimlerden ve parlak savaş katmanlarından önce çiziyordu. Aynı noktada rakip veya parlama taşı örtüyordu. Zemin konumu ve mevcut minyona özgü taş kimliği değişmeden, taş sahadaki birim ve efekt çizimlerinden sonra, HUD'dan önce çizilir. Süre 1,65 → 2,45 sn; sayaç bir kez azalır. Mevcut sayı sınırı korunur.
- Olağan minyonun kemik pozu için tepki zarfı .36 → .18, 148 → 100 ms. Hareketli ve saldıran atlas minyonun yürüyüşü/saldırısı kesilmez; boşta darbe tepkisi 150 → 90 ms, ilk iki atlas karesi. Boss ve komutanın tepkisi ve gerçek sersemletme korunur. Hasar, itme, HP, savaş kuralları ve ölüm ödülü değişmez.

## Gerçek motor kanıtı
Chromium 141 headless, kontrollü gerçek hasar işlevi, tick ve canvas; 740/800, üç koridor, iki takım. 5/5 aynı hasar, HP ve konum, aynı ölüm noktası/kimliği, her ölüm için tek taş, ceset yok; 5/5 iyileşen görünür piksel farkı, tek süre sayımı ve doğal kaybolma. Üç kemik ve iki atlas ölçümü. Ekteki karşılaştırmada her varyant için ölüm anı ve ~360 ms sonrası kullanıldı. Fiziksel C55, canlı maç ve eski Android WebView bu deneyde doğrulanmadı. Yeni sürüm kodu veya AAB oluşturulmadı; V315 Alpha, ana dal ve sunucu değişmedi. Geri dönüş: bu deney yamasını uygulamamak, V315 aynı kalır. Sırada dokuz mod regresyonu ve Android görsel doğrulama.
