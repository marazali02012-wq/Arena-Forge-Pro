# Faz 28 yayın adayı RC1 — birleştirme durumu

Dal: `release/phase28-rc1` (taban: `qa/phase28-independent-integration` 1861b049). Okunan: komut merkezi AGENTS.md (değişmedi),
R1/R1.1/R1.2 rehberi (SHA-256 0f139496…, değişmedi), AJAN_COMMIT_TAKIP.md (9f60acf4), Astra P0-DURUM/P0-SERVER, QA çakışma kapısı.

## Birleştirilen dal uçları

| Dal | Uç |
|---|---|
| `qa/phase28-independent-integration` | `1861b04956` |
| `claude/modest-davinci-po13mb` | `3bb9020dfb` |
| `astra/phase28-p0` | `fe6ef2993d` |
| `qa/phase28-cross-agent-collection-20261212` | `7f14d3eecd` |
| `dot/phase28-m01-m10-visual` | `6b8f8c8419` |
| `dot/phase28-m11-m20-visual` | `2d3898ea0b` |
| `dot/phase28-m21-m30-visual` | `3ffffa8f96` |
| `dot/phase28-m31-m40-visual` | `6e1fd2b4fb` |
| `dot/phase28-m41-m50-visual` | `5a0bddca92` |
| `dot/phase28-m51-m59-visual` | `374c41f881` |
| `dot/phase28-combat` | `dedb76b4d6` |
| `dot/phase28-art` | `30458af59d` |
| `dot/phase28-m01-motion` | `135f6adff6` |
| `integration/phase28-cloud-verified` | `0a96060e5b` |
| `control/v310-command-center` | `9f60acf40d` |

`integration/phase28-cloud-verified` zaten QA dalının atası (0 yeni commit). `control/v310-command-center` ayrı kayıt soyudur; birleştirilmedi.

## Çakışma çözümleri

- `sunucu/01_kupa_otorite.sql` (Astra ↔ QA, ikisi de Astra yazarı): Astra sürümü üst küme (gecikmeli ilk girişin kapanmış kupayı
  ezmemesi, `seed:`/boşluklu maç kimliği reddi, `p_draw` null reddi, rakip eşleşmesi zorunlu) + QA tarafının ad alanlı kilit anahtarı
  `hashtextextended('afp:trophy:match:'||id)`. B02 13/13, makbuz uzlaştırma grupları PASS, `trophy.test` PASS.
- Diğer 12 dal otomatik birleşti (dosya düzeyinde örtüşme yok).

## Sunucu regresyonu (birleşik ağaç, yerel; canlı/üretim DB'ye dokunulmadı)

| Test | Sonuç |
|---|---|
| B02 kupa atomikliği (PostgreSQL 16 geçici) | 13/13 |
| Makbuz uzlaştırma (`trophy-receipt.test.sql`) | 7 işlev grubu + rol/değişmez defter PASS |
| `yayin/rc1/server-db-chain.cjs` (tek yeni küme) | 7/7: kupa, cüzdan tek ödeme, profil yarışı, şampiyon ödemesi, Kolosus 4 koltuk atomik sonuç, ödül hakları |
| `kolosus/{queue,session,receipt,delivery,gateway,profiles}`, `champion-payout-worker`, `qa/ranked` | geçti (dört ayrı hesap eşleşmesi, yeniden bağlanma koltuğu, kayıp yanıt tekrarı, dört soket özel el/yeniden bağlanma/tek karar) |
| `kolosus/client`, `kolosus/native`, `google`, `patch-cloud`, `qa/exit` | **bekliyor**: gerçek oyun HTML'i gerekir (AFP_HTML) |

Çalıştırma: `NODE_PATH=<ws,pg> yayin/rc1/fresh-pg.sh node --test yayin/rc1/server-db-chain.cjs`

## Engel: gerçek oyun HTML'i

Depo herkese açık; ajanlar özel HTML/atlas/AAB'yi bilinçli olarak yalnız özel Drive'da tutuyor (bu dal da HTML içermez).
Kök kaynak dokuz-yama HTML 79f029f5… (87.515.930 B) üç ZIP parçası (21,3/21,8/20,3 MB) ve A15 V2 atlası (057c1edc…, 19,3 MB ZIP içinde)
Drive bağlayıcısının 10 MB indirme sınırını aşıyor. A13 atlas+manifest, A14 atlas ve birleştirme talimatı indirildi ve kurucu hash kapılarıyla doğrulandı.

## Tek komutluk kurucu: `yayin/rc1/build_rc.py`

`python3 yayin/rc1/build_rc.py --private ÖZEL_GİRDİ --out ÖZEL_ÇIKTI --version-code 322 [--keep-stages] [--skip dot,claude_c1c3] [--strict]`

| Adım | Kaynak | Uygulama |
|---|---|---|
| nine | Drive dokuz-yama 3 parça (`nine-manifest.json` hash'leri) | birebir 79f029f5 |
| a13 → a14 → a15 | `integration-phase28/a13,a14,a15` kurucuları + Drive atlasları | kendi birebir taban kapıları; çıktılar bcbaa3a7 → 1340f572 → 6ec31c85 |
| c5v2 | QA `c5/build-v2.py` | birebir taban 6ec31c85 → 2f3cfa64 |
| astra_p0 | `sunucu/patch-cloud`, `patch-google`, `kolosus/native.js` | Astra'nın düzenlemeleri; yalnız dış taban kapısı atlanır (`astra_anchor.cjs`) |
| claude_c1c3 | `qa/claude-combat/patch.py` C1+C3 | çapa benzersiz + birebir geri dönüş |
| dot_m18, m21, m12 | Dot betiklerindeki birebir metin çiftleri | çapa benzersiz + geri dönüş |
| dot_m08, m30, m43, m46 | Dot'un satır başı segment hash'i ile konumlama | segment çıktısı Dot pinine birebir eşit olmalı |
| dot_m53, m37 | 48 bayt bağlam / 86 bayt aralık SHA-256 taraması (JS bölgesi) | ekleme sonrası aralık pini |
| astra_compose | `sunucu/compose-online.cjs` düzenlemeleri | hakem ve istemci aynı motor (C1 dahil) |
| android_stamp | meta/başlık `v3.60.316` → `v3.60.<kod>` | Astra `qa/android.py` ile aynı işaretler |

Uymayan yama uygulanmaz, raporda `conflict` olarak listelenir. Son kapı: tüm satır içi betikler `vm.Script` ile ayrıştırılır.
Duman testi (gerçek HTML yokken, v310-source üzerinde): adaptörler hatasız; M18/M08/C1+C3 ve Astra P0 adımları v310'da bile uygulanabildi,
diğerleri beklenen şekilde `conflict`; sözdizimi kapısı 111 betik / 0 hata; JS bölgesi taraması <2 sn.

## Android araç zinciri (doğrulandı, yayın değil)

Android SDK platform 36 + build-tools 36.0.0, Gradle 8.13 / AGP 8.13.2, JDK 21: `bundleRelease` başarılı, bundletool 1.18.3
`validate` geçti, imzasız, paket com.arenaforgepro.game, min/target 24/36. Bu kuru deneme depodaki eski genel HTML ile yapıldı.
Play'deki son sürüm kodu kayıtlarda yok (Astra: "bilinmiyor"; yerel aday 321). RC için **322** önerilir; yüklemeden önce
Play Console'daki son kod kullanıcı tarafından doğrulanmalı ve AAB kullanıcının yükleme anahtarıyla imzalanmalıdır.

## Açık birleştirme notları (gerçek HTML ile yapılacak)

- M53 (`m53-bb564-receipt-recipe.json`, 374c41f) ile M43 aynı hedef-bağlama çizim bölgesine dokunuyor; Dot ortak aday yapmadı.
  Kurucu ikincisini `conflict` olarak raporlayacak; iki sahip kimliğini tek koşullu zincirde koruyan birleşik düzenleme yazılacak.
- C3: A15'teki ek `af320Order` tüketicileri (af316DepthCuts, Solo Kolosus komşu M01/boss takası, GL flush) gerçek kodda denetlenecek;
  v310'da tek tüketici `af320PrepareHudOffsets` ve o kendi kalıcı önceliğiyle sıralıyor.
- C1 savaş fırsatını değiştirir: hakem HTML'i aynı kurucudan çıktığı için istemci/hakem eşliği korunur; çevrim içi 4 koltuk testi
  (`kolosus/native.test.cjs`) RC HTML ile koşulacak.

## Kullanıcıdan gereken (yalnız biri yeterli)

1. Drive'da şu dosyaların paylaşımını geçici olarak "bağlantıya sahip olan herkes görüntüleyebilir" yapmak:
   `Arena_Faz28_Dokuz_P0_Part_01.zip`, `_Part_02.zip`, `_Part_03.zip`, `A15_V2_Yer_Sarsintisi_QA.zip`; **veya**
2. Bu dosyaları (ya da QA ajanının yerel A15 HTML'ini, 6ec31c85…) 10 MB altı ham parçalara bölüp (`ad.part01`, `ad.part02`…) Drive'a koymak.

---

## 12.12.2026 — A15'ten birleşik aday kuruldu ve P0 testleri tamamlandı

Kaynak: kullanıcının Drive aktarımı `A15_Verified.html.part01–11` (11/11 parça hash eşleşti) → 6ec31c85…, 92.525.172 B.
`python3 yayin/rc1/build_rc.py --private … --out … --version-code 322` — **0 çakışma, 0 sözdizimi hatası**, birebir tekrarlanabilir.

| Adım | Δ bayt | Not |
|---|---|---|
| C5 V2 (QA) | +235 | çıktı QA pinine birebir eşit 2f3cfa64 |
| Astra P0 istemci | +6504 | patch-cloud + patch-google + Kolosus native |
| Claude C1+C3 | +567 | C3: sahada boss varken eski (koridor,x) sırası korunur (Solo Kolosus G03 / M01 takası) |
| Dot M18, M21, M08, M12 | +279/+174/+116/+367 | birebir çapa/segment |
| Dot M53 (bb564 tarifi) | +453 | 5 eklemenin önce/sonra bağlam hash'leri A15'te M43'ten önce birebir |
| Dot M43 / M46 | +404 / +425 | segment pinleri + A15 satırına göreli eklemeler; M43+M53+Kök Titanı tek `const t=` zinciri |
| Dot M30 V2 + M37 | +2500 / +218 | M30 kural 0,1,3,4 birebir; kural 2 + M37 aynı kaldırılmış-efekt döngüsünde tek anlamsal düzenleme |
| Astra çevrim içi bileşim | +3740 | hakem = bu aşama (5c8771d1…), `sunucu/kolosus/host.cjs` pini buna güncellendi |
| Android damgası | 0 | v3.60.322 |

Paket HTML `ea85a762…` (92.541.262 B) · hakem `5c8771d1…` · imzasız AAB `e8a9eaa9…` (67.969.893 B, bundletool doğrulandı).

**P0 testleri** (`yayin/rc1/p0-tests.sh`, 41 sn, hepsi geçti): DB zinciri 7/7 · Google PKCE/kayıt 3/3 · dört koltuk el sıkışma/dönüş 1/1 ·
kesilen 2v2 1/1 · sunucu birim 12/12 · **Kolosus 2v2 gerçek maç** (4 Chromium istemci + hakem, 180,1 sn, 4/4 aynı karar, yeniden bağlanma, hata 0) ·
**gerçek sunucu giriş noktası** (4 koltuk, hakem tick, kimlikli dönüş, bot devri; yerel kopya, canlı değil).

**Oyun regresyonu:** 9 mod × (800 normal, 740 düşük; WebGL/SwiftShader) = 18/18 doğal bitiş, her modda tek sonuç, hata 0, dış ağ 0;
ödül/kupa/ilerleme farkları A15 tabanıyla birebir (`evidence/nine-modes.json`). 59 minyon × 2 takım/çözünürlük: 59/59 çizim + saldırı/özel,
hata 0 (`evidence/m59-smoke.json`, `m59_smoke.cjs`). Görseller ve günlükler herkese açık depoya değil özel Drive'a konuldu.

**Drive yedeği (özel):** https://drive.google.com/drive/folders/1JtJ-hIxaJJkPeMhZsnGPjkw4Ac-OOBxm — HTML 15 parça + AAB 11 parça
(6,5 MB; bağlayıcı yükleme sınırı ~7 MB), `RC1_Transfer_Manifest.json`, `RC1_Kanit_Gorseller_Loglar.zip`, `rc1-build-report.json`. Örnek geri okuma hash'i eşleşti.

**Açık ve kullanıcıya ait:** fiziksel cihaz; Play Console son kodu + imza + yükleme; canlı Render/Supabase dağıtımı ve üretim DB geçişi (onay gerekli).

**Performans bulgusu (uygulanmadı):** çok tipli kalabalık savaşta yazılımsal Canvas'ta kare çizimi zamanla ~200 ms'ye çıkıyor (A15 tabanında da aynı).
Ölçülen sıcak noktalar: `afA14Draw` çağrı başına ~11 ms (A14 canlı atlas), ortak `AFNewMinions.draw` ~2 ms. Önerilen düzeltme: büyük atlasları
yüklemeden sonra kare başına önbelleğe alınmış tuval/ImageBitmap dilimlerine çevirmek (piksel aynı). A14–A16 çizicilerine dokunma yasağı nedeniyle
ChatGPT/kullanıcı onayı bekliyor. Gerçek cihazda (GPU raster) etkisi ölçülmedi.

> **DÜZELTME (12.12.2026, aşağıdaki RC1.1 bölümü):** Bu bulgu yanlış teşhisti. Ölçülen süreler JS içindeki `drawImage` kayıt süresiydi;
> Chrome tuvali kare sonunda rasterleştirir ve büyük atlas çizimi kaydı erken boşaltmaya zorladığı için o anki kare maliyeti atlas çağrısına
> yazılıyordu. Tuval zorla boşaltılarak yapılan ölçümde atlaslar belirleyici değil; asıl maliyet `AF321.skin2D` filtre/gölge katmanı.

---

## 12.12.2026 (2) — RC1.1 (3.60.323): M12 çıkarıldı, P1 geri alındı, P2 aday

**Neden RC1.1:** RC1 (3.60.322) QA'nın reddettiği M12 ikinci vuruş pozunu içeriyordu (Dot `a42d99af`, SECOND-HIT-740-RED: +40 ms'de mızrak ucu 17 CSS px).
Aynı kurucu M12 olmadan çalıştırıldı. RC1'in yerini RC1.1 alır; RC1 dosyaları silinmedi (eski Drive klasörü ve `backup/release-phase28-rc1-549a61a1`).

Komut: `python3 yayin/rc1/build_rc.py --private … --out … --version-code 323` — 27 sn, **0 çakışma, 0 sözdizimi hatası (112 betik)**, iki derleme bayt bayt aynı.
Adımlar: a15 → c5v2 → astra_p0 → claude_c1c3 → dot_m18 → dot_m21 → dot_m08 → dot_m53 → dot_m43 → dot_m46 → dot_m30 → dot_m30k2_m37 → astra_compose → android_stamp.

| Çıktı | SHA-256 | Bayt |
|---|---|---|
| paket HTML (3.60.323) | `ff1fc4daf01ce1fd2d3113a09136f9c40809bbbe5b88454f987a3e50ce383ea3` | 92.540.895 |
| hakem HTML | `6f49499ad13ad37c425cb2dd16b1f13133d843373dc4898cd32d2cab219aa191` | 92.540.895 |
| imzasız AAB (bundletool doğrulandı, HTML birebir) | `7e334c6957279e8b96f25c8a4829f586f3518fefff7d2f477247926eeb8fcfbb` | 67.969.901 |

**Pinler RC1.1'e güncellendi** (Astra dosyaları; mantık değişmedi): hakem → `sunucu/kolosus/host.cjs`, `sunucu/duel/referee.cjs`, `sunucu/rc1/prepare.sh`;
paket → `sunucu/qa/mode-ledger.test.cjs`, `sunucu/rc1/qa-bundle.sh`, `sunucu/rc1/stage-client.cjs`. Ödül işlevi dilimi RC1 ile RC1.1'de bayt bayt aynı.
Astra'nın `sunucu/rc1/RC1-OPS.md` ve `QA.md` metinleri hâlâ RC1 549a61a / 3.60.322 diyor: Astra özel paketini RC1.1 ile yeniden doğrulamalı.

### Testler (yerel; canlı Render/Supabase/Play'e dokunulmadı)

- **P0** (`p0-tests.sh`, 2 dk 4 sn, 17 bölüm, hepsi geçti): DB zinciri 7/7 · Google PKCE/bulut 3/3 · dört koltuk el sıkışma 1/1 · kesilen 2v2 1/1 ·
  sunucu birim 13/13 · Kolosus 2v2 doğal maç (4 istemci + hakem, 4/4 aynı karar, yeniden bağlanma, hata 0) · gerçek sunucu girişi 1/1 ·
  Astra yeni: kalıcı hakem günlüğü + yeniden başlatma 1/1 · yetki 1/1 · geçiş provası 1/1 (`rc1_rehearsal`) · dokuz mod defteri 63 sonuç 1/1 ·
  QA istemci üretici + makbuz bağdaştırıcı 2/2 · yönetilen istemci 1/1 · iki koltuk düello hakemi 1/1 · düello→PostgreSQL 1/1 ·
  şampiyon onayı / düello bitişi / eski kayıt devri 3/3. `qa/import.test.cjs` çalıştırılamadı: Astra'nın yerel üretim şeması örneğindeki
  `afp_kt_verifier` rolünü istiyor (istemci HTML'inden bağımsız). Taban şema eşiği: `astra-sql-base.cjs` (Astra geçiş testinin önsözü + mode-ledger öncesi geçiş dosyaları).
- **Dokuz mod** × (800 normal, 740 düşük güç) = 18/18 zafer, her modda tek sonuç, hata 0, dış ağ 0; ödül/kupa/ilerleme farkları RC1 **ve** A15 ile birebir (`evidence/nine-modes-rc11.json`).
- **59 minyon** × (740 müttefik, 800 düşman): 59/59 çizim + saldırı, hata 0 (`evidence/m59-smoke-rc11.json`). Hasar sayıları koşudan koşuya değişiyor
  (aynı yapının iki koşusu 47/59 türde farklı): test zamanlamaya bağlı, gerileme değil.
- **M30 / M37 doğal savaş** (`m30m37_natural.cjs`, gerçek deste/el/enerji, doğal düşman yapay zekâsı): 740/tohum 3101 zafer 57,6 sn (M30 12 + M37 4 yakalama),
  800/tohum 3102 zafer 59,9 sn (M30 16 + M37 4), hata 0. M30 alev dalgası yerde hedefe ilerliyor; A15 ile aynı anlarda tek fark Dot'un yer işareti.
  M37 halkası merminin iniş noktasında. Görüntüler özel Drive kanıt paketinde (`evidence/m30m37-natural.json` yalnız meta veri).

### Performans: P1 atlas önbelleği GERİ ALINDI, gerçek darboğaz bulundu

Ortam: bulut konteyneri, 4 çekirdek, headless Chromium (oyun 4 çekirdeği düşük güç sayar → 30 FPS tavanı), 36→42 birim, 59 türün hepsi.
Android FPS ölçümü değildir. Ham sayılar: `evidence/perf-p1-p2.json` (`perf_rt.cjs`; `RT_FLUSH=1` tuvali her karede zorla boşaltır).

- **P1 (A13–A15 + efekt sayfaları hücre önbelleği):** gerçek zamanlı çizilen FPS değişmedi (30/60/120 sn: 7,80→7,78 · 7,51→7,09 · 7,18→7,70).
  Zorla boşaltılmış gerçek kare maliyeti p50 115,3 → 103,2 ms (yalnız %3–10). ImageBitmap hücreleri piksel-aynı değil (656 durumun 128'i aynı, en çok 255 fark);
  neden: ImageBitmap tarayıcının tembel görüntü çözme/ölçekleme yolundan farklı örnekleniyor (PNG'den çözülen hücre `Image`'ı birebir, ama kazanç yine küçük).
  Kullanıcı talimatı gereği başarısız optimizasyon geri alındı; `perf_p1.py` yalnız kayıt için duruyor.
- **Döküm (her kare bir çizici devre dışı, zorla boşaltma):** birim gövdeleri kapalı 111,9 → 5,2 ms; **`AF321.skin2D` kapalı 125,5 → 9,2 ms**;
  A13–A15 çizicileri kapalı ≈0 kazanç; yeni minyon atlası (`afpDrawAtlasUnit`) 1–10 ms. skin2D içinde: kupa arenası canlılık filtresi
  (`ctx.filter='saturate(1.18) contrast(1.025)'`) kapalı **125,5 → 40,5 ms**, takım kontur gölgesi (`shadowBlur=.8`) tek başına kapalı 69,4 ms.
  Neden: tuval API'si katman sınırı vermediği için her birim için tüm tuval (1110×540) boyunda katman açılıp filtre uygulanıyor.

### P2 ADAYI (yayın değil, kullanıcı onayı bekliyor): skin2D filtre/gölge katmanını birim sınırına kırpma

`perf_p2.py`: `af318SkinDraw` içinde çizimden hemen önce, aynı `save()` kapsamında, birimin önbellek tuvali dikdörtgenine (+8 tuval px + gölge payı)
`Path2D` kırpması. Filtre, gölge, ölçek, alfa, yumuşatma, poz, önbellek ve mekanik değişmez. Derleme: `--with-perf-p2` (varsayılan kapalı).

| 30/60/120 sn (gerçek zamanlı) | RC1.1 | P2 |
|---|---|---|
| çizilen FPS | 7,19 / 7,54 / 8,31 | **26,66 / 28,19 / 27,88** (30 tavanına yakın) |
| çizim p50 / p95 (120 sn) | 91,3 / 136,4 ms | **19,2 / 35,6 ms** |
| 33 ms'yi aşan kare (120 sn) | 805/998 | 207/3346 |
| gerçek kare maliyeti p50 / p95 / p99 (60 sn, zorla boşaltma) | 115,6 / 167,4 / 238,2 ms | **21,2 / 39,3 / 62,9 ms** |
| JS heap en çok / renderer RSS en çok | 247–324 / 1123–1275 MB | 248–304 / 1214–1281 MB |

Tam kare A/B (aynı duraklatılmış kare, kırpma kapalı/açık, tüm tuval; `pixeq_p2.cjs`; tekrar edilebilirlik 0): gölge-yalnız modda 740 ve 800'de
6/6 noktada **0 piksel fark**; kupa arenası filtresi açıkken karede **47–86 piksel, en çok 2–3/255** (8'i aşan yok) — birebir değil, gözle ayırt edilemez.
P2 adayı 3.60.324: paket `40c5bc00…`, hakem `cd15ed93…`, AAB `668272c5…`; P0 takımı geçti. Onay gelirse tek komutla yayın derlemesine girer
(hakem pini o zaman P2 hakemine güncellenir).

### Bu aşamada kontrol edilen ajan commitleri

Astra `16bb4be9` → `b82b6a03` (kalıcı hakem günlüğü, kapasite, SQL geçiş kiti, iki koltuk düello hakemi, QA istemci üretici; yalnız `sunucu/`) — birleştirildi.
Dot `a42d99af` (M12 RED), `cfc6ee5a` (M53 Sefer 1 kısmi), `ee84fd17` (M46 24 Canvas eşleşmesi) — yalnız belge, birleştirildi.
Komut merkezi `7848edaa`, `052188d7` — okundu (kayıt soyu, birleştirilmez). M46/M53 QA'da "TEST BEKLİYOR" (800/birleşik kabul açık), reddedilmedi; RC'de kalıyor.

**Drive (özel):** https://drive.google.com/drive/folders/1Rcj1T_tipBXxw0TfttTnTe_UwNxPuqWo — HTML 15 + AAB 11 parça, `RC1.1_Transfer_Manifest.json`
(parça hash'leri, Drive kimlikleri, hakem türetme), `RC1.1_Kanit_Gorseller_Loglar.zip`, `rc11-build-report.json`; alt klasör `P2_ADAY_3.60.324_ONAY_BEKLIYOR_yayin_degil`
(AAB 11 parça). Geri okuma: HTML part15 ve P2 AAB part11 hash'leri eşleşti.

**Açık ve kullanıcıya ait:** P2 onayı; fiziksel cihaz (özellikle kupa arenası kalabalık savaş FPS); Play Console son kodu + imza + yükleme;
canlı Render/Supabase dağıtımı ve üretim DB geçişi (onay gerekli); Astra'nın özel paketini RC1.1 ile yeniden doğrulaması.

---

## 12.12.2026 (3) — RC1.2 (3.60.324) RESMÎ ADAY: P2 onaylandı

Kullanıcı P2'yi onayladı. `build_rc.py` artık P2'yi her derlemede uygular (bayrak kaldırıldı); M12 ve P1 geri getirilmedi.
RC1.1 yedeği: dal `backup/release-phase28-rc11-e4112ced` + Drive klasörü `Arena_Faz28_RC1.1_3.60.323_2026-12-12` (silinmedi).

| Çıktı | SHA-256 | Bayt |
|---|---|---|
| paket HTML (3.60.324) | `40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e` | 92.541.377 |
| hakem HTML | `cd15ed9371d2beffd7a7f0077c87b099e0590051a244d6e96ac1ba21592d59ea` | 92.541.377 |
| imzasız AAB | `668272c5347a957837516224972719818db3fa0660066cf5473741e0b8dafe6f` | 67.969.916 |

Derleme 0 çakışma / 0 sözdizimi hatası; iki derleme ve onay öncesi aday çıktısı bayt bayt aynı.
Hakem pini: `sunucu/kolosus/host.cjs`, `sunucu/duel/referee.cjs`, `sunucu/rc1/prepare.sh`; istemci pini: `sunucu/qa/mode-ledger.test.cjs`,
`sunucu/rc1/qa-bundle.sh`, `sunucu/rc1/stage-client.cjs`. Depoda eski RC1/RC1.1 pini kalmadı.

**Astra:** `e37cb76b` (izole Supabase QA şema kurucusu `sunucu/rc1/qa-schema.cjs`) birleştirildi; yeni pin içermiyor.
**Import testi çözüldü:** `qa/import.test.cjs` üretimde zaten var olan Kolosus turnuva rollerini (`afp_kt_verifier`, `afp_kt_recovery`) ve
`enroll.sql`'i ön koşul alıyor; `astra-sql-base.cjs --import` bunları geçici veritabanında kurar. Test depo kopyasından koşar (göreli `qa/` fikstürleri).

**P0** (`p0-tests.sh`, 2 dk, **18 bölüm, 0 hata**): önceki 17 bölüm + imzalı eski kayıt devri (import) + Google QA kimliği.
**Dokuz mod** × (800, 740 düşük güç) 18/18 zafer; ödül/kupa/ilerleme farkları RC1.1 ve A15 ile birebir (`evidence/nine-modes-rc12.json`).
**59 minyon** × (740 müttefik, 800 düşman) 59/59 çizim + saldırı, hata 0 (`evidence/m59-smoke-rc12.json`).

**Drive (özel):** https://drive.google.com/drive/folders/1A8ZfXmmwH0EYl-m632S-owLIYAr_Mo_n — HTML 15 + AAB 11 parça, `RC1.2_Transfer_Manifest.json`,
`rc12-build-report.json`, `RC1.2_Kanit_Loglar.zip`. Geri okuma: HTML part15 hash eşleşti.

**Açık ve kullanıcıya ait:** fiziksel cihaz; Play Console son kodu + imza + yükleme; canlı Render/Supabase dağıtımı ve üretim DB geçişi (onay gerekli);
Astra'nın özel paketini 3.60.324 hash'leriyle yeniden doğrulaması.

---

## 12.12.2026 (4) — RC1.3 (3.60.325) aday: Dot 324 tarifleri + ChatGPT QA + ödül ekranı

| Çıktı | SHA-256 | Bayt |
|---|---|---|
| paket HTML | `50bd17e865f7e82f5f4db4e9ad7aded102eb0970fe8a0856c2598ee1a222da96` | 92.545.784 |
| hakem HTML | `ae90c6c0da13a1b18db2371b7a9a9f71c96b32f2c7ec3e6ec81e4c1baa60e3e6` | 92.545.784 |
| imzasız AAB (65 giriş, bundletool doğrulandı) | `16f057d210e7c75e3b69425cf2c29a76dde072969da8d8a1ccdf6f2b0165c397` | 67.971.325 |

İki derleme bayt bayt aynı, 0 çakışma, 0 sözdizimi hatası. P2, C1, C3, C5 V2 korunuyor; C2, C4, P1, M12 yok.

- **Dot 324 tarifleri** (özel Drive paketleri, `qa/v317-full-audit/integration-phase28/dot-rc12/`): M22, M24, M31, M33, M36, M44, M47, M52, M54, M59 —
  her biri Dot'un kaydettiği aday SHA-256'sını 3.60.324 üzerinde birebir verir (10/10). M06 ve M11 değişmeyen eski tariflerle (çapalar aynı).
  **Dışarıda:** M28, M32 (Dot'un 324 kodu yayımlanmadı; eski tarif farklı çıktı).
- **Ödül ekranı hızlandırması** (Dot reward-ui-fast, 324 aralıkları). **Yankı İstilası CSS düzeltmesi** 324'te zaten vardı.
- **ChatGPT QA c2ee12c2:** bulut geri yükleme koruması + teşhis yaşam döngüsü (HTML, hakem dahil); P0 pipefail, makbuz birikimi,
  yeniden bağlanma süresi, mod makbuzu tekrar (kaynak). QA-sabitli Android koruma ve sabit pin yamaları genel biçimde uygulandı.
- **Astra** `7d8860a4` dahil birleştirildi; RC1.2 için QA paketine sabitlediği pinler RC1.3 hash'lerine eşitlendi (`sunucu/qa/rc12/` kayıtları Astra'nın).

**Testler (son derleme):** P0 20 bölüm geçti (pipefail + sabit hash kapısı; Kolosus 2v2 4 istemci, boss isabeti, yeniden bağlanma, hata 0;
Astra facts/journal/import/duel/Google QA dahil). Dokuz mod × 800/740 18/18, farklar RC1.1/RC1.2 ile birebir. 59 minyon × 2: 59/59, hata 0.
Performans (30/60/120 sn kalabalık): çizilen FPS 27,1 / 28,6 / 29,4; gerçek kare maliyeti p50 21,4 ms, p99 73 ms; RSS ≤1,32 GB; hata 0.
Savaş motoru ölçümü: 30 birim kalabalıkta saldırmadan bekleme 0, gövde derinlik ters sırası 0; 740 doğal maçta tek işaret Dövüş Ustası'nın
**portal kilidi** (tasarım: portala vurmaya başlayan birim portal ayaktayken sonradan gelen minyona dönmez) — hata değil.

**Drive (özel):** https://drive.google.com/drive/folders/1siuwBjGFrGa3AfIt0dSmFrIh9QLxFEgm — HTML 15 + AAB 11 parça, manifest, derleme raporu; AAB part11 geri okuma eşleşti.
**Açık:** fiziksel cihaz; Play Console son kodu + imza + yükleme; canlı dağıtım ve üretim DB (onay gerekli); Dot M28/M32 324 kodu.

### RC1.3 NİHAİ (Astra 7d3f131 ile hizalı)
Astra, ChatGPT'nin hesap yuvası koruması ve hesap geri alma düzeltmelerini derleyiciye ekledi (c0f1cee3); Claude derlemesi Astra'nın pinlerini birebir verdi:
paket `f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5`, hakem `054266195f8c9fe2c5ddad47a5fb082dc8b0f9be459631a831be7d543dd64b36`,
imzasız AAB `ca616e38d7f8ead50a9fc291e7f2feb9acecfced5d98d669bef6a0c233969bd6` (3.60.325, 65 giriş, gömülü HTML eşit).
Etkilenen testler: P0 20/20, hesap QA 25/25, dokuz mod 18/18 (farklar değişmedi), 60 sn kalabalık 28,4 FPS / p50 14,8 ms / RSS ≤1,23 GB,
kalabalıkta bekleme 0 ve derinlik 0. Savaş/çizim kodu değişmediği için 59 minyon testi 50bd17e8 sonucu geçerli.
Drive: https://drive.google.com/drive/folders/1nTVUAKGwpQX6Ax0Lyq_ebdcfqdRK_xxg (26 parça + manifest; geri okuma eşleşti).
Taslak 50bd17e8 AAB'si aynı sürüm kodunu taşır; yüklenmemeli.
**Yayın kapısı açık:** gerçek Google hesabıyla giriş testi Astra'dan teslim alınmadı; fiziksel cihaz; imza ve Play (kullanıcı onayı).

---

## 12.12.2026 (5) — RC1.4 (3.60.326) aday
Eklenenler: ChatGPT d3ca799 elle kayıt yükleme/içe aktarma/sıfırlama hesap kilidi, f777ea2 onaylı sıfırlamada otomatik snapshot temizliği
(her iki adım ChatGPT'nin hash'lerini birebir verdi: 0ad5a012…, 5671984e…); Dot M28+M32 ve M38+M39+M40 325 teslimleri (Dot araçları
1de35c88… ve d513e802… adaylarını birebir verdi; `dot-rc13/`). Eski M12 kullanılmadı. İçerik değiştiği için sürüm kodu 326.
Paket `85a40a1154c94154c136b3017fd94b4f15344e5120c49cfb9dbec418d0de54ca`, hakem `8f67cb95cfc2ba1cebf36a50e655d683fe77e4a89b142547e9a0227820d210f1`,
imzasız AAB `fb0212a26efa05a8f5cdd6f61455710bf599aace64246660a381066c7eb49c86` (65 giriş, gömülü HTML eşit); iki derleme bayt bayt aynı.
Etkilenen testler: P0 20/20; ChatGPT 53/53; dokuz mod 18/18 (farklar değişmedi); 59/59 minyon × 2; 60 sn kalabalık 27,7 FPS, p50 17,4 ms, RSS ≤1,24 GB;
kalabalıkta bekleme 0, derinlik 0. Drive: https://drive.google.com/drive/folders/1lgfCMIAMf4VLNBLP_6YvC3bMBNCdwwg4 (26 parça + manifest, geri okuma eşleşti).
**Yayın onayı yok:** gerçek Google girişi ve fiziksel cihaz doğrulanmadı; imza ve Play kullanıcı onayında.

## 12.12.2026 (6) — RC1.4b (3.60.326) Astra bulut kayıt koruması
Astra 1005176 birleştirildi (`qa_reset_cloud_guard`): yerel sıfırlama otomatik bulut eşitlemesini durdurur; buluttan geri yükleme veya onaylı yedekleme yeniden açar.
Derleme Astra'nın sabitlerini birebir verdi: paket `256d9a5709ea529af7c95d904d97996a0ab00a7f81d29d3379d3d83d57fac0b6`, hakem `6dab19e9811c3d056f82c9b33d59c2a73acd60cdb02a869983cbdc8e8fbae722`;
imzasız AAB `e6564996d900d0499716ebcc5ed03a568be24876eb45fa52e3a7cae60fa63449` (gömülü HTML eşit).
Kök neden kanıtı: reset-cloud testi düzeltmesiz 85a40a11… üzerinde bulut kaydını 9999 → 250 krediye eziyor (2/2 başarısız); yeni pakette 0 yazma, bulut korunuyor (2/2 geçti).
Etkilenen testler: P0 21/21 (reset-cloud eklendi), ChatGPT hesap korumaları 61/61. Dokuz mod/minyon/performans tekrarlanmadı (oyun koduna dokunulmadı).
Drive: https://drive.google.com/drive/folders/1bb7P-cMeL1pC1IeodAnnmbw55sjEUtKM (26 parça + manifest, geri okuma eşleşti). Önceki RC1.4 yedeği silinmedi.
**Yayın onayı yok:** gerçek Google girişi ve fiziksel cihaz doğrulanmadı.

## 13.12.2026 (7) — RC1.5 (3.60.327) entegrasyon adayı · yayın kararı: HAZIR DEĞİL
Dal `claude/gifted-franklin-reqx21` (taban release 066c50be; ChatGPT `qa/phase28-m59-m11` 06bbf00d ve onun içindeki `qa/phase28-rc14b-restore-integration` a76667c8 dahil).
Tek komut: `bash yayin/rc1/rebuild-rc15.sh FL3/index.html YENI_OZEL_KLASOR`. FL3 a210e0a4 → QA326 (Astra WK2/yankı/bulut/terk) bcd7f00e → C55 → FX → Swing 0372e5c3 →
M10 11ca4706 → Claude M59 8b4465ad → ChatGPT M11 0fde819a → damga 327 + hakem 316. Her adım giriş hash kapılı.

| Çıktı | SHA-256 | Bayt |
|---|---|---|
| paket HTML 3.60.327 | `94a8747f45e986498c8d38d91d1d527a26df0fb700a7c5883f64591a3afc21da` | 121.567.343 |
| hakem HTML | `35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b` | 121.567.343 |
| imzasız AAB (65 giriş, bundletool doğrulandı, iki derleme bayt bayt aynı) | `5959f781336551ae6c52371c8075a33b886902ae841a4b9c4c1ead2ae56e38a0` | 89.800.102 |
| test APK `com.arenaforgepro.game.v327test` (debug anahtarı) | `273bb21b061855ac87445159615a8a6557a4f8dea2463480cc2923f571a578a2` | 92.097.186 |

Pinler yeni pakete/hakeme güncellendi: `sunucu/kolosus/host.cjs`, `sunucu/duel/referee.cjs`, `sunucu/rc1/prepare.sh`, `sunucu/qa/mode-ledger.test.cjs`, `sunucu/rc1/qa-bundle.sh`,
`sunucu/rc1/stage-client.cjs`, `yayin/rc1/native_rc.cjs`, `yayin/rc1/p0-tests.sh`.

**Testler (yerel; canlı Render/Supabase/Play'e yazılmadı):**
- P0 23 bölüm, 0 hata (`evidence/p0-rc15.txt`): DB zinciri 7/7, Google PKCE paket üzerinde 2/2, dört koltuk el sıkışma, kesilen 2v2, birim 14/14 (Dot terminal teslim dahil),
  Kolosus 2v2 4 Chromium istemci + hakem (4/4 aynı karar, boss isabeti, yeniden bağlanma, hata 0), gerçek sunucu girişi, kalıcı hakem günlüğü, SQL yetki/geçiş/63 sonuçlu defter,
  düello hakemi ve PostgreSQL, şampiyon/düello bitişi/kayıt, imzalı devir, facts/journal, sıfırlama sonrası bulut koruması 2/2, geri yükleme/yazma yarışı 7/7, Google QA kimliği.
- ChatGPT hesap/bulut korumaları 81/81. Ek: `qa/seed`, `qa/google-sync-qa`, `qa/social` (üretim fonksiyon tanımlarına karşı; salt okunur alındı, yerel geçici PostgreSQL).
- Dokuz mod (`qa/rc15/nine.cjs`, gerçek motor, ağ kapalı, sonuç ayarı yok): 800/740 zafer 18/18 ve mağlubiyet 18/18; damgalı pakette 800 zafer 9/9.
  Aynı tohumla taban bcd7f00e ile kart sırası ve ödül/defter farkları eşit (Arena/Kolosus süre ve sancak sandığı koşudan koşuya değişiyor: tabanın kendi tekrarı da farklı).
- Gökyüzü sayacı: gerçek mağlubiyet sonrası hub 0Z/1M = profil defteri 0Z/1M (RC1.4b'deki tutarsızlık görülmedi).
- 59 minyon smoke 740 müttefik / 800 düşman: 59/59 çizim + saldırı, 0 hata. 60 sn 42 birim kalabalık 740: 29,79 FPS (30 tavan), çizim p50 3,5 ms, kare p99 16 ms,
  heap 295→242 MB, RSS ≤806 MB (masaüstü yazılımsal Canvas; Android değil).

**Test düzeltmeleri (kök neden: ChatGPT QA326 manuel bulut çiti, Astra/ChatGPT testleri bundan önce yazılmıştı; ürün hatası değil):** reset-cloud sandbox'ına `PROFILE_KEY`,
cloud-restore-guard'a `af3259ProfileWriteLocked` + yazma kapısı dilimi; write-lock 6. testte reddi önce manuel çitin vermesi kabul edildi (gönderim 0 ve bulut değişmedi doğrulaması duruyor);
fixed-pins RC1.2 sabiti RC1.5 paketine. Hiçbir doğrulama gevşetilmedi.

**Görsel kararlar:** ChatGPT M11 0fde819a kabul (özel/saldırı karelerinde sopa bütün, mekanik 0 fark, ölüm aynı). M13 balta bölge denemesi RED (normal saldırıda ağız kayboldu; kök neden
saldırı pozunda silah kemiğinin uzaması). M12 ikinci darbe ve M13 açık; reddedilmiş M12 yaması geri getirilmedi.

**Supabase (salt okunur):** üretim `lvjivtnnclaotayncavj` 17 migration, son v309; RC1 sunucu migrationları uygulanmamış. Paket yalnız üretim Supabase ve Render'ı gösteriyor.
Advisor uyarıları (değiştirilmedi): 2 mutable search_path, 25 authenticated SECURITY DEFINER RPC, sızdırılmış parola koruması kapalı.

**Açık ve kullanıcıya ait:** fiziksel Realme C55; gerçek Google girişi; üretim Supabase/Render geçişi (onay); dört gerçek oyunculu 2v2 ve canlı 1v1; Play Console son kodu (327 öneri),
yükleme anahtarıyla imza ve yükleme; Drive kotası dolu olduğu için HTML/AAB/APK özel yedeği yüklenmedi (yerelde, tek komutla yeniden üretilebilir).
