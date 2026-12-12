# Faz 28 dokuz yamalı aday · Tek adayla Kupa Savaşı bot yedeği
Entegrasyon başı `6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28`; exact HTML SHA-256 `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`. Önceki d47d… bot açılışı farklı sürümdür; bu kanıta sayılmadı. HTML aynen loopback üzerinden sunuldu, içine test kodu enjekte edilmedi. Yerel sunucu 3.60.106, sentetik profil, ikinci oyuncu yok.

- 740×360 Chromium: gerçek ana menü Arena düğmesi → Savaş → destede Savaşa Başla. Yerel sunucu 1 kuyruk adayı ve 60 saniyelik kuyruk TTL döndürdü. Kuyruk cevabı→soket kapanışı **9,817 sn**, tıklama→yedek hazırlık **10,026 sn**, tıklama→oynanabilir ve etiketli bot **14,550 sn**. 60 saniye servis temizleme süresidir, bekletme süresi değil.
- Yedek hazırlık metni “Rakip bulundu.” diyor; gerçek eşleşme paketi yok. Oynanabilir savaşta rakip görünür biçimde **BOT · ELYVARA** olarak yazıldı. Oda kimliği yok; wire kayıtları yalnız open, queue_waiting ve close:1000. Hiç match_found, battle_start, battle_result veya trophy_update görülmedi. Mock kupa RPC 0.
- 11 kart yerleşimi ile doğal portal zaferi. Oyun sayacı 46 saniye (sonuç animasyonuna kadar yerel ölçüm 48,04 sn). Bir yerel tamamlanmış maç, normal “Savaş Arenaları” sonuç ekranı. +25 **yerel** kupa 100→125, +375 kredi 250→625, +2 Arena Arması; sunucu makbuzu/yazımı yok. 0 sayfa hatası. Sonuçta normal Arena görünümü korunuyor; gerçek bir PvP sonucu veya ranked sunucu ödülü değildir.
- Yalnız bu tek yerel bot akışı. Gerçek hesaplar/canlı, 800×360, yeniden açılış, doğal bot mağlubiyeti, fiziksel Android ve 2v2 ayrı. Mevcut marka/süre/oyun kodu değişmedi. İlk denemede genel kapak selektörü oyuna girmedi; gözlemci gerçek görünür Arena gezinme düğmesini kullanacak şekilde düzeltildi. İkinci deneme eksiksiz exit 0.

Tekrar: `bash run_bot_local.sh KANIT_DIZINI` (kanıttaki sentetik sunucu/Playwright ve exact aday, yalnız loopback). HTML bu arşivde yoktur.

Özel ZIP SHA-256 `6fc4bc7d7199a148a8dc93d5cd45d0ca38054ed92beb44616cc9829aa0b5b4c9`; 1.261.010 bayt, CRC ve yalnız sahip izinli Drive geri okuması eş. Görseller ve oyun HTML’si Git dışındadır.
