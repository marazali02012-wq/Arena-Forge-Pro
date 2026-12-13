# 59 minyon toplu görsel onarım · Silah rijitliği (G1–G6 tarama)

Özel HTML bu depoya yazılmaz. Burada aday üretim tarifi, kanıt aracı ve sonuçlar var.

## Kaynak zinciri

`FL3 a210e0a4…` → `yayin/rc1/rebuild-qa326.sh` → `qa/c55/patch.py` → `qa/fx/patch.py` → `qa/swing/patch.py` (`0372e5c3…`) → `qa/swing/m10_rigid_blade.py` (**`11ca4706e78cfb16b174e9d7e84229922678351834e0723ea34e698a4e2d76ad`**, ChatGPT M10 adayı) → **`rigid_weapons.py`** → aday

**Aday SHA-256:** `9a69c2cac0051214e7f137f7ee6bc06bc8fa13e0654b18d3e33bddf9098683b5`

```
python3 qa/m59-sweep/rigid_weapons.py m10.html aday.html   # giriş hash kapısı + yerleşik ters kontrol
```

## Kök neden (kanıtlı)

AF321 2D deri ağında `weightsAt()` silaha yalnız ince bir şerit verir (`it.r` + 3 px yumuşak geçiş). Rig'deki başlık dairesi `it.c/it.cr` (asa küresi, balta ağzı, mızrak ucu, namlu) hiç ağırlıklandırılmaz. Şeridin dışında kalan boyalı silah pikselleri CHEST, ROOT veya SH kemiğine bağlanır. Saldırıda el dönünce sap bükülür, başlık elden kopar ya da esner.

- `probe.js` içindeki `__skinProbe`, her üçgenin dinlenme haline göre gerilmesini ölçer (medyana göre >2.2 gerilme, <.4 sıkışma veya ters dönme). Sorunlu minyonlarda silah üçgenleri kırmızı çıkar: `Mxx-heat-*.png`.
- M12 ağırlık dökümü: mızrak çizgisi üzerindeki nokta WP=12'ye rijit bağlı. (180,100) noktası CHEST'e, (168,222) noktası %57 SH(10) ile WP karışımına bağlı. Bu yüzden mızrak eğiliyor.

## Düzeltme

Bu genel kural ChatGPT'nin M10 kılıç kuralının hemen altına eklenir. M10 kuralı aynen korunur. Kural yalnız `afRigidW` işareti olan rig'lerde çalışır. Boyalı silah şeridindeki (`r` + pay) ve başlık dairesindeki köşeler, tutan elin WP kemiğine %100 bağlanır. Bacak, baş ve gövde çekirdeğindeki pikseller hariç tutulur.

Bu yamada değişmeyenler: poz, animasyon zamanlaması, atlas, hasar, menzil, yetenek, ekonomi, hesap ve online.

| M | rig | pay | önce → sonra |
|---|---|---|---|
| M11 | af37_dovus_ustasi | 4 | sopa ucu parçalanıyordu → temiz |
| M12 | af37_dovus_ustasi_ii | 5 | mızrak saldırıda eğiliyordu → düz |
| M13 | af37_elit_kadin_savasci | 4 | balta ağzı elden ayrılıp esniyordu → bütün |
| M21 | af37_altin_muhafiz | 3 | kılıç ucunda kopuk parçalar vardı → yok |
| M34 | af37_muhendis_nisanci | 4 | tüfek iki parça/çift görünüyordu → tek, temiz |
| M40 | af37_mavi_buyucu | 4 | asa küresi saptan ayrılıyordu → bütün |

Denenip **geri alınanlar** (daha kötü ya da kazanç yok): M01 M02 M03 M09 M14 M15 M20 M32 M33 M36 M41 M42 M43 M44 M45 M46 M48.

## Test aracı

```
node qa/m59-sweep/sweep.cjs HTML ÇIKIŞ [M01,M02|all] [740|800]
```

- Playwright ile 740/800×360 boyutunda, DPR 2 çalışır.
- `Math.random` tohumlanır, `performance.now` sahte saatle sabitlenir. Aynı kaynak iki kez koşulunca kare kare aynı sonuç verir.
- Her minyon için akış: dost ve düşman, 240 tık savaş, 30 tık sersemleme, ardından ölüm ve mezar.
- Her 2. tıkta yalnız `drawHero` ile tek birim görüntüsü alınır, her 6. tıkta sahne kırpılır.
- Bayraklar: missing, scale, tone, jump, frozen, float, sink, dark, nohit, nospecial, foreign.
- Bayraklar sezgiseldir. Sahne görüntüsüyle doğrulanmadan kusur sayılmaz.

## Regresyon (m10 → aday, deterministik)

Sonuç `RESULT.md` dosyasındadır.

## Açık kalan gerçek konular

- **M07:** atlas düşük çözünürlüklü ve bulanık. Kaynak sanat sınırı; yeniden çizim yapılmadı.
- **sink** bayrakları (M02 M15 M18–M21 M27 M28 M35 M41 M44 M47): tek birim kırpımındaki ölçüm sabit ve sahnede zemin hatası görünmüyor. Kusur sayılmadı.
- **M55 float:** havada süzülen tasarım, gölge halkası var. Kusur sayılmadı.
- **nohit** (M02 M04 M05 M08 M27 M35 M37): test düzeninde yalnız sabit 0.30/0.70 başlangıç ve kapalı AI ile görülüyor. Savaş motoruna dokunulmadı.
- **APK:** aynı imza anahtarı yok, APK üretilmedi. Entegrasyon için bu yama ve hash teslim edilir.
