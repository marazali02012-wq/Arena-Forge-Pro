# A07/A12 birleşik aday takibi (oyun kaynağı değil)

| Tam HTML SHA256 | Kapsam |
| --- | --- |
| `3a2f63f9f2067668df71e6700d0764050a87f14efadad4ef4970451bb9b103b1` | Yedi yama + Q08; 740 yerel Gizli Bölge gerçek mağlubiyet çıkışı ve yeniden açılışı, 29bcbe61c31543a5fee4fc5b3a2b9f039fa53203 |
| `8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351` | Aynı taban + A07, sonra A12; A01 yok. 84.504.301 bayt. Tarif 7574454dcf35f25344312fef0a20e3c77a364762; ters sıra ortak çizim kancası nedeniyle reddedildi; geri alma birebir; Q08 bloğu değişmedi. |
| `1f31e9cba5e52aef72bb6f1a1f5aab12ec558c0807e0e63a5f13775732ded9fc` | Bağımsız A07; 5405937686f5c94db38eaa9f1811b8720d0425e5 kanıtı |
| `8c12de0de844e9059e17287bea9126ba2ca7aba5cadd1c4dab36685e2fa80152` | Bağımsız A12; 511070a3f0fae375623a57341f3972518bb1c9f5 kanıtı |

Birleşik yerel Canvas kanıtı: [bd2be1a559c8e3a77dbdcd56f01e5f35d36e7b11](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/bd2be1a559c8e3a77dbdcd56f01e5f35d36e7b11). 740 müttefik / 800 düşman, olumlu ve kesilmiş akış, 400/400 mekanik adım eşit. Gerçek A07 −10 HP, gerçek A12 +49 portal ve ilk hedeflenen koridor; iki atlas iki ölçüde de 37 aynı adımda çizildi. Kesilmiş akışta 40 buz + 44 kapı yanlış atlas karesi her ölçüde sıfırlandı. Birleşik 800 Q08 doğal sonuç daha eski ayrı kanıttan devralınmaz.

Sahibe özel, paylaşılmamış kanıt ZIP'i boyut 2.844.472 bayt, SHA256 `3881092de15e0ad3084659b837fc81189a24e55fe66d5a3a2b28eacc487982ff`; test girdisi, referans kare ve JSON izleri, oyun sürümü değil.

**Güçlü sonraki birleşik kabul:** tam `8980d308…` ile sürümün doğal olarak gerçekten seçtiği, yazılımsal sahte WebGL olmayan Android/WebGL çizim yolunda iki etkinin aynı savaşta görünmesini ve sonuç/ana üs dönüşünü aynı oturumda doğrula. Çizim modu ve kareleri kaydet; cihaz/renderer yoksa kabul açık kalır. Tarihsel 8980 adayı A01 içermez; A07/A12 şimdi [tek geliştirme çalışma zamanı](shared-playable/build_current.py) `c4e51660…` içinde, A01 V2 daha sonra eklenmiştir ve görsel yayın kabulü hâlâ açık. Üretim, Play, AAB ve yayın kabulü değildir.
