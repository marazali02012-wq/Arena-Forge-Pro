# H10 · Dört ayrı Kolosus tarayıcı görünümü

Tek gerçek V317 Kolosus motorunun dört kart hamlesinden üretilen yeni veriler dört ayrı Chromium tarayıcı bağlamına WebSocket üzerinden iletildi. Konum ve koridor motorun gerçek verisidir; küçük simgeler geçici denetim çizimi, yayın oyunu değildir. Her görünümde ortak sahanın tuval pikselleri aynı, üstte kendi koltuğu ve altta yalnız kendi kart eli/enerjisi görünür.

740×360 ve 800×360 koşularında açılış + dört hamleden sonra beş sürüm ayrı ayrı karşılaştırıldı. Her sürümde dört tuvalin piksel çıktısı eşit, el ve enerji için dört ayrı doğru değer doğrulandı. İkinci koltuk sürüm 3'te bağlantıyı kesti, sayfayı yeniden açınca aynı kişisel el ve güncel saha geri geldi. İlk deneme metin denetiminde görsel boşluk birleştirmesi nedeniyle kaldı; ham metni karşılaştıran test iki boyutta tekrar çalıştırıldı. Birim haritası dönüşümü ayrıca node testiyle kontrol edildi.

GORUNUMLER.webp ara aşamadan, ilk iki koltuğun kart oynamış olduğu sürüm 3'ten örnektir. İki boyutun ham sayımları coverage.json kayıtlarında. İzole denetim: dört görünümün kart oynama kontrolleri yok; hamleler yerel QA kuyruğundan geldi. İki takımın savaş hedeflemesi, gerçek kullanıcılar, boss animasyonu senkronu, ödül, üretim oyun ekranı ve Android/Play açık. Canlıya dosya veya ayar gönderilmedi.

Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` (800 için tekrar). Geri dönüş: yalnız bu QA klasörünü kaldır.
