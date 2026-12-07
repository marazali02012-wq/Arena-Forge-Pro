# V311 · Donuk saldırı görünümü ve Mızrak Ustası pilotu

**Kök neden (bu testte görülen):** Vuruş zamanı, hasar ve el kemiği ilerliyor. WebGL kullanılamayınca ortak 2B yedek çizici gövde resmini tek parça döndürüyor; kol ve el resmini kemikten hareket ettirmiyor. V310 ve V311'de aynı 2B koşulda yeniden üretildi. WebGL ile iki sürüm de iskeletli yolu çalıştırdı. V311'de iki takım yönünde yedi farklı mevcut minyon incelendi. Bu, fiziksel telefonda WebGL'nin neden değişmiş olabileceğinin veya 59 minyonun ayrı ayrı bozuk olduğunun kanıtı değil. Test 2B'yi bilinçli zorladı; düşük grafik ayarının kendisinin WebGL'yi kapattığı sonucu çıkarılmadı.

**Kimlik düzeltmesi:** Bir önceki rapordaki Mızrak Ustası/Işık Okçusu yedek çizim gözlemi, oyun kadrosunda olmayan iki anahtarla oluşturulmuş test nesneleri içindi. Böyle anahtarlar artık bu testte reddediliyor. Gerçek Mızrak Ustası `af37_dovus_ustasi_ii`, kendi resmi ve iskeleti mevcut. Bu sürümde “Işık Okçusu” yok; Işık Şifacısı başka bir karttır.

**Pilot çözüm:** Mızrak Ustası'nın özgün atlası kullanılır. 2B'ye düşerse kol ayrı çizilir, el ile mızrak tek parça beraber oynar, şaft bacak katmanına girip bükülmez. Kesimler sadece bir kez hazırlanır ve tekrar kullanılır. Başka kartın görseli, WebGL yolu, gerçek vuruş mesafesi, hasar ve zamanlama değiştirilmedi. Tüm minyonlara ortak maske uygulanmadı: farklı kol, kalkan ve cüppe biçimleri bu yolu risksiz paylaşmıyor.

**Doğrulama:** Chromium 151, 740×360; V310 ve V311 2B/WebGL ayrımı, iki takım ve üç koridorda 6 Mızrak Ustası karşılaştırması, iki tam motor maçı (Arena, Kule) ve [görüntü denetimi](before-after.jpg). Kontrollü karşılaştırmada isabet, hareket ve can aynı. Vuruş karesinde Canvas'ın gerçekten çizdiği el, gövdeye yapıştırılmış konumun önüne geçti. Fiziksel Android/FPS ve tüm kadronun görsel kabulü açık. Play'e gönderilmedi.

### Tekrar

Önce önceki adayları oluştur: V310 tam kaynak `index.html` (SHA256 `98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b`), [bir önceki V311 adayı](../roster-footwork/README.md) `roster.html`.

```sh
python3 apply.py roster.html spear-arm.html
export B=/path/to/chromium LOW=1 WIDTH=740
node fixture.cjs roster.html spear-before
NO_CAP=1 node fixture.cjs spear-arm.html arm-verify
NO_CAP=1 LANE=1 node fixture.cjs spear-arm.html arm-hand
NO_CAP=1 LANE=1 node fixture.cjs index.html arm-old-2d
NO_CAP=1 LANE=1 RENDER_GL=1 node fixture.cjs index.html arm-old-gl
NO_CAP=1 LANE=1 RENDER_GL=1 node fixture.cjs roster.html arm-new-gl
NO_CAP=1 LANE=1 TYPES=af37_kilicli_asker,af37_agir_zirhli,af37_cuce_savasci,af37_buz_sovalyesi,af37_golge_avcisi,af37_dovus_ustasi_ii,af37_orman_okcu node fixture.cjs roster.html arm-current-2d
node ../combat-readability/test.cjs spear-arm.html arm-full tower:51150:14 arena:51150:14
python3 verify.py .
```
