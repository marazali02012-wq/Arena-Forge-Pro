# Claude savaş motoru ve performans yamaları (12.12.2026)

Taban: QA `3d6d4ddb`, dal `claude/modest-davinci-po13mb`. Okunan rehber: R1 + R1.1 + R1.2 (control/v310-command-center).
Güncel aday HTML'ler (bb564…, bcbaa3a7…, 1340f572…) yalnız özel Drive'da ve 87–90 MB; bu oturumdan indirilemedi.
Bu yüzden yamalar **çapa tabanlı** yazıldı ve git'teki `v310-source/index.html`
(SHA-256 `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`) üzerinde gerçek Chromium motorunda test edildi.
Aday HTML'e uygulama: `python3 patch.py ADAY.html CIKTI.html` — çapa tam bir kez bulunmazsa hiçbir şey yazılmaz.
Geri dönüş: `python3 patch.py CIKTI.html GERI.html --revert` (birebir özgün dosya; v310-source için SHA eşliği doğrulandı).

Test aracı: `node stall.cjs HTML OUT.json BIRIM SURE_MS SEED [GENISLIK]` (`HPMUL=1` normal can).
Deterministik 60 Hz adım (COMBAT-LAB), 59 AF37 rosterından kalabalık üç koridor, sürekli takviye.
"Bekleme" = kendi gerçek `unitAttackRange` içinde ileri yönde canlı rakip varken `2×periyot+0,6 sn` boyunca `attack()` çağrılmaması.
Portal kilidi (v3.60.303 kullanıcı kuralı) bu sayıma girer ama hata değildir; ayrı değerlendirilir.

## C1 — Yakın dövüşçü menzilde vurmadan bekliyordu

**Kök neden:** `blockedMeleePass`. Hedef ile birim arasında dost gövde varsa yakın dövüşçü yan yuvaya gitmek zorunda.
Yuva mesafesine fiziksel olarak ilerleyemiyorsa (`_afCrowdWait` 1,5'e doyuyor) veya yuvaya ulaşmış ama öndeki dost
aynı taraf yuvasındaysa, hedef gerçek vuruş menzilinde olsa bile saldırı hiç açılmıyordu. Ölçülen en uzun bekleme 1929 kare ≈ 32 sn.

**Düzeltme:** Hedef birimin kendi `strikeRange`'i içindeyse ve (≥0,5 sn sıkışma **veya** yuva mesafesine ulaşmış) ise engel kalkar,
aynı hedef için kilit tutulur (vur-dur titremesi olmaz). Menzil, hasar, periyot, hedef seçimi, portal kilidi değişmedi.

| Seed (36 birim, 60 sn, can×6) | Önce bekleme birim/kare | Sonra |
|---|---|---|
| 11 | 11 / 5761 | 0 / 0 |
| 222 | 12 / 2626 | 0 / 0 |
| 3333 | 8 / 3934 | 0 / 0 |

Normal can (seed 77, doğal maç sonu): JS/tick/draw hata 0; kalan kayıtlar yalnız portal kilidi.
tick p95 6,1→5,5–6,4 ms, draw p95 değişim yok (ölçüm gürültüsü içinde). Fiziksel cihaz testi kullanıcıya ait.

## C2 — Kalabalıkta minyonları kapatan altın isabet parlamaları

**Kök neden:** `AFX.hit` her gerçek hasarda (`dealt>0`) hedefin göğüs noktasına gövde boyunda isabet sprite'ı basıyor.
`heavy_impact` (altın yıldız + yer halkası) gövdenin 1,2 katı ve **opak** `source-over`; `punch_shock` altın halka `lighter`.
Hedef başına 0,10 sn kapısı var ama farklı hedefler aynı noktada üst üste olduğundan kalabalıkta altın yığın oluşuyordu.

**Düzeltme:** Aynı noktada (±0,6 gövde) taze (ömrünün <%70'i) iki isabet efekti varsa yenisi atlanır; bir tane varsa
%62 saydamlık, 0,85 boyut (heavy_impact 1,2→1,0). Seyrek savaşta (çakışma yok) birebir eski görünüm. Hasar/olay bağlantısı aynı.
Yeni efekt eklenmedi, reddedilen efekt geri gelmedi.

Ölçüm (`ablate.js`: aynı karede AFX.draw açık/kapalı, saat/rasgele dondurulmuş; 36 birim, seed 5, ağır/kalkanlı roster, 740×360 @2x).
Kıyas aynı savaş akışı için **C1 ↔ C1+C2**:

| Sim sn | Gövde üzerinde AFX piksel farkı | Gövdeyi parlatan piksel |
|---|---|---|
| 6 | 8066 → 4419 | 4288 → 922 |
| 9 | 7136 → 3899 | 3657 → 1294 |
| 12 | 9249 → 6812 | 5149 → 3081 |

Gürültü tabanı (aynı durumun art arda iki çizimi) 170–2550 px. Görsel: `evidence/C2-once-sonra-12s.png` (üst önce, alt sonra).

## C3 — Kalabalıkta öndeki minyon arkadakinin altında kalıyordu

**Kök neden:** `draw()` birimleri `lane, x` ile sıralıyor. Yan yuva (`_afMeleeFlankSide`), kalabalık geçişi
(`_afCrowdPassSide`) ve portal yuvası birimleri ekranda dikey kaydırıyor (`af304LaneDY`), fakat sıralama bunu görmüyordu.
Sonuç: aynı koridorda çakışan çiftlerin ~%43'ünde ekranda önde (aşağıda) duran birim, arkadakinin altına çiziliyordu
ve eşit derinlikte her zaman sağdaki taraf üste geliyordu.

**Düzeltme:** Koridor içinde anahtar = zemin ayak y'si (koridor merkezi + çizicinin kullandığı aynı yan ofset; zıplama/poz hariç,
1 px), eşitlikte eski x sırası. Yalnız çizim sırası; `units` dizisi, konum, çarpışma, hedef ve hasar değişmez.

| Seed (36 birim, 30 sn) | Ters derinlikli çakışan çift (kare toplamı) | Sonra |
|---|---|---|
| 11 | 22355 / 51545 çift | 0 / 46256 |
| 5 | 20176 / 49088 çift | 0 / 49331 |

draw p95 6,0→6,6 ms ve 5,9→6,3 ms (sıralama anahtarı maliyeti, gürültü düzeyinde). JS/draw hata 0.
Görsel: `evidence/C3-once-sonra-11s.png`. Not: tohumlu testte çizim de aynı Math.random dizisini tükettiği için sıra değişimi
sonraki rastgele sayıları kaydırır; savaş mantığına bağımlılık yok.

## Test düzeltmesi ve özel yetenekli yeniden doğrulama

Sentetik kurulum ilk sürümde perf aracından kopyalanan `_af285R:Infinity` ile özel yetenekleri kapatıyordu; C1–C3 tabloları
**yalnız normal saldırıyı** kapsar. Kurulum düzeltildi (özel yetenekler doğal `def.first` zamanıyla açılır) ve yeniden ölçüldü:

| HTML · seed (36 birim, 60 sn) | Bekleme birim/kare | Ters derinlik | saldırı | tick/draw p95 ms |
|---|---|---|---|---|
| v310 taban · 11 | 15 / 1996 | 45851 | 1772 | 7,1 / 7,3 |
| v310 taban · 222 | 8 / 783 | 46062 | 1786 | 6,5 / 6,4 |
| C1+C2+C3 · 11 | 1 / 24 (wind-up içinde, gerçek bekleme değil) | 31 | 1824 | 6,0 / 6,3 |
| C1+C2+C3 · 222 | 0 / 0 | 44 | 1790 | 7,5 / 7,5 |

Kalan küçük ters derinlik sayısı bilinçli: zıplama/özel poz y'si sıralamaya katılmaz (havadaki birim zemindeki derinliğini korur).
18 özel yetenekli tipte (48 birim, 45 sn) hepsi döküm yaptı; Nekromancı/Işık Şifacısı uzun "hazır" süresi koşullu yetenek (ceset/yaralı dost) gereği.

## Ölçülen ama değiştirilmeyenler (rehber: kazanım yoksa değişiklik yok)

- `attack()` false dönüp bekleme süresini boşa harcama: 0 vaka.
- Menzilli mermi hedef uçuşta ölünce boşa gitme: normal canda 8/183 (%4) — tasarım, dokunulmadı.
- Tek karelik savaş↔yürüyüş titremesi: 636 geçişte 0. Yürüyüş döngüsü zaten gerçek yer değiştirmeye bağlı (v3.09).
- CPU profili (40 birim, 20 sn): baskın sıcak nokta yok; drawImage %5,8, diğer JS fonksiyonları <%2.
  Hedef arama ucuz → **SPATIAL-GRID uygulanmadı**. Tepe kareler: ilk kare 58 ms (ısınma), sonra 30 sn'de 2 kare 19/28 ms.
- Bellek (40 birim, 128 sn doğal maç, zorunlu GC): 30. sn 135,9 MB → 120. sn 136,7 MB; efekt listeleri sınırlı. Sızıntı yok.
- PERF-BUDGET/INERTIAL-BLEND/DISTANCE-STRIDE: bu motorda ölçülen ihtiyaç bulunmadı. Android WebView FPS/ısı ölçümü fiziksel cihaz ister (kullanıcı).

## Denenip üretime alınmayan adaylar

- **C4a ability_burst parıltı sınırı:** af285 gövde kapsamı 27013→30300, 34714→36180 px (gürültü içinde). Kazanım yok → geri alındı.
- **C4b sheetfx kalabalık saydamlığı** (vuruştan sonra %55): sheetfx gövde kapsamı 14049/20872/10186 → 14922/13861/5915 px
  (toplam −%23, parlatma −%30) ama vuruş anı karelerinde fark yok ve yakın plan görselde Kemik Duvarı kubbesi/altın parıltı
  belirgin biçimde azalmadı. "Eşit ise üretime alma" kuralıyla geri alındı. Minyona özel 35 yetenek sprite'ı değiştirilmedi.
- af285 tür bazlı ablation (40 birim, 16 sn): gürültünün belirgin üstünde kalan tek alt efekt `VFX.sheetfx`; altın "+" ve mavi kubbe
  minyona özel onaylı sprite'lar olduğundan ayrı görsel karar gerektirir (kullanıcı/ilgili minyon sahibi).

## Doğal maç regresyonu (C1+C2+C3, `NAT=1`)

Gerçek misafir destesi/eli, gerçek `af330Command playCard` (enerji yettikçe en baskılı koridora, x=.16), rakip doğal yapay zekâ,
maç sonuna kadar. `NAT=1 node stall.cjs HTML OUT.json 0 150000 21 740|800`.

| Ekran | Süre | Sonuç | Kart | Red | JS/tick/draw hata | Ters derinlik | tick/draw p95 |
|---|---|---|---|---|---|---|---|
| 740×360 | 46,1 sn | zafer (rakip 3 portal 0) | 11 | 0 | 0/0/0 | 0 | 4,7 / 4,6 ms |
| 800×360 | 43,9 sn | zafer | 11 | 0 | 0/0/0 | 9 | 4,1 / 4,4 ms |

Kalan bekleme kayıtlarının tamamı `_afPortalLock=1` (portala vuran birim sonradan doğan rakibe dönmez — v3.60.303 kullanıcı kuralı).
Son kareler: `evidence/C1-C3-dogal-740-son.png`, `evidence/C1-C3-dogal-800-son.png`. Bu bot oynanışıdır; insan oyunu/denge ölçümü değildir.

## C5 — Yan yuva değişiminde minyonun tek karede dikey sıçraması

**Kök neden:** `af34034MeleeFlankOffset` = `taraf × min(px·0,22, H·0,018) × blend`. Blend 1'e ulaştıktan sonra yuva tarafı
yeniden seçildiğinde (+1→−1 vb.) çizim y'si tek karede ~13 px atlıyordu. 30 sn kalabalıkta dikey sıçramaların %95'i bu yoldan.

**Düzeltme:** Fonksiyon dönüşü zamana bağlı üstel yumuşatılır (k=14/sn, τ≈70 ms), aynı `elapsed` için önbellekli
(drawHero, `af320DrawHeroLegacy` ve C3 sıralaması aynı değeri görür). Duraklamada donar; ilk görünüş, >0,5 sn boşluk veya
>0,9 gövde farkı anında uygulanır. Yalnız çizim; konum/çarpışma/hedef/hasar değişmez.

| Seed (36 birim, 30 sn) | >8 px tek kare dikey sıçrama | >eşik (max(3 px, 0,06 gövde)) | en büyük |
|---|---|---|---|
| 11 · C3 → C5 | 121 → 10 | 234 → 129 | 99,9 → 99,8 px (yetenek zıplama pozu, kasıtlı) |
| 5 · C3 → C5 | 130 → 11 | 236 → 135 | 99,9 → 100 px |

Kalan eşik üstü sayım büyük ölçüde yumuşatmanın kendi ilk adımları (30 Hz çizimde ≈6 px). JS/draw hata 0.
Sınırlama: hareketin video ile kare kare insan denetimi bu oturumda yapılmadı; sayısal ölçümdür.
Kare şeridi: `evidence/C5-yuva-degisimi-kare-seridi.png` (üst C3, alt C5; yuva tarafı değişen ilk birimden sonraki 9 çizim).
RNG ayrışması nedeniyle iki sürüm farklı birimi yakaladı (Kızıl Şövalye −2→+2 / Ork Güreşçi −2→+1); birebir A/B değildir,
görsel kabul iddiası yok — fiziksel cihazda hareket denetimi kullanıcıya ait.

## WebGL yolu (SwiftShader, `GL=1`)

Önceki QA notlarındaki "WebGL bağlamı kurulamadı" engeli bu ortamda `--use-angle=swiftshader --enable-unsafe-swiftshader` ile aşıldı;
`AF321.hasGL()=true`. Yazılım GPU olduğu için kare süreleri (~330 ms) performans ölçüsü **değildir**; yalnız doğruluk.

| 36 birim, 15 sn, seed 11, 740×360 @2x | Bekleme birim/kare | Ters derinlik / çift | >8 px sıçrama | hata |
|---|---|---|---|---|
| v310 taban | 5 / 664 | 8034 / 20715 | 43 | 0 |
| C1+C2+C3+C5 | 0 / 0 | 0 / 20162 | 2 | 0 |

Kare: `evidence/C1-C5-webgl-swiftshader-15s.png`. Görünen büyük turuncu "Zırh Delen Mermi" efektine dokunulmadı
(M34'ün inceltilmiş adayı kullanıcı tarafından RED edilmişti).

## Uygulama ve denetim özeti

`python3 patch.py ADAY.html --check` yazmadan her yamanın durumunu verir (UYGULANABILIR / ZATEN UYGULU / ÇAPA n KEZ; çıkış 0/2).

| Girdi | C1 | C2 | C3 | C5 |
|---|---|---|---|---|
| `v310-source/index.html` a7b255b9… | uygulanabilir | uygulanabilir | uygulanabilir | uygulanabilir |
| eski Android `app/src/main/assets/www/index.html` 8edc9f61… | çapa yok (eski sürüm) | uygulanabilir | uygulanabilir | uygulanabilir |
| Drive adayları bb564…, bcbaa3a7…, 1340f572… | bu oturumda erişilemedi — sahibi `--check` ile denetlemeli |

Çıktı: v310-source + C1,C2,C3,C5 → SHA-256 `066297fdbb9313c42d7eb4941e8697b2fae6703c6340f6c17e0f0683cda3f693`; `--revert` ile birebir
`a7b255b9…` geri gelir. Ana dal, canlı sunucu, Play, Astra sunucusu, A14–A16 çizimleri ve mezar taşları değiştirilmedi;
bu dal yalnız `qa/claude-combat/` ekler (oyun HTML'i git'te değiştirilmedi).

## 12.12.2026 RC1 güncellemesi — güncel A15 tabanına uyum

- **C2 RED (güncel A15):** QA `c2/BATTLE-RED-2026-12-12.md` — mevcut AFX sınırlarıyla (heavy .65/diğer .56, alpha .42, 3/6 üst sınır)
  ölçülebilir kazanç yok. `patch.py`'den çıkarıldı; doğrudan kullanılmaz.
- **C4a/C4b RED:** zaten üretime alınmamıştı.
- **C5 v1 → QA C5 V2:** v1'in aynı-`elapsed` önbelleği farklı `px` çağrılarında (gövde/derinlik/mezar) aynı piksel ofsetini döndürüyordu
  (QA `c5/C5-SOURCE-QA`: 20/50 px → 4,4/4,4; doğrusu 4,4/6,48). V2 piksel yerine üç mantıksal katsayıyı WeakMap'te yumuşatır.
  `patch.py`'den çıkarıldı; yayın adayı `integration-phase28/c5/build-v2.py` kullanır.
- `patch.py` artık yalnız **C1** ve **C3** içerir (A15'te çapaları birer kez — QA ön kontrolü). İçe aktarılabilir (`__main__` koruması).
