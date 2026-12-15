# V329 eşzamanlı ödeme kuyruğu QA — HOLD

Kök neden: gDrainQueue başlangıçta kuyruğun sabit kopyasını alır. İlk verify await sürerken gEvent yeni makbuz ekler fakat gDrain=true olduğundan yeni drain çağrısı hemen döner. İlk drain yeni makbuzu görmez. Sonraki bir tetikleyiciye kadar teslim gecikir.

Düzeltme: her await sonrası güncel kuyruğu yeniden oku; aynı hesap/SKU/token bir turda yalnız bir kez denensin. Bekleyen ve hata alan makbuzlar korunur; hesap değişiminde ve satış kapandığında tur kesilir. Yama kaynak commit 952f1a8091fad925c811856079482202319e4465. Tek benzersiz ankraj, ters yama birebir.

Girdi SHA-256 633280898a99d84a40578986f1babeb6cf791b7edcb2018704ad4f137f5b4851 (R3 + önceki bağımsız ödeme yamaları); çıktı b520a678e5f74e2748db96e9f5aa950c0bbf5da87b7b89fed30f7e8c2f8904b9. Yeni VM testleri: RED 10/50 (40 hata), GREEN 50/50; 5 SKU, 1/3 yeni makbuz, tamamlanan/bekleyen/finalize bekleyen/ağ hatası, tekrar olay ve hesap değişimi. Önceki kayıt koruma 75/75, hesap kuyruğu 70/70, teslim 75/75, kapalı satış 240/240. Toplam 510/510. JS syntax PASS. Gerçek billing script kapalı satış VM'de sıfır mock native/ağ çağrısı, yazma ve profil mutasyonu. Görseller ve ekonomi değişmedi; yeni gerçek ekran testi yok.

Dot R5 HEAD 15058a6793c045ebfebdec295a2c45bbc288d0db ile identical; özel R5 kaynak elde değil, entegrasyon iddia edilmez. Yama ve testler V329-odeme-eszamanli-kuyruk-QA.zip içinde. R5'te önceki üç ödeme yamasından sonra kontrollü rebase ve 510 regresyonu tekrarla. Gerçek Android, Play lisans testi, sunucu veritabanı, iade ve otomatik yeniden deneme zamanlaması henüz kabul edilmedi. Her iki satış bayrağı false, V328 Alpha ve canlı sistem korunur. Açık satış onayı yok.
