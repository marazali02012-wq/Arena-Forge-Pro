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
