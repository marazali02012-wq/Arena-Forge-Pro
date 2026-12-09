# H10 · Dört tarayıcıdan gerçek V317 motoruna kart hamlesi

Dört yerel test ekranı artık kartı ve koridoru seçerek aynı V317 motoruna hamle gönderiyor. Koltuk/takım bağlantıdan belirlenir; tarayıcı yalnız kart kimliği, sırası ve koridoru gönderir. Başarı mesajı kuyruk kabul edildiğinde değil, motor hamleyi işledikten sonra görünür. El/enerji ve saha yine motor sonucundan güncellenir. Bir koltukta aynı anda bir bekleyen hamle tutulur. Yalnız 127.0.0.1, geçici test kimlikleri; üretim uç noktası değildir.

- 740×360 ve 800×360: dört bağımsız Chromium oturumundan gerçek UI tıklaması ile dört kart hamlesi. Üç koridorda gerçek V317 birlikleri belirdi. Her hamle yalnız seçen koltuğun elini ve enerjisini değiştirdi. Beklerken ikinci tıklama kabul edilmedi; aynı işi yeniden motora verme yeni birlik çıkarmadı. 0 ekran hatası.
- İkinci koltuk tamamlanmış hamle sonrasında yeniden bağlandı. Üçüncü koltuk hamlesi sıradayken bağlantıyı kesip aynı ekrana döndü; ikinci hamle gönderemedi, önceki hamlesi bir kez işlendi.
- Önceki salt görüntü modunda kart kontrolü yoktu (RED); gerçek ekran tıklama doğrulaması ve önceki oda/saha/kart kontrolleri geçti. Görselde test kumandası ve aynı hamlelerin gerçek V317 yerel sahası ayrı gösterilir.

Bu tam 2v2 değildir. Dört koltuk PvE müttefiki olarak çizilir; rakip takım hedeflemesi, ortak boss savaşı ve sonuç/ödül henüz bağlı değil. Gerçek V317 HTML'i, Android, 1v1 ve canlı değiştirilmedi. Geri dönüş: bu QA değişiklik commit'ini geri al.

`node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python input_browser.py <tam-v317-html> <çıktı> 740` ve 800 için tekrar.
