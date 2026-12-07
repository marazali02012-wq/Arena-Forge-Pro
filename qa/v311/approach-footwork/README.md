# V311 · Vuruşa yaklaşırken son adım

Taban: `255fb4c916f150e1a77cb9b7a37d74ca70c67e22`. Aday SHA256: `29913518e767971aac2cd970ca77d316e86f999c03823154ddac0ec177436bc1`.

**Kök neden:** Görüntü kodu, yaklaşan yakın dövüşçünün vuruşa hazırlanacağını tahmin edip `eng` işaretini erken açıyor. Karakter konum olarak hâlâ ilerlerken 2B çizici bacak katmanlarını kapatıyordu. Bu sırada gövde ilerliyor ama son adımlar düz sprite olarak kayıyordu. Aday, gerçek temas işaretini kullanır. Gerçek duruş/sersemlik koşulu korunur. WebGL çizim başarısız olduğunda kullanılan 2B sıra, aynı adım ağırlığını kaybetmez. Bu değişiklikte yürüyüş hızı, pozisyon, menzil, hedefleme, animasyon iskeleti, görsel varlık veya hasar tablosu değiştirilmedi. Teknik referans: [Epic, hareket hızıyla adım eşlemesi](https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine); Unreal kodu veya varlığı alınmadı.

**Test:** Chromium 151, 740×360 düşük ayar ve doğrudan 2B yol. İki takım yönü ve üç koridorda 18 kontrollü önce/sonra kıyası. Kılıçlı Asker'de 57 ve Cüce Savaşçı'da 63 erken hazırlık karesinde bacak katmanı 0 → 120. Bu, çizici doğrulamasıdır, ayak tabanı yer sabitlemesinin tüm karelerde kusursuz olduğu iddiası değildir. Orman Okçusu kontrolünde sorun oluşmadı. Tüm ölçümlerde konum, isabet ve can değerleri aynı. Sıra çizicisi ayrıca gerçek Canvas çağrılarıyla doğrulandı: yürüyüşte gövde + 2 bacak, dururken tek gövde. Kule ve Arena modunda birer motor maçı sonuca ulaştı. [Yakın plan oyun kareleri](approach-before-after.jpg). Fiziksel Android ve tüm minyonlarda ayak teması açık; APK/AAB ve Play yayını yapılmadı.

**Tekrar:** Önce [PvE temas yaması](../pve-melee-spacing/README.md) ile önceki `candidate.html` dosyasını oluştur, sonra bu dizinde:

```sh
python3 apply.py candidate.html gait.html
export B=/path/to/chromium LOW=1 WIDTH=740
node fixture.cjs candidate.html before
node fixture.cjs gait.html after
node queue.cjs candidate.html queued-before
node queue.cjs gait.html queued-after
node ../combat-readability/test.cjs gait.html full tower:51150:14 arena:51150:14
python3 verify.py heroic-before/result.json heroic-after/result.json full/51150
```
