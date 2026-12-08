# V317 H02 · İki Arena istemcisi → yerel WebSocket → PostgreSQL

- İstemci: son birleşik V317 HTML, SHA256 `d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3`. Chromium 740×360 ve 800×360, ayrı oturumlar.
- Sunucu: özel depo `6be25e5bbb3471ef68896626e134787d7fda77de` + kayıtlı B02 sonuç ve kopuş yamaları; yalnız loopback. Normal `arena` sıraya giriş, 100 kupayla iki koltuk, bot veya pes yok.
- Önceki [süre testi](../h02-timeout/RAPOR.md) kupa SQL sonucunu taklit ediyor; [SQL testi](../h02-pg-settlement/RAPOR.md) ayrıydı. Bu testte sunucunun `afp_trophy_settle` isteği gerçek yerel PostgreSQL (PGlite) çalıştırmasına bağlı. Sunucunun kupa okuması da aynı veritabanından. Yetki `service_role`, mevcut sürelere ve kupa kurallarına müdahale yok.
- Testte iki yapay kimlik, geçici yerel veritabanı ve maç üstverisi/logları için test adaptörü kullanıldı. Bu bir canlı Supabase/API, yeniden başlatma sonrası kalıcılık, fiziksel Android veya tüm modlar testi değildir. Gerçek cihaz, gerçek hesap, diğer modlar ve canlı kabul açık.
- Tekrar üretim: önce SQL raporundaki exact `stock.sql` ve `settlement.sql` dosyalarını hazırla. Özel sunucu adayının yanındaki `postgres/` klasörüne `match-bootstrap.mjs` ekle; PGlite 0.6.3 kullan. İstemciye ağ erişimi verme. Sunucuyu `127.0.0.1:27861` üzerinde kupa otoritesi açık ve `LOCAL_PG_RESULT` yoluyla başlat, aynı çalışma ortamında `CHROMIUM=... python verify.py <exact-html>` ve `python collect.py` çalıştır.
- Yalnız QA dosyaları. Kod dağıtılmadı; ana dal, canlı servis, Play ve AAB değişmedi. Geri dönüş: bu QA commit'ini geri al; oyun yaması yok.

**Sonuç:** 181.62 saniyede süre doldu, tek büyüyle 1.111 portal hasarı; portallar 39.819/38.708. 740×360 zafer, 800×360 mağlubiyet. İki ekranın makbuzu ve PostgreSQL satırları aynı maç için eşit: 100→125 ve 100→80. Bir RPC, iki muhasebe satırı, sıfır istemci istisnası. [Ekranlar ve veritabanı özeti](MAC-KUPA.webp), [ham ölçümler](SONUC.json).
