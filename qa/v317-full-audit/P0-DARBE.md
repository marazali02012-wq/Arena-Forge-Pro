# P0 — normal minyonda daha hafif darbe tepkisi

V316 exact AAB'den çıkarılan HTML üzerinde, SHA-korumalı ve geri alınabilir aday. `python apply-hurt.py v316.html aday.html`; aday SHA256 `eae36666107bba91d365b809948c539f2516b83edd63303ac71f73f54747c729`. Paketleme veya Play değişikliği yok. Ham V310 dosyası ya da yayın dalı değiştirilmedi.

- Kök neden: aynı HP kaybı, iskelet çiziminde geri savrulma eğrisi, atlas çiziminde de bağımsız yer değiştiren darbe pozu ve parlama olarak hissediliyor. Normal minyon tepkisi .18→.10, .100→.075 s; atlas pozu 90→47 ms ve yalnız bir poz. Parlama çarpanı .60. Gerçek hasar, geri itme, stun, saldırı önceliği, mezar taşı, komutan, boss ve efekt varlıkları değişmedi.
- RED TEAM: tamamen kaldırma darbeyi belirsizleştirir; hasar/oyun motoruna müdahale yanlış katmandır; kısa ayrı poz mevcut saldırı/yürüyüş önceliğiyle daha güvenli. Kare kıyasında darbe korunur, poz daha az yer değiştirir.
- Gerçek Chromium 2D Taş Devi–Ağır Zırhlı kontrollü savaş, 113 eşli adım. HP, hedef konumu, gerçek vurma sayısı, stun ve yetenek/efekt olayları adım adım eşit; adım 92–93'te görünen tepki ölçüsü .1588→.0814. [Gerçek oyun kareleri](DARBE-SAHNE-KANITI.webp), [ölçüm](HURT-RESULT.json).
- Ek teşhis: eski ve birleşik deneyde sabit Taş Devi + Alize pozları kontrollü yapay HP düşüşüne yanıt olarak 2D ve SwiftShader yazılımsal WebGL ile incelendi. Bu gerçek maç veya fiziksel GPU doğrulaması değildir; grafik katmanı arasındaki farklı HUD payı yüzünden piksel paritesi kabul edilmedi. Birleşik dev yaması bu dala alınmadı.
- Açık: öteki normal minyonlar, darbe yağmuru, gerçek Android, doğal dokuz maç ve ayrı büyük gövde örtüşmesi. Geri dönüş: bu küçük yama çalıştırılmadan V316 SHA'nın çıktısını kullan.
