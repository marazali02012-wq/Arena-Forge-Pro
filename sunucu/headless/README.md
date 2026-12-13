# Tarayıcısız hakem denemesi · 13 Aralık 2026

**Durum: fizibilite denemesi. Canlıya bağlı değil. Eşdeğerlik kanıtlanmadı.**

Amaç: Render Free 512 MiB içinde, Chromium olmadan aynı savaş kodunu çalıştırmak (R1 §2 COMBAT-LAB, R1.2 §12.7).
Yöntem: İstemcinin satır içi betikleri Node `vm` içinde, görselsiz DOM/canvas taklidiyle çalışır.
Görseller lean327.cjs gibi 1 piksellik gif olur. `kolosus/native.js`, build-p0.cjs ile aynı çapaya eklenir.
Savaş kodu değiştirilmedi.

## Dosyalar
- `dom-stub.cjs`: görselsiz tarayıcı yüzeyi, ağ kapalı.
- `vm-referee.cjs`: betikleri çıkarır, native.js'i ekler, tohumlu Math.random kurar.
- `probe-vm.cjs`: qa/free327/probe.cjs ile aynı dört koltuk komut düzeni.

## Ölçüm (yalnız eski dal yapısı)
Girdi: astra/327 dalındaki eski `app/src/main/assets/www/index.html` (68.596.006 B, sha256 8edc9f61…).
Bu, 35ebb6a9 hakemi **değildir**. 327 hakem dosyası bu ortamda yok.
Eski yapıda `af36FillAllyHand` yok. Deneme için boş işlevle taklit edildi, bu yüzden 2-4. koltuklar az oynar.

| Koşu | Sonuç | Süre | RSS |
|---|---|---:|---:|
| tohum 4321, sim saati, 2 kez | aynı özet 08bc8f9b… | ~0,45 s | ~300 MiB |
| tohum 777, sim saati | özet 7521289c… | ~0,26 s | ~280 MiB |

## Kök neden: saat bağımlılığı
Aynı tohum ve aynı komutlarla duvar saati farklı ilerletildiğinde sonuç değişti (tohum 4321: kabul edilen hamle 15 → 25).
Sebep `af222Ok`: ses ve efekt kısıtlayıcısı `performance.now()` okur ve geçerse ortak `Math.random()` akışından sayı tüketir.
Böylece makine hızı tohumlu rastgele sırayı kaydırır.
Bu, free327 kanıtlarındaki tam/küçültülmüş/headless shell özet farkıyla uyumludur (aynı dosya, farklı tarayıcı: 9/11/10/10 ve 17/20/18/18 hamle).
Bu bir açıklama adayıdır, Chromium'da yeniden ölçülmedi.
Etki: PostgreSQL yeniden oynatma, yeni süreçte saat farklı akarsa son özeti tutturamayabilir.
Önerilen hakem içi düzeltme (canlıya uygulanmadı): hakemde saati adım zamanına bağlamak (`performance.now = () => last`).
Bu, oyun kuralını değil hakemin saat kaynağını değiştirir. Canlı sonuçları etkileyeceği için onay gerekir.

## Açık
- 327 hakem dosyasıyla aynı koşu ve Chromium ile adım adım özet karşılaştırması (Chromium indirilemedi).
- 1v1 (afpDuel) yolu.
- Render cgroup altında gerçek bellek ölçümü.

## Geri dönüş
Klasör bağımsız. Hiçbir sunucu dosyası bunu çağırmıyor. Silmek yeterli.
