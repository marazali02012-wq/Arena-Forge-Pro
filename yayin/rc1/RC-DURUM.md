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
