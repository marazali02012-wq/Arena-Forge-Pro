# H10 · Kesinti sırasında sırada kalan veya uygulanan büyü

Eski davranış: bir koltuk büyü kuyruğa alındıktan sonra koptu. Motor büyüyü bir kez uyguladı ama sonuç paketi kapalı bağlantıya gitti. Aynı sayfa tekrar bağlandığında Yerel QA ekranı "Hamle sırada"da kaldı, kullanılabilir kartlar 0 göründü ve büyü sayacı gelmedi. Sayfayı yenilemek sorunu gizleyebiliyordu.

Yerel adayda tekrar bağlanan oturum ilk doğrulanmış kareyi bekler. İşlem hâlâ sıradaysa bekleme korunur. Çevrimdışıyken uygulandıysa koltuğun özel son makbuzu ve bekleme süresi gelir; kilit kalkar. Eşleşmeyen eski makbuz uygulanmaz, eski soketin iletileri yeni oturumu değiştirmez. Yerel bellek kaydıdır; sunucu yeniden başlatma dayanıklılığı veya canlı protokol değildir.

740×360 ve 800×360 kontrollü senaryolarda iki kesinti: birinci koltuk motor uygulamadan önce döndü, ikinci koltuk büyü uygulandıktan sonra döndü. Sayfa yenilenmedi, önceki kuyruk sırası korundu, oyuncular tek birer şifa aldı; tekrar aynı motor sonucunu okudu, ikinci etki olmadı. Dönüşte kartlar açıldı, büyü bekleme süresinde kaldı, boss 301'de kaldı. Bitiş ve karma komutan akışı ayrı regresyonda doğrulanır. Geri dönüş: bu yerel QA katmanını kullanmadan kolosus-mixed-spells adayına dön. Canlı, fiziksel cihaz, takım galibi, ödül ve yayın değişmedi.

Makbuz belleği her koltuk için yalnız son hamleyi saklar; bu sürümün aynı anda bir bekleyen hamle kuralıyla birlikte çalışır. İlk yeniden bağlantı anlık görüntüsü ile normal akıştaki görüntüler ayrı işlenir; çevrimiçi bir hamlenin gecikmiş ara karesi düğmeyi erken açmaz.
