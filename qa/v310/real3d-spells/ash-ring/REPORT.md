# V310 Ruul — Kül Çemberi

Yalnız 5 kahramanın 25 büyüsü, `experiment/v310-real3d-effects`. Taban `8b127a91affd7a79ca9e83e8d99659f7ec75cf11`. Ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91`, canlı/Play, karakterler, HUD ve diğer büyüler değişmedi.

- **Önce:** Özgün kısa patlama oynuyor; kalıcı kısım zemindeki renk dolgusu ve kesik 2B çizgi. Güçlü patlama aynen bırakıldı. Yalnız Kül Çemberi'nin kesik çizgisi, yeni geometri çizilebildiğinde değiştirildi; merkezdeki zemin işareti duruyor.
- **3B:** Yönlü ışık alan 23/15 kırık bazalt parçası, sıcak yarıklar, kıvrılan alev dilleri ve katı köz parçaları. Normal 750, düşük 402 üçgen (sakin düşük modda 360). İlk yarım saniye yükselip sonra alçalır; görünür son kısım gerçek alanla birlikte söner. Harita/karakter dokusu veya yeni atlas yok.
- **Kök neden ve seçim:** Kalıcı eski çizginin derinliği ve olay sonrasındaki okunurluğu sınırlı. Yeni 2B şerit aynı sorunu taşır; merkeze yüksek sürekli alev doldurmak minyonu saklar. Çevrede parçalı gerçek geometri ve açık merkez seçildi. [Riot görsel efekt ilkeleri](https://www.riotgames.com/en/artedu/visual-effects) ile oynanışta silüet/etki alanı önceliği, [Heroic Magic Duel resmi tanıtımı](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) ile arena bağlamı incelendi; dış varlık kullanılmadı.
- **Mekanik:** Native `zone` kimliği ve merkezi, `r=.12`, aynı koridorda düşmana; Seviye 1 taban 12 DPS/6 sn, 4 taban 17 DPS, 7 **9 sn**. Seviye çarpanı, kalkan, bağışıklık, hasar tıkı ve süre koduna dokunulmadı. Gece Kanadı'nın başka yanma alanına ek 3B çizim yok.
- **Geri dönüş:** Tek ortak WebGL kopyası; GPU yoksa, bağlam koparsa veya aynı karede kopya hatası olursa mevcut çizgi geri gelir. Geri alma: `python patch.py new.html undone.html --reverse` önceki HTML'yi birebir geri kurar. Aday HTML SHA256 `c926ed8271af9a584c03ac9d4736d53217ba6f19c1cfe86bd049b2b1a4cf18a8` önceki `31b532f96adb63aeeeb3541d059f50d03f76aef7dfc5aa30a481bde90dc82a52`.
- Bu ölçüm kontrollü gerçek yerel Chromium oyun döngüsü ve normal/düşük çizim karşılaştırmasıdır. Fiziksel Android, canlı sunucu ve kullanıcı görsel kabulü değildir.

## Kanıt
- Normal 28, düşük 28 eşli senaryo (iki taraf, üç koridor, 740 ve 800); toplam 15.232 motor adımı, 3.360 çizim adımı. 816 eski açılış çizimi aynı kaldı. 2.272 yeni alan çizimi, aynı karede iki etkin alanla 30 örnek ve tek birleştirme. Kenarın içindeki düşman hasar aldı, dışındakiler / başka koridor / dost ve portallar korunmuş. Boş alan, ölüm, kalkan ve bağışıklık, eşzamanlı rakip alan/meteor ve seçili başka büyü ile karşılaştırıldı.
- [Eşli matris](COMPARE.jsonl), [normal oyun kareleri](NORMAL.webp), [düşük grafik kareleri](LOW.webp), [geri dönüş](FALLBACK-COMPARE.log), [önceki büyü denetimi](PRIOR.log), [mesh](MESH.log), [sözdizimi](SYNTAX.log).
- Sırada yalnız Ruul'un **Alev Geri Tepmesi** (`ru_wave`); gerçek portal ve native alan etkisi korunacak.

- Karma kesinti ilk çapraz kıyasında test yakalayıcısı değişebilir DOT nesnesini referans olarak tuttu. Anlık kopya ve aynı yoğunlukta eski/yeni 48 adımlı tekrar ile fark giderildi; aday kaynak ve oyun döngüsü değişmedi. Eski ve aday görsel kanıtta açılış, alan, bitiş; video normal ve düşük grafik teslimi ayrıdır.
