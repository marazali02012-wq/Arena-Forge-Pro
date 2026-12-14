# V328 gelişim mağazası ve Google Play ödemesi (istemci) — 14 Aralık 2026

Satış **kapalı** gönderilir: `GROWTH_SALES=false`. Açmak için üçü birden gerekir: istemci bayrağı, sunucuda `AFP_GROWTH_SALES_ENABLED=1` ve hazır `AFPPlayNative` köprüsü.

## Zincir (14 Aralık 22:20 TSİ, birebir)
- 64fbc0db → render ölçek tarifi (kullanıcının Drive ZIP'i `V328_Magaza_Kaynak_Devri.zip`, SHA ed2cfd68…) → **00fa35d5** → `growth-store-20261214/compose.py` → **f8c8090f** → `agent-five-union-20261214/compose.py` → **ad1a9beb** → M19 (18547d72 `m19_blade_layer.py`, R4 → 81c17458) ile `rebase-m19.py` → **ea96f350** (121.645.117 B). Hepsi SHA ile birebir tuttu.
- `python compose-pay.py ea96f350.html OUT.html` → **efad1b04b558dc46548fa514af08af9dfaf7bb614d72651a6833cd20a229fd19** (121.656.999 B). 116 betikten yalnız 19 numaralı mağaza betiği değişir; betik dışı baytlar aynı; tam geri dönüş ea96f350 verir. Çıktı hash'i betikte sabitlenmiştir.
- `--test-base` ile 64fbc0db üzerinde yalnız test kopyası 0485d4ba… üretilir (yayın değildir).
- Özel HTML ve görseller commitlenmez. `fps-gate-next-20261214` (8102bc2b) ayrı bir adaydır, bu zincire alınmadı.

## Akış
1. `/status` → sunucu açık mı. Android `products` olayı gerçek Play fiyatını verir; fiyat gelmeyen paket alınamaz.
2. Paket için açık, bilete özel olmayan ve 30. seviyenin altındaki bir minyon seçilir (kupa yolu minyonları sunucuda da reddedilir).
3. `/prepare` → `intent`, `accountId`, bulut `revision`. Cihazın son gördüğü bulut revizyonu farklıysa satın alma açılmaz.
4. `AFPPlayNative.buy(ürün, accountId, intent)`; Android tüketmez/onaylamaz.
5. `purchase` olayı jetonu kalıcı kuyruğa (`afpGrowthVerifyQueueV328`) yazar → `/verify`. Sunucu ödülü veritabanına yazar, sonra Google tüketimini yapar.
6. Yerel kayda yalnızca bulut tam bir adım ilerideyse aynı fark eklenir; değilse "Buluttan geri yükle" istenir. Kayıt başarısızsa değişiklik geri alınır; üst sınır aşılırsa kesme yapılmaz.
7. Bekleyen ödeme kuyrukta kalır; ağ/sunucu hatasında yeniden denenir; iade edilmiş ödeme bırakılır. Uygulama açılışı, görünür olma ve "Satın alımları geri yükle" kuyruğu boşaltır. Başka hesaba geçince eski hesabın jetonu gönderilmez.

## Testler (14 Aralık, efad1b04 üzerinde yeniden çalıştırıldı)
- `growth-store-20261214/check.cjs` (sha sabiti atlanarak): ea96f350 200/200, efad1b04 200/200.
- `pay.test.cjs` (satış yalnız test kopyasında açık, sahte köprü ve sunucu): 45/45.
- Render ölçek denetimi (ZIP `render-scale/check.py`, 64fbc0db ↔ efad1b04): 120 boyut + 6 performans + 1 gösterge geçti.
- `growth-store-20261214/payment-core.test.cjs`: 28/28.
- Sunucu (`development/v328-play-billing`, b808da60): SQL 41/41, 50 eşzamanlı istek tek makbuz, rota 12/12 gerçek PostgreSQL ile.

## Çalıştırılmayanlar
- 740×360 ve 800×360 ekran görüntüsü: bu ortamda tarayıcı yok.
- Android derlemesi: Google Maven (dl.google.com) erişimi engelli; `PlayBillingBridge.java` derlenmedi.
- Gerçek Play lisans testi, Play Console ürünleri, canlı migration.
