# Faz 28 entegrasyonu

| Bölüm | İçerik |
| --- | --- |
| [Yayın QA kaydı](RELEASE-QA-2026-12-11.md) | Aday, test sonuçları, paket ve yayın engelleri |
| [Dört koltuklu Kolosus](colossus-four-seat/README.md) | Oda, bağlantı, saha ve boss testleri |
| [Kolosus turnuvası](kolosus-tournament/README.md) | Dört katılımcılı 1v1 eşleşmeler, bağımsız sonuç, profil ve kupa defteri |
| [Denetim arşivi](evidence/README.md) | Önceki adayların hash, teslim ve regresyon kayıtları |

## İlk bağımsız Faz 28 adayı

**HTML SHA-256** `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`

Faz 28, V320 tabanlı doğrulanmış ortak geliştirme zinciridir. `3431e70d…` daha eski Faz 25 ödül kaydı sürümüdür. Drive ZIP’i açılarak `3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63` HTML hash’i doğrulandı. Faz 26 `a371fe8b…`, Faz 27 `30124655…`, Faz 28 `c6d1b0db…`. 122 uzak dalın uç commitleri ve Android HTML blob’ları tarandı. `recovery/v317-full-audit`, yedi `parallel/` ve beş `sol/` aynı Android blob’unda. Bu nedenle özel kurucu ve gerçek savaş kanıtları esas alındı. Faz 28 sonrası `sol/v317-62-a03-art` `4cbf61ad…` ve `sol/v317-62-a03-motion` `eea0ada6…` ayrı çizim adaylarıdır. İkinci adayın 3.744 eş mekanik adımı dalında kayıtlı. Yeni görünüm kabulü açık.

| Aktarım | Özel Cloud kanıtı |
|---|---|
| M01 yer teması ve saldırı pozu | Mesafe fazı korundu. Basan ayak dünya konumunu tutuyor, gövde daha az ileri uzanıyor ve arkadaki grup üyesinin pozu geriye açılıyor. 658 eşli motor örneği, Yan Yana ve mezar dahil. 800 orta koridorda ölçülen sabit basış sapması 2,33 px → 0,000003 px. En kötü yürüyüş örneği 1,34 → 1,64 px. İlk vuruş çevresinde grup içi en dar baş ayrımı 9,97 → 18,49 px. Kılıç kabzası ve el kemiği arasındaki sapma 0,00001 px altında. |
| G02 çizim ve simülasyon sırası | Faz 28’de 6/6 → 0/6 çizim kaynaklı dizi mutasyonu, 456 eş adım. Özgün 88/89 açık. |
| G03 Kolosus katmanları | Önceden Canvas’ta doğrulanan yakın temas sırası WebGL/Canvas’a taşındı. SwiftShader testinde 28 karede Ağır Zırhlı → Taş Kolosus → M01. Dev ölçeği korundu. 29 eş motor örneği. |
| G05–G08 | Toprak Yarıcı kazma çıpası, Orman Okçusu zorlanmış WebGL→Canvas geçişi, Gece Yırtıcısı yürüyüş üst çıpası, Yankı İstilası ve Lonca bağlamında portal sınırında gerçek öldürücü hasar. Beş eşli vaka, 341 örnekte HP/konum/isabet eşit. Her iki sınır vakasında kaybolan mezar 0→1. A03 gömülürken beceri etiketi görünür hâle geldi. Doğal maçta ayrıca incelenecek. |
| G09 hasar metni | 16 minyon, 740/800, iki koridor. Kask ve canlı can şeridi kutusu kesişimi 169→0, 298/298 sayı çizimi korundu. 102 eş motor örneği. |

Son bütünleşik HTML aynı özel Cloud’da M01, iki yoğun portal vakası ve Kolosus’ta benzer tabanla 207 eşli motor örneği verdi. Doğal dokuz mod, canlı PvP, fiziksel Android ve insan görsel kabulü açık. M02’ye geçilmedi. Güvenlik, ödül ve Android’de dal kanıtı olan diğer ayrı yamalar bu aday için yeniden kabul edilmiş sayılmaz. `parallel/v317-systems` Sefer tekrar ekranı yaması Faz 28’e ayrı uygulandı. Önceki doğal vaka burada zaferle başladığından kayıp→zafer akışı doğrulanamadı ve adayın dışında bırakıldı.

## Kurma ve geri dönüş

Özel Faz 28 kaynak `base.html` için `prepare_pair.py` kullanılır. Bu dizindeki `build.py BASE.html ADAY.html` aynı hash’i üretir. `parts.py join index.html Arena-Faz28-Integration-part-*.zip` ile üç ZIP’ten birebir HTML geri kurulur. Tek tek SHA-256 kapıları ve geri dönüş kontrolü var. Ortak Faz 28’e dönmek için özgün `base.html` kullanılır. Bu dalda yalnız kurucular ve QA kodu var. HTML, atlas ve videolar özel Drive arşivinde.

Sıradaki kabul: Son hash’te A03 kazma etiketi ve M01 yürüyüşteki aykırı basış karesini doğal maçta incele. Ardından Sefer kayıp→tekrar→zaferi Faz 28’de yeniden üret, doğrulanırsa `parallel/v317-systems` yamasını ayrı adımda taşı. Donanım Android ve dokuz mod regresyonundan sonra ortak işaretçiyi ilerlet.

## Özel teslim

- HTML ZIP parçaları 22.000.615, 22.000.615 ve 19.486.451 bayt. Drive’daki üç SHA-256 yerel dosyalarla eş. [Parça 1](https://drive.google.com/file/d/1yUO-9uxbpMvBClgaUm9swoGjC_dPTyzF/view) · [Parça 2](https://drive.google.com/file/d/13PMfQ3H56aP4MYwVIrP0gDOsz4PJD41t/view) · [Parça 3](https://drive.google.com/file/d/1dgY2SB5yUEW7HV586DCv3p6dRYdDF2VQ/view)
- 15 eşli savaş videosu, 88 pozlu M01 atlası, izler, kare öncelikleri, 122 dallık envanter ve kurucular. ZIP CRC temiz, Drive SHA-256 `079a5d7a26d8adc049149d48c406cd48d6c80b08d93bece0399287f8cef38701` yerel arşivle eş. [Özel kanıt arşivi](https://drive.google.com/file/d/1tMQG4Xdb6o1cAtD1_uou8RRwgHXwDEhf/view)
