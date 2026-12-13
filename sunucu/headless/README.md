# Tarayıcısız hakem · 13 Aralık 2026

**Durum: sunucu kodunda seçmeli. Varsayılan hâlâ Chromium. Canlı Render'a dağıtılmadı.**

Amaç: Render Free 512 MiB içinde, Chromium olmadan aynı savaş kodunu çalıştırmak (R1 §2 COMBAT-LAB, R1.2 §12.7).
Yöntem: 35ebb6a9 hakeminin satır içi betikleri Node `vm` içinde, görselsiz DOM/canvas taklidiyle çalışır.
Görseller lean327.cjs gibi 1 piksellik gif olur. Savaş kodu değiştirilmedi. 1v1 için `duel/referee.cjs` `compile` aynen kullanılır.

## Dosyalar
- `dom-stub.cjs`: görselsiz tarayıcı yüzeyi, ağ kapalı.
- `vm-referee.cjs`: betikleri çıkarır, tohumlu Math.random kurar, isteğe bağlı sim saati.
- `pack.cjs`: çevrimdışı derleme adımı. 121 MB hakemi (pin 35ebb6a9) ~4 MB `four`/`arena` betik paketine çevirir.
- `probe-vm.cjs`: qa/free327/probe.cjs ile aynı komut düzeni (`AFP_MODE=four|arena`).
- `browser.cjs`: Playwright biçiminde `launch/newPage/addInitScript/goto/evaluate`. `duel/host.cjs` ve `kolosus/host.cjs` değişmeden aynı çağrıları yapar.
- `vm-duel.test.cjs`: duel/referee.test.cjs ile aynı doğrulamalar, 4 mod, her mod iki kez aynı sonuç.
- `vm-pair.cjs`: duel/browser-pair.cjs'in VM karşılığı. rc1/client.cjs yamalı 327 istemcisi (94a8747f) iki Node VM'de gerçek `ws` ve zamanlayıcılarla çalışır. `AFP_CLIENT_ENGINE=vm` ile duel/integration.test.cjs bu yolu kullanır.

## Açma
`AFP_REFEREE_ENGINE=vm`, `AFP_DUEL_PACK=…/arena.engine.json`, `AFP_FOUR_PACK=…/four.engine.json`.
Değişken yoksa davranış eskisiyle aynı (Chromium + AFP_DUEL_HTML/AFP_FOUR_HTML). stage-server bu klasörün yalnız çalışma kodunu kopyalar.

**Paketler özel kaynaktan türetilir. `*.engine.json` herkese açık depoya konmaz (.gitignore).**

## Ölçüm (yerel, Node 22, tek süreç, `AFP_CLOCK=sim`)
Girdi: Arena-Forge-Pro2 `claude/gifted-franklin-reqx21` be7f31ef teslimi. `referee.html` 35ebb6a9 ve `index.html` 94a8747f, RC1-MANIFEST (fdedc185) ile eşleşti.

| Mod | Tohum | Kabul edilen hamle | Karar | Özet | Tepe RSS |
|---|---|---|---|---|---:|
| 2v2 four | 4321 (2 kez) | 9/11/10/10 | B | 9bbe75bb… aynı | 172 MiB |
| 2v2 four | 777 | 7/6/5/7 | A | e0299d04… | 149 MiB |
| 2v2 four | 9001 | 7/6/5/6 | B | f065dbbe… | 147 MiB |
| 1v1 arena | 4321 (2 kez) | 11/12 | koltuk 2 | a35976b3… aynı | 176 MiB |
| 1v1 arena | 777 | 12/13 | koltuk 1 | 410ab148… | 174 MiB |
| 1v1 arena | 9001 | 16/16 | koltuk 1 | a1638cf0… | 177 MiB |

Tepe RSS = /proc VmHWM, Node dahil. Maç 0,2–0,4 sn sürer. Paket yerine 121 MB HTML doğrudan yüklenirse tepe 446–558 MiB olur; bu yüzden Render'a yalnız paket gitmeli.

Chromium karşılaştırması (Astra free327 kanıtı, aynı tohum ve komut düzeni):
- 2v2 küçültülmüş girdi aynı dosya (e4e29920). Chromium hamle 9/11/10/10, karar B. VM aynı hamle ve karar.
- 1v1 küçültülmüş girdi aynı dosya (736b65be). Chromium hamle 11/12, koltuk 2, ele geçirme 0/0. VM aynı.
- Özet hash'leri farklı. Chromium kendi içinde de tutarsız: aynı dosya Headless Shell ile 17/20/18/18 verdi. Adım adım özet karşılaştırması bu ortamda yapılamadı (Chromium indirilemedi). Eşdeğerlik **kanıtlanmış sayılmaz**.

## Kök neden: saat bağımlılığı
`af222Ok` (ses ve efekt kısıtlayıcısı) `performance.now()` okur ve geçerse ortak `Math.random()` akışından sayı tüketir.
Makine hızı tohumlu rastgele sırayı kaydırır. Eski yapıyla saat hızı değiştirilince aynı tohumda kabul edilen hamle 15 → 25 oldu.
Free327'deki tam / küçültülmüş / Headless Shell farkıyla uyumlu; Chromium'da ayrıca ölçülmedi.
Etki: PostgreSQL yeniden oynatma, yeni süreçte saat farklı akarsa son özeti tutturamayabilir.
`AFP_CLOCK=sim` hakemin saatini adım zamanına (`last`) bağlar; oyun kuralı değişmez ama canlı sonuçlar etkilenir. **Canlıya uygulanmadı, kullanıcı onayı gerekir.**

## Sunucu testleri (VM, yerel, 13 Aralık)
- `duel/integration.test.cjs`: stage-server ile gerçek server.js (7c123500) + iki WebSocket + VM hakem + tek kullanımlık PostgreSQL 16 `afp_native_finish`: geçti. `AFP_DROP_AT_ACK=1` (onay anında kopma) de geçti.
- `kolosus/pg-restart.test.cjs`: PostgreSQL günlüğü, süreç çıkışı, yeni süreçte yeniden oynatma ve özet doğrulaması, ters sırada 4 koltuk dönüşü: geçti (sıra 13 → 22).
- `kolosus/restart.test.cjs` (SQLite, iki eşzamanlı oda, 8 koltuk): geçti.
- `vm-duel.test.cjs`: arena, secret, dark, flag; sahte sonuç reddi, tekrar hamle reddi, her mod iki koşuda aynı: geçti.
- Tek süreçte 4 eşzamanlı maç (2× 2v2, 2× 1v1) tamamına kadar: tepe 245 MiB.
- Eski regresyonlar: kolosus gateway/disconnect/delivery/session/queue/receipt/profiles geçti. result/trophy/cloud/patch-cloud/google testleri değişiklikten önce de bu ortamda veritabanı/ortam eksik diye düşüyor.
- Çalıştırılamayan: Chromium istemcili `kolosus/native.test.cjs`, `browser-pair` yolu, Render cgroup ölçümü.

## Açık
- Render cgroup altında ölçüm (canlı dağıtım onay ister).
- Chromium ile adım adım özet karşılaştırması.

## Geri dönüş
Klasör bağımsız. Hiçbir sunucu dosyası bunu çağırmıyor. Silmek yeterli.

## 327 istemci bağlantısı (yerel, `AFP_CLIENT_ENGINE=vm`)
`AFP_PACKAGE_HTML=…/index.html` (94a8747f), `AFP_REFEREE_ENGINE=vm`, geçici PostgreSQL 16, sahnelenmiş server.js.
İki istemci `AFPModeQueueV2.startModeQueue('arena','duel')` ile kuyruğa girdi, `nativeDuel:1` ile eşleşti, hakem sonucu `afp_native_finish` ile yazıldı, iki makbuz oluştu, iki istemcinin bulut revizyonu 2 oldu. İki kez geçti (4,9 sn ve 5,4 sn).
İstemcinin görsel arayüz betiklerinin bir kısmı taklit DOM'da hata verir (`CSS is not defined` gibi). Bunlar ağ ve maç yolunu etkilemedi.
Bu bir telefon veya tarayıcı testi değildir. Yamalı istemci yeni APK/AAB demektir; yayın kararı kullanıcınındır.
