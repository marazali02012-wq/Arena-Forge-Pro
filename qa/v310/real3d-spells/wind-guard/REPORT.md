# Arena Forge Pro V310 · Gerçek 3B büyü pilotu: Rüzgâr Siperi

Kapsam **yalnız büyü efektleri**. Temiz ürün kaynağı `e19bc23033c7a80d22f2b4ec084283a6674b4b91`, doğrulanan HTML SHA256 `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`. Önceki basit efekt deneme dalı taban alınmadı ve onaylı sayılmadı. Sadece `experiment/v310-real3d-effects` için bir pilot; karakter gövdesi/animasyonları, diğer efektler, giriş/HUD, ana ürün, canlı ve Play değişmedi.

## Tasarım

Eski kayıtta büyünün portalda başlayan sanatı görülüyor; minyonlar ise tek karede uzakta beliriyor ve itiş yönünü bağlayan bir görüntü yok. Yalnız büyük bir ışık halkası veya yeni bir sprite atlası yeni talebi karşılamaz. Sürekli 3B alan da bu kısa etkide oyuncuyu yanıltır. Seçilen yöntem: gerçek hareket güzergâhında ilerleyen, ışıkta dönen ve tek seferde dağılan 3B helisel rüzgâr kanatları. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunurluk ilkesi ve [Heroic duyurusu](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) tür referansıdır; varlık kopyalanmadı.

- Ayırılmış WebGL yüzeyi, anlık üçgen geometri, yüz normalleri, yönlü ışık ve dönme; **hazır doku/PNG/atlas yok**. Düşük ayar 588 üçgen ve %60 çizim çözünürlüğü, normal 1.200 üçgen ve %90. Kontrol/savaş mantığı mevcut 2D yüzeyde kalır; efekt çıktısı savaş karesine bir defa bindirilir. Bunlar fiziksel cihaz FPS ölçümü değildir.
- `af327Push` değişmedi. Yalnız gerçek `va_storm` çağrısının öncesi ve sonrası okunur. Aynı konumda kalan birim yeni yol üretmez. Güzergâh, gerçekten yer değiştiren birimlerin koridor ve x konumlarından gelir; boş koridor için yeni rüzgâr çizilmez. İlk portal çizimi ve sersemletme korunur. 7. seviyenin gerçek itişi 0,30 dünya birimi; Sv1/Sv4 0,20.
- Motor kararı aynen: bağışıklık ve tam emilim canı korusa da birim gerçekten itildiyse rüzgâr görünebilir; ölen ve yerinden oynamayan engel yol üretmez. Sv4+ sersemletme mevcut kurallardadır. WebGL yoksa eski oyun çizimi devam eder; bu pilot yeni bağımlılık/harici ağ/FBX veya yeni hasar kurmaz.

## Test ve geri dönüş

`sh run.sh ORIGINAL_INDEX` kontrollü gerçek Chromium savaş motorunu 40 ms'lik adımlarla kullanır; `B`, `NODE_PATH`, Pillow ve FFmpeg gerekir. Çevrim içi maç veya fiziksel Android testi değildir. Dosya düzeyinde geri dönüş: temiz ürün HTML'sini kullan veya yalnız bu yamayı atla. `scope.py` dört kanca ve ayrı render kodu kaldırıldığında exact tabana döner.

İlk denetimde test sürücüsü büyü çağrısından önceki dizilimi doğrudan mutlak itiş ile kıyasladı. [İlk ölçümün başarısız kaydı](HARNESS-SNAPSHOT-INITIAL.log) saklandı. Yerleşim motoru itiş öncesi konumu ayrıca düzeltebildiğinden, test artık gerçek `af327Push` çağrısının giriş ve çıkışını kaydediyor; oyun kodu veya sonuç bu hata için değiştirilmedi.

Ayrıca ilk otomatik ekran geçişinde 800 px tarayıcıya geçildikten hemen sonra doğal oyun tuvali 740 px olarak okunabildi ([ilk ölçüm](HARNESS-RESIZE-INITIAL.log)). Test sürücüsü artık oyunun kendi yerleşiminin yeni ölçüyü aldığını bekliyor. Motorun yerleşim kodu değiştirilmedi. İlk ağır ve geniş, yelken gibi duran 3B geometri görsel karşılaştırmada elendi; kullanılan aday açık merkezli helisel şeritlerdir.

## Sonuç

- [52 eşli koşu](COMPARE.json), 2.080 gerçek motor adımı, 1.480 ortak çizim adımı, 750 değişmeyen eski portal efekt çağrısı, 624 yeni WebGL bileşimi. 740×360 ve 800×360, normal/düşük, iki takım, üç koridor, Sv1/4/7. Kalkan, bağışıklık, ölü hedef, yerinden oynamayan engel, boş koridor ve yıkık portal ayrı. Yer değiştirme, güç, can, sersemleme, portal, önceki efekt çağrıları ve kadraj geometrisi oyun izinde eş.
- [Normal kareler](NORMAL.webp) ve [düşük kareler](LOW.webp) gerçek oyundan; yeni 3B dalga itişe eşlik ederken eski portal başlangıcı duruyor. Önce/sonra karelerinde belirgin piksel farkı sadece dalga zamanında, başlangıç ve sönmüş örneklerde yok.
- [WebGL yok](FALLBACK.log): 0 yeni bileşim, aynı oynanış izi; eski ve geri dönüş görüntüleri beş karede ayrı incelendi, en büyük ortalama kanal farkı 0,331/255 (piksel piksel aynılık iddia edilmiyor). [Çalışırken bağlam kaybı ve geri gelişi](LOSS.log): Chromium gerçek WEBGL_lose_context uzantısıyla geçici kayıp ve geri dönüş; mekanikler değişmedi, efekt geri geldi. [RED](RED.log) itiş kaydı kaldırılınca beklenen sonucu geçmiyor; 111 gömülü JS kontrolü geçti.
- WebGL testleri Chromium SwiftShader'da yapıldı, fiziksel Android veya canlı FPS onayı değildir. Aday HTML SHA256 `f741481d47b26e5f934dfd7303c664ea362a389965081d497209ae6d632160bd`. Pilotu bütün büyülerin bittiği ya da görselin kullanıcıca onaylandığı şeklinde yorumlama.
