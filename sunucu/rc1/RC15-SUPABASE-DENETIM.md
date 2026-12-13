# RC1.5 · Supabase güvenlik denetimi ve geçiş hazırlığı (13.12.2026, Claude)

Canlı proje `lvjivtnnclaotayncavj` yalnız **okundu** (katalog sorguları, `pg_get_functiondef`). Canlıya hiçbir yazma yapılmadı.

## Canlı durum
- 17 migration, son `v309_consistent_trophy_leaderboard`. RC1 sunucu dosyaları (cloud, kolosus/result, rewards, mode-ledger, enroll, duel/finish) **uygulanmamış**.
- `player_profiles` sütunları: id, created_at, user_id, nickname, level, coins, save_data. `save_revision` ve `server_managed` yok.
- `afp_kt_verifier` / `afp_kt_recovery` rolleri canlıda **yok**. P0 notundaki "üretimde zaten var" bilgisi yanlış. migration.cjs bunlara ihtiyaç duymaz; yalnız imzalı aktarım (`import.cjs`) ve şampiyon akışı gerektirir.

## Güvenlik bulguları
| Bulgu | Risk | Durum |
|---|---|---|
| `player_profiles`: authenticated kendi satırına doğrudan INSERT/UPDATE/DELETE yapabiliyor; `save_data` içindeki kredi/seviye istemcinin beyanı | **Yüksek** (kendi kaydında ekonomi hilesi) | RC1 `cloud.sql` kapatır: doğrudan yazma yetkisi geri alınır, `afp_save_profile` revizyon zorunlu, seviye düşürme ve eski revizyon reddedilir (izole provada doğrulandı) |
| `afp_trophy_seed_me(p_claimed)`: istemci beyanıyla bir kerelik kupa devri | Orta, sınırlı (`seed_cap` 300, tek sefer) | RC1 `01_kupa_otorite.sql`: geç gelen ilk girişte yerleşik bakiyenin üzerine yazmayı engeller |
| `afp_trophy_settle` | — | Yalnız service_role. RC1 sürümü maç başına kilit, `seed:` ve boşluklu kimlik reddi, NULL beraberlik reddi ekler |
| `afp_social_me`: seviye 1–999 istemciden | Düşük (görünen seviye; kupa değişmez) | Açık not |
| 25 SECURITY DEFINER RPC authenticated tarafından çağrılabilir | Tasarım gereği sosyal/maç API'si; anon hiçbirini çağıramaz | Tek tek okundu; kupa/kredi yazan yok (kupa yalnız settle) |
| `afp__clean`, `afp_trophy_pair_ok`: search_path sabit değil | Düşük (SECURITY DEFINER değil, yalnız yerleşik fonksiyonlar) | Öneri: `ALTER FUNCTION … SET search_path = ''` (onayla) |
| Sızdırılmış parola koruması kapalı | Düşük (oyun Google + misafir) | Panelden açılmalı: Authentication → Password security. Bu araçla okunamaz/değiştirilemez |
| Google OAuth ayarı | — | Bu bağlayıcı Auth sağlayıcı ayarlarını göstermiyor; panelde Google sağlayıcısı ve `com.arenaforgepro.game://auth-callback` dönüş adresi kontrol edilmeli |

## Migration düzeltmesi (bu commit)
`01_kupa_otorite.sql` canlıdaki v309 sıralamasını (yasaklıları hariç tutan, `afp_players` adlı) **eski sürümle değiştiriyordu**. `migration.cjs` artık `supabase/v309_trophy_leaderboard.sql` dosyasını hemen ardından uygular. Ekonomi ayarları `ON CONFLICT DO NOTHING` ile değişmez (değerler canlıyla aynı).

## İzole prova (yerel geçici PostgreSQL, canlı şemanın etkilenen nesneleri katalogdan birebir)
- `check.sql` başarılı ve geri alındı; `apply.sql` başarılı; profil sayısı ve paralar korundu, revizyon 1.
- Doğrudan UPDATE/INSERT reddedildi; `afp_save_profile` doğru revizyonla kabul, eski revizyon ve seviye düşürme reddedildi; `afp_four_result` oyuncuya kapalı; seed 300 ve tek sefer; sıralama yasaklıları hariç tutuyor.
- Astra `rc1/migration.test.cjs` geçti (yeni sırayla).
- `rollback.sql`: apply → rollback sonrası katalog (sütunlar, yetkiler, fonksiyonlar, tablolar, tetikleyiciler) başlangıçla birebir; yeni yolda yazma olduysa çalışmayı reddeder.

## Canlı geçiş sırası (KULLANICI ONAYI GEREKİR)
1. Otomatik dağıtımı ve yeni eşleşmeleri durdur; sağlayıcı yedeği + `pg_dump -Fc --schema=public` al (RC13-GECIS.md).
2. `node sunucu/rc1/migration.cjs check | psql` (ROLLBACK ile biter) → hata yoksa `apply`.
3. Sunucuyu RC1.5 hakemi (`35ebb6a9…`) ile başlat, `/health` kontrolü, kademeli trafik.
4. Sorun olursa yazma açılmadan `sunucu/rc1/rollback.sql`; yazma açıldıysa yedekten uzlaştırma (RC13-GECIS.md §3).

**Risk:** `cloud.sql` sonrası eski sürüm istemciler (≤3.60.326) buluta doğrudan yazamaz; güncellemeye yönlendirilmeli (WebSocket sürüm kapısı: `AFP_MIN_ONLINE_VERSION_CODE=327`).
