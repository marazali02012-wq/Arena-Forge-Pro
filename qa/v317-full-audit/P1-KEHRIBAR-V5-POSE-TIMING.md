# Kehribar V5 — tam kabul öncesi kare zamanlaması denetimi
- V316 exact SHA256 28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687 ve V5 SHA256 94fef20f47570f4525a2d9736e6fc3721c03768e08d87c0c94e4701617f92411 yeniden doğrulandı.
- Yerel Playwright tam HTML ağsız yükleme denemesi 45 saniye araç zaman aşımına uğradı; savaş sonucu alınmadı.
- Gerçek kaynak AFNewMinions.draw ve drawFrame fonksiyonları Skia Canvas üzerinde çalıştırıldı. İki takım, stok ve V5, her biri 58 örnek; 116/116 başarılı ve kare seçim izleri birebir aynı. Kontrollü konum değişikliklerinde 8 farklı yürüyüş karesi, windup 0/1/2, kontrollü hit/recovery 3/4/5/6/7, duruş ve hurt 0/1 gözlendi. Oyun motoru tick, gerçek isabet veya doğal maç değil; olaylar fixture tarafından verildi.
- Gerçek savaş ve fiziksel Android, iki elin doğal kavraması, ayak/pelerin hareketi ve Kehribar Kardeşliği yeteneği açık. Binary atlas henüz GitHub'a aktarılmadı. Üretim kabulü yok; sıradaki minyona geçilmedi.
