# A06 Ateş Elementali — birleşik QA kabulü (12.12.2026)

Kullanıcının 8,5/10 yeterlilik eşiğiyle ayrı QA adayı kabul edildi; puan görsel değerlendirmedir, nesnel ölçüm değildir. Dört kareli yürüyüşte küçük tutukluk kabul edildi. A01–A05 korunur. R1.2 kapsamında ASSET-GATE, mesafeye bağlı faz, gerçek hasara bağlı poz, A/B ve bayt eş geri dönüş kullanıldı.

- Girdi SHA256: f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9.
- Birleşik A04+A05+A06 çıktı SHA256: ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604. Yerel iki üretim byte-exact, geri dönüş exact.
- 20 kare RGBA atlas SHA256: 4fc3b765c27d4f967525d68392a06ee5dae6782d1424f578d13033d9da904ad7. Manifest SHA256: 7d430fcc163e5b8df8f7014a8250ac9229154923c2c509c90547aca3e769e7a8. Yerel draw.js SHA256: 37d591dde12c47ebd7bf34ec653b89c50f41dd6b6a6973555967af194cdb57d8.
- Kontrollü Canvas A/B: 800x360 rakip orta koridor yürüyüş+normal 161/161, alt koridor portal kenarı ölüm 66/66, 740x360 dost üst koridor özel+yanma 78/78. Toplam 305/305. Önceki 33 özel adım tekrar kapsandığı için toplama ikinci kez eklenmedi. JS/motor hatası 0.
- Normal yumruklar 28+28 HP, ikisi de gerçek isabet adımında kare 10. Alev Dalgası üç hedefe 14'er HP, ardından her hedefe 5 HP yanma; 2 sn sonra yanma temiz. Özel kare 14 gerçek hasar adımında. Ölüm pasifi en yakın üç hedefe 14'er HP, dördüncü hedef ve diğer koridor etkilenmedi. Mezar taşı oluşturuldu ve temizlendi.
- İlk genişletilmiş taban testinde yanma kaydının döngüsel JSON nesnesi hata verdi. İlkel alanları kaydeden gözlem koduyla yanma tekrar çalıştırıldı; normal/ölüm izlerinde dots boş ve yeni kayıtlarla birebir eş.
- Tam bot maçı: kontrollü başlangıç elinde A06, gerçek kart komutu, 9 geçerli hamle, 1 A06 oynandı, 58.5 oyun saniyesinde portal zaferi. 328 çizim kaydında idle/walk/normal/special/hurt, JS/motor hatası 0.
- Kurulum: python build.py A05.html A06_Atlas.png manifest.json ADAY.html. Atlas ve manifest özel Drive paketinden alınır. Yerel builder, draw.js, QA programları, izler ve görsel ekranlar pakette.
- Özel Drive / Faz 28 / 04: A06_Nihai_QA.zip, 2.773.380 bayt, SHA256 605dcf78a5d56917f98ff8c11a0e7c326c39e7643eae512220bd58a7219aef77. Drive metadata eşleşti.
- Sınırlar: Fiziksel Android, WebGL ve canlı PvP bu turda doğrulanmadı. Tüm takım/koridor permütasyonları ve bağımsız ayak kayması ölçümü yapılmadı. Üretim builder, Android HTML, main, ortak entegrasyon dalı, canlı ve Play değişmedi. Sıradaki A07 Buz Elementali.
