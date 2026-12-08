# H02: Ödülsüz doğal portal sonucu

Exact V317 aday HTML `d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3`. Tam yerel sunucu, iki ayrı Chromium (740×360 / 800×360), sahte hesap/SQL; yalnız bu testte ödül için asgari 600 sn sınırı. Oyun süresi, gerçek ödül politikası ve kaynaklar değiştirilmedi.

İki taraf gerçek kart sürükledi ve yaklaşık 43 saniyede portal yıkımıyla maç bitti. Pes, bot ve zorlanmış sonuç yok. Zafer ve mağlubiyet karşıt ve sunucu tarafından doğrulanmış. İki oturumda 100 kupa, 250 kredi, 0 XP ve 0 sandık aynı kaldı. Günlük/haftalık görev ilerlemesi değişmedi; kupa makbuzu, bekleyen ödül ve yerel SQL isteği yok. Ekranlarda ödül ve puanlar sıfır. [Maç ve sonuç ekranları](MAC-KANIT.webp) · [Koşu kanıtı](SONUC.json).

Bu koşu gerçek SQL kalıcılığı veya canlı ödül servisi testi değildir. Eşitsiz süre sonucu, diğer modlar, fiziksel Android ve yayın kabulü açık.

Tekrar: Önceki H02 raporundaki yerel server ve test hesabı/SQL fixture'ına, sadece bu koşu için `AFP_MIN_REWARD_SECONDS=600` ver; `QA_VARIANT=fixed CHROMIUM=… python verify.py V317.html > run.log`. `collect.py` ve `capture-proof.py` koşu dosyalarını okur.
