# M34 Mühendis Nişancı · Zırh Delen Mermi
Arena Forge Pro V310 deney dalı `experiment/v310-simple-fx-cleanup`; taban `fb511885c17ee9d07115445f7c228b5d23f1990b` ve HTML `9e1a4444608c5746526b2ed07d58527d34878e621c6652daef551a0eb3865dbb`. Aday SHA256 `b9084d2c704a52b3a1b7de7d3eae8bbabd898b9fcde1f5d379de8e8777c8b5ca`.

## Kök neden, görsel çözüm
V297 ortak temizlikte `ability_bolt` ve `ability_burst` çizimi kapalı; #13 güçlü orijinal çizgi görünür ama zırh teması hafif hedefle ayrışmaz. Orijinal #13 korunur. Yalnız M34'e gerçek cast boyunca ince teal/altın yön izi ve gerçek hasar veya emilen kalkanla tetiklenen, zırhlı hedefte belirgin kırıntı eklenir. Bağışıklıkta yeni temas parlamaz. Zırhı gerçekten delme mantığı (eski .65 katsayısı), hedef önceliği ve normal animasyon aynı; yeni durum veya hasar eklenmedi. M34 dışında aynı eski türleri kullanan çiziciler değişmedi. Adayda bağlantılı gerçek ağ eş istemcisi test edilmedi, olay kayıtları birebir.
 
## Kaynak animasyon
[KayKit Character Animations 1.1, CC0](https://kaylousberg.com/game-assets/character-animations), `Rig_Medium_CombatRanged.fbx` SHA256 `b70e1d5ef64fafaad5c50ca2225c238f33ec9622876014f38478deeb10ee2ba4`. Blender 4.3.2, 30 FPS, `Ranged_1H_Shoot` f1–33. İskelet el hareketi mevcut 2D görünümün omuz/dirseklerine uyarlandı; poz yere/modele dokunmaz. M33 aynı paketin farklı 2H Shoot, M32 Bow Draw/Release kliplerini kullanır. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunabilir isabet için referans, varlık kopyalanmadı.

## Test ve sınır
- Öndeki hafif düşman varken daha gerideki zırhlı UID2 seçildi (250→209); zırhlı yoksa hafif UID6 seçildi. Geçerli iz 41 HP, mevcut .65 zırh delme bayrağı aynı. Kalkan absorpsiyonu, bağışıklık, menzil dışı/yok, ölüm/stün, bariyer, düşük grafik ve normal saldırı ayrı. Dalga ve saha ölçüleri 740×360 / 800×360, iki takım, üç koridor.
- [Mekanik](MECHANICS.txt), [tam çizim](VISUAL_TEST.txt), [kenar görsel testleri](EDGE_VISUAL_TEST.txt), [yakın iki takım karşılaştırması](IMPACT.jpg). Gerçek Canvas videosu 130 kare / 6,50 sn, SHA256 `0c9ca2cadc69d8207cceedccbbfe7981209f66892493dc0fe4acb02fe1f89c5f`; baştan sona decode ve yakın görsel karşılaştırma.
- Play, canlı, aktif ürün HTML ve fiziksel Android/FPS kabulü yok. Geri dönüş: M33 sonrası yama zincirini bitir. Sırada M35 Savaş Mühendisi.
- **40 eşli vaka, 2.484 birebir gerçek oyun adımı.** 34 mekanik vaka, iki tam video senaryosu ve dört tam çizimli kenar durumu. Bağışıklıkta iki takımda yalnız uçuş çizildi, temas çizilmedi; hafif hedef yedeğinde iki takımda da temas vardı. Aktif ürün dalında değişiklik yok.
