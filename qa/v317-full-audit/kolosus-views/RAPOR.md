# H10 · Gerçek motorun ortak saha verisi, dört ayrı oyuncu bağlantısı

Yerel V317 tarayıcı motoru kartları oynadıkça yeni saha verisi dört bağımsız yerel WebSocket bağlantısına gönderildi. Ortak bölüm yalnız sıralı saha sürümü, birlik kimliği/koridoru ve oynanan kart sayısını taşır. Özel bölüm yalnız bağlı koltuğun kendi eli/enerjisi ve koltuk/takım bilgisi. Kaynakta bulunan diğer oyuncu alanları gönderilmez. Bağlantı nesli geçersizse görüntü dönmez; dönen oyuncu aynı koltuğun güncel görüntüsünü alır.

İki testte de 740×360/800×360 gerçek V317 tarayıcı motoru, normal misafir açılışı, gerçek kart komut kuyruğu, dört farklı koltuk, ilk durum ve dört hamleden sonra toplam beş yeni saha sürümü. Sürüm 3'te ikinci bağlantı kesilip döndü; aynı özel el, enerji ve ortak saha devam etti. Yeni kaynak oyun çalışırken üretildi; kayıt tekrarından ayrı test. Motor SHA256 ve her koşunun sonucu fresh740/coverage.json ile fresh800/coverage.json içinde. Node ayrıca sınır, sıralı sürüm, aynı birlik kimliği, kopya izolasyonu ve eski oturum nesli vakalarını doğrular. Önceki dört soket testi de yeniden çalıştı.

Bu, dört oyuncunun oyun ekranı değildir: sadece tek gerçek motor tarayıcısı sahayı çizdi; dört soket saha verisini aldı. Takımların birbirine saldırması, gerçek hesaplar, canlı sunucu, tam anlık konum/animasyon, ödül ve yayın kapsam dışı. İki boyutta oyun tarayıcısının JavaScript hatası 0. Gösterilen oyun tasarımı ve Play paketi değişmedi. Geri dönüş: yalnız bu QA klasörü.

`node check.cjs`; önceki kaydı oynatmak için `QA_WS_MODULE=<ws-paketi> node loopback.cjs <önceki-740-veya-800-result.json>`. Yeni motor koşusu için `QA_WS_MODULE=<ws-paketinin-mutlak-yolu> CHROME=<chromium> python fresh.py <tam-V317-html> <çıktı> 740` ve 800.
