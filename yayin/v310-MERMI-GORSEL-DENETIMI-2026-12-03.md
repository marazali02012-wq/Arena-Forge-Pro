# V310 02D · Mermi çizimi ve gerçek isabet koridoru

- Taban aktif commit: `a567a6f238b2dd7440de011a152f58194334fa0a`, HTML SHA256 `fdac3e8573707cb7d2c19569b39c0db19868bd3e5832844eef6718658a9461ef`.
- Düzeltilmiş HTML SHA256: `f638668547082f84270dad2b3472f92ff44998442d3a0217bfa9a25060930469`.
- Kök neden: Hasar motoru hedefin koridor değiştirmesini doğru şekilde ıskalama sayıyor, çizici ise hâlâ hedefin yeni koridorunu izliyordu. Atan minyon ilk çizimden önce ışınlanırsa görüntü de yanlış koridordan başlayabiliyordu.
- Onarım: Normal mermi çiziminde atış koordinatları tutulur, hedef ayrılırsa ok son geçerli orijinal rotayı izler; atan birim ilk kareden önce ayrılırsa ok orijinal çıkıştan görünür. İsabet, atış süresi, hasar, savunma, mevcut boss istisnası ve savaş kuralları değişmedi.
- **52 eşli Chromium savaş denetimi:** iki taraf, üç koridor, 740 ve 800 piksel; Orman Okçusu, Alev Silahçısı ve Arbaletçi. 28 tam çizim izi birebir (normal, atanın uçuş sırasında ayrılması, düşen hedef ve dört izole boss istisnası). 24 çizim senaryosu düzeldi; hedef ayrıldığında yanlış koridor görüntüsü 44 → 0 kare. İlk çizimden önceki atan/hedef ışınlanması ayrıca doğrulandı. 52 gerçek motor hasarı ve sonuç izi birebir. Boss istisnası gerçek işlevlerde yerel kontrollü senaryo; tam boss maçı değil. 112 klasik HTML içi JS syntax kontrolü geçti.
- **Görsel:** Gerçek savaş karelerinde normal ok aynı, ışınlanmada yanlış yöne sapma yok. Mevcut HUD ve arena değişmedi. `ArenaForge_Mermi_Koridoru_once_sonra.jpg` (ChatGPT eki).
- Sırada 03: önce yerel iki istemci + test sunucusunda tek sonuç ve kupa/ödül akışı. Fiziksel Android, gerçek çevrimiçi servis, tam maç ve APK/AAB halen açık. Ana dal, Play Store ve canlı sunucu değişmedi.

- Görsel SHA256: `795a10ca0fc91cad5f7c89195d54c5b02c72f476ddd7dce01bb821a9499bdf43`.
