# Astra devralma · 59 minyon görsel onarımı (yalnız kaynak; APK yok)

## Kesin girdi ve çıktı

| | SHA-256 |
|---|---|
| Giriş HTML (ChatGPT M10 adayı) | `11ca4706e78cfb16b174e9d7e84229922678351834e0723ea34e698a4e2d76ad` |
| **Çıkış HTML (entegre edilecek)** | **`8b4465add249cdb6dd7f98554e9d1491fbb6fce31636f64c5de0bdbe307603b1`** (121.566.319 B) |
| Çıkış ZIP (`pkg/index.html` + betikler) | `87f3ebc1c1dc80efc533983540e01b88f5824f885b3bfae38b96a13e7403e26b` (88.992.293 B) |

Girdi zinciri, depoda olduğu gibi:

`FL3 a210e0a4` → `yayin/rc1/rebuild-qa326.sh` → `qa/c55/patch.py` → `qa/fx/patch.py` → `qa/swing/patch.py` (`0372e5c3`) → `qa/swing/m10_rigid_blade.py` (`11ca4706`)

## Üretim (bayt bayt tekrarlanabilir)

Her betik giriş SHA'sını kontrol eder. Yanlış girişte durur.

```
cd qa/m59-sweep
python3 rigid_weapons.py  m10.html a1.html   # 8a4b7a2d…  M21 M34 M40 silah rijitliği
python3 m07_sharpen.py    a1.html  a2.html   # ccacd281…  M07 atlas netliği
python3 m29_walk_tone.py  a2.html  a3.html   # bcd51b2b…  M29 yürüyüş tonu
python3 m58_walk_tone.py  a3.html  aday.html # 8b4465ad…  M58 yürüyüş tonu
```

Gereken: Python 3, Pillow (WebP), numpy. Üretilen WebP'ler kayıpsız ve Pillow sürümüne göre bayt farkı verebilir. O durumda sonuç SHA'sı yerine `sweep.cjs` regresyonuyla doğrula.

## Entegrasyon notları

- **Yalnız çizim:** dokunulan yerler `weightsAt()` içindeki tek kural ile M21/M34/M40 rig'lerindeki `afRigidW` işareti, ayrıca M07 için 6, M29 için 1, M58 için 1 gömülü WebP.
- **Dokunulmayanlar:** savaş motoru, hasar, menzil, yetenek, ekonomi, hesap, online ve modlar.
- **Bellek ve maliyet:** atlas boyutları aynı, ek çizim yok, ek bellek yok. Kaynak +59 KB.
- **Paketleme:** APK imzası Astra'da. Aynı `com.arenaforgepro.game.v326test` imzasıyla paketlenmeli.

## Kabul testi (koşuldu, tekrar gerekmez)

`RESULT.md` sonuçları:
- 740 ve 800 genişlikte 59 minyon deterministik koşuldu.
- Yalnız M07, M21, M29, M34, M40 ve M58 değişti.
- Mekanik fark 0, sayfa hatası 0.

Entegrasyon sonrası tek kontrol:

```
node qa/m59-sweep/sweep.cjs aday.html OUT M07,M21,M29,M34,M40,M58 800
```

## Geri dönüş

Herhangi bir adımın girdisini kullanmak yeterli. Tam geri dönüş için `11ca4706` kullanılır.

## Açık hatalar (bu işte çözülmedi)

| Kimlik | Minyon | Kusur | Not |
|---|---|---|---|
| M59-OPEN-1 | M11 Dövüş Ustası (`af37_dovus_ustasi`) | İlk taramada sopa ucunda dağınık ve parçalı kareler görüldü (saldırı ve özel saldırı) | Silah rijitliği denendi; sopa tamamen parçalandı, geri alındı. Olası neden (ölçülmedi): sopa boyası rig silah çizgisi `w[].p` ile örtüşmüyor. Rig verisinin düzeltilmesi gerekiyor. |
| M59-OPEN-2 | M13 Elit Kadın Savaşçı (`af37_elit_kadin_savasci`) | İlk taramada balta ağzı bazı karelerde elden ayrılıp esniyordu | Rijitlik denendi; ağız yayılıp çiftlendi, geri alındı. Olası neden (ölçülmedi): başlık dairesi `c/cr` ağız çizimiyle uyuşmuyor. Rig verisinin düzeltilmesi gerekiyor. |
| M59-OPEN-3 | M07 Toprak Yarıcı | Netlik arttı ama ayrıntı sınırlı | Özgün tasarımın 256 hücreli kare seti yok. Drive'daki A03 farklı tasarım. Yeni sanat gerekiyor. |

## Drive (özel klasör)

Klasör: `Arena_M59_Gorsel_Onarim_8b4465ad`

| Dosya | Durum |
|---|---|
| `m59_kaynak_yamalar_8b4465ad.tgz` (betikler + README) | yüklendi, indirilip SHA doğrulandı |
| M07, M21, M34, M40, M58 önce/sonra GIF | yüklendi, boyutlar eşleşti |
| `M29_once_sonra.gif` (7,9 MB) | **yüklenmedi: Drive kotası dolu** |
| ZIP `part00`…`part13` (6,5 MB parçalar) | **yalnız part00–part04 yüklendi; part05–part13 Drive kotası dolduğu için yüklenmedi** |

ZIP parça SHA-256 değerleri:

```
part00 e32945321532018064c170104c5c40f18f82997936b1c9cc2a0e368052e08125
part01 c4121f00e25f4535c9bc2490050486f484444d3cdc535b420fb1cf41b0b98b31
part02 c10ca37e68107a95c11556574e4aed9372ce7f0af84c13c6c4d38fdcb79a0753
part03 6d51ae1d93a31818a8247fb3ff660b4ab67114381e49bd49cb22447977ca1ffa
part04 eb9bc29ceb23bc8e1389f05ef00547416b6a9be4811fd02fcfcd5e32f44736e3
part05 1a0a0ce947effc6b0b30fd435c984a7a3f5adbb2ee5176f55b1c1c4256a2a0fd
part06 7c594907e2b0cce01a21ce06776cb3fbf96293b8e8de58356c52ff45840c461e
part07 3cbd78b5adc88f3a47964e2788aadeb20ad7c896c9643e36bd52289dcf2ffa12
part08 37c84a5f82705219b4c1a791a5fd489059d1bbecffc3fcfd13798054822903ea
part09 11f92960f5e6edb160ff59f141064cb31a4cb5696127c77a6a47b91306ec8940
part10 a21b852d59d1578a2c561746a7c6fd7a774b290d7332457c9b34af5bc94e3326
part11 88a3ed419ea3adb079dc38b29ac04de49cb7ecb478fd859750c7cbd8ae98ba93
part12 5695139cda1bdd5e66e26c2301e724b6862715280960eb58d9dfdce22381214f
part13 a48ad1068180184a56123e73c099f7cf42324048cb4a2879c4d145e1d08349cf
```

Birleştirme: `cat Arena_M59_Gorsel_Onarim_8b4465ad.zip.part* > a.zip && sha256sum a.zip`.

Tam yedek yoksa: FL3 Drive parçaları ve depodaki betik zinciri çıkışı bayt bayt yeniden üretir.

### Eksik parçaların yeniden üretimi

Yükleme, Drive kotası dolduğu için kullanıcı kararıyla durduruldu. Drive'daki hiçbir yedek silinmedi.

1. Yukarıdaki betik zinciriyle `aday.html` üret ve SHA-256'sının `8b4465ad…` olduğunu doğrula.
2. Paket: `pkg/index.html` + `pkg/SHA256.txt` + bu klasördeki betikler ve `README.md`.
3. Paketle ve böl: `zip -9 -r Arena_M59_Gorsel_Onarim_8b4465ad.zip pkg && split -b 6500000 -d -a 2 Arena_M59_Gorsel_Onarim_8b4465ad.zip Arena_M59_Gorsel_Onarim_8b4465ad.zip.part`

ZIP içindeki zaman damgaları yüzünden yeniden üretilen ZIP ve parçalar yukarıdaki parça SHA'larıyla bayt bayt aynı olmayabilir. Bu yüzden Drive'daki part00–04 yeni parçalarla karıştırılmamalı. Kesin doğrulama ölçütü `index.html` SHA-256 değeridir.

## Not · M07 yüksek çözünürlük ihtiyacı

M07 Toprak Yarıcı'nın gerçek ayrıntısı için özgün tasarımın (kambur köstebek, sırtında bomba ve dinamit, başta gözlük) yeni bir kare setine ihtiyaç var:
- 256 px hücre: idle, walk, attack, hurt ve death için 8'er kare; ayrıca earth-fbx yetenek kareleri.
- Mevcut netleştirme geçici bir iyileştirmedir.
- Drive'daki A03 seti farklı bir tasarım olduğu için kullanılmamalı.
