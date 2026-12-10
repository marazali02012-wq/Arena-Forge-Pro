# A10 Kırık Saat Efendisi — Stok hareket ve görsel devir

**Çizim yapılmadı ve oyun değişmedi.** Exact V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, Chromium Canvas 2D ve ağ kapalı misafir araması. Yalnız geçici QA kancası gerçek `drawFrame` çağrısını belgeliyor. Doğal maç, fiziksel cihaz veya WebGL kabulü değil.

## Ölçüm
İki genişlik (740×360, 800×360), iki takım yönü ve üç koridorda her bir durum 12 kez denetlendi. 16 ms motor adımlı kontrol; stok gerçek çizici, gerçek normal isabet ve gerçek hasar. Ana yürüyüş penceresi 75 adımda F0–F5; ek 120 adımlı koşu her 12 senaryoda F0–F7'yi verdi.

| Durum | Gerçek atlas kareleri | Çizim örneği | Nominal yükselme | Alfa çekirdek altı → koridor merkezi |
|---|---|---:|---:|---:|
| Yürüme/süzülme | F0–F7 | 1440 | 9,95–10,78 CSS px | 5,60–8,25 CSS px |
| Normal saldırı | F0–F7 | 480 | 9,95–10,78 CSS px | 5,28–7,91 CSS px |
| Hasar tepkisi | yalnız F0 | 48 | 9,95–10,78 CSS px | 6,99–7,57 CSS px |

`hover=.17 × bodyCSS`, üç koridor sırasıyla 58,545 / 60,984 / 63,423 body CSS px. Çizim çıpası koridor merkezinde kaldı: 0,00 px ayrım. Son sütun, gerçek çağrı çıpası + uygulanmış ölçek ve kaynak WebP hücresindeki alfa ≥64 sınırından türetildi; ekran segmentasyonu veya fiziksel ayak teması ölçümü değil. Ayrı gölge, pasif alt efektler ve düşük alfa saçağı ölçüye katılmaz.
- Her normal senaryoda bir gerçek isabet: hedef 3000→2976. Hasar kontrolünde A10 iki gerçek isabet aldı: 3000→2956. Bunlar yalnız fixture sonuçlarıdır, yeni denge rakamı önerisi değildir.
- Hasarda stok normal minyon çizici ilk 47 ms'de **HURT F0** seçiyor. Atlas dosyasında 8 kare olması, F1–F7'nin sıradan savaş darbesinde oynatıldığını göstermez. Özel Saat Alanı, mezar/ölüm, doğal maç, yoğunluk ve Android/WebGL bu koşuda ölçülmedi.

## Gözle denetim ve çizimin sözleşmesi
- Sol yön master, dost sağa/rakip sola doğru gerçek ayna. Figürün altı sivri, ayak basmıyor. Yerle temas eden bot, iniş izi, gövdeye yapışık gölge veya zıplama eklenmemeli. İki yönde zemin izdüşümü sabit, görsel gövde ondan ayrı.
- Özgün silüet: ince mor merkez, bronz/parçalı saat çemberi ve boşluk, iki asılı el/pençe görünümlü parça. Ayrı elde tutulan kılıç/asa doğrulanmadı. Yeni ekipman ekleme; saat halkası, yüz ve ellerin kenarlarını kendi çiziminde birbirinden ayır.
- F3–F4'te öndeki el/parça çözülerek öne çıkıyor; yakın rakip ve parlak normal atış çekirdeği F3'te o elin dış sınırını kapatabiliyor. Yürümede temiz pozda görünüm daha okunaklı. Stok saldırı alfa ön kenarı 19,24–35,20 CSS px; yürüyüş 20,50–25,97. Bu görsel taşma, mekanik menzil değildir. Yeni çizimde belirgin el uzanışını çerçevede, atış efektini ayrı oyun katmanında koru; parıltıyla silüeti gizleme.
- HURT F0'da (-22) stok hasar yazısı baş/çember üstüne biniyor; görsel taslakta bu yazı/FX çizilmemeli. Tek görünür hasar karesi küçük ama ayırt edilebilir ters tepki olmalı; anahattı kırma, zemine indirme, büyük titreşim ekleme.

İki çözünürlük karşılaştırması, 24 stok kaynak hücresi görseli, ölçüm JSON'u ve tekrar betikleri ektedir. Hiçbir A01–A16 üretim görseli kabul edilmedi.
