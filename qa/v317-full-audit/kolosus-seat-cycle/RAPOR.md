# H10 · Dört koltuk ilk karttan sonra yeniden oynuyor

Önceki yerel Kolosus akışında koltukların enerjisi ve eli ilk hamlede ayrılmıştı ama yeniden dolum bağlanmamıştı. Her koltuğun maç zamanına bağlı özel enerji saati, gecikmiş çekişleri ve deste sırası bağlandı. Çekiş mevcut V317 `drawBattleCard` yordamını kullanır. Enerji aralığı kaynaktaki 1,7 saniye, kart gecikmesi 4 saniye. Bu koşu açılışın ardından ikinci hamleye kadar; sonraki aşama tavan artışları ve uzun maç kabulü kapsam dışı.

740×360 ve 800×360 dört bağımsız tarayıcı: ilk dört kart oynandı, her koltuğun eli dört karta indi, enerji 0 oldu. Doğal motor zamanı ilerleyince her koltuk bir kart çekti, beş karta döndü, enerjisi 2 oldu ve yeni çekilen kartı kendi ekranından oynadı. Her koşuda toplam sekiz gerçek komut, kendi koltuğundan tek enerji kesintisi, karşı taraflardan gerçek saha çıkışı, bir tekrar ve yeniden bağlanma kontrolleri geçti. 0 sayfa hatası.

İlk tarayıcı denetimi, tavanın çekişle 3 olacağını varsaydığı için RED verdi. Etkin V317 kodu çekiş başına tavan artışını 0 yapıyor ve uzun maçta ayrı zaman kuralı kullanıyor. Test varsayımı düzeltilip iki boyut baştan koşturuldu; tavan 2 korundu. Çıkış için mevcut desteden iki uygun kartın sırası kontrol edildi, rastgele tüm desteler doğrulanmadı.

Bu yerel QA adımıdır; 2v2'nin standart uzun maçları, kazanan/ödül, canlı ve Android açık. Oyun HTML'i, canlı, Play ve 1v1 değişmedi. Geri dönüş: yalnız bu klasörü kaldır. Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-V317-html> <çıktı> 740` ve 800.
