# G07 — Ağır Zırhlı (M02) destek ayağı: duruş ve normal isabet

**Sonuç:** Önceden kaydedilen ayak kayması exact V320'de bu normal duruşta yeniden görülmedi. Tarihi kapı kapatılınca aynı hata tekrar çıktı. Var olan V320 düzeltmesi korundu; oyun, görsel ve kaynak dosyası değiştirilmedi.

- H03 kaydı: aynı kontrollü duruşta 160 ms çizim gecikmesinde M02 eski 4,37/5,98 px kayma göstermişti. Kaynak neden: motor durunca adım ofseti yerden kaldırmadan sıfıra doğru sönüyordu. Exact V320, M02 için Taş Devi’nin iki ayrı ayakla kısa kaldırıp yerine basma yolunu taşıyor.
- Aynı V320'nin yalnız QA kontrolünde M02 bu dal kapısından çıkarıldı; Taş Devi/oyun dengesi/varlıklar değişmedi. Bilerek eskiye döndürülen kaynak bir sürüm adayı değildir.
- Yerel gerçek Chromium Canvas, 740×360 ve 800×360, mavi M02–kırmızı M02, orta şerit. Gerçek yürüyüş motoru iki koşuda da 34. kare indeksinde durdurdu. Tarihi 160 ms görsel duruş serisinde yerdeki ayak ankrajı kayması stok **0,00005 / 0,00745 CSS px**, kapı kapalı **4,36915 / 5,98152 CSS px**. Stok örneklerinde iki ayak birlikte kalkmadı. Kriter: son basış referansına 0,8 CSS px içinde ayak noktası; bütün bot piksellerinin ölçümü değildir.
- Ayrı gerçek 40 ms normal dövüş serisi: iki boyutta M02 gerçek vuruşları 42. ve 78. kare indekslerinde. İlk temas penceresinde çift ayak içindeki daha az hareket eden ankraj adım başına 0,00001 CSS px altındaydı; 800'de ön ayağın ayrı planlı atak hamlesi ölçüldü ve kaymayla karıştırılmadı. Özel faz test dışı. Her boyutta stok ve QA kontrolü arasındaki HP, vuruş zamanı/sayısı, konum, saldırı periyodu, hedef/sersemleme, portal ve savaş RNG'si eşit: toplam 324 eş kayıt.
- İki çözünürlükten gerçek oyun kareleri incelendi. Ters takım, özel hareket, farklı minyonlar, 59'lu paket, yoğun maç, WebGL ve fiziksel Android açık. A01/A02/A10/A08, A03 ve üretim yolu değişmedi.

Yeniden üretim: `python g07-old-control.py v320.html g07-old-control.html`. `CHROMIUM=/path/to/chromium python g07-verify.py v320.html g07-v320`, sonra QA kontrolü HTML ile `g07-old`. `python g07-compare.py g07-v320 g07-old`.

[Özel Drive görseli](https://drive.google.com/file/d/1--I40Qbva2iS_Pa7y3JhSghbRmEGAZ9r/view?usp=drivesdk) SHA256 `1152d0877baa1b9c86f9c982d64a4b71ce44f4fed331c0e7a3ad24d9a26bd50d`.
