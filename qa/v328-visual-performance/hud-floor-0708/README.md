# V328 · 07.08 HUD küçük yama ve minyon kapıları

Exact temiz R4 SHA-256 `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`. Oyun değil: ayrı kaynak adayları. Önceki telefon videosunda üst koridor yazı/hasar/portal kalabalığı gözlenmişti; bu kontrollü nedenin telefondaki aynı olayı yarattığı doğrulanmadı.

## Can çubuğu geçici üst sınır uyumsuzluğu

Yerleştirici soldan sağa yumuşatılan x merkezini kullanarak bölgesel tabanı seçiyor; çizici aynı barı o x’te boyuyor ama tabanı ham merkezden yeniden hesaplıyor. HUD güvenlik bölgesinin kenarını geçince yerleştirici y64 hesaplıyor; stok çizicide çubuk y100’e taşınıp zaten y100’de duran komutan çubuğuyla örtüşüyor. Tek değişiklik: çizici floor sorusunu da çizdiği merkezden soruyor. Hiçbir sayı, can, hasar yazısı veya isim kaldırılmıyor.

`node hud-floor.test.cjs R4.html`: **16/24**, sekiz sınır çakışması. `python hud-floor.py R4.html proof.html`, ardından `node hud-floor.test.cjs proof.html`: **24/24**; iki yön, iki takım, 740/800; gerçek bölge içi taban korunur. Exact kaynak fonksiyonları + kontrollü HUD/CSS alanı + mock Canvas komutları, gerçek oyun karesi değil. SHA-256 `e8c05bb3cccc5d1956fa6e18be05becd88b4d4cbf2194e176fab191fdeb726ff`; tek ifade, ters exact. Hasar yazısı çarpışma verisi doğru çizilen çubuk konumuyla güncellenir; koşul gerçek savaşta ayrıca ölçülecek.

## Altı grup

- **M03:** dört bake hakkı dolu 8 kaynak örneğinde, sıcak ayrık yay katmanlarıyla özel Canvas çizimine geçiş doğru, el/ok <0,30 CSS px. Soğuk parçalar + ortak parça hakkı doluysa göğüs-tek-parça fallback 8,81 px, ilgili stok 6,60 px: önceki aday bu şartta güvenli değil. Hazır/izinli özel fallback kapısı olmadan alma.
- **M12:** 2.264 görünür piksel ayrıştırması nötr RGBA/inverse birebir, fakat bağımsız sağ silah rigid maskesi bot bağlantısı 1→26–30 model px açılıyor. İki darbe için eksiksiz ayrı mızrak, öndeki parmak ve bot örtme plakası gerekir. Yama RED.
- **M28:** canlı 3 sn lav havuzu, yeni 20/40 efekt stok FIFO'da tek sheet24 görselini silse de hasar sürüyor. Kuyruk önceliği başka geçerli görseli erken sildi: RED. Sadece görünmeyen aktif havuzu çizen, mevcut efekt kimliğine bakan ayrı fixture, 72 geçerli/144 geçersiz senaryoda çift çizim ve süresi dolmuş havuz 0; FIFO/içerik aynı. Sıralama, yoğun maliyet ve çevrimiçi rakip renderı bekliyor. JSON SHA öneki `e886c263`. Fizik ve ödül değişmedi.
- **M38:** normal saldırı melee. Özel görünen sheet19 gövde/lane çıkışı tasarım, devre dışı eski scout_arrow değil. İki yön kontrollü exact kaynak: ilk/ikinci hedef 19/12,6 hasar, ikinci +.10sn, tek impact/kristal. Olmayan normal mermiye yama yok.
- **AFX:** 256 ek `spell/pulse/resolved/hit/portal/draw/clear` testinde 2.852 çizim komutu ve kuyruk aynı; boş filtre korumalı sürüm 4.096→1.584 çağrı. Tarayıcı FPS/RAM değil. Geniş alias cache RED, başka optimize eklenmedi. Makbuz SHA `a60753771d1b2e163a015905c295ad7356ec5a484246b7c1f210b74ce395a22d`.
- **M53:** 168 exact kaynak, iki rakip/üç koridor/iki genişlik/iki yön; listedeki ilk değil yakın geçerli rakip seçildi. Atış öncesi ölüm/çıkışta yeni hedef, sonrasında etki diğer rakibe aktarılmıyor. Yetenek doğrudan HP düşürmüyor. Gerçek önceki tek hedefli 34 kare ayrı; doğal iki-hedefli maç henüz yok. SHA `79006ca9a3a9b9216f6dd3046f1060acb78e4e8eda3eea5b14478395fc16a0ab`.

Oyun, aktif 25 büyü, Android, Drive, canlı ve Play değiştirilmedi. 59 tam görsel kabul yapılmadı.
