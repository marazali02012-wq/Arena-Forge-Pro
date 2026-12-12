# M12 Mızrak Ustası · ikinci darbe · 740×360 kontrollü Chromium · RED

Taban `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`; izole tarif `2d3898ea0b658d6fb7cc7a74c0a59af239e2604b` ters dönüşü birebir doğrulandı; aday `3afc2a24c3fd1e7d865432a297f0a1089c83d34513a67456fe99afb99890e4c9`. Bu commit yalnız QA kaydıdır.

- Yerel gerçek Canvas/oyun döngüsü, kontrollü rakip taraf, orta koridor. İlk kurban 5→0 (10,68 s), M12 aynı kullanımda ikinci hedefe geçti 133→120 (10,84 s). İlk kurbanın eşzamanlı karşı vuruşu M12'yi 123→114 yaptı; tüm ham temaslar, portal, hedefler ve HP iki sürümde eş. Hata yok. R1 gözlemci kapsamı, R2 ayrı karşı vuruşu ikinci darbe sanan erken bitiş fixtürü; ikisi oyun kusuru diye sayılmadı.
- Görsel RED: +40 ms'de mızrak ucunun hesaplanan konumu (384,554;187,434) → (371,887;198,829), 17,04 CSS px. 1110×540 Canvas/740×360 viewport oranı 1,5. Gerçek görüntüde mızrak gövde ve bacağın üzerine dikleşiyor; +80 ms'de hesap tekrar eş olsa da görüntüde eğim devam ediyor. Bu ikinci farkın çizim kaynağı ayrıca açık.
- Aynı konumda 182×114 backing-Canvas bölgesinde +0/+40/+80 ms değişen piksel 241/1883/1891; kanal farkı 24'ü aşan 0/606/667. Görsel temas levhası gözle incelendi. Aday ortak sürüme alınmadı. 800, diğer taraf/koridorlar, gerçek bot maçı ve fiziksel test ayrıdır.
- Sahibiyle sınırlı kanıt arşivi boyut 8923403 bayt, SHA-256 `067d4ca58f6a72ebbafef4f0c5838f8c053c9a0da129b89eecc02ae0539f2ed5`. Sahne/kod/Git ana dal/canlı/Play değiştirilmedi.
