# Q05: Savaş üst bilgisinde kesilen komutan satırı

740×360 ve 800×360 Arena başlangıcında iki komutanın seviye satırı eski y=45,39 px sınırında kesiliyordu. Yazının alt sınırı y=54,02 px. Çözüm, kısa yatay ekranlarda yalnız mevcut üst bilgi alanının aşağıdaki çizim sınırını 10 px açar. Yatay ve üst sınırlar, uzun isimlerin kesilme davranışı, kutu ölçüleri, kartlar, büyüler, can çubukları, sayaç ve koridorlar aynı kalır. `clip-path` desteklemeyen tarayıcıda eski düzen korunur.

[Gerçek oyun ekranı kırpımları](KARSILASTIRMA.webp) · [Yerleşim ve piksel kanıtı](checks.json). İki ölçüde kesilen bölgede 0 → 162 ve 0 → 169 turuncu yazı pikseli, iki komutanın satırı tam, 10 HUD öğesinin konumu ve boyutu birebir, canlı sayaç 03:00 → 02:59. Doğal Android, diğer modlar ve açılış kararma denetimi açık. Canlıya çıkmadı.

Girdi SHA256: `7c8ce8badbd2c22fc9174135bd0a1cfffc70c7f767b7322e0582c0ca4e9d52fe`. Aday: `54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4`. Geri dönüş: bu son HTML yamasını uygulama.

Tekrar: `python apply.py GIRDI.html candidate.html`; `CHROME=/path/to/chromium python capture.py GIRDI.html stock entry`; aynı komutla `candidate.html fixed entry`; `python verify.py`.
