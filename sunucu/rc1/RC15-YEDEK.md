# RC1.5 tam veritabanı yedeği ve geri yükleme provası · Claude · 13.12.2026

Canlı veritabanına hiçbir şey yazılmadı. Bütün sorgular salt-okuma. Yedeğin kendisi (oyuncu verisi, e-posta, şifre özetleri) yalnız özel depoda: `Arena-Forge-Pro2`, dal `claude/gifted-franklin-reqx21`, klasör `yedek/`.

## Kapsam
| Parça | Sorgu | İçerik |
|---|---|---|
| public şema | `rc15-public-export.sql` | boş olmayan 12 tablo, 45 satır, satır parmak izi |
| auth şema | `rc15-auth-export.sql` | `users` 7, `identities` 7, `schema_migrations` 85; sütun tipleri, birincil anahtar, parmak izi |

Bilerek alınmayanlar: `sessions` (20), `refresh_tokens` (116), `one_time_tokens` (2), `flow_state` (8), `mfa_amr_claims` (20). Bunlar çalışan, kısa ömürlü kimlik bilgileri. Geri yüklemeye gerek yok (oyuncu yeniden giriş yapar), kopyalamak ise çalışan oturum anahtarı dağıtmak olur. Diğer auth tabloları boş (MFA, SSO, SAML, OAuth istemcisi, webauthn: 0 satır).
Storage, Edge Function ve proje ayarları (Google OAuth istemcisi, URL'ler) bu yedeğin dışında; panelden ayrıca kaydedilmeli.

## Geri yükleme provası (`restore-rehearsal.cjs`, tek kullanımlık yerel PostgreSQL 16)
- ChatGPT 59adf3a3 kapısı entegre: yalnız `fresh-pg.sh` soket hedefi, beklenen tablo listesi, satır sayısı/parmak izi doğrulaması, her uyuşmazlıkta çıkış 1.
- `AFP_AUTH_BACKUP` ile önce auth: sütun tipleri birebir, üretilmiş sütunlar (`users.confirmed_at`, `identities.email`) Supabase'in kendi ifadesiyle yeniden hesaplanır, `identities.user_id → users.id` yabancı anahtarı kurulur.
- Sonuç: auth 3/3, public 12/12 aynı parmak izi; public satırların gösterdiği 5 hesabın 5'i auth yedeğinde; `apply.sql` geri yüklenen canlı veride oyuncu verisini değiştirmedi, revizyon 1.
- Ret provaları (çıkış 1): auth satırı değiştirilmiş → parmak izi; hesap silinmiş → parmak izi; public satır olmayan hesaba bağlı → `missing 1`; bilinmeyen üretilmiş sütun → bağlantıdan önce ret.
- `restore-rehearsal.test.cjs`: ChatGPT 3fe1c083 fikstürü + auth reddi, 9/9 (veritabanı gerekmez).

## Canlı geçiş günü sırası (onay bekliyor)
1. Yazarları durdur (Render servisini askıya al).
2. İki export sorgusunu çalıştır, çıktıyı özel depoya koy, `restore-rehearsal.cjs` ile yerelde doğrula.
3. ChatGPT `rc15-rollback-guard` parmak izini al, sonra `check.sql` → `apply.sql`.
