# Kolosus 2v2 • PostgreSQL ile maç kurtarma

**Geçti (izole QA):** [75541780](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/755417805d7c02c1cfac647c1af8e23d91c5fae1) birleşik adayının 2v2 gateway, kuyruk, oturum, hakem host'u ve PostgreSQL günlük adaptörü. 8 ilgili Git blob'u GitHub ile karşılaştırıldı. Temp PostgreSQL 17.12, 4 gerçek yerel WebSocket, 4 sentetik kimlik, rolü `service_role` olan DB bağlayıcısı, exact VM `88a04e190e8c24bf7386c62149416a5019472077cb978595a58f4040e865ae0e`, RNG2. Maç saatinde 100 ms normal adım aralığı değişmedi. Gerçek Supabase Auth yerine sentetik test kimlik doğrulaması kullanıldı; uygulamanın diğer sunucu katmanları sahnelenmedi.

1. Dört koltuk hazır oldu ve her biri bir kart oynadı. 5,1 oyun saniyesi, PostgreSQL günlüğü sıra 56, henüz sonuç yok. İlk hakem sunucu süreci sonlandırıldı.
2. İkinci süreç aynı PostgreSQL kaydını ve `:vm-sim:rng2` motor kimliğini yükledi. İstemciler 3, 4, 2, 1 sırasıyla yeniden bağlandı; oda, tohum, takım, koltuk ve her oyuncunun son onaylı komut sırası aynı kaldı. Dördü de yeniden kart oynadı.
3. 28,7 oyun saniyesi, dört istemci birer sonuç aldı: B. PostgreSQL'de doğrulanmış tek sonuç, dört sıralı koltuk, açık günlük sıfır. Üçüncü hakem başlangıcında geri yüklenecek eski oda yoktu; DB tekrar açılıp aynı tek sonucun B olduğu ayrıca okundu. Bu mod sıralamasızdır, kupa/cüzdan ödemesi sınanmadı.

Önceki [`pg-restart.test.cjs`](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/755417805d7c02c1cfac647c1af8e23d91c5fae1/sunucu/kolosus/pg-restart.test.cjs) dört taklit bağlantıyla yeniden bağlanmadan sonra duruyordu. Bu koşu gerçek yerel WebSocket ve terminal/kalıcı sonuç şartını ekledi. İlk deneme, QA kurulumunda PostgreSQL adaptörü ile VM host'a farklı motor konfigürasyonu verilince durdu; test kurulumu düzeltilip yeni boş DB ile tekrarlandı. Ürün dosyası değişmedi. VM görsel kaynak uyarıları verdi; bu görsel test veya Chromium hakem kurtarma testi değil. Kesintisiz referans maç ile terminal eşdeğerliği ayrı. Render, canlı, gerçek oyuncu, Android, ranked kupa ve imzalama kapsam dışı.

- RED olmayan son koşu çıkış kodu 0; temp DB kapatıldı.
- Yerel ham koşu SHA-256: `82f5f0a94740a71f0d743cb0e1a336cbe4861f1ce7d1835bd13a0c2aaab89397`.
- Son DB okuması SHA-256: `80c9e34cc89aa7da124ba2d25eba6c4f12af97f99bbc73c688d0a74db10ab0ec`.
- Kullanılan test betiği SHA-256: `1656068e96e9ccec6b642a355f58958d482962d54a8e76bbab2a7ac66c1d6757`. Ürün ve paket değişikliği yok; QA kaydı ayrı.

```json
[
  {
    "phase": "persisted-before-restart",
    "elapsed": 5.099999999999998,
    "seq": 56,
    "accepted": [
      1,
      1,
      1,
      1
    ],
    "pin": "35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b:vm-sim:rng2"
  },
  {
    "phase": "resumed",
    "peers": [
      {
        "seat": 1,
        "team": "A",
        "lastSeq": 1,
        "elapsed": 5.099999999999998,
        "minions": 10
      },
      {
        "seat": 2,
        "team": "A",
        "lastSeq": 1,
        "elapsed": 5.099999999999998,
        "minions": 10
      },
      {
        "seat": 3,
        "team": "B",
        "lastSeq": 1,
        "elapsed": 5.099999999999998,
        "minions": 10
      },
      {
        "seat": 4,
        "team": "B",
        "lastSeq": 1,
        "elapsed": 5.099999999999998,
        "minions": 10
      }
    ]
  },
  {
    "phase": "pass",
    "db": "17.12",
    "shots": [
      5,
      5,
      6,
      6
    ],
    "verdict": "B",
    "bossMin": 2.8000000000015177,
    "elapsed": 28.700000000000138,
    "resultRows": 1,
    "orderedSeats": [
      1,
      2,
      3,
      4
    ],
    "pending": 0,
    "thirdProcessSaved": 0
  },
  {
    "mode_id": "colossus",
    "status": "finished",
    "verified": true,
    "result_json": {
      "kind": "four_seat",
      "teams": [
        "A",
        "A",
        "B",
        "B"
      ],
      "ranked": false,
      "winner": "B"
    },
    "seats": 4,
    "pending": 0
  }
]
```
