# Heroic – Magic Duel / Arena Forge Pro v310 — Replica incelemesi
30.11.2026. Kapsam: temel arena savaş döngüsü; tam oyun, tüm modlar veya yayın onayı değil.
## Yöntem
Jakeschincariol/replica-skill main dalındaki replica-recon, replica-test ve replica-diff SKILL.md ile parity.py okundu. Replica kurulu eklenti olarak çalıştırılmadı; kaynakta tanımlanan Recon/Test/Diff yöntemi ve aynı ağırlıklı puanlama yerel Python koduyla uygulandı. Must=3, should=2, partial=0.5. Referansın kapalı servisinde test yapılmadı; kaynak kodu veya varlık kopyalanmadı.
## Kaynaklar
- https://engineering.nordeus.com/heroic-magic-duel-deep-rl/ — Nordeus resmi savaş kuralları (2020)
- https://www.player.one/heroes-magic-duel-guide-overview-battlefield-128252 — arayüz ve kart döngüsü
- https://www.pocketgamer.com/heroic-magic-duel/heroic-magic-duels-latest-update-introduces-a-pve-campaign-seasons-social-featur/ — savaş görseli
- https://github.com/Jakeschincariol/replica-skill/tree/main/replica-diff — puanlama
- https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/46310363423 — 354/354 normal saldırı, 59 kart, iki yön, üç koridor. Kontrollü tick; sabit hedef, özel yetenekler testte bekletildi.
- https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/46309810438 — 62.658/62.658 hareket matrisi, 67/67 izole test, 592 arena karesi, 0 normal izinsiz geçiş.
- https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/46309548289 — 118 yetenek ve 50 aktif grup senaryosu.
- https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/46309098594 — ateş topu 96 kare, değişmeyen hasar ve cooldown.
## Özellik matrisi
| Özellik | Öncelik | Arena Forge |
|---|---|---|
| Üç paralel savaş koridoru | must | yes |
| Otomatik ilerleme | must | yes |
| Menzilde rakibe normal saldırı | must | yes |
| Yakın ve menzilli saldırı ayrımı | must | yes |
| Portal hasarı | must | yes |
| 12 kartlı savaş destesi | must | yes (kaynak) |
| En fazla beş kartlık el | should | yes |
| Enerji maliyetli kart çıkarma | must | yes |
| İki büyü yuvası ve bekleme süresi | must | yes |
| Geçerli doğma bölgesi sınırları | must | partial |
| Nokta, koridor ve alan büyüleri | should | partial |
| Portal yıkımıyla maç sonu | must | partial |
| Canlı iki oyunculu arena | must | partial |
| Kart çekme ve enerji artış döngüsü | should | partial |
## Sonuç
14 ölçüt; 9 yes, 5 partial. Ağırlıklı 32.5/39 = %83.3. Must 8/11. Savaş %91.7; kart %80.8; büyü %80; online %50. Bu dar kapsamlı, araştırmacının seçtiği ön ölçütlere dayanan işlev eşleşmesi; tam oyun kalite puanı veya gerçek Replica kurulum sonucu değil. Partial, eksik doğrulama dahil; doğrulanmış hata anlamına gelmez.
## Görsel değerlendirme
Kamuya açık Heroic ekran görüntüsü ile gerçek 310 battle-25.png gözle karşılaştırıldı. Üç koridor, üst portal göstergeleri, alt kart ve enerji bölgesi aynı işlevsel hiyerarşide. Heroic'in karakter silüeti, ekipman hacmi ve büyü etkilerinin ayrışması daha belirgin (nitel değerlendirme). Eş viewport ve aynı savaş durumu yok; imgdiff layout/pixel puanı üretilmedi. Hareket videosu eşleştirmesi yapılmadı.
## Öncelik
310-02 gerçek saldırı tanısının ilk 354/354 sonucu başarılı; kalabalık ve canlı online kapsamı hâlâ açık. Referans doğrulamasından çıkan kontroller: rakip değişince yeniden hedef edinme, geçerli doğma alanı, kart/enerji döngüsü, büyü hedefleme çeşitleri, tam maç ve online final kabulü. Kullanıcının kesin sıra kuralı değişmez. APK/AAB 310-14 en son. Üretim motoru, karakter yetenekleri, Studio ve canlı 309 değiştirilmedi.
