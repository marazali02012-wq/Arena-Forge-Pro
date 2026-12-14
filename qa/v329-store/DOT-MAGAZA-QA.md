# V329 mağaza QA — 15 Aralık 2026

**Statü:** Yerel mağaza adayı doğrulandı; Android cihaz ve gerçek Play faturalandırması test edilmedi. Bu kayıt yayın veya entegrasyon onayı değildir.

- V328 kaynak commit: `7b4b5257deecb4727fc2e305175b6ad61c9a74d2`
- Android HTML tabanı SHA-256: `754415513f293570049cd8f5fd50aa9c5f17fd1ced40c5af8abcf7e0760273f9`
- Mağaza QA HTML SHA-256: `3a82ab142234f4a8ffa2f0d2e04675a456493862ae5143373c930595aebabfe3`

Kök neden: Ürünün taslak fiyatı ayrı düğme kardeşiydi, beş kartın kendi görseli yoktu, satış kapalı rafında açıklamalar ve hedef seçimi üst sırayı ilk görünümden itiyordu. Yama fiyatı ürüne ait kapalı düğmede açıkça taslak olarak gösterir; satış açıkken yalnız eşleşen SKU'nun yerel Play fiyatını kullanır, sonuç yoksa düğme kapalı kalır. Dört paket ve Premium için SKU'ya bağlı simge eklendi. Satış kapalı önizlemede ürünler önce gelir; iade koşulları ve hedef seçimi korunur. 5.000 krediyle Premium açma, katalog değerleri ve ödeme kapıları değişmedi.

Gerçek oyun HTML'sinde yerel Chromium 740×360 ve 800×360: iki boyutta 5/5 fiyat doğru kapalı düğmede, kaydırma gidip dönüyor, 0 sayfa hatası. Üst sıra başlangıcı y317.91 → y176.84; ilk düğmenin alt kenarı y322.13 / y296.13 ve panel sınırı y334. Kaynak regresyonu 17/17, fiyat durumları 16/16 (Play yanıtı taklit verisi). Kaynak farkı yalnız mağaza önizlemesi ve onun görsel yardımcılarında. İki satış bayrağı kapalı. Play, yayın sürümü, sunucu ve veritabanı değişmedi.

Geri dönüş: SHA-256'sı yukarıda verilen özgün V328 Android HTML'sini kullan; izole yama dosyasında ters değişim özgün baytlarla doğrulandı. Özel kaynak ve görsel kanıtlar bu public kayda dahil değildir.
