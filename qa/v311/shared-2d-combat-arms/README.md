# V311 · İskeletli minyonların ortak 2B saldırı çizimi

**Sorun:** WebGL'siz 2B yol, vuruş sırasında gövdeden ayrı kol çizmediği için kemik hareketi görünmüyordu. [Kök neden ve eski/yeni sürüm deneyi](../spear-arm-fallback/README.md). Bu aday önceki Mızrak Ustası pilotunu korur.

**Çözüm:** WebGL için zaten üretilen kemik ağırlıklarından küçük, önbellekli 2B parçalar oluşturulur. Aynı vuruşun kol/ön kol dönüşü kullanılır. Görsel varlıklar veya gerçek saldırı zamanı, isabet, can, konum ve menzil değişmez. Yalnız saldırı anında çizilir; isteğe bağlı WebGL yedeği de saldırı ağırlığını taşır. En fazla 24 karakter parçası saklanır; bir karede en fazla bir yeni parça seti hazırlanır. İlk denemede ayrı ayrı ağırlık hesaplamak ilk karede pahalıydı; sonuçta mevcut rig ağırlıkları tekrar kullanıldı. [MDN: Canvas önbellekleme yaklaşımı](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas).

**59 kartlık denetim:** 35 kart ortak 2B kol çizimine girdi, Mızrak Ustası 1 özel pilot olarak kaldı. 23 kart başka bir atlas çizicisini kullanıyor; mevcut saldırı kareleri piksel düzeyinde değiştiği kontrol edildi. Bu 23 karta yeni kol animasyonu eklenmedi. Bu test tüm kartlarda sahne içinde görsel kalite onayı değil; 59 kartlık çizici/atlas denetimidir.

**Maç ve görsel:** 7 farklı minyon iki takım yönünde önce/sonra (14 eşleşme). Konum, isabet, can ve saldırı evresi aynı. Arena, Kule, Yankı maçları sonuca ulaştı. [Oyundan örnek kareler](before-after.jpg). İlk çizici hazırlığında bilgisayar tarayıcısında p95 4,9 ms, önbellek sıcakken p95 0,3 ms; telefon FPS ölçümü değil. Android ve Play yayını doğrulanmadı.

**FBX:** İncelenen oyun HTML'sinde FBX dosyası yükleyen çağrı veya dosya referansı bulunmadı. Çalışan yollar oyun içi kemik pozları ve önceden çizilmiş atlas kareleri. Bu, dışarıda saklanan FBX'lerin veya önceden FBX'ten dönüştürülmüş kliplerin yokluğu anlamına gelmez; klip→minyon→saldırı bağlantısı ayrı doğrulanmalıdır. Bu yamada FBX eklenmedi.

### Tekrar çalıştırma

Bir önceki [Mızrak Ustası adımını](../spear-arm-fallback/README.md) çalıştırarak `spear-arm.html` üret. Aday SHA256 `b2e1d6bebb957fe5f8e12a13e0d17bbac70e5294d08fbf913bed03ef11b8b28a`.

```sh
python3 apply.py spear-arm.html shared-arm-v2.html
export B=/path/to/chromium LOW=1 WIDTH=740 LANE=1
node fixture.cjs spear-arm.html shared-before
node fixture.cjs shared-arm-v2.html shared-v2
node matrix.cjs shared-arm-v2.html final
node ../combat-readability/test.cjs shared-arm-v2.html shared-full tower:51150:14 arena:51150:14 echo:51150:14
python3 verify.py
```
