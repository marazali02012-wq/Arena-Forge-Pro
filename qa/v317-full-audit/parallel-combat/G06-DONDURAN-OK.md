# G06 — M03 Donduran Ok görünür atış ve iki el pozu

**RED:** Stok exact V320’de Donduran Ok olayı ve 12 HP + 2,8 sn yavaşlatma çalışıyordu; uçan ok görünmüyordu. v2.97 genel çizim temizliği özel `scout_arrow` efektini boş bir fonksiyona çevirmişti. Ayrıca özel faz M03 iki-el yay hazırlığına girmiyordu.

**İzole aday:** Yalnız M03 özel hazırlık/atış fazına var olan yay pozu uygulanır; gerçek özel atış olayı mevcut standart ok çizimini buz rengiyle kullanır. Ok mevcut yay pivotundan çıkar; yeni varlık, sarı çizgi, ayrı mekanik mermi veya başka kartlara efekt eklenmedi. Normal saldırılar ve hasar/yavaşlatma işlemi değiştirilmedi. Ağdan serileştirilmiş efektlerde yeni sahip eşlemesi yok; canlı uzaktan çizim bu adayla kabul edilmedi.

**Test:** 740×360 ve 800×360, iki takım yönü, orta koridor, eş seed ve 40ms adım. 440 eş mekanik kayıt (hasar, HP/konum, RNG, normal ok olayları, özel zaman ve yavaşlatma). Her vakada 11,36 sn gerçek atış; stok 0, aday 9 karede yalnız bir özel ok ve ilk kare yay pivot farkı 0 CSS px; 11,72 sn gerçek isabet, 12 HP ve 2,8 sn yavaşlatma. Arka el-yay tutan el mesafesi bırakmadan bir kare önce 29,46 → 16,00 CSS px; bu çekme pozunu kanıtlar, bağımsız kiriş dokusu iddiası değildir. Dört önce/sonra kare çifti gözle incelendi. Fiziksel Android/WebGL ve canlı PvP açık.

Aday HTML SHA256 `d708e4ce52391a949e084f8c02e1049e9d2760647a758d1862c75d8904f0766b`. Geri dönüş: aday üretim adımını atla ve stok exact V320’yi kullan. Entegrasyon dalı ve yayın değiştirilmedi.

`python g06-special-patch.py v320.html candidate.html`, doğrulayıcıyı kaynak ve adayda ayrı çalıştır, ardından `python g06-special-compare.py stock-output candidate-output`.

[Özel Drive önce/sonra](https://drive.google.com/file/d/1yniHSppM1uoJX6jpH9oBMYBEbAE0Fbn5/view), SHA256 `ce53fcbc14b58ca86f4b0934aa290194241dc229a6b0edb370cb5ac12c656cc1` geri okundu. [Stok RED](https://drive.google.com/file/d/1weSeHgNEdXU7uvALCnn8Wsl_sF1dVaDo/view).
