# 1v1 maç kurtarma · 13 Aralık 2026

**Durum: dalda. Canlı Render, üretim Supabase ve Play değişmedi.** Kural kullanıcı kararıyla 2v2 Kolosus ile aynı.

## Kural
- Bağlantısı kopan oyuncu 25 sn içinde dönerse koltuğunu geri alır (`rejoinMatchId`, aynı hesap, aynı mod, aynı maç).
- 25 sn sonra o koltukta sunucu botu oynar: elindeki ilk geçerli kart, en çok 30 hakem adımında (3 sn maç zamanı) bir.
- Oyuncu sonradan dönerse kontrol yeniden onundur. Maç her durumda hakem kararıyla biter ve iki hesap da sonuçlandırılır; bağlantı keserek mağlubiyetten kaçılamaz.
- Maç tahtası kurulmadan kopma olursa maç eskisi gibi sonuçsuz iptal olur.

## Kalıcılık (`AFP_DUEL_JOURNAL=postgres`)
- `journal.sql`: `afp_running_duel` (maç başına bir satır, en çok 64) ve `afp_journal_duel(load/open/step/finish/abort)`. Uygulama rollerine erişim yok. RPC imzası değişmedi.
- Bir hesap aynı anda yalnız bir çalışan 1v1'de olabilir: `open` tabloyu kilitler, hesap başka bir satırda varsa `account_busy` ile reddeder.
- Her hakem adımı: kabul edilen komutlar ve durum özeti (sha256) önce günlüğe yazılır, sonra oyunculara gönderilir.
- Yeniden başlatmada bütün satırlar ayrı ayrı tekrar oynatılır (kapasiteden fazla olsa bile, her biri sonuç bekliyor).
- Son özet eşleşmezse veya tekrar oynatma reddedilirse (ChatGPT `ddbe95d`/`e747efe` koruması): sonuç ve ödeme yok, günlük satırı inceleme için kalır, iki hesap tutulur. Eski sürüm satırı silip hesapları serbest bırakıyordu.
- Bir maçın soket, gönderim veya hakem hatası yalnız o maçı etkiler; günlük yazımı belirsizse son kontrol noktası silinmez.
- `finish` aynı işlemde `afp_native_finish` çağırır ve satırı siler. Oda başına tek sonuç (ON CONFLICT); aynı karar tekrar gelirse 0 makbuz, farklı karar reddedilir. Çift kupa, çift ödül, çift zafer yok.
- Son adım (ChatGPT `1fa9e693`/`2bb2bdb4` bulgusu, `host.cjs` içine alındı): karar adımı günlüğe yazıldıktan sonra ödeme kaybolursa veya sunucu çökerse günlük silinmez, iki hesap tutulur; yeniden başlatmada tekrar oynatılan karar özet eşleşirse bir kez ödenir. Eski sürüm bu durumda maçı sonuçsuz iptal ediyordu.
- Değişken yoksa günlük kapalıdır; dönüş penceresi ve bot yine çalışır, yalnız sunucu yeniden başlarsa maç kaybolur (eski davranış).

## Eşzamanlı 1v1 (`host.cjs`, `AFP_DUEL_MAX`, varsayılan 3)
- Her maçın kendi hakemi, sırası, yeniden bağlanması, botu, günlük satırı ve sonucu var. Dönüş `rejoinMatchId` ile doğru maça gider.
- Kapasite doluysa veya olay döngüsü 50 ms'den fazla gecikiyorsa yeni çift kurulmaz; oyuncular `queue_waiting` ile bekler, 60 sn sıra süresi bu sırada yenilenir. Yuva boşalınca en uzun bekleyen uyumlu çift başlar.
- Saklanan (çözülmemiş) bir günlük hesapları tutar ama hakemi kapalı olduğu için yuvası sıraya geri verilir.
- Ölçüm ve karar: `sunucu/qa/SOAK.md`.

## İstemci (`rc1/client.cjs`)
Soket kapanınca 25 sn boyunca 0,9 sn arayla aynı maça döner. Sonuç gelmişse veya sunucu reddederse eski davranışla biter. Yeni APK/AAB gerekir.

## Testler (yerel, tarayıcısız hakem, geçici PostgreSQL 16, sahnelenmiş server.js 7c123500)
`recovery.test.cjs` 11/11: pencere içinde dönüş, terk ve bot, yabancı ve ikinci oturum reddi + çift sonuç reddi, yeniden başlatma ve iki oyuncunun dönüşü, yeniden başlatma ve kimsenin dönmemesi, bozuk günlükte karantina (sonuç yok, satır ve hesaplar tutulur), son adımda kaybolan ödemenin yeniden başlatmada tek kez yapılması, 3 eşzamanlı 1v1 + sırada bekleyen 4. çiftin 1,5 sn sıra süresini aşıp boşalan yuvada başlaması (biri ortada kopup dönüyor), iki günlüklü yeniden başlatmada her maçın tek kez ödenmesi, SQL hesap ve 64 satır sınırı, CPU korumasında yeni çiftin beklemesi.
`integration.test.cjs` soket, onay anında kopma, yamalı 327 istemcisiyle VM çifti ve `AFP_PAIR_DROP=1` ile istemcinin kendiliğinden dönüşü geçti.
Tepe RSS sunucu süreci 162–213 MiB. Chromium istemcili `qa/managed.test.cjs` çalıştırılamadı (Chromium yok). Telefon testi yapılmadı.

## Kupa iletimi (arena 1v1)
- Sunucu, maç kapanınca `afp_trophy_ledger` satırlarını maç kimliğiyle okur ve her koltuğa kendi satırını `battle_result.trophy` olarak yollar: `{roomId, matchId, authoritative, ok, applied, duplicate, delta, after}` (eski aktarıcı sunucunun biçimi). Satır yoksa veya okuma başarısızsa kupa alanı gönderilmez; maç sonucu ve ödül akışı aynen sürer.
- Defter satırını yazan, ChatGPT'nin `89c2a6e6` yamasıyla `afp_native_finish` içine giren `afp_trophy_settle` çağrısıdır. Bu yama `journal.sql`'e girmeden canlıda kupa satırı oluşmaz; iletim kodu o zaman boşta kalır.
- İstemci (`rc1/client.cjs`) yönetilen modda kupayı yalnız şu durumda uygular: sunucu sonucu `rewarded`, maç kimliği eşleşiyor, `ok`/`authoritative`/`applied` doğru, `duplicate` değil, `after` 0–20000 arası tam sayı. `profile.trophies = after` bir kez yazılır, kayıt başarısızsa eski değere döner, `afp:trophies-changed` yayılır, ödül satırına "Kupa ±d, toplam N" eklenir. Kupa hesabı istemcide yapılmaz.
- Test: `AFP_RANK_PATCH=<rank-multi-patch.cjs>` ile `recovery.test.cjs` 12/12 (kazanan 100→125, kaybeden 100→80, makbuz ve bakiye defterle aynı); yama yoksa bu test atlanır, 11/11. `AFP_PAIR_TROPHY=1` ile VM çiftinde iki istemcinin `profile.trophies` değeri defterle aynı.
- Geri alma: `host.cjs` içindeki `trophies()` ve `client.cjs` kupa bloğu geri alınır; veritabanına dokunulmaz.

## Geri alma
`host.cjs`, `rc1/client.cjs`, `stage-server.cjs` ve `headless/vm-pair.cjs` değişikliklerini geri al; `journal.*`, `recovery.test.cjs` ve bu dosyayı sil. Canlıya uygulanmış bir şey yok.
Çoklu 1v1 yalnız geri almak için: bu commit geri alınır (`git revert`) veya `AFP_DUEL_MAX=1` ile tek yuva; tek satırlık eski `journal.sql` ancak tablo boşken geri yüklenir.
