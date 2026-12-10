# V320 — Boss ilk dokulu kare: stok Karanlık Geçit RED, ön ısıtma HOLD
**Karar:** Karanlık Geçit'te stok ilk karede boss kayıp değil; **yanlış golem** görülüyor. Global boss ön ısıtmasını kaldıran aday bu turda çalıştırılmadı ve birleştirilmedi. Stok kaynak SHA `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`; sadece QA gözlemcisi eklenmiş tarayıcı kopyaları kullanıldı.

Chromium 142, Canvas. Doruk Kulesi kat 5 (Kadim Dev) ve Karanlık Geçit ilk boss (Küllerin Hükümdarı); 740×360 ve 800×360, seri tarayıcı süreçleri. Test, doğal maçın yaklaşık 35/45 saniyesini baştan sona oynamadı: gerçek savaş başlatıldı, varlık/sahne kapısından sonra sabit 550 ms beklenip motor saati spawn eşiğine yaklaştırıldı. Bossu ve ilk çizimi gerçek oyun tick/render yolu üretti; yapay sprite/boss, değişen savaş değerleri veya test çizimi yok. Aynı kare sonunda Canvas PNG alındı, sonra işin doğru dokulu görsele geçtiği ayrı koşuda okundu. Fiziksel Android/WebView/GPU değil.

| Boyut | Doruk ilk kare | Karanlık ilk kare | Doğru Küllerin atlasına kadar |
| --- | --- | --- | --- |
| 740×360 | Kadim Dev dokulu mesh, 1 boss, gerçek doku çizim çağrısı | Yanlış `golem` var; 1 dış çizim çağrısı, özel boss katmanı 0 | 1 yanlış kare, +113,9 ms |
| 800×360 | Kadim Dev dokulu mesh, 1 boss, gerçek doku çizim çağrısı | Yanlış `golem` var; 1 dış çizim çağrısı, özel boss katmanı 0 | 1 yanlış kare, +62,2 ms |

İki Karanlık ilk/kurtarılan Canvas çifti ve Doruk sahası gözle incelendi. Karanlıkta motor doğru mantıksal boss anahtarını doğuruyor, fakat o an hedef atlas hazır değil. `af36DrawBossArtwork` false dönüyor. `drawHero` normal birim çizimine düşüyor; `AF320_ENEMY_SPRITE.boss='golem'` ile `af320Resolve` görseli seçiyor, `afPartDraw→AF321.draw2D` onu gerçekten çiziyor. `_vis` de doluyor: bu nedenle sadece _vis veya HP çubuğuyla kabul verilmemeli. Sonraki ilk doğru kare, aynı bossun kendi atlası üzerinden dokulandı; mesh/rig henüz hazır değildi. Gecikmeler ayrı tekrarların örnekleridir, cihaz garantisi değildir.

**Sonraki küçük onarım adayı:** Global hazırlığı değiştirmeden önce Karanlık rota belli olur olmaz sadece kimliği seçilmiş bossun kendi idle atlasını hazırla. Aynı exact denetimde ilk kareye kadar doğru atlas gerçek çizim çağrısını zorunlu tut, `golem` dönüşünü RED yap. Ardından tam doğal 45 sn yolu ve üç Karanlık boss rotasyonunu ayrı doğrula. Doğru atlas açılana dek yanlış başka bossu çizmek veya sabit efekt kullanmak kabul değil. Global prewarm azaltmayı bu kapı geçince ayrı adayda ölç.

- [Stok ilk kare koşucusu](probe-v320-boss-first-textured-frame.py) ve [4 eşlemenin ham kaydı](v320-boss-first-stock-results.json).
- [Karanlık dış çizim gözlemcisi](probe-v320-dark-boss-fallback.py) ve [2 genişliğin ilk/doğru kare zamanlaması](v320-dark-boss-fallback-results.json).
- [Özel Drive: altı tam Canvas, SHA ve ölçümler](https://drive.google.com/file/d/1YPw6_YJScM3Tf5L4m8oCqgVUCUOqfPAo/view), 9.079.033 B, SHA256 `bab0274a216001c911a99938b4da379e3c12094c87ce7e19fdc226d75252dc3c`; CRC ve owner-only Drive hash doğrulandı. Oyun kaynağı/paketi, sanat, recovery, canlı ve Play değiştirilmedi.
