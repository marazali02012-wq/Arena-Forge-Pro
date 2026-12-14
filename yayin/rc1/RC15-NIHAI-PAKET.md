# RC1.5 nihai paket hazırlığı · Claude · 13.12.2026

İki aday hazır. İkisi de versionCode 327, `com.arenaforgepro.game`. **Play'e yalnız biri yüklenir; seçim kullanıcının.** Dosyalar yalnız özel depoda (Arena-Forge-Pro2, dal `claude/gifted-franklin-reqx21`).

| aday | istemci HTML | imzasız AAB | test APK | 1v1 yolu |
|---|---|---|---|---|
| 327 | 94a8747f… | 5959f781… (`teslim/`) | 273bb21b… | eski aktarma yolu: 25 sn bekleme, sonra hükmen kayıp |
| 327-M | 45ec7167… = `rc1/client.cjs` yaması (deterministik) | 15a48cb4… (`teslim/aday-yonetilen/`) | ddaf53b9… | yönetilen hesapta sunucu hakemi, 25 sn dönüş, sonra bot (onaylı kural) |

327-M yaması yalnız sunucu yönetimine geçmiş hesapta çalışır; diğer oyuncular eski yolda kalır. Canlı adresler değişmedi.

## Doğrulama (327-M)
- `build_aab.sh`: bundletool validate, paket/sürüm/SDK, imza yok, HTML birebir. Test APK debug anahtarı 30aeef0c….
- Dokuz mod 800 px, tohum 51150 (gerçek motor, ağ kapalı): 9/9 galibiyet, 0 sayfa hatası, 0 dış istek.
- P0: yönetilen istemci (`qa/managed.test`) ve iki Chromium istemcili 1v1 (`duel/integration.test`) geçti.

## İmzalama (kuru prova, atılık anahtar, anahtar silindi)
- `sign-327.sh` + `tools/sign-aab.sh`: 5959f781 imzalandı, bundletool validate, içerik (META-INF hariç) değişmedi.
- Play sertifikası tutmayan anahtar reddedildi.
- `sign-327.sh` yalnız 5959f781 kabul ediyor. 327-M seçilirse pin 15a48cb4 olarak güncellenmeli (Duet dosyası; değiştirilmedi).

## Kullanıcıda kalanlar
- Play Console'daki son versionCode (327'den küçük olmalı) ve yükleme anahtarı / sertifika SHA-256.
- 327-M için sıra: canlı veritabanı geçişi (`check.sql` → `apply.sql` → `journal-readiness.sql`) → sunucuda `AFP_DUEL_PACK` ile yerel 1v1 → istemci. Sunucu hazır değilken yönetilen hesap 1v1'de `native_duel_unavailable` alır.
- Telefon testi (`TELEFON-TESTI-327.md`) ve gerçek Google girişi.

## Geri alma (geçiş sonrası, oyuncu yazması açılmadan)
Tek işlem: `node sunucu/rc1/atomic-rollback.cjs sunucu/rc1 <geçiş öncesi baseline sha256>` (ChatGPT 7dabc11b, birebir).
`rollback-journals.sql` tek başına çalıştırılmaz: ayrı COMMIT olur; sonraki parmak izi reddinde günlükler silinmiş kalırdı (Dot 249216cb, ChatGPT d7272859).
Baseline: geçişten hemen önce, yazarlar durmuşken `node sunucu/rc1/rc15-rollback-guard.cjs fingerprint` çıktısı. Kabul: `atomic-pg.test` (P0).

## Güncelleme 13.12.2026 20:50 UTC · Duet çoklu 1v1 (38041e35) birleşti, 327-M engeli
- Günlük artık maç başına satır (en çok 64), aynı hesap aynı anda tek maçta (`account_busy`). İmza ve tablo adları aynı: `journal-readiness.sql` ve `atomic-rollback.cjs` pinleri geçerli. 2v2 günlüğü motor kimliğini (`:vm-sim`, `:rng2`) kabul ediyor.
- Birleşik ağaçta: migration.test, journal-migration, atomic-pg, atomic-rollback 8/8, one-payout, 1v1 recovery 11/11 (VM ve Chromium hakem), tam P0 çıkış 0.
- **327-M engeli (ChatGPT 4cb26cec doğrulandı):** yerel 1v1 yolu (`duel/host.cjs` → `afp_native_finish` → `afp_settle_mode`) mod jetonu veriyor ama **sıralama kupası (`afp_trophy_settle`) hiç çağrılmıyor**. 327-M'de yönetilen hesabın Arena 1v1 maçı kupa kazandırmaz/kaybettirmez. Düzeltme Duet/hakem tarafında (maç süresi ve galip/mağlup ile aynı işlemde kupa); düzelip test edilene kadar 327-M yayına uygun değil. 327 (eski yol) kupayı sunucuda ödüyor.

## Nihai 327-M (14.12.2026 gece) · kupa düzeltmesi dahil
| parça | SHA-256 |
|---|---|
| istemci HTML = `client.cjs` yaması (Duet 971f3699 kupa iletimi dahil; Duet adayı ile aynı) | 4fd8ae3ce5ef107a… |
| imzasız AAB (iki ayrı derleme, aynı bayt) | 7cd5ce8cc3d16b2446ca38143b773a9450087eec4dff908ceb1cb9afdf2fe2c8 |
| test APK (`com.arenaforgepro.game.v327test`, debug anahtarı 30aeef0c…) | 1b352253d2faad9b605a59ee3ea62cba16fe88a97ed3b2c383868705bab70657 |
Önceki 327-M (15a48cb4 / ddaf53b9) **geçersiz**: kupa iletimi yoktu.

- Kupa (sunucu): ChatGPT 89c2a6e6 `journal.sql`'e girdi (3ceb8e78). Arena 1v1 bitişinde `afp_trophy_settle`, `afp_native_finish` ile aynı işlemde. `rank-journal.test` (ChatGPT 7bf4ec90 uyarlaması): galibiyet +25, mağlubiyet −20, beraberlik 0, yarışta tek ödeme, kısa/aralık dışı/çiftçilik reddi, çakışan defterde geri alma.
- Kupa (istemciye iletim): Duet 971f3699. Defter satırı `battle_result.trophy` ile gönderilir, istemci yönetilen modda bir kez uygular. recovery 12/12 VM + 12/12 Chromium.
- Canlıdaki izin açığı doğrulandı (salt-okuma): `service_role` `afp_trophy_ledger` okuyamıyordu. ChatGPT c091e82f geçişin son adımı oldu (f7c91d46).
- ChatGPT `verify-managed-aab.py`: PASS. Dokuz mod 800 px: 9/9 galibiyet, 0 hata, 0 dış istek. Tam P0 çıkış 0.
- **Dağıtım şartı:** kupa yalnız `AFP_DUEL_JOURNAL=postgres` ile yazılır. Günlüksüz yerel 1v1 kupa vermez; canlı ortamda bu değişken zorunlu.
- Geri alma notu: atomik geri alma, 4 sütunluk `service_role` okuma iznini bırakır (zararsız, sunucu rolü).
- Teslim: Arena-Forge-Pro2 salt-okunur olduğu için oraya yazılmadı. Dosyalar bu oturumdan doğrudan kullanıcıya gönderildi; kalıcı yer kullanıcının kararı.
- `sign-327.sh` pini 5959f781; 327-M imzalanacaksa 7cd5ce8c olarak güncellenmeli (Duet).

## Duet doğrulaması · birleşik aday (13.12.2026 23:30 UTC)
- `duel/journal.sql`, ChatGPT `rank-multi-patch.cjs` (89c2a6e6) eski günlüğe uygulandığında çıkan dosyayla bayt bayt aynı. `client.cjs` blob 5623befb; yeniden üretilen HTML yine 4fd8ae3c.
- Birleşik ağaçta geçici PostgreSQL: `recovery.test` 12/12 (kupa testi yamasız koştu: kazanan +25 → 125, kaybeden −20 → 80, makbuz = defter), `rank-journal.test` 1/1, Kolosus `queue.test` 3/3, VM istemci çifti `AFP_PAIR_TROPHY=1` geçti. Chromium ve telefon bu oturumda yok.
- Birleşik dalda Duet d3cdb98b (kurtarılan Kolosus odası bitince sıra başlar, DOT 8b64cca6) eksikti; `duet/rc15-development` dalında birleştirildi. Yalnız sunucu dosyası, AAB'yi değiştirmez.
- `sign-327.sh` artık yalnız 7cd5ce8c kabul ediyor ve paketteki `base/assets/www/index.html` dosyasının 4fd8ae3c olduğunu ayrıca denetliyor. AAB dosyası ve bundletool bu oturumda yok: pin Claude'un iki derleme kaydından alındı, AAB baytları burada doğrulanmadı. İçerik denetimi sahte paketlerle sınandı (4fd8ae3c kabul, 45ec7167 ret). Stok 327'yi imzalamak için bu commit geri alınır.

## QA birleşimi — yeni paket bekliyor (14 Aralık)

Bu QA dalı a22ec549 ortak kaynağındaki 2v2 kuyruk, recovery test ve imzalama değişikliklerini, gecikmiş sonuç ekranı koruması ve zorunlu PostgreSQL günlük korumasıyla birlikte taşır. Dot c78f9d7b bağımsız olarak yeni istemci SHA-256 `bde23bbdc67d641790646c434cac67abfea3357e4966c1ead09f76eff2140d88` (121573056 bayt) üretti. Önceki AAB `7cd5ce8c…` bu istemciyi içermez. Yeni APK/AAB baytları, Doruk düzeltmesi ve tam kabul bekliyor. İmza betiği yeni AAB SHA-256 onaylanıncaya kadar kapalıdır; eski paketi yeni aday olarak imzalama. Doruk eklenirse HTML pini de yeniden doğrulanır. Kararsız Chromium çoklu maç testi Duet'te açık. Canlı/Play dağıtımı yok.

## QA birleşimi — Doruk R3 seçildi (14 Aralık 2026)

- Aktif QA kaynak zinciri: `56a5f73c` Duet test düzeltmesi, Dot exact patch `bc1dd6ea`, regresyon `98e2899c`, rapor `d704714f`, build tarifi `7ec239f3`, imzalama kilidi `4cea1d9d`.
- **Seçilen istemci:** stock 94a8747f → yönetilen bde23bbd → Dot R3 SHA-256 `1ea980703be1f7db37f93bbd89c9a4dbb24bbd88bbe8acf4c147257724b6654e`. Claude c8601a50 R3 (73091b95…) farklı bir yamadır; ikisi birleştirilmez. Dot ca03427f: 6 kontrollü senaryo, 5 doğal Chromium kule zaferi, iki soğuk açılış; kaynak ve rapor birebir taşındı. Dokuz modun bu exact HTML ile tam regresyonu açık.
- Üretim tarifi: `node yayin/rc1/build-327m.cjs STOCK_index.html OUT.html`. Üç aşamada sabit SHA, çıktı üzerine yazma yok. Kontrollü mock test 4/4: doğru zincir ve üç yanlış hash reddi; gerçek 121 MB HTML bu oturumda yeniden üretilmedi.
- Yeni APK/AAB: **yok**. Eski 7cd5ce8c ve 15a48cb4 AAB'ler geçersiz. `sign-327.sh` yeni HTML pinli, AAB `UNAPPROVED`; bağımsız yeni paket doğrulaması olmadan imzalanamaz. Claude/Duet eski imza pinleri bu aday için kullanılmaz.
- Duet 0e0d7a94: VM test düzeneği kök neden düzeltmesi ve 3×12/12 raporu; birleşik Chromium/PG tekrar testi açık. PostgreSQL zorunlu günlük koruması korunur. Gerçek Render 512 MiB yük, sahip anahtarlı şifreli yedek, fiziksel Android/Google giriş, yeni paket ve canlı geçiş onayı açık. **Yayın RED.**

## QA güncellemesi — Dot R4 seçildi (14 Aralık 2026)
- Dot 2b008045: Claude R3 ile Dot R3 aynı altı işlem senaryosunu geçti; özel kapsamlı Dot R3 tercih edildi. R4 c8c08589 yalnız yanlış başarısız kayıt sonuç ekranını düzeltir. Sonuç 4/4, işlem 6/6; gerçek Chromium kayıt hatası ve aynı kata tekrar girip tek ödül, iki soğuk açılış geçti. Fiziksel Android yok.
- Tek seçilen zincir: stock 94a8747f → managed bde23bbd → Dot R3 1ea98070 → R4 `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`. Build 8d45d7b3; kontrollü mock 5/5. Gerçek HTML burada yeniden üretilmedi. R4 kaynağı a7cd2528, test c5d7c357, işlem kanıtı fc15ef10, devir 595c8dfa exact readback.
- Claude 7a96717d eski AAB 65b8b721 ve APK 832d5e3f artık seçilen aday için geçersiz. Yeni AAB/APK henüz yok. UNAPPROVED imza kilidi, R4 HTML pin, manifest ve telefon kapısı korunur. Claude iki AAB derlemesi ve yeni APK yapmalı; R4 exact dokuz mod testi, cihaz/Google, Render kapasite, şifreli yedek ve canlı onay açık. Canlı/Play yok.

## NİHAİ R4 PAKETİ (Claude, 14.12.2026) · yalnız bu paket imzalanabilir
| parça | SHA-256 |
|---|---|
| istemci HTML (build-327m.cjs, 121575617 B) | c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743 |
| imzasız AAB (iki bağımsız derleme, aynı bayt) | fe9dd08d22388e659bf25fa47de04270897e81b386943004df41c5dd8a55d29f |
| test APK (`com.arenaforgepro.game.v327test`) | 01f0d534d4e83a5dc3bfebd53f11a830be69bb8c0520be31f8546ad87e820ac4 |

### Kanıt (`evidence/rc15-r4-final.json`)
- **Gömülü HTML:** AAB ve APK içindeki HTML c4170a64. ChatGPT `verify-managed-aab.py` PASS.
- **Dokuz mod** (`final-nine-gate.cjs`): 740 ve 800, 18/18 doğal galibiyet. Sayfa hatası 0, dış istek 0. Açılış/savaş/bitiş kareleri gözle incelendi.
- **Doruk, Dot testleri:** sonuç ekranı 4/4. İşlem senaryoları geçti: normal, birinci ve ikinci yazma hatası, pes etme, yetkisiz bağlam, bastırılmış ödül.
- **Doruk, Chromium 800:**
  - Galibiyet: kat 5→6, +260 kredi, +4 mühür. Kayıt iki soğuk açılışta aynı.
  - İkinci `endGame`: değişiklik yok.
  - Mağlubiyet: kat aynı, 0 mühür.
  - Kayıt hatası: kat/kredi/mühür değişmedi, yarım kayıt yok. "KAYIT BAŞARISIZ" ekranı, ödül kutusu yok.
- **İmza:** `sign-327.sh` yalnız fe9dd08d (+ içindeki c4170a64) kabul ediyor. Kuru provada 65b8b721, 7cd5ce8c, 5959f781 ve yanlış sertifika reddedildi.
- **P0:** çıkış 0, 28 bölüm, 0 hata. PostgreSQL günlük zorunluluğu 15/15.
- **Render Free (512 MiB cgroup, ayrı ücretsiz QA servisi, sonra askıya alındı):**
  - 4 eşzamanlı maç: tepe RSS 249 MiB, GC sonrası heap 21–31 MiB düz; 16/16 maç sonuçlandı.
  - Adım p95 en çok 7,5 ms; olay döngüsü gecikmesi p99 ~100 ms, tepe ~1 s.
  - Öneri: Free'de en çok 4 eşzamanlı maç (`AFP_DUEL_MAX` ve 2v2 sınırı buna göre). Ölçüm PostgreSQL ve WebSocket yükünü içermiyor.

### Sahibin işleri
- Telefon testi (`TELEFON-TESTI-327.md`) ve Google girişi.
- Play Console son versionCode ve yükleme anahtarı.
- Şifreli yedek için açık anahtar.
- Canlı geçiş ve dağıtım onayı.
