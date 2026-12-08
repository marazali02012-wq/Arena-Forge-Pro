# Arena Forge Pro V317 · B04 / Kolosus görünürlüğü

**Dal:** recovery/v317-full-audit. **Önceki kontrol noktası:** a57978871755cda28eaffd1dab54267db23529fa. Bu kaynak yaması bir yayın veya B04 kapanışı değil.

## Kök neden ve onarım
- Gerçek B03 birleşik taban HTML SHA256 `5b75638de369858e9fee7c1663a336153f4d14881d117330f0163cf41c4c875e`. Exact V316 AAB + mevcut B02/B03 builder zincirinden üretildi; önceki yamalar byte düzeyinde korundu.
- V316 inşa biçiminde iki ayrı Kolosus var: tek kişilik PvE gerçek bir Taş Kolosus birimi doğurur; eski çok oyunculu/yerel kontrol hedefi ayrı modelde `modeId=colossus / gameMode=duel` koşulunda yalnız daire ve elmas çizer. Sprite etkin olsa bile hedef çizim yolu hiç çağırmıyor. Sadece varlık yüklemeye çalışmak sorunu çözmez.
- `build.py` yalnız kontrol hedefinin çiziminde mevcut sekiz kareli Taş Kolosus idle atlasını kullanır; bozuk/yüklenmemiş dosyada orijinal kristal kalır. Yeni birim/hitbox, varlık, ağ, maç sonucu, ödül, minyon, hasar, ilerleme ve sayı değişikliği yok. Döngü mevcut maç saatiyle ilerler. Bir birim spawn etmek veya solo yolu kopyalamak hedef/mekanik dengesini değiştirirdi; yapılmadı.
- Aday SHA256 `35afa5ec12af83cc28e994d81d82bf4b6fb154d78982e16ea50b280528b77343`. Bir kaynak çıpası, geri çevrim birebir ve değişen script `node --check` geçti. Geri dönüş: B04 builder adımını atla; önceki HTML hash yukarıda. GitHub'a bütün 82 MB HTML değil yeniden üretilebilir yama eklendi.

## Çalıştırılan testler
- `draw-test.cjs`: taban kırmızı (hazır atlas, **0** atlas çizimi, **1** elmas); aday yeşil (**1** atlas, **0** elmas). Varlık yokken fallback, normal Arena ve solo boss çizim yalıtımı, Canvas save/restore, bar/sayaç ve objektif durumunun değişmemesi geçti. Kontrollü Node testi, tam maç değil.
- `check.py`: tam oyun HTML'i, yalıtılmış Chromium + misafir; mevcut gerçek düello motoru ve yerel Kolosus başlatıcısı doğrudan çağrıldı. İnternet, sunucu ve hesap kullanılmadı. Aynı başlangıç tohumu `317`. 740×360 ve 800×360 iki ölçü, normal zaman; tabanda 0 atlas karesi, adayda sekiz farklı atlas karesi işlendi. Her karşılaştırmada iki portal 39819, üç koridor, objektif 1000/1000 ve 0–0, sayfa hatası yok. İlk araç denemesinde dış kuyruk arayüzü bu çıktıda mevcut değildi; doğru yalıtılmış motor köprüsüne geçildi. Bu durum ağ veya üyelik doğrulaması değildir.
- Gerçek oyun ekranları gözle incelendi. Üst eski, alt aday: [740×360](740-once-sonra.webp), [800×360](800-once-sonra.webp). Standart can/puan göstergeleri ve kart alanı görünür; model koridor ortasında. Bunlar savaş başı kareleri; kalabalık sahada örtüşme veya saldırı animasyonu kabulü değil. [Önce](before.json) · [Sonra](after.json).

## Dört kişilik çevrim içi savaş engeli
- Sunucu kaynak başı `6be25e5bbb3471ef68896626e134787d7fda77de`, `server.js` blob `324d891a17a559e8013bcda0c88279010cd46fa1`: satırlar 70–81 yalnız partySize=2 ve arena/secret/dark/flag; Kolosus battleEnabled=false. 539–575 Kolosus reddi ve tek rakip; 516 yeniden bağlanmada iki koltuk; 388–406 ve 751–761 iki oyunculu final/ödül.
- Exact kuyruk fonksiyonu yalıtılmış Node'da 7 ayrıştırıcı çağrıyla çalıştırıldı: Kolosus 2/4 reddedildi, Arena 4 reddedildi; desteklenen 2 kişilik dört mod kimlik doğrulama aşamasına ulaştı. Canlı sunucu veya dört cihaz testi değil. Yalnız bir yapılandırma değişikliği dört koltuk, takım, yetkili snapshot ve tek ödül güvenliğini sağlamaz. Yerel görsel 2v2 sayılmaz.
- Açık: adayda solo Kolosus doğal tam maç, kontrol hedefinde çatışma anı/puan/sonuç ve yakın silüet, B04 kalan modlarda güncel aday doğal zafer/mağlubiyet/ödül, gerçek dört istemci, fiziksel Android; B02/B03 canlı ve cihaz kabulü de açık. Oyun kaynak tabanı/ana dal/Play/canlı sunucu değiştirilmedi. 
