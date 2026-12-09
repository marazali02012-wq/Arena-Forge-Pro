# H10 · Her oyuncu kendi kart adını ve enerji bedelini görüyor

Yerel Kolosus denetim ekranında “Kart 1” yerine V317 motorunun gerçek minyon adı ve geçerli enerji bedeli gösterildi. Kalıcı deste numaraları değişmedi. Ad ve bedel bilgisi sunucu denetim katmanında o koltuğun el kartlarıyla doğrulanır; başka koltuğun kart listesi gönderilmez. Enerji yetersiz kart düğmesi kapanır. Tıklama yine gerçek V317 motoruna kart kimliği gider; arayüz hasar veya minyon uydurmaz.

740×360 ve 800×360 koşularında dört tarayıcının görünür kart adları ve bedelleri her saha güncellemesinde kendi motor eliyle aynıydı. Dört doğal tıklama, doğru kart ve maliyet, enerji yetersizken kapalı kontrol, bağlantı dönüşü ve yatay taşma olmadığı doğrulandı. JavaScript hatası 0. Görsel iki ölçüdeki denetim ekranlarından kesitlerdir. Tasarımın üretime hazır olduğu iddia edilmez.

Üretim HTML'i, canlı, 1v1, Android/Play, takım galibiyeti ve ödül değişmedi. Geri dönüş: sadece bu QA klasörünü kaldır. Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800.
