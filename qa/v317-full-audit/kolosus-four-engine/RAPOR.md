# H10 · Dört ayrı el ve enerjiyle aynı yerel Kolosus sahasında kart oynatma

H10 kuyruğundan sıra ile gelen dört koltuğun kart hamleleri gerçek V317 yerel motoruna girdi. Her koltuğun el, enerji ve kart sırası ayrı tutuldu. Köprü yalnız senkron kart komutu sırasında o koltuğun elini kullanır ve sonunda yerel ekranın normal durumunu geri koyar. Yeni bir minyon üretme veya maliyet hesaplama yolu eklenmedi. Aynı komut ikinci kez motoru çağırmadı. Normal PvE alanında üç koridor korunuyor.

- 740×360: dört Dövüş Ustası hamlesi, dört gerçek birlik; koltuk başına 2 enerji. 800×360: dört iskelet grubu hamlesi, 12 gerçek birlik; koltuk başına 1 enerji.
- Her hamlede yalnız o koltuğun elindeki kart ve enerjisi değişti; tekrar bir şey değiştirmedi. Dört hamle 0/1/2/0 koridorlarına ulaştı. İki koşuda 0 sayfa hatası.
- Görsel karşılaştırma: iki çözünürlükte boş saha / dört hamle sonrası. Ekrandaki HUD yerel ekranın eski durumudur; dört ayrı ekranın enerjisini temsil etmez. Enerji doğrulaması doğrudan motor ölçümüdür.

Bu testte dört koltuk da tek yerel tarayıcının PvE müttefik tarafına birlik yollar. A/B bilgisi kuyrukta korunur, birimlere rakip takım davranışı vermez. Ayrı istemci sahaları, gerçek oyuncu desteleri, sürekli koltuk başına çekim/yenilenme, takım hedeflemesi ve sonuç/ödül kapalı. Bu dosyalar üretimde etkin değildir. Boyut, denge, Play paketi, 1v1 ve canlı sunucu değiştirilmedi. Geri dönüş: bu QA klasörünü kaldır.

Test: `node check.cjs`; `CHROME=<chromium> python browser.py <tam-V317-html> <çıktı> 740` ve 800. Sabit HTML SHA256 ve metrikler SONUC.json'da.
