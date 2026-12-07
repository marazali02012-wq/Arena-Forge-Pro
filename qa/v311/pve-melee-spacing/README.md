# Arena Forge Pro V311 · Yakın dövüşte temas mesafesi

Kule, Gökyüzü, Yankı ve Hikâye modlarında karşılıklı gelen sıradan yakın dövüşçülere daha önce Arena'da kullanılan hareket mesafesi uygulandı. Menzil/hasar artırılmadı. Hedef arkadaysa, birim havadaysa, özel geçiş, bariyer, klon, boss (Yankı'nın farklı boss işareti dahil), online veya lonca durumunda yeni PvE kuralı devreye girmez. Sıçrama/teleport ve portal yaklaşma kuralları ayrıca değiştirilmedi.

**Kök neden:** Hareket mesafesi denetimi Arena/Düello ile sınırlıydı. Kule örneğinde iki birim birbirinin içine doğru hamle yaparken vuruyordu. Adım animasyonuna dokunmak bunu çözmez; doğrudan vuruş menzilini artırmak dengeyi değiştirir. Seçilen yaklaşım, normal vuruş menzilinin altında dar bir tampon ve zaten bu tampona bağlı kısa görsel hamle.

**Kanıt:** Dört mod ve üç koridorda, iki takım yönünde 24 kontrollü Kılıçlı Asker eşleşmesi daha ayrı durdu; hepsinde isabet ve kalan can aynıydı. 60 kapsam dışı karşılaştırmanın yaklaşımı değişmedi. Düşük ayar 740×360 kontrolünde boss, farklı Yankı boss işareti, uçan birim, arka hedef, özel durum, başka koridor ve online istisnaları korundu (kontrollü fixture, gerçek online testi değil). [Kule ekranı aynı test anında önce/sonra](tower-before-after.jpg). Ayak kayması, portal önü kalabalığı, fiziksel Android ve Play yayını bu çalışmanın kapsamında değil.

İlk denemede paralel Chromium çalıştırılırken renderer kapandı ve iki maç sayfayı açamadı. Bunlar başarı sayılmadı. Red team denetiminde Yankı Celladı'nın yalnızca `_af205Boss` ile de işaretlenebildiği görüldü ve istisnaya eklendi. Son aday maç sonuçları `results.json` dosyasında.

## Tekrar çalıştırma

Önce [okunurluk adımından](../combat-readability/README.md) oluşan `readability.html` dosyasını kullan:

```sh
python3 apply.py readability.html candidate.html
echo 'c49e8dce28f80b85754f8ffeb0d36d45069311b0406aa6658fcb9f13941a4def  candidate.html' | sha256sum -c
export B=/path/to/chromium
node fixture.cjs readability.html before
node fixture.cjs candidate.html after
LOW=1 WIDTH=740 node boundary.cjs candidate.html boundary
node ../combat-readability/test.cjs candidate.html full echo:51150:14 tower:51150:14 campaign:51150:1 sky:51150:14 arena:51150:14 flag:51150:14 boss:51150:14 dark:51150:14 secret:51150:14
python3 verify.py heroic-before/result.json heroic-after/result.json full/51150
```

Geri dönüş: bu adımın `apply.py` dosyasını kullanmadan önceki okunurluk adayına dön. Ana dal ve canlı servis değiştirilmedi.
