# A08 Zincir Kıran — stok beden/animasyon denetimi

**İşaretçi:** Recovery geliştirme `b90fb6d3…`, HTML `19865bae4dbfaa2938ab7c476e9dae027c40a937164dc224d4afb28c1f81db29`. Mevcut ayrı A08 kancanın uçuşu/ele bağlantısı bu incelemede yeniden koşulmadı ve değişmedi. Yeni görsel veya oyun yaması yok.

İki genişlik 740×360/800×360 × iki takım × üç koridor × dört senaryo: 48 kontrollü gerçek Canvas2D vakası, 4.032 adet ~16 ms motor adımı. İz bütün koridorları; canlı kare görselleri orta şeridi içeriyor. Her senaryoda native 1024×512 atlas gövde çizimi doğrulandı. 4×2, 256 px şeffaf kare; idle, walk, attack, hurt, death kaynakları ayrı. Normal ölümde kaynak death atlası çizilmedi; eski mezar taşı kullanıldı.

| Senaryo | Gerçek motor sonucu (12/12) | Görsel değerlendirme |
|---|---|---|
| Yürüyüş | t11 gerçek ilerleme + yürüyüş F1; seviye rotasında Y zemine eş (gövde kökü, fiziksel pati kilidi değil). | Geniş omuz ve iri gövde ayrı okunuyor. İki bacak temasını ayıran diz ve el konturu, özellikle tam siyah kısımlarda gövdeye karışıyor. |
| Normal | t19 ilk −24 hedef HP, atlas F3 aynı adımda; F0–F7 gerçek çizildi. | Halkalı ön yumruk ve ileri itiş var. Temas öncesi ve sonrası karelerde gövde vuruşu belirgin; el/zincir kısmı mobil ölçekte koyu kütleye karışıyor. |
| Hasar | t12 −21 öz HP, hurt F0 t12–14; t15 idle. | Mevcut keskin ama kısa omuz tepkisi. F1–F7 kaynakta var, bu normal hasar yolunda çizilmedi. Bu tek başına mekanik hata veya görsel arıza değildir. |
| Eski mezar | t12 son −1 HP, beden çıkarıldı, aynı adımda mezar; 64 çizim/vaka. | İki tarafta doğrulanan özgün mezar gösterimi; yeni death animasyonu yok. |

**Çizim devri:** Sol yönlü çelik yapıyı, var olan zincir/ring elini, mevcut sırt kalkanını ve iri gövde kimliğini koru. Native alfa örneklerinde RGB kanalları arası medyan ilk üç durumda 2–3/255; örnek opak piksellerin %98,4–100'ü RGB yayılımı <10. Mantıksız yeni donanım yerine mafsal, diz, ön halka ve kalkan kenarı için farklı yerel değer grupları oluştur. F3 gerçek temasındaki ileri uzamayı koru, ön kol/el ayrışsın; hover ekleme. Referans sahnedeki alt halka etkisi gövdeye yapışık bir zırh parçası değil; kaynak atlas görülerek değerlendirilir.

[Özel gerçek kareler, ham iz, kaynak referans ve tekrarlanabilir QA ZIP](https://drive.google.com/file/d/18X8k11VjjvV3nahVnCWZ1GkQChkQ-hCK/view), 744915 bayt, SHA256 `abef0da3a7252900e6faac2c3da7860540699381f4c0c1d38c149f71720221a3`, yalnız sahip. Tam minyon görsel kabulü **açık**. Özel/kanca regresyonu, tüm gerçek doğal maç, WebGL, kalabalık katman ve fiziksel cihaz bu testin kapsamı değil.
