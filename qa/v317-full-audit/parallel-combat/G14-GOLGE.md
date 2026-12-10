# G14 — İki Canvas çizim yolunda gölge tekliği

**Sonuç:** Exact V320'de bu iki canlı, yürüyen kart için çift zemin gölgesi görülmedi. Kod yaması eklenmedi.

- V318 görsel aday kaydı çift gölgeyi işaretliyordu; mevcut V320'nin ortak `afp295DrawGroundShadows` geçişi tek yönlü sprite gölgesini gövdelerden önce çiziyor. Taş Devi'nin Canvas rig yolu, Zincir Kıran'ın Canvas atlas yolu gerçek çizime kadar ayrı izleniyor. Takım işareti ve arenanın sabit gölgeleri ayrı katmanlardır.
- Gerçek Arena motoru, yerel Chromium Canvas: 740×360 ve 800×360 × iki takım yönü × üç koridor; 12 vaka ve 24'er gerçek 40 ms yürüyüş adımı. Tüm 288 adımda iki karta ait **tam iki** ortak gölge bitmap çağrısı ve ikisi de gövdeden önce. Her kart motorla yer değiştirdi; bot ve ağ yalıtıldı; yoğun doğal maç değil.
- Her vaka aynı motor karesinde üç kez örneklendi: stok **2**, zemin gölgesi kapalı **0**, yalnız QA'da bilerek iki kez çizdirilen pozitif kontrol **4**. HP, X, vuruş sayısı, çizim konumu/yönü, savaş RNG'si ve portal stok ile iki kontrol arasında aynı. Üretim HTML'si değişmedi; pozitif/negatif kontroller sadece test sayfasında.
- İki çözünürlükteki gerçek ekran kırpımları gözle denetlendi. Oyunda tek gölge görüldü; yapay çift çizimde aynı gölge alanı daha koyu.
- Ölüm/mezar, uçan minyon, boss, kalabalık karışık GL/Canvas ve fiziksel cihaz bu kapsamda **açık**. A01, G18, G12, mekanikler ve entegrasyon dalı değişmedi.

Yerelde sırayla: `CHROMIUM=/path/to/chromium python g14-verify.py v320.html g14-v320`; ardından `python g14-compare.py g14-v320`.

[Özel Drive görseli](https://drive.google.com/file/d/1yaNRMV09-faCK42qdcMLPxPYR88W26PB/view?usp=drivesdk) SHA256 `c3f7ffbf3e469119b5bc6db1c5763f72ab387a9709995595764f3cb009a99f2b`.
