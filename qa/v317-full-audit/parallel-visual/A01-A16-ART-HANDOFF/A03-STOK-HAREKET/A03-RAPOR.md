# A03 Toprak Yarıcı · stok ayak, pençe ve M07 gerçek isabet denetimi

**Yeni çizim, retouch, GIF, oyun dosyası değişikliği veya yayın yok.** Exact V320 SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Ağ kapalı Chromium Canvas 2D oyun motorunda 16 ms kontrollü adım. Başlangıç birimleri/konumları QA tarafından kuruldu; saldırı, isabet, HP ve çizilen kare motor tarafından oluştu. Bu doğal tam maç veya cihaz ölçümü değil.

## Ölçülen hareket
740×360 ve 800×360; iki takım, üç koridor, üç senaryo: **36 senaryo, 3.180 hedef çizimi**. Takım yönleri mevcut sol master'a göre doğru aynalandı. Stok temel atlas 320×160, 80 px kare, 4×2; `hover=0`, CSS gövde boyu üst/orta/altta 72,38/75,40/78,01 px.

| Durum | Çizim | Motorun seçtiği dosya ve kare | Gerçek olay |
|---|---:|---|---|
| Yürüme | 2.280 | temel atlas F0–F7 | isabet yok |
| Normal saldırı | 828 | ayrı M07 atlası F0–F23, temel atak çizimi 0 | 12 senaryoda ikişer gerçek −31 HP; hedef 3000→2938 |
| Hasar | 72 | temel HURT yalnız F0 | 12 senaryoda ikişer gerçek −21 HP; A03 3000→2958 |

- Tam **24 isabetin 24'ünde M07 F9** çizildi; ilk ve ikinci gerçek HP farkları ayrı kayıtta. Sekiz karelik temel attack sheet tek başına stok savaş duruşunu tarif etmez. `m07-fbx-earth/earth-fbx.webp` içeriği **640×400, 80 px hücreler**, dekode SHA256 `1e09fad0195941adea3e7b13408795c4f32725452b06d7eaf9655e0344aa11bc`. Stokta hazırlık 0–8, normal toparlanma 9–23; farklı `24–29` özel hazırlık aralığı bu testin dışında.
- Zemin pençe/ayak altının ölçümü, gerçek çizim koordinatı + seçili kaynağın alfa ≥64 sınırı ve o kaynağın ölçek/çıpasından hesaplandı. Y pozitif aşağı: yürüyüşte en alt çekirdek bazı karelerde koridor izdüşümünü 0,00–1,59 CSS px geçiyor; normal M07 ve HURT F0'da 0,00 px. Bu gerçek ayak kemikleri/temas sürtünmesi ölçümü değil; pençe ve eteğin alt alfa izi bir arada.
- İki ölçekte gerçek savaş karelerinde yüz/kısa burun, ağır kahverengi gövde, iri kazıcı ön pençeler ve küçük alt tabanlar görüldü. Eldeki silah doğrulanmadı; kavisli arka alet silüeti sırt arkasında kalıyor. M07 F9'daki ön pençe/alt gövde tepede altın zemin etkisi ve rakip tarafından kısmen örtülüyor. HURT F0'da görünen parlak kılıç rakibe ait; A03'e ayrı silah ekleme gerekçesi değil.
- M07 isabet karesinde yüz ve pençe kenarları eldeki 80 px kaynak ve sahne parlaması nedeniyle yumuşuyor. Çizim devir şartı: göz/burun hattını zırhtan ayır; kazıcı pençeyi omuz/gövdeye yığma; yere basan alt tabanı, iri ön kol ile arka ekipman aralığını iki takım yönünde okunur tut. Etkiyi sprite içine çizme; gerçek hasar/menzil, gövde boyu, FPS veya fiziksel zıplama iddiası değişmez.

**Açık:** Toprak Çıkışı tünel, çıkış, özel hasar; ölüm ve mezar; doğal kalabalık maç; WebGL ve fiziksel Android. Yeni sanat veya yayın kabulü yok.
