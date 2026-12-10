# A02 Kök Titanı — Kök Kuşatması doğru hedefe sabitleniyor

A02 sadece görsel. Stock paylaşılan test SHA c5c6bc98499926379536bb054fef7d755637fdf150f8ad5eae96e6d9accafd49; izole aday SHA 26f383f5919e4ab15811f934289704eb5fa7ec64f4e392f6e2ec52b61fd745fc; dönüş ters üç eşlemeyle bayt eşit. Art, runtime mekanik, ana çalışma kaynağı, Play ve canlı sunucu değişmedi.

- Kök neden: ortak sarmaşık çizicisi kökten etkilenip etkilenmediğine bakmadan işaretin x koordinatına yakın ilk canlı birimi seçiyordu. Üst üste duran dost bariyer, köklenen rakibin yerine efekt ölçeği/konumu için kullanılıyordu.
- A02 hazırlık sarmaşığı zemin işaretine çizilir. Etki ilk gerçek af264Root kabulünden sonra, aynı raster kareleriyle doğru hedefin ayak noktasına bağlanır. Ölü/şerit değiştirmiş/serbest hedefte aynı kareyi sürdürmez. Nesne bağı olmayan uzak VFX paketi koordinatına çizilir; gerçek uzak maç bu kapsamda test edilmedi.
- 48 eşli yerel Canvas Chromium senaryosu / 3.648 birebir mekanik ve poz adımı. 740x360, 800x360, iki yön, üç koridor. Maksimum dört; 1,2 saniye; bağışık/diğer şerit ve beşinci etkilenmedi; boş koridorda gerçek etki çizilmedi. Hasar, portal, kök süresi, efekt sırası ve ölçülen gövde pozu aynı. Yanlış dost bağlantısı 12 örtüşmede 288 çizimden sıfıra indi.
- Mevcut Quaternius Wolf.fbx'ten alınmış 121 Idle_2_HeadLow ve 41 Attack eğim anahtarı, eski M29 arşivi SHA 5584f85da7be86bf1707088f662d1987943588a76b5f93dd33ac52c43d083dc6 ile aynı. Bunlar gövde pozu değerleridir, yeni çizim veya oyunda kemikli mesh değildir.
- Görsel kanıt 740/dost/üst ve 800/rakip/alt geçerli testlerinden; soyut geometri veya yeni efekt üretilmedi. Ayrı kabul gerekenler: gerçek telefon, online ve genel A02 çizimi. Bu geliştirme otomatik birleştirilmemiştir.

Tekrar: patch.py STOCK.html CANDIDATE.html; run.py STOCK.html before; A02_SHA=26f383f5919e4ab15811f934289704eb5fa7ec64f4e392f6e2ec52b61fd745fc run.py CANDIDATE.html after; pair.py M29_ARCHIVE_KEYS.json. Playwright, Chromium ve Pillow gerekir; CHROMIUM değişkeni oyun dışında yerel Chrome yolu. QA aracı ana oyun dosyasına yazmaz.
