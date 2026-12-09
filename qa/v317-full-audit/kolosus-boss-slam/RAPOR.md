# H10 · Kolosus Yer Sarsıntısı iki takımı da vuruyor

İşaretli yerel Kolosus'un mevcut Yer Sarsıntısı, menzilde iki takımdan oyuncu birimlerini aday alır. İki taraf da uygunsa en yakın birer birim dahil edilir, kalan yerler eski yakınlık sırasıyla doldurulur. Beş hedef sınırı, menzil, saldırı aralığı ve hasar formülü aynı. Başka boss'ların hedef seçimi aynı kaldı. Hasar test scriptiyle verilmedi; V317'nin kendi boss saldırısı ve can kaybı kaydedildi.

- 740×360: aynı saldırıda A'nın iki biriminden 15 ve 12, B'nin iki biriminden 26 ve 26 can gitti. 800×360: A'nın bir biriminden 26, B'nin iki biriminden 26'şar can gitti. Önceki canı az olanlarda gerçek kayıp kalan canla sınırlıdır.
- İki koşuda mevcut zamanlama ~7,5 saniye maç süresinde devreye girdi; gerçek hasar efektleri YER-SARSINTISI.webp'de. Sonrasında diğer iki koltuk kart oynadı; toplam dört bağımsız kart girişi, ortak can görüntüsü ve iki yeniden bağlanma kontrolü geçti. 0 sayfa hatası.
- İlk dört kartı arka arkaya oynatan denemede iki tarafa aynı Yer Sarsıntısı kanıtı iki çözünürlükte de gelmedi. Kontrol koşusunda üçüncü ve dördüncü kart ilk saldırıdan sonraya alındı. İlk denemeler RED olarak duruyor. Rastgele kartlar veya doğal tam maç bu sonuçla kabul edilmez.

Yerel denetim dalı; pozisyonu sabit boss ve seçilmiş Orman Okçusu kullanıldı. Normal boss yakın dövüşü, tamamlanmış maç, takım sonucu ve ödül bu değişikliğe dahil değil. Android, Play, canlı ve 1v1 değişmedi. Geri dönüş: yalnız bu QA klasörünü kaldır.

Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800.
