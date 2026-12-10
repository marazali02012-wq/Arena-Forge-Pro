# G15 Durdur: stok V320 vs kimlik sıralı aday, hareketli Canvas
**Birleştirme kararı: HOLD / RED.** Mevcut stok V320 korunur. Aday iki yerde daha az katı-yedek çizime geçti; stok zaten 24 kimliğin tamamına ulaşabildi ve bu turda adayın p95/CPU/RSS ölçümleri daha kötü. Paylaşımlı makine ve tek seri koşusu sebebiyle kesin nedensellik ya da C55 FPS iddiası yok.

## Gerçek çizim
Stok SHA `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; aday `1158c34158d6d7a89bada08845776cf3cd8080fcfd3211528eb9e13f9ce2c9b8`. Chromium Canvas, dış bağlantı kapalı; 24 aynı birim, iki takım, üç koridor; 740×360 ve 800×360. 6 warm draw + altı blokta 60 çizim, bloklar arası 120 ms host bekleme. Pozisyonlar aynı denkleme göre değişti: her senaryoda 43 farklı derinlik sırası, sabit oyun zamanı. GL yok, toplam 240 ölçülen çizim, dört senaryoda yakalanan çizim/sayfa hatası yok. Gerçek oyun motoru Canvas kullanıldı ama doğal maç değil; gerçek hasar, enerji veya zamanlama değişikliği yapılmadı.

| Boyut / yol | Mesh çizimi | Katı yedek | Bakes | Medyan / p95 draw (ms) | Renderer CPU (ms) | Renderer RSS son (KiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 740 stok | 1428 | 12 | 161 | 3.7 / 14.4 | 1400 | 547624 |
| 740 aday | 1440 | 0 | 121 | 3.4 / 100.3 | 3010 | 581376 |
| 800 stok | 1439 | 1 | 139 | 2.6 / 6.6 | 540 | 554460 |
| 800 aday | 1440 | 0 | 158 | 3.9 / 11.5 | 910 | 564376 |

Her satırda CPU mesh + katı yedek = 1440 ve 24/24 kimlik görüntülendi. CPU, süreç sayaç farkı; yük süresi / GPU sunumu değildir. RSS tek son örnek, paylaşılan sayfalar olabilir. Sıra etkisi, render sürücüsü ve makine yoğunluğu kontrol edilemedi. Gecikme ve bellek nedeni/kararlılığı için yeniden ve ters sıra gerekir.

Son kareler gerçek oyun tuvalinden: aynı arena, renk, görsel varlıklar ve yerleşim; ufak poz değişiklikleri var. Büyük gövdelerden kaynaklı kısmi örtüşme devam ediyor. Tek kareler doğal maç, tüm kalite veya animasyon kabulü değil. Ham ölçümlerde dört görselin SHA256 kaydı var. Görseller ve kodun özel Drive ZIP yedeği: 499.064 bayt, SHA256 `70980098fb8b6292e0cd0fc57a1383c1363cb5f3366279ea0b789df793c6241a`, MD5 `7e1ac74651e2bdb61eb84da23ead8f44`; yerel ZIP CRC ve Drive geri-okuma eşit, owner-only.

İlk iki yavaş deneme (CDP süreç sorgusu ve tarayıcı içi timer) ölçüm üretmedi; ürün kusuru olarak sayılmadı. Sonra bağımlılıklar `playwright`, `psutil` ile `QA_WIDTH=740 CHROMIUM=/path/to/chromium python bench-moving.py v320.html out`; 740 ve 800, her ikisinde stok ve aday. Yalnız QA, yayın/ana dal yok. Gerçek cihaz/C55, uzun maç, WebView ve ölçülmüş FPS açık.
