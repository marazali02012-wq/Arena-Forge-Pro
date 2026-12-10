# V320 — Boot tüketici haritası: savaş FX ve minyon atlası
**Karar:** Bu tüketicilere açılış için erteleme yaması uygulanmaz. Yankı normal giriş yolunda grup zaten ilk savaşa kadar decode isteği oluşturmuyor. Önceki tek görsel adayının HOLD kararı değişmedi.

Stok SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777` tarayıcıya bayt-bayt aynı gönderildi. Chromium 142.0.7444.59, dış ağ kapalı, yeni süreç/site sadece QA. Native `JSON.parse` ve `Image.src` için gözlemci; varlık, çizim, oyun zamanı, kalite veya işleyici sonucu değişmedi. Boot → misafir → Yankı ekranı → gerçek Başla dokunuşu → ilk doğal düşman; 740×360 ve 800×360 2/2. Her iki gerçek kare gözle denetlendi. Emülatör/Android veya fiziksel FPS ölçümü değil.

| Sahiplik / sayaç | Boot + misafir + Yankı giriş | İlk savaş 740 | İlk savaş 800 |
| --- | --- | ---: | ---: |
| `afp_motor.js` / `src()` FX JSON parse | 0; FX state 0 | 1 × 1.724.155 karakter, 1,2 ms | 1 × 1.724.155 karakter, 1,1 ms |
| `sheet()` yeni FX görüntü isteği | 0 | 23 / 590.629 veri karakteri | 23 / 602.373 veri karakteri |
| `af_new_minions.js/get()` minyon | 0 | 16 / 3.078.648 karakter | 16 / 3.078.648 karakter |
| `afBulkAtlasGet()` atlas | 0 | 1 / 466.855 karakter | 1 / 466.855 karakter |
| Doğal düşman görünürken | — | 23+16+1 hazır; 1 FX etkin | 23+16+1 hazır; 1 FX etkin |

Kaynakta `afxAssets` 1.724.155 B inert JSON (62 gömülü WebP/PNG yükü, 1.714.920 Base64 karakter). Tarayıcı HTML'yi okurken metin dosyada hâlâ vardır, ancak JSON nesnesi `src()→sheet()` ilk isteğinde kurulur. `AFX.draw()` yalnız `playing` durumunda CORE ön yükler. Ayrı menü beceri önizlemesi `preview→sheet()` çağırabilir, bu rota test edilmedi. `af_new_minions.js` içinde 17.128.384 Base64 karakter boot gövdesinde durur; `get()` ve `afBulkAtlasGet()` ilk tüketene kadar Image kurmaz. `renderBattleRoster` kart sürükleme hayaleti için `preload(type,true)` kullanır; `afp296Preload()` desteyi/sahayı ısıtır. Bu gözlemci setter çağrısının süre/karakterini ve hazır durumunu kaydetti; asenkron bitmap decode süreleri veya toplam kullanım kaydı değildir.

**Neden güvenli hız yaması değil:** Buradaki ilk savaş isteklerini daha ileri kaydırmak boot'ta sıfır olan işi azaltmaz. İlk düşmanın çağrılma efekti ve kart önizlemesi aynı kaynaklara bağlı; AFX pending olayları süre dolarsa çizilmiyor. Tüm `af_new_minions.js` betiğini ertelemek ise global `AFNewMinions` API'sini mevcut menü/kart tüketicilerinden alır. Yüksek etkili sonraki aday, tek dosya/offline ve hazır kapısı korunarak yalnız kanıtlanmış kritik olmayan gömülü metin sahipliğini ayırmalı; bu aşamada böyle bir aday kabul edilmedi. Kaynak, sanat, paket, canlı sunucu ve Play dokunulmadı.

[Koşucu](bench-v320-startup-consumers.py) · [Ham QA](v320-startup-consumer-results.json) · [Özel Drive ekran/kayıt ZIP](https://drive.google.com/file/d/1Tn70QlhFLqrRn08oQGKCC0RVogbrFW43/view), 1.080.010 B, SHA256 `5cebe1c9d59e195d217dc80b2f943ffb665d28cf9ae5152874ea6a8e49ff12ec` (ZIP CRC ve owner-only Drive hash eşleşti).
