# V317 B01 | Orijinal Taş Devi: dururken ayak kayması

- Dal: recovery/v317-full-audit; önceki commit 80df2243801087824d51290c8155840e09962ba1. Giriş SHA256: 938fec186702fbb6221ee94ce59c853389b1009db6cb407784ecad57b1612b25. Aday: 0dde31cb378ed2854b4117b7c0f2b1490bbdc8c30cfd96a86f2b07e25b8d2bce.
- Kök neden: adım sırasında evre gerçek mesafeyle ilerliyor. Durunca ayak yatay ofsetleri, ayak yerdeyken bekleme pozuna doğru sönümleniyor. Bu yüzden gövde durmuş olsa da ayaklar yerde sürükleniyor.
- Orijinal Taş Devi modelinde yalnız duruş geçişi değişti: bir ayak hafif kalkıp yerine basıyor, sonra diğeri. Varlık, dünya hızı, hasar, menzil, saldırı ve darbe ayarları değişmedi. Fark ters uygulanabiliyor; Node sözdizimi geçti.
- RED: İlk deneme kaymayı düşürdü ama iki kaldırma aralığı çakıştığı için 33. karede iki ayak birden kalktı. red-result.json. Son adayda örneklenen duruş karelerinde en az bir ayak yerde.
- 740×360 ve 800×360, her birinde 113 eşli kontrollü gerçek oyun adımı. Duruştaki iki ayağın zemine yakın toplam yatay kayması 16.55 ve 25.90 px'den ölçümde yuvarlanmış 0.00 px'ye indi. Ölçüm: 40 ms aralık, taban referansına 0.8 px yakınlık. Yürürken duruş öncesi ayak izi birebir aynı. Can, konum, vuruş, sersemleme ve yetenek olayları tüm adımlarda eşit.
- AYAK-KARSILASTIRMA.webp gerçek yerel sahne kareleri. Yalnız orijinal Taş Devi ve bu kontrollü duruş; başka minyonlar, farklı hız/yön, fiziksel Android ve doğal maç kabulü açık. Canlı ve Play değişmedi.
- Geri dönüş: önceki darbe adayı. Sırada ilk maç girişindeki kısa kararma.
