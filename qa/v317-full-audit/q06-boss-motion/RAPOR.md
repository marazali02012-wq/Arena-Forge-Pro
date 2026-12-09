# Arena Forge Pro V317 — Bağımsız boss denetimi

- Oyun: `road-claim-rewards/candidate.html`, SHA-256 `920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c`. Oyun dosyası değiştirilmedi.
- Yerel Chromium/Canvas, GPU ve dış ağ kapalı. 740×360 ve 800×360 yatay. Test gerçek mod açılışlarını kullanıyor; senaryo saat/son dalga, dayanıklı minyon ve son vuruş gücünü hazırlıyor. Hareketi, normal/özel darbeyi ve son vuruş hasarını oyun motoru işliyor. Baştan sona doğal bir maç veya cihaz FPS testi değil.
- Tek spawn, ek kopya olmaması, sahnede çizim, yatay ilerleme, gerçek HP kaybı, ölüm ve maç sonucu denetlendi. Normal darbenin kayıtlı hedef mesafesi kendi menzil sınırında kaldı. Üç boss olmayan modda beklenen boss yokluğu ayrıca kontrol edildi.

| Mod | Kontrollü aşama | Normal hasar/vuruş | İzlenen özel hasar | Boss yenilince |
|---|---|---:|---|---|
| Kolosus Uyanışı | Solo 1 | 18 | Yere vurma: 21 | Tek zafer |
| Yankı İstilası | Son dalga | 24 | Yankı boss darbesi: 18 | Tek zafer |
| Kule | Kat 5 | 16 | Yere vurma: 19 | Maç devam |
| Macera | Aşama 10 | 16 | Yere vurma: 19 | Tek zafer |
| Gökyüzü | Kat 5 | 16 | Şimşek: 12 | Maç devam |
| Karanlık Geçit | Aşama 1 | 15 | Ateş: 16 | Maç devam |
| Arena, Bayrak, Gizli Bölge | Başlangıç ve ilgili geç zaman | — | — | Boss beklenmiyor ve çıkmadı |

Sonuç: 18/18 beklenen kontrollü mod/aşama davranışı; 12/12 boss sahnesinde gerçek HP alan normal ve özel darbe, boss ölümü ve beklenen sonuç davranışı. Bir boss/aşama örneği/mode; diğer varyantlar, Boss Raid ve 2v2 Kolosus kapsam dışı. Gerçek Android veya çevrimiçi dört oyuncu doğrulanmadı.

## Görsel denetim

`motion-strip.webp` ilk koşunun 6×3 sahne kesiti. Son koşunun yürüyüş/darbe/özel/ölüm kareleri ve ham kayıtları `final/` altında. Kolosus'ta 8 ayrı yürüyüş karesi kaydı; diğer 5 boss hareket animasyonu ağırlığı 1'e ulaştı. Tek kareler ayak kaymasının yokluğunu ispatlamaz.

**Gözlenen açık:** Kule/Macera devinde, Gökyüzü ejderhasında ve Karanlık Geçit bossunda küçük minyon normal/özel vuruş sırasında gövdeyle birleşiyor. Bu karşılaşmalarda merkezler arası mesafe ≈.064–.066, Kolosus'ta ≈.153 ve Yankı'da ≈.115. Dengeyi değiştirmeden temas noktasını, çizim sırasını ve tam örtülmede minyonun okunurluğunu ayrı bir adayda sınamak gerekiyor. Mevcut davranışı doğrulamak, görsel sorunun giderildiği anlamına gelmez.

## Q06 gerçek hasar görseli regresyonu
Ayrı `q06-hit-truth/candidate.html` (SHA-256 `3d472ad5f2fcf6955e0eef09347b9f94d68bca3ab125042bd89613db85115b28`) aynı iki çözünürlükte yeniden koşuldu. `compare.py` 18 senaryodaki alanların tamamının tabanla eşit kaldığını ve 12 boss senaryosunda hasar/ölüm/sonuç beklentilerinin geçtiğini doğruladı; JS hatası 0. Ham kayıt ve kareler `hit-truth/`.

Depo kanıtı: [dört temas karesi](BOSS-TEMAS.webp) ve [aynı kalan 18 testin ölçümü](BOSS-SONUC.json). Kesit, tüm boss veya tüm görsel anların kabulü değildir. Yeniden üretimde `audit.cjs` işindeki açık test bağımlılığı için Playwright ve Chromium gerekir.
