# G09 — Kalabalık üst portal, hasar sayıları (V320 Canvas)

**Sonuç:** Bu yoğun üst portal senaryosunda hasar sayıları birbirinin üstüne binmedi; mevcut V320 yerleşimi korundu. Oyun yaması yok.

- G09 takip kaydı önceki V318 12–35 sn portal örneklerini işaretliyor. V320 zaten bütün savaş metni için güvenli alan ve boş yuva seçiyor. Bu test bir önceki doğal maçın birebir tekrarı değildir.
- Exact V320; 740×360 ve 800×360, kırmızı/mavi üst portal. Portal önüne mevcut altı saldırgan kuruldu, diğer iki koridora sekiz sabit birim kondu ve yoğun çizim yolu devredeydi. Sayı veya isabet enjekte edilmedi. 108'er gerçek 40 ms motor adımı (432 toplam), normal portal saldırıları. Bot ve ağ yalıtılmış, doğal maç veya fiziksel cihaz testi değil.
- Her vakada 25 gerçek portal hasarı olayı, toplam 12.507 can eksildi. Sayı oluşturan olay miktarı ilgili hasar istatistiğiyle her karede, toplam da portalın can farkıyla eşleşti. Bir karede en fazla 2 yeni gerçek isabet, ancak kalıcılık nedeniyle 5 sayı birlikte görüldü. Her vakada 336 sayı çizim örneği; bu 336 saldırı değildir.
- Gerçek Canvas `strokeText` ölçüleri, yazı vuruş kalınlığı dahil: dört vakada sayı-sayı kesişimi 0 ve ekran dışı kesilme 0. Her iki portalın iki çözünürlükteki görüntüleri gözle denetlendi. En üst ölçülen glif kenarı 60 CSS px; bu ekran dışı kesilme değildir. Yalnız sayının sayıyla örtüşmesi ölçüldü; rakamın minyon veya portal görselini kısmen kapatması ayrı estetik konu.
- Açık: başka koridorlar/arenalar, doğal uzun ve çok kalabalık maç, nadiren yer bulunmadığında gizlenen sayılar, WebGL/fiziksel cihaz. G12, G18, A01, gerçek isabet ve hasar kodu değişmedi.

Yeniden üretim: `CHROMIUM=/path/to/chromium python g09-verify.py v320.html g09-v320`; ardından `python g09-compare.py g09-v320`.

[Özel Drive görseli](https://drive.google.com/file/d/1nl07H1q_mV0S9qhryyVVpW72y48tuN5i/view?usp=drivesdk) SHA256 `160fedcfee4826b0a3c4369c05a691e655ce70edbcda3c32b06da3a937ba4bed`.
