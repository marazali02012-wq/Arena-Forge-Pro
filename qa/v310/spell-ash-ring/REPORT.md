# Arena Forge Pro V310 · Kül Çemberi (ru_wall) kalıcı alanı

- Deney dalı `experiment/v310-simple-fx-cleanup`; taban `d8d1719de51bd24c36e33f1d658488f360a3dd91`. Önceki exact HTML `7e27b52b4db87efa04da57d6dd12dc557b529ba9a7e6fafce573963e9e246b15`. Yeni exact HTML `39e35e66e65a347803243b1c763b546f18872943894933397c9ae77bcce6aa6e`. Ürün `restart/v310-original-baseline` aynı: `e19bc23033c7a80d22f2b4ec084283a6674b4b91`.
- Yalnız zemin çizimi ve görsel kimlik kaydı. Hasar, menzil, cooldown, zaman, portal, karakterler, FBX, HUD, diğer büyüler ve boss efektleri değişmiyor. Normal oyun/ana/canlı/Play/APK/AAB yok.

## X10, kök neden ve karar
İlk turuncu patlama güçlü ve okunur. Sonrasında gerçek etki 6 veya 9 saniye sürse de kullanılan `af332DrawZones` bütün alanlara aynı zayıflayan kesik konturu çiziyordu. 1) Konturu kalınlaştırmak hâlâ düz çizgi, 2) ilk patlamayı döndürmek sürekli yeniden isabet ediyormuş gibi ve birimleri örter, 3) kısa patlamayı koru ve alçak, kırık bazaltla kor ateşini etkin alan kadar çiz. V1'in fazla beyaz yuvarlak parçaları okuma testinde elendi. V2'nin ayak hizasındaki koyu bazalt ve kıvrımlı közleri seçildi. İyi olan ilk hazırlık ve patlama aynen bırakıldı.

Yalnız gerçek `ru_wall` alan nesnesi WeakSet ile işaretlenir; başka büyü, aynı renk/türden Gece Kanadı Sv7 olsa bile geçmez. İki grafik ayarında bir görüntü çizimi/aktif alan. Blender 4.3.2 Cycles 24 örnek, alfa WebP 8×210×103; normalde 14, düşükte 7 atlas karesi/sn. 58.128 bayt WebP ve yaklaşık 676 KiB açılmış RGBA (ölçülen fiziksel FPS/GPU belleği değil). Yüklenmezse aynı orijinal kesik kontur geri gelir. `render.py`+`atlas.py` ile üretilen WebP, saklanan atlasla birebir SHA eş; `patch.py` tam önceki HTML'den byte-byte aynı yeni adayı kurar.

Tasarım ilkesi için [Riot Games VFX okunurluğu](https://www.riotgames.com/en/artedu/visual-effects), koridor ve fantezi dili için [Nordeus Heroic](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/); görüntü/kod/ses kopyalanmadı.

## TEST · RED · Görsel denetim
- **46 eşli senaryo, 11.776 eşli motor adımı, 4.174 eşli gerçek Canvas çizimi**; 690 başlangıç sprite çizimi ve diğer büyüde 112 orijinal kontur çizimi eşleşti.
- Gerçek `af327Cast` (oyun büyü yükleri ve Sv1/4/7 kuralları), `af327Resolve`, 40 ms `tick` ve Canvas. 740×360/800×360; iki taraf, üç koridor, normal/düşük; içeride/kenarda/dışarıda, başka koridor/dost, alana girip çıkan, iki aynı anda ve Gece Kanadı ayrı. Süre boyunca bütün motor adımları karşılaştırıldı; sahne çizimleri sık örneklendi ve video sahnesi kesintisiz çizildi. Kontrollü figürler ve saat, tam maç değil. [Karşılaştırma](COMPARE.json), [normal gerçek kareler](NORMAL.webp), [düşük grafik gerçek kareler](LOW.webp).
- Çizim hazır uyarısı ve ilk patlama aynı. Sv4 orta koridor 0,32 sn yeni zemin, 0,52 sn ilk güçlü patlama, 2,52 sn giren hedefe gerçek hasar, 6,32 son etkin kare, 6,36 sn son doz ve görüntü kalktı. Ünitelerin silüetleri/vuruş göstergeleri zeminin üstünde. Düşük ayar iki alanda 6,36 sn yalnız ikincisi var, 9,40 sn ikisi de yok.
- İşaret kaldırma RED: canlı hasar nesnesi var ama yeni görsel çizim gelmediği için test kaldı. Bozuk atlas gerçek geri dönüş testi geçti; 111 inline JS syntax. `run.sh` yerel yineleme.
- Sırada **Alev Geri Tepmesi (ru_wave)** gerçek isabet/yanma; güçlü hazırlık, ortak yanma ve mekanik korunarak denetlenecek. Gece Kanadı'nın kendi alanı, M03–M59 normal yürüyüş/darbe ve fiziksel Android/tam maç/online ayrı açık. Geri dönüş yalnız `spell-ash-ring/patch.py` adımını atlamaktır.
