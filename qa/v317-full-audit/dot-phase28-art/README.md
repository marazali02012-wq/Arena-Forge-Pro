# Faz 28 · savaş görsel denetimi (ayrı QA dalı)
 
Taban Git: `0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b`. Özel ortak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`. Komut merkezi AGENTS.md, Oyun Geliştirme R1/R1.1/R1.2 ve exact Phase 28 README okundu. Bu dalda yalnız yeniden üretilebilir QA kodu ve sonuç özeti var. Oyun, atlas ve kullanıcıya özel kanıt Git'e eklenmedi.

- **BATCH-RENDER / BATCH-VISUAL-QA: KISMİ.** Var olan `visual_batch_audit.py` yöntemini exact yeni hash'te yeniden koştuk. Sentetik 5/5 kontrol. 59 kartlık listeden 23 kimlik, 119 atlas dosyası, 124 durum grubu, 1.212 kayıtlı kare. Boş kare 0; 15 kare inceleme adayı: 6 hücre kenarı, 2 metadata farkı, 7 büyük alfa-pozu farkı. Oluşturulan temas sayfası gözle incelendi: iki ölüm kapanışı ve parçalanan Saat Efendisi gibi bazı küçük örtüşmeler hareketin doğal sonucu olabilir. Alize'nin 6 kenar taşması kayıtlı alfa kutusuna dayanır; bire bir savaşta kırpma olduğunu tek başına kanıtlamaz. A09/A11 saldırı farkları doğal oyun testine ayrılan uyarılardır, yeni görsel kabul değildir.
- **RIG-CACHE: MEVCUT KOD, ÖLÇÜM AÇIK.** Atlas görselleri kimlik başına Map'te, skin/texture verileri WeakMap'te. 35 sayısal poz kaydı, 23 atlas kimliğiyle ayrık; birleşim 58. Orman Okçusu bu iki listede yok, ayrı yay/Canvas çizim yolu var. Alt kümeler tüm 59 minyonun animasyonunun doğrulanması değildir. `inventory.json` A01–A16 için kaynak rotası ve açıkları kaydeder; A10 Kırık Saat Efendisi, Altın Nöbet adlı ayrı yetenekle karıştırılmadı.
- **A14 / tutuş + kalkan: KISMİ.** Exact Faz 28'de 9 önceki test çıpası eşleşti; kodda eski kalkan, ön kol matrisi ve render yolu var. Önceki 3e2… (Faz 28 değil) 84× kontrollü sahne ve 13.860 adım: kalkan/önkol vekil sapması 0 px, kılıç/önkol en çok 0,496 CSS px. 740 dost ve 800 rakip doğal ölçekteki eski karelerde emilim altıgeni baş ve fiziksel kalkanı kısmen kapatıyor; sol el/kılıç küçük pozlarda ayrışmıyor. Matrix sonucu piksel düzeyinde tutuş kabulü değildir. Bu bulgu yeni Faz 28 savaş testi diye sunulmaz. Opaklık veya yeni katman yaması uygulanmadı.
- **A03 / önceki adaylar:** `14d99fe` Motion kurucusu exact `c6d1b0db…` tabanına bağlı; 72 kontrollü karşılaşma / 3.744 eşli adım, oyuncu arayüzünden doğal A03 kullanımı değil. Yetkili `53ed2e47…` ZIP'in 29 PNG karesi, manifest/GIF hashleri ve CRC yolları doğrulanabilir. Eski kurucunun ikinci exact `b87f93cc…` referans PNG'si ZIP'te ve erişilebilir aramada bulunmadı. Stok referans farklı hash, ikame edilmedi. Özel GIF'in gövdeli kareleri önceki uyumsuzluk nedeniyle dışarıda kaldı. Exact Faz 28 doğal savaş kapısı ayrı.
- **Geri dönüş ve kapsam:** Oyun dosyalarını değiştirmeden ortak HTML aynı SHA-256'da kalır. QA dosyalarını atlayınca test gözlemcisi oyuna girmez. Ana dal/entegrasyon/canlı/Play değişmedi. Kullanıcı sırası ve 0/16 insan görsel kabulü korunur. Gerçek WebGL/Android açık.

## Tekrar
```sh
python visual-batch.py --self-test
python visual-batch.py PRIVATE_PHASE28.html OUT_BATCH
python rig-inventory.py PRIVATE_PHASE28.html OUT_BATCH/report.json inventory.json
python natural-a03.py PRIVATE_PHASE28.html PRIVATE_EVIDENCE
```

Son komut yalnız yerel Chromium; A03 içeren test hesabı set edilir, kart gerçek DOM sürüklemesiyle bırakılır. Sonrasına minyon, isabet, fase veya adım zorlaması yapılmaz. A03 label, zemin ve mevcut hasar çizimi okunur; doğal PvP, çapraz oyuncu veya fiziksel cihaz sonucu değildir. Dar kapsamlı gerçek koşu ve RED, NATURAL-RESULT.md içindedir.
