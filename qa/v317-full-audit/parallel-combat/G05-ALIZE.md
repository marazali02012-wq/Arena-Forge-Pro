# G05 — M05 Alize Bıçaklı atlas ölçeği ve ayak teması

Durum: bu kapsamda yeniden üretilemedi; oyun kaynağına yama yok. Önceki G05 WIP sonuç değildi.

- Exact V320 HTML SHA256: 585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777.
- Chromium Canvas, 740×360 ve 800×360 (DPR 1.5), kontrollü çevrimdışı maç, orta koridor, müttefik yönü, 40ms motor adımı. 112×2 = 224 kare; 14 HP normal isabet ve 13 HP gerçek arka saldırı her iki boyutta. Sıçrama hücum hareketi konumu değiştiriyor; ölçeği değiştirmiyor. Portal kontrolü 39.819/39.819.
- Nominal birim boyutu 48.2328 CSS px sabit. 256 px temel hücrelerde kaynak→ekran piksel oranı 0.21247930, normalize 144 px normal/özel kliplerde 0.37592491; her iki oranın kendi hücre türünde değişmediği doğrulandı. Ayak alt alfa sınırı ve zemin arasında <1.7 CSS px. Test 96+ alfa, toplam silüet, merkez gövde ve çevre piksellerini ayrı sayar; birleşik çizimde çevre pikselleri yalnız hançer maskesi değildir.
- Görülerek denetlenen 16 gerçek savaş kırpımında 46→47 ve 51→52 arasındaki yaklaşık 5–6 CSS px boy farkı, gövdesini alçaltan iki çizilmiş poz. Kısa fark görünür ancak aynı dönüşüm ve yer hizası korunuyor; kamera/atlas yakınlaştırması, düşey zıplama veya kayan taban bulunmadı. El/hançer bağlantısına kapsamlı kabul verilmedi. Rakip yönü, yan koridorlar, başka minyonlar ve gerçek telefon bu kayıtla doğrulanmadı.
- [Özel Drive kare karşılaştırması](https://drive.google.com/file/d/1C8lBZJESebRUeGldlpgkRbacKrvN-_Oa/view), 67.846 bayt ve SHA256 732469e1c7d3b61523cd315cf0f31fea2504ac8c765d66f4e7bed2b8db734818 geri okunup doğrulandı; yalnız dosya sahibi.
- İlk WIP girişimi donmuş API üzerinde hatalı test kancası ve ortam sıfırlaması nedeniyle sayılmadı. Son fixture mevcut Canvas atlasa bağlanan gerçek çizimleri gözler, oyuna kalıcı işlem uygulamaz. Ayrıntılar `G05-SONUC.json`; yeniden üretmek için `g05-verify.py` ve `g05-compare.py`.
