# V328 gelişim mağazası ve Google Play ödemesi (istemci) — 14 Aralık 2026

Satış **kapalı** gönderilir: `GROWTH_SALES=false`. Açmak için üçü birden gerekir: istemci bayrağı, sunucuda `AFP_GROWTH_SALES_ENABLED=1` ve hazır `AFPPlayNative` köprüsü.

## Zincir
- Girdi: `growth-store-20261214/compose.py` çıktısı (f8c8090…). `compose-pay.py` yalnızca mağaza betiğini (AFP_PLAY_BILLING_V360175) değiştirir; 116 betikten 2'si değişir, `node --check` geçer.
- 00fa35d5 → ea96f350 tarifi repoda olmadığı için kesin çıktı üretilemedi. Test için `--test-base` ile 64fbc0db (S64) üzerine kuruldu: önizleme 2f634b06…, ödeme 0485d4ba… (yalnızca test, yayın değildir).
- Özel HTML ve görseller commitlenmez.

## Akış
1. `/status` → sunucu açık mı. Android `products` olayı gerçek Play fiyatını verir; fiyat gelmeyen paket alınamaz.
2. Paket için açık, bilete özel olmayan ve 30. seviyenin altındaki bir minyon seçilir (kupa yolu minyonları sunucuda da reddedilir).
3. `/prepare` → `intent`, `accountId`, bulut `revision`. Cihazın son gördüğü bulut revizyonu farklıysa satın alma açılmaz.
4. `AFPPlayNative.buy(ürün, accountId, intent)`; Android tüketmez/onaylamaz.
5. `purchase` olayı jetonu kalıcı kuyruğa (`afpGrowthVerifyQueueV328`) yazar → `/verify`. Sunucu ödülü veritabanına yazar, sonra Google tüketimini yapar.
6. Yerel kayda yalnızca bulut tam bir adım ilerideyse aynı fark eklenir; değilse "Buluttan geri yükle" istenir. Kayıt başarısızsa değişiklik geri alınır; üst sınır aşılırsa kesme yapılmaz.
7. Bekleyen ödeme kuyrukta kalır; ağ/sunucu hatasında yeniden denenir; iade edilmiş ödeme bırakılır. Uygulama açılışı, görünür olma ve "Satın alımları geri yükle" kuyruğu boşaltır. Başka hesaba geçince eski hesabın jetonu gönderilmez.

## Testler (14 Aralık, bu ortamda çalıştırıldı)
- `growth-store-20261214/check.cjs` (sha sabiti test kopyası için atlanarak): önizleme 200/200, ödeme kopyası 200/200.
- `pay.test.cjs` (satış yalnızca test kopyasında açık, sahte köprü ve sunucu): 45/45.
- `growth-store-20261214/payment-core.test.cjs`: 28/28.
- Sunucu (`arena-forge-online-server`, dal `development/v328-play-billing`): SQL 41/41, 40 paralel aynı jeton yarış testi geçti, rota testleri 12/12 gerçek PostgreSQL ile.

## Çalıştırılmayanlar
- 740×360 ve 800×360 ekran görüntüsü: bu ortamda tarayıcı yok.
- Android derlemesi: Google Maven (dl.google.com) erişimi engelli; `PlayBillingBridge.java` derlenmedi.
- Gerçek Play lisans testi, Play Console ürünleri, canlı migration.
