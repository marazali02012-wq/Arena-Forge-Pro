# V310 02C · Hasar rakamlarının çakışması

- Taban aktif commit: `c9837de9500acb8c8df7fb92ab0c1c540d360570`, HTML SHA256 `cac7ab1065cdf594a7471be5dee6588c840d965892751fbaa7c573b26ad69d88`.
- Düzeltilmiş HTML SHA256: `fdac3e8573707cb7d2c19569b39c0db19868bd3e5832844eef6718658a9461ef`.
- Kök neden: Eski yatay boşluk kuralı görsel metnin enini ölçmüyor ve sayı alanı dolduğunda son konumu tekrar denetlemiyordu. Yakın eşzamanlı isabetlerde bazı rakamlar birbirinin üzerine geliyordu.
- Onarım: Kabul edilen hasar/şifa olayının gerçek değeri, sırası, saklanan x/y, ömrü, sayısı ve rengi aynı. Yalnız çizimde çakışan sayıya yakın boş yer seçilir; hareketi bitene kadar aynı konum farkı kullanılır. Durum sözcükleri, hasar, saha, HUD ve büyü kontrolleri değişmedi.
- **20 eşli yerel gerçek Chromium savaş senaryosu:** 8 kalabalık (14 birim; iki taraf, üç koridor, 740/800 piksel) ve 12 seyrek kontrol. Can/konum izleri ve 3288 sayısal çizim gözleminin değer/sırası birebir. Çakışan sayı çiftleri 468 → 0; 1195 çizim konumu ayrıldı, 2093 aynı kaldı. Yetenek yazılarının kendi aralarındaki çakışması 0 → 0; yetenek yazısı/rakam teması 30 → 30. 112 klasik HTML içi JS syntax denetimi geçti.
- **Görsel kontrol:** Üst ve orta koridorda seçilen gerçek karede çakışan değerler ayrıldı; yetenek görselleri, 39.819 portal, arena ve HUD korunuyor. Görsel `ArenaForge_Hasar_Rakamlari_once_sonra.jpg`; SHA256 `fc3ab24c31720fe643100fe988f3504544fb9146def7304784750db9afd281e8` (ChatGPT eki). Yerel kontrollü savaş, fiziksel cihaz veya çevrimiçi tam maç değildir.
- Sırada **02D: gerçek vuruş animasyonu ve efekt senkronu**. Fiziksel Android, iki cihazlı online, tam maç ve APK/AAB açık. Ana dal, Play Store ve canlı sunucu değişmedi.
