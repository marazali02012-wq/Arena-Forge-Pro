# H10 · Tek sonuç, dört kalıcı koltuk kaydı

Yerel SQLite denetim katmanı, gerçek V317 tarayıcı motorundan önceki aşamada kaydedilmiş üç tamamlanmış Kolosus test sonucunu okur. İkisi 740×360/800×360 normal koşu, biri gerçek motor çağrısıyla 20 can eklenen 740×360 iyileşme kontrolü. Boss'un son canı sıfır değilse, bitiş kimliği tutarsızsa veya hasar toplamı uyuşmazsa kayıt oluşmaz. Sonuç ve dört koltuk satırı tek işlemde yazılır. Aynı maç ve içerik yeniden gelirse önceki sonuç okunur; aynı maç kimliğine farklı içerik yazılmaz.

Gerçek SQLite dosyasında 12, 4 ve 4 paralel süreçle kayıt istendi; her maç yalnız bir kez oluştu. Bir süreç yazdıktan sonra işlem kaydedilmeden durduruldu: hiçbir yarım sonuç veya koltuk kalmadı. Diğer süreç kaydettikten hemen sonra, cevap veremeden durduruldu: yeni süreç aynı sonucu aldı, ikincisini yazmadı. 5 ayrı test maçı, 20 koltuk satırı; dosya bütünlük kontrolü geçti. Hiçbir gerçek ödül, kupa veya hesap bakiyesi yazılmadı.

Bu önceki gerçek maç kayıtlarından yapılan yerel yeniden oynatma/kalıcılık testi; canlı sunucuya veya gerçek oyun hesaplarına bağlanmadı. Takım kazananı belirlenmedi. Yayın HTML'i, canlı, 1v1 ve Play aynı. Geri dönüş: bu QA klasörünü kaldır. Test: `python check.py`; geçici veritabanı test sonunda silinir.
