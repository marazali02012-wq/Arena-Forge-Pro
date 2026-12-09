# H10 · Boss yenildiğinde dört ekrana tek ortak bitiş

V317 yerel kontrollü dövüşte normal isabetlerle Kolosus'un canı sıfıra ulaştı. Oda daha önce canlı boss görmüşse ve ilerleyen motor görüntüsünde aynı boss'un canı sıfırsa tek, değişmez `boss_defeated` kaydı oluşur. Tarayıcılar bu kayıtla “Kolosus yenildi” gösterir. Bağlantıdan gelen yeni kartlar kapatılır; bekleyen girişler motora iletilmez. Bu kayıt kazanan takım veya ödül kararı değildir.

740×360 ve 800×360 yerel testlerinde dört bağımsız Chromium ekranı aynı kaydı birer kez gösterdi. Bir sonraki saha yayını aynı sıfır canla tekrar gönderildi; yeni sonuç oluşmadı. Bir tarayıcı kapatıp yeniden bağlandı; aynı kayıt ve kapalı kart kontrolleri geldi. Gerçek motorun son HP değeri iki koşuda da 0, sayfa hatası 0. Birim testi önceki sürümde yoktu (RED); canlı boss görülmeden sıfır, eski kare, farklı azami can, tekrar ve sonradan pozitif giriş sınandı. Önceki dört koltuk ve sarsıntı birim testleri de geçti.

BITIS.webp yalnız yerel denetim ekranlarını gösterir. Takım kazananı, ödemeler/kupalar, gerçek hesaplar, canlı sunucu, Android ve tam 2v2 kabulü açık. Oyunun ana HTML'i, 1v1 ve Play değişmedi. Geri dönüş: bu QA klasörünü kaldır.

`node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800 için tekrar.
