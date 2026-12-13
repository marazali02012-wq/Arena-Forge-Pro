# 512 MiB yük ve sızıntı testi (RC1.5, 3.60.327)

`sunucu/qa/soak.test.cjs`: aşamalı `server.js`, tarayıcısız VM hakemi (`AFP_REFEREE_ENGINE=vm`, `rng-split` açık),
iki günlük de PostgreSQL'de (`AFP_JOURNAL=postgres`, `AFP_DUEL_JOURNAL=postgres`, disk yok, `AFP_FOUR_MAX=1`).
Her turda bir 1v1 ve bir 4 koltuk maçı aynı anda oynanır; oyuncular gerçek WebSocket istemcileridir.
Yalnız zamanlayıcılar hızlandırılır (10 ms); simülasyon adımı 100 ms kalır.

Her turdan sonra önceden yüklenen `soak-probe.cjs` iki tam GC yapıp yığını okur. Sızıntı ölçütü: 2..N turlarında yığının
en küçük kareler eğimi < 1 MiB/tur. Tepe: süreç VmHWM < 512 MiB. Her maç `afp_mode_matches` tablosunda tam bir kez,
tur sonunda `afp_running_duel` ve `afp_running_four` boş.

## 13 Aralık 2026 ölçümü (bu ortam, disposable PostgreSQL)

| Koşu | Maç | Yığın (GC sonrası) | Eğim | Tepe RSS |
|---|---|---|---|---|
| 4 tur | 8 | 60,2 → 59,9 MiB | −0,4 MiB/tur | 304 MiB |
| 40 tur + taşma çifti | 80 | 60,5 → 60,9 MiB | 0,05 MiB/tur | 360,5 MiB |

80 maçın hepsi tek kez yerleşti; günlükte satır kalmadı. Tepe, 1. turda üçüncü bir 1v1 çiftinin bağlandığı anda.

**Taşma davranışı (eski, 1 yuva):** 1v1 yuvası tekken bir 1v1 sürerken eşleşen ikinci çift `MATCH_PERSISTENCE_FAILED`
(`duel_unavailable`) alıp bağlantısı kapanıyordu. Bu artık yok: aşağıdaki çoklu 1v1 bölümüne bak.

## Çoklu 1v1 ve kapasite (13 Aralık 2026, gerçek 100 ms adım)

`AFP_SOAK_DUELS=N` ile her turda N adet 1v1 ve bir 2v2 Kolosus aynı anda oynandı (`AFP_SOAK_TICK_MS=100`, gerçek hız).
Her maçın kendi günlük satırı, kendi hakemi ve tek sonucu var; hepsi `afp_mode_matches` tablosunda bir kez.

| 1v1 sayısı (+1 2v2) | Süreç VmHWM | Süreç CPU (bu makinenin bir çekirdeği) | Olay döngüsü gecikmesi p95 |
|---|---|---|---|
| 1 | 255,9 MiB | %15 | ölçülmedi |
| 2 | 279,9 MiB | %14,5 | ölçülmedi |
| 3 | 296,2 MiB | %16,9 | ölçülmedi |
| 4 | 321,5–324,8 MiB | %19–21 | en çok 14,8 ms (2 tur) |
| 5 | 441,6 MiB | %19 | ölçülmedi |
| 6 | 462,9 MiB | %26,9 | ölçülmedi |

Hakem adımı başına CPU ortalama ~5 ms (açılış dahil 4,5–9,5 ms). Çalışan maç başına ~%5 çekirdek.
10 ms hızlandırılmış testte 3 eşzamanlı 1v1 tepe RSS 339–364 MiB.

**Karar:** varsayılan `AFP_DUEL_MAX=3`. Bellekte 3 eşzamanlı 1v1 + 1 2v2 en çok ~364 MiB; 512 MiB altında ~150 MiB pay.
5 ve 6 sığdı ama pay 50–70 MiB'a düşüyor ve RSS doğrusal artmıyor. Kolosus PostgreSQL kipinde 1 oda.

**CPU sınırı:** Render Free 0,1 CPU veriyor. Bu makinede 1 1v1 + 1 2v2 zaten ~%15 çekirdek kullanıyor. Render
çekirdeği ölçülmedi; canlı ölçüm onaysız yapılmadı. Bu yüzden sunucuya bir CPU koruması eklendi: olay döngüsü son 5 sn
içinde p95 50 ms'den (yarım hakem adımı) fazla gecikiyorsa `AFP_DUEL_MAX` dolmamış olsa bile yeni 1v1 başlamaz, oyuncular
sırada bekler. Çalışan maçlar bunun için durdurulmaz. 4 1v1 + 1 2v2'de gecikme 14,8 ms'de kaldı, koruma devreye girmedi.

**Sıra:** kapasite dolunca veya CPU koruması devredeyken yeni 1v1 oyuncuları normal sırada `queue_waiting` alır.
60 sn sıra süresi bu bekleme boyunca her 5 sn yenilenir (`capacityWait:true`), yani oyuncu hata alıp atılmaz. Bir yuva
boşalınca en uzun bekleyen uyumlu çift başlar. Rakip yokken eski 60 sn süre aynen geçerli. 2v2'de de dört oyuncu oda
dolu diye kapatılmıyor; oda boşalınca sıradaki dört başlıyor.

**Ölçüm tuzağı:** sunucu `--inspect` ile açılırsa hata konsol mesajları VM bağlamlarını tutar ve maç başına
~26 MiB büyüme görünür. Bu ölçüm hatasıdır, üretim davranışı değildir. Render'da `--inspect` kullanılmamalı.

Ölçülmeyenler: Render kapsayıcısında cgroup ve CPU ölçümü, Chromium hakemi, telefon.

## Kupa iletiminden sonra yeniden ölçüm (13 Aralık 2026, 971f3699)
Kupa makbuzu için her 1v1 sonunda bir `afp_trophy_ledger` okuması eklendi; test sahtesi bu okumayı gerçek tablodan yanıtlıyor ve sayıyor (`rpc.ledger`).

| Koşu | Maç | Kupa okuması | Yığın (GC sonrası) | Eğim | VmHWM |
|---|---|---|---|---|---|
| 2 tur, gerçek 100 ms, 3×1v1 + 1 2v2 + sırada 4. çift | 7 1v1 + 2 2v2 | 7 | 52 → 60,3 MiB | — | 297,4 MiB |
| 20 tur hızlandırılmış + taşma çifti | 21 1v1 + 20 2v2 | 21 | 60,4 → 60,8 MiB | −0,19 MiB/tur | 324,8 MiB |

Dördüncü çift hata almadan sırada bekledi ve yuva boşalınca oynadı. Olay döngüsü gecikmesi en çok 11,5 ms, CPU koruması devreye girmedi.
Sonuçlar önceki ölçümle aynı aralıkta; `AFP_DUEL_MAX=3` kararı değişmedi. Bu koşularda defter boştu (ChatGPT yaması
`journal.sql`'de değil), yani ölçülen yük okumanın kendisi; dolu defterle iletim `recovery.test` içinde ayrıca test edildi.

**Kurtarılan oda ve sıra (13 Aralık 2026):** DOT'un bulduğu hata (8b64cca6): kurtarılan Kolosus odası bitince koltuklar boşalıyor ama sıra başlamıyordu, kapasite boşken bekleyen dörtlü düşüyordu. Düzeltme `kolosus/queue.cjs` (blob ce5cdf43, DOT adayıyla aynı): kurtarılan odanın kapanışı da sırayı başlatır. `queue.test.cjs` yeni test düzeltmesiz kırmızı, düzeltmeyle yeşil (3/3). 1v1 tarafı zaten `freed()` ile sırayı başlatıyordu; `recovery.test` yeniden başlatma testi artık bunu da doğruluyor: iki yuva kurtarılan maçlarla doluyken gelen yeni çift sırada bekledi ve yuva boşalınca oynadı (tek sonuç, 3 yerleşim). Chromium isteyen iki Kolosus yeniden başlatma testi burada çalıştırılamadı.

Komut (özel paketler depoda yok):

    AFP_SOAK_ROUNDS=40 AFP_SOAK_OVERFLOW=1 tools/rec.sh sunucu/qa/soak.test.cjs
    AFP_SOAK_ROUNDS=1 AFP_SOAK_TICK_MS=100 AFP_SOAK_DUELS=4 AFP_DUEL_MAX=4 tools/rec.sh sunucu/qa/soak.test.cjs
