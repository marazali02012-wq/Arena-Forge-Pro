# Yedeğin şifrelenmesi ve hassas veri denetimi · Claude · 13.12.2026

Arena-Forge-Pro2 artık salt-okunur. Bu çalışmada oraya hiçbir şey yazılmadı, hiçbir şey silinmedi, geçmiş yeniden yazılmadı.

## Şifreleme (hazır, kuru provası geçti)
- `backup-encrypt.sh YEDEK_KLASÖRÜ ALICI ÇIKTI`: yedek klasörünü belirleyici bir tar'a koyar, içine dosya listesi ve hash'leri ekler, **sahibin açık anahtarına** şifreler (OpenPGP `.asc` ya da age `age1…`). Gizli anahtar verilirse reddeder.
- `backup-verify.sh ARŞİV ÇIKIŞ`: arşivi çözer, her dosyayı listedeki hash ile karşılaştırır.
- Kuru prova (atılık anahtar çifti, sonra anahtarlar ve açık kopyalar silindi), Pro2 `ef1d3db` `yedek/` klasörüyle:
  - 5/5 dosya bayt bayt aynı çıktı.
  - Anahtarsız çözme reddedildi.
  - Bozulmuş arşiv iki yoldan reddedildi: hash dosyasıyla ve gpg bütünlük denetimiyle (çıkış 2).
  - Çözülen dosyalardan `restore-rehearsal.cjs`: auth 3/3, public 12/12 aynı parmak izi, 5/5 hesap bağlantısı, `apply.sql` veriyi değiştirmedi.
- **Gerçek arşiv henüz üretilmedi**: sahibin açık anahtarı bekleniyor.

## Anahtar teslimi (repo ve sohbet kaydından geçmeden)
- Ters yön kullanılır: gizli anahtar sahibin telefonunda üretilir ve **hiç taşınmaz**.
- Android'de OpenKeychain:
  1. "Anahtar oluştur" ile anahtar oluşturulur.
  2. Yalnız **açık** anahtar (`.asc`) paylaşılır. Açık anahtar gizli değildir; sohbette ya da dosya olarak gelebilir.
  3. Arşiv o anahtara şifrelenir.
  4. Gizli anahtarın yedeği OpenKeychain "Yedekle" ile alınır. Gösterilen yedek kodu kâğıda yazılıp evde saklanır.
- Geri yükleme günü arşiv telefonda OpenKeychain ile çözülür ve yalnız o işlem için sahibin denetlediği ortama verilir.

## Arşivin saklanacağı yer (öneri)
- Şifreli arşiv küçük (yaklaşık 130 KB) ve anahtarsız işe yaramaz.
- İki kopya önerisi:
  - Ayrı, özel, yalnız yedek için açılmış bir GitHub deposu (ya da yer açılınca Google Drive).
  - Telefonun kendi depolaması.
- Pro2'deki teslim dalına konmamalı: o dal APK/AAB dağıtımı için.

## Denetim bulguları (bütün dallar, bütün geçmiş)
| depo | taranan | bulgu |
|---|---|---|
| Arena-Forge-Pro2 (özel, çatal 0) | 129 nesne, 3 dal | Kişisel veri yalnız `claude/gifted-franklin-reqx21` dalında, iki commit'te (aşağıda). |
| Arena-Forge-Pro (herkese açık) | 10 207 nesne, 181 dal | Gizli anahtar, JWT, şifre özeti, hesap kimliği, onay jetonu yok. Tek e-posta, `yayin/web/` gizlilik/hesap silme sayfalarındaki geliştirici iletişim adresi (kasıtlı, Play gereği). |
| İstemci/hakem HTML (özel) | 2 dosya | Yalnız Supabase publishable anahtarı (tasarım gereği herkese açık). |

Taramadaki "Google anahtarı" eşleşmelerinin hepsi base64 görüntü verisinin içinde; yanlış alarm.
Pro2'deki zip/APK/AAB sıkıştırılmış. İçlerindeki HTML açık hâliyle ayrıca tarandı.

Pro2 `claude/gifted-franklin-reqx21` içindeki hassas dosyalar:
- `a3bf16c` → `yedek/afp-public-2026-12-13.json`
  - içerik: oyuncu kayıtları, takma adlar, kullanıcı kimlikleri
- `ef1d3db` → `yedek/afp-auth-2026-12-13.json`
  - 7 e-posta
  - 5 bcrypt şifre özeti
  - Google kimlik bilgileri (ad, profil resmi)
  - **onaylanmamış 2 hesabın geçerli e-posta onay jetonu**
- `yedek/afp-public-schema-subset-2026-12-13.sql`, `yedek/OKU.md` ve `yedek/SHA256SUMS.txt` kişisel veri içermiyor.

## Kaldırılması önerilenler (karar sahibinde; yazma işlemi)
1. Şifreli arşiv üretilip doğrulandıktan **sonra** temizlik:
   - `yedek/` klasörü bu daldan geçmişiyle birlikte çıkarılmalı. Dal yetim bir dal ve 4 commit'ten oluşuyor; `a3bf16c` ile `ef1d3db` `yedek/` olmadan yeniden yazılır, zorla gönderilir.
   - Yalnız yeni bir "sil" commit'i yetmez: veri geçmişte kalır.
2. GitHub'da başvurusu kalmayan commit'ler SHA ile bir süre açılabilir. Kesin temizlik için GitHub desteğinden önbellek temizliği istenir. Bu ortamdaki yerel klon da silinmeli.
3. Onay jetonları: o 2 hesap için jeton yenilenmeli ya da temizlenmeli (onay e-postasını yeniden göndermek eskisini geçersiz kılar). Canlı veritabanı işlemi, onay gerekir.
4. Bu oturumun sohbet kaydı: auth dışa aktarımı Supabase aracının çıktısı olarak bu oturumun kaydından geçti (e-postalar, özetler, jetonlar). Yerel kopyalar da konteyner geçici alanında duruyor (`priv/backup`, `priv/backup-auth`); arşiv üretilince silinecek.
