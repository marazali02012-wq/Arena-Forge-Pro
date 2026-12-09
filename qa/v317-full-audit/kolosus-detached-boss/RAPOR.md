# H10 · Ortak Kolosus canı eski solo portaldan ayrıldı

33–37 saniyelik denemede boss canı motor vuruşlarının kaydettiği hasardan daha fazla düşüyordu. V317 solo boss akışı portalla boss'u ortak can yüzdesi üzerinden eşitliyor. Bu kural yeni QA 2v2'de de kalmıştı. Kontrollü tekrar yalnız portal canını 39.819'dan 27.076'ya indirdi: eski bağlantı boss canını 336'dan 228'e çekti. Boss'u bu işlemde hiçbir kart vurmadı. Ölçüm doğrudan gerçek motor durumundan alındı.

Yalnız işaretli ortak Kolosus için eski ortak portal senkronu ve portal bitişinden gelen erken zafer ayrıldı. Solo Kolosus/Örümcek Kraliçe ve diğer mod kuralları korunur. Aynı portal kontrolünde 740×360 ve 800×360 testlerinin ikisinde de boss 336'da kaldı. Ardından dört tarayıcının kartlarıyla üç koridorda oynanıp gerçek boss sıfırlandı; 36,67 ve 35,74 oyun saniyesi, 36 ve 33 geçerli hamle. İki takım da boss saldırısı gördü. Hasar ve gerçek iyileşme bütçesi iki koşuda uzlaştı ve her maçta yalnız bir yerel sonuç kaydedildi. Sayfa hatası 0.

Bu test portal değişimini kontrollü olarak enjekte eder; doğal oyuncu portal hasarı testi veya canlı kabul değildir. Takım galibiyeti, kupa/ödül, Android ve gerçek oyuncu bağlantısı değişmedi. Ana oyun HTML'i değiştirilmedi; izolasyon yalnız yerel QA sayfasında uygulanır. Geri dönüş: yalnız bu klasörü kaldır.

Test: `python ../kolosus-natural-sweep/make.py`, `python ../kolosus-lane-parity/make.py`, `python make.py`. Kapsam: `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740 317` ve 800/811. `QA_LINK_LEGACY=1` ile eski bağlantı kontrollü olarak RED verir.
