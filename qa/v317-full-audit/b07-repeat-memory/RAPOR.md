# V317 B07 | Aynı oturumda üç maç: bellek ölçümü

- Dal: recovery/v317-full-audit; önceki baş 4e66b375d2ec2550d43d53c4be25ca73c160a0b4. Aday SHA256 f40a88522aaf61d7d2bf76bfecb7f52e3b3c297ac94b69c9ce43ec0cc76556a6.
- Chromium 142 masaüstü bulut ortamı, 740×360. Misafir girişinden sonra gerçek menü → Yankı İstilası → kart oynama → çıkış ve aynı sekmede ana üs. Savaşlar 32.08, 16.20 ve 16.78 sn. Zorunlu çöp toplama yalnız ana menü kontrol noktalarında; doğal ara durumlar ayrı.
- Menüde toplanmış JavaScript belleği (MiB): başlangıç 60.58; maçlardan sonra 63.80 → 63.37 → 63.54. Üç maçlık ölçümde maç başına sürekli JS bellek artışı görülmedi.
- Menüde renderer işlem grubu RSS (MiB): 502.73 → 592.21 → 629.45 → 630.81. Aynı kontrol noktalarında JS/DOM dinleyicileri 689 → 800 → 810 → 816. Bu sayılar ilk oturumda bir miktar tutulan varlık/işlem belleğine işaret eder; yalnız bunlarla önbellek ile sızıntı birbirinden ayrılmaz. Ölçüm Android uygulama RAM'i değil.
- İlk koşu dalgalar arası ekranda normal Duraklat düğmesi engellendiği için eksik (first-run.log). İkinci koşuda gerçek sonraki dalga ve çıkış düğmeleri kullanıldı; üç maçta tarayıcı hata olayı yok. Oyun kodu değiştirilmedi.
- B07-BELLEK.webp: ilk maç ve üçüncü dönüş. Test çıktısı result.json. Sırada: 800 px ve daha çok ardışık maçta renderer RSS/dinleyici eğilimini karşılaştır; gerekirse tutan kaynakları bellek görüntüsüyle ayır. Fiziksel Android ve uzun süre kabulü açık. Ana dal, canlı ve Play değişmedi.
