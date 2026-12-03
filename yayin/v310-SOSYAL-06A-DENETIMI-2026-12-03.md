# V310 06A — Yenilenen arkadaş listesi ve eski özel sohbet

Sürüm referansı: `b8349a9490d85850b0f4f5f9aec842dcce129c8d`, exact `v310-source/index.html` SHA-256 `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`.

**Sorun:** İki yatay boyutta, diğer oyuncu artık arkadaş listesinden gelmediğinde, açık özel konuşmada eski alıcı, mesajlar, yazılmakta olan taslak ve etkin gönder düğmesi kaldı. Sonraki kişiye geçildiğinde taslak yanlış alıcıda kalabiliyordu. Canlı sunucunun bu eski alıcıya iletim yapıp yapmadığı test edilmedi; bulgu istemciye ait.

**Kök neden ve aday:** Arkadaş verisi yenilenirken seçili özel sohbet nesnesi güncellenmiyordu. Aday, seçimi gelen arkadaş listesiyle eşliyor; alıcı yoksa seçimi, konuşma ve taslağı sıfırlıyor, eski yanıtları yok sayan nesil sayacını artırıyor, formu kapatıyor. Alıcı değişiminde önceki taslak taşınmıyor. Oyun motoru, HUD, mağaza, ödeme, ödüllü reklam, Supabase ve WSS değişmedi.

**Gerçek yerel tarayıcı, izole servis yanıtları:** Exact oyun HTML'si ve yerel aday Chromium 141'de 740×360 ve 800×360 çalıştırıldı. Misafir giriş uyarısı, sunucu kurulum eksikliği uyarısı ve yeniden deneme, geçersiz/geçerli arkadaş kodu, açık özel sohbetin yenilenen liste ile kapanması, diğer test arkadaşına tek gönderim ve TR↔EN kanal ayrımı kontrol edildi. Eski davranış 2/2 yeniden üretildi; aday 2/2 düzeldi. 111 inline JS parse edildi; yalnız sosyal script değişti, ters patch kaynakla birebir. Görsel denetimde eski alıcı ve taslak kaydı kaldırıldı, kapalı gönder düğmesi göründü, taşma ve sayfa JS hatası yok.

**Kaynak kapsamı:** Tam aday HTML SHA-256 `51b04f628ea10ffdf2281fb852520b3bf1a3d22bd44d8f54159867905dbfe517`. SHA-korumalı aday yaması ve test eklendi; aktif tam oyun HTML'si bu kayıtla değiştirilmedi. Yerel RPC yanıtları test düzeneğidir, gerçek sunucu değildir. Aktif ağaçta arayüzün işaret ettiği `AFP_SOSYAL_KURULUM.sql` bulunamadı. Ayrı kaynak veya izinli izole veritabanı olmadan gerçek arkadaş kabulü, engelleme, PM saklama ve canlı Android onayı açık. Test düzeneği bütün dış ağ isteklerini keser; gerçek hesapla giriş yapılmaz.

Yerel yeniden üretim: `python3 onarim-v310/patch-social-dm-selection.py v310-source/index.html candidate.html`; Playwright 1.56.1 Chromium ile `node test/v310-social-ui.cjs v310-source/index.html baseline before` ve `node test/v310-social-ui.cjs candidate.html fixed fixed`.

## GitHub Actions doğrulaması

[47057800183 numaralı çalışma](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/47057800183), `ad6dadbf4a2e1614b60c45c923192b9dedf463ed` üzerinde başarılı. İş günlüğünün JSON çıktısında 740×360 ve 800×360 boyutlarında eski davranış 2/2 görülüyor, adayda konuşma ve taslak temizleniyor ve giriş devre dışı kalıyor (2/2); sayfa hatası 0. Aday SHA-256 yukarıdaki değerle eşleşti. [Önce/sonra kareleri ve JSON](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/47057800183/artifacts/15695463766) (7 gün süreli). CI yalnız izole tarayıcı kapsamıdır. Aktif oyun HTML'sine entegrasyon, sunucu tarafı ve Android onayı açık.

CI takip notu: Bu koşuda çıktılar iş günlüğünden ayrı doğrulandı. `tee` kullanan adımlarda varsayılan Bash `pipefail` açmadığı için sonraki değişiklikte hata kodunun kaybolmadığı da doğrulanmalı; tek başına yeşil iş durumu yeterli değildir.
