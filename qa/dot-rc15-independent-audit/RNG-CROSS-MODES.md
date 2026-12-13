# Duet 678dc0d5 · gerçek Chromium–VM bağımsız kabul

2026-12-13. Exact 35ebb6a9 hakem, 678dc0d5 `refereeInit` (Git blob 3e702c2d6acb7e5fbe982a2a1ff63de59d135e9f) iki tarafta, eşit sim saati. İlk kayıt motorunun kabul ettiği olağan hamleler diğer motora aynı adımlarda/sırada sunuldu. Ağ, PostgreSQL, canlı, telefon yok.

| Mod | Tohum / kayıt yönü | Hamle | Örnek | Sonuç |
|---|---|---:|---:|---|
| Arena 1v1 | 4321 / Chromium → VM | 25/25 | 569 | İkisinde koltuk 1, 56,8 sn |
| Kolosus 2v2 | yeni 777 / VM → Chromium | 45/45 | 536 | İkisinde B, 53,5 sn |

Her iki durumda gözlenen portal HP, birim/konum/HP/hedef, hakem istatistiği ve el/enerji eş; 2v2 boss HP/sahip/skor eş, minimum 2,8. 2v2'de portallar baştan sona tam HP; önceki ayrı 4321 koşusu [d3e13c4f](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/d3e13c4fae7f4a84f2cb095e93030d8c2430aefd). Tam snapshot hash'leri eş değil: 1v1 hasar yazısı konumunda ondalık fark, 2v2 kontrol değerinde +0/−0. Savaş RNG çağrıları ayrı ölçülmedi. Bu üç yerel senaryo ölçülen mekanikler için GREEN, genel yayın onayı değil.

Arena tape `f2ceb78a6cfec851d2c6f4a5bb00caf4ca414f33cb8fcb39ea664dcbe4f07a44`, held-out 2v2 tape `d6c97edf4b94d2448dc77563476397559da788469228e3da2ca9392e628307d0`. Özel yerel raw SHA Arena `53c744e7e5ef199f232e21a22f1255f4c4c67a15c3019942dbd65b0ba1bb9543`, Kolosus `93e38cac168ad19e9e0ad470e674bc932c44980e4497e6467ae9e240d29cdcb0`, harness `e8547f369cbc1c6f5593d5c47156498250a448d1814011321b0b22caa8361035` doğrulandı. Özel kaynak/raw katılmaz. Açık: Render gerçek 512 MiB kapasitesi, Auth tam restore, 2v2 PostgreSQL motor kimliği ve 1v1 güncel PG/WS korumaları, final APK/fiziksel. Canlı/Play değişmedi.
