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

## NİHAİ 327-M (14.12.2026) · bu bölüm öncekilerin yerine geçer
| parça | SHA-256 |
|---|---|
| istemci HTML (`yayin/rc1/build-327m.cjs`: 94a8747f → client.cjs → Doruk r3) | 73091b954704697306da30a240c376d24a2c3d84ef10e803336e4ffbdfc1bb13 |
| imzasız AAB (iki ayrı derleme, aynı bayt) | 65b8b7213f6d4cb9f156afbd3e213059af7e50a1f1bdd4009e993bfe0a5d83ad |
| test APK (`com.arenaforgepro.game.v327test`, debug 30aeef0c…) | 832d5e3fed485fc7d38866e9bfd5aae45cac172d68ad9c9b147eb967cf444042 |
Önceki 7cd5ce8c / 1b352253 ve daha eskileri **geçersiz**.

- İçerik: Duet kupa iletimi 971f3699, f4cecb19 geç makbuz koruması, Doruk atomik kayıt r3 (Dot r2 + kapanış köprüsü; **Dot onayı bekleniyor**). Sunucu tarafı: 89c2a6e6 kupa, c091e82f izin, dfac90dd günlük zorunluluğu.
- `sign-327.sh` pini 65b8b721 (AAB) + 73091b95 (içindeki HTML). Kuru prova atılık anahtarla yapıldı, anahtar silindi:
  - Yeni AAB imzalandı.
  - Önceki 7cd5ce8c ve yanlış sertifika reddedildi.
- Kabul: ChatGPT `verify-managed-aab.py` PASS.
- Aynı HTML üzerinde testler:
  - Dokuz mod 9/9, 0 hata, 0 dış istek.
  - Doruk galibiyet/mağlubiyet/kayıt hatası ve iki soğuk açılış (`qa/rc15/doruk-save.cjs`).
  - recovery.test Chromium hakemle 12/12 üç kez (Duet 0e0d7a94 sonrası).
  - Tam P0 çıkış 0 (ad46ea66 sonrası; sonraki değişiklikler yalnız test ve betik).
- Dot r4 gönderirse: `build-327m.cjs` içindeki r3 değiştirilir; HTML, AAB, APK ve `sign-327.sh` pinleri yeniden üretilir.
