# Arena Forge Pro V310 — genel savaş efekti taraması ve M02 siper görseli

## Aktif sahnede doğrulananlar

1. **Ortak emici kalkan çemberi, P0.** `af327DrawFx` fonksiyonu her canlı birime emici kalkanı bitene kadar `af327Ring(... '#8fe3ff' ...)` ile açık mavi ince oval çiziyor. M02 Çelik Siper tank ve arkadaki dosta dört saniyelik emici kalkan verdiği için aynı anda iki çember görülüyordu. Fiziksel kalkan modeli ya da yeni FBX hareketi değil. Bu küçük efekt sürümünce yalnız M02 kaynaklı emilim işaretinde değiştirildi.
2. **Bağışıklık balonu, P1.** Açık dolgu + beyaza yakın oval, gövde ve yüzü birlikte kaplıyor. Kontrollü gerçek savaş çizicisinde bağışıklık durumu etkinleştirilerek görüldü. En iyi çözüm: vuruş anında kısa parlama, sürekli durumda ince omuz/zemin simgesi. Henüz değiştirilmedi.
3. **Yavaşlatma, güçlendirme ve büyüme, P1.** Aynı elips üç ayrı durumu sadece renk değiştirerek anlatıyor. Kontrollü durum örnekleri gerçek oyun çizicisinde işlendi, renkler ölçüldü. Yavaşlatma için ayak çevresinde buz kırıntısı; güçlendirme için üst tarafta kısa rün; büyüme için gövde hareketi ve yerden çıkan kıvılcım ayrı çalışılmalı. Henüz değiştirilmedi.

## Kodda belirlenen, doğal maçta ayrıca tetiklenmesi gerekenler

- **Engelleme, yansıtma, diken, kaçınma:** Renk değiştiren aynı altıgen çizici. Savaş içinde doğru anı ve her tetikleyicinin okunurluğu ayrı denenmeli; global silme yapılmadı.
- **Donma ve köklenme:** Donma gövde etrafında oval, köklenme taban çemberi ve açık çizgiler. Durum mekaniği ve diğer göstergeler korunarak yeniden çizim adayı.
- **Büyü yedek çizicileri:** `AFX.travel` bir varlığı çizemezse yağmur/ok için kısa düz çizgiler ve ışın/meteor için düz çizgi + parlama var. Bunlar kaynakta yedek yol; normal maçta ana görsel olarak kullanıldığı bu testte doğrulanmadı.
- **Portal kalkan yedeği:** `AFX.portalShield` görünüm oluşturamazsa açık mavi oval + dolgu kullanılıyor. Portal ve birim kalkanı ayrı; doğal kalkan basışı ve gerektiğinde varlık-yok regresyonu açık.
- **Kısa kılıç/darbe/şifa işaretleri:** `af263DrawCombatReaction` performans amaçlı kısa çizgi; hepsi kötü sayılmadı. Tehlike işaretleri, isabet ve hazırlık ayrımı korunacak. Üst üste binen örneklerde seçili iyileştirme yapılmalı.
- **Eski M02 `steel_brace`, `steel_wall`, `steel_slam`:** Kaynakta dursalar da temizleyici onları no-op hale getiriyor. Çemberin nedeni olarak sayılmadılar.
- Tam 59 minyon, 25 büyü ve tüm modlar oynanmadı. Bu geniş kaynak taraması ve seçili gerçek çizim testidir; oynamadan “hepsi kötü” veya “düzeldi” denmez.

## M02 uygulaması

Orijinal üç parçalı çelik-mavi fantezi siper, gerçek alfa ile, stabil 2D konuma oturur; yeni çevre çemberi veya 3D gövde yok. Giriş/çıktı baytları tersine denetlendi. 111×224 WebP, 10.640 bayt; her kare bir görüntü çizimi. Emici kalkan sıfırlanır/süresi dolarsa sprite durur. Gösterge yalnız M02'ye bağlanan elverişli emici kalkanlarda görünür; daha güçlü/uzun ayrı kalkan veya görsel hazır değilse orijinal gösterge kalır. Hasar, siper 4 sn ve emme miktarları, takım/dost seçimi ile itiş değişmez. Yeni resim AI ile çizildi, hazır paket kullanılmadı. İş yalnız ayrı QA dalına gider.

- **M02 altın zemin patlaması, P0 sonraki iş:** Vuruş sonrası pozda ön sıranın yüzünü/bedenini örten büyük altın sivri patlama gerçek karede görüldü. Çemberle aynı efekt değil; M02'nin hedefe basılan `AFP298_MAP` zemin atlası girişi `s:1`, ölçeği 1,6, ömrü 0,9 sn. Kısa, alçak ve okunur kalkan vuruş atlasıyla ayrı değiştirilmeli. Bu yamada dokunulmadı.

## Doğrulama ve geri dönüş

740×360, iki takım: her sürümde 260 gerçek savaş adımı. M02 isabet anında eski iki ortak çemberin yerine iki resim çizimi ölçüldü; kalkan emilip tükenince yalnız doğru alıcıdaki görsel durdu. Bitiş 4 saniye; hasar/HP/konum/itme, kalkan miktarı, süre, isabet ve olaylar kare kare aynı. Diğer status örneği iki sürümde aynı altı çember çizdi; M02 dışı kontrol kalkanı dokunulmadı. Eski üç M02 efekt fonksiyonu runtime'da boş doğrulandı. Fiziksel Android, bütün kartlar, bütün modlar ve canlı henüz doğrulanmadı.

M01 → M02 → M02-footing yama zincirini uygula, sonra `python3 qa/v310/m02-ward-vfx/patch-ward.py base.html candidate.html`. `node .../audit.cjs base.html prev base`, `node .../audit.cjs candidate.html next candidate`, `python3 .../compare.py`; Playwright/Chromium gerektirir. Son yamayı uygulamamak geri dönüş yoludur.

### Atlas boyutu ön taraması

`AFP298_MAP` içinde 31 karta bağlı 33 atlas satırı sayıldı. Ölçek, efektin birimin gövde boyuna göre genişliğidir; tek başına sorun kanıtı değildir. Sıradaki yoğunluk testleri: Buz Şövalyesi 2,4×, Ateş Elementali 2,3×, Buz Zurnacısı 2,2×, Ateş Büyücüsü 2×, Lav Golemi 2× ve 3 saniye. Hepsi koddan aday olarak işaretlendi; gözle onaylanmadan değiştirilmez. Altın M02 patlaması ise daha küçük 1,6× olmasına rağmen sahnede gerçekten kapanma oluşturduğundan önce gelir.

- Kesin taban: M02 test dalı commit `e6b6a2d0d098360186241c75dc8f23d6027ae67e`, HTML SHA-256 `5b855909d9dc058582a42d6f2bf6acf45244f41d9e77a488b4a5b8ec1b270894`. Aday HTML SHA-256 `8382ea9a4ff875cf8780bf50c8a7d802dc47c2a76989b1dc23666db64c105a70`. WebP SHA-256 `e56dcf3d88c761b6ea9ce99fb7d573e68cf75f1f127605660ec0151c706d4b2a`.
