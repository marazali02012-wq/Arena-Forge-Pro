# 02.12.2026 — 33 dal kaynak denetimi

Karşılaştırma tabanı: 3893bc94485bc4b90b961cf3526c6ee9d28c4e0a. Varsayılan dal: claude/new-session-jmbwg7 (main isimli dal listede yok). GitHub compare ile 33/33 dal uçları karşılaştırıldı; 13 ata, 19 ayrışmış, 1 aynı. Büyük compare yanıtları 300 dosyada kesilebildiği için her dosyanın içeriği incelenmiş sayılmaz. Dal adı ve SHA sabitlenmiştir; eski sürüm toplu merge edilmez.

| Dal | SHA | İleri | Geri |
|---|---|---:|---:|
| assets/v296-efektler-48-59 | bbbbf8a8fe5c31ff028a115dea2138acf7cac771 | 62 | 171 |
| ccr-0b936800-31qfp6 | fd4e0c26664a2324fd337e1e537c68a2a6684efd | 1 | 171 |
| claude/birlesmis-muzik-bekleme-odalari | 268e0af9f0819c3d3225a37866edbd586107e589 | 59 | 178 |
| claude/fullscreen-cutout-screenfix | 5608580419350e8bd8d7e2618581940b4d40e5c3 | 62 | 178 |
| claude/minyon-yetenekleri-af285 | dafd455e0206e999dba08edc843e11d23058bdf4 | 23 | 171 |
| claude/new-session-b8xsc0 | e58c5cfbf33a03d239a4b016cde43f8349b4b5d6 | 61 | 171 |
| claude/new-session-jmbwg7 | d616dc80d817412d355b612e9fd7b991c72c07f8 | 0 | 171 |
| claude/new-session-pm1ul1 | 297635f63a64e6773f8215f5e65fc9bde56e25ac | 0 | 168 |
| claude/v301-fullscreen-cutout | 58c599f5443a2c9371fa059a0052966591fe1773 | 0 | 165 |
| claude/v301-left-strip-root-cause | dbf2829e21651830747eb3152161d35cf3c3a452 | 0 | 164 |
| claude/v301-parallel-test-apk | 48800df35965b5e1c9bea35f0bd113197175f275 | 0 | 167 |
| claude/v302-uc-hata-onarimi | cb4b3a239d784db7c43f84fd0c933215f8ee30b4 | 0 | 160 |
| claude/v303-portal-kilidi-hp-cubuklari | c526551cfe0b87ea79611dcc4067324361cc2f0a | 0 | 159 |
| claude/v304-koridor-ortalama | 95db0b13681058955c41d2ebf721729b9901d98e | 0 | 158 |
| claude/v305-portal-cizgisi | 110000968eaf22955d5dcadf56619f36b8fc628f | 0 | 157 |
| claude/v306-google-giris | 26f5bcfe52ba55893ab5f2d22aab8db626cfa39b | 0 | 156 |
| delivery/v263-html-20261118 | edec63750b712c7e1d236b53960bc2f70853d2db | 8 | 171 |
| denge/v287 | c92aa00a12d059c42c4d70396685f58faf21d273 | 25 | 171 |
| denge/v288 | 07962eea33c2a826e57a2ac81176312d4db85b04 | 29 | 171 |
| denge/v290 | 6efc3444793701c0674b6dde104bfc3c612843c2 | 30 | 171 |
| experiment/v310-heroic-motion | 0d0c888ebf5f47616d06ae4930e7e6f25abbe9a4 | 6 | 82 |
| experiment/v310-m01-kilicli | 3893bc94485bc4b90b961cf3526c6ee9d28c4e0a | 0 | 0 |
| fix/afp-android-fullscreen-20261117 | c973ae33ce29a0d7e39e4293734604e6de84a7fc | 2 | 171 |
| fix/gpu-canvas-resize-v263 | 7d3f1e4f2e6908af2f63fa4c235b71ff088e8ebb | 63 | 171 |
| ozel-kartlar/v291 | 7a18a008a97707b0e20a4c838493541d431806b0 | 32 | 171 |
| release/freeze-v3.60.263-20261119 | e58c5cfbf33a03d239a4b016cde43f8349b4b5d6 | 61 | 171 |
| repair/v308-android-recovery | 9ddd75e7c0f506fb64dae1115980ac5efce54c2c | 0 | 151 |
| repair/v309 | 11bff593995a1b1cd2783826f38c6ea6ac83ba2a | 0 | 145 |
| repair/v310 | ae0c0ac0df35a74e0c74964cb9f482a6f0da76af | 0 | 82 |
| test/v263-heroic-energy-hand | 7fe737fe2fb978342678b15a5f165e6ecaa3d257 | 67 | 171 |
| test/v263-hud-dual-color | c3c1bb2ba7e6ebe7c3741ac209a092b8b7fded3d | 65 | 171 |
| test/v263-vfx-readability | 1eb359efabf621e51f3af9dd4a1b0e01ddffc473 | 63 | 171 |
| test/59-minyon-nadirlik-14-13-16-12-4 | 1af87cd928fb6f5fde4a768e0c262f2b02f09782 | 1 | 171 |

## Kaynak incelemesi / açık kabul işleri
- ccr-0b936800-31qfp6: boss-yuruyus-onarimi-v3.60.286/rapor/BOSS_YURUYUS_RAPORU.md ve değişen dosyalar. 14 boss x 2 taraf x 3 ekran = 84 eski Chromium koşusu raporlanmış. Ayak/pivot, bakış, ölüm atlası ve zemin ölçütleri 310-04/13 için aday. Bossun görünmemesi veya iki cihaz senkronu bu raporla kapanmaz.
- test/59-minyon-nadirlik-14-13-16-12-4: onarim/59_minion_rarity_manifest.json. Aktif dal yayin/v301-test-araclari/minions_all.json ile karşılaştırmada 59/59 kimlik, 0 eksik, 0 fazla, 59 benzersiz; 14/13/16/12/4. Manifest eski GitHub app HTML'sine uygulanmadığını bildiriyor. Güncel oyun içi nadirlik, sandık, Pass ve kupa yolu 310-07/08'de ayrıca doğrulanır. Eski hasar/enerji değerleri taşınmaz.
- test/v263-heroic-energy-hand: onarim/araclar/v263_heroic_hp_energy_test.py. Üst sol mavi enerji, hasar sonrası HP barı, minyon HP rakamı kaldırma deneyi. Eski anchor ve CSS topluca taşınmaz; M01 normal HUD'da gerçek DOM/ekran ile kontrol. Orijinal büyü düğmesi ve kartta enerji/seviye korunur; HP tasarımı otomatik değişmez. test/v263-hud-dual-color: HP cache/çift kılıç rengi deneyi; ölçüm olmadan almayın.
- denge/v290: minyon-yetenekleri/arac/tests/modes_battle.py, dokuz yerel mod ve Echo seçim/timeout, flag tie/goal/absent, Kolosus 1 HP/timeout, guardian koşulları. Bazı sonuçlar QA müdahaleli; doğal tam maç ve online kabul değildir. 310-04/06/13 için sınır koşulları.
- delivery/v263-html-20261118: onarim/cikti_v263/KALAN_EKSIKLER.md: gerçek Android, online pes/kopma, istemci kayıt mührü, doğal zafer, yoğun panel rehber örtüşmesi, gerçek FPS, mesaj/ayar ekranı, geçici görünmeyen birim. Güncel hata olarak kabul etmeden ilgili 310-05/06/13/20 maddelerinde yeniden üret. Eski FPS yazılım GPU'suna ait; gerçek cihaz ölçümü değil.
- claude/birlesmis-muzik-bekleme-odalari: 268e0af9f0819c3d3225a37866edbd586107e589 PlayNativeBridge.java Billing 8 queryProductDetailsAsync callback getProductDetailsList() değişikliği. 310-15/19 için aday, canlı satış yok.
- claude/fullscreen-cutout-screenfix, fix/afp-android-fullscreen-20261117: Android eski fullscreen/araç çıktı adayları; v301-306 ve repair dalları aktif dalın ataları. Kaynakların yeni paketle çentik/geri dönüş testi 310-17. Eski APK/HTML yükleme yok.
- assets/v296-efektler-48-59, experiment/v310-heroic-motion, claude/minyon-yetenekleri-af285, denge/v287/v288, ozel-kartlar/v291: önceki envanterdeki seçici adaylar; ilgili kart/mod sırasında hash ve davranış karşılaştırması. Yeni toplu aktarım yapılmadı.
- fix/gpu-canvas-resize-v263 ve test/v263-vfx-readability: eski GPU ve VFX deneyi; gerçek profil olmadan üretime girmez. release/freeze ve new-session-b8xsc0 aynı SHA; mükerrer iş yok.

## M01 güncel CI
3893bc9: 46780562974 Chromium karşılıklı savaş ve 46780563029 kılıç animasyonu başarıyla tamamlandı; 46780562928 Android WebView çalışıyor. Ham platform-inputs ve diag sonuçları karşılaştırılmadan HP farkı çözüldü denmez. M01 açık. Normal HUD ve Yankı sırası korunur. Fiziksel cihaz/online kabul açık.

## Kapsam sınırı
33 dalın commit ilişkileri ve değişiklik listeleri tarandı; büyük ikili HTML, tüm eski görseller, tüm 300+ dosyaların satır satır denetimi veya yeni gerçek görsel test bu raporda yapılmadı. Kaynak adayları üretim değişikliği değildir. Ana dal, canlı sunucu, Play paketi değişmedi.
