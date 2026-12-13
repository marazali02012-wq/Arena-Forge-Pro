# 1v1 maç kurtarma · 13 Aralık 2026

**Durum: dalda. Canlı Render, üretim Supabase ve Play değişmedi.** Kural kullanıcı kararıyla 2v2 Kolosus ile aynı.

## Kural
- Bağlantısı kopan oyuncu 25 sn içinde dönerse koltuğunu geri alır (`rejoinMatchId`, aynı hesap, aynı mod, aynı maç).
- 25 sn sonra o koltukta sunucu botu oynar: elindeki ilk geçerli kart, en çok 30 hakem adımında (3 sn maç zamanı) bir.
- Oyuncu sonradan dönerse kontrol yeniden onundur. Maç her durumda hakem kararıyla biter ve iki hesap da sonuçlandırılır; bağlantı keserek mağlubiyetten kaçılamaz.
- Maç tahtası kurulmadan kopma olursa maç eskisi gibi sonuçsuz iptal olur.

## Kalıcılık (`AFP_DUEL_JOURNAL=postgres`)
- `journal.sql`: `afp_running_duel` (tek satır) ve `afp_journal_duel(load/open/step/finish/abort)`. Uygulama rollerine erişim yok.
- Her hakem adımı: kabul edilen komutlar ve durum özeti (sha256) önce günlüğe yazılır, sonra oyunculara gönderilir.
- Yeniden başlatmada günlük tekrar oynatılır, son özet eşleşmezse maç sonuçsuz iptal edilir ve iki hesap serbest kalır.
- `finish` aynı işlemde `afp_native_finish` çağırır ve satırı siler. Oda başına tek sonuç (ON CONFLICT); aynı karar tekrar gelirse 0 makbuz, farklı karar reddedilir. Çift kupa, çift ödül, çift zafer yok.
- Son adım (ChatGPT `1fa9e693`/`2bb2bdb4` bulgusu, `host.cjs` içine alındı): karar adımı günlüğe yazıldıktan sonra ödeme kaybolursa veya sunucu çökerse günlük silinmez, iki hesap tutulur; yeniden başlatmada tekrar oynatılan karar özet eşleşirse bir kez ödenir. Eski sürüm bu durumda maçı sonuçsuz iptal ediyordu.
- Değişken yoksa günlük kapalıdır; dönüş penceresi ve bot yine çalışır, yalnız sunucu yeniden başlarsa maç kaybolur (eski davranış).

## İstemci (`rc1/client.cjs`)
Soket kapanınca 25 sn boyunca 0,9 sn arayla aynı maça döner. Sonuç gelmişse veya sunucu reddederse eski davranışla biter. Yeni APK/AAB gerekir.

## Testler (yerel, tarayıcısız hakem, geçici PostgreSQL 16, sahnelenmiş server.js 7c123500)
`recovery.test.cjs` 7/7: pencere içinde dönüş, terk ve bot, yabancı ve ikinci oturum reddi + çift sonuç reddi, yeniden başlatma ve iki oyuncunun dönüşü, yeniden başlatma ve kimsenin dönmemesi, bozuk günlükte güvenli iptal, son adımda kaybolan ödemenin yeniden başlatmada tek kez yapılması (eski host'ta kırmızı).
`integration.test.cjs` soket, onay anında kopma, yamalı 327 istemcisiyle VM çifti ve `AFP_PAIR_DROP=1` ile istemcinin kendiliğinden dönüşü geçti.
Tepe RSS sunucu süreci 162–213 MiB. Chromium istemcili `qa/managed.test.cjs` çalıştırılamadı (Chromium yok). Telefon testi yapılmadı.

## Geri alma
`host.cjs`, `rc1/client.cjs`, `stage-server.cjs` ve `headless/vm-pair.cjs` değişikliklerini geri al; `journal.*`, `recovery.test.cjs` ve bu dosyayı sil. Canlıya uygulanmış bir şey yok.
