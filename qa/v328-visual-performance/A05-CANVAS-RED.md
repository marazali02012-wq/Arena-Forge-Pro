# V328 · A05 kırpma adayı gerçek Canvas kapısı: RED

Kaynak: exact R4 `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`. İzole aday: `1d755de8914dba529e7950e22463c9a9d63d929234a3e5fb78480e5e29e1a49f` ([6dc084c3](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/6dc084c31ca1316af2770faa2f10aa8a527f0a0c)). Kaynak görünür RGBA ve taklit çizim konumu eşitliği korunuyor; farklı kaynak/dest dikdörtgeninin gerçek tarayıcı çıktısı birebir değil.

- Yerel Chromium Canvas 2D, iki görünüm (740×360, 800×360), 72 geçiş pozu × iki yön × dört yerleşim × üç DPR × iki yumuşatma kalitesi. Gerçek R4 / aday `drawImage` çağrıları kullanıldı; ortak dönüş, poz, ölçek ve şeffaflık. Bu izole çizim deneyi, maç veya Android testi değil.
- 740: 3.456 vaka, 2.864 farklı; 800: 3.456 vaka, 2.640 farklı. Toplam **5.504/6.912**; azami alfa farkı 124/255, premultiplied RGB 89/255. Aynı iki pozun büyütülmüş karşılaştırması gözle denetlendi; fark haritasında kenar ve küçük doku kaymaları var. 0 sayfa hatası, 0 dış istek. Yerel sayısal kanıt SHA-256 `64907310cd7992e5c2a0cc815e244b211840e2be66ef883df44a587b6204e760`.
- Karar: Exact-pixel kabulünden geçmedi. Önceki 72/72 kaynak ve 656/656 konum testine dayanarak oyuna alma. Kırpma, gerçek RAM veya FPS kazancı olarak sunulamaz. Özel PNG veya oyun kaynakları bu kayda eklenmedi. Oyun, paket, sunucu ve Play değişmedi.

## P0 50 birim yan bulgusu
Eski yerel düzenek 121,6 MB giriş ve 121,6 MB çıktı HTML’yi tarayıcı çalışırken aynı anda Python'da tutuyor. Bu, renderer çöküşü nedeni olarak kanıtlanmadı. Yeni izole ölçüm aracı kaynak dosyasından akışla aynı 121.578.434 bayt ve aynı `5402af41f0a1939b6e669600548507c6673fc6d3c68106d9dd41940fd2894233` tanı çıktısını üretti; harici süreç, çalışma alanı ve olay ölçümü açılıştan önce başlıyor. Bu doğrulama tarayıcı çalıştırmadan yapıldı. 50 birim kök nedeni, gerçek maç ve fiziksel kabul açık.
