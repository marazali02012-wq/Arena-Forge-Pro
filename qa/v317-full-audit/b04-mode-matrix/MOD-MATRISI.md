# V317 B04 · Dokuz mod yerel tam maç matrisi
- Ortak oyun tabanı: `35afa5ec12af83cc28e994d81d82bf4b6fb154d78982e16ea50b280528b77343`. Son aday `25614b8ae9d16553294659a0afe9825d57248872e567044d8608abcacdcfb327` yalnız Karanlık/Gizli üst savaş etiketi [patch](../b04-duel-mode-hud/RAPOR.md). Maç saati 1×, gerçek kart sürükleme. Sunucu ve fiziksel Android ayrı; bu üç boyutlu oyun/render cihaz testi değildir.

| Mod | Güncel B04 zincir kanıtı | Açık yerel sonuç |
|---|---|---|
| [Kolosus solo](../b04-solo-colossus/RAPOR.md) | 740/800 zafer, boss/ilk kademe, tek ödeme | Çekirdek defteri ve yeniden açılış |
| [Bayrak](../b04-flag-match/RAPOR.md) | 740/800 zafer, 740 mağlubiyet, 90 puan ve portal sıfırda devam | Yeniden açılış |
| [Yankı](../b04-echo-victory/RAPOR.md) | 800 zafer (test deste Sv20), 740 mağlubiyet, portal ve birlik aktarımı | İkinci genişlikte çapraz sonuç, kalıcılık |
| [Doruk](../b04-tower-match/RAPOR.md) | 740/800 zafer, kat 1→2 | Yeniden açılış |
| [Hikâye](../b04-campaign-match/RAPOR.md) | 740/800 zafer, aşama 1→2 | Yeniden açılış |
| [Gökyüzü](../b04-sky-match/RAPOR.md) | 740/800 zafer, ada 1→2 | Yeniden açılış |
| [Karanlık](../b04-dark-match/RAPOR.md) | 740/800 zafer; son etiket adayında 740 sonucu: mağlubiyet, −10 kupa, +375 kredi, zafer mührü yok | Yeniden açılış |
| [Gizli](../b04-secret-match/RAPOR.md) | 740/800 ilk etap zafer, son etiket adayında 740 tekrar zaferi | Haftalık final, yeniden açılış |
| [Arena](../b04-arena-match/RAPOR.md) | 740/800 zafer son etiket adayı (test kartları Sv20), 740/800 temel mağlubiyet | Gerçek eşleşme ve sunucu sonucu |

- [Son HUD SHA'sında Karanlık/Gizli iki doğal maçın sonuç ekranları](740-hud-regresyon.webp) ve [JSON](hud-regression.json). Karanlık mağlubiyette Geçit zaferi 0 kaldı; Gizli zaferde Gölge Yolu 1/3→2/3 ve tek ödeme. Ödül miktarı değiştirilmedi.
- Gerçek dört oyunculu Kolosus ayrı [sunucu engeli](../b04-kolosus-visibility/RAPOR.md). Tüm modlarda yeniden açılış, cihaz, canlı ve yayın kapıları tamamlanmadı; ana dal, canlı, Play veya AAB değişmedi.

- [Beş yeni doğal mağlubiyet](../b04-final-losses/RAPOR.md): Doruk, Hikâye, Gökyüzü, Gizli ve solo Kolosus. Önceki kanıtlarla dokuz modun hepsinde en az bir yerel doğal zafer ve mağlubiyet var. Bu kapı yerel maç kapsamıdır; yeniden açılış, ileri aşamalar, canlı sunucu ve fiziksel cihaz kapsamını genişletmez.
