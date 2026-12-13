# RC1.5 • Kolosus 2v2, üç koridorlu hakem karşılaştırması

**Geçti:** Duet [678dc0d5](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/678dc0d5fb4407f89d5c49c7b119c80c0d5436da) RNG ayırımıyla yeni ve asimetrik kurulumda Chromium → Node VM. Bu, önceki tek koridorlu koşunun tekrarı değil.

- Hakem HTML SHA-256: `35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b`; VM paketi: `88a04e190e8c24bf7386c62149416a5019472077cb978595a58f4040e865ae0e`; RNG git blob: `3e702c2d6acb7e5fbe982a2a1ff63de59d135e9f`.
- Seed 271828; yerel Chromium 740×360; dört sanal koltuk, üç koridor; 100 ms motor adımı. Komut listesi ilk çalıştırmada Chromium'da üretildi, VM'ye aynı adımlarda verildi. 61 kart komutunun 61'i iki tarafta kabul edildi; koltuk başına 15/16/15/15, koridor başına 21/22/18.
- Başlangıç dahil 729 örnekte portal canı, boss canı/skoru/sahipliği, minyon kimliği/takımı/türü/koridoru/konumu/canı, hedef ve oyuncu kaynakları eşleşti. En çok 30 eşzamanlı minyon; boss canı en düşük 2,8. 72,8 oyun saniyesinde iki hakem de B takımı dedi. Chromium sayfa hatası 0; VM görsel yükleme uyarıları verdi. Tam durum hash'leri eşit değil; ilk katı fark boss kontrolündeki işaretli sıfır, efekt/mezar verileri kabul kapsamı değil.
- Bu kontrollü yerel motor karşılaştırmasıdır. Dört gerçek oyuncu, normal eşleşme, PG kayıt/kurtarma/ödül, gerçek cihaz veya canlı servis testi değildir. Birleşik yayın sürümü değiştirilmedi.

Komut listesinin SHA-256 değeri: `f556d8e499beeb23647d44f9bb43527a3cd92624072b1e60c563271cef7195b7`. Tam yerel JSON kaydı SHA-256: `bb6cc8d5110bc127ed0a40b2f4ee8372dca82e563c3702ee51f5beec04481f23`.

<details>
<summary>Sentetik test kayıtları</summary>

```json
{
  "candidate": "678dc0d5",
  "blob": "3e702c2d6acb7e5fbe982a2a1ff63de59d135e9f",
  "mode": "four",
  "seed": 271828,
  "kinds": [
    "chrome-sim",
    "vm"
  ],
  "green": true,
  "tape": [
    {
      "tick": 35,
      "seat": 1,
      "cardId": 8,
      "lane": 2,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 35,
      "seat": 2,
      "cardId": 8,
      "lane": 0,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 35,
      "seat": 3,
      "cardId": 4,
      "lane": 1,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 35,
      "seat": 4,
      "cardId": 4,
      "lane": 2,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 70,
      "seat": 1,
      "cardId": 2,
      "lane": 0,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 70,
      "seat": 2,
      "cardId": 2,
      "lane": 1,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 70,
      "seat": 3,
      "cardId": 5,
      "lane": 2,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 70,
      "seat": 4,
      "cardId": 8,
      "lane": 0,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 105,
      "seat": 2,
      "cardId": 1,
      "lane": 2,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 105,
      "seat": 3,
      "cardId": 8,
      "lane": 0,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 105,
      "seat": 4,
      "cardId": 2,
      "lane": 1,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 140,
      "seat": 1,
      "cardId": 9,
      "lane": 2,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 140,
      "seat": 2,
      "cardId": 4,
      "lane": 0,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 140,
      "seat": 3,
      "cardId": 3,
      "lane": 1,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 175,
      "seat": 4,
      "cardId": 10,
      "lane": 0,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 210,
      "seat": 1,
      "cardId": 3,
      "lane": 1,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 210,
      "seat": 2,
      "cardId": 10,
      "lane": 2,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 210,
      "seat": 3,
      "cardId": 10,
      "lane": 0,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 210,
      "seat": 4,
      "cardId": 5,
      "lane": 1,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 245,
      "seat": 3,
      "cardId": 1,
      "lane": 1,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 280,
      "seat": 1,
      "cardId": 10,
      "lane": 0,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 280,
      "seat": 2,
      "cardId": 9,
      "lane": 1,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 280,
      "seat": 4,
      "cardId": 6,
      "lane": 0,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 315,
      "seat": 1,
      "cardId": 11,
      "lane": 1,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 315,
      "seat": 2,
      "cardId": 6,
      "lane": 2,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 315,
      "seat": 4,
      "cardId": 11,
      "lane": 1,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 350,
      "seat": 1,
      "cardId": 4,
      "lane": 2,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 350,
      "seat": 3,
      "cardId": 11,
      "lane": 1,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 350,
      "seat": 4,
      "cardId": 1,
      "lane": 2,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 385,
      "seat": 1,
      "cardId": 5,
      "lane": 0,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 385,
      "seat": 2,
      "cardId": 11,
      "lane": 1,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 420,
      "seat": 1,
      "cardId": 1,
      "lane": 1,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 420,
      "seat": 2,
      "cardId": 3,
      "lane": 2,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 420,
      "seat": 3,
      "cardId": 7,
      "lane": 0,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 420,
      "seat": 4,
      "cardId": 3,
      "lane": 1,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 455,
      "seat": 1,
      "cardId": 1,
      "lane": 2,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 455,
      "seat": 2,
      "cardId": 5,
      "lane": 0,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 455,
      "seat": 3,
      "cardId": 2,
      "lane": 1,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 455,
      "seat": 4,
      "cardId": 9,
      "lane": 2,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 490,
      "seat": 2,
      "cardId": 1,
      "lane": 1,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 490,
      "seat": 3,
      "cardId": 8,
      "lane": 2,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 490,
      "seat": 4,
      "cardId": 1,
      "lane": 0,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 525,
      "seat": 1,
      "cardId": 6,
      "lane": 1,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 525,
      "seat": 3,
      "cardId": 9,
      "lane": 0,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 525,
      "seat": 4,
      "cardId": 2,
      "lane": 1,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 560,
      "seat": 1,
      "cardId": 3,
      "lane": 2,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 560,
      "seat": 2,
      "cardId": 6,
      "lane": 0,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 595,
      "seat": 1,
      "cardId": 11,
      "lane": 0,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 595,
      "seat": 2,
      "cardId": 11,
      "lane": 1,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 595,
      "seat": 3,
      "cardId": 12,
      "lane": 2,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 595,
      "seat": 4,
      "cardId": 12,
      "lane": 0,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 630,
      "seat": 1,
      "cardId": 5,
      "lane": 1,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 630,
      "seat": 2,
      "cardId": 10,
      "lane": 2,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 630,
      "seat": 3,
      "cardId": 5,
      "lane": 0,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 665,
      "seat": 2,
      "cardId": 4,
      "lane": 0,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 665,
      "seat": 3,
      "cardId": 4,
      "lane": 1,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 665,
      "seat": 4,
      "cardId": 10,
      "lane": 2,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 700,
      "seat": 1,
      "cardId": 9,
      "lane": 0,
      "x": 0.26,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 700,
      "seat": 2,
      "cardId": 8,
      "lane": 1,
      "x": 0.38,
      "side": "ally",
      "ok": true
    },
    {
      "tick": 700,
      "seat": 3,
      "cardId": 2,
      "lane": 2,
      "x": 0.74,
      "side": "enemy",
      "ok": true
    },
    {
      "tick": 700,
      "seat": 4,
      "cardId": 11,
      "lane": 0,
      "x": 0.62,
      "side": "enemy",
      "ok": true
    }
  ],
  "result": {
    "aRows": 729,
    "bRows": 729,
    "terminalA": {
      "winner": "B"
    },
    "terminalB": {
      "winner": "B"
    },
    "groups": {
      "portal": null,
      "entity": null,
      "target": null,
      "boss": null
    },
    "witnessA": {
      "bossFrom": 1000,
      "bossMin": 2.800000000001205,
      "bossTo": 1000,
      "bySeat": [
        15,
        16,
        15,
        15
      ],
      "maxUnits": 30,
      "targetRows": 661,
      "portalFrom": {
        "ally": [
          39819,
          39819,
          39819
        ],
        "enemy": [
          39819,
          39819,
          39819
        ]
      },
      "portalTo": {
        "ally": [
          31959,
          31959,
          31959
        ],
        "enemy": [
          29572,
          29572,
          29572
        ]
      },
      "tapeHash": "f556d8e499beeb23647d44f9bb43527a3cd92624072b1e60c563271cef7195b7"
    },
    "witnessB": {
      "bossFrom": 1000,
      "bossMin": 2.800000000001205,
      "bossTo": 1000,
      "bySeat": [
        15,
        16,
        15,
        15
      ],
      "maxUnits": 30,
      "targetRows": 661,
      "portalFrom": {
        "ally": [
          39819,
          39819,
          39819
        ],
        "enemy": [
          39819,
          39819,
          39819
        ]
      },
      "portalTo": {
        "ally": [
          31959,
          31959,
          31959
        ],
        "enemy": [
          29572,
          29572,
          29572
        ]
      },
      "tapeHash": "f556d8e499beeb23647d44f9bb43527a3cd92624072b1e60c563271cef7195b7"
    },
    "strict": {
      "tick": 0,
      "first": {
        "path": "/views/0/snapshot/colossus/control",
        "a": 0,
        "b": 0
      },
      "clock": [
        0,
        0
      ],
      "rng": [
        null,
        null
      ]
    },
    "commandsA": 61,
    "commandsB": 61,
    "digestA": "ecfe7b71d2bc1e7ee31c8620ad256e6a803e4b0ab32ae3cc2e8711e66001d773",
    "digestB": "da8597e2d548aa82586c920014ba166ff283a43b706a6267ec93f005c191066a",
    "lanes": [
      0,
      1,
      2
    ]
  }
}
```

</details>
