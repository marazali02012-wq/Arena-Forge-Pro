# RC1.5 bağımsız yayın denetimi

2026-12-13 · QA only · Duet d29cb9f5, RC1.5 istemci 94a8747f / birebir hakem 35ebb6a9, Node 24.24.0 / Linux. R1.2 COMBAT-LAB, PERF-BUDGET, NETCODE-SYNC ve DESYNC-FINGERPRINT; iki motorun eşdeğerlik kapısı açık.

## Yeni yerel denetim

Özel exact hakemden `sunucu/headless/pack.cjs` ile paketler üretildi: arena `5928635d353f9b6f4dbf880d36c6ae6ff6e029cc9206648198f67d4c3a74295e`, four `88a04e190e8c24bf7386c62149416a5019472077cb978595a58f4040e865ae0e`. Girdi ve paketler depoya eklenmedi. Ayrı çalışma dizininin altına `src` (Duet d29cb9f5 checkout), `packs` (pack.cjs çıktısı) ve `cycle.cjs` yerleştirerek `node --expose-gc cycle.cjs` çalıştırılır.

- 6 tur × 4 aynı anda açık ve dönüşümlü işletilen VM maç örneği (2 Arena 1v1 + 2 Kolosus 2v2), 24/24 terminal. Sabit tohumların adım/komut/durum özetleri kendi içinde 6 turda aynı.
- Linux işlem tepe RSS 359,45 MiB. Kapatma ve açık GC sonrası RSS 346,21–347,32 MiB, JS heap 38,44–39,76 MiB. Kısa koşuda artış gözlenmedi; uzun ömür/sızıntı garantisi değil. Görsel/iskeletle ilgili VM uyarıları saklandı; bu görsel test değil.
- WS/HTTP sunucusu, PostgreSQL, gerçek istemci ve Render cgroup ölçülmedi. PG'li Kolosus gerçek host ayarı tek odayla sınırlı (ayrı 5 yapılandırma kontrolü). Dört açık VM, dört canlı maç kapasitesi değildir. Duet'in Chromium kıyasında aynı kazanan/hamle sayısı durum hash'lerini eşitlemedi.

## Bağımsız yayın kapıları

- Stok 327 yerel kontrollü bağlantı akışı iki modda normal kopuş/dönüş ve tek örnek terminal geçti; gerçek sunucu hakemli 1v1 işaretini göndermiyor. Duet cad52e56 testi istemciyi bellekte yamalıyor; bu yamayı yayımlamak yeni APK/AAB gerektirir. 1v1 süreç kurtarma ve gerçek ödül açık. Astra 4d5e0f0, iki yerel PG süreç dönüşü ve aynı 2v2 koltuklarını raporluyor.
- Claude 1f7c7198 mevcut v309 sıralamasını koruyan migration/rollback içeriyor. Ayrılan Duet 885886e8 dalı topluca alınırsa bu sıralama adımı kaybolur. Kaynak incelemesinde mevcut rollback koruması normal ilk yedeklemenin revizyon 1 yazımını eski profilden ayıramıyor; yazmalar kapalı kalmalı ve ayrı izole prova gereklidir. Canlı erişim yapılmadı.
- Stok 327 800 kontrollü dokuz BOT zaferi ve ayrı Sky kaybı; çift boyut 18+18 damga öncesi. 59 smoke çizim/saldırı; tüm koşullu özel yetenekler doğrulanmadı. M12 kontrollü geçişte kilitli arka hedefe ikinci vuruş yapar; tasarım açık, yama yapılmadı.
- AAB 5959f781 ve ayrı APK 9250ef56 önceki 0756b665 kaydında doğrulandı; bu tur tekrar derlenmedi. Fiziksel cihaz, Google, gerçek kullanıcılar, onaylı entegre paket ve yayın yok. Resmî dal ve canlı servis değişmedi.
