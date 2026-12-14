# Realme C55 telefon testi · 3.60.327-M + Doruk R4 (QA)

**DURUM: KURULUMA HAZIR (14.12.2026, Claude).** Test APK SHA-256 `01f0d534d4e83a5dc3bfebd53f11a830be69bb8c0520be31f8546ad87e820ac4`, paket `com.arenaforgepro.game.v327test`, debug anahtarı 30aeef0c…, içindeki HTML aşağıdaki değer. Önceki 327 test APK'ları (1b352253, 832d5e3f dahil) geçersiz; kurulu eski test APK'nın yerine geçer. Play'deki oyun etkilenmez.

Doğru adayın gömülü HTML SHA-256 değeri: `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`. APK SHA-256 `RC1-MANIFEST.json` içindeki `selected_candidate.test_apk_sha256` ile eşleşmelidir. Test paketi `com.arenaforgepro.game.v327test` olmalı; Play uygulaması kaldırılmaz, verileri silinmez. Test için ayrı hesap veya misafir kullan; canlı oyuncu verisini değiştiren işlemler yalnız yetkili izole QA ortamında.

Her maddeyi **geçti / kaldı** diye işaretle. Kalanların ekran görüntüsünü veya kısa videosunu gönder.

1. **Açılış:** Uygulama 20 sn içinde açılıyor mu? Siyah ekran var mı?
2. **Misafir giriş:** Misafir ile ana ekrana geliyor mu?
3. **Google giriş:** "Google ile giriş" → hesabını seç → oyuna geri dönüyor mu? Takma adın görünüyor mu?
4. **Bulut kayıt:** Ayarlar → buluta yedekle → uygulamayı tamamen kapat (son uygulamalardan kaydır) → aç → ilerleme ve kredi aynı mı?
5. **Savaş başlangıcı:** Arena'da "Savaşa Başla" → ilk 5 sn donma veya siyah ekran var mı?
6. **Kalabalık savaş:** 8+ kart oyna. Belirgin takılma var mı? Telefon ısınıyor mu?
7. **Dokunmatik:** Kart sürükleme, büyü, duraklat ve çıkış düğmeleri doğru çalışıyor mu? Ekran kenarında kesilen düğme var mı?
8. **Arka plan:** Savaş sırasında ana ekrana çık, 30 sn bekle, geri dön. Oyun devam ediyor mu, kayıt bozuluyor mu?
9. **Dokuz mod:** Kupa, Sancak, Kolosus, Yankı, Doruk, Hikâye, Gökyüzü, Karanlık Geçit, Gizli Bölge. Her biri açılıp maç bitiyor mu? Ödül ekranı geliyor mu?
10. **Çevrim içi (ikinci telefon/kişi gerekir):** 1v1 ve 2v2 eşleşme, maç sonu ve kopup tekrar bağlanma.

**Not:** Çevrim içi maçlar canlı sunucu RC1 geçişi yapılmadan tam çalışmayabilir (bu beklenen bir durum, hata olarak bildir ama paniğe gerek yok).


## Ek kabul (exact 327-M + Doruk R4)
11. Doruk: 1–5. katları doğal maçlarla kazan; 6. katı aç. 5. kat mührünü bir kez al. Kat/kredi/mühür değerlerini not et, uygulamayı iki kez tamamen kapatıp aç; değerler korunmalı. Yenilgi katı ilerletmemeli, çift ödül olmamalı.
12. 1v1: izole yetkili QA sunucusunda kazanma/kaybetme, tek kupa makbuzu, 25 sn dönüş ve geç gelen önceki maç sonucunun yeni ekranı değiştirmemesi.
13. 2v2: dört test oyuncusuyla tek sonuç, koltukların korunması, kopma/dönüş ve dolu kapasitede sıranın korunması. QA sunucu yetkilendirilmediyse testi BLOKE say, başarılı sayma.
14. Sonuç: APK SHA-256, cihaz, mod, önce/sonra değerler ve ekran kaydıyla her madde GEÇTİ/KALDI/BLOKE. Tarayıcı veya stok APK testi bu fiziksel kabulün yerine geçmez.

15. R4: başarısız kayıt testi yalnız izole Android QA ortamında kontrollü kayıt hatasıyla; KAYIT BAŞARISIZ yazısı, ödül kutusu yok, kat/kredi/mühür değişmez. Normal tekrar maçta tek ödül ve uyarının silinmesi. Gerçek cihaz depolamasını doldurma veya canlı oyuncu verisini bozma.
