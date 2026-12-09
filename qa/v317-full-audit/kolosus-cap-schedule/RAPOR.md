# H10 · Dört koltukta enerji tavanı maç zamanıyla yükseliyor

Önceki dört koltuk denemesinin enerji dolumu ve 4 saniyelik kart çekişi vardı, ancak ayrı enerji tavanı 2'de kalıyordu. Bu yerel denetim adımında mevcut V317 `af36CapSchedule` fonksiyonu dört koltuğun özel saatine bağlandı. Oyunun normal zamanlaması korunur: 12. saniyede tavan 3 olur, enerji aynı anda bedavadan sıçramaz; sonraki olağan enerji adımında 3'e dolar. Birim testi 24. saniyede tavan 4 ve üst sınır 12'yi de denetler; bu iki değer tam maçta sınanmadı.

740×360/800×360 gerçek V317 tarayıcı deneyi: dört kontrol ekranı, mevcut 3 enerjili Işık Şifacısı. Önce enerji 2 olduğu için dört hamle motorca reddedildi; kart ve enerji değişmedi. Tavan yükseldiğinde enerji hâlâ 2 idi. Sonraki dolumda dört koltuk da aynı kartı oynayabildi ve yalnız kendi enerjisi 3'ten 0'a düştü. Tekrar hamlesi, bir yeniden bağlantı ve 0 sayfa hatası doğrulandı. İlk tarayıcı koşusu oyun kontrollerinden geçti ama Python test değişkeni kapatmayı bozdu; bu koşu yeşil sayılmadı, değişken düzeltildi ve iki boyut baştan çalıştırıldı.

Yalnız yerel QA. Uzun doğal 2v2 maç, tüm desteler, kazanan ve ödül açık. Canlı, Play, Android ve üretim HTML'i değişmedi. Geri dönüş: bu QA klasörünü kaldır. Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800.
