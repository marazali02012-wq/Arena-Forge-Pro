# 59 minyon toplu görsel onarım (G1–G6)

Özel HTML bu depoya yazılmaz. Burada kanıt aracı, aday üretim tarifi ve sonuçlar var.

## Kaynak zinciri

Yamalar sırayla uygulanır. Her betik giriş hash'ini kontrol eder ve sonraki betik bir öncekinin çıktısını girdi alır.

| Adım | Betik | Çıkış SHA-256 |
|---|---|---|
| ChatGPT M10 adayı (giriş) | `qa/swing/m10_rigid_blade.py` | `11ca4706e78cfb16b174e9d7e84229922678351834e0723ea34e698a4e2d76ad` |
| 1 · silah rijitliği M21 M34 M40 | `rigid_weapons.py` (+ `rigid_weapons.json`) | `8a4b7a2d4b2ae402c8f4350ced7b24d932581d3aed945644d5f005ba2540ee49` |
| 2 · M07 atlas netliği | `m07_sharpen.py` | `ccacd2814e582dafe39b6efe7f4f09012200f7cfc76d9a4de1e15c2cf5422552` |
| 3 · M29 yürüyüş tonu | `m29_walk_tone.py` | `bcd51b2b56a2b3a08198c2ba324ee0cadca3c6804f5c46adb9e24093a88c9923` |
| 4 · M58 yürüyüş tonu | `m58_walk_tone.py` | **`8b4465add249cdb6dd7f98554e9d1491fbb6fce31636f64c5de0bdbe307603b1`** (son aday) |

```
python3 rigid_weapons.py  m10.html a1.html
python3 m07_sharpen.py    a1.html  a2.html
python3 m29_walk_tone.py  a2.html  a3.html
python3 m58_walk_tone.py  a3.html  aday.html
```

Geri dönüş: istenen adımın girdisini kullanmak yeterli. `rigid_weapons.py` ayrıca yerleşik ters kontrol yapar.

## Düzeltilen minyonlar (6)

| M | Kusur | Kök neden | Düzeltme | Ölçüm |
|---|---|---|---|---|
| M21 Altın Muhafız | kılıç ucunda kopuk parçalar | `weightsAt()` silah şeridi ince; boyalı bıçak pikselleri gövde ve bacak kemiğine bağlı | silah bölgesi tutan elin WP kemiğine rijit | silah üçgen gerilmesi temiz |
| M34 Mühendis Nişancı | tüfek eğilip "W" gibi kırılıyor | aynı | aynı | tek düz namlu |
| M40 Mavi Büyücü | asa saptan kırılıyor, küre ayrılıyor | aynı (başlık dairesi `c/cr` hiç ağırlıklanmıyor) | aynı | düz sap |
| M07 Toprak Yarıcı | bulanık kaynak | 256 hücreli diğer afn minyonların aksine 80 px hücre; ~47 px figür sahnede ~3 kat büyütülüyor | 6 atlasta saydama renk taşıma, ardından hafif unsharp (r .7, %80); alfa bayt bayt aynı, kayıpsız WebP, boyut aynı | oyun içi kenar kontrastı 110 karede ×1.32 (min 1.30) |
| M29 Kök Titanı | yürü↔dur renk sıçraması | `afA02Atlas` yürüyüş hücreleri (8–15) soluk: doygunluk .39, diğer durumlar .50–.56 | idle Lab ortalama/sapmasına tek global renk aktarımı | yürüyüş .567 / idle .552, parlaklık eşit |
| M58 Gece Yırtıcısı | yürüyüşte mor sönüp mavi-gri oluyor | dört ayaklı yürüyüş atlası soluk: .31, diğer durumlar .40–.46 | aynı yöntem | yürüyüş tonu idle ile eşit |

Ek bellek, ek çizim ve ek atlas yok. Kaynak boyutu +59 KB (kayıpsız WebP).

## Denenip geri alınanlar

- **M11, M12, M13:** silah rijitliği tam boy karelerde daha kötü sonuç verdi. M11 sopası parçalandı, M13 balta ağzı yayıldı, M12'de kazanç yok. Önceki commit'teki kabul yanlıştı, geri alındı.
- **Kazanç yok ya da daha kötü:** M01 M02 M03 M09 M14 M15 M20 M32 M33 M36 M41 M42 M43 M44 M45 M46 M48.
- **M07 atlasını 2 kat büyütme:** kazanç çok küçük, atlas belleği 4 kat. C55 bütçesine göre reddedildi.
- **A03 yüksek çözünürlüklü M07 karesi (Drive):** farklı tasarım (dik duruş, fener). Özgün tasarımı korumak için kullanılmadı.

## Test aracı

```
node sweep.cjs HTML ÇIKIŞ [M01,M02|all] [740|800]     # ZOOM=1 ile kare kare PNG
```

- Playwright ile çalışır, DPR 2.
- `Math.random` tohumlanır, `performance.now` sahte saatle sabitlenir. Aynı kaynak iki kez koşulunca kare kare aynı sonuç verir.
- Her minyon için akış: dost ve düşman, 240 tık savaş, 30 tık sersemleme, ardından ölüm ve mezar.
- Ölçülenler: kutu, parlaklık, doygunluk, koyu saçak, ayak teması; triangle stretch ısı haritası.
- Bayraklar sezgiseldir. Sahne görüntüsüyle doğrulanmadan kusur sayılmaz.

## Regresyon

Sonuç `RESULT.md` dosyasındadır.

## Açık kalan gerçek konular

- **M11 (M59-OPEN-1) ve M13 (M59-OPEN-2):** silah deformasyonu açık; ayrıntı `DEVIR_ASTRA.md` dosyasında.
- **M07:** netlik arttı ama gerçek detay için özgün tasarımın yüksek çözünürlüklü kare seti gerekiyor. Yalnız tek bir stok poz var.
- **sink** bayrakları (M02 M15 M18–M21 M27 M28 M35 M41 M44 M47): tek birim kırpımında sabit ölçüm; sahnede zemin hatası görünmüyor.
- **M55 float:** havada süzülen tasarım, kusur değil.
- **M08** gizlenme ve **M06/M07** dalış ile tünel: kayıp kareler yetenek gereği.
- **M58** yetenek sırasında tek birim kırpımında boş görünüyor; sahnede çiziliyor.
- **APK:** aynı imza anahtarı yok, APK üretilmedi. Son entegrasyon Astra'da.
