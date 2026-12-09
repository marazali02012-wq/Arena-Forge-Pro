# H10 · Kart kuyruğundan gerçek V317 motoruna, tek koltuklu kanıt

Önceki H10 kuyruğundan gelen normal kart hamlesini yerel V317 oyun motorunun kendi `AFP_LocalMatchAdapter` girişine bağlayan izole QA köprüsü. Koltuk 1/A dışında işlem yapmaz. Gerçek motor kartın elde olup olmadığını ve enerjiyi kontrol eder; köprü minyon veya enerji uydurmaz. Son işlenen aynı hamle yeniden çağrıldığında motora ikinci kez gönderilmez. İşlem reddi ile sıraya kabul ayrıdır.

- Kaynak SHA256 `1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2`, misafir oturumu ve gerçek yerel Kolosus savaş başlatıcısı.
- 740×360: Orman Okçusu, orta koridorda 2 gerçek birlik, enerji 2→0, tek kart oynandı.
- 800×360: Dövüş Ustası, orta koridorda 1 gerçek birlik, enerji 2→0, tek kart oynandı.
- İki koşuda da elde bulunmayan kart reddedildi, enerji ve birlik sayısı değişmedi. Tekrar ikinci kez harcamadı veya birim çıkarmadı. 0 sayfa hatası. İlk koşuda test yanlışlıkla boş alanların JSON'da atılmasını bekledi; ret ve değişmezlik zaten gerçekleşmişti, karşılaştırma düzeltilip iki boyut yeniden koşturuldu.
- `KARELER.webp` iki boyutta önce/sonra gerçek oyun kareleri. Ekranda koridor, minyon çıkışı, enerji farkı görülüyor. Bunlar dört oyunculu maç veya boss saldırısı görüntüsü değil.

Çalıştırma: `node check.cjs`; `CHROME=<chromium> python browser.py <tam-v317-html> <çıktı-klasörü> 740` (800 için tekrar). Önceki kart kuyruğu ve dört soket testi de çalıştırıldı. Yalnız yerel QA dosyaları. Üretim HTML'i, 1v1, canlı sunucu ve Play değişmedi. Geri dönüş: bu klasörü geri al. Dört koltuğun ayrı el ve enerjisi, ortak saha görüntüsü, takım sonucu ve ödül henüz bağlı değil.
