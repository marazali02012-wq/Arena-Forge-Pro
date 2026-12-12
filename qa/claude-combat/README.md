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
