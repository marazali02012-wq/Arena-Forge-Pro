# G06 — M03 Orman Okçusu, normal yay ve bilek (V320 Canvas)

**Sonuç:** Kontrollü normal saldırıda yayı tutan bilek ve yay pivotunda ayrılma görülmedi. Oyun kodu veya varlıklar değiştirilmedi.

- Exact V320, gerçek yerel Chromium Canvas, Orman Okçusu vs Ağır Zırhlı, orta koridor, 740×360 ve 800×360 × iki takım. Her vaka 110 gerçek motor adımı, 40 ms, eş başlangıç seed'i. Bot ve ağ yok; özel yetenek hazır olma süresi yalnız fixture'da test penceresi dışına kondu. Bu tam doğal maç değildir.
- Ölçüm: gerçek çizim matrisleriyle, aynı dinlenim bilek noktasının FA (alt kol) ve WP (ekipman) projeksiyonları karşılaştırıldı. Bilek/yay bağlantı noktası ölçüldü; ikinci el/çekme ipi ve bütün uzuv katmanları bu ölçümün kapsamı değil. Yay görseli bağımsız dörtgen değil; gövde atlasına işlenmiş ve WP ağırlıklı Canvas mesh içinden çiziliyor. Matematiksel kanıt ve gerçek kareler birlikte incelendi.
- Dört vakada 440 gerçek Canvas skin karesi, 160 yay-tutuş pozu, en büyük bilek/pivot aralığı 0,00000365 CSS px. 132 mesh noktası yay kemiği WP için 0,75'ten büyük ağırlıkla işliyor. Her vakada dört gerçek ok ve dört ×17 HP kaybı; özel faz yok. 740/800 görüntülerde yay elde, ok çıkıyor ve havada hedefe ilerliyor.
- QA pozitif kontrolü: ölçülen ekipman noktasına 5 kaynak piksel yapay X ayrımı verildi; bu sadece ölçümün farkı yakaladığını doğrular, oyun ekranda değiştirilmedi.
- İlk koşunun katı kapsam kontrolü özel fazın etkinleştiğini ve rig ekipman listesi varsayımının yanlış olduğunu gösterdi. Bu koşu kabul dışı; nihai koşuda özel faz 0, gerçek atlas ağırlıkları ayrı ölçüldü ve tam normal seans tekrarlandı.
- Açık: M02 kalkan, M03 özel oku, arka el/yay kirişi, kalabalık savaş, WebGL ve fiziksel cihaz. A01, G12, G18 ve recovery dalı değişmedi.

Yeniden üretim: `CHROMIUM=/path/to/chromium python g06-verify.py v320.html g06-normal`, ardından `python g06-compare.py g06-normal`.

[Özel Drive görseli](https://drive.google.com/file/d/10MtbKR999-AQys-QszGURJ6LikrkMn3o/view?usp=drivesdk) SHA256 `87da3a10d0cb817c3656d72610e6f6b6c5c1f496c5c46290833acdf2c37b2e1b`.
