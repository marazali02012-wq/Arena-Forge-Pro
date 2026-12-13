# Faz 28 — Claude FBX/ayak kilidi: FL1 (atlas minyonları)

Taban: birleşik 326 `3becfe97…` + Astra aa5259e (`3983bbaf…`). Çıktı `0ba991f9…`. Uygulama: `python3 apply.py <taban> <çıktı>` (hash kapılı, ters dönüş bayt eşit).
Yalnız çizim: birim x, hız, hedef, hasar, saldırı zamanı, kayıt, P2, mezar değişmez. 112 betik syntax PASS.

## Ayrım (59 minyon, yeni tabanda)
- 33 af37 kemik rig (AF321, 2 kemikli bacak IK, mesafeyle faz): GL'de basan ayak kilitli (medyan oran 0–0,3). Değişmedi. 2D `skin2D` yedeği 48 ms önbellek nedeniyle kayar; yalnız WebGL'siz/yazılımsal GL cihazda — ayrı kayıt, Astra motor alanı.
- 9 yeni ayrı atlas (A04 Kehribar, A05 Koçbaşı, A06/A07 Elementaller, A08 Zincir, A09 Kuklacı, A11 Donuk, A12 Kapı) + A13–A15: başka ajanların taze görsel işi, dokunulmadı.
- Ortak atlas yolu (`AFNewMinions.draw`): kök neden — `geometry.stride` sanattaki basan ayak hareketinden ~%30–85 uzun ve x biriminde (çözünürlüğe bağlı); 8 karenin çoğu ikişer aynı, kare tutulurken sprite süzülür.

## FL1
- DISTANCE-STRIDE: faz ekran pikseli / (E × px/height); E = atlastan ölçülen basan taban geri kayması toplamı.
- FOOT-LOCK: kare tutulurken sprite, ölçülen kare tablosuna göre geri kaydırılır (λ=1).
- INERTIAL-BLEND: kare/durum değişimindeki sıçrama 50 ms üstel sönümle taşınır (ağırlık aktarımı).
- Gece Yırtıcısı 32 kare pençe: döngü 48 → 26 atlas px (ölçülen).
- Kapsam: Gölge Suikastçı, Ayaz Kalkanlısı, Buz Zurnacısı, Fırtına Bağlayıcı, Kar Fenercisi, Kutup Kırıcısı, Mantar Davulcusu, Ocak Dövücüsü, Sedef Pervane, Toprak Yarıcı + Gece Yırtıcısı.
- Alize Bıçaklı yalnız DISTANCE-STRIDE (kilit kapalı): pencere 0,82 → 0,26, net kayma 0,79 → 0,56.
- Dışarıda: uçan Kırık Saat Efendisi, tekerlekli El Arabalı Topçu, A02 Kök Titanı; Kırağı ve Bulut Dalgıcı (kazanç yok, değişmedi).

## Test (GL üretim yolu, 800×360, tek birim gerçek tick)
| Tür | kare kilidi önce→sonra | medyan kayma oranı |
|---|---|---|
| Fırtına Bağlayıcı (iki ayaklı) | %0 → %45 | 1,05 → 0,42 |
| Gece Yırtıcısı (dört ayaklı) | %0 → %69 | 0,45 → 0,15 (pencere 0,48 → 0,15) |
| Kırık Saat Efendisi (uçan) | değişmedi | değişmedi |
| Kılıçlı Asker (rig, kontrol) | değişmedi | değişmedi |
Diğer 9 türde kare kilidi %0–5 → %23–69. Kalabalık 24 birim 20 sn 740/800: hata 0, derinlik 0, saldırı 405→407/404→408. Doğal maç 31,5 sn hata 0. Görsel: dünya sabit ayak şeritleri ve savaş karesi özel Drive'da.
Açık: fiziksel cihaz, A04–A15 atlasları (sahipleriyle), rig 2D yedeği.

## FL2 (FL1'in üst kümesi) — A04–A12 atlasları ve gövde sıçraması
Çıktı `e2a4f9d9…` (`python3 apply2.py <taban> <çıktı>`, 9 çapa). Kullanıcı onayıyla A atlaslarına uygulandı.
- Gruplama (oyun içi yürüme kareleri gözle ve ölçümle): gerçek adım atan A04 Kehribar (8), A08 Zincir, A09 Kuklacı, A11 Donuk, A12 Kapı (4 kare) → FL2. Bacakları neredeyse sabit A06/A07 Elementaller, A13/A14 İskeletler, A15 Taş Devi → sanatta adım yok, kilit yalnız durup sıçratır; değiştirilmedi (gerçek çözüm daha çok kareli yürüyüş atlası). A05 Koçbaşı (24 kare, toynaklar birleşik) ölçülemedi, değiştirilmedi.
- A atlas adımı mevcut uzunluğun ~1/3–2/3'ü (Donuk 1,37 → 0,43 gövde boyu): bacaklar artık doğal tempoda dönüyor.
- Gövde sıçraması: λ=1 kilit, yetişme 120 ms üstel (FL1: 50 ms). Azami sarsıntı FL1'de 6–8 px → 2,4–6,6 px; kare kilidi %22–69.
- Saldırı: Fırtına (uzak) hazırlık → salım → mermi varışında isabet; Donuk (yakın) hazırlıkta mızrak geri, isabet karesinde ileri. Zamanlama zaten doğru, değiştirilmedi.
- 33 rig: AF321 IK + mesafeyle faz + basan ayak (GL'de kilitli); KinemIQ CC0 klipleri M01'de kullanılıyor (yürüyüş/bekleme/kılıç/darbe). Diğer rig türlerine aktarım bu turda yok.

| Tür | kare kilidi | medyan kayma | azami sarsıntı |
|---|---|---|---|
| Kehribar Şövalye (A04) | %4 → %33 | 0,96 → 0,48 | 4,4 px |
| Zincir Kıran (A08) | %0 → %32 | 0,97 → 0,77 | 3,3 px |
| Kırık Kuklacı (A09) | %1 → %34 | 1,01 → 0,40 | 4,0 px |
| Donuk Mızrakçı (A11) | %2 → %22 | 1,06 → 0,53 | 2,4 px |
| Kapı Ustası (A12) | %1 → %31 | 1,06 → 0,43 | 4,4 px |
FL1 türleri τ=120 ms ile korunur (kilit %28–56). Kalabalık 740/800 ve doğal maç: hata 0, derinlik 0, saldırı ve takılma tabanla eşit.

## FL3 — 28e38da tabanı (ChatGPT FL2 + Astra RIG `b4ef73a9`, yeniden üretildi) → `a210e0a4…`
`python3 apply3.py <b4ef73a9> <çıktı>`, 5 çapa. Zincir: 3983bbaf → Astra groups.py b5100c9d → FL1 c187e87a → Astra rig326 9d20705b → fair326 1554cb95 → FL1↔FL2 b4ef73a9 (bayt eşit).
- Düzeltme (kök neden): önceki "A06/A07/A13–A15 bacakları sabit" sonucu test düzeneği hatasıydı (`tick()` içi çizim + ikinci çizim aynı karede `moving=false` → bekleme karesi). Atlasların gerçek 4 yürüme hücresi adım içeriyor; yeni kare üretimi gereksiz. Sentez prototipi (`tools/walk-synth-prototype.py`) yalnız kanıt, ürüne girmedi.
- A05 Koçbaşı (gerçek Bull FBX, 24 kare): döngü 1,1 → 0,10 gövde boyu + kilit: kare kilidi %0 → %77, medyan kayma 0,83 → 0.
- A13 İskelet Savaşçı (net kayma 0,49 → 0,14) ve A14 İskelet Kalkanlı (kilit %2 → %17): ekran pikselli DISTANCE-STRIDE. A06/A07/A15 ölçümde kazanç vermedi → değişmedi.
- Saldırı/silah: örnek düellolarda hazırlık → isabet → toparlanma doğru; değişiklik yok. KinemIQ aktarımı yapılmadı (rig'ler GL'de zaten IK/ayak kilitli; insan klibi yalnız M01'de kabul edilmiş).

### Nihai denetim (masaüstü Chromium, ağ kapalı; fiziksel Android YOK)
- 59 tür smoke 740 dost / 800 düşman: 59/59, sayfa hatası 0.
- 118 birim 59 tür toplu savaş: hata 0, çizim hatası 0, görünmez yalnız Kül Mandası yutması (kasıtlı); derinlik ters 763 (taban 805, 3becfe97 778).
- Dokuz mod 800 + 740 düşük: 18/18 zafer, hata 0; ödül farkları RC1.4 kanıtıyla 9/9 aynı.
- 60 sn kalabalık 740: çizilen 29,43 FPS (taban 29,45), çizim p50 12,5 ms, heap ≤301 MB, RSS ≤1,47 GB (taban 1,54), hata 0.
- 4 ardışık maç: heap 93 MB sabit, DOM/dinleyici sabit.

## Tur 4 — A06/A07/A15 kalibrasyonu, ölçüm düzeneği düzeltmesi, saldırı denetimi (taban `a210e0a4`, 3551ea5)
Oyun koduna yeni yama YOK; bu turda kabul edilebilir ölçülü iyileştirme bulunmadı.

### Düzenek kök nedeni ve düzeltmesi (FACT CHECK)
- Bu ortamda oyun 30 FPS sınırında (`LOW_POWER_DEVICE`/kare sınırı): `tick()` her iki çağrıdan birinde ilerlemeden döner. Eski `footlab` her çağrıda çiziyordu → rig yolundaki atlaslarda (A06/A07/A13/A14/A15) her ikinci karede `moving=false` → `idle` karesi. Gerçek oyunda tick ilerlemezse çizim de yok: doğal döngüde (`tools/natural.cjs`) beş türde yürürken `walk` anahtarı %97–100 (GL ve 2D, 3becfe97 ve a210e0a4).
- Düzeltme: yalnız `elapsed` ilerlediğinde çiz + sentetik saatte `lastPresentedFrame` sıfırlama. Sonrasında yürüyüş anahtarı %91–93.
- `AFNewMinions` yolu (FL1/FL2 ölçümleri) Astra aa5259e tekrar-çizim düzeltmesi sayesinde etkilenmedi.

### FL3 doğru ölçümle yeniden (önce b4ef73a9 → sonra a210e0a4, 800, GL, 700 adım)
| Tür | kare kilidi | medyan kayma | net kayma |
|---|---|---|---|
| A05 Koçbaşı | %0 → %68 | 0,83 → 0 | 0,76 → −0,57 |
| A13 İskelet Savaşçı | %5 → %10 | 0,94 → 0,94 | 0,79 → 0,70 |
| A14 İskelet Kalkanlı | %1 → %0 | 1,03 → 1,03 | 0,78 → 0,68 (pencere 0,54 → 0,29) |
Önceki raporda A13 "net 0,49 → 0,14" bozuk düzenekten geliyordu; düzeltildi. A05 kazancı doğrulandı; A13/A14 kazancı küçük ama zararsız (değişiklik geri alınmadı).

### A06/A07/A15
E ızgarası 0,4–1,5 (eski düzenek) sonuçsuz; düzeltilmiş düzenekte 4 karelik yürüyüşte ayak konumları simetrik açılıp kapanıyor (ör. Ateş arka −0,17→−0,22, ön 0,10→0,18), zemine göre ilerleyen basan ayak yok → kilit tablosu türetilemez, kalibrasyon ölçülebilir kazanç vermiyor. Değiştirilmedi (kural: yalnız ölçülebilir iyileştirme).

### 59 tür saldırı–isabet denetimi (`tools/atkaudit.cjs`, 800, GL, iki taraflı düello)
434 isabetin 422'sinde son 20 karede saldırı pozu var. 12 istisna: 1 sn aralıklı periyodik hasar (Gece Yırtıcısı, Saat Efendisi, Lav Golemi) ve A05 özel iniş (yetenek fazı aktif; A atlas çizicisi erken döndüğü için düzenek durumu göremez). Gerçek animasyon–isabet uyumsuzluğu kanıtlanmadı; değişiklik yok. Sayfa hatası 0.

### KinemIQ
Veri (`fbx59-tam-kapsam/m01-source-motion.json`, CC0, 18 eklem: bekleme/yürüyüş/kılıç/darbe) var; güncel adayda kullanılmıyor (M01 aktarımı ayrı test adayında kaldı). Rig'ler GL'de zaten IK/ayak kilidi kullanıyor; aktarım ölçülebilir kazanç kanıtı olmadan bu turda yapılmadı.

## Tur 5 — WK2: A06/A07/A15 gerçek adım (taban `a210e0a4` → `023539ce`, `apply4.py`, 4 çapa)
- Yöntem karşılaştırması (ALT3): FBX yeniden render — bu üç karakterin 3B modeli yok (sanat 2B boyalı) → uygulanamaz. Kemik rig — AF321 rig'leri eski tasarım sanatı; A atlas tasarımıyla uyumsuz → reddedildi. Çok kareli atlas — **seçildi**: her minyonun kendi bekleme karesinden kalça altı iki bacak bölgesi yumuşak harmanla (sigmoid) ayrılır, basan ayak +A→−A doğrusal geri, salınımda yumuşak ileri + kaldırma, gövde ağırlık aktarımı; kare başına zemin sabitleme (en alt nokta zeminde). 8 kare, %75 ölçek WebP (toplam ~415 KB gömülü), sanat pikselleri yeniden boyanmadı. Mevcut yürüme hücreleri yerinde açılıp kapandığı (zemine göre basan ayak yok) için yerine geçirildi; saldırı/hasar/yetenek kareleri aynı.
- DISTANCE-STRIDE: döngü = 4A × ölçek (ekran px). FOOT-LOCK: kare içi kaydırma + 120 ms INERTIAL-BLEND.
- Doğru düzenekle (30 FPS ilerlemeyen tick'te çizim yok), aynı seed, önce `a210e0a4` → sonra:

| Tür | 800 kilit | 800 medyan kayma | 800 net | 740 kilit | 740 medyan |
|---|---|---|---|---|---|
| A06 Ateş Elementali | %1 → %18 | 0,98 → 0,39 | 1,00 → 0,69 | %0 → %20 | 1,06 → 0,42 |
| A07 Buz Elementali | %0 → %11 | 0,86 → 0,43 | 0,70 → 0,42 | %0 → %17 | 0,93 → 0,47 |
| A15 Taş Devi | %0 → %8 | 1,04 → 0,69 | 0,66 → 0,75 | %0 → %11 | 1,12 → 0,75 |
Görsel: dünya sabit ayak şeritleri — önce kare boyunca kayma; sonra sırayla adım, ayaklar zemin çizgisinde (ilk sürümde 3/4 perspektif nedeniyle 2–3 px havada kalma görüldü, zemin sabitleme ile düzeltildi). A15 net kayma metriği hafif kötü, medyan ve görsel iyi.
- Regresyon: 59/59 smoke 740 dost / 800 düşman, sayfa hatası 0; 118 birim savaş hata/çizim hatası 0 (derinlik 814, önceki koşular 763–805); dokuz mod 800 + 740 düşük 18/18, ödüller 9/9 aynı.

### Saldırı–isabet: 12 istisnanın motor kaynağı (`tools/dmgsrc.cjs`, `hp` ayarlayıcı yığın izi)
Normal saldırı `af323ApplyHit>attack`; özel yetenek `af285Dmg` (`af285Bite`, `af285PoolStep`, `af285AreaHit`); yutma/yakalama süreli hasarı `afp177Step`; periyodik etki `af327Tick`. 12 istisnanın tamamı yetenek/süreli/periyodik — normal saldırı pozu beklenmez. Yama yok.

### Hasar alma / ölüm / mezar (`tools/death.cjs`, 59 tür, 740/800)
- Ölen 53 türün hepsi sahadan kalkıyor, tek mezar (Ruh Çağırıcı 3: çağrılan ruhlar `af311UsesGrave` kuralıyla mezar bırakır, 3becfe97'de aynı — tasarım). Ölmeyen 6 tür kalkan/gömülme/gizlenme nedeniyle test süresi sınırı.
- Hasar pozu: hedef saldırmıyorken 6/6 görünüyor; saldırırken saldırı pozu öncelikli (tasarım, 47 ms hafif tepki). Uzatma denemesi HR1 ölçülebilir hata düzeltmediği için REDDEDİLDİ.

### KinemIQ M01 pilotu
Bu turda yapılmadı (açık).
