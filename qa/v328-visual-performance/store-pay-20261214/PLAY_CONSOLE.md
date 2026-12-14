# V328 gelişim paketleri · Play Console ve lisans testi hazırlığı

Play Console işlemleri Dot'a aittir; AAB derleme/imza ChatGPT tarafından koordine edilir. Bu belge yalnızca hazırlıktır: hiçbir ürün etkinleştirilmedi, satış açılmadı.

## Uygulama
- Paket adı: `com.arenaforgepro.game` (release). Debug derlemesi `.v<sürüm>test` son ekiyle farklı paket olduğundan Play ödemesi orada **çalışmaz**; lisans testi Play iç test kanalına yüklenmiş, imzalı release AAB ile yapılır.
- Play Billing Library: `com.android.billingclient:billing:9.1.0` (`app/build.gradle`). AAB'de `com.android.vending.BILLING` izni kütüphaneden gelir.

## Ürünler (Monetize › Products › One-time products)
Tümü tek seferlik (tüketilebilir) ürün. Tüketimi uygulama değil sunucu, ödül veritabanına yazıldıktan sonra yapar. Kimlikler kodda ve SQL kataloğunda sabittir; **değiştirilmemeli**.

| Ürün kimliği | Başlık | Taslak fiyat | İçerik |
|---|---|---|---|
| `afp_growth_small_v1` | Küçük gelişim paketi | 29,99 TL | 500 kredi, 3 parça (seçili açık minyon), rün 15/10/5/2/1 |
| `afp_growth_medium_v1` | Orta gelişim paketi | 79,99 TL | 1.300 kredi, 8 parça, rün 40/26/14/6/4 |
| `afp_growth_large_v1` | Büyük gelişim paketi | 149,99 TL | 2.600 kredi, 16 parça, rün 80/52/28/12/8 |
| `afp_growth_legend_v1` | Efsanevi gelişim paketi | 249,99 TL | 4.500 kredi, 28 parça, rün 140/90/48/22/14 |
| `afp_premium_season_v1` | Premium sezon bileti | 99,99 TL | Mevcut sezonun premium ödül yolu (5.000 krediyle açma seçeneği korunur) |

Rün sırası: Sıradan/Nadir/Epik/Efsanevi/Platin. Parçalar yalnızca açık, bilete özel olmayan ve 30. seviyenin altındaki minyona verilir; kupa yolu minyonları satılmaz.

Önerilen açıklama (her paket için): "Seçtiğin açık minyon için gelişim kaynakları. Kilitli minyon açmaz; savaş dengesi değişmez." Sezon bileti: "Bu sezonun premium ödül yolunu açar. Sezon değişirse yeni sezona geçmez."
- Satın alma seçeneği: tek, "Buy" türü; çoklu adet (quantity) **kapalı** (sunucu `quantity_unsupported` ile reddeder).
- Fiyat: TRY taban fiyat yukarıdaki gibi; diğer ülkeler Play'in otomatik çevirisi. Uygulama fiyatı her zaman Play'den alır.
- Durum: Taslak/etkin değil bırakılabilir; lisans testi için **etkin** olmalı ancak uygulama tarafında satış bayrağı kapalı olduğu sürece görünmez.

## Hesap ve sunucu ayarları (canlıda ayrı onay gerekir)
1. Google Cloud'da hizmet hesabı → Play Console › Users and permissions'ta davet: "View financial data, orders and cancellation survey responses" ve "Manage orders and subscriptions". Anahtar JSON yalnızca Render ortam değişkenine konur, repoya asla.
2. Render (arena-forge-online-server) ortam değişkenleri: `AFP_PLAY_PACKAGE=com.arenaforgepro.game`, `GOOGLE_PLAY_SERVICE_ACCOUNT_JSON=<json>`, lisans testinde `AFP_GROWTH_ALLOW_TEST_PURCHASES=1`, satış için `AFP_GROWTH_SALES_ENABLED=1` (kullanıcı onayı olmadan açılmaz).
3. Supabase: önce `cloud.sql` (player_profiles.save_revision), sonra `migrations/20261214_v328_play_growth.sql`. Geri alma: `..._geri_alma.sql`. Canlıya uygulama kullanıcı onayı ister.
4. İadeler: sunucu 15 dakikada bir Voided Purchases API'yi okur ve ödülü geri alır (eksi bakiye yok, eksik `deficit` olarak kaydedilir). RTDN gerekmez.

## Lisans testi (iç test kanalı)
- License testing listesine test Google hesapları eklenir (Setup › License testing), yanıt "RESPOND_NORMALLY".
- İstemci: `python compose-pay.py --license-test ea96f350.html LIC.html` → istemci bayrağı açık kopya (`6f00e40a…`, yayın paketi DEĞİL). Sunucuda `AFP_GROWTH_SALES_ENABLED=1` ve `AFP_GROWTH_ALLOW_TEST_PURCHASES=1` yalnız test süresince.
- Denenecekler: 5 paketin Play fiyatı; satın alma → teslim (kredi/rün/parça, bulut revizyonu +1); aynı jetonu tekrar gönderme (ikinci ödül yok); "Slow test card, approves after a few minutes" ile bekleyen ödeme ve uygulamayı kapatıp açma; "declines" kartı ile hata; iptal; uçak modunda satın alıp bağlantı gelince teslim; başka oyun hesabına geçince teslim etmeme; Play Console'dan iade → 15 dk içinde geri alım; sezon bileti iki kez alınamaz; 5.000 krediyle açılmış bilette Play bileti sunulmaz.
- Test bittiğinde `AFP_GROWTH_ALLOW_TEST_PURCHASES` kaldırılır; yayın HTML'i `GROWTH_SALES=false` kopyadır.
