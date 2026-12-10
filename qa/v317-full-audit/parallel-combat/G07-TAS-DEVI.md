# G07 — Taş Devi, rakip yönü / alt koridor / gecikmeli duruş

Yerel Chromium Canvas, exact V320 ve yalnız QA için Taş Devi'ni var olan kısa duruş adımının dışına alan pozitif kontrol. Bu eski sürüm değil; hatanın tanımlı kök nedenini yalıtır. 740×360 ve 800×360. Önceki ayrı M02 orta koridor kaydı tekrarlanmadı. Oyun kaynağı değiştirilmedi.

- 316 eş mekanik kayıt. Denetimli yürüyüşün 30. adımında duruş; 160 ms görsel örneklem ile stok ayak kayması 0,000033 / 0,000040 CSS px, QA kontrolünde 10,51 / 19,60 CSS px. Her iki ayak birlikte kalkmadı. Ölçüm, oturmuş rig taban noktasına 0,8 px içinde olan iki ardışık örnekte yatay farkın toplamıdır.
- Ayrı normal dövüş adımlarında iki gerçek temas 11,56 ve 13,24 sn; ilk temas çevresinde en az kayan destek noktasının en büyük farkı 0,000006 CSS px altında. Can, vuruş, süre, portal, konum ve RNG eş.
- Dört koşudan 20 yerel ayak kırpımı gözden geçirildi. Taş Devi ayağını kısa kaldırıp geri basıyor; yama olmadığı için mevcut uygulama korundu. GPU/WebGL donanımı yok; yazılımsal geri-dönüş kuralı atlatılmadı. Bu test kalabalık, doğal maç, özel yetenek veya fiziksel Android kabulü değildir.

`python g07-stone-red.py v320.html old.html`; `CHROMIUM=… python g07-stone-verify.py [input] [out]` iki koşu; `python g07-stone-compare.py stock-out old-out`.
[Özel Drive ayak karşılaştırması](https://drive.google.com/file/d/1lyAko4OXU6YN9AjpA5XY-3T87pCEfh6-/view), SHA256 `40f1cdf14a2b3928428f52759d3857c03cfaa1f85ab02910759c757662c57dd9`.
