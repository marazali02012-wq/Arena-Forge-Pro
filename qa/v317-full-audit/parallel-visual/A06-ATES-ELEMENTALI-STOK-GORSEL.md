# A06 Ateş Elementali — stok siluet ve yürüyüş

Ortak geliştirme HTML SHA256 `19865bae4dbfaa2938ab7c476e9dae027c40a937164dc224d4afb28c1f81db29`. İki genişlik (740/800×360), iki takım, **orta şerit**, dört senaryo: 16 gerçek kontrollü Canvas2D vaka, 1.920 ölçülmüş 16 ms motor adımı. İki diğer şerit, doğal maç, WebGL ve fiziksel Android bu gövde çalışmasıyla doğrulanmadı. Önceki V320 Alev Dalgası alan/üç hedef/kaçış testleri tekrar koşulmadı.

| Gerçek yol | Sonuç | Gözle değerlendirme |
|---|---|---|
| Yürüme | t11 konum değişimi >.013, stock Canvas skin2D; gövde kökü koridor Y ile aynı. | Alev başı ve geniş omuz ayrı, adımlar görünür; bacak/ayak siluetini erken karelerin sahne halkası örtebiliyor. t35’te halka solunca daha temiz; bağımsız deri ayağı kilidi ölçülmedi. |
| Normal yaklaşım + vuruş | t172 ve t242 her biri −28 hedef HP; görünür pozlu gerçek motor. | t164 nötr yaklaşım, t172’de omuz/ön kol uzaması, t180’de canlı sıkışma. 800 karşı yön ve 740 aynı gövde davranışı. Koyu dirsek/ön kol sınırı, özellikle el ve yüzün kor parlaklığı ile birleşip ilk bakışta seçilmiyor. |
| Hasar | t12 −22 öz HP. | t15 gerçek etki sonrası gövde duruşu mevcut. Sahnede iki ayrı takım rengi halkası el/ayak estetiğini yorumlarken kaynakla karıştırılmamalı. |
| Eski mezar | t12 −1 ölüm, mezar başlıyor ve hedefe mevcut −14 ölüm etkisi; 68 işaret çizimi. | Gövde kaldırılıp eski mezar çiziliyor; ateş rengi pasif/mezar aynı sahnede ayrı okunuyor. |

**Kaynak gerçekliği:** `af37_ates_elementali` rig yüzü [148,70]; omuzlar [100,105]/[170,108], dirsekler [78,135]/[182,135], eller [73,160]/[183,160], ayaklar [90,226]/[167,226]. Sağ yönlü f=1, punch, ağır gövde, sağ el; `w:[]`, gerçek çizimde items=0, baked değil. M30 KayKit özel kolları ayrı anahtarlar; gövde yürüyüşünde M30 özel arşivinin kendisi çalışıyor iddiası yok. 

**Sanatçıya:** Yumruğu, el bileği ve ön kolu koyu kor kırmızısıyla gövdeden ayır; yüzü silmeyen çekirdek alevi koru, ışığı gövdenin tamamına yayma. Diz/basış ayrımını küçük ekranda korunacak değer farkıyla güçlendir. Yeni kılıç/zırh, dış parlama, yapay çizgi veya hasar değişikliği yok. **Tam görsel kabul açık; kaynak değişmedi.** 

[Özel kareler ve ham kanıt ZIP](https://drive.google.com/file/d/1V-jEJhWITQpfNVeeQxUsJQWIkHxBI15F/view), 826297 bayt, SHA256 `8e9324d3c1d95918ed8b5506a5306d6685cce18f6e625c20eeedc34446f79eb3`; sahibi dışında paylaşım yok.
