# 59 minyon, tarayıcısız hakemde (4 çevrim içi düello modu)

Araç: `sunucu/qa/m59-referee.cjs`. Özel paket `AFP_DUEL_PACK` ister; paket bu depoya yazılmaz. Paket yoksa `SKIP` der.

```
AFP_DUEL_PACK=/özel/arena.engine.json node sunucu/qa/m59-referee.cjs          # koltuk 1 kartı oynar
AFP_DUEL_PACK=/özel/arena.engine.json SWAP=1 node sunucu/qa/m59-referee.cjs   # koltuk 2 kartı oynar
```

Her satır bir minyon ve bir mod. Motor VM hakemi (pin `35ebb6a9`, rng ayrımı), tohum 7.

1. Evre 1: kimse oynamaz, altın tavanı süreyle büyür. Hedef kart karşılanınca oynanır, hakem kabul etmeli.
2. Evre 2: iki koltuk 20 adımda bir kart oynar, hakem sonuç verene kadar.
3. Aynı satır iki kez çalışır. Son durumun hash'i aynı olmalı.

Geçme ölçütü: kart kabul edildi, birim sahaya çıktı, hata yok, sonuç verildi, hash aynı.

## Sonuç (13 Aralık 2026)

| Koşu | Satır | Kabul | Birim çıktı | Aynı hash | Hata |
|---|---|---|---|---|---|
| Koltuk 1 (arena, secret, dark, flag) | 236 | 236 | 236 | 236 | 0 |
| Koltuk 2, `SWAP=1` | 236 | 236 | 236 | 236 | 0 |

İki koşuda da iki koltuk da maç kazanabiliyor. Kazanan dağılımı rastgele kart sırasından gelir, denge ölçümü değildir.

## Bulunan ve düzeltilen araç hataları (oyunda değil)

- İlk taramada bütün sonuçlar koltuk 1 lehineydi. Kök neden: araç koltuk 2'nin `x` değerini aynalamıyordu. Gerçek sunucu bunu `duel/referee.cjs` içinde `1-x` ile yapar. Düzeltilince dağılım dengelendi (30/29).
- `SWAP=1` ilk koşuda hiçbir kartı oynatmadı. Kök neden: tohum 7, deste sırası 0'ı koltuk 1'in, sırası 4'ü koltuk 2'nin açılış eline verir. Evre 1'de kimse oynamadığı için hedef kart elde olmalı. Araç artık `SWAP=1` için hedefi 4. sıraya koyar.
- Sadece Savaş Bileti minyonu (v3.60.182) profilde `afp182PremiumMinionsOwned` ister, yoksa `invalid_loadout`. Bu oyunun bilinçli kuralı. Araç bunu profile ekler.

## Kapsam dışı

- 2v2 Kolosus: `kolosus/*.test.cjs` ve `headless/rng-split.test.cjs` kapsar.
- İstemcide çalışan tek oyunculu modlar: bu hakem onları çalıştırmaz. Buradan ölçülmedi.
- Chromium ile birebir karşılaştırma: bu ortamda Chromium yok. Bu iş Dot'ta.
