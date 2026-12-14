# V328 gelişim mağazası ve Google Play ödemesi (istemci) — 14 Aralık 2026

Satış **kapalı** gönderilir: `GROWTH_SALES=false`. Açmak için üçü birden gerekir: istemci bayrağı, sunucuda `AFP_GROWTH_SALES_ENABLED=1` ve hazır `AFPPlayNative` köprüsü.

## Zincir (14 Aralık 22:20 TSİ, birebir)
- 64fbc0db → render ölçek tarifi (kullanıcının Drive ZIP'i `V328_Magaza_Kaynak_Devri.zip`, SHA ed2cfd68…) → **00fa35d5** → `growth-store-20261214/compose.py` → **f8c8090f** → `agent-five-union-20261214/compose.py` → **ad1a9beb** → M19 (18547d72 `m19_blade_layer.py`, R4 → 81c17458) ile `rebase-m19.py` → **ea96f350** (121.645.117 B). Hepsi SHA ile birebir tuttu.
- `python compose-pay.py ea96f350.html OUT.html` → **a47712c7062ab9de00473254215bd77d5822f7f70a152c20256e64d0a0fcdffb** (121.657.659 B; önceki efad1b04 yerine, son tamamlama düzeltmeleriyle). 116 betikten yalnız 19 numaralı mağaza betiği değişir; betik dışı baytlar aynı; tam geri dönüş ea96f350 verir. Çıktı hash'i betikte sabitlenmiştir.
- `--test-base` ile 64fbc0db üzerinde yalnız test kopyası 11fe4367… üretilir (yayın değildir).
- `--license-test` ile yalnız Play iç test kanalı için istemci bayrağı açık kopya 6f00e40a… üretilir (yayın değildir; bkz. `PLAY_CONSOLE.md`).
- Özel HTML ve görseller commitlenmez. `fps-gate-next-20261214` (8102bc2b) ayrı bir adaydır, bu zincire alınmadı.

## Akış
1. `/status` → sunucu açık mı. Android `products` olayı gerçek Play fiyatını verir; fiyat gelmeyen paket alınamaz.
2. Paket için açık, bilete özel olmayan ve 30. seviyenin altındaki bir minyon seçilir (kupa yolu minyonları sunucuda da reddedilir).
3. `/prepare` → `intent`, `accountId`, bulut `revision`. Cihazın son gördüğü bulut revizyonu farklıysa satın alma açılmaz.
4. `AFPPlayNative.buy(ürün, accountId, intent)`; Android tüketmez/onaylamaz.
5. `purchase` olayı jetonu kalıcı kuyruğa (`afpGrowthVerifyQueueV328`) yazar → `/verify`. Sunucu ödülü veritabanına yazar, sonra Google tüketimini yapar.
6. Yerel kayda yalnızca bulut tam bir adım ilerideyse aynı fark eklenir; değilse "Buluttan geri yükle" istenir. Kayıt başarısızsa değişiklik geri alınır; üst sınır aşılırsa kesme yapılmaz.
7. Bekleyen ödeme kuyrukta kalır; ağ/sunucu hatasında yeniden denenir; iade edilmiş ödeme bırakılır. Uygulama açılışı, görünür olma ve "Satın alımları geri yükle" kuyruğu boşaltır. Başka hesaba geçince eski hesabın jetonu gönderilmez.

## Son tamamlama düzeltmeleri (a47712c7)
- Minyon seçim kutusu kart genişliğini aşamaz (max-width:100%, 30 px dokunma yüksekliği).
- Sezon değişti, minyon artık uygun değil veya sınır aşılıyorsa: ödül yok, Google tüketimi yok; oyuncuya "Google Play bu ödemeyi 3 gün içinde otomatik iade eder" denir. Başka oyun hesabına ait ödeme için o hesapla girişte teslim edileceği söylenir.
- Bu sezon bileti zaten açıksa (ör. 5.000 krediyle) Play bileti düğmesi "BU SEZON AÇIK" olur ve satın alma başlatılmaz.

## Testler (14 Aralık, a47712c7 üzerinde)
- `growth-store-20261214/check.cjs` (sha sabiti atlanarak): 200/200. Satış kapalı kip birebir korunur (5 düğme `disabled`, çağrı yok).
- `pay.test.cjs` (satış yalnız test kopyasında açık, sahte köprü ve sunucu): 50/50, a47712c7 ve 64fbc0db test kopyasında.
- `store-layout-audit.py` (tarayıcısız tahmin, DejaVu ile kötümser ölçü): 740×360 ve 800×360'ta yatay taşma yok; kart içeriği ≈162/179 px, en uzun kelime oranı 0,37/0,34, seçim kutusu panele sığıyor. Raf yüksekliği ≈490 px > ekran; alt sıra ve geri yükleme düğmesi kaydırmayla görünür (mağaza gövdesi `overflow-y:auto`). En küçük yazı 10 px (mevcut mağaza stili).
- Ücretsiz gelişim: ea96f350'ye göre yalnız betik 19 (mağaza) değişti, betik dışı baytlar aynı, tam geri dönüş; 5.000 krediyle bilet açma işlevi aynı; eski kozmetik kataloğu ayrı (check.cjs).
- Render ölçek denetimi (ZIP `render-scale/check.py`, 64fbc0db ↔ a47712c7): 120 + 6 + 1 geçti.
- `growth-store-20261214/payment-core.test.cjs`: 28/28.
- `android-stub-check/check.sh`: `PlayBillingBridge.java` PBL 9 API taslaklarıyla `-Xlint:all -Werror` derlendi. Gerçek SDK/AAR derlemesi değildir.
- Sunucu (`development/v328-play-billing`): SQL 41/41, 50 eşzamanlı istek tek makbuz, rota 13/13 gerçek PostgreSQL ile (yeni: teslim reddinde tüketim yapılmaz).

## Çalıştırılmayanlar
- 740×360 ve 800×360 gerçek ekran görüntüsü: bu ortamda tarayıcı yok; tarayıcı indirme izni otomatik modda engellendi. Yukarıdaki ölçü yalnız tahmindir.
- Gerçek Android derlemesi: Google Maven ve SDK (dl.google.com) bu ortamdan engelli; resmi başka kaynak yok. AAB derlemesi ChatGPT tarafında yapılmalı.
- Gerçek Play lisans testi, Play Console ürünleri, canlı migration.
