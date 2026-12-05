# Arena Forge Pro v310 — M01, gerçek FBX / 2D Yan Yana adayı

- Doğrulanmış taban: `e19bc23033c7a80d22f2b4ec084283a6674b4b91`, HTML SHA-256 `a7b255b92b5cbe92b54bb7213f8061074b0a5d784581ba4a834dc1ad1e26efbf`.
- Önceki el yapımı/tek itme zincirinden kod alınmadı; yalnız orijinal iki elli iskelet bağlama tekniğinden ve QA ölçüm yönteminden yararlanıldı. Yeni hareket anahtarları dış FBX'ten yeniden çıkarıldı.
- Quaternius [UAL2 Standard](https://quaternius.com/packs/universalanimationlibrary2.html): `Sword_Regular_A` ve `Sword_Regular_B` ile toparlanmaları. [UAL1 Standard](https://quaternius.com/packs/universalanimationlibrary.html): `Hit_Chest` ve `Hit_Head`. [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- Unity FBX dosyalarının SHA-256 değerleri: UAL2 `d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d`; UAL1 `21b32d912da3cb93426d974fb945e86f5b2e86970acd2ce89905e0fbf9f1dcc2`. Blender 4.3.2 FBX 7400, 30 fps, gerçek poz matrisi ve el ekseni. FBX mankeni oyuna eklenmedi.
- Yalnız Yan Yana görseli: iki ayrı salınım ve iki ayrı poz tepkisi. Göğüs ve baş, hasar bölgesi kuralı değil, görsel hareket adıdır. Kalkan ve ölüm mekanikleri olduğu gibi. Fiziksel itme eklenmedi, orijinal efektler korunur. Temel saldırı animasyonu ve mekaniği değişmez.
- Runtime dış FBX veya yeni resim gerektirmez. Ham FBX dosyaları ve 60+ MB aday HTML Git'e eklenmez; aday istenirse exact patch ile üretilebilir.
- Yerel üretim: `python3 qa/v310/m01-fbx/patch-m01.py v310-source/index.html candidate.html`. Süreç bağımsız, ters yama byte eşitliği, orijinal dosya üzerine yazılmaz. Çıkmak için yama uygulamadan kaynak kullanılabilir.
- Yerel test: Node + Playwright + Chromium ile `node qa/v310/m01-fbx/test-m01.cjs v310-source/index.html candidate.html evidence`. Ağ kapalı (localhost dışında); test verisi misafir oturumunda. Canlı servis ve ana dal yok.

## Test ve görsel ölçüm

- Aday HTML SHA-256: `7720dfb78929ae6d4182e35bce3c0aef8bf07c04e4f180097e68de8697c65f6a`. +6.186 bayt; 974 gömülü resim/ses/yazı verisi değişmedi. Değişen iki JS bloğu Node syntax PASS.
- Chromium'da 8 eşli normal savaş denemesi (mavi/kırmızı, üç koridor, 740×360/800×360), üç ek eşli kalkan/ölüm/kesilme senaryosu ve tekrar/tek asker eşleri. Her sürümde 2.068 kontrollü adım, 860'ı mekanik amaçlı çizim yapılmadan. Görsel kareler çizimi açık kontrollü gerçek savaş motorundan.
- Yürüme/temel hasar, her iki özel hasar (6 ve 4), gerçek iki isabet anı (0,12 s fiilî fark; 40 ms test adımı), faz/HP/konum/FX ve öldürme eşit. 4,7 s tanımlı süre korunuyor; bu sahnede tekrarlar 4,80 s arayla; tek asker özel saldırı başlatmadı. Kalkan emdiğinde yeni hedef animasyonu yok, öldürücü darbe orijinal düşme yolunu izledi, kesilme sahte isabet oluşturmadı. Sarı efekt yok.
- Gerçek temas karelerinde iki elde kontrol farkı ≈0 sprite px. Neredeyse tam etkide en yüksek 3,58 px (256 kaynak alanında). Hedefin ilk hareketi göğüs/omuz, ikincisi baş/boyun ağırlıklı; simülasyon konumu değişmedi. Önce/sonra seçili gerçek kareleri ve iki takımın art arda 38 eşli karesi denetlendi. Darbelerin parlak orijinal efektinin baş hareketini bazı karelerde kısmen örttüğü görüldü; kullanıcı tarafından onaylanmış efekt değiştirilmedi. Yeni görsel tutuş ve toparlanma farkı var; fiziksel Android, tam maç, çevrim içi, kalabalık performansı veya kullanıcı görsel onayı yapılmadı.
- Seçenekler: eski ortak itme reddedildi; 3D gövde mevcut 2D kimliğini bozardı; yerinde FBX kemik örneği + mevcut çizime iki-el çözümü seçildi.
- Bu sadece M01 test adayıdır. Ana dal, aktif taban, canlı sunucu ve Play değişmedi. Sonraki ayrı minyon M02 Ağır Zırhlı; M01 kabul kapısı korunur.
