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

**Taşma davranışı:** 1v1 yuvası tek. Bir 1v1 sürerken eşleşen ikinci çift `MATCH_PERSISTENCE_FAILED`
(`duel_unavailable`) alıp bağlantısı kapanıyor; kuyrukta beklemiyor. Bu ölçüldü, değiştirilmedi (yeni davranış kararı).

**Ölçüm tuzağı:** sunucu `--inspect` ile açılırsa hata konsol mesajları VM bağlamlarını tutar ve maç başına
~26 MiB büyüme görünür. Bu ölçüm hatasıdır, üretim davranışı değildir. Render'da `--inspect` kullanılmamalı.

Ölçülmeyenler: Render kapsayıcısında cgroup ölçümü, Chromium hakemi, telefon.

Komut (özel paketler depoda yok):

    AFP_SOAK_ROUNDS=40 AFP_SOAK_OVERFLOW=1 tools/rec.sh sunucu/qa/soak.test.cjs
