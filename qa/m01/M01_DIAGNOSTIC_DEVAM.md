# M01 — gerçek kayıt ve sonraki QA teşhisi

Hedef dal: experiment/v310-m01-kilicli. Önceki bilinen commit: 77675c7ea935cb7398699faea2b49679ba5de3fc.

Gerçek arşivler: 15551796206 (Android R3), 15550003535 (Chromium R3). Yerel arşiv analizinde 800-0 senaryosunda ortak 259 karede zaman değerleri eşit; 178. karede ilk fark düşman ikinci askerin HP değerinde 23/34. 43 karede HP farkı, 71 karede herhangi bir fark. Altı senaryoda özel efekt olay listeleri eşit. 800-1'de yaklaşık 7.1e-15 saniyelik kayan nokta farkı var; HP farkı yok. Önceki katı regresyon toleransı değiştirilmedi. Normal saldırı/hasar kaynağı henüz kesinleşmedi. Arşivler farklı commitlerden; platform kabulü değildir.

## Sıradaki QA
- Aynı commit, aynı HTML özeti ve aynı başlangıç koşullarıyla Android ve Chromium kayıtlarını al.
- Ortak test fixture'ında tick öncesi/sonrası HP, UID, hedef, saldırı cooldown ve hasar kaynağı olaylarını kaydet. Ekran yakalama açık/kapalı temiz oturumları kıyasla.
- Tüm HP yazma ve RNG yollarının kapsandığını varsayma; ilk ayrışmayı kaynak düzeyinde kanıtla. Mevcut katı regresyonu koru.
- Üretim HTML'sine QA probe'u ekleme. Normal HUD, Yankı İstilası, fiziksel cihaz ve iki cihazlı online test açık. M01 tamamlanmadan M02 yok.

## 02.12.2026 bağlantı kontrolü
Yerel getent github.com çıkış 2 ve curl api.github.com çıkış 6 (host çözümleme hatası). GitHub bağlayıcısıyla aktif dalın yayin/v310-ONCELIK-LISTESI.md dosyası başarıyla okundu (blob b5a1a06f2540e3e4c06479472122e82af9cb8473). Bu kayıt yalnız QA devir raporudur; oyun motoru düzeltmesi veya yeni savaş testi değildir. Ana dal, canlı servis ve yayın paketi değiştirilmeyecek.
